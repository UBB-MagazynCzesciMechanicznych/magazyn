import unittest

from magazyn import StanCzesci
from magazyn.bledy import NiedozwolonaOperacja


class TestStanCzesci(unittest.TestCase):
    def test_przyjecie_dostawy_zwieksza_stan_fizyczny(self):
        stan = StanCzesci()

        stan.przyjmij_dostawe(5)

        self.assertEqual(5, stan.stan_fizyczny)

    def test_rezerwacja_zmniejsza_stan_dostepny(self):
        stan = StanCzesci()
        stan.przyjmij_dostawe(5)

        stan.zarezerwuj(2)

        self.assertEqual(5, stan.stan_fizyczny)
        self.assertEqual(3, stan.stan_dostepny)

    def test_nie_mozna_zarezerwowac_wiecej_niz_dostepne(self):
        stan = StanCzesci()
        stan.przyjmij_dostawe(3)

        with self.assertRaises(NiedozwolonaOperacja):
            stan.zarezerwuj(4)

        self.assertEqual(0, stan.ilosc_zarezerwowana)
        self.assertEqual(3, stan.stan_dostepny)

    def test_anulowanie_rezerwacji_przywraca_stan_dostepny(self):
        stan = StanCzesci()
        stan.przyjmij_dostawe(5)
        stan.zarezerwuj(2)

        stan.anuluj_rezerwacje(2)

        self.assertEqual(0, stan.ilosc_zarezerwowana)
        self.assertEqual(5, stan.stan_dostepny)

    def test_wydanie_zmniejsza_stan_fizyczny_i_realizuje_rezerwacje(self):
        stan = StanCzesci()
        stan.przyjmij_dostawe(5)
        stan.zarezerwuj(2)

        stan.wydaj(2)

        self.assertEqual(3, stan.stan_fizyczny)
        self.assertEqual(0, stan.ilosc_zarezerwowana)
        self.assertEqual(3, stan.stan_dostepny)

    def test_anulowanie_nie_moze_zmniejszyc_rezerwacji_ponizej_zera(self):
        stan = StanCzesci()

        with self.assertRaises(NiedozwolonaOperacja):
            stan.anuluj_rezerwacje(1)

        self.assertEqual(0, stan.ilosc_zarezerwowana)
        self.assertEqual(0, stan.stan_dostepny)

    def test_wydanie_nie_moze_przekroczyc_zarezerwowanej_ilosci(self):
        stan = StanCzesci()
        stan.przyjmij_dostawe(5)
        stan.zarezerwuj(1)

        with self.assertRaises(NiedozwolonaOperacja):
            stan.wydaj(2)

        self.assertEqual(5, stan.stan_fizyczny)
        self.assertEqual(1, stan.ilosc_zarezerwowana)

    def test_ujemna_dostawa_nie_obniza_stanu_fizycznego(self):
        stan = StanCzesci()

        with self.assertRaises(ValueError):
            stan.przyjmij_dostawe(-1)

        self.assertEqual(0, stan.stan_fizyczny)

    def test_ujemna_rezerwacja_nie_moze_zwiekszyc_dostepnosci(self):
        stan = StanCzesci()
        stan.przyjmij_dostawe(3)

        with self.assertRaises(ValueError):
            stan.zarezerwuj(-1)

        self.assertEqual(0, stan.ilosc_zarezerwowana)
        self.assertEqual(3, stan.stan_dostepny)


if __name__ == "__main__":
    unittest.main()
