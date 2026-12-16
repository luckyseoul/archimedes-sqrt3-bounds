"""Independent check of the Archimedes models (exact rationals, integer square roots)."""
from fractions import Fraction as F
from math import isqrt, floor, ceil, gcd

def floor_sqrt_frac(x, d):
    """largest k with k/d < sqrt(x) strictly, x Fraction >0"""
    # k/d < sqrt(x)  <=> k^2 < x d^2 (k>=0)
    t = x * d * d  # need k^2 < t
    k = isqrt(t.numerator // t.denominator)
    while F(k*k) >= t: k -= 1
    while F((k+1)**2) < t: k += 1
    return F(k, d)

def ceil_sqrt_frac(x, d):
    """smallest k with k/d > sqrt(x) strictly"""
    t = x * d * d
    k = isqrt(t.numerator // t.denominator)
    while F(k*k) <= t: k += 1
    while k > 0 and F((k-1)**2) > t: k -= 1
    return F(k, d)

def J(z): return (z - 1/z) / 2
# ---- outer polygon
target = F(96 * 7, 22)          # need a3/q > 96*7/22  (pi < 96/v3 < 22/7)
cut = J(J(J(target))) - 2       # need cut < p/q < sqrt 3
cands = []
for q in range(1, 154):
    lo = floor(cut * q) + 1
    hi = isqrt(3 * q * q)
    for p in range(lo, hi + 1):
        if F(p, q) > cut and p * p < 3 * q * q: cands.append((p, q))
print("outer candidates:", cands)
def outer(p, q, dens):
    a = F(2 * q + p)
    adds = []
    for _ in range(3):
        best = max((floor_sqrt_frac(a * a + q * q, d) for d in dens))
        adds.append(best); a += best
    return a, adds
for p, q in cands:
    a8, ad8 = outer(p, q, [8])
    a14, _ = outer(p, q, range(1, 15))
    print(f"{p}/{q}: eighths final {a8}, adds {[str(x) for x in ad8]}, ok={a8 > target*q};  d<=14 final {a14}, ok={a14 > target*q}")
a15, ad15 = outer(168, 97, range(1, 16)); print("168/97 with d<=15:", a15, [str(x) for x in ad15], a15 > target * 97)
a, _ = outer(265, 153, [8]); print("265/153 margin in units of a:", float(a - target * 153))

# ---- inner polygon
C = F(96 * 71, 223)
def finish_ok(x):
    Bq = C * C / 2 - 1 - x * x
    return Bq > 0 and Bq * Bq > x * x * (1 + x * x)
M = F(7629, 500); assert not finish_ok(M)
L1 = J(M); L0 = J(J(M)) - 2
starts = [(p, q) for q in range(1, 781) for p in range(isqrt(3*q*q) + 1, floor(L0 * q) + 1) if gcd(p, q) == 1 and F(p, q) < L0 and p*p > 3*q*q]
print("reduced upper bounds through 780 below cutoff:", len(starts))
def steps(a, b, dmax, L):
    out = set()
    for d in range(1, dmax + 1):
        kmin = a * d + isqrt(d * d * (a * a + b * b)) + 1
        k = kmin
        while F(k, b * d) < L:
            r = F(k, b * d)
            if r.denominator < b: out.add(r)
            k += 1
    return out
def inner(dmax1, dmax2, qmax=780):
    sols = []
    for p, q in sorted(starts, key=lambda t: t[1]):
        if q > qmax: continue
        v0 = F(2 * q + p, q)
        for v1 in steps(v0.numerator, v0.denominator, dmax1, L1):
            for v2 in steps(v1.numerator, v1.denominator, dmax2, M):
                if finish_ok(v2): sols.append((F(p, q), v1, v2))
    return sols
s = inner(8, 32)
best_q = min(t[0].denominator for t in s)
print("d1<=8,d2<=32: min q", best_q, sorted({(str(a), str(b)) for a, b, c in s if a.denominator == best_q}),
      "v2 list:", sorted({str(c) for a, b, c in s if a.denominator == best_q}, key=lambda z: F(z)))
# ninths in the first step
global_starts = starts
s9 = inner(9, 32); print("d1<=9: min q", min(t[0].denominator for t in s9))
s33 = inner(8, 33); print("d2<=33: min q", min(t[0].denominator for t in s33), [tuple(map(str, t)) for t in s33 if t[0].denominator == min(u[0].denominator for u in s33)][:3])
print("362^2-3*209^2 =", 362**2 - 3*209**2, F(780*9+7268, 9*209), F(752*2+1517, 2*99))
# historical finish
print(1007**2 + 66**2 < (1009 + F(1,6))**2, (2016 + F(1,6))**2 + 66**2 < (2017 + F(1,4))**2, 2017 + F(1,4) < 66 * C)
