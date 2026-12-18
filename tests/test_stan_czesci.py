import unittest

from magazyn import StanCzesci


class TestStanCzesci(unittest.TestCase):
    def test_przyjecie_dostawy_zwieksza_stan_fizyczny(self):
        stan = StanCzesci()

        stan.przyjmij_dostawe(5)

        self.assertEqual(5, stan.stan_fizyczny)


if __name__ == "__main__":
    unittest.main()
