from src.product import Category, Product


def test_product_init():
    """Проверяет создание товара и его атрибуты."""
    prod_1 = Product("samsung", "смартфоны", 50000, 10)

    assert prod_1.name == "samsung"
    assert prod_1.description == "смартфоны"
    assert prod_1.price == 50000
    assert prod_1.quantity == 10


def test_category_init():
    """Проверяет создание категории и список товаров."""
    phone = Product("Samsung", "Смартфон", 50000, 10)
    iphone = Product("iPhone", "Смартфон", 80000, 5)

    category_product = Category(
        "Смартфоны",
        "Мобильные телефоны",
        [phone, iphone],
    )

    assert category_product.name == "Смартфоны"
    assert category_product.description == "Мобильные телефоны"
    assert len(category_product.products.splitlines()) == 2
    assert category_product.products.splitlines()[0] == (
        "Samsung, 50000 руб. Остаток: 10 шт."
    )


def test_category_count():
    """Проверяет увеличение счётчика категорий."""
    before = Category.category_count

    Category("Телевизоры", "Бытовая техника", [])

    assert Category.category_count == before + 1


def test_product_count():
    """Проверяет увеличение счётчика товаров."""
    before = Category.product_count

    phone = Product("Samsung", "Смартфон", 50000, 10)
    iphone = Product("iPhone", "Смартфон", 80000, 5)

    Category("Смартфоны", "Телефоны", [phone, iphone])

    assert Category.product_count == before + 2


def test_add_product():
    """Проверяет добавление товара в категорию."""
    category_product = Category("Смартфоны", "Телефоны", [])
    new_phone = Product("Xiaomi", "Смартфон", 30000, 7)

    before = Category.product_count

    category_product.add_product(new_phone)

    assert len(category_product.products.splitlines()) == 1
    assert Category.product_count == before + 1


def test_new_product():
    """Проверяет создание товара из словаря."""
    data = {
        "name": "Xiaomi",
        "description": "Смартфон",
        "price": 30000,
        "quantity": 7,
    }

    product = Product.new_product(data)

    assert product.name == "Xiaomi"
    assert product.description == "Смартфон"
    assert product.price == 30000
    assert product.quantity == 7


def test_new_product_duplicate():
    """Проверяет объединение одинаковых товаров."""
    phone = Product("Xiaomi", "Смартфон", 30000, 7)

    data = {
        "name": "Xiaomi",
        "description": "Смартфон",
        "price": 35000,
        "quantity": 3,
    }

    products = [phone]

    product = Product.new_product(data, products)

    assert product.quantity == 10
    assert product.price == 35000
    assert product is phone


def test_price_setter():
    """Проверяет повышение цены товара."""
    phone = Product("Xiaomi", "Смартфон", 30000, 7)

    phone.price = 40000

    assert phone.price == 40000


def test_invalid_price():
    """Проверяет запрет отрицательной и нулевой цены."""
    phone = Product("Xiaomi", "Смартфон", 30000, 7)

    phone.price = -5000
    assert phone.price == 30000

    phone.price = 0
    assert phone.price == 30000


def test_price_decrease(monkeypatch):
    """Проверяет подтверждение и отмену снижения цены."""
    phone = Product("Xiaomi", "Смартфон", 30000, 7)

    monkeypatch.setattr("builtins.input", lambda _: "y")

    phone.price = 20000
    assert phone.price == 20000

    monkeypatch.setattr("builtins.input", lambda _: "n")

    phone.price = 10000
    assert phone.price == 20000
