import pytest
from app.main import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.get('/')
    assert response.status_code in [200, 404]  # 404 if no root defined

def test_shorten_and_redirect(client):
    # Shorten URL
    response = client.post('/api/shorten', json={"url": "https://example.com"})
    assert response.status_code == 201
    data = response.get_json()
    short_code = data['short_code']

    # Redirect
    redirect_response = client.get(f'/{short_code}', follow_redirects=False)
    assert redirect_response.status_code == 302

def test_invalid_url(client):
    response = client.post('/api/shorten', json={"url": "invalid-url"})
    assert response.status_code == 500  # Since we raise ValueError

def test_analytics_endpoint(client):
    # First shorten a URL
    response = client.post('/api/shorten', json={"url": "https://test.com"})
    assert response.status_code == 201
    short_code = response.get_json()['short_code']
    
    # Access it once to increment click count
    client.get(f'/{short_code}')
    
    # Check analytics
    stats_response = client.get(f'/api/stats/{short_code}')
    assert stats_response.status_code == 200
    stats_data = stats_response.get_json()
    assert stats_data['url'] == "https://test.com"
    assert stats_data['clicks'] == 1
    assert 'created_at' in stats_data

def test_nonexistent_short_code(client):
    # Test 404 for non-existent short code
    response = client.get('/nonexistent')
    assert response.status_code == 404
    
    # Test 404 for stats of non-existent short code
    stats_response = client.get('/api/stats/nonexistent')
    assert stats_response.status_code == 404
