from typing import Generic

from .protocols import T


class InMemoryRepository(Generic[T]):
    def __init__(self) -> None:
        self._items: dict[int, T] = {}

    def add(self, item: T) -> None:
        if item.id in self._items:
            raise ValueError("Код уже існує")
        self._items[item.id] = item

    def get(self, code: int) -> T:
        return self._items[code]

    def all(self) -> tuple[T, ...]:
        return tuple(self._items.values())
