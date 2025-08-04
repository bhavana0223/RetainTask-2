from app.models import URLMapping
from app.storage import url_store
from app.utils import is_valid_url, generate_short_code
import logging

logger = logging.getLogger(__name__)

def shorten_url(original_url):
    if not is_valid_url(original_url):
        logger.error(f"Invalid URL provided: {original_url}")
        raise ValueError("Invalid URL")

    short_code = generate_short_code()
    while short_code in url_store:
        logger.warning(f"Collision detected for short code: {short_code}, regenerating.")
        short_code = generate_short_code()  # Avoid collisions

    url_store[short_code] = URLMapping(original_url, short_code)
    logger.info(f"URL shortened: {original_url} -> {short_code}")

    return {
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }

def get_original_url(short_code):
    mapping = url_store.get(short_code)
    if mapping:
        mapping.clicks += 1
        logger.info(f"Redirected short code {short_code} to {mapping.original_url}. Total clicks: {mapping.clicks}")
        return mapping.original_url
    logger.error(f"Short code not found: {short_code}")
    return None

def get_stats(short_code):
    mapping = url_store.get(short_code)
    if mapping:
        logger.info(f"Stats requested for short code {short_code}")
        return {
            "url": mapping.original_url,
            "clicks": mapping.clicks,
            "created_at": mapping.created_at.isoformat() + "Z"
        }
    logger.error(f"Stats not found for short code: {short_code}")
    return