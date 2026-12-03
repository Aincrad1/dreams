import pytest
import requests

def test_get_single_post(base_url):
    response = requests.get(f"{base_url}/posts/1")
    assert response.status_code == 200

    body = response.json()
    assert body["id"] == 1
    assert isinstance(body["title"], str) and len(body["title"]) > 0

def test_get_post_not_found(base_url):
    response = requests.get(f"{base_url}/posts/99999")
    assert response.status_code == 404
    body = response.json()
    assert body == {}

def test_create_post(base_url):
    payload = {"title": "Hi", "body": "qwerty","userId":2}
    response = requests.post(f"{base_url}/posts", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Hi"
    assert body["body"] == "qwerty"
    assert "id" in body

def test_update_post(base_url):
    payload = {"title": "Hello", "body": "qwerty","userId":"2"}
    response = requests.put(f"{base_url}/posts/2", json=payload)
    assert response.status_code == 200
    assert response.json()["title"] == "Hello"

def test_delete_post(base_url):
    assert requests.delete(f"{base_url}/posts/2").status_code == 200

@pytest.mark.parametrize("userId", [1, 2, 3])
def test_filter_posts_by_user(base_url, userId):
    response = requests.get(f"{base_url}/posts", params={"userId": userId})
    assert response.status_code == 200
    body = response.json()
    assert len(body) > 0
    assert all(post["userId"] == userId for post in body)

