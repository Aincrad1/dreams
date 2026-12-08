import pytest
import requests

def test_create_user(base_url):
    address = {"city": "Gwenborough"}
    response = requests.get(f"{base_url}/users/1", json=address)
    body = response.json()
    assert body["address"]["city"] == "Gwenborough"
    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]
    assert body["id"] == 1
    assert isinstance(body["username"], str) and len(body["username"]) > 0

def test_patch_user(base_url):
    response = requests.patch(f"{base_url}/posts/1", json={"title": "Los Angeles"})
    body = response.json()
    assert body["title"] == "Los Angeles"
    assert response.status_code == 200
    assert isinstance(body["body"], str) and len(body["body"]) > 0

@pytest.mark.parametrize("post_id", [1, 5])
def test_comments(base_url, post_id):
    response = requests.get(f"{base_url}/posts/{post_id}/comments")
    assert response.status_code == 200
    body = response.json()
    assert len(body) > 0
    assert all(comment["postId"] == post_id for comment in body)
    assert all("@" in comment["email"] for comment in body)
