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
    """Jedna zmiana stanu w historii."""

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
        self._stan.zatwierdz(self, _tekst(kierownik, "kierownik"), _tekst(numer_dokumentu, "numer dokumentu"))

    def odrzuc(self, kierownik: str, powod: str) -> None:
        self._stan.odrzuc(self, _tekst(kierownik, "kierownik"), _tekst(powod, "powód"))

    def wydaj(self, magazynier: str) -> None:
        self._stan.wydaj(self, _tekst(magazynier, "magazynier"))

    def anuluj(self, kto: str, powod: str) -> None:
        self._stan.anuluj(self, _tekst(kto, "kto"), _tekst(powod, "powód"))

    @property
    def numer_czesci(self) -> str:
        return self._numer_czesci

    @property
    def ilosc(self) -> int:
        return self._ilosc

    @property
    def klient(self) -> str:
        return self._klient

    @property
    def kontrolowana(self) -> bool:
        return self._kontrolowana

    @property
    def numer_dokumentu(self) -> Optional[str]:
        return self._numer_dokumentu

    @property
    def historia(self) -> tuple[WpisHistorii, ...]:
        return tuple(self._historia)

    @property
    def status(self) -> StatusRezerwacji:
        return self._stan.status

    @property
    def stan(self) -> str:
        return self._stan.status.value

    @property
    def czeka_na_zgode(self) -> bool:
        return self._stan.czeka_na_zgode

    @property
    def na_liscie_do_wydania(self) -> bool:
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
        self._odmow("zatwierdzić")

    def odrzuc(self, rezerwacja: Rezerwacja, kierownik: str, powod: str) -> None:
        self._odmow("odrzucić")

    def wydaj(self, rezerwacja: Rezerwacja, magazynier: str) -> None:
        self._odmow("wydać")

    def anuluj(self, rezerwacja: Rezerwacja, kto: str, powod: str) -> None:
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
        rezerwacja._zmien_stan(Anulowana(), kto, f"Anulowano: {powod}")


class CzekaNaZgode(StanAktywny):
    """Część kontrolowana czeka na kierownika."""

    status = StatusRezerwacji.CZEKA_NA_ZGODE
    czeka_na_zgode = True

    def zatwierdz(self, rezerwacja: Rezerwacja, kierownik: str, numer_dokumentu: str) -> None:
        rezerwacja._zmien_stan(
            DoWydania(), kierownik, f"Zgoda kierownika, dokument {numer_dokumentu}.", numer_dokumentu
        )

    def odrzuc(self, rezerwacja: Rezerwacja, kierownik: str, powod: str) -> None:
        rezerwacja._zmien_stan(Anulowana(), kierownik, f"Odmowa wydania: {powod}")

    def _powod_odmowy(self) -> str:
        return "Najpierw potrzebna jest zgoda kierownika."


class DoWydania(StanAktywny):
    status = StatusRezerwacji.DO_WYDANIA
    na_liscie_do_wydania = True

    def wydaj(self, rezerwacja: Rezerwacja, magazynier: str) -> None:
        rezerwacja._zmien_stan(Wydana(), magazynier, "Część wydana klientowi.")

    def _powod_odmowy(self) -> str:
        return "Rezerwacja nie czeka na decyzję kierownika."


class Wydana(StanRezerwacji):
    status = StatusRezerwacji.WYDANA

    def _powod_odmowy(self) -> str:
        return "Część jest już wydana."


class Anulowana(StanRezerwacji):
    status = StatusRezerwacji.ANULOWANA

    def _powod_odmowy(self) -> str:
        return "Rezerwacja jest anulowana."
