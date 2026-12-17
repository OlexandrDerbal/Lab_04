"""Грошові суми в гривнях."""

from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP


@dataclass(frozen=True, slots=True, order=True)
class Money:
    amount: Decimal

    def __post_init__(self) -> None:
        value = self.amount
        if not value.is_finite() or value < 0:
            raise ValueError("Сума має бути невід’ємною і скінченною")
        if value != value.quantize(Decimal("0.01")):
            raise ValueError("Сума має бути точною до копійки")

    def __add__(self, other: "Money") -> "Money":
        return Money(self.amount + other.amount)

    def __mul__(self, units: int) -> "Money":
        if type(units) is not int or units < 0:
            raise ValueError("Хибна кількість")
        return Money(self.amount * units)

    def discounted(self, percent: int) -> "Money":
        if type(percent) is not int or not 0 <= percent <= 100:
            raise ValueError("Знижка має бути від 0 до 100 %")
        value = self.amount * (100 - percent) / 100
        return Money(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

    def __str__(self) -> str:
        return f"{self.amount:.2f} грн"


ZERO = Money(Decimal("0"))
