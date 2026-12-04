import pytest
import allure


@pytest.mark.api
@allure.title("Успешная авторизация пользователя")
def test_login_success(api_client):
    with allure.step("Отправить запрос на авторизацию"):
        response = api_client.post(
            "/auth/login",
            json={
                "username": "emilys",
                "password": "emilyspass"
            }
        )

    with allure.step("Проверить успешный статус ответа"):
        assert response.status_code == 200

    with allure.step("Проверить данные и токены авторизации"):
        data = response.json()

        assert data["username"] == "emilys"
        assert data["accessToken"]
        assert data["refreshToken"]


@pytest.mark.api
@allure.title("Авторизация с неверным паролем")
def test_login_with_wrong_password(api_client):
    with allure.step("Отправить запрос с неверным паролем"):
        response = api_client.post(
            "/auth/login",
            json={
                "username": "emilys",
                "password": "wrongpassword"
            }
        )

    with allure.step("Проверить статус 400"):
        assert response.status_code == 400


@pytest.mark.api
@allure.title("Авторизация несуществующего пользователя")
def test_login_with_nonexistent_user(api_client):
    with allure.step("Отправить запрос с несуществующим пользователем"):
        response = api_client.post(
            "/auth/login",
            json={
                "username": "unknownuser",
                "password": "somepassword"
            }
        )

    with allure.step("Проверить статус 400"):
        assert response.status_code == 400


@pytest.mark.api
@allure.title("Обновление токена авторизации")
def test_refresh_auth_token(api_client):
    with allure.step("Получить refresh-токен через авторизацию"):
        login_response = api_client.post(
            "/auth/login",
            json={
                "username": "emilys",
                "password": "emilyspass"
            }
        )

        assert login_response.status_code == 200

        refresh_token = login_response.json()["refreshToken"]

    with allure.step("Отправить запрос на обновление токена"):
        response = api_client.post(
            "/auth/refresh",
            json={
                "refreshToken": refresh_token,
                "expiresInMins": 30
            }
        )

    with allure.step("Проверить успешный ответ и наличие токенов"):
        assert response.status_code == 200

        data = response.json()

        assert data["accessToken"]
        assert data["refreshToken"]
