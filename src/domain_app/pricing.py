from abc import ABC, abstractmethod

from .value_objects import Money


class DiscountPolicy(ABC):
    def __init__(self, label: str) -> None:
        self.label = label

    @abstractmethod
    def apply(self, total: Money) -> Money:
        """Обчислює суму до сплати."""


class NoDiscount(DiscountPolicy):
    def __init__(self) -> None:
        super().__init__("Без знижки")

    def apply(self, total: Money) -> Money:
        return total


class PercentageDiscount(DiscountPolicy):
    def __init__(self, percent: int) -> None:
        if type(percent) is not int or not 0 <= percent <= 100:
            raise ValueError("Неприпустима знижка")
        super().__init__(f"Знижка {percent} %")
        self._percent = percent

    def apply(self, total: Money) -> Money:
        return total.discounted(self._percent)
