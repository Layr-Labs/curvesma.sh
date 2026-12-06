#!/usr/bin/env python3
"""dq_cohort.py -- standalone stdlib-only harness: a NON-VACUOUS decreasing-descent (PLAN16-rule)
Gram-ellipsoid cohort at large toy q on the bls12 z15 toy tower (u = -5), exact production
polynomial pair deg-(72, 24).

Why this cohort exists (r4): the r3 H5 ladder scanned q < 8191 with large factors up to 2^24/2^48
NOT smaller than q (the reviewer's objection); on the toy tower the production decreasing rule
nA < b0, n < b0 (b0 = floor(log2 q), PLAN16: "non-decreasing plan" check) is vacuous there.
Here q in [2^29, 2^30) so the rule leaves real bands below q:

  law DQ = (lb, nA, n, kA, kB) = (18, 24, 28, 3, 1):  FB primes <= 2^18 free;
          <= kA = 3 large primes in (2^18, 2^24];  <= kB = 1 prime in (2^24, 2^28];
          EVERY child prime < 2^28 < 2^29 <= q    (PLAN16 decreasing rule, n < b0, nA < b0)
  production shape ratios:  LX/b0 = 18/29 = 0.62 (PLAN16: 0.27..1.0),  n/b0 = 0.97 (0.67..1.0),
          nA/n = 0.86 (0.55..1.0),  (kA, kB) = (3, 1) (the most common PLAN16 pair),
          S/b0 = cells_log2/29 (production 0.50..1.23),  u_f = (N_f/q)/LX ~ 7.8 (production 9..20).

Candidate generation = the package's published selection rule, re-implemented from its listing
(same as ge_cohort.py): 16D slot lattice L_Q (shipped _sq_hnf idiom), exact Q_CM 2-phase Bareiss
LLL (z15lib.lll_reduce), E_16(R_gram) with R_gram^2 = (C_R 30 8! dh / pi^8)^(1/8) (dh = Q_CM
covolume of the reduced basis), C_30 sector arg sigma_zeta(a) in [-pi/30, pi/30), primitive cells,
F_Vor(a, b) over the 10 shipped Voronoi units (u10.json).

Gates: EXACT and CERTIFIED.  FB strip by batch gcd; size precheck (bits <= kA*nA + kB*n); A-band
kernel by gcd against the A-band prime product, with COMPLETE factorization of the (squarefree)
gcd by recursive Pollard-Brent with fresh constants until it splits (factors <= 2^24); B-band by
size + primality (a residual with no factor <= 2^nA and <= 2^nB is prime).  Every ACCEPTED
relation carries its certificate (factor lists; product identity re-checked), every REJECTED
number is rejected by a size bound or by a certified prime factor outside the bands.
Independent per-slot model yield: mu_model = sum over survivors of
ss_lower2_tau(bf) * ss_lower2_tau(bg)  (transcribed package function ds_model.py; bf/bg =
0.5-bit-rounded-up log2 of the side norms, special side divided by q).

No package code is imported; constants are copied as data.
"""
import argparse
import cmath
import hashlib
import json
import math
import os
import random
import sys
import time
from multiprocessing import get_context

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bigq as BQ  # noqa: E402
import z15lib as Z  # noqa: E402
import ge_cohort as G  # noqa: E402
import ds_model as DM  # noqa: E402

MESH = 384
TW = Z.Tower(-5)
ALPHA_F, ALPHA_G = 2.74, 0.77


def primes_band(lo, hi, seed, n_want):
    """n_want distinct primes q = 1 mod 15 in [lo, hi), drawn in seeded random order."""
    rng = random.Random(seed)
    n_cand = (hi - lo) // 15 + 1
    base = lo - (lo % 15) + 1
    if base < lo:
        base += 15
    out = []
    seen = set()
    tried = 0
    while len(out) < n_want:
        k = rng.randrange(n_cand)
        q = base + 15 * k
        tried += 1
        if q in seen or q >= hi:
            continue
        seen.add(q)
        if Z.is_prime(q):
            out.append(q)
    return out, tried


def orbit_reps(q, ids):
    """C_12-orbit representatives among the degree-1 ideals above q (one per orbit, both sides);
    the shipped orbit-disjoint design: (s, t) -> (s^e, t (s^e)^(5k)), e in (1, 7, 4, 13), k in 0..2."""
    reps = []
    for side in ("g", "f"):
        seen = set()
        for (s, t) in sorted(ids[side]):
            orb = min((pow(s, e, q), (t * pow(pow(s, e, q), 5 * k, q)) % q) for e in (1, 7, 4, 13) for k in range(3))
            if orb in seen:
                continue
            seen.add(orb)
            reps.append((side, q, orb[0], orb[1]))
    return reps


# ---------------- exact certified gate ------------------------------------------

class Kernel:
    """prime products for one law (lb, nA, nB, kA, kB); built once, inherited by forked workers.
    P_A is a SQUAREFREE product (one copy of each A-band prime), so gcd(n, P_A) is squarefree."""

    def __init__(self, lb, nA, nB, kA, kB):
        self.lb, self.nA, self.nB, self.kA, self.kB = lb, nA, nB, kA, kB
        self.fb_primes = Z.sieve_primes(1 << lb)
        A = [p for p in Z.sieve_primes(1 << nA) if p > (1 << lb)]
        self.n_A = len(A)
        self.P_fb = Z.prod_tree(self.fb_primes)
        self.P_A = Z.prod_tree(A)
        self.max_bits = kA * nA + kB * nB
        self.n_acc = 0
        self.n_rej_size = 0
        self.n_rej_A = 0
        self.n_rej_B = 0

    def split(self, n, rng):
        """a nontrivial factor of composite n (all prime factors <= 2^nA); fresh constants until it splits."""
        assert n > 1 and not Z.is_prime(n)
        while True:
            c = rng.randrange(1, n)
            d = brent_c(n, c)
            if 1 < d < n:
                return d

    def factorize(self, n, rng):
        """complete factorization (with multiplicity) of n whose prime factors are <= 2^nA."""
        out = []
        stack = [n]
        while stack:
            x = stack.pop()
            if x == 1:
                continue
            if Z.is_prime(x):
                out.append(x)
                continue
            d = self.split(x, rng)
            stack.append(d)
            stack.append(x // d)
        return sorted(out)


def brent_c(n, c):
    """Pollard-Brent with fixed constant c and a generous budget (factors <= 2^24 split within
    ~1.2 sqrt(p) <= 5e3 steps; the budget here is ~2^17 steps, and the caller retries with a
    fresh constant if a run degenerates)."""
    y, m, g, r, q = 2, 128, 1, 1, 1
    x = ys = y
    while g == 1 and r <= 65536:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r - k)):
                y = (y * y + c) % n
                q = q * abs(x - y) % n
            g = math.gcd(q, n)
            k += m
        r <<= 1
    if g == n:
        g = 1
        while g == 1:
            ys = (ys * ys + c) % n
            g = math.gcd(abs(x - ys), n)
    return g


def classify(K, n, rng):
    """EXACT usable classification of the FB-stripped remainder n under law K.
    returns (usable, lps) or (False, reason)."""
    if n == 1:
        return True, []
    if n.bit_length() > K.max_bits:
        return False, "size"
    lps = []
    cA = 0
    g = math.gcd(n, K.P_A)  # squarefree product of the A-band primes dividing n
    if g > 1:
        for p in K.factorize(g, rng):
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            cA += e
            lps.extend([p] * e)
        if cA > K.kA:
            return False, "Acount"
    if n == 1:
        return True, lps
    if n > (1 << (K.kB * K.nB)):
        return False, "Bsize"
    # n has no prime factor <= 2^nA any more; with kB = 1 it must be a single prime <= 2^nB
    assert K.kB == 1
    if Z.is_prime(n):
        return True, lps + [n]
    # composite, no factor <= 2^nA, n <= 2^nB < (2^nA)^2: impossible; reject (certified by size)
    return False, "Bprime"


def batch_fb_strip(K, norms, chunk=256):
    """batch FB strip (exact): returns list of (n_stripped, S_fb)."""
    out = [None] * len(norms)
    for c0 in range(0, len(norms), chunk):
        idxs = range(c0, min(c0 + chunk, len(norms)))
        V = 1
        for i in idxs:
            V *= norms[i]
        gk = math.gcd(V, K.P_fb)
        for i in idxs:
            n = norms[i]
            S = 1
            if gk > 1:
                while True:
                    g = math.gcd(n, gk)
                    if g == 1:
                        break
                    while g > 1:
                        n //= g
                        S *= g
                        g = math.gcd(n, gk)
            out[i] = (n, S)
    return out


# ---------------- FB ideal incidence (degree-1 ideals of norm p <= 2^lb) ----------

def fb_root_table(lb, seed):
    """{p: [(s, w)]} for primes p <= 2^lb, p = 1 mod 15 (z15lib.phi15_roots idiom)."""
    rng = random.Random(seed)
    return {p: [(s, pow(s, 5, p)) for s in BQ.phi15_roots(p)] for p in Z.sieve_primes(1 << lb) if p % 15 == 1}


def rel_fb_ideals(a, b, Sf, Sg, roots):
    """FB ideals (side, p, s, t) hit by the relation on its FB parts (shipped _hits_missing_fb idiom)."""
    out = []
    for side, S in (("f", Sf), ("g", Sg)):
        if S <= 1:
            continue
        for p, swl in roots.items():
            if S % p:
                continue
            for s, w in swl:
                av = bv = 0
                sp = 1
                for c in range(8):
                    av = (av + a[c] * sp) % p
                    bv = (bv + b[c] * sp) % p
                    sp = sp * s % p
                if bv == 0:
                    continue
                t = av * pow(bv, -1, p) % p
                if side == "g":
                    ok = (t * t % p * t - (-5) % p * w % p * w % p) % p == 0
                else:
                    t3 = t * t % p * t
                    ok = (t3 * t3 % p * t3 + (w + 1) * t3 % p * t3 + t3 - w) % p == 0
                if ok:
                    out.append((side, p, s, t))
    return out


# ---------------- the slot scan ----------------------------------------------------

def ss(b, lb, n, nA, kA, kB, alpha, tau):
    if n <= lb:
        return DM.ss_lower2_tau(b, lb, lb, 0, 0, 0, MESH, alpha, tau)
    h = (n - lb) / MESH
    iA = int(round((nA - lb) / h))
    return DM.ss_lower2_tau(b, lb, n, iA, kA, kB, MESH, alpha, tau)


def scan_slot(args):
    (side, q, s, t, cfg, cells_log2, seed) = args
    t0 = time.perf_counter()
    lb, nA, nB, kA, kB = cfg
    K = _KERN
    rng = random.Random(seed * 1000003 + q)
    tau = float(kA * nA + kB * nB)
    B = Z.slot_lattice(TW, side, q, s, t)
    Gm = [[Z._dot_g8(B[i], B[j]) for j in range(16)] for i in range(16)]
    L = G.chol(Gm)
    dh = 1.0
    for i in range(16):
        dh *= L[i][i]
    R2 = ((2.0 ** cells_log2 * 30.0 * math.factorial(8) * dh) / (math.pi ** 8)) ** 0.125
    cells, n_raw, n_sector, n_prim = G.enumerate_cells(B, L, R2)
    t_enum = time.perf_counter() - t0
    xs = []
    for (k, x) in cells:
        if G.in_fvor(x[:8], x[8:])[0]:
            xs.append((k, x))
    recs = []
    seen = set()
    for (k, x) in xs:
        a, b = x[:8], x[8:]
        if not any(a) or not any(b):
            continue
        nf, ng = TW.norms(a, b)
        if side == "g":
            assert ng % q == 0
            ng //= q
        else:
            assert nf % q == 0
            nf //= q
        if (nf, ng) in seen:
            continue
        seen.add((nf, ng))
        recs.append((k, a, b, nf, ng))
    n_surv = len(recs)
    bfg = [(math.ceil(2.0 * math.log2(r[3])) * 0.5, math.ceil(2.0 * math.log2(r[4])) * 0.5) for r in recs]
    # shipped _scan_ideal idiom: the independent per-slot model yield is accumulated over the
    # O_H-coprime deduped survivors (mu_model); mu_model_all keeps the all-survivor sum for reference
    cop = [G.is_oh_coprime(r[1], r[2]) for r in recs]
    n_coprime = sum(cop)
    mu = 0.0
    mu_all = 0.0
    for j, (bf, bg) in enumerate(bfg):
        p_pt = ss(bf, lb, nB, nA, kA, kB, ALPHA_F, tau) * ss(bg, lb, nB, nA, kA, kB, ALPHA_G, tau)
        mu_all += p_pt
        if cop[j]:
            mu += p_pt
    stf = batch_fb_strip(K, [r[3] for r in recs])
    stg = batch_fb_strip(K, [r[4] for r in recs])
    usable = []
    n_rej = {"size": 0, "Acount": 0, "Bsize": 0, "Bprime": 0, "Bband": 0, "Bcount": 0, "oh": 0}
    for j, (k, a, b, nf, ng) in enumerate(recs):
        if not cop[j]:
            n_rej["oh"] += 1
            continue
        uf, lpf = classify(K, stf[j][0], rng)
        if not uf:
            n_rej[lpf] += 1
            continue
        ug, lpg = classify(K, stg[j][0], rng)
        if not ug:
            n_rej[lpg] += 1
            continue
        # certificates (exact): product identity, primality, bands, counts
        m = 1
        for p in lpf:
            assert Z.is_prime(p) and lb < p.bit_length() <= nB
            m *= p
        assert m == stf[j][0]
        m = 1
        for p in lpg:
            assert Z.is_prime(p) and lb < p.bit_length() <= nB
            m *= p
        assert m == stg[j][0]
        assert sum(1 for p in lpf if p.bit_length() <= nA) <= kA and sum(1 for p in lpg if p.bit_length() <= nA) <= kA
        assert sum(1 for p in lpf if p.bit_length() > nA) <= kB and sum(1 for p in lpg if p.bit_length() > nA) <= kB
        ids = rel_fb_ideals(a, b, stf[j][1], stg[j][1], _ROOTS)
        usable.append(dict(k=list(k), a=a, b=b, nf=str(nf), ng=str(ng), lp_f=lpf, lp_g=lpg, S_f=str(stf[j][1]), S_g=str(stg[j][1]),
                           bf=bfg[j][0], bg=bfg[j][1], n_fb_f=sum(1 for i in ids if i[0] == "f"), n_fb_g=sum(1 for i in ids if i[0] == "g"),
                           fb_ideals=[[i[0], i[1], i[2], i[3]] for i in ids]))
    h = hashlib.sha256()
    for (nf, ng) in sorted(seen):
        h.update(("%d,%d;" % (nf, ng)).encode())
    out = dict(side=side, q=q, s=s, t=t, cfg=list(cfg), cells_log2=cells_log2, dh=dh, b0=q.bit_length() - 1,
               n_raw=n_raw, n_sector=n_sector, n_prim=n_prim, n_fvor=len(xs), n_surv=n_surv, n_coprime=n_coprime,
               m=len(usable), mu_model=mu, mu_model_all=mu_all, n_rej=n_rej, surv_digest=h.hexdigest(),
               min_bf=min((x[0] for x in bfg), default=None), max_bf=max((x[0] for x in bfg), default=None),
               min_bg=min((x[1] for x in bfg), default=None), max_bg=max((x[1] for x in bfg), default=None),
               rels=usable, t_enum_s=round(t_enum, 2), t_total_s=round(time.perf_counter() - t0, 2))
    return out


_KERN = None
_ROOTS = None


def main():
    global _KERN, _ROOTS
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", type=float, default=16.0)
    ap.add_argument("--law", default="18,24,28,3,1")
    ap.add_argument("--qlo", type=int, default=1 << 29)
    ap.add_argument("--qhi", type=int, default=1 << 30)
    ap.add_argument("--n-primes", type=int, default=40)
    ap.add_argument("--n-slots", type=int, default=0)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--seed", type=int, default=20261221)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    cfg = tuple(int(x) for x in a.law.split(","))
    lb, nA, nB, kA, kB = cfg
    t0 = time.time()
    qs, tried = primes_band(a.qlo, a.qhi, a.seed, a.n_primes)
    rng = random.Random(a.seed + 1)
    slots = []
    n_ideals = 0
    for q in qs:
        assert nB < q.bit_length() - 1, "PLAN16 decreasing rule violated: n must be < b0"
        ids = BQ.ideals_above(q, -5, rng)
        n_ideals += len(ids["g"]) + len(ids["f"])
        reps = orbit_reps(q, ids)
        for (side, qq, s, t) in reps:
            assert (TW.g_root_ok if side == "g" else TW.f_root_ok)(qq, s, t)
            slots.append((side, qq, s, t))
    if a.n_slots:
        slots = slots[: a.n_slots]
    print("primes %d (tried %d) ideals %d slots %d (%.1fs)" % (len(qs), tried, n_ideals, len(slots), time.time() - t0), flush=True)
    _KERN = Kernel(lb, nA, nB, kA, kB)
    _ROOTS = fb_root_table(lb, a.seed + 2)
    print("kernel: FB primes %d, A primes %d, P_A bits %d (%.1fs)" % (len(_KERN.fb_primes), _KERN.n_A, _KERN.P_A.bit_length(), time.time() - t0), flush=True)
    tasks = [(sd, q, s, t, cfg, a.cells, a.seed) for (sd, q, s, t) in slots]
    if a.workers > 1:
        ctx = get_context("fork")
        with ctx.Pool(a.workers) as pool:
            results = pool.map(scan_slot, tasks, chunksize=1)
    else:
        results = [scan_slot(tk) for tk in tasks]
    wall = time.time() - t0
    out = dict(protocol="dq_cohort_v1", tower=[-5, 7207, 601, 72, 24], cfg=list(cfg), cells_log2=a.cells, seed=a.seed,
               qband=[a.qlo, a.qhi], n_primes=len(qs), primes=qs, n_slots=len(results), wall_s=round(wall, 1), results=results)
    tot = {k: sum(r[k] for r in results) for k in ("n_raw", "n_sector", "n_prim", "n_fvor", "n_surv", "n_coprime", "m")}
    tot["mu_model"] = sum(r["mu_model"] for r in results)
    print("TOTAL", json.dumps(tot), "wall %.1f" % wall, flush=True)
    if a.out:
        json.dump(out, open(a.out, "w"))


if __name__ == "__main__":
    main()
