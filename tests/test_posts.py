import pytest
from jsonschema import validate


# Схема для поста
POST_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "userId": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"},
    },
    "required": ["id", "userId", "title", "body"]
}

class TestPosts():
    def test_get_all_posts(self, base_url, session):
        # проверка GET /posts
        response = session.get(f"{base_url}/posts")
        assert response.status_code == 200
        # Валидация полей
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0
        for item in data:
            validate(instance=item, schema=POST_SCHEMA)

    @pytest.mark.parametrize("post_id", [1, 2, 4])
    def test_get_some_post(self, base_url, session, post_id):
        # Параметризированный тест
        response = session.get(f"{base_url}/posts/{post_id}")
        assert response.status_code == 200
        item = response.json()
        validate(instance=item, schema=POST_SCHEMA)
        assert item["id"] == post_id

    def test_get_negative_test(self, base_url, session):
        # негативный тест на несуществующий id
        responce = session.get(f"{base_url}/posts/999")
        assert responce.status_code == 404

    def test_create_post(self, sample_post, base_url, session):
        # Проверка метода post, проверка создания полей
        response = session.post(f"{base_url}/posts", json = sample_post)
        assert response.status_code == 201
        created = response.json()
        assert isinstance(created, dict)
        # Валидируем по схеме (она же проверяет типы и наличие полей)
        validate(instance=created, schema=POST_SCHEMA)

        assert created["userId"] == sample_post["userId"]
        assert created["title"] == sample_post["title"]
        assert created["body"] == sample_post["body"]
        assert "id" in created
        # Проверка, что ID положительный
        assert created["id"] > 0

    @pytest.mark.parametrize("payload, expected_status", [
        ({
            "userId": 1, 
            "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit", 
            "body": "quia et suscipit suscipit recusandae consequuntur expedita et cum reprehenderit molestiae ut ut quas totam nostrum rerum est autem sunt rem eveniet architecto"
            }, 201),       
        ({}, 201),
        ({"userId": "invalid"}, 201)
    ])
    def test_create_posts(self, base_url, session, payload, expected_status):
        # Параметризованная проверка POST /posts
        response = session.post(f"{base_url}/posts", json=payload)
        assert response.status_code == expected_status

    def test_get_single_post(self, created_post, base_url, session):
        # проверка GET /posts/{id} с использованием созданного поста
        response = session.get(f"{base_url}/posts/{created_post}")
        assert response.status_code == 200

    def test_update_post(self, created_post, base_url, session):
        # проверка PUT /posts/{id}
        response = session.put(f"{base_url}/posts/{created_post}", json={"title": "Updated", "body": "Update body"})
        assert response.status_code == 200
        # Проверяем, что обновилось
        get_resp = session.get(f"{base_url}/posts/{created_post}")
        assert get_resp.json()["title"] == "Updated"
        assert get_resp.json()["body"] == "Update body"
        # Проверка на идемпотентность
        response1 = session.put(f"{base_url}/posts/{created_post}", json={"title": "Updated", "body": "Update body"})
        assert response1.status_code == 200
        response2 = session.put(f"{base_url}/posts/{created_post}", json={"title": "Updated", "body": "Update body"})
        assert response2.status_code == 200
        assert response2.json()["title"] == "Updated"

    def test_delete_post(self, created_post, base_url, session):
        # проверка DELETE /posts/{id}
        response = session.delete(f"{base_url}/posts/{created_post}")
        assert response.status_code == 200
        # Повторное удаление – должно вернуть 404
        response1 = session.delete(f"{base_url}/posts/{created_post}")
        assert response1.status_code == 404