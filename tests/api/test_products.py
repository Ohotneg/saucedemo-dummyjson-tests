import pytest
import allure


@pytest.mark.api
@allure.title("Получение списка товаров")
def test_get_products_list(api_client):
    with allure.step("Отправить GET-запрос на получение товаров"):
        response = api_client.get("/products")

    with allure.step("Проверить статус ответа и структуру данных"):
        assert response.status_code == 200

        data = response.json()

        assert "products" in data
        assert "total" in data
        assert "skip" in data
        assert "limit" in data
        assert len(data["products"]) > 0
        assert data["total"] > 0


@pytest.mark.api
@allure.title("Получение товара по ID")
def test_get_product_by_id(api_client):
    with allure.step("Получить товар с ID 1"):
        response = api_client.get("/products/1")

    with allure.step("Проверить данные товара"):
        assert response.status_code == 200

        product = response.json()

        assert product["id"] == 1
        assert "title" in product
        assert "price" in product
        assert "category" in product


@pytest.mark.api
@allure.title("Получение несуществующего товара")
def test_get_nonexistent_product(api_client):
    with allure.step("Запросить товар с несуществующим ID"):
        response = api_client.get("/products/999999")

    with allure.step("Проверить статус 404"):
        assert response.status_code == 404


@pytest.mark.api
@pytest.mark.parametrize("product_id", [1, 2, 3, 10, 20])
@allure.title("Получение товара по различным ID")
def test_get_product_by_different_ids(api_client, product_id):
    with allure.step(f"Получить товар с ID {product_id}"):
        response = api_client.get(f"/products/{product_id}")

    with allure.step("Проверить данные полученного товара"):
        assert response.status_code == 200

        product = response.json()

        assert product["id"] == product_id
        assert product["title"]
        assert product["price"] > 0


@pytest.mark.api
@allure.title("Поиск товаров по ключевому слову")
def test_search_products(api_client):
    with allure.step("Выполнить поиск товаров по слову phone"):
        response = api_client.get(
            "/products/search",
            params={"q": "phone"}
        )

    with allure.step("Проверить результаты поиска"):
        assert response.status_code == 200

        data = response.json()

        assert len(data["products"]) > 0

        for product in data["products"]:
            assert "phone" in product["title"].lower() or \
                   "phone" in product["description"].lower()


@pytest.mark.api
@allure.title("Получение товаров по категории")
def test_get_products_by_category(api_client):
    with allure.step("Запросить товары категории smartphones"):
        response = api_client.get("/products/category/smartphones")

    with allure.step("Проверить принадлежность товаров к категории"):
        assert response.status_code == 200

        data = response.json()

        assert len(data["products"]) > 0

        for product in data["products"]:
            assert product["category"] == "smartphones"


@pytest.mark.api
@pytest.mark.parametrize(
    "category",
    ["smartphones", "laptops", "beauty", "furniture"]
)
@allure.title("Получение товаров по различным категориям")
def test_get_products_by_different_categories(api_client, category):
    with allure.step(f"Запросить товары категории {category}"):
        response = api_client.get(f"/products/category/{category}")

    with allure.step("Проверить категорию полученных товаров"):
        assert response.status_code == 200

        data = response.json()

        assert len(data["products"]) > 0

        for product in data["products"]:
            assert product["category"] == category


@pytest.mark.api
@pytest.mark.parametrize(
    "sort_by, order",
    [
        ("title", "asc"),
        ("title", "desc"),
        ("price", "asc"),
        ("price", "desc"),
    ]
)
@allure.title("Сортировка товаров")
def test_sort_products(api_client, sort_by, order):
    with allure.step(f"Получить товары с сортировкой {sort_by}, {order}"):
        response = api_client.get(
            "/products",
            params={
                "sortBy": sort_by,
                "order": order,
                "limit": 10
            }
        )

    with allure.step("Проверить порядок сортировки"):
        assert response.status_code == 200

        products = response.json()["products"]
        values = [product[sort_by] for product in products]

        if sort_by == "title":
            values = [value.casefold() for value in values]

        if order == "asc":
            assert values == sorted(values)
        else:
            assert values == sorted(values, reverse=True)


@pytest.mark.api
@pytest.mark.parametrize(
    "limit, skip",
    [
        (5, 0),
        (10, 0),
        (5, 5),
        (10, 10),
    ]
)
@allure.title("Проверка пагинации товаров")
def test_products_pagination(api_client, limit, skip):
    with allure.step(f"Запросить товары: limit={limit}, skip={skip}"):
        response = api_client.get(
            "/products",
            params={
                "limit": limit,
                "skip": skip
            }
        )

    with allure.step("Проверить параметры пагинации"):
        assert response.status_code == 200

        data = response.json()

        assert len(data["products"]) == limit
        assert data["limit"] == limit
        assert data["skip"] == skip
