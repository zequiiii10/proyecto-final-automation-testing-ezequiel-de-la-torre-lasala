import pytest
from utils.data_loader import load_data

pytestmark = pytest.mark.api
DATA = load_data("api_data.json")


def assert_post(post):
    assert isinstance(post, dict)
    assert isinstance(post["id"], int)
    assert isinstance(post["userId"], int)
    assert isinstance(post["title"], str) and post["title"]
    assert isinstance(post["body"], str) and post["body"]


@pytest.mark.smoke
def test_obtener_publicaciones(api):
    response = api.request("GET", "/posts")
    assert response.status_code == 200
    posts = response.json()
    assert isinstance(posts, list) and posts
    for post in posts:
        assert_post(post)


def test_obtener_publicacion(api):
    response = api.request("GET", f'/posts/{DATA["post_id"]}')
    assert response.status_code == 200
    post = response.json()
    assert_post(post)
    assert post["id"] == DATA["post_id"]


def test_crear_publicacion(api):
    payload = DATA["new_post"]
    response = api.request("POST", "/posts", json=payload)
    assert response.status_code == 201
    post = response.json()
    assert_post(post)
    assert all(post[key] == value for key, value in payload.items())


def test_eliminar_publicacion(api):
    response = api.request("DELETE", f'/posts/{DATA["post_id"]}')
    assert response.status_code == 200
    assert response.json() == {}


def test_publicacion_inexistente(api):
    response = api.request("GET", f'/posts/{DATA["missing_id"]}')
    assert response.status_code == 404
    assert response.json() == {}


def test_comentarios_de_publicacion(api):
    response = api.request("GET", f'/posts/{DATA["post_id"]}')
    assert response.status_code == 200
    post = response.json()
    assert_post(post)
    comments = api.request("GET", f'/posts/{post["id"]}/comments')
    assert comments.status_code == 200
    items = comments.json()
    assert isinstance(items, list) and items
    for item in items:
        assert item["postId"] == post["id"]
        assert isinstance(item["id"], int)
        assert isinstance(item["name"], str) and item["name"]
        assert "@" in item["email"]
        assert isinstance(item["body"], str) and item["body"]
