import pytest
import allure

@pytest.mark.api
@allure.title("Получение списка пользователей")
def test_get_users_list(api_client):
    with allure.step("Отправить GET-запрос на получение списка пользователей"):
        response = api_client.get("/users")

    with allure.step("Проверить успешный статус ответа"):
        assert response.status_code == 200

    with allure.step("Проверить структуру и содержимое ответа"):
        data = response.json()

        assert "users" in data
        assert "total" in data
        assert "skip" in data
        assert "limit" in data

        assert len(data["users"]) > 0
        assert data["total"] > 0

@pytest.mark.api
@allure.title("Получение пользователя по ID")
def test_get_user_by_id(api_client):
    with allure.step("Отправить GET-запрос для получения пользователя с ID 1"):
        response = api_client.get("/users/1")

    with allure.step("Проверить успешный статус ответа"):
        assert response.status_code == 200

    with allure.step("Проверить данные пользователя"):
        user = response.json()

        assert user["id"] == 1
        assert user["firstName"]
        assert user["lastName"]
        assert user["email"]

@pytest.mark.api
@allure.title("Получение несуществующего пользователя")
def test_get_nonexistent_user(api_client):
    with allure.step("Отправить GET-запрос для получения несуществующего пользователя"):
        response = api_client.get("/users/999999")

    with allure.step("Проверить статус 404"):
        assert response.status_code == 404