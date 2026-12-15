#!/usr/bin/env python3
"""Own-code partial factorisation of BLS12-381 r-1 and r+1.
Trial division by all primes <= 2^21 (sieve), then Pollard-Brent rho
with an iteration cap on the remaining cofactor. No library factoriser.
Primality: Miller-Rabin, deterministic bases for <2^64, else first
25 prime bases (reported as probable prime). Product is verified.
"""
import math, random, json
from collections import Counter

R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001

def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = b"\x00" * len(sieve[i*i::i])
    return [i for i, v in enumerate(sieve) if v]

def is_prime(n):
    if n < 2: return False
    small = [2,3,5,7,11,13,17,19,23,29,31,37]
    for p in small:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: s += 1; d //= 2
    bases = small if n < 2**64 else small + [41,43,47,53,59,61,67,71,73,79,83,89,97]
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True

def brent_rho(n, cap=1 << 22, seed=20261215):
    """Return a nontrivial factor of composite n, or None if cap hit."""
    if n % 2 == 0: return 2
    rng = random.Random(seed)
    while True:
        y, c, m = rng.randrange(n), rng.randrange(1, n), 128
        g, r_, q, iters = 1, 1, 1, 0
        while g == 1:
            x = y
            for _ in range(r_):
                y = (y * y + c) % n
            k = 0
            while k < r_ and g == 1:
                ys = y
                for _ in range(min(m, r_ - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                    iters += 1
                g = math.gcd(q, n)
                k += m
            r_ <<= 1
            if iters > cap:
                return None
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
            if g == n:
                continue
        return g

def partial_factor(n, primes):
    facs = []
    for p in primes:
        if p * p > n: break
        while n % p == 0:
            facs.append(p); n //= p
    # Pollard-Brent on remaining cofactor (recursive, capped)
    stack = [n] if n > 1 else []
    unfactored = []
    while stack:
        x = stack.pop()
        if x == 1: continue
        if is_prime(x):
            facs.append(x); continue
        d = brent_rho(x)
        if d is None:
            unfactored.append(x); continue
        stack += [d, x // d]
    return facs, unfactored

def divisors_upto(facs_counter, limit):
    divs = {1}
    for p, e in facs_counter.items():
        divs = {d * p**k for d in divs for k in range(e + 1) if d * p**k <= limit}
    return sorted(divs)

if __name__ == "__main__":
    primes = primes_upto(1 << 21)
    out = {}
    for name, n in [("r-1", R - 1), ("r+1", R + 1)]:
        facs, unf = partial_factor(n, primes)
        cnt = Counter(facs)
        prod = math.prod(facs) * math.prod(unf)
        # divisors <= 2^20 depend only on prime factors <= 2^20, all found
        # by trial division; unfactored cofactor has no factor <= 2^21.
        divs = divisors_upto(cnt, 1 << 20)
        out[name] = {
            "trial_division_limit": 1 << 21,
            "factors_found": {str(p): e for p, e in sorted(cnt.items())},
            "unfactored_cofactors": [str(u) for u in unf],
            "unfactored_bits": [u.bit_length() for u in unf],
            "product_verified": prod == n,
            "largest_divisor_le_2^20": max(divs),
            "divisors_le_2^20_top10": divs[-10:],
        }
        print(name, json.dumps(out[name], indent=1))
    # direct valuations / character checks used in DESIGN.md
    print("v2(r-1) =", (R - 1 & -(R - 1)).bit_length() - 1 if False else
          next(i for i in range(64) if (R - 1) % (1 << (i + 1))))
    print("2^32 | r-1:", (R - 1) % (1 << 32) == 0, " 2^33 | r-1:", (R - 1) % (1 << 33) == 0)
    print("3 | r-1:", (R - 1) % 3 == 0, " 9 | r-1:", (R - 1) % 9 == 0)
    d = 1 << 20; m = (R - 1) // d
    print("m=(r-1)/2^20 bits", m.bit_length(), "log2 m", math.log2(m))
    print("lambda in H (3|m):", m % 3 == 0, " -1 in H (2|m):", m % 2 == 0)
    for c in (2, 3, 5, 7):
        x = pow(c, m, R); i = 0; y = x
        while y != 1 and i < 25:
            y = y * y % R; i += 1
        print(f"chi_{d}({c}) order 2^{i}")
    with open(__file__.rsplit("/", 1)[0] + "/factor_results.json", "w") as f:
        json.dump(out, f, indent=1)
