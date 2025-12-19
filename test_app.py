import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
    
    
def test__public_endpoint_no_auth_needed(client):
    response = client.get('/')
    assert response.status_code == 200
    
def test_protected_endpoint_without_key(client):
    response = client.get('/notes')
    assert response.status_code == 401
    assert "Missing" in response.json['error']

def test_protected_endpoint_with_valid_key(client):
    headers = {'X-API-Key': 'abc123'}
    response = client.get('/notes', headers=headers)
    assert response.status_code == 200
    assert "notes" in response.json

def test_add_note_with_valid_api(client):
    headers = {'X-API-Key': 'abc123'}
    response = client.post('/notes' , headers = headers, json={"text" : "mahsa joonam"})
    assert response.status_code == 201
    assert response.json["notes"][-1]["text"] == "mahsa joonam"
    
def test_get_note_by_id(client):
    headers = {"X-API-Key" : 'abc123'}
    response = client.get('/notes/1', headers = headers)
    assert response.status_code == 200
    assert response.json[0]["id"] == 1
    
def test_delete_by_id(client):
    headers = {"X-API-Key" : "xyz789"}
    response = client.delete('/notes/1' , headers = headers)
    assert response.status_code == 200
    assert "message" in response.json

def test_invalid_API(client):
    headers = {"X-API-Key" : "xyz78910"}
    response = client.get("/notes" , headers = headers)
    assert "Wrong" in response.json["error"]
    assert response.status_code == 401

def test_get_without_api(client):
    response = client.get('/notes')
    assert response.status_code == 401
    assert "Missing" in response.json['error']