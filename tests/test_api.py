import pytest
import requests

@pytest.mark.smoke
def test_get_post_api():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    response = requests.get(url)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1

@pytest.mark.smoke
def test_create_post_api():
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {"title": "Test", "body": "Test body", "userId": 1}
    response = requests.post(url, json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test"