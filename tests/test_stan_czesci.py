import unittest

from magazyn import StanCzesci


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


if __name__ == "__main__":
    unittest.main()
