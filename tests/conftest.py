import pytest
import requests


# фикстура базового url
@pytest.fixture(scope="module")
def base_url():
    return "https://jsonplaceholder.typicode.com"

# фикстура для сессии (создаем 1 раз на все тесты)
@pytest.fixture(scope="session")
def session():
    with requests.Session() as sess:
        yield sess

# фикстура для создания поста
@pytest.fixture
def created_post(session, base_url):
    payload = {"userId": 110, "title": "cats", "body": "All the seals of the world, unite"}
    response = session.post(f"{base_url}/posts", json=payload)
    assert response.status_code == 201
    post_id = response.json()["id"]
    yield post_id
    # После всех тестов класса удаляем
    session.delete(f"{base_url}/posts/{post_id}")

@pytest.fixture
def sample_post():
    return {"userId": 1, "title": "Test Title", "body": "Test Body"}



