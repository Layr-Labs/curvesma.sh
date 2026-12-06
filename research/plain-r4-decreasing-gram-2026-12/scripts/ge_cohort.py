#!/usr/bin/env python3
"""ge_cohort.py -- standalone stdlib-only harness: the production Gram-ellipsoid
scan geometry (E_16(R_gram) cap C_30 cap F_Vor(a, b)) reproduced at miniature
scale on the bls12 z15 toy tower, with per-slot INDEPENDENT model yield.

Candidate generation = the package's published selection rule, re-implemented
from its listing (q15_diag_extra.py::e16_*, verify_q15_descent.py):
  * 16D slot lattice L_Q (shipped `_sq_hnf` idiom), exact 2-phase 11/40 -> 99/100
    Q_CM trace-form Gram Bareiss LLL (z15lib.lll_reduce);
  * E_16(R_gram): R_gram^2 := (30 * C_R * 8! * dh / pi^8)^(1/8) with dh = prod of
    the Cholesky diagonals of the Q_CM Gram of the reduced basis, so the
    ellipsoid {k : k^T G k <= R_gram^2} holds ~30 * C_R lattice points; all
    NONZERO points are enumerated (Fincke-Pohst recursion on the Cholesky);
  * primitive cells only (gcd(k) == 1), global sign fixed by the sector rule;
  * C_30 sector: arg sigma_zeta(a) in [-pi/30, pi/30)  (a = first 8 coords);
  * F_Vor(a, b): x_k = |sigma_k(a)|^2 + |sigma_k(b)|^2 at the 4 complex places
    zeta^k, k in (1,7,4,2); kept iff sum_j f_j x_j >= sum_j x_j for every facet
    f of the 10 shipped Voronoi units (the minimal associate).

Gates on the cells (exact, z15lib.Gates batch product-gcd law):
  wide = the r3 ladder law (lb/nA/nB, kA/kB, caps T_G/T_F)  [non-decreasing];
  dec  = the PLAN16 decreasing-child rule on the SAME cells for a parent bin
         [b0, b0+1): A/B band edges strictly below b0 (nA < b0, n < b0).
Independent per-slot yield: mu_model = sum over counted cells of
  ss_lower2_tau(bf, ...) * ss_lower2_tau(bg, ...)   (transcribed ds_model.py,
  the package's own function; exactly the shipped _scan_ideal idiom), with
  bf/bg = 0.5-bit-rounded log2 of the side norms (special side divided by q).

No package code is imported; constants are copied as data (u10.json =
pool.voronoi_units_10; r3 slot records are read as data).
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
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import z15lib as Z  # noqa: E402
import ds_model as DM  # noqa: E402

MESH = 384  # production mesh (q15_descent16.P.MESH)
U10 = json.load(open(os.path.join(HERE, "u10.json")))
PLACES = [cmath.exp(2j * math.pi * k / 15.0) for k in (1, 7, 4, 2)]
POW = [[z ** j for j in range(8)] for z in PLACES]
FACETS = [[abs(sum(u[j] * pw[j] for j in range(8))) ** 2 for pw in POW] for u in U10]
T30 = math.tan(math.pi / 30.0)
T30_LO, T30_HI = -T30 * (1.0 + 1e-12), T30 * (1.0 + 1e-12)
Z0 = cmath.exp(2j * math.pi / 15.0)
ALPHA_F, ALPHA_G = 2.74, 0.77
TW = Z.Tower(-5)


def chol(G):
    n = 16
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = G[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            L[i][j] = math.sqrt(s) if i == j else s / L[j][j]
    return L


def in_fvor(a, b):
    x4 = [abs(sum(a[j] * pw[j] for j in range(8))) ** 2 + abs(sum(b[j] * pw[j] for j in range(8))) ** 2 for pw in POW]
    t2 = sum(x4)
    return all(fc[0] * x4[0] + fc[1] * x4[1] + fc[2] * x4[2] + fc[3] * x4[3] >= t2 - 1e-7 * t2 for fc in FACETS), x4


def enumerate_cells(B, L, R2):
    """All primitive nonzero lattice points of E_16 in the C_30 sector; returns
    (cells [(k, x)], n_raw, n_sector, n_prim) where cells are AFTER the sector,
    primitivity and global-sign rule (sign fixed by the sector, not by k)."""
    n = 16
    zre = [sum(B[i][j] * (Z0 ** j).real for j in range(8)) for i in range(n)]
    zim = [sum(B[i][j] * (Z0 ** j).imag for j in range(8)) for i in range(n)]
    sumprod = math.sumprod
    D = [L[i][i] for i in range(n)]
    c = [0.0] * n
    k = [0] * n
    cells = []
    st = {"raw": 0, "sector": 0, "prim": 0}

    def leaf(k0):
        k[0] = k0
        st["raw"] += 1
        rx = sumprod(k, zre)
        ix = sumprod(k, zim)
        if rx > 0.0 and T30_LO * rx <= ix <= T30_HI * rx:
            st["sector"] += 1
            g = 0
            for v in k:
                g = math.gcd(g, v)
            if g == 1:
                st["prim"] += 1
                x = [sum(k[i] * B[i][j] for i in range(n)) for j in range(n)]
                cells.append((tuple(k), x))

    def rec(i, used):
        s = math.sqrt(R2 - used)
        ci = c[i]
        d = D[i]
        lo = math.ceil((-s - ci) / d)
        hi = math.floor((s - ci) / d)
        row = L[i]
        if i == 0:
            for kv in range(lo, hi + 1):
                leaf(kv)
            return
        for kv in range(lo, hi + 1):
            t = d * kv + ci
            k[i] = kv
            for j in range(i):
                c[j] += row[j] * kv
            rec(i - 1, used + t * t)
            for j in range(i):
                c[j] -= row[j] * kv

    rec(15, 0.0)
    return cells, st["raw"], st["sector"], st["prim"]


def is_oh_coprime(a, b):
    """transcribed shipped _is_oh_coprime (ideal coprimality of (a) and (b) in O_H)."""
    na, nb = abs(Z.znorm(a)), abs(Z.znorm(b))
    if na == 0 or nb == 0:
        return False
    g = math.gcd(na, nb)
    if g == 1:
        return True
    rows = []
    y = [0, 1, 0, 0, 0, 0, 0, 0]
    for vec in (a, b):
        cur = [x % g for x in vec]
        for kk in range(8):
            rows.append(cur)
            if kk < 7:
                cur = [x % g for x in Z.zmul(cur, y)]
    for i in range(8):
        r = [0] * 8
        r[i] = g
        rows.append(r)
    piv = [None] * 8
    for r in rows:
        for cc in range(8):
            x = r[cc] % g
            if x == 0:
                continue
            if piv[cc] is None:
                piv[cc] = [v % g for v in r]
                break
            p = piv[cc]
            a0, b0 = p[cc], x
            u0, v0, u1, v1 = 1, 0, 0, 1
            while b0:
                q0 = a0 // b0
                a0, b0 = b0, a0 - q0 * b0
                u0, u1 = u1, u0 - q0 * u1
                v0, v1 = v1, v0 - q0 * v1
            piv[cc] = [(u0 * p[j] + v0 * r[j]) % g for j in range(8)]
            r = [(u1 * p[j] + v1 * r[j]) % g for j in range(8)]
    return all(piv[cc] is not None and math.gcd(piv[cc][cc], g) == 1 for cc in range(8))


_GATES = {}


def gates(lb, nA, nB, kA=6, kB=1):
    key = (lb, nA, nB, kA, kB)
    if key not in _GATES:
        _GATES[key] = Z.Gates(lb, nA, nB, kA, kB)
    return _GATES[key]


def ss(b, lb, n, nA, kA, kB, alpha, tau):
    if n <= lb:
        return DM.ss_lower2_tau(b, lb, lb, 0, 0, 0, MESH, alpha, tau)
    h = (n - lb) / MESH
    iA = int(round((nA - lb) / h))
    return DM.ss_lower2_tau(b, lb, n, iA, kA, kB, MESH, alpha, tau)


def scan_slot(args):
    (side, q, s, t, cfg, cells_log2, n_anchor) = args
    t0 = time.perf_counter()
    lb, nA, nB, kA, kB, tG, tF = cfg[:7]
    B = Z.slot_lattice(TW, side, q, s, t)
    G = [[Z._dot_g8(B[i], B[j]) for j in range(16)] for i in range(16)]
    L = chol(G)
    dh = 1.0
    for i in range(16):
        dh *= L[i][i]
    C_R = 2.0 ** cells_log2
    R2 = ((C_R * 30.0 * math.factorial(8) * dh) / (math.pi ** 8)) ** 0.125
    R_gram = math.sqrt(R2)
    cells, n_raw, n_sector, n_prim = enumerate_cells(B, L, R2)
    t_enum = time.perf_counter() - t0
    # F_Vor
    fvor_cells = []
    n_fvor = 0
    for (k, x) in cells:
        ok, _ = in_fvor(x[:8], x[8:])
        if ok:
            n_fvor += 1
            fvor_cells.append((k, x))
    # caps + norms (dedup by (nf, ng) as the shipped idiom)
    gw = gates(lb, nA, nB, kA, kB)
    TG, TF = 1 << tG, 1 << tF
    seen = set()
    recs = []
    n_cap_g = n_cap_f = 0
    for (k, x) in fvor_cells:
        a, b = x[:8], x[8:]
        if not any(a) or not any(b):
            continue
        nf, ng = TW.norms(a, b)
        if side == "g":
            assert ng % q == 0
            ng //= q
        if ng <= 0 or gw.fb_strip(ng) > TG:
            n_cap_g += 1
            continue
        if side == "f":
            assert nf % q == 0
            nf //= q
        if nf <= 0 or gw.fb_strip(nf) > TF:
            n_cap_f += 1
            continue
        if (nf, ng) in seen:
            continue
        seen.add((nf, ng))
        recs.append((k, a, b, nf, ng))
    n_surv = len(recs)
    # independent per-cell model probability (0.5-bit rounded norms)
    tau = float(kA * nA + kB * nB)
    mu_w = 0.0
    bfg = []
    for (_, a, b, nf, ng) in recs:
        bf = math.ceil(2.0 * math.log2(nf)) * 0.5
        bg = math.ceil(2.0 * math.log2(ng)) * 0.5
        bfg.append((bf, bg))
        mu_w += ss(bf, lb, nB, nA, kA, kB, ALPHA_F, tau) * ss(bg, lb, nB, nA, kA, kB, ALPHA_G, tau)
    # wide gate (exact batch classification) + O_H coprimality
    okg = gw.batch_classify([r[4] for r in recs])
    okf = gw.batch_classify([r[3] for r in recs])
    usable = []
    for j, (k, a, b, nf, ng) in enumerate(recs):
        if okg[j][0] and okf[j][0] and is_oh_coprime(a, b):
            usable.append(j)
    # decreasing law on the same cells
    b0 = int(math.floor(math.log2(q)))
    assert (1 << b0) <= q < (1 << (b0 + 1)) and lb < b0
    lb_d = lb
    nA_d = max(lb, b0 - 2)
    n_d = b0 - 1
    kA_d = cfg[8] if nA_d > lb else 0
    kB_d = 0
    gd = gates(lb_d, nA_d, n_d, kA_d, kB_d)
    mu_d = 0.0
    for (bf, bg) in bfg:
        mu_d += ss(bf, lb_d, n_d, nA_d, kA_d, kB_d, ALPHA_F, tau) * ss(bg, lb_d, n_d, nA_d, kA_d, kB_d, ALPHA_G, tau)
    okg_d = gd.batch_classify([r[4] for r in recs])
    okf_d = gd.batch_classify([r[3] for r in recs])
    usable_d = [j for j in range(len(recs)) if okg_d[j][0] and okf_d[j][0]]
    h = hashlib.sha256()
    for (nf, ng) in sorted((r[3], r[4]) for r in recs):
        h.update(("%d,%d;" % (nf, ng)).encode())
    anchors = []
    for j in usable[:n_anchor]:
        (k, a, b, nf, ng) = recs[j]
        anchors.append(dict(k=list(k), a=a, b=b, nf=str(nf), ng=str(ng), lp_f=okf[j][1] or [], lp_g=okg[j][1] or [], bf=bfg[j][0], bg=bfg[j][1]))
    for j in usable_d[:n_anchor]:
        (k, a, b, nf, ng) = recs[j]
        anchors.append(dict(dec=True, k=list(k), a=a, b=b, nf=str(nf), ng=str(ng), lp_f=okf_d[j][1] or [], lp_g=okg_d[j][1] or [], bf=bfg[j][0], bg=bfg[j][1]))
    out = dict(side=side, q=q, s=s, t=t, cfg=cfg[:7], cells_log2=cells_log2, R_gram=R_gram, dh=dh,
               n_raw=n_raw, n_sector=n_sector, n_prim=n_prim, n_fvor=n_fvor, n_cap_g=n_cap_g, n_cap_f=n_cap_f,
               n_surv=n_surv, m_wide=len(usable), mu_model_wide=mu_w, m_dec=len(usable_d), mu_model_dec=mu_d,
               dec_cfg=[lb, nA_d, n_d, kA_d, kB_d], b0=b0, surv_digest=h.hexdigest(),
               min_bf=min((x[0] for x in bfg), default=None), max_bf=max((x[0] for x in bfg), default=None),
               min_bg=min((x[1] for x in bfg), default=None), max_bg=max((x[1] for x in bfg), default=None),
               anchors=anchors, t_enum_s=round(t_enum, 2), t_total_s=round(time.perf_counter() - t0, 2))
    return out


def prime_ideals_orbits(q):
    """the C_12 orbit representatives (canonical (s, t) minimum) among the 96
    degree-1 ideals above q (24 g + 72 f): 8 orbits per prime, as the shipped
    orbit-disjoint design; O(q) cube map per prime."""
    cmap = {}
    for t in range(1, q):
        cmap.setdefault(t * t % q * t % q, []).append(t)
    uq = TW.u % q
    out = {"g": [], "f": []}
    for s in Z.phi15_roots(q):
        w = pow(s, 5, q)
        for t in cmap.get(uq * w % q * w % q, ()):
            out["g"].append((s, t))
        wp1 = (w + 1) % q
        for z, ts in cmap.items():
            if (z * z % q * z + wp1 * z % q * z + z - w) % q == 0:
                for t in ts:
                    out["f"].append((s, t))
    reps = []
    for side in ("g", "f"):
        seen = set()
        for (s, t) in out[side]:
            orb = min((pow(s, e, q), (t * pow(pow(s, e, q), 5 * kk, q)) % q) for e in (1, 7, 4, 13) for kk in range(3))
            if orb in seen:
                continue
            seen.add(orb)
            reps.append((side, q, orb[0], orb[1]))
    return reps


def sample_orbit_slots(q_lo, q_hi, n, rng, side_bal=True):
    primes = []
    q = q_lo - (q_lo % 15) + 1
    if q < q_lo:
        q += 15
    while q < q_hi:
        if Z.is_prime(q):
            primes.append(q)
        q += 15
    rng.shuffle(primes)
    out = []
    for q in primes:
        reps = prime_ideals_orbits(q)
        rng.shuffle(reps)
        out.extend(reps)
        if len(out) >= n * 2:
            break
    rng.shuffle(out)
    return out[:n]


def load_r3_slots(pkg_b85):
    import base64
    import lzma
    data = json.loads(lzma.decompress(base64.b85decode(open(pkg_b85, "rb").read())).decode())
    out = {}
    for ch in data["cohorts"]:
        recs = [[int(x) for x in row.split()] for row in ch["recs"].split(";")]
        out[ch["label"]] = (ch["cfg"], recs)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["pilot", "cohort"])
    ap.add_argument("--cells", type=float, default=14.0)
    ap.add_argument("--law", default="L0")
    ap.add_argument("--n", type=int, default=2)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--seed", type=int, default=20261210)
    ap.add_argument("--out", default="")
    ap.add_argument("--r3b85", default="")
    ap.add_argument("--r3union", default="")
    ap.add_argument("--qlo", type=int, default=0)
    ap.add_argument("--qhi", type=int, default=0)
    a = ap.parse_args()
    LAWS = {"L0": (10, 20, 32, 6, 1, 56, 120), "L2": (10, 24, 48, 6, 1, 96, 192), "EF": (10, 16, 26, 6, 1, 40, 88)}
    cfg = LAWS[a.law] + (10, 11, 11, 6, 0)
    if a.r3union:
        r3 = load_r3_slots(a.r3union)
        seen = set()
        slots = []
        for lab, (c_cfg, recs) in r3.items():
            if c_cfg[3] > 48 or lab.startswith("L4") or lab.startswith("L5"):
                continue
            for r in recs:
                sd, q, s, t = r[:4]
                if q < 3061 or q >= 8191:
                    continue
                orb = (sd, min((q, pow(s, e, q), (t * pow(pow(s, e, q), 5 * kk, q)) % q) for e in (1, 7, 4, 13) for kk in range(3)))
                if orb in seen:
                    continue
                seen.add(orb)
                slots.append(("g" if sd == 0 else "f", q, s, t))
        random.Random(a.seed).shuffle(slots)
        slots = slots[: a.n] if a.n else slots
    elif a.qhi:
        slots = sample_orbit_slots(a.qlo, a.qhi, a.n, random.Random(a.seed))
        slots = [(sd, q, s, t) for (sd, q, s, t) in slots]
    elif a.r3b85:
        r3 = load_r3_slots(a.r3b85)
        lab = {"L0": "L0_d4_b10_20_32_anchor", "L2": "L2_d4_b10_24_48", "EF": "L2_d4_b10_24_48"}[a.law]
        c_cfg, recs = r3[lab]
        pool = [(("g" if r[0] == 0 else "f"), r[1], r[2], r[3]) for r in recs]
        rng = random.Random(a.seed)
        rng.shuffle(pool)
        slots = pool[: a.n]
    else:
        rng = random.Random(a.seed)
        slots = Z.find_slots(TW, 4096, 8191, a.n, rng)
    tasks = [(sd, q, s, t, cfg, a.cells, 3) for (sd, q, s, t) in slots]
    t0 = time.time()
    if a.workers > 1:
        with Pool(a.workers) as P:
            res = P.map(scan_slot, tasks, chunksize=1)
    else:
        res = [scan_slot(tk) for tk in tasks]
    for r in res:
        print(json.dumps({k: v for k, v in r.items() if k != "anchors"}))
    if a.out:
        json.dump(dict(mode=a.mode, law=a.law, cfg=cfg, cells_log2=a.cells, seed=a.seed, qband=[a.qlo, a.qhi], slots=[list(x) for x in slots],
                       wall_s=round(time.time() - t0, 1), results=res), open(a.out, "w"))
    tot = {k: sum(r[k] for r in res) for k in ("n_raw", "n_sector", "n_prim", "n_fvor", "n_surv", "m_wide", "m_dec")}
    tot["mu_model_wide"] = sum(r["mu_model_wide"] for r in res)
    tot["mu_model_dec"] = sum(r["mu_model_dec"] for r in res)
    print("TOTAL", json.dumps(tot), "wall", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
