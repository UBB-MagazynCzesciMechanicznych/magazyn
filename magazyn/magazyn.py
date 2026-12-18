"""stan magazynu  ilości części"""
from __future__ import annotations


class Magazyn:
    """Trzyma ilości części. Oddzielony od rezerwacji."""

    def __init__(self) -> None:
        self._stany: dict[str, int] = {}

    def stan(self, numer_czesci: str) -> int:
        return self._stany.get(numer_czesci, 0)

    def przyjmij_dostawe(self, numer_czesci: str, ilosc: int) -> None:
        if ilosc <= 0:
            raise ValueError("Ilość dostawy musi być > 0")
        self._stany[numer_czesci] = self.stan(numer_czesci) + ilosc

    def zmniejsz(self, numer_czesci: str, ilosc: int) -> None:
        aktualny = self.stan(numer_czesci)
        if ilosc > aktualny:
            raise ValueError(f"Brak wystarczającej ilości {numer_czesci}")
        self._stany[numer_czesci] = aktualny - ilosc