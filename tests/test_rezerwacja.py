"""Testy jednostkowe wzorca Stan (etap 2)."""

from datetime import datetime

import pytest

from magazyn import NiedozwolonaOperacja, Rezerwacja, StatusRezerwacji

STALA_DATA = datetime(2026, 12, 18, 10, 30)


def stały_zegar() -> datetime:
    """Zwraca zawsze tę samą datę, żeby historia była przewidywalna."""
    return STALA_DATA


def nowa_rezerwacja(kontrolowana: bool = False) -> Rezerwacja:
    """Tworzy przykładową rezerwację części KH-2041 dla testów."""
    return Rezerwacja("KH-2041", 2, "Jan Kowalski", kontrolowana, "Ola", zegar=stały_zegar)


# --- stan początkowy ---


def test_zwykla_czesc_zaczyna_w_stanie_do_wydania():
    """Zwykła część od razu trafia na listę do wydania."""
    # Arrange, Act
    r = nowa_rezerwacja(kontrolowana=False)

    # Assert
    assert r.status is StatusRezerwacji.DO_WYDANIA
    assert r.na_liscie_do_wydania is True
    assert r.czeka_na_zgode is False


def test_czesc_kontrolowana_zaczyna_w_stanie_czeka_na_zgode():
    """Część kontrolowana zaczyna od czekania na zgodę kierownika."""
    # Arrange, Act
    r = nowa_rezerwacja(kontrolowana=True)

    # Assert
    assert r.status is StatusRezerwacji.CZEKA_NA_ZGODE
    assert r.czeka_na_zgode is True
    assert r.na_liscie_do_wydania is False


# --- poprawne przejścia ---


def test_zatwierdzenie_zapisuje_dokument_i_przenosi_do_wydania():
    """Zgoda kierownika zapisuje numer dokumentu i zmienia stan na "Do wydania"."""
    # Arrange
    r = nowa_rezerwacja(kontrolowana=True)

    # Act
    r.zatwierdz("Kasia", "ZW/2026/118")

    # Assert
    assert r.status is StatusRezerwacji.DO_WYDANIA
    assert r.numer_dokumentu == "ZW/2026/118"


def test_odrzucenie_anuluje_rezerwacje_i_zwalnia_stan():
    """Odmowa kierownika anuluje rezerwację i przestaje blokować stan."""
    # Arrange
    r = nowa_rezerwacja(kontrolowana=True)

    # Act
    r.odrzuc("Kasia", "Brak dokumentu uprawniającego.")

    # Assert
    assert r.status is StatusRezerwacji.ANULOWANA
    assert r.blokuje_stan is False


def test_wydanie_zwyklej_czesci_konczy_rezerwacje():
    """Wydanie zwykłej części kończy rezerwację w stanie "Wydana"."""
    # Arrange
    r = nowa_rezerwacja()

    # Act
    r.wydaj("Bartek")

    # Assert
    assert r.status is StatusRezerwacji.WYDANA
    assert r.blokuje_stan is False


def test_anulowanie_po_pustej_polce_zwalnia_stan():
    """Anulowanie po pustej półce zwalnia zablokowany stan."""
    # Arrange
    r = nowa_rezerwacja()

    # Act
    r.anuluj("System", "Brak na półce, stan skorygowany.")

    # Assert
    assert r.status is StatusRezerwacji.ANULOWANA
    assert r.blokuje_stan is False


# --- sytuacje błędne ---


def test_wydanie_czesci_kontrolowanej_bez_zgody_jest_zabronione():
    """Części kontrolowanej nie można wydać bez zgody kierownika."""
    # Arrange
    r = nowa_rezerwacja(kontrolowana=True)

    # Act, Assert
    with pytest.raises(NiedozwolonaOperacja):
        r.wydaj("Bartek")


def test_ponowne_wydanie_jest_zabronione():
    """Tej samej rezerwacji nie można wydać drugi raz."""
    # Arrange
    r = nowa_rezerwacja()
    r.wydaj("Bartek")

    # Act, Assert
    with pytest.raises(NiedozwolonaOperacja):
        r.wydaj("Bartek")


def test_anulowanej_rezerwacji_nie_mozna_wydac():
    """Anulowanej rezerwacji nie można wydać."""
    # Arrange
    r = nowa_rezerwacja()
    r.anuluj("Ola", "Klient zrezygnował.")

    # Act, Assert
    with pytest.raises(NiedozwolonaOperacja):
        r.wydaj("Bartek")


def test_zatwierdzenie_zwyklej_czesci_jest_zabronione():
    """Zwykłej części nie można zatwierdzać, bo nie czeka na zgodę."""
    # Arrange
    r = nowa_rezerwacja(kontrolowana=False)

    # Act, Assert
    with pytest.raises(NiedozwolonaOperacja):
        r.zatwierdz("Kasia", "ZW/2026/118")


def test_odmowa_operacji_nie_zmienia_stanu_ani_historii():
    """Zabroniona operacja nie zmienia stanu ani historii."""
    # Arrange
    r = nowa_rezerwacja(kontrolowana=True)
    historia_przed = r.historia

    # Act
    with pytest.raises(NiedozwolonaOperacja):
        r.wydaj("Bartek")

    # Assert
    assert r.status is StatusRezerwacji.CZEKA_NA_ZGODE
    assert r.historia == historia_przed


# --- przypadki brzegowe danych ---


@pytest.mark.parametrize("ilosc", [0, -1, True, 1.5, "2"])
def test_niepoprawna_ilosc_rzuca_blad(ilosc):
    """Ilość musi być dodatnią liczbą całkowitą (bez bool, float, tekstu)."""
    # Arrange, Act, Assert
    with pytest.raises(ValueError):
        Rezerwacja("KH-2041", ilosc, "Jan Kowalski", False, "Ola")


def test_ilosc_jeden_jest_poprawna():
    """Najmniejsza poprawna ilość to 1."""
    # Arrange, Act
    r = Rezerwacja("KH-2041", 1, "Jan Kowalski", False, "Ola")

    # Assert
    assert r.ilosc == 1


@pytest.mark.parametrize("numer", ["", "   ", None])
def test_pusty_numer_czesci_rzuca_blad(numer):
    """Pusty lub brakujący numer części jest odrzucany."""
    # Arrange, Act, Assert
    with pytest.raises(ValueError):
        Rezerwacja(numer, 1, "Jan Kowalski", False, "Ola")


@pytest.mark.parametrize("autor", ["", "   "])
def test_pusty_autor_operacji_rzuca_blad(autor):
    """Operacja bez podanego wykonawcy jest odrzucana."""
    # Arrange
    r = nowa_rezerwacja()

    # Act, Assert
    with pytest.raises(ValueError):
        r.wydaj(autor)


def test_pusty_numer_dokumentu_rzuca_blad_przed_zmiana_stanu():
    """Pusty numer dokumentu jest odrzucany, a stan się nie zmienia."""
    # Arrange
    r = nowa_rezerwacja(kontrolowana=True)

    # Act
    with pytest.raises(ValueError):
        r.zatwierdz("Kasia", "  ")

    # Assert
    assert r.status is StatusRezerwacji.CZEKA_NA_ZGODE


# --- historia ---


def test_historia_zapisuje_kazda_zmiane_z_autorem_i_data():
    """Historia zapisuje każdą zmianę z autorem i datą."""
    # Arrange
    r = nowa_rezerwacja(kontrolowana=True)

    # Act
    r.zatwierdz("Kasia", "ZW/2026/118")
    r.wydaj("Bartek")

    # Assert
    autorzy = [wpis.kto for wpis in r.historia]
    assert autorzy == ["Ola", "Kasia", "Bartek"]
    assert all(wpis.kiedy == STALA_DATA for wpis in r.historia)
    assert r.historia[-1].do_stanu is StatusRezerwacji.WYDANA


def test_historii_nie_da_sie_zmienic_z_zewnatrz():
    """Historii nie da się zmienić z zewnątrz klasy."""
    # Arrange
    r = nowa_rezerwacja()

    # Act, Assert
    with pytest.raises(AttributeError):
        r.historia.append("fałszywy wpis")
    assert len(r.historia) == 1
