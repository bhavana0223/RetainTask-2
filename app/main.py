from flask import Flask, request, jsonify, redirect, abort
from app.services import shorten_url, get_original_url, get_stats
import threading
import logging

# Configure logging
logging.basicConfig(
    level=logging.ERROR,  # Change to INFO or DEBUG for more verbosity
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
lock = threading.Lock()

@app.route('/api/shorten', methods=['POST'])
def shorten():
    data = request.get_json()
    if not data or 'url' not in data:
        logger.error("Missing URL in request body")
        return jsonify({'error': 'Missing URL in request body'}), 400

    try:
        with lock:
            result = shorten_url(data['url'])
        logger.info(f"Shortened URL: {data['url']} -> {result.get('short_code')}")
        return jsonify(result), 201
    except Exception as e:
        logger.error(f"Error shortening URL: {e}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/<short_code>', methods=['GET'])
def redirect_url(short_code):
    try:
        with lock:
            original_url = get_original_url(short_code)
        if original_url:
            logger.info(f"Redirecting short code {short_code} to {original_url}")
            return redirect(original_url)
        else:
            logger.error(f"Short code not found: {short_code}")
            abort(404)
    except Exception as e:
        # Don't catch 404 errors - let them pass through
        if "404" in str(e):
            abort(404)
        logger.error(f"Error during redirect for {short_code}: {e}")
        abort(500)

@app.route('/api/stats/<short_code>', methods=['GET'])
def stats(short_code):
    try:
        with lock:
            stats_data = get_stats(short_code)
        if stats_data:
            logger.info(f"Stats fetched for short code {short_code}")
            return jsonify(stats_data)
        else:
            logger.error(f"Stats not found for short code: {short_code}")
            abort(404)
    except Exception as e:
        # Don't catch 404 errors - let them pass through
        if "404" in str(e):
            abort(404)
        logger.error(f"Error fetching stats for {short_code}: {e}")
        abort(500)

@app.route('/', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "service": "url-shortener"}), 200

if __name__ == '__main__':
    app.run(debug=True)