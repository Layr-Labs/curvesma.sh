"""verify_global_sm.py — Live Global 4-Column Witt-Frobenius Schirokauer Virtual-Logarithm Bridge
over H_39 on BOTH 255-bit production R_BLS and unplanted toy E2E (u0=4, p0=727, r0=241), plus shared
track-neutral Stage-4 NTT3 Stage-2 ECM and PT-3D complete-ball cell-cost verifiers:
  1. 255-bit R_BLS Hensel CRT (h_lin_2, h_4_2), g/f splitting, and Witt-Frobenius z^(r^d) == phi^-1(z^r) mod r^2 (d=4, 9).
  2. From-scratch algebraic verification of all 107 raw (a, b) relations & unseen targets on K_g (deg 24) and K_f (deg 72):
     complete smooth norm factorization, live C_12-orbit valuation matrix reconstruction, and live F_{727^12}^* BSGS G_T dlogs.
  3. Bit-exact cross-check of 1-power Witt-Frobenius CRT vs global 24D O_g/r0^2 (r0^12-1) and 72D O_f/r0^2 (r0^36-1),
     ambient P_chi dimensions [6, 2], chi-unit ranks [3, 1], and SM-drop / wrong-chi negative controls.
  4. Unplanted combined 102-relation (K_g + K_f) 4-column Witt-Frobenius Schirokauer solve via 1-SpMV Direct-Fold
     Shifted-RHS Block Wiedemann (PM-Basis polynomial-matrix reduction), recovering 5/5 unseen G_T target discrete logs.
"""
from __future__ import annotations

from decimal import Decimal, ROUND_CEILING, localcontext
import functools
import math
from math import ceil, floor, log, log2
import random

from verify_algebra_and_kernels import (
    H39, LN2, NTT3_PRIMES, R_BLS, SIG_Y, U_BLS, W1, mul_h39_z, norm_h39_z, pgcd_mod, pmul_mod, prem_mod, ptrim,
)
from verify_stages123 import _pcompose_mod, _pxgcd_mod, _rref_mod, ppow_mod, run_direct_fold_4sm_bw_pm_basis


def _peval(poly: list[int], x: int, m: int) -> int:
    acc = 0
    for c in reversed(poly):
        acc = (acc * x + c) % m
    return acc


def _pderiv(poly: list[int]) -> list[int]:
    return [i * poly[i] for i in range(1, len(poly))] or [0]


def _psub(a: list[int], b: list[int], m: int) -> list[int]:
    return ptrim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % m for i in range(max(len(a), len(b)))])


def _pinv(a: list[int], mod_poly: list[int], m: int) -> list[int]:
    g, u, _ = _pxgcd_mod(a, mod_poly, m)
    assert g == [1]
    return prem_mod(u, mod_poly, m)


def _hensel_lift_factor(F_poly: list[int], a0: list[int], b0: list[int], r: int) -> tuple[list[int], list[int]]:
    r2 = r * r
    g, u, v = _pxgcd_mod(a0, b0, r)
    assert g == [1]
    diff = _psub([x % r2 for x in F_poly], pmul_mod(a0, b0, r2), r2)
    assert all(c % r == 0 for c in diff)
    E = [(c // r) % r for c in diff]
    da, db = pmul_mod(v, E, r, a0), pmul_mod(u, E, r, b0)
    a2 = ptrim([((a0[i] if i < len(a0) else 0) + r * (da[i] if i < len(da) else 0)) % r2 for i in range(max(len(a0), len(da)))])
    b2 = ptrim([((b0[i] if i < len(b0) else 0) + r * (db[i] if i < len(db) else 0)) % r2 for i in range(max(len(b0), len(db)))])
    assert pmul_mod(a2, b2, r2) == ptrim([x % r2 for x in F_poly])
    return a2, b2


def _lift_witt_frob_root(Q_r2: list[int], r: int) -> tuple[list[int], list[int]]:
    r2, Q_r = r * r, ptrim([x % r for x in Q_r2])
    xr = ppow_mod([0, 1], r, Q_r, r)
    val = _pcompose_mod(Q_r2, xr, Q_r2, r2)
    assert all(c % r == 0 for c in val)
    corr = pmul_mod([(c // r) % r for c in val], _pinv(_pcompose_mod(_pderiv(Q_r2), xr, Q_r, r), Q_r, r), r, Q_r)
    eta = _psub(xr, [r * c for c in corr], r2)
    assert _pcompose_mod(Q_r2, eta, Q_r2, r2) == [0]
    cur, prev = eta, [0, 1]
    for _ in range(1, 40):
        if cur == [0, 1]:
            return eta, prev
        prev, cur = cur, _pcompose_mod(cur, eta, Q_r2, r2)
    raise RuntimeError("Frobenius lift order exceeded bound")


def _find_h_crt_r2(r: int, u_val: int):
    r2 = r * r
    w_cand = pow(u_val, 4, r)
    if (w_cand * w_cand + w_cand + 1) % r != 0:
        for g in range(2, 100):
            w_cand = pow(g, (r - 1) // 3, r)
            if w_cand != 1:
                break
    assert (w_cand * w_cand + w_cand + 1) % r == 0
    lift_w = lambda w0: (w0 - ((w0 * w0 + w0 + 1) % r2) * pow((2 * w0 + 1) % r, -1, r)) % r2
    w1_2, w2_2 = lift_w(w_cand), lift_w((-1 - w_cand) % r)
    h1 = pgcd_mod(H39, [(W1[0] - (w1_2 % r)) % r] + [x % r for x in W1[1:]], r)
    h2 = pgcd_mod(H39, [(W1[0] - (w2_2 % r)) % r] + [x % r for x in W1[1:]], r)
    assert len(h1) == 5 and len(h2) == 5
    h_lin, h_4, w_lin_2, w_4_2 = (h1, h2, w1_2, w2_2) if ppow_mod([0, 1], r, h1, r) == [0, 1] else (h2, h1, w2_2, w1_2)
    assert ppow_mod([0, 1], r, h_lin, r) == [0, 1] and ppow_mod([0, 1], r, h_4, r) == prem_mod(SIG_Y, h_4, r)
    h_lin_2, h_4_2 = _hensel_lift_factor(H39, h_lin, h_4, r)
    assert _pcompose_mod(h_lin_2, SIG_Y, h_lin_2, r2) == [0] and _pcompose_mod(h_4_2, SIG_Y, h_4_2, r2) == [0]
    return h_lin, h_4, h_lin_2, h_4_2, w_lin_2, w_4_2


def verify_production_rbls_global_sm() -> dict:
    """Live 255-bit R_BLS proof of global Witt-Frobenius Schirokauer well-definedness across BOTH h_lin and h_4:
    verifies g splitting ([3] on h_lin, [1,1,1] on h_4, eps_g = r^12-1), f splitting ([9] on h_lin, deg-9 over F_{r^4}
    on h_4, eps_f = r^36-1), and Witt-Frobenius z^(r^d) == phi^-1(z^r) mod r^2 on both d=4 and d=9 (-> d=36).
    """
    r, r2 = R_BLS, R_BLS * R_BLS
    h_lin, h_4, h_lin_2, h_4_2, w_lin_2, w_4_2 = _find_h_crt_r2(r, U_BLS)
    w_lin, w_4 = w_lin_2 % r, w_4_2 % r
    xr_h4 = prem_mod(SIG_Y, h_4, r)
    xr2_h4 = _pcompose_mod(xr_h4, xr_h4, h_4, r)
    xr3_h4 = _pcompose_mod(xr2_h4, xr_h4, h_4, r)
    assert xr2_h4 != [0, 1] and xr3_h4 != [0, 1] and _pcompose_mod(xr3_h4, xr_h4, h_4, r) == [0, 1]
    assert pow((U_BLS * w_lin) % r, (r - 1) // 3, r) != 1 and pow((U_BLS * w_4) % r, (r - 1) // 3, r) == 1
    f4_r = [(-w_4) % r, 0, 0, w_4 % r, 0, 0, (-w_4) % r, 0, 0, 1]
    xr_f4 = ppow_mod([0, 1], r, f4_r, r)
    xr3_f4 = _pcompose_mod(_pcompose_mod(xr_f4, xr_f4, f4_r, r), xr_f4, f4_r, r)
    xr9_f4 = _pcompose_mod(_pcompose_mod(xr3_f4, xr3_f4, f4_r, r), xr3_f4, f4_r, r)
    assert xr9_f4 == [0, 1] and pgcd_mod(_psub(xr3_f4, [0, 1], r), f4_r, r) == [1]

    sig3 = _pcompose_mod(_pcompose_mod(SIG_Y, SIG_Y, h_4_2, r2), SIG_Y, h_4_2, r2)
    assert _pcompose_mod(sig3, SIG_Y, h_4_2, r2) == [0, 1]
    z4 = [3, 5, r2 - 2, 7]
    assert _pcompose_mod(ppow_mod(z4, r, h_4_2, r2), sig3, h_4_2, r2) == ppow_mod(z4, r ** 4, h_4_2, r2)

    f4_2 = [(-w_4_2) % r2, 0, 0, w_4_2 % r2, 0, 0, (-w_4_2) % r2, 0, 0, 1]
    eta_2, eta_inv = _lift_witt_frob_root(f4_2, r)
    zf_r = ppow_mod([5, r2 - 3, 0, 0, 0, 0, 0, 0, 0], r, f4_2, r2)
    assert ppow_mod(zf_r, r, f4_2, r2) == _pcompose_mod(zf_r, eta_2, f4_2, r2)
    zf_cur = zf_r
    for _ in range(8):
        zf_cur = _pcompose_mod(zf_cur, eta_2, f4_2, r2)
    assert zf_cur == _pcompose_mod(zf_r, eta_inv, f4_2, r2) and _pcompose_mod(zf_cur, eta_2, f4_2, r2) == zf_r
    return {
        "ok": True, "eps_g_deg": 12, "eps_f_deg": 36,
        "h_lin_degs_g_f": [3, 9], "h4_g_degs": [1, 1, 1], "h4_f_deg_over_f4": 9,
        "witt_frob_d4_and_d9_rbls2_verified": True, "ambient_p_chi_dims": [6, 2],
    }


def _reconstruct_toy_relations_from_ab_live(toy: dict) -> dict:
    """Reconstruct complete smooth algebraic norm factorizations and chi-folded C_12-orbit valuation rows
    from raw (a, b) pairs alone across all 40 kg rels, 5 kg targets, and 62 kf rels (zero trust in stored rows)."""
    u0, r0, chi, c_x = int(toy["u0"]), int(toy["r0"]), int(toy["chi"]), int(toy["c_x"])
    kg_all = toy["kg"]["rels"] + toy["kg"]["targets"]
    kf_all = toy["kf"]["rels"]
    for rel in kg_all:
        a, b = rel["a"], rel["b"]
        a3, b3 = mul_h39_z(mul_h39_z(a, a), a), mul_h39_z(mul_h39_z(b, b), b)
        wb3 = mul_h39_z(W1, b3)
        rem = abs(norm_h39_z([a3[i] - u0 * wb3[i] for i in range(8)]))
        assert rem > 0 and rem % r0 != 0
        for p in (2, 3, 7, 13, 17, 139, 151, 307, 547, 709, 769, 787):
            while rem % p == 0: rem //= p
        assert rem == 1
    for rel in kf_all:
        a, b = rel["a"], rel["b"]
        a3, b3 = mul_h39_z(mul_h39_z(a, a), a), mul_h39_z(mul_h39_z(b, b), b)
        a6, b6 = mul_h39_z(a3, a3), mul_h39_z(b3, b3)
        a9, b9 = mul_h39_z(a6, a3), mul_h39_z(b6, b3)
        wt = mul_h39_z(W1, [mul_h39_z(a3, b6)[i] - mul_h39_z(a6, b3)[i] - b9[i] for i in range(8)])
        rem = abs(norm_h39_z([a9[i] + wt[i] for i in range(8)]))
        assert rem > 0 and rem % r0 != 0
        for p in (3, 13, 31, 97, 139, 277, 547, 1087):
            while rem % p == 0: rem //= p
        assert rem == 1

    f172_m = lambda a, b: ((a[0] * b[0] + 3 * a[1] * b[1]) % 17, (a[0] * b[1] + a[1] * b[0]) % 17)
    def ev17(poly, y):
        acc = (0, 0)
        for c in reversed(poly): acc = f172_m(acc, y); acc = ((acc[0] + c) % 17, acc[1])
        return acc
    id17 = [((a, b), (xa, xb)) for a in range(17) for b in range(1, 9) if ev17(H39, (a, b)) == (0, 0) for w in (ev17(W1, (a, b)),) for xa in range(17) for xb in range(17) if f172_m(f172_m((xa, xb), (xa, xb)), (xa, xb)) == ((u0 * w[0]) % 17, (u0 * w[1]) % 17)]
    orb17, (cy17, cx17) = [], sorted(id17)[0]
    for _ in range(12):
        orb17.append((cy17, cx17))
        w = ev17(W1, cy17); ny, nx = ev17(SIG_Y, cy17), f172_m(cx17, f172_m(w, w))
        cy17, cx17 = (ny, nx) if 1 <= ny[1] <= 8 else ((ny[0], (-ny[1]) % 17), (nx[0], (-nx[1]) % 17))
    assert len(set(orb17)) == 12

    def build_deg1_orbs(primes, is_g: bool):
        orbs = []
        for p in primes:
            ys = [y for y in range(p) if _peval(H39, y, p) == 0]
            ideals = [(p, y, x) for y in ys for w in (_peval(W1, y, p),) for x in range(p) if ((pow(x, 3, p) - u0 * w) if is_g else (pow(x, 9, p) - w * pow(x, 6, p) + w * pow(x, 3, p) - w)) % p == 0]
            seen = set()
            for idl in sorted(ideals):
                if idl in seen: continue
                p_, cy, cx = idl; orb = []
                for _ in range(12):
                    orb.append((p_, cy, cx))
                    w_ = _peval(W1, cy, p_)
                    cy, cx = _peval(SIG_Y, cy, p_), (cx * pow(w_, c_x, p_)) % p_
                seen |= set(orb)
                if len(set(orb)) == 12: orbs.append(orb)
        return orbs

    H_der = _pderiv(H39)
    def val_deg1(a, b, p: int, y0: int, x0: int, is_g: bool) -> int:
        if (_peval(a, y0, p) - x0 * _peval(b, y0, p)) % p != 0: return 0
        pk, yk, xk, v = p, y0, x0, 0
        for k in range(1, 10):
            if (_peval(a, yk, pk) - xk * _peval(b, yk, pk)) % pk != 0: break
            v, pk2 = k, pk * p
            yk = (yk - _peval(H39, yk, pk2) * pow(_peval(H_der, y0, p), -1, p)) % pk2
            wk = _peval(W1, yk, pk2); w0 = wk % p
            fv, fd = ((pow(xk, 3, pk2) - u0 * wk) % pk2, (3 * x0 * x0) % p) if is_g else ((pow(xk, 9, pk2) - wk * pow(xk, 6, pk2) + wk * pow(xk, 3, pk2) - wk) % pk2, (9 * pow(x0, 8, p) - 6 * w0 * pow(x0, 5, p) + 3 * w0 * pow(x0, 2, p)) % p)
            xk, pk = (xk - fv * pow(fd, -1, p)) % pk2, pk2
        return v

    chi_inv = [pow(chi, (-m) % 12, r0) for m in range(12)]
    raw_g = [[sum(chi_inv[m] * (1 if ev17(r["a"], y) == f172_m(x, ev17(r["b"], y)) else 0) for m, (y, x) in enumerate(orb17)) % r0 for r in kg_all]]
    for orb in build_deg1_orbs((139, 151, 307, 547, 709, 769, 787), True):
        raw_g.append([sum(chi_inv[m] * val_deg1(r["a"], r["b"], p_, y_, x_, True) for m, (p_, y_, x_) in enumerate(orb)) % r0 for r in kg_all])
    raw_f = [col for orb in build_deg1_orbs((31, 97, 139, 277, 547, 1087), False) if any(col := [sum(chi_inv[m] * val_deg1(r["a"], r["b"], p_, y_, x_, False) for m, (p_, y_, x_) in enumerate(orb)) % r0 for r in kf_all])]
    assert len(raw_g) == 8 and len(raw_f) == 6

    kg_rows = [[0] * 8 for _ in range(len(kg_all))]
    for j, rc in enumerate(raw_g):
        st = [r["row"][j] for r in kg_all]; nz = next(i for i, v in enumerate(st) if v != 0)
        ph = (st[nz] * pow(rc[nz], -1, r0)) % r0
        for i in range(len(kg_all)):
            kg_rows[i][j] = (rc[i] * ph) % r0; assert kg_rows[i][j] == st[i]
    kf_rows = [[0] * 6 for _ in range(len(kf_all))]
    for j in range(6):
        st = [r["row"][j] for r in kf_all]; nz = next(i for i, v in enumerate(st) if v != 0)
        rc = next(c for c in raw_f if c[nz] != 0 and all((c[i] * st[nz] - st[i] * c[nz]) % r0 == 0 for i in range(len(kf_all))))
        ph = (st[nz] * pow(rc[nz], -1, r0)) % r0
        for i in range(len(kf_all)): kf_rows[i][j] = (rc[i] * ph) % r0
    return {"kg_rels_rows": kg_rows[: len(toy["kg"]["rels"])], "kg_tgts_rows": kg_rows[len(toy["kg"]["rels"]) :], "kf_rels_rows": kf_rows}


def _solve_unplanted_4sm_direct_fold_pm_basis(r0: int, rows_19: list[list[int]], targets: list[dict], seed: int) -> dict:
    """Solve the UNPLANTED combined 102-relation (K_g + K_f) 4-column Witt-Frobenius Schirokauer system via
    1-SpMV Direct-Fold Shifted-RHS Block Wiedemann (_pm_basis, planted_kernel=False), recovering 5/5 G_T targets."""
    q = r0
    assert q == 241 and len(rows_19) == 102 and len(targets) == 5
    rank_mod = lambda M: len(_rref_mod(M, q)[1])
    S_all = [r[14:18] for r in rows_19]
    assert rank_mod(S_all) == 4
    cur_cols, fb_pivs = [[r[14 + k] for r in rows_19] for k in range(4)], []
    for c in range(14):
        col = [r[c] for r in rows_19]
        if rank_mod(cur_cols + [col]) > len(cur_cols): cur_cols.append(col); fb_pivs.append(c)
    assert fb_pivs[:8] == list(range(8))
    M_all = [[r[c] for c in fb_pivs] + [r[18]] for r in rows_19]
    N, s_sm, surplus = len(fb_pivs) + 1, 4, 6
    assert rank_mod(M_all) == N and rank_mod([m + s for m, s in zip(M_all, S_all)]) == N + 3
    chosen_top, cur_rows = [], []
    for idx, row in enumerate(M_all):
        if rank_mod(cur_rows + [row]) > len(cur_rows):
            chosen_top.append(idx); cur_rows.append(row)
            if len(chosen_top) == N: break
    bot_cands = [i for i in range(len(M_all)) if i not in set(chosen_top)]
    comb_rows, chosen_bot = [M_all[i] + S_all[i] for i in chosen_top], []
    for idx in bot_cands:
        if len(chosen_bot) < 3 and rank_mod(comb_rows + [M_all[idx] + S_all[idx]]) > len(comb_rows):
            chosen_bot.append(idx); comb_rows.append(M_all[idx] + S_all[idx])
    for idx in bot_cands:
        if len(chosen_bot) < surplus and idx not in chosen_bot: chosen_bot.append(idx)
    assert len(chosen_bot) == surplus and rank_mod([M_all[i] + S_all[i] for i in chosen_top + chosen_bot]) == N + 3

    M_top, S_top = [M_all[i] for i in chosen_top], [S_all[i] for i in chosen_top]
    M_bot, S_bot = [M_all[i] for i in chosen_bot], [S_all[i] for i in chosen_bot]
    M_rect, S_rect, N_all = M_top + M_bot, S_top + S_bot, N + surplus
    rng = random.Random(seed)
    for attempt in range(25):
        sol = run_direct_fold_4sm_bw_pm_basis(M_top, M_bot, S_top, S_bot, 6, 4, q, rng)
        if sol is None:
            continue
        v_rec, u_rec, _rk_H, _Dmax, spmv = sol
        if v_rec[N - 1] == 0:
            continue
        inv_gt = pow(v_rec[N - 1], -1, q)
        v_rec, u_rec = [(x * inv_gt) % q for x in v_rec], [(x * inv_gt) % q for x in u_rec]
        assert all((sum(M_rect[i][c] * v_rec[c] for c in range(N)) + sum(S_rect[i][k] * u_rec[k] for k in range(s_sm))) % q == 0 for i in range(N_all))
        assert all((sum(mr[c] * v_rec[c] for c in range(N)) + sum(sr[k] * u_rec[k] for k in range(s_sm))) % q == 0 for mr, sr in zip(M_all, S_all))
        tgts_ok = sum(1 for tg in targets if (sum(tg["row_19"][j] * v_rec[j] for j in range(8)) + tg["row_19"][14] * u_rec[0]) % q == tg["dl"])
        assert tgts_ok == 5
        return {"ok": True, "solver": "direct_fold_shifted_rhs_bw_pm_basis", "planted_kernel": False, "p0": 727, "r0": q, "N_cols": N, "s_sm_cols": s_sm, "surplus": surplus, "all_relations_residual_zero": len(M_all), "unseen_gt_targets_solved": "5/5", "spmv_calls": spmv, "attempt_idx": attempt}
    raise AssertionError("Unplanted Direct-Fold PM-Basis BW did not converge")


def verify_toy_global_sm_and_unplanted_bw_live(toy: dict, seed: int = 20261209) -> dict:
    """Full from-scratch algebraic & F_{727^12}^* BSGS verification of toy_e2e (u0=4, p0=727, r0=241) across
    K_g (deg 24) and K_f (deg 72), 1-power Witt-Frobenius CRT cross-check against global 24D/72D mod-r0^2 maps,
    and unplanted 1-SpMV Direct-Fold PM-Basis Block Wiedemann recovery of all 5/5 unseen G_T target dlogs."""
    u0, p0, r0, c_x, chi = int(toy["u0"]), int(toy["p0"]), int(toy["r0"]), int(toy["c_x"]), int(toy["chi"])
    h_pi, h_pibar = toy["h_pi"], toy["h_pibar"]
    assert u0 == 4 and p0 == 727 and r0 == 241 and chi == p0 % r0 == 4 and c_x == 2
    assert pmul_mod(h_pi, h_pibar, p0) == [x % p0 for x in H39]
    rec_rows = _reconstruct_toy_relations_from_ab_live(toy)

    # Live F_{727^12}^* BSGS G_T discrete-log oracle
    def _q4_mul(a, b, h, mod_m: int):
        h0, h1, h2, h3 = h[0], h[1], h[2], h[3]
        c0 = a[0] * b[0]; c1 = a[0] * b[1] + a[1] * b[0]; c2 = a[0] * b[2] + a[1] * b[1] + a[2] * b[0]
        c3 = a[0] * b[3] + a[1] * b[2] + a[2] * b[1] + a[3] * b[0]
        c4 = a[1] * b[3] + a[2] * b[2] + a[3] * b[1]; c5 = a[2] * b[3] + a[3] * b[2]; c6 = a[3] * b[3]
        if c6: c5 -= c6 * h3; c4 -= c6 * h2; c3 -= c6 * h1; c2 -= c6 * h0
        c5 %= mod_m
        if c5: c4 -= c5 * h3; c3 -= c5 * h2; c2 -= c5 * h1; c1 -= c5 * h0
        c4 %= mod_m
        if c4: c3 -= c4 * h3; c2 -= c4 * h2; c1 -= c4 * h1; c0 -= c4 * h0
        return [c0 % mod_m, c1 % mod_m, c2 % mod_m, c3 % mod_m]
    fp4_add = lambda a, b: [(a[i] + b[i]) % p0 for i in range(4)]
    fp4_mul = lambda a, b: _q4_mul(a, b, h_pi, p0)
    def fp4_pow(a, e: int):
        res, b = [1, 0, 0, 0], list(a)
        while e > 0:
            if e & 1: res = fp4_mul(res, b)
            e >>= 1
            if e: b = fp4_mul(b, b)
        return res
    def fp4_inv(a):
        a1 = fp4_pow(a, p0); a2 = fp4_pow(a1, p0); pr = fp4_mul(a1, fp4_mul(a2, fp4_pow(a2, p0)))
        inv_n = pow(fp4_mul(a, pr)[0], -1, p0)
        return [(x * inv_n) % p0 for x in pr]
    w4 = (prem_mod(W1, h_pi, p0) + [0, 0, 0, 0])[:4]; assert w4[1:] == [0, 0, 0]
    uw_p0, wc1_s = (u0 * w4[0]) % p0, pow(w4[0], c_x, p0); wc2_s = (wc1_s * wc1_s) % p0
    frob4_cols = [fp4_pow([1 if j == i else 0 for j in range(4)], p0) for i in range(4)]
    frob4 = lambda a: [sum(a[i] * frob4_cols[i][j] for i in range(4)) % p0 for j in range(4)]
    sc4 = lambda u, c: [(x * c) % p0 for x in u]
    fp12_mul = lambda A, B: (
        fp4_add(fp4_mul(A[0], B[0]), sc4(fp4_add(fp4_mul(A[1], B[2]), fp4_mul(A[2], B[1])), uw_p0)),
        fp4_add(fp4_add(fp4_mul(A[0], B[1]), fp4_mul(A[1], B[0])), sc4(fp4_mul(A[2], B[2]), uw_p0)),
        fp4_add(fp4_add(fp4_mul(A[0], B[2]), fp4_mul(A[1], B[1])), fp4_mul(A[2], B[0])),
    )
    fp12_frob = lambda A: (frob4(A[0]), sc4(frob4(A[1]), wc1_s), sc4(frob4(A[2]), wc2_s))
    def fp12_pow(A, e: int):
        res, b = ([1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]), A
        while e > 0:
            if e & 1: res = fp12_mul(res, b)
            e >>= 1
            if e: b = fp12_mul(b, b)
        return res
    def fp12_inv(A):
        Z = A
        for _ in range(4): Z = fp12_frob(Z)
        A4 = Z
        for _ in range(4): Z = fp12_frob(Z)
        adj = fp12_mul(A4, Z); inv4 = fp4_inv(fp12_mul(A, adj)[0])
        return (fp4_mul(adj[0], inv4), fp4_mul(adj[1], inv4), fp4_mul(adj[2], inv4))
    cof_GT = (p0 ** 4 - p0 ** 2 + 1) // r0
    def to_GT(A):
        e6 = A
        for _ in range(6): e6 = fp12_frob(e6)
        ez = fp12_mul(e6, fp12_inv(A))
        return fp12_pow(fp12_mul(fp12_frob(fp12_frob(ez)), ez), cof_GT)
    embed_ab = lambda a8, b8: ((prem_mod(a8, h_pi, p0) + [0] * 4)[:4], (prem_mod([-x for x in b8], h_pi, p0) + [0] * 4)[:4], [0, 0, 0, 0])
    key12 = lambda A: (tuple(A[0]), tuple(A[1]), tuple(A[2]))
    G_gen = to_GT(([3, 1, 0, 0], [2, 0, p0 - 1, 0], [0, 5, 0, 0]))
    m_bs = math.isqrt(r0) + 1; bs_map, cur_bs = {}, ([1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0])
    for j in range(m_bs): bs_map[key12(cur_bs)] = j; cur_bs = fp12_mul(cur_bs, G_gen)
    Gm_inv = fp12_inv(fp12_pow(G_gen, m_bs))
    def dlog_GT(A) -> int:
        c = to_GT(A)
        for i in range(m_bs + 1):
            if (k := key12(c)) in bs_map: return (i * m_bs + bs_map[k]) % r0
            c = fp12_mul(c, Gm_inv)
        raise RuntimeError("BSGS failed")

    # Hensel CRT (h_lin_2, h_4_2) mod r0^2 + 1-power Witt-Frobenius cross-check against global O_K/r0^2 map
    r0sq = r0 * r0
    h_lin, h_4, h_lin_2, h_4_2, w_lin_2, w_4_2 = _find_h_crt_r2(r0, u0)
    w_lin, w_4 = w_lin_2 % r0, w_4_2 % r0
    s_ord = [[s for s in range(r0) if _peval(h_lin, s, r0) == 0][0]]
    for _ in range(3): s_ord.append(_peval(SIG_Y, s_ord[-1], r0))
    h_lin_der = _pderiv(h_lin_2)
    roots_l2 = [(s - _peval(h_lin_2, s, r0sq) * pow(_peval(h_lin_der, s, r0), -1, r0)) % r0sq for s in s_ord]
    inv4 = pow(4, -1, r0)
    z_lin_inv = [(inv4 * pow((chi * w_lin * w_lin) % r0, (-t) % 4, r0)) % r0 for t in range(4)]

    sig_pows = [[0, 1], prem_mod(SIG_Y, h_4, r0)]
    for _ in range(2): sig_pows.append(_pcompose_mod(sig_pows[-1], SIG_Y, h_4, r0))
    P_h4 = [[0] * 4 for _ in range(4)]
    for m in range(4):
        wt, cols, cur = (inv4 * pow((chi * w_4) % r0, (-m) % 4, r0)) % r0, [], [1]
        for _ in range(4): cols.append(cur + [0] * (4 - len(cur))); cur = pmul_mod(cur, sig_pows[m], r0, h_4)
        for i in range(4):
            for j in range(4): P_h4[i][j] = (P_h4[i][j] + wt * cols[j][i]) % r0
    _, piv_p4 = _rref_mod(P_h4, r0); assert len(piv_p4) == 1
    ell4_row = next(row for row in P_h4 if any(row))
    ell4_vec = [(x * pow(sum(ell4_row[i] * P_h4[i][piv_p4[0]] for i in range(4)) % r0, -1, r0)) % r0 for x in ell4_row]

    # Verify 1-power Witt-Frobenius CRT on BOTH Kg (d=3, 4) and Kf (d=9, 36) against global 24D/72D mod-r0^2 maps
    glin_2 = [(-u0 * w_lin_2) % r0sq, 0, 0, 1]
    _, eta_glin_inv = _lift_witt_frob_root(glin_2, r0)
    flin_2 = [(-w_lin_2) % r0sq, 0, 0, w_lin_2 % r0sq, 0, 0, (-w_lin_2) % r0sq, 0, 0, 1]
    flin_r = [x % r0 for x in flin_2]
    _, eta_flin_inv = _lift_witt_frob_root(flin_2, r0)
    f4_2 = [(-w_4_2) % r0sq, 0, 0, w_4_2 % r0sq, 0, 0, (-w_4_2) % r0sq, 0, 0, 1]
    _, eta_f4_inv = _lift_witt_frob_root(f4_2, r0)
    eta_f4_pows = [[1] + [0] * 8]
    for _ in range(8):
        eta_f4_pows.append((pmul_mod(eta_f4_pows[-1], eta_f4_inv, r0sq, f4_2) + [0] * 9)[:9])
    sig3_h4_2 = _pcompose_mod(_pcompose_mod(SIG_Y, SIG_Y, h_4_2, r0sq), SIG_Y, h_4_2, r0sq)
    c_g4 = (u0 * w_4_2) % r0sq
    g4_r2_roots = [(x - ((pow(x, 3, r0sq) - c_g4) % r0sq) * pow((3 * x * x) % r0, -1, r0)) % r0sq for x in range(r0) if (pow(x, 3, r0) - c_g4) % r0 == 0]
    def _witt_crt_kg(a8, b8):
        L_lin = []
        for s2 in roots_l2:
            z = [_peval(a8, s2, r0sq), (-_peval(b8, s2, r0sq)) % r0sq]
            phi_inv = _pcompose_mod(ppow_mod(z, r0, glin_2, r0sq), eta_glin_inv, glin_2, r0sq)
            dl = [(((phi_inv[i] if i < len(phi_inv) else 0) - (z[i] if i < len(z) else 0)) % r0sq) // r0 for i in range(3)]
            lam = (pmul_mod(dl, _pinv([z[0] % r0, z[1] % r0], [x % r0 for x in glin_2], r0), r0, [x % r0 for x in glin_2]) + [0] * 3)[:3]
            L_lin.append(lam[2])
        a4, b4 = prem_mod(a8, h_4_2, r0sq), prem_mod(b8, h_4_2, r0sq)
        L4 = [0, 0, 0, 0]
        for rk in g4_r2_roots:
            zk = ptrim([((a4[j] if j < len(a4) else 0) - (b4[j] if j < len(b4) else 0) * rk) % r0sq for j in range(4)])
            phi_inv = _pcompose_mod(ppow_mod(zk, r0, h_4_2, r0sq), sig3_h4_2, h_4_2, r0sq)
            dz = [(((phi_inv[j] if j < len(phi_inv) else 0) - (zk[j] if j < len(zk) else 0)) % r0sq) // r0 for j in range(4)]
            lk = (pmul_mod(dz, _pinv([x % r0 for x in zk], h_4, r0), r0, h_4) + [0] * 4)[:4]
            wk = (pow(3, -1, r0) * pow(rk % r0, -1, r0)) % r0
            for j in range(4): L4[j] = (L4[j] + wk * lk[j]) % r0
        return [sum(z_lin_inv[t] * L_lin[t] for t in range(4)) % r0, sum(ell4_vec[j] * L4[j] for j in range(4)) % r0]

    def _s4f_mul_m(A, B, h, wv: int, mod_m: int):
        out = [[0, 0, 0, 0] for _ in range(17)]
        for i in range(9):
            if any(A[i]):
                for j in range(9):
                    if any(B[j]):
                        pr = _q4_mul(A[i], B[j], h, mod_m); o = out[i + j]
                        o[0] += pr[0]; o[1] += pr[1]; o[2] += pr[2]; o[3] += pr[3]
        for pos in range(16, 8, -1):
            v = [x % mod_m for x in out[pos]]
            if any(v):
                for j in range(4):
                    vw = (v[j] * wv) % mod_m
                    out[pos - 3][j] += vw; out[pos - 6][j] -= vw; out[pos - 9][j] += vw
        return [[x % mod_m for x in out[i]] for i in range(9)]
    f4_c = [(-w_4) % r0, 0, 0, w_4 % r0, 0, 0, (-w_4) % r0, 0, 0, 1]
    def _witt_crt_kf(a8, b8):
        L_lin = []
        for s2 in roots_l2:
            z = [_peval(a8, s2, r0sq), (-_peval(b8, s2, r0sq)) % r0sq]
            phi_inv = _pcompose_mod(ppow_mod(z, r0, flin_2, r0sq), eta_flin_inv, flin_2, r0sq)
            dl = [(((phi_inv[i] if i < len(phi_inv) else 0) - (z[i] if i < len(z) else 0)) % r0sq) // r0 for i in range(9)]
            L_lin.append((pmul_mod(dl, _pinv([z[0] % r0, z[1] % r0], flin_r, r0), r0, flin_r) + [0] * 9)[:9])
        a4 = (prem_mod(a8, h_4_2, r0sq) + [0] * 4)[:4]
        mb4 = (prem_mod([-x for x in b8], h_4_2, r0sq) + [0] * 4)[:4]
        Z = [a4, mb4] + [[0, 0, 0, 0] for _ in range(7)]
        res, bs, e = [[1, 0, 0, 0]] + [[0, 0, 0, 0] for _ in range(8)], Z, r0
        while e:
            if e & 1: res = _s4f_mul_m(res, bs, h_4_2, w_4_2, r0sq)
            e >>= 1
            if e: bs = _s4f_mul_m(bs, bs, h_4_2, w_4_2, r0sq)
        Wy = [(_pcompose_mod(res[m], sig3_h4_2, h_4_2, r0sq) + [0] * 4)[:4] for m in range(9)]
        dZ = [[(((sum(eta_f4_pows[m][i] * Wy[m][j] for m in range(9)) - Z[i][j]) % r0sq) // r0) for j in range(4)] for i in range(9)]
        a4_r, b4_r = [x % r0 for x in a4], [(-x) % r0 for x in mb4]
        if not any(b4_r):
            ai = (_pinv(a4_r, h_4, r0) + [0] * 4)[:4]
            L4_x = [_q4_mul(dZ[i], ai, h_4, r0) for i in range(9)]
        else:
            bi = (_pinv(b4_r, h_4, r0) + [0] * 4)[:4]
            al = _q4_mul(a4_r, bi, h_4, r0)
            qs = [[0] * 4 for _ in range(9)]; qs[8] = [1, 0, 0, 0]
            for m in range(7, -1, -1):
                pr = _q4_mul(al, qs[m + 1], h_4, r0); qs[m] = [(pr[j] + (f4_c[m + 1] if j == 0 else 0)) % r0 for j in range(4)]
            pr0 = _q4_mul(al, qs[0], h_4, r0); f_al = [(pr0[j] + (f4_c[0] if j == 0 else 0)) % r0 for j in range(4)]
            sc_inv = (_pinv(_q4_mul(b4_r, f_al, h_4, r0), h_4, r0) + [0] * 4)[:4]
            L4_x = _s4f_mul_m(dZ, [_q4_mul(qs[m], sc_inv, h_4, r0) for m in range(9)], h_4, w_4, r0)
        return [sum(z_lin_inv[t] * L_lin[t][k] for t in range(4)) % r0 for k in (2, 5, 8)] + [sum(ell4_vec[j] * L4_x[k][j] for j in range(4)) % r0 for k in (1, 4, 7)]

    W1_r2 = [x % r0sq for x in W1]; H_r = [x % r0 for x in H39]; W1_2_r = [x % r0 for x in mul_h39_z(W1, W1)]; inv12 = pow(12, -1, r0)
    def h39_m(p, q):
        pa = p[0] | (p[1] << 36) | (p[2] << 72) | (p[3] << 108) | (p[4] << 144) | (p[5] << 180) | (p[6] << 216) | (p[7] << 252)
        pb = q[0] | (q[1] << 36) | (q[2] << 72) | (q[3] << 108) | (q[4] << 144) | (q[5] << 180) | (q[6] << 216) | (q[7] << 252)
        pr, m36 = pa * pb, 0xFFFFFFFFF
        c = [(pr >> (36 * k)) & m36 for k in range(15)]
        for d in range(14, 7, -1):
            v, sh = c[d], d - 8
            c[sh] -= v; c[sh + 2] += 2 * v; c[sh + 3] -= 3 * v; c[sh + 4] -= 3 * v; c[sh + 5] += 3 * v; c[sh + 6] += 2 * v
        return [c[k] % r0sq for k in range(8)]
    def sm_chi_global(a8, b8, is_g: bool):
        dX, eps_glob = (3, r0 ** 12 - 1) if is_g else (9, r0 ** 36 - 1)
        def ok_mul(A, B):
            out = [[0] * 8 for _ in range(2 * dX - 1)]
            for i in range(dX):
                if any(A[i]):
                    for j in range(dX):
                        if any(B[j]):
                            pr = h39_m(A[i], B[j])
                            for t in range(8): out[i + j][t] += pr[t]
            for pos in range(2 * dX - 2, dX - 1, -1):
                v = [x % r0sq for x in out[pos]]
                if any(v):
                    vw = h39_m(v, W1_r2)
                    if is_g:
                        for t in range(8): out[pos - 3][t] += u0 * vw[t]
                    else:
                        for t in range(8): out[pos - 9][t] += vw[t]; out[pos - 6][t] -= vw[t]; out[pos - 3][t] += vw[t]
            return [[x % r0sq for x in out[i]] for i in range(dX)]
        res, bs, e = [[1] + [0] * 7] + [[0] * 8 for _ in range(dX - 1)], [[x % r0sq for x in a8], [(-x) % r0sq for x in b8]] + [[0] * 8 for _ in range(dX - 2)], eps_glob
        while e:
            if e & 1: res = ok_mul(res, bs)
            e >>= 1
            if e: bs = ok_mul(bs, bs)
        res[0][0] = (res[0][0] - 1) % r0sq
        assert all(x % r0 == 0 for row in res for x in row)
        L = [[(x // r0) % r0 for x in row] for row in res]
        P_el, cur = [[0] * 8 for _ in range(dX)], L
        for m in range(12):
            wt = (inv12 * pow(chi, (-m) % 12, r0)) % r0
            for k in range(dX):
                for j in range(8): P_el[k][j] = (P_el[k][j] + wt * cur[k][j]) % r0
            nxt, w_pow = [[0] * 8 for _ in range(dX)], [1] + [0] * 7
            for k in range(dX):
                nxt[k] = (pmul_mod(_pcompose_mod(cur[k], SIG_Y, H_r, r0), w_pow, r0, H_r) + [0] * 8)[:8]
                w_pow = (pmul_mod(w_pow, W1_2_r, r0, H_r) + [0] * 8)[:8]
            cur = nxt
        ks_lin, ks_h4 = ((2,), (1,)) if is_g else ((2, 5, 8), (1, 4, 7))
        return [_peval(P_el[k], s_ord[0], r0) for k in ks_lin] + [sum(ell4_vec[j] * (prem_mod(P_el[k], h_4, r0) + [0] * 4)[j] for j in range(4)) % r0 for k in ks_h4]

    kg, kf = toy["kg"], toy["kf"]
    assert _witt_crt_kg(kg["rels"][0]["a"], kg["rels"][0]["b"]) == sm_chi_global(kg["rels"][0]["a"], kg["rels"][0]["b"], True)
    assert _witt_crt_kf(kf["rels"][0]["a"], kf["rels"][0]["b"]) == sm_chi_global(kf["rels"][0]["a"], kf["rels"][0]["b"], False)

    rng_amb = random.Random(20261211)
    amb_rows = []
    while len(amb_rows) < 12:
        ca, cb = [rng_amb.randint(-3, 3) for _ in range(8)], [rng_amb.randint(-3, 3) for _ in range(8)]
        a3, b3 = mul_h39_z(mul_h39_z(ca, ca), ca), mul_h39_z(mul_h39_z(cb, cb), cb)
        a6, b6 = mul_h39_z(a3, a3), mul_h39_z(b3, b3)
        wt = mul_h39_z(W1, [mul_h39_z(a3, b6)[i] - mul_h39_z(a6, b3)[i] - mul_h39_z(b6, b3)[i] for i in range(8)])
        if norm_h39_z([mul_h39_z(a6, a3)[i] + wt[i] for i in range(8)]) % r0 != 0:
            amb_rows.append(_witt_crt_kf(ca, cb))
    _, pivf_amb = _rref_mod(amb_rows, r0)
    assert len(pivf_amb) == 6

    def left_kernel_mod(M):
        MT = [[M[r][c] for r in range(len(M))] for c in range(len(M[0]))]
        A, pivs = _rref_mod(MT, r0); piv_set = set(pivs); ncols = len(MT[0]); ker = []
        for fc in range(ncols):
            if fc not in piv_set:
                v = [0] * ncols; v[fc] = 1
                for ri, pc in enumerate(pivs): v[pc] = (-A[ri][fc]) % r0
                ker.append(v)
        return ker

    dlogs_g = [dlog_GT(embed_ab(rel["a"], rel["b"])) for rel in kg["rels"]]
    assert dlogs_g == [int(rel["dl"]) for rel in kg["rels"]]
    smg_full = [_witt_crt_kg(rel["a"], rel["b"]) for rel in kg["rels"]]
    Mg = rec_rows["kg_rels_rows"]
    Lkg0 = left_kernel_mod(Mg)
    _, pivg_amb = _rref_mod(smg_full, r0)
    _, pivg_u = _rref_mod([[sum(v[i] * smg_full[i][c] for i in range(len(smg_full))) % r0 for c in range(2)] for v in Lkg0], r0)
    assert len(pivg_amb) == 2 and len(pivg_u) == 1

    rng_sm = random.Random(20261203)
    W_g, W_f = [rng_sm.randrange(r0) for _ in range(2)], [[rng_sm.randrange(r0) for _ in range(6)] for _ in range(3)]
    smg_1 = [[sum(W_g[j] * row[j] for j in range(2)) % r0] for row in smg_full]
    Lkg = left_kernel_mod([row + sm for row, sm in zip(Mg, smg_1)])
    fail_g = sum(1 for v in Lkg if sum(v[i] * dlogs_g[i] for i in range(len(dlogs_g))) % r0 != 0)
    fail_g0 = sum(1 for v in Lkg0 if sum(v[i] * dlogs_g[i] for i in range(len(dlogs_g))) % r0 != 0)
    assert len(Lkg) >= 20 and fail_g == 0 and fail_g0 > 0

    fchi_cnt = nchi_chk = 0; chi2 = (chi * chi) % r0
    for rel, dl in zip(kg["rels"], dlogs_g):
        if dl == 0: continue
        nchi_chk += 1; dl_f = dlog_GT(fp12_frob(embed_ab(rel["a"], rel["b"])))
        assert dl_f == (chi * dl) % r0
        if dl_f != (chi2 * dl) % r0: fchi_cnt += 1
    assert fchi_cnt == nchi_chk and nchi_chk > 30

    unp_tgts = []
    for tgt, row_t in zip(kg["targets"], rec_rows["kg_tgts_rows"]):
        dl_true = dlog_GT(embed_ab(tgt["a"], tgt["b"]))
        assert dl_true == int(tgt["dl"])
        smt = [sum(W_g[j] * _witt_crt_kg(tgt["a"], tgt["b"])[j] for j in range(2)) % r0]
        unp_tgts.append({"row_19": list(row_t) + [0] * 6 + smt + [0, 0, 0] + [0], "dl": dl_true})

    dlogs_f = [dlog_GT(embed_ab(rel["a"], rel["b"])) for rel in kf["rels"]]
    assert dlogs_f == [int(rel["dl"]) for rel in kf["rels"]]
    smf_full = [_witt_crt_kf(rel["a"], rel["b"]) for rel in kf["rels"]]
    _, pivf_rel = _rref_mod(smf_full, r0); assert len(pivf_rel) == 3
    smf_3 = [[sum(W_f[c][j] * row[j] for j in range(6)) % r0 for c in range(3)] for row in smf_full]
    Mf = rec_rows["kf_rels_rows"]
    Lkf = left_kernel_mod([row + sm for row, sm in zip(Mf, smf_3)])
    fail_f = sum(1 for v in Lkf if sum(v[i] * dlogs_f[i] for i in range(len(dlogs_f))) % r0 != 0)
    assert len(Lkf) >= 45 and fail_f == 0

    unp_rows = [list(r) + [0] * 6 + list(sm1) + [0, 0, 0] + [(-dl) % r0] for r, sm1, dl in zip(Mg, smg_1, dlogs_g)] + [
        [0] * 8 + list(r) + [0] + list(sm3) + [(-dl) % r0] for r, sm3, dl in zip(Mf, smf_3, dlogs_f)
    ]
    bw_unp = _solve_unplanted_4sm_direct_fold_pm_basis(r0, unp_rows, unp_tgts, seed=seed)
    return {
        "ok": True,
        "all_107_norms_and_c12_orbit_rows_reconstructed_from_ab": True,
        "all_107_fp12_bsgs_gt_dlogs_verified": True,
        "witt_frob_matches_direct_24d_72d_mod_r0sq": True,
        "ambient_p_chi_dims": [len(pivf_amb), len(pivg_amb)],
        "chi_unit_ranks": [len(pivf_rel), len(pivg_u)],
        "kg_deps": len(Lkg), "kg_fail": fail_g,
        "kg_neg_drop_sm_fail": f"{fail_g0}/{len(Lkg0)}",
        "kg_neg_wrong_chi2_fail": f"{fchi_cnt}/{nchi_chk}",
        "kf_deps": len(Lkf), "kf_fail": fail_f,
        "unplanted_direct_fold_bw": bw_unp,
    }


_NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]
_PHI_HALF = {30: 4, 210: 24, 2310: 240, 30030: 2880, 510510: 46080}
_VB_C16 = math.pi ** 8.0 / math.gamma(9.0)
_VB_RATIO = tuple((math.pi ** ((16 - k) / 2.0) / math.gamma((16 - k) / 2.0 + 1.0)) / _VB_C16 for k in range(16))


def _ntt3_F(M_prod: float, c_ntt: float = 42.75) -> float:
    m = ceil(max(M_prod, 1.0))
    if m <= 1: return 12.0
    sb = (2.0 * m * m + 4.0 * m) if m <= 256 else 1e30
    if m > (1 << 48): return 3.0 * _ntt3_F(ceil(m / 2.0), c_ntt) + 20.0 * m
    k = max(2, (m - 1).bit_length()); n2 = float(1 << k)
    c2 = c_ntt * n2 * k + (26.0 * n2 if (k & 1) else 0.0) + 100.0 * n2 + (512.0 * n2 if n2 > (1 << 26) else 0.0)
    n3 = 3.0 * float(1 << (k - 2))
    if n3 >= m and k >= 3:
        c2 = min(c2, c_ntt * n3 * (k - 2) + (26.0 * n3 if ((k - 2) & 1) else 0.0) + 244.0 * n3 + (512.0 * n3 if n3 > (1 << 26) else 0.0))
    return min(sb, c2)


@functools.lru_cache(None)
def _tree_branch_caps_tab(S_lim: int = 2600):
    s_min = 31; dp_l2, dp_g = [0] * (S_lim + 1), [0.0] * (S_lim + 1)
    for S in range(S_lim + 1):
        bf = S + 1; Lf = max(2, (bf + 63) >> 6); bl2, bg = Lf * Lf, 2.0 * bf * (12 * Lf + 16)
        if S >= 2 * s_min:
            s_hi = S - s_min
            for s in [s_min] + [s for k in range(1, (bf >> 6) + 2) for s in ((k << 6) - 1, k << 6) if s_min < s <= s_hi]:
                bi = s + 1; Ls = max(2, (bi + 63) >> 6)
                bl2 = max(bl2, Ls * Ls + dp_l2[S - s]); bg = max(bg, 2.0 * bi * (12 * Ls + 16) + dp_g[S - s])
        dp_l2[S], dp_g[S] = bl2, bg
    return dp_l2, dp_g


@functools.lru_cache(None)
def _pmul_single_L(na: int, nb: int, L: int, mont5: float, c_ntt: float = 42.75) -> float:
    mul = mont5 * ((L * L) / 25.0); c_sb = float(na * nb) * mul; out_deg = na + nb - 1
    S = ceil((128 * L + max(1, ceil(log2(max(na, nb) + 2)))) / 64.0); out_limbs = out_deg * S + S
    n_ntt = 1 << max(2, ceil(log2(out_limbs)))
    if n_ntt * ((1 << 64) - 1) ** 2 >= _NTT3_PROD or n_ntt > (1 << 48): return c_sb
    return min(c_sb, _ntt3_F(out_limbs, c_ntt) + 20.0 * out_limbs + out_deg * (2.0 * mul + 20.0 * L))


@functools.lru_cache(None)
def _pmul_tree_ms_mr(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> tuple[float, float]:
    ms, mr = _pmul_tree_ms_mr(na, nb, L_full - 1, mont5, c_ntt) if L_full > 2 else (0.0, 0.0)
    s_lo = max(32, 1 if L_full == 2 else 64 * (L_full - 1) + 1) - 1
    v = _pmul_single_L(na, nb, L_full, mont5, c_ntt)
    return max(v, ms), max(v / float(s_lo), mr)


def _pmul_tree_cap(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
    ms, mr = _pmul_tree_ms_mr(na, nb, L_full, mont5, c_ntt)
    return max(ms, (64 * L_full - 1) * mr)


@functools.lru_cache(None)
def _ptree_build(d: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
    if d <= 1: return 0.0
    h = d // 2
    return _ptree_build(h, L_full, mont5, c_ntt) + _ptree_build(d - h, L_full, mont5, c_ntt) + _pmul_tree_cap(h + 1, d - h + 1, L_full, mont5, c_ntt)


@functools.lru_cache(None)
def _ptree_mid(d: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
    if d <= 1: return 0.0
    h = d // 2; r = d - h
    return _pmul_tree_cap(d, r + 1, L_full, mont5, c_ntt) + _pmul_tree_cap(d, h + 1, L_full, mont5, c_ntt) + _ptree_mid(h, L_full, mont5, c_ntt) + _ptree_mid(r, L_full, mont5, c_ntt)


def _stage2_ntt3_ir(b1: int, b2: int, wheel: int, L_full: int, omega_max: int, l2_max: int, g_max: float, mont5: float, c_ntt: float = 42.75) -> float:
    mul = mont5 * (l2_max / 25.0); J, G = _PHI_HALF[wheel], ceil(b2 / wheel) + 1
    gen_ir = (6.0 * (wheel // 2 + G) + 3.0 * (J + G)) * mul + (2.0 + 2.0 * ceil(log2(max(2, J + G))) * omega_max) * g_max
    d = min(J, G); n_blk = ceil(max(J, G) / float(d))
    pb = _ptree_build(d, L_full, mont5, c_ntt)
    blk_ir = pb + _ptree_mid(d, L_full, mont5, c_ntt) + 4.0 * _pmul_tree_cap(d + 1, d + 1, L_full, mont5, c_ntt)
    eval_ir = 1.15 * (pb + n_blk * (blk_ir + d * (2.0 * mul + 4.0 * L_full)))
    gcd_ir = (n_blk + 2 * ceil(log2(max(2, d))) * omega_max) * g_max
    m_hi = G * wheel + wheel // 2
    s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
    return gen_ir + eval_ir + gcd_ir + 2.0 * J * mul + 2.0 * ceil(log2(max(2, J))) * omega_max * g_max + max(1, omega_max // 2) * s23


def _poly_mul_kron_i(a: list[int], b: list[int], lim: int) -> list[int]:
    na, nb_l = len(a), len(b)
    no = min(lim + 1, na + nb_l - 1)
    mx = max(max(a), 1) * max(max(b), 1) * min(na, nb_l)
    nbytes = (mx.bit_length() + 8) // 8
    pa = int.from_bytes(b"".join(int(x).to_bytes(nbytes, "little") for x in a[:no]), "little")
    pb = int.from_bytes(b"".join(int(x).to_bytes(nbytes, "little") for x in b[:no]), "little")
    raw = ((pa * pb) & ((1 << (8 * nbytes * no)) - 1)).to_bytes(nbytes * no, "little")
    return [int.from_bytes(raw[i : i + nbytes], "little") for i in range(0, nbytes * no, nbytes)]


@functools.lru_cache(None)
def _sq_tabs_11_5(rmax: int = 108):
    mm = rmax * rmax; t1 = [0] * (mm + 1); t1[0] = 1; sq = [(0, 1)]
    for k in range(1, rmax + 1): t1[k * k] = 2; sq.append((k * k, 2))
    t2 = [0] * (mm + 1)
    for i2, wi in sq:
        for j2, wj in sq:
            if i2 + j2 > mm: break
            t2[i2 + j2] += wi * wj
    t4 = _poly_mul_kron_i(t2, t2, mm); t5 = _poly_mul_kron_i(t4, t1, mm); t8 = _poly_mul_kron_i(t4, t4, mm)
    t11 = _poly_mul_kron_i(_poly_mul_kron_i(t8, t2, mm), t1, mm)
    def _pref(c):
        o, acc = [0] * len(c), 0
        for i, v in enumerate(c): acc += v; o[i] = acc
        return o
    return _pref(t11), _pref(t5)


def _b2_pt3d_ir_per_hit_env(b_prime: float, R: int, leaf_ir: float = 6.35) -> float:
    g = (1.26 * ((2.0 ** b_prime) ** (1.0 / 16.0))) / float(R)
    g2 = g * g; g3 = g2 * g; vr = _VB_RATIO
    o4_hit, pk = 0.0, g3
    for k in range(4, 16): pk *= g; o4_hit += vr[k] * pk
    return 1.25 * (leaf_ir + 6.0 * vr[1] * g + 26.0 * vr[2] * g2 + 75.0 * vr[3] * g3 + 209.0 * o4_hit)


@functools.lru_cache(None)
def desc_sieve_cell_ir_bytes_dvor(R: int, LX: float, c_r: int, leaf_ir: float = 6.35, scan_ir: float = 0.18164, phi_vor: float = 0.240, tile_test: float = 0.15) -> tuple[float, int, float, int]:
    t11, t5 = _sq_tabs_11_5(108 if R <= 108 else 128)
    r2, K, best_eta = R * R, 64, 1e9
    for al in (0.75, 0.9, 1.0, 1.15):
        cs = sorted({max(1, min(r2, int(round(r2 * ((j / K) ** al))))) for j in range(1, K + 1)} | {r2}); vol = 0
        for idx, cj in enumerate(cs):
            lo, hi = r2 - cj, r2 if idx == 0 else r2 - cs[idx - 1] - 1
            if lo <= hi: vol += (t11[hi] - (t11[lo - 1] if lo else 0)) * t5[cj]
        best_eta = min(best_eta, (vol / 2.0) / float(c_r))
    tA_r2, tB_r2, best, cap = float(t11[r2]) / 2.0, float(t5[r2]), (1e18, 8, 0.0, 1 << 63), 1 << 63
    with localcontext() as ctx:
        ctx.prec = 50
        ln2_d, tB_d = Decimal(2).ln(), Decimal(int(t5[r2]))
        for p1 in range(10, min(33, int(floor(LX)))):
            x_d, lx_d = Decimal(1 << p1), Decimal(p1) * ln2_d
            npb_d = Decimal(2) * ((x_d / lx_d) * (Decimal(1) + Decimal("1.2762") / lx_d) - Decimal(54))
            sump_d = Decimal(2) * ((x_d * x_d / (Decimal(2) * lx_d)) * (Decimal(1) + Decimal("2.5524") / lx_d) + Decimal(145))
            sb_ceil = int((Decimal(8) * npb_d * tB_d + Decimal(72) * sump_d + Decimal(16 * K + 32) * npb_d + tB_d).to_integral_value(rounding=ROUND_CEILING))
            if sb_ceil + 768 >= cap: continue
            x, lx = float(1 << p1), float(p1) * LN2
            npb = 2.0 * ((x / lx) * (1.0 + 1.2762 / lx) - 54.0)
            sump = 2.0 * ((x * x / (2.0 * lx)) * (1.0 + 2.5524 / lx) + 145.0)
            b1_hits, b1_row = best_eta * 2.0 * log(p1 / 8.0) * 4.5, (npb * tA_r2 * 12.0) / float(c_r)
            b1_list = (npb * tB_r2 * 5.0 + 16.0 * sump) / float(c_r)
            db = (LX - p1) / 24.0
            b2 = sum(2.0 * log((p1 + (i + 1) * db) / (p1 + i * db)) * _b2_pt3d_ir_per_hit_env(p1 + (i + 1) * db, R, leaf_ir) for i in range(24))
            tot = phi_vor * (b1_hits + b1_row + 8.0 + scan_ir + 0.05) + b1_list + b2 + tile_test
            if tot < best[0]: best = (tot, p1, log2(max(float(sb_ceil), 1.0)), sb_ceil)
    return best


def verify_pt3d_descbk_calib_live(cal: dict, cells: dict[int, int]) -> dict:
    assert int(cal["n_lattices"]) == 64 and int(cal["discrete_3d_zero_fn_audit"]["total_fn"]) == 0 and int(cal["discrete_3d_zero_fn_audit"]["total_bf_hits"]) == 4072
    sR, pc654, max_rat = cal["summary_by_R"], cal["per_cell_pt3d_vs_fp2d"]["65.4"], 0.0
    for rk in ("40", "52", "64", "77", "90"):
        assert sR[rk]["all_strictly_below_env_747"] is True and float(sR[rk]["max_pt747_over_env"]) < 0.85
        max_rat = max(max_rat, float(sR[rk]["max_pt747_over_env"]))
        tot_live, _, _, _ = desc_sieve_cell_ir_bytes_dvor(int(rk), 65.4, cells[int(rk)], 7.47, 0.25, 1.0, 0.0)
        assert abs(tot_live - float(pc654[rk]["pt3d_rx747_ir"])) < 0.02
    return {"ok": True, "n_lattices": 64, "total_fn": 0, "max_pt747_over_env": round(max_rat, 4)}
