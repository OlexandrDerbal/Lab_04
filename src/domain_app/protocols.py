from typing import Protocol, TypeVar, runtime_checkable


class Identified(Protocol):
    @property
    def id(self) -> int: ...


T = TypeVar("T", bound=Identified)


@runtime_checkable
class Repository(Protocol[T]):
    def add(self, item: T) -> None: ...
    def get(self, code: int) -> T: ...
    def all(self) -> tuple[T, ...]: ...


class Notifier(Protocol):
    def send(self, message: str) -> None: ...
