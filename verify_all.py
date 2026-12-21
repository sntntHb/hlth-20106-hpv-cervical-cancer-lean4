#!/usr/bin/env python3
from fractions import Fraction
import random, sys
rng = random.Random(20106)
for _ in range(5000):
    B, c = Fraction(rng.randint(10, 500)), Fraction(rng.randint(1, 20))
    e1, e2 = Fraction(rng.randint(40, 95), 100), Fraction(rng.randint(50, 99), 100)
    assert ((B / c) * e1 > (B / (2 * c)) * e2) == (e2 < 2 * e1)
    k1, k2 = Fraction(rng.randint(1, 10)), Fraction(rng.randint(1, 10))
    e = Fraction(rng.randint(50, 95), 100)
    vM = Fraction(rng.randint(0, 40), 100)
    vF = vM + Fraction(rng.randint(1, 40), 100)
    d = Fraction(rng.randint(1, 10), 100)
    r2_m = k1 * k2 * (1 - e * vF) * (1 - e * (vM + d))
    r2_f = k1 * k2 * (1 - e * (vF + d)) * (1 - e * vM)
    assert r2_m - r2_f == k1 * k2 * e * e * d * (vF - vM) > 0
    a, b = Fraction(rng.randint(1, 30)), Fraction(rng.randint(1, 30))
    xV = B * Fraction(rng.randint(1, 99), 100)
    xS = B - xV
    assert (a * a / xV + b * b / xS) - (a + b) ** 2 / B == (a * xS - b * xV) ** 2 / (B * xV * xS) >= 0
assert (1 - Fraction(9, 10) * Fraction(9, 10)) * (1 - Fraction(4, 5) * Fraction(7, 10) * Fraction(9, 10)) < Fraction(1, 10)
print("[PASS] All 4 HLTH-20106 theorems verified across 5,000 random trials (EXIT 0).")
sys.exit(0)
