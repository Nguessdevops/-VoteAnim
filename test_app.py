from app import app
import json

def test_accueil():
    client = app.test_client()
    response = client.get('/')
    assert response.status_code == 200

def test_vote_chat():
    client = app.test_client()
    response = client.post('/vote/chat')
    assert response.status_code == 200

def test_vote_chien():
    client = app.test_client()
    response = client.post('/vote/chien')
    assert response.status_code == 200

def test_vote_invalide():
    client = app.test_client()
    response = client.post('/vote/lapin')
    assert response.status_code == 400

def test_results():
    client = app.test_client()
    response = client.get('/results')
    assert response.status_code == 200
