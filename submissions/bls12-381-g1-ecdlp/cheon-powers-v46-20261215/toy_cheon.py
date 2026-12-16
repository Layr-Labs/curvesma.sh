#!/usr/bin/env python3
"""Toy Cheon recovery (own code, stdlib only).

Group: order-r subgroup of F_Q^* (Q=4r+1 prime), generator g.
Inputs mimicking the track: T=g^s, A_i=g^(s^i mod r) for i<=n=d.
Only A_d and T are used, as in the design. Stage 1 BSGS in
H=(F_r^*)^d recovers k mod m where s=zeta^k, m=(r-1)/d;
stage 2 BSGS over d-th roots of unity recovers the rest.
Also simulates the gated cross-list birthday success model
s(L)=1-exp(-L^2/(4 N_H)) used for the production leaf count.
"""
import math, random
from collections import Counter

def is_prime(n):
    if n < 2: return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: s += 1; d //= 2
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def factor_small(n):
    f, p = Counter(), 2
    while p * p <= n:
        while n % p == 0: f[p] += 1; n //= p
        p += 1 if p == 2 else 2
    if n > 1: f[n] += 1
    return f

def find_params(d_exp=14):
    d = 1 << d_exp
    # r = 3*d*t + 1 prime (so 3|m, GLV-like), Q = 2r+1 prime, r ~ 2^28
    t = (1 << 28) // (3 * d)
    if t % 2 == 0: t += 1
    while True:
        r = 3 * d * t + 1
        if is_prime(r) and is_prime(4 * r + 1):
            return r, 4 * r + 1, d
        t += 2

def primitive_root(r, fac):
    for z in range(2, 1000):
        if all(pow(z, (r - 1) // p, r) != 1 for p in fac):
            return z
    raise RuntimeError

def bsgs_collision(baby, giant):
    """baby: dict point->j ; giant: iterable (point,t). Return (j,t)."""
    for pt, t in giant:
        if pt in baby:
            return baby[pt], t
    return None

def cheon_recover(r, Q, d, g, T, A_d, zeta):
    m = (r - 1) // d
    a = pow(zeta, d, r)            # generator of H, order m
    # Stage 1: A_d = g^(a^k); baby [a^j]g, giant [a^(-B t)]A_d
    B = math.isqrt(m) + 1
    baby, delta = {}, 1
    for j in range(B):
        baby.setdefault(pow(g, delta, Q), j)
        delta = delta * a % r
    step = pow(a, -B, r); delta = 1; k0 = None
    for t in range(m // B + 2):
        pt = pow(A_d, delta, Q)
        if pt in baby:
            k0 = (baby[pt] + B * t) % m; break
        delta = delta * step % r
    assert k0 is not None
    # Stage 2: s = zeta^k0 * beta^k2, beta=zeta^m order d.
    # T = g^(zeta^k0 * beta^k2); baby [zeta^k0*beta^j]g, giant [beta^(-B2 t)]T
    beta = pow(zeta, m, r)
    B2 = math.isqrt(d - 1) + 1  # ceil(sqrt(d))
    T2 = (d + B2 - 1) // B2    # ceil(d/B2), stride B2, covers every k2=j+B2*t
    baby2, delta = {}, pow(zeta, k0, r)
    for j in range(B2):
        baby2.setdefault(pow(g, delta, Q), j)
        delta = delta * beta % r
    step2 = pow(beta, -B2, r); delta = 1; k2 = None; bad = set()
    for t in range(T2):  # stream t increasing; verify/continue/stop
        pt = pow(T, delta, Q)
        if pt in baby2:
            # e=j+B2*t may exceed d-1 (B2*T2>d): e and e-d give the
            # same s' (beta order d), at most 2 representations.
            e = baby2[pt] + B2 * t; sp = pow(zeta, k0, r) * pow(beta, e % d, r) % r
            if sp not in bad and pow(g, sp, Q) == T:
                k2 = e % d; break  # verified: stop (duplicate never reached)
            bad.add(sp)  # unverified: continue streaming, dedup s'
        delta = delta * step2 % r
    assert k2 is not None
    return pow(zeta, k0, r) * pow(beta, k2, r) % r, k0, k2

def stage2_hits(r, Q, d, g, T, zeta, k0):
    """All stage-2 matches (j,t,s') for one candidate, no stopping."""
    m = (r - 1) // d; beta = pow(zeta, m, r)
    B2 = math.isqrt(d - 1) + 1; T2 = (d + B2 - 1) // B2
    baby, delta = {}, pow(zeta, k0, r)
    for j in range(B2):
        baby.setdefault(pow(g, delta, Q), j); delta = delta * beta % r
    assert len(baby) == B2  # baby points distinct
    hits, step, delta = [], pow(beta, -B2, r), 1
    for t in range(T2):
        pt = pow(T, delta, Q)
        if pt in baby:
            e = baby[pt] + B2 * t
            hits.append((baby[pt], t, pow(zeta, k0, r) * pow(beta, e % d, r) % r))
        delta = delta * step % r
    return hits

def main():
    r, Q, d = find_params()
    m = (r - 1) // d
    fac = factor_small(r - 1)
    zeta = primitive_root(r, fac)
    # generator of order-r subgroup of F_Q^*
    g = next(pow(h, 4, Q) for h in range(2, 100) if pow(h, 4, Q) != 1)
    assert pow(g, r, Q) == 1
    print(f"r={r} (~2^{math.log2(r):.2f}) Q={Q} d={d} m={m} zeta={zeta}")
    print(f"r-1 factorisation {dict(fac)}")
    rng = random.Random(20261215)
    ok = 0; trials = 20
    for i in range(trials):
        s = rng.randrange(1, r)
        T = pow(g, s, Q)
        A_d = pow(g, pow(s, d, r), Q)   # only A_d of the powers is used
        s_rec, k0, k2 = cheon_recover(r, Q, d, g, T, A_d, zeta)
        assert s_rec == s and pow(g, s_rec, Q) == T
        ok += 1
    print(f"Cheon recovery: {ok}/{trials} exact (stage1 B={math.isqrt(m)+1}, stage2 B2={math.isqrt(d-1)+1} T2={(d+math.isqrt(d-1))//(math.isqrt(d-1)+1)})")
    # edge cases s=1, s=r-1
    for s in (1, r - 1):
        T = pow(g, s, Q); A_d = pow(g, pow(s, d, r), Q)
        s_rec, _, _ = cheon_recover(r, Q, d, g, T, A_d, zeta)
        assert s_rec == s
    print("edge cases s=1, s=r-1: ok")
    # stage-2 endpoint k2 values: s = zeta^k0 * beta^k2
    beta = pow(zeta, m, r); B2 = math.isqrt(d - 1) + 1
    for k2 in (0, 1, B2 - 1, B2, d - 1):
        s = pow(zeta, 12345, r) * pow(beta, k2, r) % r
        T = pow(g, s, Q); A_d = pow(g, pow(s, d, r), Q)
        s_rec, _, k2_rec = cheon_recover(r, Q, d, g, T, A_d, zeta)
        assert s_rec == s and k2_rec == k2, (k2, k2_rec)
    print(f"stage2 endpoint k2 in {{0,1,B2-1,B2,d-1}} (B2={B2}): ok")
    # duplicate match at d2=5533 (toy d is a square, delta=0):
    # B*T-d2 = 17 > 0, so k2<17 has two representations e=k2 and
    # e=k2+d2, both giving the same s'=s; wrong candidates
    # k0+i*m2/6 (i=1..5, 6|m2) never match.
    d2 = 5533; m2 = (r - 1) // d2; beta2 = pow(zeta, m2, r)
    assert m2 % 6 == 0 and 75 * 74 - d2 == 17
    for k2 in (0, 16, 17, d2 - 1):
        s = pow(zeta, 999, r) * pow(beta2, k2, r) % r; T = pow(g, s, Q)
        h = stage2_hits(r, Q, d2, g, T, zeta, 999)
        assert len(h) == 1 + (k2 < 17) and all(x[2] == s and pow(g, x[2], Q) == T for x in h)
        assert [x[1] for x in h] == sorted(x[1] for x in h)  # duplicate later
        assert all(stage2_hits(r, Q, d2, g, T, zeta, (999 + i * m2 // 6) % m2) == [] for i in range(1, 6))
    print("stage2 duplicate k2 in {0,16,17,d2-1} (d2=5533, delta=17, <=2 reps, same s', wrong never): ok")
    # gated cross-list birthday model simulation (class labels in H)
    N_H = 20000; rng2 = random.Random(7)
    for L in (200, 400, 600):
        hits = 0; reps = 3000
        for _ in range(reps):
            baby = {rng2.randrange(N_H) for _ in range(L // 2)}
            hits += any(rng2.randrange(N_H) in baby for _ in range(L // 2))
        model = 1 - math.exp(-L * L / (4 * N_H))
        print(f"birthday L={L}: sim success {hits/reps:.3f} model {model:.3f}")

if __name__ == "__main__":
    main()
