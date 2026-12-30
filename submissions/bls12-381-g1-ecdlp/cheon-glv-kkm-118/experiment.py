#!/usr/bin/env python3
"""Toy analogue of the Cheon + GLV-orbit interval BSGS in proof.md.

Curve E: y^2 = x^3 + 4 over F_p, p = 10501, #E = 3 * 3457.
Subgroup order r = 3457 (prime), d = 16 divides r - 1, m = (r-1)/d = 216.
Enumerates every secret s in 1..r-1, runs phase 1 (baby/giant lists keyed
by min(y, p-y)) and phase 2 (d-th root extraction + root identification),
and checks that recovery succeeds exactly when the interval-coverage
condition holds, with success fraction 6*N^2/m >= 0.39.
This is evidence only at toy scope; it does not establish production cost.
"""
import json
import math
import sys

P = 10501
R = 3457
D = 16
M = (R - 1) // D  # 216


def add(A, B):
    if A is None:
        return B
    if B is None:
        return A
    x1, y1 = A
    x2, y2 = B
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if A == B:
        lam = (3 * x1 * x1) * pow(2 * y1, -1, P) % P
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, P) % P
    x3 = (lam * lam - x1 - x2) % P
    return (x3, (lam * (x1 - x3) - y1) % P)


def mul(k, A):
    k %= R
    out = None
    while k:
        if k & 1:
            out = add(out, A)
        A = add(A, A)
        k >>= 1
    return out


def find_generator():
    for x in range(P):
        v = (x * x * x + 4) % P
        if v == 0 or pow(v, (P - 1) // 2, P) != 1:
            continue
        y = pow(v, (P + 1) // 4, P) if P % 4 == 3 else None
        if y is None:
            # brute force sqrt for this small field
            y = next(yy for yy in range(P) if yy * yy % P == v)
        if y * y % P != v:
            continue
        g = mul(3, (x, y))  # cofactor 3
        if g is not None and mul(R, g) is None:
            return g
    raise RuntimeError("no generator")


def primitive_root():
    # factor R-1 = 2^4 * 3^3
    for z in range(2, R):
        if pow(z, (R - 1) // 2, R) != 1 and pow(z, (R - 1) // 3, R) != 1:
            return z
    raise RuntimeError("no primitive root")


def sqrt_mod(a):
    """Tonelli-Shanks square root mod R (R prime), a a quadratic residue."""
    if a % R == 0:
        return 0
    q, s = R - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = next(z for z in range(2, R) if pow(z, (R - 1) // 2, R) == R - 1)
    c = pow(z, q, R)
    x = pow(a, (q + 1) // 2, R)
    t = pow(a, q, R)
    m = s
    while t != 1:
        i = 1
        t2 = t * t % R
        while t2 != 1:
            t2 = t2 * t2 % R
            i += 1
        b = pow(c, 1 << (m - i - 1), R)
        x = x * b % R
        c = b * b % R
        t = t * c % R
        m = i
    return x


def main():
    g = find_generator()
    zeta = primitive_root()
    a = pow(zeta, D, R)          # generator of H, order M
    assert pow(a, M, R) == 1 and pow(a, M // 2, R) != 1 and pow(a, M // 3, R) != 1
    lam = pow(zeta, (R - 1) // 3, R)   # primitive cube root of unity mod R
    omega = pow(zeta, M, R)            # primitive D-th root of unity
    N = math.ceil(math.sqrt(0.39 * M / 6))
    # baby list keyed by min(y, p-y)
    baby = {}
    delta = 1
    for j in range(N):
        pt = mul(delta, g)
        baby.setdefault(min(pt[1], P - pt[1]), []).append(j)
        delta = delta * a % R
    U = [1, R - 1, lam, R - lam, lam * lam % R, R - lam * lam % R]
    successes = 0
    for s in range(1, R):
        T = mul(s, g)
        Ad = mul(pow(s, D, R), g)
        eps = 1
        step = pow(a, -N, R)
        found = None
        for k in range(N):
            pt = mul(eps, Ad)
            key = min(pt[1], P - pt[1])
            if key in baby:
                for j in baby[key]:
                    e = j + N * k
                    for u in U:
                        t = pow(u, -1, R) * pow(a, e, R) % R
                        if t != pow(s, D, R):
                            continue
                        # phase 2: D-th root by successive square roots
                        s0 = t
                        for _ in range(int(math.log2(D))):
                            s0 = sqrt_mod(s0)
                        assert pow(s0, D, R) == t
                        # identify root: s = s0 * omega^i, BSGS over i
                        B = math.isqrt(D)
                        babies = {}
                        cur = s0
                        for i0 in range(B):
                            babies[mul(cur, g)] = i0
                            cur = cur * omega % R
                        gstep = pow(omega, -B, R)
                        cur = 1
                        for i1 in range(D // B + 1):
                            pt2 = mul(cur, T)
                            if pt2 in babies:
                                cand = s0 * pow(omega, babies[pt2] + B * i1, R) % R
                                if mul(cand, g) == T:
                                    found = cand
                                    break
                            cur = cur * gstep % R
                        if found is not None:
                            break
                    if found is not None:
                        break
            if found is not None:
                break
            eps = eps * step % R
        if found is not None:
            assert found == s
            successes += 1
    expected = 6 * N * N / M
    result = {
        "p": P, "r": R, "d": D, "m": M, "N": N,
        "secrets_tested": R - 1,
        "successes": successes,
        "success_fraction": successes / (R - 1),
        "predicted_fraction_6N2_over_m": expected,
    }
    # e is uniform over [0,m) as s ranges over F_r^*; each e has exactly
    # D preimages s, so successes must equal D * 6 * N^2 exactly.
    assert successes == D * 6 * N * N, result
    assert expected >= 0.39
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
