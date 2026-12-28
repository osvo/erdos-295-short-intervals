"""Finite stress tests for identities in the paper. These are not asymptotic proofs."""
from fractions import Fraction as Q
from math import comb, isqrt, lcm


def prime_flags(n):
    flag = [False, False] + [True] * (n - 1)
    for p in range(2, isqrt(n) + 1):
        if flag[p]:
            for x in range(p*p, n + 1, p):
                flag[x] = False
    return flag


def weights(z):
    """Construct the square by direct Moebius inversion, using exact rationals."""
    mu, phi = [1] * (z + 1), list(range(z+1))
    for p in range(2, z+1):
        if phi[p] < p:
            continue
        for n in range(p, z+1, p):
            phi[n] -= phi[n]//p
            mu[n] = 0 if n % (p*p) == 0 else -mu[n]
    G = sum(Q(mu[u]**2, phi[u]) for u in range(1, z+1))
    lam = {d: d * sum(Q(mu[u//d]*mu[u], phi[u])
                      for u in range(d, z+1, d)) / G
           for d in range(1, z+1)}
    assert lam[1] == 1 and all(abs(v) <= 1 for v in lam.values())
    assert sum(lam[d]*lam[f]/lcm(d, f) for d in lam for f in lam) == 1/G
    return lam


def subtraction():
    """Try all intervals in three short prime lists on fixed shells [B,2B)."""
    flags = prime_flags(40000)
    tested = multi = bonus = 0
    for B, z, k, low, high in [(500, 5, 3, 7, 19),
                                (3000, 9, 2, 19, 53),
                                (18000, 15, 3, 23, 113)]:
        assert z < low and low**(k+1) >= 2*B and high**2 < B
        lam = weights(z)
        scale = lcm(*(x.denominator for x in lam.values()))
        co = {d: int(scale*v) for d, v in lam.items()}
        assert all(co[d] == scale*lam[d] for d in lam)
        # Square values in units of scale^(-2).
        W = [0] * (2*B)
        for d, a in co.items():
            for n in range(d, 2*B, d):
                W[n] += a
        W = [w*w for w in W]
        pool = [p for p in range(low, high+1) if flags[p]]
        for n in range(B, 2*B):
            divisors = [p for p in pool if n % p == 0]
            for i in range(len(pool)):
                for j in range(i, len(pool)):
                    terms = 0
                    count = 0
                    for p in divisors:
                        if pool[i] <= p <= pool[j]:
                            q = n//p
                            assert W[n] == W[q] and q > p
                            terms += W[q] + (k-1)*flags[q]*scale**2
                            count += 1
                            bonus += flags[q]
                    assert count <= k
                    assert k*flags[n]*scale**2 <= k*W[n] - terms
                    multi += count >= 2
                    tested += 1
    assert multi and bonus
    return tested, multi, bonus


def incidences():
    lcm_cases = residue_cases = 0
    for start in range(1, 151):
        d1 = d2 = 1
        for n in range(1, 61):
            d1 = lcm(d1, start+n-1)
            d2 = lcm(d2, n)
            assert (comb(start+n-1, n) * d2) % d1 == 0
            lcm_cases += 1
    for p, prime in enumerate(prime_flags(211)):
        if prime:
            for i in range(1, p):
                for j in range(i+1, p-i):
                    for sign in (-1, 1):
                        assert (pow(i, -1, p) + sign*pow(j, -1, p)) % p
                        residue_cases += 1
    return lcm_cases, residue_cases


if __name__ == "__main__":
    for z in range(1, 49):
        weights(z)
    print("Selberg quadratic identities through z = 48")
    print("subtraction tests, multiple eligible divisors, prime quotient terms:",
          *subtraction())
    print("endpoint lcm tests, signed residue tests:", *incidences())
