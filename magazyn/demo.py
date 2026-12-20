"""Demo wzorca Stan. Uruchom: python -m magazyn.demo"""

import sys

from magazyn import NiedozwolonaOperacja, Rezerwacja


def pokaz(rezerwacja: Rezerwacja) -> None:
    """Wypisuje bieżący stan rezerwacji."""
    print(f"  Stan: {rezerwacja.stan}, na liście do wydania: {rezerwacja.na_liscie_do_wydania}")


def sprobuj(opis: str, operacja) -> None:
    """Wykonuje operację i wypisuje, czy się udała.

    Args:
        opis: Opis operacji do wypisania.
        operacja: Funkcja bez argumentów do wywołania.
    """
    try:
        operacja()
        print(f"  OK: {opis}")
    except NiedozwolonaOperacja as blad:
        print(f"  ODMOWA: {opis}. {blad}")


def wypisz_historie(rezerwacja: Rezerwacja) -> None:
    """Wypisuje wszystkie zmiany stanu rezerwacji."""
    print("  Historia:")
    for wpis in rezerwacja.historia:
        z_stanu = wpis.z_stanu.value if wpis.z_stanu else "start"
        kiedy = wpis.kiedy.strftime("%H:%M")
        print(f"    {kiedy} {z_stanu} -> {wpis.do_stanu.value} ({wpis.kto}): {wpis.opis}")


def scenariusz_zwykla_czesc() -> None:
    """Scenariusz 1: zwykła część wydana bez zgody kierownika."""
    print("1. Zwykła część: klocki hamulcowe do ambulansu")
    r = Rezerwacja("KH-2041", 4, "Pogotowie Ratunkowe", kontrolowana=False, sprzedawca="Ola")
    pokaz(r)
    sprobuj("magazynier wydaje część", lambda: r.wydaj("Bartek"))
    pokaz(r)
    sprobuj("ponowne wydanie tej samej rezerwacji", lambda: r.wydaj("Bartek"))
    print()


def scenariusz_czesc_kontrolowana() -> None:
    """Scenariusz 2: część kontrolowana wydana po zgodzie kierownika."""
    print("2. Część kontrolowana: filtr do wozu opancerzonego")
    r = Rezerwacja("WO-77-F", 1, "Jednostka 1234", kontrolowana=True, sprzedawca="Ola")
    pokaz(r)
    sprobuj("magazynier wydaje bez zgody", lambda: r.wydaj("Bartek"))
    sprobuj("kierownik zatwierdza po sprawdzeniu dokumentu", lambda: r.zatwierdz("Kasia", "ZW/2026/118"))
    pokaz(r)
    sprobuj("magazynier wydaje część", lambda: r.wydaj("Bartek"))
    pokaz(r)
    wypisz_historie(r)
    print()


def scenariusz_odmowa() -> None:
    """Scenariusz 3: kierownik odrzuca wydanie części kontrolowanej."""
    print("3. Odmowa: łopata wirnika śmigłowca bez dokumentów")
    r = Rezerwacja("SM-310-L", 1, "Firma XYZ", kontrolowana=True, sprzedawca="Ola")
    sprobuj("kierownik odrzuca wydanie", lambda: r.odrzuc("Kasia", "Brak dokumentu uprawniającego."))
    pokaz(r)
    sprobuj("magazynier próbuje wydać", lambda: r.wydaj("Bartek"))
    print()


def scenariusz_pusta_polka() -> None:
    """Scenariusz 4: rezerwacja anulowana, bo części nie ma na półce."""
    print("4. Wyjątek: pusta półka przy pobieraniu")
    r = Rezerwacja("PR-500-P", 1, "Jan Kowalski", kontrolowana=False, sprzedawca="Ola")
    print("  Kierownik Kasia koryguje stan, system anuluje rezerwację.")
    sprobuj("anulowanie po korekcie stanu", lambda: r.anuluj("System", "Brak na półce, stan skorygowany."))
    pokaz(r)
    print(f"  Blokuje stan dostępny: {r.blokuje_stan}")
    print()


def main() -> None:
    """Uruchamia wszystkie scenariusze demo po kolei."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    scenariusz_zwykla_czesc()
    scenariusz_czesc_kontrolowana()
    scenariusz_odmowa()
    scenariusz_pusta_polka()


if __name__ == "__main__":
    main()
