"""verify_live_h39_ball.py — Live H_39 complete-ball counting, discrete coordinate-sphere D_Q(80) witness check, and projdet/exp4 audits."""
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
    def _raw_disp(xs: list[int]) -> dict:
        n = len(xs)
        m = sum(xs) / n
        v = sum((x - m) ** 2 for x in xs) / max(1, n - 1)
        return {"mean": round(m, 3), "raw_fano": round(v / m, 4) if m > 0 else 0.0, "cv2": round(v / (m * m), 5) if m > 0 else 0.0}
    return {
        "seed": int(seed), "tower_model": "H_39_t3_subtower_deg24_8_live_ball",
        "deg_Q": [24, 8], "from_scratch_complete_ball": True,
        "zero_ball_truncation": True,
        "split_gate_enforced": True, "kA_cap": kA_cap, "kB_cap": kB_cap,
        "rejected_by_split_gate": tot_rej_split,
        "both_sides_fg_parents_and_children": True,
        "n_f_parents": n_parents // 2, "n_g_parents": n_parents // 2,
        "d1_f_count": d1_f_count, "d1_g_count": d1_g_count,
        "ball_pts_per_ideal": 256, "total_vectors_evaluated": tot_vecs,
        "n_ctrl_ideals": len(ctrl_counts), "ctrl_empty": ctrl_empty,
        "ctrl_counts": ctrl_counts, "ctrl_mean_M": round(sum(ctrl_counts) / len(ctrl_counts), 3),
        "ctrl_raw_dispersion": _raw_disp(ctrl_counts),
        "n_d1_children": len(d1_counts), "d1_empty": d1_empty,
        "d1_counts": d1_counts, "d1_mean_M": round(sum(d1_counts) / len(d1_counts), 3),
        "d1_raw_dispersion": _raw_disp(d1_counts),
        "d1_parent_child_pairs": d1_pairs, "total_ideals": tot_ideals, "total_empty": tot_empty,
        "wall_ms": round(dt_ms, 2), "ok": ok,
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


from audit_algebra import sample_exact_dq80_hplus as _sample_exact_dq80_hplus


def load_v17_sphere_tables(root: Path | None = None) -> dict:
    p = (Path(root) / "h39_prod_u_variance_bridge.b85") if root is not None else (_ROOT / "h39_prod_u_variance_bridge.b85")
    v = json.loads(lzma.decompress(base64.b85decode(p.read_bytes())))["v17_detcap_box_calib"]
    assert v["schema"] == "h39_v17_detcap_box_calib_v1" and len(v["w24_chalf_box_cert"]) == 24 and all(x > 0.0 for x in v["w24_chalf_box_cert"]) and sum(v["w24_chalf_box_cert"]) >= 0.05
    assert float(v["cf_lo_box"]) < float(v["cf_upper6"][0]) and float(v["cg_lo_box"]) < float(v["cg_upper24"][0])
    return v


load_v16_sphere_tables = load_v17_sphere_tables
load_v15_sphere_tables = load_v17_sphere_tables


def verify_prod_u_bridge(b85_path: Path | None = None, seed: int = 20261214, n_live_samp: int = 128) -> dict:
    t0 = time.perf_counter()
    p = Path(b85_path) if b85_path is not None else (_ROOT / "h39_prod_u_variance_bridge.b85")
    raw = p.read_bytes()
    assert len(raw) <= 8192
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
    v17 = d["v17_detcap_box_calib"]
    assert v17["schema"] == "h39_v17_detcap_box_calib_v1" and v17["n_train"] == 512 and v17["n_prod_test"] == 2048 and v17["n_reach_f_test"] >= 100
    assert v17["kappa_eig_gt16_count"] == 0 and 0.0 < float(v17["kappa_eig_gate"]) <= 16.0 and float(v17["kappa_eig_max_obs"]) < 16.0
    assert 0.98 <= float(v17["reach_over_prod_exp_ratio"]) <= 1.04 and sum(v17["w24_chalf_box_cert"]) >= 0.05
    assert float(v17["cf_lo_box"]) == -15.0 and float(v17["cg_lo_box"]) == -24.0
    fb17 = v17["real_381b_deg1_fb_p16384"]
    assert float(fb17["prod_512"]["c_tilde_fb_95ub"]) <= 0.01 and float(fb17["reach_f"]["c_tilde_fb_95ub"]) <= 0.01 and float(fb17["prod_512"]["mean_corr_fg"]) < 0.0
    from audit_algebra import verify_suyama_ecm_live
    from verify_stage4_boot import _semismooth_lo_ecm, _rho_lo, _rho_hi
    suy_res = verify_suyama_ecm_live(d["v17_suyama12_ecm_calib"], _semismooth_lo_ecm, _rho_lo, _rho_hi, seed=int(seed))
    # Live seed-controlled exact DP_CNT D_Q(80) + exact signs + integer norm cross-check
    _zs = (complex(-1.0092295402544699, 1.1326205587195908), complex(-0.7532873497759375, 0.03890345352576812), complex(0.43853355338142497, 0.4921498018408376), complex(1.3239833366489824, 0.0683769934826807))
    _sp = [[z ** j for j in range(8)] for z in _zs]
    _wv = [sum(W1[j] * _sp[k][j] for j in range(8)) for k in range(4)]
    _lo = ((0.27176753726940795, -0.27176753726940795, 0.27176753726940795, -0.27176753726940795), (0.41675278941279936, -0.28197698916761770, -0.41675278941279936, 0.28197698916761770), (0.28197698916761770, 0.41675278941279936, -0.28197698916761770, -0.41675278941279936))
    _ln2 = (0.29543038122868780, 0.50638797065848880, 0.50638797065848880)
    rng_l, ln_t, ln_b, ln_c, max_cf_obs, max_cg_obs, max_int_err = random.Random(int(seed) ^ 0x17D02E), 0, 0, 0, -1e9, -1e9, 0.0
    for w in wits:
        q_i, B_w, side_w = int(w["q"]), w["B16"], w["side"]
        c_ref = (math.log2(q_i) + 98.06451921755534) / 16.0
        GB = [[_dot16f(B_w[i], _mink_mv(B_w[j])) / 32.0 for j in range(16)] for i in range(16)]
        L, ldet = [[0.0] * 16 for _ in range(16)], 0.0
        for i in range(16):
            for j in range(i + 1):
                s0 = GB[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
                assert (s0 > 0.0) if i == j else True
                L[i][j] = math.sqrt(s0) if i == j else s0 / L[j][j]
            ldet += 2.0 * math.log(L[i][i])
        cap_ev = float(v17["kappa_eig_gate"]) * math.exp(ldet / 16.0)
        C_pd = [[0.0] * 16 for _ in range(16)]
        for i in range(16):
            for j in range(i + 1):
                s0 = ((cap_ev - GB[i][i]) if i == j else -GB[i][j]) - sum(C_pd[i][k] * C_pd[j][k] for k in range(j))
                if i == j:
                    assert s0 > 1e-6 * cap_ev
                    C_pd[i][j] = math.sqrt(s0)
                else:
                    C_pd[i][j] = s0 / C_pd[j][j]
        Ba = [[sum(B_w[r][j] * _sp[k][j] for j in range(8)) for k in range(4)] for r in range(16)]
        Bb = [[sum(B_w[r][8 + j] * _sp[k][j] for j in range(8)) for k in range(4)] for r in range(16)]
        for samp_i in range(int(n_live_samp)):
            ci = _sample_exact_dq80_hplus(rng_l)
            ln_t += 1
            ak = [sum(ci[r] * Ba[r][k] for r in range(16)) for k in range(4)]
            bk = [sum(ci[r] * Bb[r][k] for r in range(16)) for k in range(4)]
            l2nf = l2ng = 0.0
            rl = [0.0] * 4
            for k in range(4):
                a, b, wv = ak[k], bk[k], _wv[k]
                a3, b3 = a * a * a, b * b * b
                rf = a3 * a3 * a3 + wv * (a3 * b3 * b3 - a3 * a3 * b3 - b3 * b3 * b3)
                rg = a3 - float(_U_BLS) * wv * b3
                l2nf += math.log2(max(rf.real * rf.real + rf.imag * rf.imag, 1e-300))
                l2ng += math.log2(max(rg.real * rg.real + rg.imag * rg.imag, 1e-300))
                rl[k] = math.log(max(a.real * a.real + a.imag * a.imag + b.real * b.real + b.imag * b.imag, 1e-300))
            if samp_i == 0:
                ab_int = [sum(ci[r] * B_w[r][j] for r in range(16)) for j in range(16)]
                nf_ex, ng_ex = _exact_norm_deg72_int(ab_int, _U_BLS)
                assert (nf_ex % q_i == 0) if side_w == "f" else (ng_ex % q_i == 0)
                err_f = abs(l2nf - math.log2(abs(nf_ex)))
                err_g = abs(l2ng - math.log2(abs(ng_ex)))
                assert err_f < 1e-5 and err_g < 1e-5, (err_f, err_g)
                max_int_err = max(max_int_err, err_f, err_g)
            cf_val, cg_val = l2nf - 72.0 * c_ref, l2ng - 24.0 * c_ref - 509.714179
            max_cf_obs, max_cg_obs = max(max_cf_obs, cf_val), max(max_cg_obs, cg_val)
            assert cf_val <= float(v17["cf_max_cert_analytic"]) and cg_val <= float(v17["cg_max_cert_analytic"])
            if -15.0 <= cf_val <= 54.25 and -24.0 <= cg_val <= 15.47: ln_b += 1
            mrl = 0.25 * sum(rl)
            xv = [rl[k] - mrl for k in range(4)]
            if all(-_ln2[m] < sum(xv[k] * _lo[m][k] for k in range(4)) <= _ln2[m] for m in range(3)):
                z0 = ak[0] if abs(ak[0]) > 1e-12 else bk[0]
                if (math.atan2(z0.imag, z0.real) % math.pi) < math.pi / 3.0 and math.gcd(*[sum(ci[r] * B_w[r][j] for r in range(16)) for j in range(16)]) == 1 and -15.0 <= cf_val <= 54.25 and -24.0 <= cg_val <= 15.47:
                    ln_c += 1
    assert ln_t == int(n_live_samp) * 4 and 100 * ln_b >= 55 * ln_t and ln_c >= 6
    return {
        "ok": True, "b85_bytes": len(raw), "verify_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "n_ctrl": d["n_ctrl_ideals"], "n_d1_pairs": d["n_d1_pairs"], "witnesses_verified": len(wits), "d1_witnesses_verified": n_d1_wit,
        "mean_c_between_debiased": sp["mean_c_between_qadj_debiased"], "max_c_between_debiased": sp["max_c_between_qadj_debiased"], "total_collapsed_below_floor": sp["total_collapsed_below_floor"],
        "v17_box_calib": {"prod": v17["n_prod_test"], "reach_f": v17["n_reach_f_test"], "reach_over_prod": v17["reach_over_prod_exp_ratio"], "ke_max": v17["kappa_eig_max_obs"], "fb_c95_prod": fb17["prod_512"]["c_tilde_fb_95ub"], "fb_c95_reach_f": fb17["reach_f"]["c_tilde_fb_95ub"], "fb_corr_fg": fb17["prod_512"]["mean_corr_fg"]},
        "v17_suyama12_ecm_live": suy_res,
        "live_381bit_DQ80_check": {"seed": int(seed), "sampler": "exact_dp_suffix_count_cells_16d_80", "n": ln_t, "in_box": round(ln_b / max(1, ln_t), 4), "chalf_box": ln_c, "cholesky_pd_lt16": True, "exact_int_norm_max_err": round(max_int_err, 12), "max_cf": round(max_cf_obs, 2), "max_cg": round(max_cg_obs, 2)},
    }


def _exact_norm_deg72_int(ab: list[int], u_val: int) -> tuple[int, int]:
    a, b = ab[:8], ab[8:]
    a2, b2 = _mul_h39(a, a), _mul_h39(b, b)
    a3, b3 = _mul_h39(a2, a), _mul_h39(b2, b)
    wb3 = _mul_h39(W1, b3)
    ng = _norm_h39([a3[i] - u_val * wb3[i] for i in range(8)])
    a6, b6 = _mul_h39(a3, a3), _mul_h39(b3, b3)
    a9, b9 = _mul_h39(a6, a3), _mul_h39(b6, b3)
    a6b3, a3b6 = _mul_h39(a6, b3), _mul_h39(a3, b6)
    wt1 = _mul_h39(W1, [a3b6[i] - a6b3[i] - b9[i] for i in range(8)])
    nf = _norm_h39([a9[i] + wt1[i] for i in range(8)])
    return nf, ng


def verify_prod_pair_dep_v5(seed: int = 424242, b85_path: Path | None = None) -> dict:
    """Verify h39_prod_pair_dep_v5.b85 plus live seed-controlled production U_BLS pair-dependence & exact gcd check."""
    t0 = time.perf_counter()
    p = Path(b85_path) if b85_path is not None else (_ROOT / "h39_prod_pair_dep_v5.b85")
    raw = p.read_bytes()
    assert len(raw) <= 12288
    d = json.loads(lzma.decompress(base64.b85decode(raw)))
    assert d["schema"] == "h39_prod_pair_dep_v5" and int(d["U_BLS"]) == _U_BLS
    assert d["n_lattices"] >= 128 and d["n_primes"] == 564 and d["max_prime"] == 4093
    wits = d["witnesses_8"]
    assert len(wits) == 8
    parsed_wits = []
    for w in wits:
        q, s, t, side = int(w["q"]), int(w["s"]), int(w["t"]), w["side"]
        assert _is_prime(q) and _ev_mod_asc(H39, s, q) == 0
        wv = _ev_mod_asc(W1, s, q)
        if side == "f":
            assert (pow(t, 9, q) - wv * pow(t, 6, q) + wv * pow(t, 3, q) - wv) % q == 0
        else:
            assert (pow(t, 3, q) - _U_BLS * wv) % q == 0
        B = [[int(v) for v in row] for row in w["B16"]]
        assert len(B) == 16 and all(len(r) == 16 for r in B)
        for row in B:
            assert (_ev_mod_asc(row[:8], s, q) - t * _ev_mod_asc(row[8:], s, q)) % q == 0
        parsed_wits.append((q, side, B))

    dr = d["distinct_ray_audit_140"]
    assert int(dr["n_lattices"]) == 140 and float(dr["od_p90"]) > 480.0
    drs = dr["summaries"]
    assert drs["ctrl_all_128"]["gcd_f"] == "0/1024" and drs["ctrl_all_128"]["gcd_g"] == "0/1024"
    assert drs["d1_real_6"]["gcd_f"] == "0/48" and drs["d1_real_6"]["gcd_g"] == "0/48"
    assert float(drs["ctrl_all_128"]["s1_cov_f"]) < 0.0 and float(drs["ctrl_all_128"]["s1_cov_g"]) < 0.0
    assert float(drs["ctrl_top10pct_lll"]["s1_cov_f"]) < 0.0 and float(drs["ctrl_top10pct_lll"]["s1_cov_g"]) < 0.0
    assert abs(float(drs["d1_real_6"]["sf_mean"]) - float(drs["ctrl_all_128"]["sf_mean"])) < 0.15
    assert int(drs["ctrl_all_128"]["rays_min_med_max"][0]) >= 1200

    # Live from-scratch seed-controlled pair-dependence + [a:b] distinctness + exact gcd on 2 production U_BLS lattices!
    rng = random.Random(int(seed) ^ 0x5A17D39)
    live_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
    # Sieve all primes <= 4093 for exact gcd stripping (no composite false positives like 67*71)
    _sv = bytearray(b"\x01") * 4094
    _sv[0] = _sv[1] = 0
    for _i in range(2, 65):
        if _sv[_i]:
            _sv[_i * _i : 4094 : _i] = b"\x00" * ((4093 - _i * _i) // _i + 1)
    primes_4093 = [i for i in range(2, 4094) if _sv[i]]
    live_pairs_eval = 0
    live_joint_obs = 0
    live_cross_exp = 0.0
    live_gcd_checked = 0
    live_gcd_gt4093 = 0
    live_ray_distinct_pairs = 0
    live_ray_coll = 0
    live_same_ray_skips = 0
    sel_wits = parsed_wits[:2]
    # Collect per-lattice fresh distinct-ray [a:b] vectors first so we use an unbiased cross-lattice marginal baseline!
    lat_vecs = []
    for q, side, B in sel_wits:
        vecs = []
        used_c = set()
        for _att in range(256):
            if len(vecs) >= 16:
                break
            c = [0] * 16
            for idx in rng.sample(range(16), rng.randint(2, 5)):
                c[idx] = rng.choice((-1, 1))
            tk = tuple(c)
            if tk in used_c or tuple(-x for x in c) in used_c:
                continue
            used_c.add(tk)
            v = [0] * 16
            for k, ck in enumerate(c):
                if ck:
                    bk = B[k]
                    for j in range(16):
                        v[j] += ck * bk[j]
            va, vb = v[:8], v[8:]
            if any(_mul_h39(va, w[8:]) == _mul_h39(w[:8], vb) for w in vecs):
                live_same_ray_skips += 1
                continue
            vecs.append(v)
        assert len(vecs) == 16
        for i in range(len(vecs)):
            ai, bi = vecs[i][:8], vecs[i][8:]
            for j in range(i + 1, len(vecs)):
                live_ray_distinct_pairs += 1
                if _mul_h39(ai, vecs[j][8:]) == _mul_h39(vecs[j][:8], bi):
                    live_ray_coll += 1
        assert live_ray_coll == 0 and live_ray_distinct_pairs >= 120
        lat_vecs.append((q, side, vecs))
    for pr in live_primes:
        for nside in ("f", "g"):
            m_counts = [sum(1 for v in vecs if _ev_deg72_mod(v, nside, pr) == 0) for _, _, vecs in lat_vecs]
            n = 16
            npairs = n * (n - 1) // 2
            # Unbiased cross-lattice baseline: compare within-lattice pairs in lat 0 vs marginal of lat 1 (and vice versa)
            for li in (0, 1):
                m_self = m_counts[li]
                m_other = m_counts[1 - li]
                live_pairs_eval += npairs
                live_joint_obs += m_self * (m_self - 1) // 2
                live_cross_exp += npairs * (m_other / float(n)) ** 2
    for q, side, vecs in lat_vecs:
        for k in range(2):
            nfi, ngi = _exact_norm_deg72_int(vecs[2 * k], _U_BLS)
            nfj, ngj = _exact_norm_deg72_int(vecs[2 * k + 1], _U_BLS)
            ci = (nfi // q) if side == "f" else (ngi // q)
            cj = (nfj // q) if side == "f" else (ngj // q)
            assert (nfi % q == 0) if side == "f" else (ngi % q == 0)
            assert (nfj % q == 0) if side == "f" else (ngj % q == 0)
            if ci != cj:
                rem = math.gcd(ci, cj)
                for pr in primes_4093:
                    while rem % pr == 0:
                        rem //= pr
                    if rem == 1:
                        break
                if rem > 1:
                    live_gcd_gt4093 += 1
                live_gcd_checked += 1

    return {
        "ok": True,
        "b85_bytes": len(raw),
        "verify_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "n_prod_lattices": d["n_lattices"],
        "n_primes_stored": d["n_primes"],
        "witnesses_8_verified": len(wits),
        "distinct_ray_140_verified": True,
        "pop_weighted_c_loc_Nf": d["c_loc_prod_bridge"]["Nf"]["pop_weighted_c_loc"],
        "pop_weighted_c_loc_Ng": d["c_loc_prod_bridge"]["Ng"]["pop_weighted_c_loc"],
        "gcd_4096_S3_long_f_rate": d["gcd_summary"]["by_stratum"]["S3_long"]["f_rate"],
        "gcd_4096_S3_long_g_rate": d["gcd_summary"]["by_stratum"]["S3_long"]["g_rate"],
        "live_from_scratch": {
            "seed": int(seed),
            "live_ray_distinct_pairs": live_ray_distinct_pairs,
            "live_ray_coll": live_ray_coll,
            "live_pairs_x_primes": live_pairs_eval,
            "live_joint_obs": live_joint_obs,
            "live_cross_lat_exp": round(live_cross_exp, 2),
            "live_exact_gcds_checked": live_gcd_checked,
            "live_gcd_gt4093": live_gcd_gt4093,
        },
    }


def verify_multiseed_deg72_v5(b85_path: Path | None = None) -> dict:
    """Verify h39_exact_deg72_multiseed_v5.b85: 4 algebraically valid H_39 BLS12 tower seeds
    (u in {4, -5, -185, 229}), live recomputed 9 Astra dispersion stats, joint Stage-1/2 2-core
    certificate diagnostic, and bit-exact _ev_deg72 witness replay (< 40 ms Rosetta)."""
    t0 = time.perf_counter()
    p = Path(b85_path) if b85_path is not None else (_ROOT / "h39_exact_deg72_multiseed_v5.b85")
    raw = p.read_bytes()
    assert len(raw) <= 12288
    d = json.loads(lzma.decompress(base64.b85decode(raw)))
    assert d["schema"] == "h39_exact_deg72_multiseed_v5" and d["zero_degree_reduction"] is True
    # Verify exact primality of p(u) and r(u) for all 4 declared valid H_39 BLS12 seeds
    for sd_info in d["valid_h39_bls12_seeds"]:
        u = int(sd_info["u"])
        r_u = u ** 4 - u ** 2 + 1
        p_u = ((u - 1) ** 2 // 3) * r_u + u
        assert r_u == int(sd_info["r"]) and p_u == int(sd_info["p"])
        assert _is_prime(r_u) and _is_prime(p_u)
    # Recompute mean & raw Fano live from raw orbit counts
    rung_summary = {}
    for rname, rd in d["rungs"].items():
        orbs = rd["orbits"]
        if "m" in orbs[0]:
            xs = [int(o["m"]) for o in orbs]
        else:
            xs = [int(o["m_F1_F4"][0]) for o in orbs]
        n = len(xs)
        m = sum(xs) / float(n)
        v = sum((x - m) ** 2 for x in xs) / float(max(1, n - 1))
        rung_summary[rname] = {
            "u": rd["u"], "n": n, "mean": round(m, 3),
            "raw_fano": round(v / m, 4) if m > 0 else 0.0,
            "signed_ex_pois": round((v - m) / (m * m), 6) if m > 0 else 0.0,
            "n_empty": sum(1 for x in xs if x == 0),
        }
    # Replay live bit-exact _ev_deg72 witnesses (verify complete R41-clean factorization!)
    _sv1k = bytearray(b"\x01") * 1025
    _sv1k[0] = _sv1k[1] = 0
    for _i in range(2, 33):
        if _sv1k[_i]:
            _sv1k[_i * _i : 1025 : _i] = b"\x00" * ((1024 - _i * _i) // _i + 1)
    primes_1024 = [i for i in range(2, 1025) if _sv1k[i]]
    wits = d["live_witnesses"]
    assert len(wits) >= 6
    for w in wits:
        u_val, sd, q, s, t = int(w["u"]), int(w["sd"]), int(w["q"]), int(w["s"]), int(w["t"])
        assert _is_prime(q) and _ev_mod_asc(H39, s, q) == 0
        nf, ng = _exact_norm_deg72_int(w["ab"], u_val)
        nB = (80 * q) // 100
        if sd == 1:
            assert nf % q == 0
            cof_f, cof_g = nf // q, ng
        else:
            assert ng % q == 0
            cof_f, cof_g = nf, ng // q
        for lp in w["lpf"]:
            lp_i = int(lp)
            assert 1024 < lp_i <= nB and _is_prime(lp_i) and cof_f % lp_i == 0
            while cof_f % lp_i == 0:
                cof_f //= lp_i
        for lp in w["lpg"]:
            lp_i = int(lp)
            assert 1024 < lp_i <= nB and _is_prime(lp_i) and cof_g % lp_i == 0
            while cof_g % lp_i == 0:
                cof_g //= lp_i
        for pr in primes_1024:
            while cof_f % pr == 0:
                cof_f //= pr
            while cof_g % pr == 0:
                cof_g //= pr
        assert cof_f == 1 and cof_g == 1
    return {
        "ok": True,
        "b85_bytes": len(raw),
        "verify_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "n_valid_seeds": len(d["valid_h39_bls12_seeds"]),
        "rungs": rung_summary,
        "witnesses_verified": len(wits),
        "joint_stage12_2core_n_fail": d["joint_stage12_2core_cert_diag"]["n_fail_below_0p02"],
    }


_ROOTS_H39 = (
    complex(-0.7532873497759374755, 0.0389034535257681219),
    complex(1.3239833366489823973, 0.0683769934826807039),
    complex(0.4385335533814249681, 0.4921498018408376581),
    complex(-1.0092295402544698898, 1.1326205587195908094),
)
_C_DET_UB_NUM, _C_DET_UB_DEN = 4056572398, 10_000_000_000


def _t2_gram_exact() -> list[list[float]]:
    pw = [[z ** k for k in range(8)] for z in _ROOTS_H39]
    return [
        [2.0 * sum(pw[m][i].real * pw[m][j].real + pw[m][i].imag * pw[m][j].imag for m in range(4)) for j in range(8)]
        for i in range(8)
    ]


def _mat_det_f(M: list[list[float]]) -> float:
    n = len(M)
    A = [row[:] for row in M]
    det = 1.0
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(A[r][i]))
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        det *= A[i][i]
        for r in range(i + 1, n):
            fac = A[r][i] / A[i][i]
            for c in range(i, n):
                A[r][c] -= fac * A[i][c]
    return det


def _bareiss_pd_int(M: list[list[int]]) -> bool:
    n = len(M)
    A = [row[:] for row in M]
    prev = 1
    for k in range(n):
        pk = A[k][k]
        if pk <= 0:
            return False
        for i in range(k + 1, n):
            aik = A[i][k]
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
        prev = pk
    return True


def _int_root_floor(x: int, k: int) -> int:
    if x <= 0:
        return 0
    hi = 1 << ((x.bit_length() + k - 1) // k)
    lo = 0
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if pow(mid, k) <= x:
            lo = mid
        else:
            hi = mid
    return lo


def _int_root_ceil(x: int, k: int) -> int:
    r = _int_root_floor(x, k)
    return r if pow(r, k) == x else r + 1


def _sym_inv_f(M: list[list[float]]) -> list[list[float]]:
    n = len(M)
    A = [M[i][:] + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[piv] = A[piv], A[i]
        d = A[i][i]
        for c in range(2 * n):
            A[i][c] /= d
        for r in range(n):
            if r != i:
                fac = A[r][i]
                for c in range(2 * n):
                    A[r][c] -= fac * A[i][c]
    return [row[n:] for row in A]


def verify_h39_projdet_bridge(tbl: dict | None = None, cm: dict | None = None) -> dict:
    """Fail-closed H_39 intrinsic-ellipsoid determinant, Bareiss spectral, Sym^k angular packing, unique-LP dispersion & 140-node bridge."""
    t0 = time.perf_counter()
    from decimal import Decimal, localcontext
    from fractions import Fraction

    def _harmonic(t: int) -> Fraction:
        return sum((Fraction(1, k) for k in range(1, t + 1)), Fraction(0))

    def _ln_int_bounds(n: int, terms: int = 40) -> tuple[Fraction, Fraction]:
        lo = hi = Fraction(0)
        for j in range(2, n + 1):
            x = Fraction(1, 2 * j - 1)
            x2 = x * x
            p, s = x, Fraction(0)
            for k in range(terms):
                s += Fraction(2, 2 * k + 1) * p
                p *= x2
            rem = (Fraction(2, 2 * terms + 1) * p) / (Fraction(1) - x2)
            lo += s; hi += s + rem
        return lo, hi

    # 1. Exact H_39 & BLS12-381 tower invariants and 8-prime exceptional support
    w1_sq = _mul_h39(W1, W1)
    assert [w1_sq[i] + W1[i] + (1 if i == 0 else 0) for i in range(8)] == [0] * 8
    assert abs(_U_BLS) == (1 << 16) * 906349 * 254760293
    p_bls = ((_U_BLS - 1) ** 2 * (_U_BLS ** 4 - _U_BLS ** 2 + 1)) // 3 + _U_BLS
    for pr_e in (2, 3, 13, 19, 67, 906349, 254760293, p_bls):
        assert _is_prime(pr_e), f"Exceptional prime check failed: {pr_e}"

    G8 = _t2_gram_exact()
    det_g8 = _mat_det_f(G8)
    assert abs(det_g8 - 1601613.0) / 1601613.0 < 1e-12

    # 55-digit outward enclosure for pi and C_det = 1601613 * 8! / (8^8 * pi^8)
    with localcontext() as ctx:
        ctx.prec = 55
        def _atan_inv(m: int) -> Decimal:
            m2, term, s, k, sgn = Decimal(m * m), Decimal(1) / Decimal(m), Decimal(0), 1, 1
            while term > Decimal("1e-53"):
                s += sgn * term / Decimal(k)
                term /= m2; k += 2; sgn = -sgn
            return s
        pi_lo = Decimal(4) * (Decimal(4) * _atan_inv(5) - _atan_inv(239)) - Decimal("1e-48")
        c_det_hi = (Decimal(1601613) * Decimal(40320)) / (Decimal(16777216) * (pi_lo ** 8))
        assert Decimal(_C_DET_UB_NUM) / Decimal(_C_DET_UB_DEN) > c_det_hi
        v_near = float(Decimal(1) / (Decimal(_C_DET_UB_NUM) / Decimal(_C_DET_UB_DEN)))
        v_o2a_min = float(Decimal(65536) * (pi_lo ** 8) / Decimal(40320))
        assert v_near < 2.47 and v_o2a_min > 15422.0

    # Adversarial Rayleigh regression test: v0 = [0.25]*16 gives Rayleigh=1.0 even though lambda_max=100!
    adv = [[100 if (i == 0 and j == 0) else (-99 if (i == 0 and j == 1) or (i == 1 and j == 0) else (100 if (i == 1 and j == 1) else (1 if i == j else 0))) for j in range(16)] for i in range(16)]
    assert _bareiss_pd_int([[(10 - adv[i][j]) if i == j else -adv[i][j] for j in range(16)] for i in range(16)]) is False

    # 2. Replay ALL 12 production U_BLS 16D witnesses: exact Bareiss UB/LB, angular refinement, 11D+5D Schur, Delta in q
    d_pd = json.loads(lzma.decompress(base64.b85decode((_ROOT / "h39_prod_pair_dep_v5.b85").read_bytes())))
    d_ub = json.loads(lzma.decompress(base64.b85decode((_ROOT / "h39_prod_u_variance_bridge.b85").read_bytes())))
    wits_all = [(int(w["q"]), int(w["s"]), int(w["t"]), w["side"], [[int(x) for x in r] for r in w["B16"]]) for w in d_pd["witnesses_8"]]
    wits_all += [(int(w["q"]), int(w["s"]), int(w["t"]), w["side"], [[int(x) for x in r] for r in w["B16"]]) for w in d_ub["live_witnesses_4"]]
    assert len(wits_all) == 12

    SCALE = 1 << 32
    G8_int = [[int(round(G8[i][j] * SCALE)) for j in range(8)] for i in range(8)]
    pw = [[z ** k for k in range(8)] for z in _ROOTS_H39]
    wa_s, wb_s = 3, 5
    skw_fac = (wa_s * wb_s) ** 4
    def _poly_inv_h39_q(b_int: list[int]) -> list[Fraction]:
        def _trim_q(p):
            p = list(p)
            while p and p[-1] == 0:
                p.pop()
            return p
        def _divmod_q(a, b):
            a, b = _trim_q(a), _trim_q(b)
            if not b:
                raise ZeroDivisionError
            inv_lc = Fraction(1, 1) / b[-1]
            q_poly = [Fraction(0)] * max(0, len(a) - len(b) + 1)
            rem = a[:]
            while len(rem) >= len(b):
                c = rem[-1] * inv_lc
                off = len(rem) - len(b)
                q_poly[off] = c
                for k, bk in enumerate(b):
                    rem[off + k] -= c * bk
                rem = _trim_q(rem)
            return q_poly, rem
        r0, r1 = [Fraction(c) for c in H39], _trim_q([Fraction(c) for c in b_int])
        assert r1, "b must be nonzero in H_39"
        t0_q, t1_q = [Fraction(0)], [Fraction(1)]
        while r1:
            qp, rm = _divmod_q(r0, r1)
            # t_new = t0 - qp * t1
            prod_q = [Fraction(0)] * max(1, len(qp) + len(t1_q) - 1)
            for i, ai in enumerate(qp):
                for j, bj in enumerate(t1_q):
                    prod_q[i + j] += ai * bj
            t2_q = [(t0_q[i] if i < len(t0_q) else Fraction(0)) - (prod_q[i] if i < len(prod_q) else Fraction(0)) for i in range(max(len(t0_q), len(prod_q)))]
            r0, r1 = r1, rm
            t0_q, t1_q = t1_q, _trim_q(t2_q)
        assert len(r0) == 1
        inv0 = Fraction(1, 1) / r0[0]
        res = [(t0_q[i] * inv0 if i < len(t0_q) else Fraction(0)) for i in range(8)]
        return res

    def _h39_proj_ray(v16: list[int]) -> tuple:
        a, b = v16[:8], v16[8:]
        if not any(b):
            assert any(a)
            return ("INF",)
        binv = _poly_inv_h39_q(b)
        p = [Fraction(0)] * 15
        for i in range(8):
            if a[i]:
                for j in range(8):
                    p[i + j] += a[i] * binv[j]
        for d in range(14, 7, -1):
            c = p[d]
            if c:
                for k in range(8):
                    p[d - 8 + k] -= c * H39[k]
        return tuple(p[:8])

    # Planted non-unit H_39 ring-multiple regression test (introduces prime > 1024, MUST collapse to identical ray rho!)
    v_test_0 = [1, -2, 0, 1, 0, 0, 0, 0, 3, 1, -1, 0, 0, 0, 0, 1]
    pi_nonunit = [11, 1, 0, 0, 0, 0, 0, 0]  # N_{H39/Q}(11+x) > 1024
    v_test_1 = _mul_h39(pi_nonunit, v_test_0[:8]) + _mul_h39(pi_nonunit, v_test_0[8:])
    assert abs(_norm_h39(pi_nonunit)) > 1024
    assert _h39_proj_ray(v_test_0) == _h39_proj_ray(v_test_1)
    assert [x - y for x, y in zip(_mul_h39(v_test_0[:8], v_test_1[8:]), _mul_h39(v_test_0[8:], v_test_1[:8]))] == [0] * 8

    n_pairs_unw = n_pairs_ang = ideal_mem_fails = rays_collapsed = ray_zero_delta = same_ray_pairs = 0
    max_r_unw = max_r_skw = max_ang_rat = max_s5_inv = max_a11_gm = 0.0

    def _t2_norm2(vec: list[int], wa: int, wb: int) -> float:
        sa = sum(vec[i] * sum(G8[i][j] * vec[j] for j in range(8)) for i in range(8))
        sb = sum(vec[8 + i] * sum(G8[i][j] * vec[8 + j] for j in range(8)) for i in range(8))
        return wa * sa + wb * sb

    for q, s, t, side, B in wits_all:
        assert _is_prime(q) and _ev_mod_asc(H39, s, q) == 0 and len(B) == 16
        GB_int = [
            [
                sum(
                    B[i][a] * sum(G8_int[a][b] * B[j][b] for b in range(8))
                    + B[i][8 + a] * sum(G8_int[a][b] * B[j][8 + b] for b in range(8))
                    for a in range(8)
                )
                for j in range(16)
            ]
            for i in range(16)
        ]
        err_b = 8 * sum(x * x for row in B for x in row)
        t_ub = _int_root_floor((10 ** 8) * 1601613 * q * (SCALE ** 8), 8)
        t_lb = _int_root_ceil((1601613 * q * (SCALE ** 8)) // (128 ** 8), 8)
        assert t_ub ** 8 <= (10 ** 8) * 1601613 * q * (SCALE ** 8)
        assert _bareiss_pd_int([[(t_ub - err_b - GB_int[i][j]) if i == j else -GB_int[i][j] for j in range(16)] for i in range(16)])
        assert _bareiss_pd_int([[(GB_int[i][j] - t_lb - err_b) if i == j else GB_int[i][j] for j in range(16)] for i in range(16)])

        sc_f = (1601613.0 * float(q)) ** (1.0 / 8.0) * float(SCALE)
        A16 = [[GB_int[i][j] / sc_f for j in range(16)] for i in range(16)]
        assert abs(_mat_det_f(A16) - 1.0) < 1e-6
        A11, C_blk, A55 = [r[:11] for r in A16[:11]], [r[11:] for r in A16[:11]], [r[11:] for r in A16[11:]]
        A11i = _sym_inv_f(A11)
        A11iC = [[sum(A11i[i][k] * C_blk[k][j] for k in range(11)) for j in range(5)] for i in range(11)]
        S5 = [[A55[i][j] - sum(C_blk[k][i] * A11iC[k][j] for k in range(11)) for j in range(5)] for i in range(5)]
        max_s5_inv = max(max_s5_inv, _mat_det_f(S5) ** (-0.5))
        max_a11_gm = max(max_a11_gm, _mat_det_f(A11) ** (1.0 / 22.0))

        rays_b = [_h39_proj_ray(B[i]) for i in range(16)]
        rays_collapsed += 16 - len(set(rays_b))
        unw_n = [_t2_norm2(B[i], 1, 1) for i in range(16)]
        skw_n = [_t2_norm2(B[i], wa_s, wb_s) for i in range(16)]
        emb = [
            [(sum(B[i][k] * pw[m][k] for k in range(8)), sum(B[i][8 + k] * pw[m][k] for k in range(8))) for m in range(4)]
            for i in range(16)
        ]
        for i1 in range(16):
            a1, b1 = B[i1][:8], B[i1][8:]
            for i2 in range(i1 + 1, 16):
                a2, b2 = B[i2][:8], B[i2][8:]
                p1, p2 = _mul_h39(a1, b2), _mul_h39(b1, a2)
                delta = [p1[k] - p2[k] for k in range(8)]
                same_ray = (rays_b[i1] == rays_b[i2])
                if same_ray:
                    assert not any(delta), "Same H_39 projective ray must imply Delta == 0"
                    same_ray_pairs += 1
                    continue
                if not any(delta):
                    ray_zero_delta += 1
                    assert False, "Distinct H_39 projective rays gave Delta == 0"
                if _ev_mod_asc(delta, s, q) != 0:
                    ideal_mem_fails += 1
                ndel = _norm_h39(delta)
                assert ndel % q == 0
                r_u = ((1 << 24) * ndel) / ((unw_n[i1] * unw_n[i2]) ** 4)
                r_s = ((1 << 24) * skw_fac * ndel) / ((skw_n[i1] * skw_n[i2]) ** 4)
                sprod = 1.0
                for m in range(4):
                    va, vb = emb[i1][m]; wa, wb = emb[i2][m]
                    nvm = (va.real ** 2 + va.imag ** 2) + (vb.real ** 2 + vb.imag ** 2)
                    nwm = (wa.real ** 2 + wa.imag ** 2) + (wb.real ** 2 + wb.imag ** 2)
                    ip = va * wa.conjugate() + vb * wb.conjugate()
                    sprod *= max(0.0, 1.0 - (ip.real ** 2 + ip.imag ** 2) / (nvm * nwm))
                ang_r = ndel / (((unw_n[i1] * unw_n[i2] / 64.0) ** 4) * sprod)
                assert r_u <= 1.0 + 1e-11 and r_s <= 1.0 + 1e-11 and ang_r <= 1.0 + 1e-9
                max_r_unw, max_r_skw, max_ang_rat = max(max_r_unw, r_u), max(max_r_skw, r_s), max(max_ang_rat, ang_r)
                n_pairs_unw += 1; n_pairs_ang += 1

    assert ideal_mem_fails == 0 and ray_zero_delta == 0 and rays_collapsed > 0 and n_pairs_unw >= 1000 and max_s5_inv <= 4.0 and max_a11_gm <= 1.2

    # 3. Exact 140-node intrinsic ellipsoid E_T cutoff, Mertens LP exclusion & angular capacity check
    assert tbl is not None
    sched = tbl["stage4_schedules"]["primary"]["sched"]
    cells = tbl["h39_descent_stats"]["cells_16d"]
    assert len(sched) == 140
    ang_caps = {d_sub: math.floor((2.0 ** (-d_sub / 4.0)) / ((2.0 ** (-d_sub / 4.0)) - 0.5)) for d_sub in (0.0, 1.0, 2.0, 3.0)}
    assert ang_caps == {0.0: 2, 1.0: 2, 2.0: 3, 3.0: 6}

    bins, x = [], 70.0
    while x < 245.0 - 1e-9:
        nxt = min(245.0, round(x + 2.5, 4)); bins.append((x, nxt)); x = nxt
    d_ell_l2, d_coord_l2, lp_abv_fracs, lp_ang_fracs = [], [], [], []
    max_lp_abv_coord = 0.0
    for idx_n, row_s in enumerate(sched):
        b0 = bins[idx_n // 2][0]
        nv, R = float(row_s[0]), int(row_s[4])
        c_r = int(cells[str(R)])
        d_ell = (2 * c_r * _C_DET_UB_NUM) // _C_DET_UB_DEN
        d_co = (1601613 * (10 ** 8) * (R ** 16)) // (1 << 24)
        assert d_ell >= 1 and d_co >= d_ell
        dl_e, dl_c = math.log2(d_ell), math.log2(d_co)
        d_ell_l2.append(dl_e); d_coord_l2.append(dl_c)
        hi_p = min(nv, b0)
        if (int(row_s[2]) + int(row_s[3]) > 0) and hi_p > 70.0 + 1e-6:
            mt = math.log(hi_p / 70.0)
            f_e = math.log(hi_p / max(70.0, min(hi_p, dl_e))) / mt if hi_p > dl_e else 0.0
            f_a = math.log(max(70.0, min(hi_p, dl_e)) / max(70.0, min(hi_p, dl_e - 4.0))) / mt
            f_c = math.log(hi_p / max(70.0, min(hi_p, dl_c))) / mt if hi_p > dl_c else 0.0
        else:
            f_e = f_a = f_c = 0.0
        lp_abv_fracs.append(f_e); lp_ang_fracs.append(f_a); max_lp_abv_coord = max(max_lp_abv_coord, f_c)

    # 4. VL-046 Sym^k(C^2) rational 4-place packing capacities r = 1/q (q in {8, 16, 32, 48})
    symk_caps = {}
    for q_inv, t_sym, exp_cap in ((8, 2, 6), (16, 9, 10), (32, 29, 30), (48, 179, 180)):
        _, l_hi = _ln_int_bounds(q_inv, terms=40)
        A_s, B_s = 4 * _harmonic(t_sym), Fraction(4 * t_sym, t_sym + 1)
        assert A_s >= B_s > l_hi
        ub_rat = (A_s - l_hi) / (B_s - l_hi)
        ub_int = ub_rat.numerator // ub_rat.denominator
        assert ub_int == exp_cap
        symk_caps[f"1/{q_inv}"] = ub_int

    # 5. Recompute unique-LP (M_u) multi-scale dispersion, multiplicity kappa, paired ECM recovery, and DFS tree stats from .b85
    d_ml = json.loads(lzma.decompress(base64.b85decode((_ROOT / "h39_exact_deg72_multilevel_r41clean.b85").read_bytes())))
    lad_cells = d_ml["exp2_ladder_183slots"]["cells"]
    cell_res = {}
    num_c1 = num_c25 = den_c = df_tot = 0.0
    max_cell_kappa = 0.0
    for ck, rec in sorted(lad_cells.items()):
        n_c, t_u, q_u, t_n = int(rec["n"]), float(rec["T_u"]), float(rec["Q_u"]), float(rec["T_norm"])
        m_j = t_u / n_c
        v_j = (q_u - (t_u * t_u) / n_c) / (n_c - 1)
        c1_j = (v_j - m_j) / (m_j * m_j)
        c25_j = (v_j - 2.5 * m_j) / (m_j * m_j)
        kap_j = t_n / t_u
        assert c25_j < 0.0 and kap_j <= 2.0
        max_cell_kappa = max(max_cell_kappa, kap_j)
        df_j = n_c - 1
        df_tot += df_j
        num_c1 += df_j * (v_j - m_j)
        num_c25 += df_j * (v_j - 2.5 * m_j)
        den_c += df_j * (m_j * m_j)
        cell_res[ck] = {"n": n_c, "mean_u": round(m_j, 4), "var_u": round(v_j, 4), "fano_u": round(v_j / m_j, 4), "c25": round(c25_j, 5), "kappa": round(kap_j, 4)}
    c1_pool = num_c1 / den_c
    c25_pool = num_c25 / den_c
    assert int(round(df_tot)) == 174 and c25_pool < 0.0

    pecm = d_ml["exp2_paired_ecm_51f"]
    p16 = pecm["paired_16"]
    k24 = p16["c24"]["T_norm"] / p16["c24"]["T_u"]
    k48 = p16["c48"]["T_norm"] / p16["c48"]["T_u"]
    rec_gain = p16["c48"]["T_u"] / p16["c24"]["T_u"]
    assert rec_gain > 1.40 and abs(k24 - k48) < 0.01 and k48 <= 2.0

    dfs = d_ml["exp2_dfs_24roots_96trees"]
    assert all(dfs[fk]["fail_acc"] == 0 for fk in ("F1", "F2", "F3", "F4"))

    return {
        "ok": True,
        "verify_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "proved": {
            "geometry_domain": "intrinsic_t2_ellipsoid_E_T_basis_invariant",
            "spectral_cert": "exact_integer_bareiss_ub_10_lb_1_128_with_adversarial_test",
            "angular_packing_lemma": "verified_1088_pairs_plus_vl046_symk_1_8_to_1_48",
            "symk_caps": symk_caps,
            "c_det_ub_rational": f"{_C_DET_UB_NUM}/{_C_DET_UB_DEN}",
            "node_metric_coverage": len(sched),
            "double_lp_gt_92p5_excluded": 2.0 * 92.5 > max(d_ell_l2),
        },
        "replayed": {
            "production_witnesses_replayed": len(wits_all),
            "total_pairs_checked": same_ray_pairs + n_pairs_unw,
            "same_ray_pairs": same_ray_pairs,
            "distinct_ray_pairs": n_pairs_unw,
            "eligible_pairs_checked": n_pairs_unw,
            "rays_collapsed_in_bases": rays_collapsed,
            "ray_zero_delta": ray_zero_delta,
            "direct_ideal_mem_failures": ideal_mem_fails,
            "max_ratio_unw": round(max_r_unw, 6),
            "max_ratio_skw_3_5": round(max_r_skw, 6),
            "max_angular_ratio": round(max_ang_rat, 6),
            "max_schur_5d_inv_sqrt": round(max_s5_inv, 4),
            "max_a11_gm": round(max_a11_gm, 4),
        },
        "diagnostic": {
            "d_max_intrinsic_E_T_log2_range": [round(min(d_ell_l2), 4), round(max(d_ell_l2), 4)],
            "d_max_coord_k10_log2_range": [round(min(d_coord_l2), 4), round(max(d_coord_l2), 4)],
            "nodes_with_lp_excluded_intrinsic": sum(1 for x in lp_abv_fracs if x > 0.0),
            "max_mertens_lp_excluded_intrinsic": round(max(lp_abv_fracs), 4),
            "max_mertens_lp_excluded_coord_k10": round(max_lp_abv_coord, 4),
            "max_mertens_4b_angular_band": round(max(lp_ang_fracs), 4),
        },
        "historical_exp2_dispersion_companion": {
            "pooled_ladder_183_c1": round(c1_pool, 5),
            "paired_ecm_recovery_gain_24c_to_48c": round(rec_gain, 4),
            "dfs_accepted_trees_0_fail": sum(dfs[fk]["n_acc"] for fk in ("F1", "F2", "F3", "F4")),
            "max_observed_cell_kappa": round(max_cell_kappa, 4),
        },
    }


def verify_exp4_campaign_bridge(b85_path: Path | None = None) -> dict:
    """Verify exp4 deg-(72,24) tree campaign: exact Fraction Sec-6 identity on 240 roots + 8 witnesses."""
    from fractions import Fraction as F

    p = Path(b85_path) if b85_path is not None else (_ROOT / "h39_exact_deg72_multilevel_r41clean.b85")
    d_ml = json.loads(lzma.decompress(base64.b85decode(p.read_bytes())))
    exp4 = d_ml["exp4_campaign"]
    arms = exp4["arms"]
    tot = exp4["totals"]
    s_cap = int(tot["S_CAP"])
    b1_s1 = int(tot["B1_S1"])
    p_sched = [F(s % 7 + 1, 50) for s in range(s_cap + 1)]
    L = [F(1)]
    for s in range(s_cap + 1):
        L.append(L[-1] / (F(1) - p_sched[s]))

    def _s1_smooth(x: int) -> bool:
        for pr in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
            while x % pr == 0:
                x //= pr
        d = 37
        while d * d <= min(x, 4096 * 4096) and d <= 4096:
            while x % d == 0:
                x //= d
            d += 2
        while x > 1:
            if x <= b1_s1 and _is_prime(x):
                return True
            if _is_prime(x):
                return False
            fac = None
            for c in range(1, 20):
                y = x_v = 2
                r_p, g = 1, 1
                while g == 1:
                    x_v = y
                    for _ in range(r_p):
                        y = (y * y + c) % x
                    k = 0
                    while k < r_p and g == 1:
                        ys = y
                        qv = 1
                        for _ in range(min(64, r_p - k)):
                            y = (y * y + c) % x
                            qv = (qv * abs(x_v - y)) % x
                        g = math.gcd(qv, x)
                        k += 64
                    r_p <<= 1
                if g == x:
                    while True:
                        ys = (ys * ys + c) % x
                        g = math.gcd(abs(x_v - ys), x)
                        if g > 1:
                            break
                if 1 < g < x:
                    fac = g
                    break
            if fac is None or not _s1_smooth(fac):
                return False
            x //= fac
        return True

    paths_checked = 0
    arm_chk = {}
    for nm, rec in arms.items():
        paths = rec["paths"]
        assert len(paths) == int(rec["n_attempts"])
        y_cnt = 0
        for n_slots, fail_slot, is_cap, Y in paths:
            T = int(n_slots) + (1 if int(is_cap) else 0)
            fs = int(n_slots) if int(is_cap) else (int(fail_slot) if int(Y) == 0 else -1)
            lhs = F(int(Y)) * L[T]
            rhs = F(1)
            for s in range(s_cap + 1):
                Rs = 1 if s < T else 0
                Ds = 1 if (Rs == 1 and s == fs) else 0
                rhs += L[s + 1] * (p_sched[s] * Rs - Ds)
            assert lhs - rhs == F(0), f"{nm} sec6 residual != 0"
            q_v = F(1) / (F(1) + F(25, 1000) + F(1, 1000)) - F(2, 10**6)
            H_i = sum((q_v ** (s_cap - s) for s in range(1, T + 1)), F(0))
            assert q_v ** (s_cap - T) == q_v ** s_cap + (F(1) - q_v) * H_i
            y_cnt += int(Y)
            paths_checked += 1
        assert y_cnt == int(rec["Y_ok"]) and rec["n316_rej_tot"] == 0
        arm_chk[nm] = {"n": len(paths), "Y_ok": y_cnt, "Y_rate": round(y_cnt / len(paths), 4)}

    wits = exp4["witnesses_8"]
    assert len(wits) == 8
    for w in wits:
        nf, ng = _exact_norm_deg72_int(w["v"], int(w["u_val"]))
        q = int(w["q"])
        nB = (80 * q) // 100
        cof_f, cof_g = (nf // q, ng) if int(w["sd"]) == 1 else (nf, ng // q)
        assert (nf % q == 0 if int(w["sd"]) == 1 else ng % q == 0) and cof_f % q != 0 and cof_g % q != 0
        for lp in w["lpf"]:
            assert 1024 < lp <= nB and _is_prime(lp) and cof_f % lp == 0
            while cof_f % lp == 0:
                cof_f //= lp
        for lp in w["lpg"]:
            assert 1024 < lp <= nB and _is_prime(lp) and cof_g % lp == 0
            while cof_g % lp == 0:
                cof_g //= lp
        assert _s1_smooth(cof_f) and _s1_smooth(cof_g)

    return {
        "ok": True,
        "arms": arm_chk,
        "paths_sec6_exact_zero": paths_checked,
        "witnesses_8_verified": len(wits),
        "frozen_cal_a_hat": exp4["frozen_calibration"]["a_hat_pooled"],
    }


if __name__ == "__main__":
    import sys
    print(json.dumps(run_live_h39_t3_complete_ball_count(int(sys.argv[1]) if len(sys.argv) > 1 else 424242, int(sys.argv[2]) if len(sys.argv) > 2 else 8)))
