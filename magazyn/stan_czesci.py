"""Bieżące ilości części w magazynie."""


class StanCzesci:
    """Przechowuje stan fizyczny i obsługuje przyjęcia dostaw."""

    def __init__(self) -> None:
        self._stan_fizyczny = 0

    @property
    def stan_fizyczny(self) -> int:
        """Zwraca fizyczną liczbę części w magazynie."""
        return self._stan_fizyczny

    def przyjmij_dostawe(self, ilosc: int) -> None:
        self._stan_fizyczny += ilosc
