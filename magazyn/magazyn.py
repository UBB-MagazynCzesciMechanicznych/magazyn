"""Stan magazynu: ilości części według numeru."""
from __future__ import annotations


class Magazyn:
    """Trzyma ilości części. Oddzielony od rezerwacji."""

    def __init__(self) -> None:
        """Tworzy pusty magazyn."""
        self._stany: dict[str, int] = {}

    def stan(self, numer_czesci: str) -> int:
        """Zwraca ilość części w magazynie.

        Args:
            numer_czesci: Numer katalogowy części.

        Returns:
            Liczba sztuk; 0, jeśli części nie ma w magazynie.
        """
        return self._stany.get(numer_czesci, 0)

    def przyjmij_dostawe(self, numer_czesci: str, ilosc: int) -> None:
        """Zwiększa stan części o przyjętą dostawę.

        Args:
            numer_czesci: Numer katalogowy części.
            ilosc: Liczba przyjętych sztuk.

        Raises:
            ValueError: Gdy ilość nie jest większa od zera.
        """
        if ilosc <= 0:
            raise ValueError("Ilość dostawy musi być > 0")
        self._stany[numer_czesci] = self.stan(numer_czesci) + ilosc

    def zmniejsz(self, numer_czesci: str, ilosc: int) -> None:
        """Zmniejsza stan części, np. po wydaniu klientowi.

        Args:
            numer_czesci: Numer katalogowy części.
            ilosc: Liczba sztuk do odjęcia.

        Raises:
            ValueError: Gdy w magazynie jest mniej sztuk niż ilość.
        """
        aktualny = self.stan(numer_czesci)
        if ilosc > aktualny:
            raise ValueError(f"Brak wystarczającej ilości {numer_czesci}")
        self._stany[numer_czesci] = aktualny - ilosc
