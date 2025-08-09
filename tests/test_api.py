import pytest
from src.app import app as flask_app

@pytest.fixture
def app():
    yield flask_app

@pytest.fixture
def client(app):
    return app.test_client()

def test_home(client):
    """Test the home page."""
    response = client.get('/')
    assert response.status_code == 200
    assert b"MLOps Wine Regression Model API" in response.data

def test_predict(client):
    """Test the predict endpoint."""
    # In a real test, you would send data that matches your model's expected input
    # and assert something about the output.
    dummy_data = {'features': [[7.4, 0.7]]}
    response = client.post('/predict', json=dummy_data)
    assert response.status_code == 200
    json_data = response.get_json()
    assert 'quality' in json_data
    assert isinstance(json_data['quality'], float)
