"""Перетворення запису з каталогу в об’єкти магазину."""

from decimal import Decimal
from typing import TypedDict

from .models import Category, InventoryItem, Product
from .value_objects import Money


class ProductData(TypedDict):
    id: int
    name: str
    category: str
    price: str
    quantity: int


def from_data(data: ProductData) -> InventoryItem:
    category = Category(data["category"].strip())
    price = Money(Decimal(data["price"]))
    product = Product(data["id"], data["name"].strip(), category, price)
    return InventoryItem(product, data["quantity"])
