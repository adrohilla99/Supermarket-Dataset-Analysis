import pytest
from app.api import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index(client):
    rv = client.get('/')
    assert rv.status_code == 200
    assert rv.json['status'] == 'running'

def test_recommendations_endpoint(client):
    # This assumes data is loaded or we might need to mock graph manager
    # For integration test with real data:
    rv = client.get('/recommendations?item=whole milk')
    # Expect 404 or success depending on implementation status. 
    # Since we haven't implemented it yet, we expect 404 or fail.
    # But TDD says we write the test expecting SUCCCESS and fail because it's not implemented.
    assert rv.status_code == 200
    assert isinstance(rv.json, list)

def test_top_bundles_endpoint(client):
    rv = client.get('/top_bundles')
    assert rv.status_code == 200
    assert isinstance(rv.json, list)
