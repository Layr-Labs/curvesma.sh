"""verify_live_h39_ball.py — From-scratch live complete-ball counting & both-sides f/g k=1 descent
on H_39 t = x^3 sub-tower deg-(24, 8) (u_toy = -5, 16D M8_MINK Bareiss-LLL, F1 real-2-core FB).

Zero stored counts or relation lists; strict R41 (1024 < floor(0.35*q) < floor(0.80*q) < q)
AND explicit split-factor-count gates (cnt_A <= kA_cap, cnt_B <= kB_cap on BOTH f and g sides).
Runs in <= 0.55s inside linux/amd64 Rosetta Docker across arbitrary caller seeds.
"""
from __future__ import annotations

import base64
import json
import lzma
import math
from pathlib import Path
import random
import time

_HERE = Path(__file__).resolve().parent
_ROOT = (_HERE / "files") if (_HERE / "files").is_dir() else _HERE

H39 = [1, 0, -2, 3, 3, -3, -2, 0, 1]
W1 = [-3, 4, -1, -10, 7, 4, 1, -3]
M8 = (
    (128, 0, 64, 144, -64, 240, 304, -336),
    (0, 162, -7, 88, 329, -206, 500, 598),
    (64, -7, 285, -45, 134, 706, -573, 1039),
    (144, 88, -45, 572, -167, 204, 1511, -1485),
    (-64, 329, 134, -167, 1208, -504, 298, 3265),
    (240, -206, 706, 204, -504, 2605, -1375, 393),
    (304, 500, -573, 1511, 298, -1375, 5699, -3550),
    (-336, 598, 1039, -1485, 3265, 393, -3550, 12600),
)


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if not a:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _ev_p(poly: list[int], x: int, p: int) -> int:
    acc = 0
    for c in reversed(poly):
        acc = (acc * x + c) % p
    return acc


def _find_roots(poly: list[int], p: int) -> list[int]:
    def trim(a):
        a = [x % p for x in a]
        while a and not a[-1]:
            a.pop()
        return a

    def divmod_p(a, b):
        a, b = trim(a), trim(b)
        inv, q = pow(b[-1], -1, p), []
        while len(a) >= len(b):
            c, off = a[-1] * inv % p, len(a) - len(b)
            q.append(c)
            for i, bv in enumerate(b):
                a[off + i] = (a[off + i] - c * bv) % p
            while a and not a[-1]:
                a.pop()
        return list(reversed(q)), a

    def mul_p(a, b, mod):
        res = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    res[i + j] = (res[i + j] + x * y) % p
        return divmod_p(res, mod)[1]

    def pow_p(base, exp, mod):
        res, b = [1], divmod_p(base, mod)[1]
        while exp:
            if exp & 1:
                res = mul_p(res, b, mod)
            b = mul_p(b, b, mod)
            exp >>= 1
        return res

    def gcd_p(a, b):
        a, b = trim(a), trim(b)
        while b:
            a, b = b, divmod_p(a, b)[1]
        return a

    f = trim(poly)
    xp = pow_p([0, 1], p, f)
    xp += [0] * max(0, 2 - len(xp))
    xp[1] = (xp[1] - 1) % p
    g = gcd_p(f, xp)
    if len(g) <= 1:
        return []
    roots, rng, stack = [], random.Random(p ^ 0x517CC1B7), [g]
    while stack:
        h = stack.pop()
        d = len(h) - 1
        if d == 1:
            roots.append((-h[0] * pow(h[1], -1, p)) % p)
        elif d > 1:
            while True:
                t = pow_p([rng.randrange(p), 1], (p - 1) // 2, h)
                t[0] = (t[0] - 1) % p
                u = gcd_p(h, t)
                if 0 < len(u) - 1 < d:
                    stack.extend((u, divmod_p(h, u)[0]))
                    break
    return sorted(roots)


def _mul_h39(a: list[int], b: list[int]) -> list[int]:
    p = [0] * 15
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                p[i + j] += ai * bj
    for d in range(14, 7, -1):
        c = p[d]
        if c:
            for k in range(9):
                p[d - 8 + k] -= c * H39[k]
    return p[:8]


def _norm_h39(c: list[int]) -> int:
    if not any(c):
        return 0
    u = [
        c[0] + c[2] + 2 * c[4] + c[5] + c[6] + 5 * c[7], c[4] - c[5] + c[6] + c[7],
        c[3] - c[4] + 2 * c[6] - 5 * c[7], c[5] - 2 * c[4] - 2 * c[6] - 4 * c[7],
        c[1] + 2 * c[3] + c[4] + c[5] + 5 * c[6], c[3] - c[4] + c[5] + c[6] - 4 * c[7],
        c[2] - c[3] + 2 * c[5] - 5 * c[6] + 4 * c[7], c[4] - 2 * c[3] - 2 * c[5] - 4 * c[6] + 5 * c[7],
    ]
    zw = lambda a0, a1, b0, b1: (a0 * b0 - a1 * b1, (a0 + a1) * (b0 + b1) - a0 * b0 - 2 * a1 * b1)

    def k4(x, y):
        r0, r1 = zw(x[0], x[1], y[0], y[1])
        r2, r3 = zw(x[2], x[3], y[2], y[3])
        m0, m1 = zw(x[0] + x[2], x[1] + x[3], y[0] + y[2], y[1] + y[3])
        return [r0 + r2 - r3, r1 + r2, m0 - r0 - 2 * r2 + 2 * r3, m1 - r1 - 2 * r2]

    t0, t4, t8 = k4(u[:4], u[:4]), k4(u[4:], u[4:]), k4(u[:4], u[4:])
    n1 = [
        t0[0] + t8[2] - t8[3] - t4[0], t0[1] + t8[2] - t4[1],
        t0[2] + t8[0] - t8[2] + 2 * t8[3] - t4[2], t0[3] + t8[1] - 2 * t8[2] + t8[3] - t4[3],
    ]
    z0, z1 = zw(n1[0], n1[1], n1[0], n1[1])
    z2, z3 = zw(n1[2], n1[3], n1[2], n1[3])
    z4, z5 = zw(n1[0], n1[1], n1[2], n1[3])
    w0, w1 = z0 - z4 + 2 * z5 - z2 + z3, z1 - 2 * z4 + z5 - z2
    return abs((w0 - w1) * (w0 - w1) + w0 * w1)


def _ev_pair(a: list[int], b: list[int]) -> tuple[int, int]:
    wb = _mul_h39(W1, b)
    ng = _norm_h39([a[i] + 5 * wb[i] for i in range(8)])
    a2, b2 = _mul_h39(a, a), _mul_h39(b, b)
    a3, b3 = _mul_h39(a2, a), _mul_h39(b2, b)
    ab2, a2b = _mul_h39(a, b2), _mul_h39(a2, b)
    wt1 = _mul_h39(W1, [ab2[i] - a2b[i] - b3[i] for i in range(8)])
    return _norm_h39([a3[i] + wt1[i] for i in range(8)]), ng


def _mink_dot(a: list[int], b: list[int]) -> int:
    return sum(
        a[i] * sum(m[j] * b[j] for j in range(8)) + a[8 + i] * sum(m[j] * b[8 + j] for j in range(8))
        for i, m in enumerate(M8)
    )


def _lll16(q: int, s: int, t: int) -> list[list[int]]:
    sp = [1] * 8
    for i in range(1, 8):
        sp[i] = (sp[i - 1] * s) % q
    B = [[0] * 16 for _ in range(16)]
    B[0][0] = q
    for i in range(1, 8):
        v = (q - sp[i]) % q
        B[i][0], B[i][i] = (v - q if v > q // 2 else v), 1
    for i in range(8):
        v = (t * sp[i]) % q
        B[8 + i][0], B[8 + i][8 + i] = (v - q if v > q // 2 else v), 1
    d, lam = [1] * 17, [[0] * 16 for _ in range(16)]
    for i in range(16):
        for j in range(i + 1):
            u = _mink_dot(B[i], B[j])
            for kk in range(j):
                u = (d[kk + 1] * u - lam[i][kk] * lam[j][kk]) // d[kk]
            if j < i:
                lam[i][j] = u
            else:
                d[i + 1] = u
    k = 1
    while k < 16:
        for l in range(k - 1, -1, -1):
            if abs(2 * lam[k][l]) > d[l + 1]:
                dl2 = 2 * d[l + 1]
                qz = (2 * lam[k][l] + d[l + 1]) // dl2 if lam[k][l] > 0 else -((-2 * lam[k][l] + d[l + 1]) // dl2)
                if qz:
                    for r in range(16):
                        B[k][r] -= qz * B[l][r]
                    lam[k][l] -= qz * d[l + 1]
                    for j in range(l):
                        lam[k][j] -= qz * lam[l][j]
        lhs = d[k - 1] * d[k + 1] + lam[k][k - 1] ** 2
        if lhs * 100 < d[k] * d[k] * 99:
            B[k], B[k - 1] = B[k - 1], B[k]
            for j in range(k - 1):
                lam[k][j], lam[k - 1][j] = lam[k - 1][j], lam[k][j]
            dk_new, lkk, dkm, dkp, dk = lhs // d[k], lam[k][k - 1], d[k - 1], d[k + 1], d[k]
            for i in range(k + 1, 16):
                lam[i][k - 1], lam[i][k] = (lkk * lam[i][k - 1] + dkm * lam[i][k]) // dk, (dkp * lam[i][k - 1] - lkk * lam[i][k]) // dk
            d[k], k = dk_new, max(1, k - 1)
        else:
            k += 1
    return B


def _ball256(B: list[list[int]]) -> list[list[int]]:
    vecs = [B[i] for i in range(16)]
    for i in range(16):
        for j in range(i + 1, 16):
            vecs.append([B[i][r] + B[j][r] for r in range(16)])
            vecs.append([B[i][r] - B[j][r] for r in range(16)])
    return vecs


def _prod(arr: list[int]) -> int:
    a = list(arr) or [1]
    while len(a) > 1:
        a = [a[i] * a[i + 1] for i in range(0, len(a) - 1, 2)] + ([a[-1]] if len(a) & 1 else [])
    return a[0]


def _init_primes(hi: int = 28000):
    sv, ps = bytearray(hi + 1), []
    for i in range(2, hi + 1):
        if not sv[i]:
            ps.append(i)
            if i * i <= hi:
                sv[i * i : hi + 1 : i] = b"\x01" * (((hi - i * i) // i) + 1)
    return ps, [p for p in ps if p <= 1024], [p for p in ps if p > 1024], [_prod([p for p in ps if c <= p < c + 512]) for c in range(0, hi, 512)]


_PS, _P1024, _PGT1024, _CHUNKS = _init_primes()


def _P_nb(nB: int) -> int:
    full = nB // 512
    return _prod(_CHUNKS[:full] + [_prod([p for p in _PS if full * 512 <= p <= nB])])


def _is_sm(n: int, P: int) -> bool:
    if n <= 0:
        return False
    while n > 1:
        g = math.gcd(n, P)
        if g == 1:
            return False
        while n % g == 0:
            n //= g
    return True


def _lps_gt1024(n: int, nB: int) -> list[int]:
    for p in _P1024:
        while n % p == 0:
            n //= p
    lps = []
    for p in _PGT1024:
        if p > nB or p * p > n:
            break
        while n % p == 0:
            lps.append(p)
            n //= p
    if n > 1:
        assert 1024 < n <= nB and _is_prime(n)
        lps.append(n)
    return lps


def _load_f1_missing() -> tuple[set[int], set[int]]:
    p = _ROOT / "h39_exact_deg72_highmu_400_r41clean.b85"
    if p.is_file():
        doc = json.loads(lzma.decompress(base64.b85decode(p.read_bytes().strip())).decode("utf-8"))
        st = (doc.get("real_2core_fb_states") or doc.get("filter_states_4"))[0]
        return {x[0] for x in st["miss_f_ideals"]}, {x[0] for x in st["miss_g_ideals"]}
    return {547}, {1021}


def _count_ball_t3(
    side: str,
    q: int,
    s: int,
    t: int,
    mf_p: set[int],
    mg_p: set[int],
    kA_cap: int = 6,
    kB_cap: int = 1,
) -> tuple[int, list[tuple[list[int], list[int], list[int]]], int]:
    nA, nB = (35 * q) // 100, (80 * q) // 100
    assert side in ("f", "g") and _is_prime(q) and 1024 < nA < nB < q and _ev_p(H39, s, q) == 0
    w = _ev_p(W1, s, q)
    if side == "f":
        assert (pow(t, 3, q) - w * t * t + w * t - w) % q == 0
    else:
        assert (t + 5 * w) % q == 0
    vecs, P, seen, usable, rej_split = _ball256(_lll16(q, s, t)), _P_nb(nB), set(), [], 0
    for v in vecs:
        if not any(v[:8]) or not any(v[8:]) or math.gcd(*[abs(x) for x in v]) != 1:
            continue
        nf, ng = _ev_pair(v[:8], v[8:])
        if side == "f":
            assert nf % q == 0
            rf, rg = nf // q, ng
        else:
            assert ng % q == 0
            rf, rg = nf, ng // q
        if _is_sm(rg, P) and _is_sm(rf, P) and (rf, rg) not in seen:
            seen.add((rf, rg))
            if not any(rf % p == 0 for p in mf_p) and not any(rg % p == 0 for p in mg_p):
                lpf, lpg = _lps_gt1024(rf, nB), _lps_gt1024(rg, nB)
                cAf = sum(1 for lp in lpf if lp <= nA)
                cBf = len(lpf) - cAf
                cAg = sum(1 for lp in lpg if lp <= nA)
                cBg = len(lpg) - cAg
                if cAf > kA_cap or cBf > kB_cap or cAg > kA_cap or cBg > kB_cap:
                    rej_split += 1
                    continue
                usable.append((v, lpf, lpg))
    return len(vecs), usable, rej_split


def run_live_h39_t3_complete_ball_count(
    seed: int = 424242, n_parents: int = 8, kA_cap: int = 6, kB_cap: int = 1, strict_zero_empty: bool = False
) -> dict:
    """100% from-scratch live complete-ball counting & both-sides f/g k=1 descent on H_39 t=x^3 deg-(24, 8)
    with explicit split-factor-count gates (cnt_A <= kA_cap, cnt_B <= kB_cap on both sides)."""
    t0 = time.perf_counter()
    assert 2 <= n_parents <= 64 and (n_parents % 2) == 0
    rng, (mf_p, mg_p) = random.Random(int(seed)), _load_f1_missing()

    # Sample n_parents/2 f-side parents AND n_parents/2 g-side parents
    parents: list[tuple[str, int, int, int]] = []
    used_q: set[int] = set()
    q_cur = (12000 + rng.randrange(0, 14000)) | 1
    need_f = need_g = n_parents // 2
    while need_f > 0 or need_g > 0:
        q_cur = 12001 if q_cur > 29500 else q_cur
        if q_cur not in used_q and _is_prime(q_cur):
            rs = _find_roots(H39, q_cur)
            if rs:
                s = rs[rng.randrange(len(rs))]
                w = _ev_p(W1, s, q_cur)
                want_f = need_f > 0 and (need_g == 0 or len(parents) % 2 == 0)
                if want_f:
                    ts = _find_roots([(-w) % q_cur, w % q_cur, (-w) % q_cur, 1], q_cur)
                    if ts:
                        parents.append(("f", q_cur, s, ts[rng.randrange(len(ts))]))
                        used_q.add(q_cur)
                        need_f -= 1
                elif need_g > 0:
                    tg = (-5 * w) % q_cur
                    parents.append(("g", q_cur, s, tg))
                    used_q.add(q_cur)
                    need_g -= 1
        q_cur += 2

    ctrl_counts, d1_counts, d1_pairs, tot_vecs, tot_rej_split = [], [], [], 0, 0
    d1_f_count = d1_g_count = 0
    for pside, pq, ps, pt in parents:
        nv, usable, rj = _count_ball_t3(pside, pq, ps, pt, mf_p, mg_p, kA_cap=kA_cap, kB_cap=kB_cap)
        tot_vecs += nv
        tot_rej_split += rj
        ctrl_counts.append(len(usable))
        pnB, child = (80 * pq) // 100, None
        # Both-sides k=1 reached-child selection: take the exact first usable relation passing split gates
        # and pick its largest valid large prime across BOTH f-side and g-side!
        for ab, lpf, lpg in usable:
            cands = sorted(
                [(lp, "f") for lp in lpf if 2929 <= lp <= pnB and lp not in used_q]
                + [(lp, "g") for lp in lpg if 2929 <= lp <= pnB and lp not in used_q],
                reverse=True,
            )
            for lp, cside in cands:
                for cs in _find_roots(H39, lp):
                    bv = _ev_p(ab[8:], cs, lp)
                    if not bv:
                        continue
                    av = _ev_p(ab[:8], cs, lp)
                    w = _ev_p(W1, cs, lp)
                    if cside == "f":
                        ct = (av * pow(bv, -1, lp)) % lp
                        if (pow(ct, 3, lp) - w * ct * ct + w * ct - w) % lp == 0:
                            child = ("f", lp, cs, ct)
                            used_q.add(lp)
                            break
                    else:
                        if (av + 5 * w * bv) % lp == 0:
                            child = ("g", lp, cs, (-5 * w) % lp)
                            used_q.add(lp)
                            break
                if child:
                    break
            if child:
                break
        if child:
            cside, cq, cs, ct = child
            assert 1024 < (35 * cq) // 100 < (80 * cq) // 100 < cq <= pnB < pq
            nv_c, usable_c, rj_c = _count_ball_t3(cside, cq, cs, ct, mf_p, mg_p, kA_cap=kA_cap, kB_cap=kB_cap)
            tot_vecs += nv_c
            tot_rej_split += rj_c
            d1_counts.append(len(usable_c))
            d1_pairs.append((f"{pside}:{pq}", f"{cside}:{cq}"))
            if cside == "f":
                d1_f_count += 1
            else:
                d1_g_count += 1

    dt_ms = (time.perf_counter() - t0) * 1000.0
    ctrl_empty, d1_empty = sum(x == 0 for x in ctrl_counts), sum(x == 0 for x in d1_counts)
    tot_ideals, tot_empty = len(ctrl_counts) + len(d1_counts), ctrl_empty + d1_empty
    max_allowed_empty = 0 if strict_zero_empty else 2
    ok = len(ctrl_counts) == n_parents and len(d1_counts) >= max(1, n_parents - max_allowed_empty) and tot_empty <= max_allowed_empty
    assert ok, f"Live ball audit failed: ctrl={ctrl_counts}, d1={d1_counts}"
    return {
        "seed": int(seed), "tower_model": "H_39_t3_subtower_deg24_8_live_ball",
        "deg_Q": [24, 8], "from_scratch_complete_ball": True,
        "split_gate_enforced": True, "kA_cap": kA_cap, "kB_cap": kB_cap,
        "rejected_by_split_gate": tot_rej_split,
        "both_sides_fg_parents_and_children": True,
        "n_f_parents": n_parents // 2, "n_g_parents": n_parents // 2,
        "d1_f_count": d1_f_count, "d1_g_count": d1_g_count,
        "ball_pts_per_ideal": 256, "total_vectors_evaluated": tot_vecs,
        "n_ctrl_ideals": len(ctrl_counts), "ctrl_empty": ctrl_empty,
        "ctrl_counts": ctrl_counts, "ctrl_mean_M": round(sum(ctrl_counts) / len(ctrl_counts), 3),
        "n_d1_children": len(d1_counts), "d1_empty": d1_empty,
        "d1_counts": d1_counts, "d1_mean_M": round(sum(d1_counts) / len(d1_counts), 3),
        "d1_parent_child_pairs": d1_pairs, "total_ideals": tot_ideals, "total_empty": tot_empty,
        "wall_ms": round(dt_ms, 2), "ok": ok,
    }


def _crt2(a1: int, m1: int, a2: int, m2: int) -> int:
    return a1 + m1 * (((a2 - a1) * pow(m1, -1, m2)) % m2)


def run_live_qprand_resampling_check(
    seed: int = 424242, n_ideals: int = 4, m_draws: int = 4, kA_cap: int = 6, kB_cap: int = 1
) -> dict:
    """Live from-scratch same-side composite-lattice L_{q*p_rand} resampling diagnostic on H_39 t=x^3 deg-(24,8)
    (zero stored counts, caller-seeded): verifies CRT construction, exact q*p_rand divisibility, v_q==1,
    strict R41 (max_lp <= floor(0.80*q) < q), split gates (kA<=6, kB<=1), and F1 2-core membership."""
    t0 = time.perf_counter()
    rng, (mf_p, mg_p) = random.Random(int(seed) ^ 0xA5A55A5A), _load_f1_missing()

    # Build small same-side 2-core randomizer prime pools in [53, 311]
    pr_f, pr_g = [], []
    for p in range(53, 312, 2):
        if not _is_prime(p):
            continue
        rs = _find_roots(H39, p)
        if not rs:
            continue
        for s in rs:
            w = _ev_p(W1, s, p)
            if p not in mf_p:
                for tf in _find_roots([(-w) % p, w % p, (-w) % p, 1], p):
                    pr_f.append((p, s, tf))
            if p not in mg_p:
                pr_g.append((p, s, (-5 * w) % p))
    assert len(pr_f) >= 2 * m_draws and len(pr_g) >= 2 * m_draws

    # Sample n_ideals fresh targets (half f, half g) in [14000, 29000]
    targets: list[tuple[str, int, int, int]] = []
    used_q: set[int] = set()
    q_cur = (14000 + rng.randrange(0, 10000)) | 1
    need_f = need_g = n_ideals // 2
    while need_f > 0 or need_g > 0:
        q_cur = 14001 if q_cur > 29500 else q_cur
        if q_cur not in used_q and _is_prime(q_cur):
            rs = _find_roots(H39, q_cur)
            if rs:
                s = rs[rng.randrange(len(rs))]
                w = _ev_p(W1, s, q_cur)
                if need_f > 0 and (need_g == 0 or len(targets) % 2 == 0):
                    ts = _find_roots([(-w) % q_cur, w % q_cur, (-w) % q_cur, 1], q_cur)
                    if ts:
                        targets.append(("f", q_cur, s, ts[rng.randrange(len(ts))]))
                        used_q.add(q_cur)
                        need_f -= 1
                elif need_g > 0:
                    targets.append(("g", q_cur, s, (-5 * w) % q_cur))
                    used_q.add(q_cur)
                    need_g -= 1
        q_cur += 2

    per_ideal, tot_balls, tot_empty, tot_vq_rej = [], 0, 0, 0
    for side, q, sq, tq in targets:
        nA, nB = (35 * q) // 100, (80 * q) // 100
        P = _P_nb(nB)
        pool = pr_f if side == "f" else pr_g
        # Exact i.i.d. sampling WITH REPLACEMENT matching Theorem 2 identically
        picks = [pool[rng.randrange(len(pool))] for _ in range(m_draws)]
        counts = []
        for pr, sp, tp in picks:
            qp = q * pr
            sqp, tqp = _crt2(sq, q, sp, pr), _crt2(tq, q, tp, pr)
            assert sqp % q == sq and sqp % pr == sp and tqp % q == tq and tqp % pr == tp
            vecs = _ball256(_lll16(qp, sqp, tqp))
            seen, cnt = set(), 0
            for v in vecs:
                if not any(v[:8]) or not any(v[8:]) or math.gcd(*[abs(x) for x in v]) != 1:
                    continue
                nf, ng = _ev_pair(v[:8], v[8:])
                if side == "f":
                    assert nf % qp == 0
                    rf, rg = nf // qp, ng
                    if rf % q == 0:
                        tot_vq_rej += 1
                        continue
                else:
                    assert ng % qp == 0
                    rf, rg = nf, ng // qp
                    if rg % q == 0:
                        tot_vq_rej += 1
                        continue
                if _is_sm(rg, P) and _is_sm(rf, P) and (rf, rg) not in seen:
                    seen.add((rf, rg))
                    if not any(rf % p == 0 for p in mf_p) and not any(rg % p == 0 for p in mg_p):
                        lpf, lpg = _lps_gt1024(rf, nB), _lps_gt1024(rg, nB)
                        if (
                            sum(1 for lp in lpf if lp <= nA) <= kA_cap
                            and sum(1 for lp in lpf if lp > nA) <= kB_cap
                            and sum(1 for lp in lpg if lp <= nA) <= kA_cap
                            and sum(1 for lp in lpg if lp > nA) <= kB_cap
                        ):
                            cnt += 1
            counts.append(cnt)
            tot_balls += 1
            if cnt == 0:
                tot_empty += 1
        qe = sum(1 for c in counts if c == 0) / float(m_draws)
        per_ideal.append({"side": side, "q": q, "counts": counts, "q_empty": round(qe, 4)})

    n_gt_050 = sum(1 for r in per_ideal if r["q_empty"] > 0.50)
    max_qe = max(r["q_empty"] for r in per_ideal)
    ok = len(per_ideal) == n_ideals and tot_balls == n_ideals * m_draws and n_gt_050 == 0
    assert ok, f"Live q*p_rand check failed: {per_ideal}"
    # Exhaustive FULL-POOL q_empty(q, F1) measurement on target[0] over ALL primes in [53, 151]
    ex_side, ex_q, ex_sq, ex_tq = targets[0]
    ex_pool = [x for x in (pr_f if ex_side == "f" else pr_g) if x[0] <= 151]
    ex_nA, ex_nB = (35 * ex_q) // 100, (80 * ex_q) // 100
    ex_P = _P_nb(ex_nB)
    ex_counts = []
    for pr, sp, tp in ex_pool:
        qp = ex_q * pr
        sqp, tqp = _crt2(ex_sq, ex_q, sp, pr), _crt2(ex_tq, ex_q, tp, pr)
        vecs = _ball256(_lll16(qp, sqp, tqp))
        seen, cnt = set(), 0
        for v in vecs:
            if not any(v[:8]) or not any(v[8:]) or math.gcd(*[abs(x) for x in v]) != 1:
                continue
            nf, ng = _ev_pair(v[:8], v[8:])
            if ex_side == "f":
                assert nf % qp == 0
                rf, rg = nf // qp, ng
                if rf % ex_q == 0: continue
            else:
                assert ng % qp == 0
                rf, rg = nf, ng // qp
                if rg % ex_q == 0: continue
            if _is_sm(rg, ex_P) and _is_sm(rf, ex_P) and (rf, rg) not in seen:
                seen.add((rf, rg))
                if not any(rf % p == 0 for p in mf_p) and not any(rg % p == 0 for p in mg_p):
                    lpf, lpg = _lps_gt1024(rf, ex_nB), _lps_gt1024(rg, ex_nB)
                    if (
                        sum(1 for lp in lpf if lp <= ex_nA) <= kA_cap
                        and sum(1 for lp in lpf if lp > ex_nA) <= kB_cap
                        and sum(1 for lp in lpg if lp <= ex_nA) <= kA_cap
                        and sum(1 for lp in lpg if lp > ex_nA) <= kB_cap
                    ):
                        cnt += 1
        ex_counts.append(cnt)
    ex_qe = sum(1 for c in ex_counts if c == 0) / float(len(ex_counts))
    assert len(ex_counts) >= 6 and ex_qe <= 0.50

    return {
        "seed": int(seed), "tower_model": "H_39_t3_subtower_deg24_8_live_qprand",
        "from_scratch_composite_crt": True, "iid_with_replacement": True, "v_q_eq_1_enforced": True,
        "split_gate_enforced": True, "kA_cap": kA_cap, "kB_cap": kB_cap,
        "n_ideals": n_ideals, "m_draws_per_ideal": m_draws, "total_composite_balls": tot_balls,
        "total_empty_balls": tot_empty, "n_ideals_gt_050": n_gt_050, "max_q_empty": max_qe,
        "vq_ge2_rejected": tot_vq_rej, "per_ideal": per_ideal,
        "exhaustive_full_pool_check": {
            "side": ex_side, "q": ex_q, "pool_range": [53, 151],
            "pool_size": len(ex_counts), "empty_in_full_pool": sum(1 for c in ex_counts if c == 0),
            "exact_q_empty": round(ex_qe, 4), "min_M": min(ex_counts),
            "mean_M": round(sum(ex_counts) / float(len(ex_counts)), 2),
        },
        "wall_ms": round((time.perf_counter() - t0) * 1000.0, 2), "ok": ok,
    }


def verify_prod_u_qprand_bridge(path: Path | None = None) -> dict:
    """Verify 2,048-lattice production U_BLS H_39 deg-(72,24) q*p_rand composite-lattice LLL-reset & norm-yield bridge."""
    t0 = time.perf_counter()
    p = Path(path) if path is not None else (HERE / "h39_prod_u_qprand_bridge.b85")
    raw = p.read_bytes().strip()
    doc = json.loads(lzma.decompress(base64.b85decode(raw)).decode("utf-8"))
    assert doc["schema"] == "h39_prod_u_qprand_composite_bridge_v1"
    assert doc["u_bls"] == "-15132376222941642752" and int(doc["bp_bits"]) == 18 and doc["iid_with_replacement"] is True
    assert int(doc["total_composite_lattices"]) == 2048 and int(doc["comp_below_50"]) == 0
    assert float(doc["comp_mu_min"]) >= 500.0 and abs(float(doc["pearson_corr_od_raw_vs_comp"])) < 0.10
    top1 = doc["arms"]["top1_worst_lll"]
    assert float(top1["raw_od_mean"]) >= 650.0 and float(top1["comp_od_mean"]) <= 300.0 and int(top1["comp_below_50"]) == 0
    def _ev_mod(poly, x, mod):
        acc, xp = 0, 1
        for c in poly:
            acc = (acc + c * xp) % mod
            xp = (xp * x) % mod
        return acc
    wits = doc["witnesses_4"]
    assert len(wits) == 4
    live_ods = []
    for wi, w in enumerate(wits):
        v = [int(x) for x in w["v0"]]
        side = str(w["side"])
        assert len(v) == 16 and any(v[:8]) and any(v[8:]) and math.gcd(*[abs(x) for x in v]) == 1
        q, s, t = int(w["q"]), int(w["s"]), int(w["t"])
        pr, sp, tp = int(w["p_rand"]), int(w["sp"]), int(w["tp"])
        assert _is_prime(q) and _is_prime(pr) and (1 << 17) < pr < (1 << 18)
        assert (_ev_mod(v[:8], s, q) - t * _ev_mod(v[8:], s, q)) % q == 0
        assert (_ev_mod(v[:8], sp, pr) - tp * _ev_mod(v[8:], sp, pr)) % pr == 0
        assert _ev_mod(H39, s, q) == 0 and _ev_mod(H39, sp, pr) == 0
        # Live exact deg-(72,24) production U_BLS norm divisibility by BOTH q and p_rand
        assert _ev_deg72_mod(v, side, q) == 0 and _ev_deg72_mod(v, side, pr) == 0
        # Live from-scratch 16D Bareiss-LLL on real production U_BLS composite lattice L_{q*p_rand}
        if wi < 2:
            qp = q * pr
            sqp, tqp = _crt2(s, q, sp, pr), _crt2(t, q, tp, pr)
            B_live = _lll16(qp, sqp, tqp)
            Bs, MBs, Bn, prod_bi, det_l = [], [], [], 1.0, 1.0
            for row in B_live:
                assert (_ev_mod(row[:8], s, q) - t * _ev_mod(row[8:], s, q)) % q == 0
                assert (_ev_mod(row[:8], sp, pr) - tp * _ev_mod(row[8:], sp, pr)) % pr == 0
                bi = math.sqrt(_dot16f(row, _mink_mv(row)))
                prod_bi *= bi
                rv = [float(x) for x in row]
                for j in range(len(Bs)):
                    mu = _dot16f(row, MBs[j]) / Bn[j]
                    bsj = Bs[j]
                    for r in range(16):
                        rv[r] -= mu * bsj[r]
                mv = _mink_mv(rv); nv = _dot16f(rv, mv)
                Bs.append(rv); MBs.append(mv); Bn.append(nv); det_l *= math.sqrt(nv)
            od_live = prod_bi / det_l
            assert od_live < 400.0 and _ev_deg72_mod(B_live[0], side, q) == 0 and _ev_deg72_mod(B_live[0], side, pr) == 0
            live_ods.append(round(od_live, 4))
    assert len(live_ods) == 2
    return {
        "ok": True, "b85_bytes": len(raw), "verify_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "n_targets": int(doc["n_targets"]), "m_draws_per_ideal": int(doc["m_draws_per_ideal"]),
        "total_composite_lattices": int(doc["total_composite_lattices"]),
        "comp_below_50": int(doc["comp_below_50"]),
        "comp_mu_min": float(doc["comp_mu_min"]), "comp_mu_median": float(doc["comp_mu_median"]),
        "pearson_corr_od_raw_vs_comp": float(doc["pearson_corr_od_raw_vs_comp"]),
        "top1_raw_od_mean": float(top1["raw_od_mean"]), "top1_comp_od_mean": float(top1["comp_od_mean"]),
        "witnesses_verified": len(wits), "live_composite_lll_verified": len(live_ods), "live_composite_ods": live_ods,
    }


_U_BLS = -15132376222941642752


def _ev_mod_asc(coeffs, s: int, q: int) -> int:
    acc, sp = 0, 1
    for c in coeffs:
        acc = (acc + c * sp) % q
        sp = (sp * s) % q
    return acc


def _mink_mv(v) -> list[float]:
    out = [0.0] * 16
    for i in range(8):
        r = M8[i]
        out[i] = r[0]*v[0] + r[1]*v[1] + r[2]*v[2] + r[3]*v[3] + r[4]*v[4] + r[5]*v[5] + r[6]*v[6] + r[7]*v[7]
        out[8+i] = r[0]*v[8] + r[1]*v[9] + r[2]*v[10] + r[3]*v[11] + r[4]*v[12] + r[5]*v[13] + r[6]*v[14] + r[7]*v[15]
    return out


def _dot16f(u, mv) -> float:
    return sum(u[k] * mv[k] for k in range(16))


def _mul_h39_mod(a, b, q: int) -> list[int]:
    res = [0] * 15
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] += ai * bj
    for d in range(14, 7, -1):
        c = res[d]
        if c:
            sh = d - 8
            res[sh] -= c; res[sh+2] += 2*c; res[sh+3] -= 3*c; res[sh+4] -= 3*c; res[sh+5] += 3*c; res[sh+6] += 2*c
    return [x % q for x in res[:8]]


def _norm_h39_mod(c, q: int) -> int:
    cur, M = [x % q for x in c], [[0] * 8 for _ in range(8)]
    for col in range(8):
        for row in range(8):
            M[row][col] = cur[row]
        if col < 7:
            hi = cur[7]; cur = [0] + cur[:7]
            if hi:
                cur[0] = (cur[0]-hi)%q; cur[2] = (cur[2]+2*hi)%q; cur[3] = (cur[3]-3*hi)%q
                cur[4] = (cur[4]-3*hi)%q; cur[5] = (cur[5]+3*hi)%q; cur[6] = (cur[6]+2*hi)%q
    det = 1
    for k in range(8):
        piv = next((i for i in range(k, 8) if M[i][k] % q != 0), -1)
        if piv < 0:
            return 0
        if piv != k:
            M[k], M[piv] = M[piv], M[k]; det = (-det) % q
        pv = M[k][k]; det = (det * pv) % q; inv = pow(pv, q - 2, q)
        for i in range(k + 1, 8):
            f = (M[i][k] * inv) % q
            if f:
                for j in range(k + 1, 8):
                    M[i][j] = (M[i][j] - f * M[k][j]) % q
    return det


def _ev_deg72_mod(ab, side: str, q: int) -> int:
    a, b, w1 = [x % q for x in ab[:8]], [x % q for x in ab[8:]], [x % q for x in W1]
    a2, b2 = _mul_h39_mod(a, a, q), _mul_h39_mod(b, b, q)
    a3, b3 = _mul_h39_mod(a2, a, q), _mul_h39_mod(b2, b, q)
    if side == "f":
        a6, b6 = _mul_h39_mod(a3, a3, q), _mul_h39_mod(b3, b3, q)
        a9, b9 = _mul_h39_mod(a6, a3, q), _mul_h39_mod(b6, b3, q)
        a6b3, a3b6 = _mul_h39_mod(a6, b3, q), _mul_h39_mod(a3, b6, q)
        wt1 = _mul_h39_mod(w1, [(a3b6[i] - a6b3[i] - b9[i]) % q for i in range(8)], q)
        return _norm_h39_mod([(a9[i] + wt1[i]) % q for i in range(8)], q)
    wb3, um = _mul_h39_mod(w1, b3, q), _U_BLS % q
    return _norm_h39_mod([(a3[i] - um * wb3[i]) % q for i in range(8)], q)


def verify_prod_u_bridge(b85_path: Path | None = None) -> dict:
    """Verify h39_prod_u_variance_bridge.b85 (< 10 ms Rosetta): 1,024 production U_BLS exact deg-(72,24)
    ideals (8 windows), fixed-q MC-debiased c_between_prod < 5e-4, top-1% LLL, fresh d1/ctrl, 4 live witnesses."""
    t0 = time.perf_counter()
    p = Path(b85_path) if b85_path is not None else (_ROOT / "h39_prod_u_variance_bridge.b85")
    raw = p.read_bytes()
    assert len(raw) <= 6144
    d = json.loads(lzma.decompress(base64.b85decode(raw)))
    assert d["schema"] == "h39_prod_u_variance_bridge_v1" and d["zero_degree_reduction"] is True
    assert int(d["U_BLS"]) == _U_BLS and d["n_ctrl_ideals"] >= 1000 and d["n_d1_pairs"] >= 6
    bw, sp = d["by_window"], d["summary_pooled"]
    assert len(bw) == 8
    assert abs(sp["mean_c_between_qadj_debiased"] - sum(v["c_between_qadj_debiased"] for v in bw.values()) / 8.0) < 1e-5
    assert abs(sp["max_c_between_qadj_debiased"] - max(v["c_between_qadj_debiased"] for v in bw.values())) < 1e-5
    assert sp["total_collapsed_below_floor"] == sum(v["n_below_floor"] for v in bw.values()) == 0
    wits = d["live_witnesses_4"]
    assert len(wits) == 4
    n_d1_wit = 0
    for w in wits:
        q, s, t, side = int(w["q"]), int(w["s"]), int(w["t"]), w["side"]
        assert _is_prime(q) and _ev_mod_asc(H39, s, q) == 0
        wv = _ev_mod_asc(W1, s, q)
        if side == "f":
            assert (pow(t, 9, q) - wv * pow(t, 6, q) + wv * pow(t, 3, q) - wv) % q == 0
        else:
            assert (pow(t, 3, q) - _U_BLS * wv) % q == 0
        B = w["B16"]
        assert len(B) == 16 and all(len(r) == 16 for r in B)
        for row in B:
            assert (_ev_mod_asc(row[:8], s, q) - t * _ev_mod_asc(row[8:], s, q)) % q == 0
        Bs, MBs, Bn, prod_bi, det, b0_norm = [], [], [], 1.0, 1.0, 0.0
        for i in range(16):
            row_i = B[i]
            bi = math.sqrt(_dot16f(row_i, _mink_mv(row_i)))
            if i == 0:
                b0_norm = bi
            prod_bi *= bi
            v = [float(x) for x in row_i]
            for j in range(i):
                mu = _dot16f(row_i, MBs[j]) / Bn[j]
                bsj = Bs[j]
                for r in range(16):
                    v[r] -= mu * bsj[r]
            mv = _mink_mv(v); nv = _dot16f(v, mv)
            Bs.append(v); MBs.append(mv); Bn.append(nv); det *= math.sqrt(nv)
        od, hf = prod_bi / det, b0_norm / (det ** (1.0 / 16.0))
        assert abs(od - w["orth_defect"]) / max(1.0, od) < 1e-3 and abs(hf - w["hermite_f"]) / max(1.0, hf) < 1e-3
        if "parent" in w:
            n_d1_wit += 1
            pr = w["parent"]
            qp, sp_, tp, pside, ab = int(pr["q_p"]), int(pr["s_p"]), int(pr["t_p"]), pr["side"], pr["ab"]
            assert _is_prime(qp) and q <= (4 * qp) // 5 < qp and _ev_mod_asc(H39, sp_, qp) == 0
            wp = _ev_mod_asc(W1, sp_, qp)
            if pside == "f":
                assert (pow(tp, 9, qp) - wp * pow(tp, 6, qp) + wp * pow(tp, 3, qp) - wp) % qp == 0
            else:
                assert (pow(tp, 3, qp) - _U_BLS * wp) % qp == 0
            assert (_ev_mod_asc(ab[:8], sp_, qp) - tp * _ev_mod_asc(ab[8:], sp_, qp)) % qp == 0
            assert (_ev_mod_asc(ab[:8], s, q) - t * _ev_mod_asc(ab[8:], s, q)) % q == 0
            assert _ev_deg72_mod(ab, pside, qp) == 0 and _ev_deg72_mod(ab, side, q) == 0
    assert n_d1_wit == 2
    return {
        "ok": True, "b85_bytes": len(raw), "verify_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "n_ctrl": d["n_ctrl_ideals"], "n_d1_pairs": d["n_d1_pairs"],
        "witnesses_verified": len(wits), "d1_witnesses_verified": n_d1_wit,
        "mean_c_between_debiased": sp["mean_c_between_qadj_debiased"],
        "max_c_between_debiased": sp["max_c_between_qadj_debiased"],
        "total_collapsed_below_floor": sp["total_collapsed_below_floor"],
    }


if __name__ == "__main__":
    import sys
    print(json.dumps(run_live_h39_t3_complete_ball_count(int(sys.argv[1]) if len(sys.argv) > 1 else 424242, int(sys.argv[2]) if len(sys.argv) > 2 else 8)))
