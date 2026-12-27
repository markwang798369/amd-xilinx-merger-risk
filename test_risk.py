import unittest
from risk import pnl, simulate

class RiskTests(unittest.TestCase):
    def test_hedge(self):
        for price in (55, 100, 160):
            self.assertAlmostEqual(pnl(True, price), 5.34)

    def test_break(self):
        self.assertAlmostEqual(pnl(False, 100), -42)
        self.assertLess(pnl(False, 130), pnl(False, 100))

    def test_expectation(self):
        avg, tail = simulate(.9)
        self.assertAlmostEqual(avg, .9*5.34-.1*42, delta=.25)
        self.assertLess(tail, avg)
