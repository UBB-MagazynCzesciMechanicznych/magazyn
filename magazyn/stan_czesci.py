"""Bieżące ilości części w magazynie."""


class StanCzesci:
    """Przechowuje stan fizyczny i obsługuje przyjęcia dostaw."""

    def __init__(self) -> None:
        self._stan_fizyczny = 0
        self._zarezerwowane = 0

    @property
    def stan_fizyczny(self) -> int:
        """Zwraca fizyczną liczbę części w magazynie."""
        return self._stan_fizyczny

    @property
    def stan_dostepny(self) -> int:
        return self._stan_fizyczny - self._zarezerwowane

    def przyjmij_dostawe(self, ilosc: int) -> None:
        self._stan_fizyczny += ilosc

    def zarezerwuj(self, ilosc: int) -> None:
        self._zarezerwowane += ilosc
