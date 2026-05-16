import json
import os
from product_data import PRODUCT_DB


class Product:
    """Class representing a product with EAN-13 barcode information.
    
    Attributes:
        __barcode (str): Product barcode in EAN-13 standard (13 digits).
        __name (str | None): Product name.
        __country (str | None): Country of manufacture.
        __price (float | None): Product price in rubles.
        __category (str | None): Product category.
    """
    
    def __init__(self, barcode: str) -> None:
        """Initialize a product by its EAN-13 barcode.
        
        Args:
            barcode: Product barcode in EAN-13 standard (13 digits).
        """
        self.__barcode: str = barcode
        self.__name: str | None = None
        self.__country: str | None = None
        self.__price: float | None = None
        self.__category: str | None = None
        self._load_from_barcode()
    
    def _load_from_barcode(self) -> None:
        """Load product data from the database using the barcode.
        
        If barcode is not found in the database, sets default values
        indicating an unknown product.
        """
        if self.__barcode in PRODUCT_DB:
            data = PRODUCT_DB[self.__barcode]
            self.__name = data["name"]
            self.__country = data["country"]
            self.__price = data["price"]
            self.__category = data["category"]
        else:
            self.__name = "Неизвестный товар"
            self.__country = "Неизвестно"
            self.__price = 0.0
            self.__category = "Неизвестно"
    
    def get_barcode(self) -> str:
        """Get the product barcode.
        
        Returns:
            Product barcode as a 13-digit string.
        """
        return self.__barcode
    
    def get_name(self) -> str | None:
        """Get the product name.
        
        Returns:
            Product name or None if not loaded.
        """
        return self.__name
    
    def get_country(self) -> str | None:
        """Get the country of manufacture.
        
        Returns:
            Country name or None if not loaded.
        """
        return self.__country
    
    def get_price(self) -> float | None:
        """Get the product price.
        
        Returns:
            Product price in rubles or None if not loaded.
        """
        return self.__price
    
    def get_category(self) -> str | None:
        """Get the product category.
        
        Returns:
            Product category or None if not loaded.
        """
        return self.__category
    
    def set_name(self, name: str) -> None:
        """Set the product name.
        
        Args:
            name: New product name.
        """
        self.__name = name
    
    def set_country(self, country: str) -> None:
        """Set the country of manufacture.
        
        Args:
            country: New country name.
        """
        self.__country = country
    
    def set_price(self, price: float) -> None:
        """Set the product price.
        
        Args:
            price: New product price in rubles. Must be non-negative.
        """
        if price >= 0:
            self.__price = price
    
    def set_category(self, category: str) -> None:
        """Set the product category.
        
        Args:
            category: New product category.
        """
        self.__category = category
    
    def __str__(self) -> str:
        """Return string representation of the product.
        
        Returns:
            Formatted string with product information.
        """
        return (f"{self.__name} | Штрих-код: {self.__barcode} | "
                f"Страна: {self.__country} | Цена: {self.__price:.2f} руб.")


class ShoppingCart:
    """Class representing a shopping cart for an online store.
    
    Attributes:
        __filename (str): Name of the file for storing cart data.
        __items (list[Product]): List of products in the cart.
        __total_price (float): Total price of all products in the cart.
    
    Notes:
        Cart data is automatically persisted to a JSON file.
    """
    
    def __init__(self, filename: str = "cart_data.json") -> None:
        """Initialize a shopping cart.
        
        Args:
            filename: Name of the file for storing cart data.
                     Defaults to "cart_data.json".
        """
        self.__filename: str = filename
        self.__items: list[Product] = []
        self.__total_price: float = 0.0
        self._load_from_file()
    
    def _load_from_file(self) -> None:
        """Load cart data from the JSON file.
        
        Restores products from their barcodes. If the file doesn't exist
        or is corrupted, initializes an empty cart.
        """
        if os.path.exists(self.__filename):
            try:
                with open(self.__filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.__items = []
                    for barcode in data.get("barcodes", []):
                        product = Product(barcode)
                        self.__items.append(product)
                    self._update_total_price()
            except (json.JSONDecodeError, FileNotFoundError):
                self.__items = []
                self.__total_price = 0.0
    
    def _save_to_file(self) -> None:
        """Save cart data to the JSON file.
        
        Only saves barcodes to allow product restoration on load.
        """
        data = {
            "barcodes": [item.get_barcode() for item in self.__items]
        }
        with open(self.__filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    
    def _update_total_price(self) -> None:
        """Recalculate the total price of all products in the cart."""
        self.__total_price = sum(
            item.get_price() or 0.0 for item in self.__items
        )
    
    def get_items(self) -> list[Product]:
        """Get a copy of the list of products in the cart.
        
        Returns:
            Copy of the internal list of products.
        """
        return self.__items.copy()
    
    def get_total_price(self) -> float:
        """Get the total price of all products in the cart.
        
        Returns:
            Total price in rubles.
        """
        return self.__total_price
    
    def get_item_count(self) -> int:
        """Get the number of products in the cart.
        
        Returns:
            Number of products in the cart.
        """
        return len(self.__items)
    
    def add_product(self, barcode: str) -> bool:
        """Add a product to the cart by its barcode.
        
        Args:
            barcode: Product barcode in EAN-13 standard (13 digits).
        
        Returns:
            True if the product was added successfully,
            False if the barcode was not found in the database.
        """
        if barcode not in PRODUCT_DB:
            return False
        
        product = Product(barcode)
        self.__items.append(product)
        self._update_total_price()
        self._save_to_file()
        return True
    
    def remove_product(self, index: int) -> bool:
        """Remove a product from the cart by its index (1-based).
        
        Args:
            index: Position of the product in the cart (starting from 1).
        
        Returns:
            True if the product was removed successfully,
            False if the index is out of range.
        """
        if 1 <= index <= len(self.__items):
            self.__items.pop(index - 1)
            self._update_total_price()
            self._save_to_file()
            return True
        return False
    
    def clear(self) -> None:
        """Remove all products from the cart."""
        self.__items = []
        self.__total_price = 0.0
        self._save_to_file()
    
    def __str__(self) -> str:
        """Return string representation of the shopping cart.
        
        Returns:
            Formatted string with cart contents and total price.
        """
        if not self.__items:
            return "Корзина пуста."
        
        result = "=== Содержимое корзины ===\n"
        for i, item in enumerate(self.__items, 1):
            result += f"{i}. {item}\n"
        result += f"\nИтого: {self.__total_price:.2f} руб."
        return result


def display_menu() -> None:
    """Display the main menu of the shopping cart application."""
    print("\n" + "=" * 50)
    print("          КОРЗИНА ИНТЕРНЕТ-МАГАЗИНА")
    print("=" * 50)
    print("1. Показать доступные товары")
    print("2. Добавить товар в корзину")
    print("3. Удалить товар из корзины")
    print("4. Посмотреть содержимое корзины")
    print("5. Очистить корзину")
    print("0. Выход")
    print("=" * 50)


def show_available_products() -> None:
    """Display all available products from the database."""
    print("\n--- Доступные товары ---")
    print(f"{'Штрих-код':<15} {'Название':<30} {'Страна':<15} {'Цена':<10}")
    print("-" * 70)
    for barcode, info in PRODUCT_DB.items():
        print(f"{barcode:<15} {info['name']:<30} {info['country']:<15} "
              f"{info['price']:<10.2f}")
    print("-" * 70)


def add_product_to_cart(cart: ShoppingCart) -> None:
    """Add a product to the cart by barcode input.
    
    Args:
        cart: ShoppingCart instance to add the product to.
    """
    print("\n--- Добавление товара в корзину ---")
    barcode = input("Введите штрих-код товара (13 цифр): ").strip()
    
    if len(barcode) != 13 or not barcode.isdigit():
        print("Ошибка: Штрих-код должен содержать 13 цифр!")
        return
    
    if cart.add_product(barcode):
        product_name = PRODUCT_DB.get(barcode, {}).get("name", "Неизвестный товар")
        print(f"Товар '{product_name}' успешно добавлен в корзину!")
    else:
        print("Ошибка: Товар с таким штрих-кодом не найден в базе!")


def remove_product_from_cart(cart: ShoppingCart) -> None:
    """Remove a product from the cart by index input.
    
    Args:
        cart: ShoppingCart instance to remove the product from.
    """
    print("\n--- Удаление товара из корзины ---")
    
    if cart.get_item_count() == 0:
        print("Корзина пуста! Нечего удалять.")
        return
    
    print(cart)
    print()
    
    try:
        index = int(input("Введите номер товара для удаления: "))
        if cart.remove_product(index):
            print("Товар успешно удалён из корзины!")
        else:
            print("Ошибка: Неверный номер товара!")
    except ValueError:
        print("Ошибка: Введите целое число!")


def view_cart(cart: ShoppingCart) -> None:
    """Display the contents of the shopping cart.
    
    Args:
        cart: ShoppingCart instance to view.
    """
    print("\n--- Содержимое корзины ---")
    print(cart)


def main() -> None:
    """Main function of the shopping cart application.
    
    Provides an interactive menu for managing the shopping cart.
    """
    cart = ShoppingCart("cart_data.json")
    
    print("Добро пожаловать в интернет-магазин!")
    
    while True:
        display_menu()
        choice = input("Выберите действие: ").strip()
        
        if choice == "1":
            show_available_products()
        elif choice == "2":
            add_product_to_cart(cart)
        elif choice == "3":
            remove_product_from_cart(cart)
        elif choice == "4":
            view_cart(cart)
        elif choice == "5":
            cart.clear()
            print("Корзина очищена!")
        elif choice == "0":
            print("Спасибо за покупки! До свидания!")
            break
        else:
            print("Ошибка: Неверный выбор! Попробуйте снова.")


if __name__ == "__main__":
    main()