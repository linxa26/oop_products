class Product:
    """Класс для представления товара."""

    def __init__(
            self,
            name: str,
            description: str,
            price: float,
            quantity: int,
    ) -> None:
        """Инициализирует атрибуты товара."""
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    def __str__(self) -> str:
        return f'{self.name}, {self.__price} руб. Остаток: {self.quantity} шт.'

    def __add__(self, other) -> float:
        return (self.price * self.quantity) + (other.price * other.quantity)

    @classmethod
    def new_product(
            cls,
            data: dict,
            products: list["Product"] | None = None,
    ) -> "Product":

        if products is not None:
            for i in products:
                if i.name == data["name"]:
                    i.quantity += data["quantity"]

                    if i.price < data["price"]:
                        i.price = data["price"]

                    return i

        return cls(
            data["name"],
            data["description"],
            data["price"],
            data["quantity"],
        )

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, price: float) -> None:
        if price > 0:
            if price < self.price:
                answer = input("Новая цена ниже старой? y/n?")
                if answer != "y":
                    return

            self.__price = price
        else:
            print("Цена не должна быть нулевая или отрицательная")


class Category:
    """Класс для представления категории товаров."""

    category_count = 0
    product_count = 0

    def __init__(
            self,
            name: str,
            description: str,
            products: list[Product],
    ) -> None:
        """Инициализирует категорию и обновляет счётчики."""
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def __str__(self) -> str:
        total = 0
        for product in self.__products:
            total += product.quantity
        return f'{self.name}, количество продуктов: {total} шт.'

    def add_product(self, product: Product) -> None:
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        result = ""
        for product in self.__products:
            result += str(product) + "\n"

        return result

    @property
    def products_list(self) -> list[Product]:
        return self.__products.copy()


class ProductIterator:
    """Класс для последовательного перебора товаров категории."""

    def __init__(self, category: Category) -> None:
        self.category = category
        self.products = category.products_list
        self.index = 0

    def __iter__(self) -> "ProductIterator":
        return self

    def __next__(self) -> Product:
        if self.index >= len(self.products):
            raise StopIteration
        product = self.products[self.index]
        self.index += 1
        return product
