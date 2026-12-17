"""Товари, склад та кошик."""

from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import ClassVar

from .value_objects import ZERO, Money


class StockError(ValueError):
    """Помилка зміни залишку."""


class InsufficientStock(StockError):
    """Запитано забагато одиниць."""


@dataclass(frozen=True, slots=True)
class Category:
    name: str

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Порожня категорія")


@dataclass(frozen=True, slots=True)
class Product:
    id: int
    name: str
    category: Category
    price: Money

    def __post_init__(self) -> None:
        if type(self.id) is not int or self.id <= 0 or not self.name.strip():
            raise ValueError("Некоректний код або назва товару")


@dataclass(frozen=True, slots=True)
class Customer:
    id: int
    name: str


class InventoryItem:
    def __init__(self, product: Product, quantity: int) -> None:
        self._product = product
        self.quantity = quantity

    @property
    def product(self) -> Product:
        return self._product

    @property
    def id(self) -> int:
        return self.product.id

    @property
    def quantity(self) -> int:
        return self._quantity

    @quantity.setter
    def quantity(self, value: int) -> None:
        if type(value) is not int or value < 0:
            raise StockError("Кількість має бути цілою та невід’ємною")
        self._quantity = value

    @property
    def value(self) -> Money:
        return self.product.price * self.quantity


@dataclass(frozen=True, slots=True)
class CartItem:
    product: Product
    units: int

    def __post_init__(self) -> None:
        if type(self.units) is not int or self.units <= 0:
            raise ValueError("Кількість у кошику має бути додатною")


@dataclass
class Cart:
    customer: Customer
    _lines: dict[int, CartItem] = field(default_factory=dict, init=False)
    currency: ClassVar[str] = "UAH"

    def add(self, product: Product, units: int) -> None:
        if type(units) is not int or units <= 0:
            raise ValueError("Укажіть додатну цілу кількість")
        old = self._lines.get(product.id)
        if old is not None:
            if old.product != product:
                raise ValueError("Один код належить різним товарам")
            units += old.units
        self._lines[product.id] = CartItem(product, units)

    def __iter__(self) -> Iterator[CartItem]:
        return iter(self._lines.values())

    def __len__(self) -> int:
        return len(self._lines)

    def __contains__(self, code: object) -> bool:
        return code in self._lines

    def __getitem__(self, code: int) -> CartItem:
        return self._lines[code]

    @property
    def total(self) -> Money:
        return sum((x.product.price * x.units for x in self), ZERO)

    def clear(self) -> None:
        self._lines.clear()
