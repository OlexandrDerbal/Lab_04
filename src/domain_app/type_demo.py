"""Три приклади для статичного аналізу."""

from .main import make_catalog
from .models import Product
from .repositories import InMemoryRepository

customer_id: int = 1


def total() -> int:
    return 100


repository = InMemoryRepository[Product]()
repository.add(make_catalog().get(1).product)
