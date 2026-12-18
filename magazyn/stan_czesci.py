from magazyn.bledy import NiedozwolonaOperacja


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
        """Zwraca fizyczną liczbę części pomniejszoną o rezerwacje."""
        return self.stan_fizyczny - self.ilosc_zarezerwowana

    @property
    def ilosc_zarezerwowana(self) -> int:
        """Zwraca łączną liczbę zarezerwowanych części."""
        return self._zarezerwowane

    def przyjmij_dostawe(self, ilosc: int) -> None:
        self._stan_fizyczny += ilosc

    def zarezerwuj(self, ilosc: int) -> None:
        """Rezerwuje podaną liczbę części."""
        if ilosc > self.stan_dostepny:
            raise NiedozwolonaOperacja("Brak wystarczającej liczby dostępnych części.")
        self._zarezerwowane += ilosc
