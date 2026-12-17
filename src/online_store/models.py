"""Модель товару."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Product:
    name: str
    category: str
    price: Decimal
    quantity: int

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.category.strip():
            raise ValueError("Назва й категорія обов’язкові.")
        if not self.price.is_finite() or self.price < 0:
            raise ValueError("Ціна має бути невід’ємною.")
        exponent = self.price.as_tuple().exponent
        if not isinstance(exponent, int) or exponent < -2:
            raise ValueError("Укажіть ціну з точністю до копійок.")
        if type(self.quantity) is not int or self.quantity < 0:
            raise ValueError("Кількість має бути цілою та невід’ємною.")
