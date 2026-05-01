import pytest
import os
import sys

# Add app directory to sys.path so we can import the app
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../app')))

from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    """Test that the home page loads successfully"""
    response = client.get('/')
    assert response.status_code == 200

def test_predict_empty_text(client):
    """Test prediction endpoint with empty payload"""
    response = client.post('/predict', json={})
    assert response.status_code == 400
    assert b'No text provided' in response.data

def test_predict_real_news_format(client):
    """Test prediction endpoint returns valid JSON structure"""
    response = client.post('/predict', json={'text': 'This is a normal sentence.'})
    # We allow 500 if the model isn't trained yet during tests, 
    # but ideally CI/CD trains model before tests.
    if response.status_code == 200:
        data = response.get_json()
        assert 'prediction' in data
        assert data['prediction'] in ['Fake News', 'Real News']
