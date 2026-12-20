"""Bieżące ilości części w magazynie."""

from magazyn.bledy import NiedozwolonaOperacja


class StanCzesci:
    """Przechowuje stan fizyczny, dostępny i zarezerwowany części."""

    def __init__(self) -> None:
        """Tworzy pusty stan: zero sztuk, zero rezerwacji."""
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
        """Zwiększa stan fizyczny o przyjętą liczbę części."""
        self._sprawdz_dodatnia_ilosc(ilosc)
        self._zmien_stan_fizyczny(ilosc)

    def zarezerwuj(self, ilosc: int) -> None:
        """Rezerwuje podaną liczbę części."""
        self._sprawdz_dodatnia_ilosc(ilosc)
        self._sprawdz_dostepna_ilosc(ilosc)
        self._zmien_ilosc_rezerwacji(ilosc)

    def anuluj_rezerwacje(self, ilosc: int) -> None:
        """Zwalnia podaną liczbę zarezerwowanych części."""
        self._sprawdz_dodatnia_ilosc(ilosc)
        self._sprawdz_zarezerwowana_ilosc(ilosc)
        self._zmien_ilosc_rezerwacji(-ilosc)

    def wydaj(self, ilosc: int) -> None:
        """Wydaje zarezerwowaną liczbę części z magazynu."""
        self._sprawdz_dodatnia_ilosc(ilosc)
        self._sprawdz_zarezerwowana_ilosc(ilosc)
        self._zmien_stan_fizyczny(-ilosc)
        self._zmien_ilosc_rezerwacji(-ilosc)

    def _zmien_stan_fizyczny(self, zmiana: int) -> None:
        self._stan_fizyczny += zmiana

    def _zmien_ilosc_rezerwacji(self, zmiana: int) -> None:
        self._zarezerwowane += zmiana

    def _sprawdz_dostepna_ilosc(self, ilosc: int) -> None:
        if ilosc > self.stan_dostepny:
            raise NiedozwolonaOperacja("Brak wystarczającej liczby dostępnych części.")

    def _sprawdz_zarezerwowana_ilosc(self, ilosc: int) -> None:
        if ilosc > self.ilosc_zarezerwowana:
            raise NiedozwolonaOperacja("Ilość przekracza liczbę zarezerwowanych części.")

    @staticmethod
    def _sprawdz_dodatnia_ilosc(ilosc: int) -> None:
        if isinstance(ilosc, bool) or not isinstance(ilosc, int) or ilosc <= 0:
            raise ValueError("Ilość musi być dodatnią liczbą całkowitą.")
