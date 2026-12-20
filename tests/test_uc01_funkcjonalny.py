"""Test funkcjonalny UC-01: Wydaj część klientowi (pełny przepływ)."""

from datetime import datetime

from magazyn import Magazyn, Rezerwacja, StatusRezerwacji


STALA_DATA = datetime(2026, 12, 18, 14, 0)


def staly_zegar() -> datetime:
    """Zwraca zawsze tę samą datę, żeby historia była przewidywalna."""
    return STALA_DATA


def test_uc01_pelny_przeplyw_czesci_kontrolowanej():
    """
    Scenariusz UC-01:
    1. Przyjęcie dostawy części kontrolowanej
    2. Rezerwacja dla klienta
    3. Zgoda kierownika
    4. Magazynier wydaje część
    Na końcu: stan magazynu mniejszy + historia zawiera zgodę i wydanie.
    """
    # --- Arrange ---
    magazyn = Magazyn()
    numer = "KH-2041"
    ilosc = 2

    # 1. Przyjęcie dostawy części kontrolowanej
    magazyn.przyjmij_dostawe(numer, 10)
    stan_przed = magazyn.stan(numer)
    assert stan_przed == 10

    # 2. Rezerwacja dla klienta (część kontrolowana)
    rezerwacja = Rezerwacja(
        numer_czesci=numer,
        ilosc=ilosc,
        klient="Jan Kowalski",
        kontrolowana=True,
        sprzedawca="Ola",
        zegar=staly_zegar,
    )
    assert rezerwacja.status is StatusRezerwacji.CZEKA_NA_ZGODE

    # 3. Kierownik zatwierdza wydanie
    rezerwacja.zatwierdz("Kasia", "ZW/2026/118")
    assert rezerwacja.status is StatusRezerwacji.DO_WYDANIA

    # 4. Magazynier wydaje część
    rezerwacja.wydaj("Bartek")
    assert rezerwacja.status is StatusRezerwacji.WYDANA

    # Zmniejszamy stan magazynu (wydanie)
    magazyn.zmniejsz(numer, ilosc)

    # --- Assert końcowe ---
    # stan magazynu jest mniejszy
    assert magazyn.stan(numer) == stan_przed - ilosc
    assert magazyn.stan(numer) == 8

    # historia zawiera zgodę i wydanie
    opisy = [w.opis for w in rezerwacja.historia]
    assert any("Zgoda kierownika" in o for o in opisy)
    assert any("Część wydana klientowi" in o for o in opisy)

    # kto wykonał operacje
    assert any(w.kto == "Kasia" for w in rezerwacja.historia)
    assert any(w.kto == "Bartek" for w in rezerwacja.historia)