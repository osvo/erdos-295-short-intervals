"""A rational check of the coefficient in the 3/7 short-interval argument.
Requires Python 3.9+ and the standard library. Uses no floating point.
"""
from fractions import Fraction as Q


def log_bounds(r):
    """Four terms of log(r)=2*atanh(z) and a geometric tail."""
    if r < 1:
        raise ValueError("expected r >= 1")
    z = (r - 1) / (r + 1)
    first = sum(2 * z**j / j for j in (1, 3, 5, 7))
    return first, first + 2 * z**9 / (9 * (1 - z*z))


def scaled(x):
    """Floor after scaling by 10^9, for readable and exact reporting."""
    return 10**9 * x.numerator // x.denominator


def verify():
    t = Q(3, 7)
    A = 4*t - 1
    s, cut, end = 2*A/3, 9*t/8, (7*t-1)/4
    b = 1-t + Q(1, 10**6)
    assert s == Q(10, 21) and cut == Q(27, 56) and end == Q(1, 2)
    assert t < s < cut < end < b < A
    assert b - (1-t)/2 < t and 2*t < 1
    assert 2*end <= A+t and 4*end <= 3*t+A
    assert 4*3*(s-t) > s and 3*(s-t) > (A-s)/2
    assert 3*(cut-t) == cut/3
    start = s + 2*A*log_bounds((A-s)/(A-b))[1] - 2*(b-s)
    deductions = []
    for lo, hi, k in [(s, cut, 3), (cut, end, 2)]:
        u = (lo + hi) / 2
        R, a = A-u, 3*(u-t)
        f = log_bounds(R/a)[0]
        g = log_bounds(R*(u-a)/(a*(u-R)))[0]
        low = (hi-lo)/k * (2*lo/(A-lo)*f + (k-1)*g)
        deductions.append(low)
        print(f"k={k}: midpoint ratios {R/a}, {R*(u-a)/(a*(u-R))}")
        print(f"deduction {k} >= {scaled(low)} / 10^9")
    upper = start-sum(deductions)
    print(f"before deductions < {1+scaled(start)} / 10^9")
    print(f"coefficient < {1+scaled(upper)} / 10^9")
    assert start < Q(1015474,10**6)
    assert sum(deductions) > Q(15515,10**6)
    assert upper < Q(99996, 10**5)


if __name__ == "__main__":
    verify()
