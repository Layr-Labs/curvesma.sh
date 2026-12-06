"""bigq.py -- degree-1 prime-ideal slots above LARGE q (Cantor-Zassenhaus root finding; no O(q) maps).
Standalone stdlib; same slot definition as z15lib (q = 1 mod 15 prime, s a Phi_15 root, t a root of the
side polynomial mod (q, w(s)))."""
import math, random

def pmulmod(a, b, m, q):
    # (a*b) mod m over F_q ; lists ascending
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % q
    n = len(m) - 1
    for i in range(len(r) - 1, n - 1, -1):
        c = r[i]
        if c:
            r[i] = 0
            mc = m[n]
            for j in range(n):
                r[i - n + j] = (r[i - n + j] - c * m[j]) % q
    return r[:n]

def pgcd(a, b, q):
    a, b = ptrim(a), ptrim(b)
    while b:
        a, b = b, ptrim(pmod(a, b, q))
    return a

def ptrim(a):
    while a and a[-1] == 0:
        a.pop()
    return a

def pmod(a, b, q):
    a = list(a)
    nb = len(b) - 1
    inv = pow(b[-1], -1, q)
    for i in range(len(a) - 1, nb - 1, -1):
        c = a[i] * inv % q
        if c:
            a[i] = 0
            for j in range(nb):
                a[i - nb + j] = (a[i - nb + j] - c * b[j]) % q
    a = ptrim(a)
    if a:
        il = pow(a[-1], -1, q)
        a = [x * il % q for x in a]
    return a

def ppowmod(a, e, m, q):
    r = [1]
    a = pmod(a, m, q)
    while e:
        if e & 1:
            r = pmulmod(r, a, m, q)
        a = pmulmod(a, a, m, q)
        e >>= 1
    return r

def roots_mod(h, q, rng):
    """all roots in F_q of h (any univariate over F_q), distinct linear factors only."""
    h = ptrim(list(h))
    d = len(h) - 1
    if d <= 0:
        return []
    il = pow(h[-1], -1, q)
    h = [x * il % q for x in h]
    # g = gcd(x^q - x, h)
    xq = ppowmod([0, 1], q, h, q)
    g = pgcd(ptrim([xq[i] - ([0, 1][i] if i < 2 else 0) for i in range(max(len(xq), 2))]), h, q)
    out = []
    stack = [g]
    while stack:
        g = stack.pop()
        dg = len(g) - 1
        if dg == 1:
            out.append((-g[0]) % q)
        elif dg > 0:
            while True:
                a = rng.randrange(1, q)
                t = ppowmod([a, 1], (q - 1) // 2, g, q)
                t = list(t) + [0] * (2 - len(t))
                t1 = list(t)
                t1[0] = (t1[0] - 1) % q
                t2 = list(t)
                t2[0] = (t2[0] + 1) % q
                g1 = pgcd(t1, g, q)
                g2 = pgcd(t2, g, q)
                d1, d2 = len(g1) - 1, len(g2) - 1
                if d1 + d2 == dg and d1 > 0 and d2 > 0:
                    stack.append(g1)
                    stack.append(g2)
                    break
    return sorted(set(out))

def phi15_roots(q):
    gp = 2
    while True:
        r = pow(gp, (q - 1) // 15, q)
        if pow(r, 3, q) != 1 and pow(r, 5, q) != 1:
            break
        gp += 1
    return sorted(pow(r, e, q) for e in (1, 2, 4, 7, 8, 11, 13, 14))

def ideals_above(q, u, rng):
    """all degree-1 ideals (side, q, s, t) above q: g side x^3 - u w^2, f side x^9 + (w+1) x^6 + x^3 - w."""
    out = {"g": [], "f": []}
    for s in phi15_roots(q):
        w = pow(s, 5, q)
        tg = roots_mod([(-u) % q * w % q * w % q, 0, 0, 1], q, rng)
        for t in tg:
            out["g"].append((s, t))
        tf = roots_mod([(-w) % q, 0, 0, 1, 0, 0, (w + 1) % q, 0, 0, 1], q, rng)
        for t in tf:
            out["f"].append((s, t))
    return out

if __name__ == "__main__":
    import sys, time
    sys.path.insert(0, "/Volumes/SSD990/llm/tmp/opencode/r4-wt/research/production-regime-evidence-2026-12/scripts")
    import z15lib as Z
    rng = random.Random(1)
    TW = Z.Tower(-5)
    # validate vs brute force on small q
    for q in (8161, 36721, 64381, 65401):
        assert Z.is_prime(q) and q % 15 == 1
        cmap = {}
        for t in range(1, q):
            cmap.setdefault(t * t % q * t % q, []).append(t)
        uq = TW.u % q
        bf = {"g": [], "f": []}
        for s in Z.phi15_roots(q):
            w = pow(s, 5, q)
            for t in cmap.get(uq * w % q * w % q, ()):
                bf["g"].append((s, t))
            wp1 = (w + 1) % q
            for z, ts in cmap.items():
                if (z * z % q * z + wp1 * z % q * z + z - w) % q == 0:
                    for t in ts:
                        bf["f"].append((s, t))
        mine = ideals_above(q, -5, rng)
        ok = sorted(bf["g"]) == sorted(mine["g"]) and sorted(bf["f"]) == sorted(mine["f"])
        print(q, "g", len(mine["g"]), "f", len(mine["f"]), "brute g/f", len(bf["g"]), len(bf["f"]), "MATCH" if ok else "MISMATCH")
        assert ok
        for (s, t) in mine["g"]:
            assert TW.g_root_ok(q, s, t)
        for (s, t) in mine["f"]:
            assert TW.f_root_ok(q, s, t)
    # large q
    for q in (268435399, 536870909, 1073741789):
        t0 = time.time()
        assert Z.is_prime(q) and q % 15 == 1
        mine = ideals_above(q, -5, rng)
        ng = sum(1 for (s, t) in mine["g"] if TW.g_root_ok(q, s, t)); nf = sum(1 for (s, t) in mine["f"] if TW.f_root_ok(q, s, t))
        print(q, "bits", q.bit_length(), "g", len(mine["g"]), "ok", ng, "f", len(mine["f"]), "ok", nf, "%.2fs" % (time.time() - t0))
