"""Rezerwacja części, wzorzec Stan (State)."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Callable, Optional

from magazyn.bledy import NiedozwolonaOperacja

Zegar = Callable[[], datetime]


class StatusRezerwacji(Enum):
    """Stały identyfikator stanu do testów."""

    CZEKA_NA_ZGODE = "Czeka na zgodę"
    DO_WYDANIA = "Do wydania"
    WYDANA = "Wydana"
    ANULOWANA = "Anulowana"


@dataclass(frozen=True)
class WpisHistorii:
    """Jedna zmiana stanu w historii.

    Attributes:
        z_stanu: Stan przed zmianą; None dla utworzenia rezerwacji.
        do_stanu: Stan po zmianie.
        kto: Osoba, która wykonała zmianę.
        kiedy: Data i godzina zmiany.
        opis: Krótki opis zmiany.
    """

    z_stanu: Optional[StatusRezerwacji]
    do_stanu: StatusRezerwacji
    kto: str
    kiedy: datetime
    opis: str


def _tekst(wartosc: object, pole: str) -> str:
    if not isinstance(wartosc, str) or not wartosc.strip():
        raise ValueError(f"Pole '{pole}' jest wymagane.")
    return wartosc.strip()


class Rezerwacja:
    """Kontekst: deleguje operacje do stanu."""

    def __init__(
        self,
        numer_czesci: str,
        ilosc: int,
        klient: str,
        kontrolowana: bool,
        sprzedawca: str,
        zegar: Zegar = datetime.now,
    ) -> None:
        """Tworzy rezerwację i zapisuje pierwszy wpis w historii.

        Część kontrolowana zaczyna w stanie "Czeka na zgodę",
        zwykła od razu w stanie "Do wydania".

        Args:
            numer_czesci: Numer katalogowy części.
            ilosc: Liczba rezerwowanych sztuk.
            klient: Nazwa klienta.
            kontrolowana: Czy wydanie wymaga zgody kierownika.
            sprzedawca: Osoba tworząca rezerwację.
            zegar: Funkcja zwracająca bieżący czas (w testach stały).

        Raises:
            ValueError: Gdy ilość nie jest dodatnią liczbą całkowitą,
                kontrolowana nie jest typu bool lub pole tekstowe jest puste.
        """
        if isinstance(ilosc, bool) or not isinstance(ilosc, int) or ilosc <= 0:
            raise ValueError("Ilość musi być liczbą całkowitą większą od zera.")
        if not isinstance(kontrolowana, bool):
            raise ValueError("Pole 'kontrolowana' musi być typu bool.")
        self._numer_czesci = _tekst(numer_czesci, "numer części")
        self._ilosc = ilosc
        self._klient = _tekst(klient, "klient")
        self._kontrolowana = kontrolowana
        self._numer_dokumentu: Optional[str] = None
        self._zegar = zegar
        self._historia: list[WpisHistorii] = []
        poczatkowy: StanRezerwacji = CzekaNaZgode() if kontrolowana else DoWydania()
        self._stan = poczatkowy
        self._dopisz(None, poczatkowy.status, _tekst(sprzedawca, "sprzedawca"), "Utworzono rezerwację.")

    def zatwierdz(self, kierownik: str, numer_dokumentu: str) -> None:
        """Kierownik zgadza się na wydanie części kontrolowanej.

        Args:
            kierownik: Osoba zatwierdzająca.
            numer_dokumentu: Numer dokumentu uprawniającego klienta.

        Raises:
            NiedozwolonaOperacja: Gdy rezerwacja nie czeka na zgodę.
            ValueError: Gdy pole tekstowe jest puste.
        """
        self._stan.zatwierdz(self, _tekst(kierownik, "kierownik"), _tekst(numer_dokumentu, "numer dokumentu"))

    def odrzuc(self, kierownik: str, powod: str) -> None:
        """Kierownik odmawia wydania; rezerwacja zostaje anulowana.

        Args:
            kierownik: Osoba odrzucająca.
            powod: Powód odmowy.

        Raises:
            NiedozwolonaOperacja: Gdy rezerwacja nie czeka na zgodę.
            ValueError: Gdy pole tekstowe jest puste.
        """
        self._stan.odrzuc(self, _tekst(kierownik, "kierownik"), _tekst(powod, "powód"))

    def wydaj(self, magazynier: str) -> None:
        """Magazynier wydaje część klientowi.

        Args:
            magazynier: Osoba wydająca część.

        Raises:
            NiedozwolonaOperacja: Gdy rezerwacja nie jest w stanie "Do wydania".
            ValueError: Gdy pole tekstowe jest puste.
        """
        self._stan.wydaj(self, _tekst(magazynier, "magazynier"))

    def anuluj(self, kto: str, powod: str) -> None:
        """Anuluje trwającą rezerwację.

        Args:
            kto: Osoba (lub system) anulująca rezerwację.
            powod: Powód anulowania.

        Raises:
            NiedozwolonaOperacja: Gdy rezerwacja jest już wydana lub anulowana.
            ValueError: Gdy pole tekstowe jest puste.
        """
        self._stan.anuluj(self, _tekst(kto, "kto"), _tekst(powod, "powód"))

    @property
    def numer_czesci(self) -> str:
        """Numer katalogowy zarezerwowanej części."""
        return self._numer_czesci

    @property
    def ilosc(self) -> int:
        """Liczba zarezerwowanych sztuk."""
        return self._ilosc

    @property
    def klient(self) -> str:
        """Nazwa klienta."""
        return self._klient

    @property
    def kontrolowana(self) -> bool:
        """Czy wydanie wymaga zgody kierownika."""
        return self._kontrolowana

    @property
    def numer_dokumentu(self) -> Optional[str]:
        """Numer dokumentu z zatwierdzenia; None przed zatwierdzeniem."""
        return self._numer_dokumentu

    @property
    def historia(self) -> tuple[WpisHistorii, ...]:
        """Kopia historii zmian stanu, od najstarszej."""
        return tuple(self._historia)

    @property
    def status(self) -> StatusRezerwacji:
        """Bieżący stan jako wartość wyliczenia."""
        return self._stan.status

    @property
    def stan(self) -> str:
        """Bieżący stan jako tekst, np. "Do wydania"."""
        return self._stan.status.value

    @property
    def czeka_na_zgode(self) -> bool:
        """Czy rezerwacja czeka na decyzję kierownika."""
        return self._stan.czeka_na_zgode

    @property
    def na_liscie_do_wydania(self) -> bool:
        """Czy magazynier może wydać część."""
        return self._stan.na_liscie_do_wydania

    @property
    def blokuje_stan(self) -> bool:
        """Czy zmniejsza stan dostępny części."""
        return self._stan.blokuje_stan

    # Tylko dla klas stanów.

    def _zmien_stan(self, nowy: StanRezerwacji, kto: str, opis: str, numer_dokumentu: Optional[str] = None) -> None:
        if numer_dokumentu is not None:
            self._numer_dokumentu = numer_dokumentu
        self._dopisz(self._stan.status, nowy.status, kto, opis)
        self._stan = nowy

    def _dopisz(self, z_stanu: Optional[StatusRezerwacji], do_stanu: StatusRezerwacji, kto: str, opis: str) -> None:
        self._historia.append(WpisHistorii(z_stanu, do_stanu, kto, self._zegar(), opis))


class StanRezerwacji(ABC):
    """Domyślnie każda operacja jest zabroniona."""

    status: StatusRezerwacji
    czeka_na_zgode: bool = False
    na_liscie_do_wydania: bool = False
    blokuje_stan: bool = False

    def zatwierdz(self, rezerwacja: Rezerwacja, kierownik: str, numer_dokumentu: str) -> None:
        """Obsługuje zatwierdzenie. Domyślnie odmawia.

        Raises:
            NiedozwolonaOperacja: Gdy stan nie pozwala na tę operację.
        """
        self._odmow("zatwierdzić")

    def odrzuc(self, rezerwacja: Rezerwacja, kierownik: str, powod: str) -> None:
        """Obsługuje odrzucenie. Domyślnie odmawia.

        Raises:
            NiedozwolonaOperacja: Gdy stan nie pozwala na tę operację.
        """
        self._odmow("odrzucić")

    def wydaj(self, rezerwacja: Rezerwacja, magazynier: str) -> None:
        """Obsługuje wydanie części. Domyślnie odmawia.

        Raises:
            NiedozwolonaOperacja: Gdy stan nie pozwala na tę operację.
        """
        self._odmow("wydać")

    def anuluj(self, rezerwacja: Rezerwacja, kto: str, powod: str) -> None:
        """Obsługuje anulowanie. Domyślnie odmawia.

        Raises:
            NiedozwolonaOperacja: Gdy stan nie pozwala na tę operację.
        """
        self._odmow("anulować")

    @abstractmethod
    def _powod_odmowy(self) -> str:
        ...

    def _odmow(self, operacja: str) -> None:
        raise NiedozwolonaOperacja(
            f"Nie można {operacja} rezerwacji w stanie '{self.status.value}'. {self._powod_odmowy()}"
        )


class StanAktywny(StanRezerwacji):
    """Trwająca rezerwacja, można ją anulować."""

    blokuje_stan = True

    def anuluj(self, rezerwacja: Rezerwacja, kto: str, powod: str) -> None:
        """Przenosi rezerwację do stanu "Anulowana"."""
        rezerwacja._zmien_stan(Anulowana(), kto, f"Anulowano: {powod}")


class CzekaNaZgode(StanAktywny):
    """Część kontrolowana czeka na kierownika."""

    status = StatusRezerwacji.CZEKA_NA_ZGODE
    czeka_na_zgode = True

    def zatwierdz(self, rezerwacja: Rezerwacja, kierownik: str, numer_dokumentu: str) -> None:
        """Zapisuje numer dokumentu i przenosi do stanu "Do wydania"."""
        rezerwacja._zmien_stan(
            DoWydania(), kierownik, f"Zgoda kierownika, dokument {numer_dokumentu}.", numer_dokumentu
        )

    def odrzuc(self, rezerwacja: Rezerwacja, kierownik: str, powod: str) -> None:
        """Przenosi rezerwację do stanu "Anulowana" z powodem odmowy."""
        rezerwacja._zmien_stan(Anulowana(), kierownik, f"Odmowa wydania: {powod}")

    def _powod_odmowy(self) -> str:
        return "Najpierw potrzebna jest zgoda kierownika."


class DoWydania(StanAktywny):
    """Część czeka na wydanie przez magazyniera."""

    status = StatusRezerwacji.DO_WYDANIA
    na_liscie_do_wydania = True

    def wydaj(self, rezerwacja: Rezerwacja, magazynier: str) -> None:
        """Przenosi rezerwację do stanu "Wydana"."""
        rezerwacja._zmien_stan(Wydana(), magazynier, "Część wydana klientowi.")

    def _powod_odmowy(self) -> str:
        return "Rezerwacja nie czeka na decyzję kierownika."


class Wydana(StanRezerwacji):
    """Stan końcowy: część wydana, żadna operacja nie jest dozwolona."""

    status = StatusRezerwacji.WYDANA

    def _powod_odmowy(self) -> str:
        return "Część jest już wydana."


class Anulowana(StanRezerwacji):
    """Stan końcowy: rezerwacja anulowana, żadna operacja nie jest dozwolona."""

    status = StatusRezerwacji.ANULOWANA

    def _powod_odmowy(self) -> str:
        return "Rezerwacja jest anulowana."
