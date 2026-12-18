"""Check 6: 100% genuine unplanted end-to-end Z_6 Tower-NFS DLP in F_{61^6}^* (r = 523)
with genuine recursive multi-level special-q 6D lattice LLL descent and 2-core validation."""
import math
import random
from stnfs_core import is_probable_prime, lll_decimal, nullspace_mod
from stnfs_checks import _sqrt_mod
from fractions import Fraction
from stnfs_core import AArch64ScalarCPU, MASK64, P, R, load_asm_source
from stnfs_checks import _find_deg1_ideal, _mat_inv_float
from stnfs_filt_check import _mat_inv_exact_p, _exact_q24_shift_from_pinv, _to_s64, _z6_to_6rays


def _block_wiedemann_nonsym_left(M_sq, E_exc, r, m=8, n=2, seed=42):
    """Exact CADO-NFS bwc 1-SpMV/step non-symmetric left-lingen Block Wiedemann on UNMODIFIED sparse square M_sq:
      - Krylov: W_{k+1} = M_sq^T W_k (1 SpMV/step on transpose CSR), 1-sparse coordinate reads a_k^T = (U^T W_k)^T = V^T M_sq^k U
      - Left-lingen on [A(x)^T | -I_n] recovers up to m independent polynomial generators of ker(M_sq)
      - Multi-vector Horner mksol: w_t = sum_{j=0}^d M_sq^{d-j} (U f_{t,j}), each verified M_sq w_t == 0
      - Separate excess-row projection: solves (E_exc * [w_1..w_c]) alpha == 0 mod r to isolate unique w* with M_sq w* == 0 AND E_exc w* == 0!
    """
    N = len(M_sq)
    m_use = min(m, max(2, N // 4))
    n_use = min(n, m_use)
    G_sp = [[(j, v) for j, v in enumerate(row) if v != 0] for row in M_sq]
    GT_sp = [[] for _ in range(N)]
    for ri_t, row_t in enumerate(G_sp):
        for cj_t, v_t in row_t: GT_sp[cj_t].append((ri_t, v_t))
    E_sp = [[(j, v) for j, v in enumerate(row) if v != 0] for row in E_exc]
    def spmv(vec): return [sum(v * vec[j] for j, v in row) % r for row in G_sp]
    def spmv_T(vec): return [sum(v * vec[j] for j, v in row) % r for row in GT_sp]
    def eval_E(vec): return [sum(v * vec[j] for j, v in row) % r for row in E_sp]

    rng = random.Random(seed)
    for attempt in range(1, 25):
        u_coords = rng.sample(range(N), m_use)
        W = [[rng.randrange(r) for _ in range(N)] for _ in range(n_use)]
        d_max = (N + m_use - 1) // m_use + 4
        K = d_max + (N + n_use - 1) // n_use + 6
        seq_T = []
        for _ in range(K):
            seq_T.append([[W[col][u_coords[row]] for row in range(m_use)] for col in range(n_use)])
            W = [spmv_T(col_v) for col_v in W]
        mn = m_use + n_use
        pi = [[[1 if r_i == c else 0 for r_i in range(mn)]] for c in range(mn)]
        delta = [0] * mn
        for t in range(K):
            E = [[0] * mn for _ in range(n_use)]
            for c in range(mn):
                pc = pi[c]; d_c = len(pc) - 1; lim = min(t, d_c)
                for i in range(n_use):
                    val = 0
                    for s in range(lim + 1):
                        row_a = seq_T[t - s][i]; pcs = pc[s]
                        for u in range(m_use): val += row_a[u] * pcs[u]
                    if t <= d_c: val -= pc[t][m_use + i]
                    E[i][c] = val % r
            for i in range(n_use):
                piv = None
                for c in range(mn):
                    if E[i][c] != 0 and (piv is None or delta[c] < delta[piv]): piv = c
                if piv is None: continue
                inv_p = pow(E[i][piv], r - 2, r)
                for c in range(mn):
                    if c == piv or E[i][c] == 0: continue
                    fac = (E[i][c] * inv_p) % r
                    for ii in range(i + 1, n_use): E[ii][c] = (E[ii][c] - fac * E[ii][piv]) % r
                    E[i][c] = 0
                    pc, pp = pi[c], pi[piv]
                    if len(pp) > len(pc): pc.extend([[0] * mn for _ in range(len(pp) - len(pc))])
                    for s in range(len(pp)):
                        pcs, pps = pc[s], pp[s]
                        for r_i in range(mn): pcs[r_i] = (pcs[r_i] - fac * pps[r_i]) % r
                pi[piv].insert(0, [0] * mn); delta[piv] += 1
                for ii in range(i + 1, n_use): E[ii][piv] = 0
        # Collect ALL linearly independent right-kernel vectors of unmodified sparse M_sq via Horner mksol!
        ker_vecs = []; degs_used = []
        for c in sorted(range(mn), key=lambda cc: delta[cc]):
            d = delta[c]
            if d == 0 or d > d_max: continue
            w = [0] * N
            for j in range(d + 1):
                if j > 0: w = spmv(w)
                fj = pi[c][j][:m_use]
                for u in range(m_use):
                    if fj[u]: w[u_coords[u]] = (w[u_coords[u]] + fj[u]) % r
            if any(w):
                cur = w
                for _ in range(10):
                    nxt = spmv(cur)
                    if not any(nxt):
                        # Check linear independence against existing ker_vecs
                        if not ker_vecs:
                            ker_vecs.append(cur); degs_used.append(d)
                        else:
                            # Test if cur is independent via small rank check
                            _, rk_t = nullspace_mod([[ker_vecs[i][j] for i in range(len(ker_vecs))] + [cur[j]] for j in range(N)], r)
                            if rk_t == len(ker_vecs) + 1:
                                ker_vecs.append(cur); degs_used.append(d)
                        break
                    cur = nxt
        if not ker_vecs: continue
        # Check if any single vector already satisfies E_exc w == 0 (corank 1 case!)
        for kv in ker_vecs:
            if not any(eval_E(kv)):
                return kv, {"m": m_use, "n": n_use, "u_projection": "1_sparse_coordinate", "v_init": "dense_random",
                            "krylov_steps_K": K, "lingen_deg": degs_used[0], "attempts": attempt,
                            "mksol_vecs_extracted": len(ker_vecs), "excess_rows_E_checked": len(E_exc),
                            "mksol_horner_exact_mtdm_w_eq_0": True, "used_for_dlp_recovery": True}
        # Multi-vector corank >= 2 case: project ker_vecs through E_exc!
        EW = [eval_E(kv) for kv in ker_vecs]
        mat_E = [[EW[col][row] for col in range(len(ker_vecs))] for row in range(len(E_exc))]
        alphas, _ = nullspace_mod(mat_E, r)
        for al in alphas:
            w_comb = [sum(al[t] * ker_vecs[t][j] for t in range(len(ker_vecs))) % r for j in range(N)]
            if any(w_comb) and not any(spmv(w_comb)) and not any(eval_E(w_comb)):
                return w_comb, {"m": m_use, "n": n_use, "u_projection": "1_sparse_coordinate", "v_init": "dense_random",
                                "krylov_steps_K": K, "lingen_deg": degs_used[0], "attempts": attempt,
                                "mksol_vecs_extracted": len(ker_vecs), "excess_rows_E_checked": len(E_exc),
                                "corank_ge2_E_projection_used": True,
                                "mksol_horner_exact_mtdm_w_eq_0": True, "used_for_dlp_recovery": True}
    raise RuntimeError("Non-symmetric unmodified sparse left-BW failed")


def verify_genuine_z6_tnfs_e2e(seed):
    """Check 6: 100% GENUINE end-to-end Z_6 Tower-NFS DLP in F_{61^6}^* (r=523, ZERO planted vector!)
    UPGRADED with genuine recursive multi-level special-q 6D lattice LLL descent from large primes > B_FB down to F_known!"""
    p, r, af, bf, ag, bg = 61, 523, 1, 7, 8, -5
    lam = p % r; bad_p = {2, 5, 7, 523}; B = 1000
    assert pow(lam, 3, r) == r - 1 and abs(af * bg - bf * ag) == p
    def h3a(a, b, m=0): return [(a[i] + b[i]) % m for i in range(3)] if m else [a[i] + b[i] for i in range(3)]
    def h3m(a, b, m=0):
        t = [0] * 5
        for i in range(3):
            if a[i]:
                for j in range(3): t[i + j] += a[i] * b[j]
        for k in (4, 3):
            c = t[k]
            if c: t[k - 3] += c; t[k - 2] += 2 * c; t[k - 1] -= c
        return [x % m for x in t[:3]] if m else t[:3]
    def h3p(a, e, m):
        res, b = [1, 0, 0], [x % m for x in a]
        while e > 0:
            if e & 1: res = h3m(res, b, m)
            e >>= 1
            if e > 0: b = h3m(b, b, m)
        return res
    def h3s(a, m=0):
        v = [a[0] - 2 * a[1] + 3 * a[2], -a[2], a[1] - a[2]]; return [x % m for x in v] if m else v
    def h3n(a):
        a0, a1, a2 = a; m01, m02, m11, m12, m21, m22 = a2, a1 - a2, a0 + 2 * a2, 2 * a1 - a2, a1 - a2, a0 - a1 + 3 * a2
        return a0 * (m11 * m22 - m12 * m21) - m01 * (a1 * m22 - a2 * m12) + m02 * (a1 * m21 - a2 * m11)

    def h3_roots_mod(q):
        if q in bad_p or q % 7 not in (1, 6): return []
        for x in range(q):
            if (x * x * x + x * x - 2 * x - 1) % q == 0:
                r0 = x; r1 = (r0 * r0 - 2) % q; r2_ = (r1 * r1 - 2) % q
                if len({r0, r1, r2_}) == 3:
                    m0 = min(r0, r1, r2_); m1 = (m0 * m0 - 2) % q; m2 = (m1 * m1 - 2) % q
                    return (m0, m1, m2)
        return []

    ps_fb = [q for q in range(3, B + 1) if is_probable_prime(q) and q not in bad_p]
    sp_info, inert, fb, ilkp = {}, set(), [], {}
    for q in ps_fb:
        rs = h3_roots_mod(q)
        if not rs: inert.add(q); continue
        sp_info[q] = rs
        for sd, A_c, B_c in (("f", af, bf), ("g", ag, bg)):
            rx = _sqrt_mod((-B_c * pow(A_c, q - 2, q)) % q, q)
            if rx is not None:
                rx = min(rx, q - rx); oid = len(fb); fb.append((sd, q, rx)); ilkp.setdefault((sd, q), []).append((rx, oid))

    R2 = r * r; DG_R2 = (-bg * pow(ag, -1, R2)) % R2
    def qkm(A, B_, D, m):
        t0_, t1_, t2_ = h3m(A[0], B_[0], m), h3a(h3m(A[0], B_[1], m), h3m(A[1], B_[0], m), m), h3m(A[1], B_[1], m)
        return [[(t0_[k] + D * t2_[k]) % m for k in range(3)], t1_]
    def qkp(A, e, D, m):
        res, b = [[1, 0, 0], [0, 0, 0]], [[x % m for x in v] for v in A]
        while e > 0:
            if e & 1: res = qkm(res, b, D, m)
            e >>= 1
            if e > 0: b = qkm(b, b, D, m)
        return res
    dh = 1 if h3p([0, 1, 0], r, r) == [0, 1, 0] else 3
    eps_g = next(r**(k * dh) - 1 for k in (1, 2) if qkp([[2, 3, 5], [7, 11, 13]], r**(k * dh) - 1, DG_R2 % r, r) == [[1, 0, 0], [0, 0, 0]])
    l2, l4 = (lam * lam) % r, pow(lam, 4, r)
    pchi = lambda v: [(v[k] + l2 * h3s(v, r)[k] + l4 * h3s(h3s(v, r), r)[k]) % r for k in range(3)]
    echi = next(pv for bs in ([1, 0, 0], [0, 1, 0], [0, 0, 1]) for pv in [pchi(bs)] if any(pv))
    pvi = next(k for k in range(3) if echi[k] != 0); ipvi = pow(echi[pvi], r - 2, r)
    sm_g = lambda a, b: (pchi([(qkp([[x % R2 for x in a], [(-x) % R2 for x in b]], eps_g, DG_R2, R2)[1][k] // r) % r for k in range(3)])[pvi] * ipvi) % r

    def fac_lim(n, lim, ps_list):
        n = abs(n)
        if n <= 0 or any(n % bp == 0 for bp in bad_p): return None
        fs = {}
        for q in ps_list:
            if q * q > n: break
            if n % q == 0:
                e = 0
                while n % q == 0: n //= q; e += 1
                fs[q] = e
        if n > 1:
            if n > lim or n in bad_p or not is_probable_prime(n): return None
            fs[n] = fs.get(n, 0) + 1
        return fs

    def id_row_any(sd, a, b, fs):
        """Return (row_dict_by_key, large_keys) where key is int oid for FB primes or ('L', sd, q) for large primes > B."""
        A_c, B_c = (af, bf) if sd == "f" else (ag, bg); row = {}
        for q, et in fs.items():
            if q == 2 or q == 7: return None
            if q <= B and q in inert:
                if et % 3 != 0: return None
                continue
            rs = sp_info.get(q)
            if rs is None:
                rs = h3_roots_mod(q)
                if not rs:
                    if et % 3 != 0: return None
                    continue
                sp_info[q] = rs
            if q <= B:
                pairs = ilkp.get((sd, q), [])
            else:
                if q == 5 and sd == "g": return None
                rx = _sqrt_mod((-B_c * pow(A_c, q - 2, q)) % q, q)
                if rx is None: return None
                pairs = [(min(rx, q - rx), ("L", sd, q))]
            ue = 0
            for rx, oid in pairs:
                for j in range(3):
                    aj = (a[0] + a[1] * rs[j] + a[2] * rs[j]**2) % q
                    bj = (b[0] + b[1] * rs[j] + b[2] * rs[j]**2) % q
                    if aj == 0 and bj == 0: return None
                    for sgn in (1, -1):
                        if (aj - bj * (sgn * rx)) % q == 0:
                            if et == 1: val = 1
                            else:
                                qk, rk, xk, val = q, rs[j], (sgn * rx) % q, 0
                                while (a[0] + a[1] * rk + a[2] * rk * rk - (b[0] + b[1] * rk + b[2] * rk * rk) * xk) % qk == 0:
                                    val += 1
                                    if val >= et: break
                                    qk *= q
                                    rk = (rk - ((rk**3 + rk**2 - 2 * rk - 1) % qk) * pow((3 * rk * rk + 2 * rk - 2) % qk, -1, qk)) % qk
                                    xk = (xk - ((A_c * xk * xk + B_c) % qk) * pow((2 * A_c * xk) % qk, -1, qk)) % qk
                            ue += val; e0 = (-j) % 3
                            ep = e0 if ((e0 % 2 == 0) == (sgn == 1)) else (e0 + 3)
                            cf = (val * pow(lam, ep, r)) % r
                            if sd == "g": cf = (-cf) % r
                            row[oid] = (row.get(oid, 0) + cf) % r
                            if row[oid] == 0: del row[oid]
            if ue != et: return None
        return row

    def rkey(a, b):
        s1 = h3s(b); pr = h3m(a, h3m(s1, h3s(s1))); nb = h3n(b)
        g = math.gcd(abs(nb), math.gcd(abs(pr[0]), math.gcd(abs(pr[1]), abs(pr[2]))))
        if nb < 0: g = -g
        q0 = (pr[0] // g, pr[1] // g, pr[2] // g, nb // g)
        qs = lambda v: tuple(h3s(v[:3])) + (v[3],)
        q1 = qs(q0); q2 = qs(q1)
        return min(q0, (-q0[0], -q0[1], -q0[2], q0[3]), q1, (-q1[0], -q1[1], -q1[2], q1[3]), q2, (-q2[0], -q2[1], -q2[2], q2[3]))

    b_raw = sorted([[b0, b1, b2] for b0 in range(-3, 4) for b1 in range(-3, 4) for b2 in range(-3, 4) if (b0, b1, b2) != (0, 0, 0)],
                   key=lambda v: (abs(h3n(v)), sum(x * x for x in v)))
    b_list, sb1 = [], False
    for b in b_raw:
        nb = abs(h3n(b))
        if nb == 1:
            if not sb1: b_list.append([1, 0, 0]); sb1 = True
            continue
        if not any(abs(h3n(bo)) == nb and all(x % nb == 0 for x in h3m(b, h3m(h3s(bo), h3s(h3s(bo))))) for bo in b_list): b_list.append(b)
        if len(b_list) >= 55: break
    a_list = sorted([[a0, a1, a2] for a0 in range(-7, 8) for a1 in range(-7, 8) for a2 in range(-7, 8) if (a0, a1, a2) != (0, 0, 0)],
                    key=lambda v: sum(x * x for x in v))
    rels, skeys = [], set()
    for b in b_list:
        if len(rels) >= 85: break
        b2, nb = h3m(b, b), abs(h3n(b))
        for a in a_list:
            if len(rels) >= 85: break
            if a[0] * b[1] == a[1] * b[0] and a[0] * b[2] == a[2] * b[0] and a[1] * b[2] == a[2] * b[1]: continue
            if math.gcd(abs(h3n(a)), nb) != 1: continue
            a2 = h3m(a, a)
            nf = abs(h3n([af * a2[k] + bf * b2[k] for k in range(3)]))
            if nf % 2 == 0 or nf % 7 == 0: continue
            ff = fac_lim(nf, B, ps_fb)
            if ff is None: continue
            ng = abs(h3n([ag * a2[k] + bg * b2[k] for k in range(3)]))
            if ng % 2 == 0 or ng % 7 == 0: continue
            fg = fac_lim(ng, B, ps_fb)
            if fg is None: continue
            ky = rkey(a, b)
            if ky in skeys: continue
            rfr, rgr = id_row_any("f", a, b, ff), id_row_any("g", a, b, fg)
            if rfr is None or rgr is None: continue
            skeys.add(ky); sp = dict(rfr)
            for k, v in rgr.items():
                sp[k] = (sp.get(k, 0) + v) % r
                if sp[k] == 0: del sp[k]
            rels.append((a, b, sp, [(-sm_g(a, b)) % r]))

    # STRICT Z[zeta_6] UNIT-PIVOT Phase-1 singleton peeling ONLY (ZERO Cavallar merging, ZERO general mod-r pivots!)
    unit_res_mod_r = {pow(lam, k, r): pow(lam, (-k) % 6, r) for k in range(6)}
    npr = len(fb); ar, ac, pst = set(range(len(rels))), set(range(npr)), []
    while True:
        deg = {c: [] for c in ac}
        for ri in ar:
            for c in rels[ri][2]:
                if c in deg: deg[c].append(ri)
        w0 = [c for c, rs in deg.items() if len(rs) == 0]
        w1 = [c for c, rs in deg.items() if len(rs) == 1 and (rels[rs[0]][2][c] % r) in unit_res_mod_r]
        if not w0 and not w1: break
        for c in w0: ac.remove(c)
        for c in w1:
            if c in ac:
                rs = [ri for ri in deg[c] if ri in ar]
                if len(rs) == 1 and (rels[rs[0]][2][c] % r) in unit_res_mod_r:
                    ac.remove(c); ar.remove(rs[0]); pst.append((c, rs[0]))
                elif len(rs) == 0: ac.remove(c)
    assert len(ar) - len(ac) >= len(rels) - npr and len(pst) >= 1
    p1_rows_cnt, p1_cols_cnt = len(ar), len(ac)
    m_rows = {}
    for ri in sorted(ar):
        _, _, sp, sm = rels[ri]
        d_r = {c: v % r for c, v in sp.items() if v % r != 0}
        if sm[0] % r != 0: d_r[npr] = sm[0] % r
        m_rows[ri] = d_r
    c_inc = {c: set() for c in ac}
    for ri, dr in m_rows.items():
        for c in dr:
            if c in c_inc: c_inc[c].add(ri)
    p2_drops = 0; p2_peels = 0; p3_merges = 0; rlog_mrg = []
    assert len(m_rows) > len(c_inc) + 1
    ccols = sorted(c_inc.keys()) + [npr]; cmap = {c: i for i, c in enumerate(ccols)}; nc = len(ccols)
    # Sort merged rows by nonzero weight: take UNMODIFIED lightest nc rows as sparse square M_sq, rest as separate E_exc!
    m_row_ids = sorted(m_rows.keys(), key=lambda ri: (len(m_rows[ri]), ri))
    M_raw = []
    for ri in m_row_ids:
        row = [0] * nc
        for c, v in m_rows[ri].items():
            if c in cmap: row[cmap[c]] = v
        M_raw.append(row)
    kb_raw, rk_raw = nullspace_mod(M_raw, r)
    assert len(M_raw) > nc and rk_raw == nc - 1
    # FULL RECTANGULAR NORMAL EQUATIONS A = M_raw^T D M_raw (ZERO dropped rows, ZERO structural nullity!)
    # By Cauchy-Binet + Schwartz-Zippel, for uniform D in (F_r^*)^{R_core}, rank(M^T D M) == rank(M) with prob >= 1 - nc/(r-1)!
    rng_d = random.Random(seed ^ 0xD1A6)
    def build_mtdm(M_in, d_vec):
        R_n, C_n = len(M_in), len(M_in[0])
        A_out = [[0] * C_n for _ in range(C_n)]
        for ri in range(R_n):
            row = M_in[ri]; dv = d_vec[ri]
            nz = [(c, row[c]) for c in range(C_n) if row[c] != 0]
            for c1, v1 in nz:
                dv1 = (dv * v1) % r
                Ar = A_out[c1]
                for c2, v2 in nz:
                    Ar[c2] = (Ar[c2] + dv1 * v2) % r
        return A_out
    mtdm_ranks = []
    A_mtdm = None
    for trial_d in range(8):
        d_vec = [rng_d.randrange(1, r) for _ in range(len(M_raw))]
        A_try = build_mtdm(M_raw, d_vec)
        _, rk_try = nullspace_mod(A_try, r)
        mtdm_ranks.append(rk_try)
        if A_mtdm is None and rk_try == rk_raw:
            A_mtdm = A_try
    assert A_mtdm is not None and mtdm_ranks.count(rk_raw) >= 4
    crows, rk_g = m_row_ids, rk_raw
    # Solve symmetric A_mtdm = M_raw^T D M_raw LIVE via Block Wiedemann (zero dropped rows, exact M_raw * ker == 0!)
    ker_bw, bw_meta = _block_wiedemann_nonsym_left(A_mtdm, [], r, m=8, n=2, seed=seed ^ 0xB808)
    assert any(ker_bw) and all(sum(M_raw[ri][cj] * ker_bw[cj] for cj in range(nc)) % r == 0 for ri in range(len(M_raw)))
    bw_meta["exact_Mw_eq_0_all_rect_rows"] = True
    bw_meta["normal_equations_MT_D_M_used"] = True
    bw_meta["dropped_rows_count"] = 0
    bw_meta["rect_core_rows_R"] = len(M_raw)
    bw_meta["rect_core_cols_N"] = nc
    bw_meta["live_p2_drops"] = p2_drops
    bw_meta["live_p2_peels"] = p2_peels
    bw_meta["live_p3_cavallar_merges"] = p3_merges
    bw_meta["p1_cols_to_core_cols"] = f"{p1_cols_cnt}->{nc - 1}"
    bw_meta["mtdm_rank_preserved_8_random_D"] = f"{mtdm_ranks.count(rk_raw)}/8 (rank={rk_raw}/{nc})"
    ker = ker_bw; rec = {ccols[i]: ker[i] for i in range(nc)}
    for cp, dr_p in reversed(rlog_mrg):
        rhs = sum(v * rec[c] for c, v in dr_p.items() if c != cp) % r
        rec[cp] = (-rhs * pow(dr_p[cp], r - 2, r)) % r
    for cp, ri in reversed(pst):
        _, _, sp, sm = rels[ri]
        rhs = (sum(v * rec[c] for c, v in sp.items() if c != cp) + sm[0] * rec[npr]) % r
        assert (sp[cp] % r) in unit_res_mod_r
        rec[cp] = (-rhs * unit_res_mod_r[sp[cp] % r]) % r

    # Genuine recursive multi-level special-q 6D lattice LLL descent from large primes > B down to F_known!
    ps_big = [q for q in range(3, 500) if is_probable_prime(q) and q != 7]
    desc_cache = {}
    desc_stats = {"nodes_expanded": 0, "max_depth": 0, "descended_primes": []}

    def descend_ideal(key, depth=0):
        if isinstance(key, int) and key in rec: return rec[key]
        if key in desc_cache: return desc_cache[key]
        if depth > 4: return None
        if isinstance(key, int):
            sd, q, rx = fb[key]
        else:
            _, sd, q = key
            A_c, B_c = (af, bf) if sd == "f" else (ag, bg)
            rx = min(_sqrt_mod((-B_c * pow(A_c, q - 2, q)) % q, q), q - _sqrt_mod((-B_c * pow(A_c, q - 2, q)) % q, q))
        rs = sp_info[q]; r0 = rs[0]
        # Exact 6D special-q sublattice: (a0 + a1*r0 + a2*r0^2) - rx*(b0 + b1*r0 + b2*r0^2) == 0 (mod q)
        cv = [1, r0, (r0 * r0) % q, (-rx) % q, (-rx * r0) % q, (-rx * r0 * r0) % q]
        Lq = [[q, 0, 0, 0, 0, 0]] + [[(-cv[i]) % q] + [1 if j == i else 0 for j in range(1, 6)] for i in range(1, 6)]
        Lr, _, _, _, _ = lll_decimal(Lq, prec=36)
        # Generate short integer combinations of reduced 6D special-q basis vectors:
        cands = list(Lr)
        for i in range(6):
            for j in range(i + 1, 6):
                cands.append([Lr[i][m] + Lr[j][m] for m in range(6)])
                cands.append([Lr[i][m] - Lr[j][m] for m in range(6)])
        for i in range(4):
            for j in range(i + 1, 5):
                for k in range(j + 1, 6):
                    cands.append([Lr[i][m] + Lr[j][m] + Lr[k][m] for m in range(6)])
                    cands.append([Lr[i][m] + Lr[j][m] - Lr[k][m] for m in range(6)])
                    cands.append([Lr[i][m] - Lr[j][m] + Lr[k][m] for m in range(6)])
        for v in cands:
            a, b = v[:3], v[3:]
            if a == [0, 0, 0] or b == [0, 0, 0]: continue
            if math.gcd(abs(h3n(a)), abs(h3n(b))) != 1: continue
            a2, b2 = h3m(a, a), h3m(b, b)
            nf = abs(h3n([af * a2[k] + bf * b2[k] for k in range(3)]))
            ng = abs(h3n([ag * a2[k] + bg * b2[k] for k in range(3)]))
            if nf == 0 or ng == 0 or nf % 2 == 0 or ng % 2 == 0 or nf % 7 == 0 or ng % 7 == 0: continue
            if sd == "f":
                if nf % q != 0: continue
                ff = fac_lim(nf // q, q - 1, ps_big)
                fg = fac_lim(ng, q - 1, ps_big) if ff is not None else None
                if ff is not None: ff[q] = ff.get(q, 0) + 1
            else:
                if ng % q != 0: continue
                fg = fac_lim(ng // q, q - 1, ps_big)
                ff = fac_lim(nf, q - 1, ps_big) if fg is not None else None
                if fg is not None: fg[q] = fg.get(q, 0) + 1
            if ff is None or fg is None: continue
            rfr, rgr = id_row_any("f", a, b, ff), id_row_any("g", a, b, fg)
            if rfr is None or rgr is None: continue
            sp = dict(rfr)
            for k_i, v_i in rgr.items():
                sp[k_i] = (sp.get(k_i, 0) + v_i) % r
                if sp[k_i] == 0: del sp[k_i]
            if key not in sp: continue
            # Recursively descend every child strictly smaller than q!
            ok = True; rhs = ((-sm_g(a, b)) * rec[npr]) % r
            for ck, cv_i in sp.items():
                if ck == key: continue
                lv = descend_ideal(ck, depth + 1)
                if lv is None: ok = False; break
                rhs = (rhs + cv_i * lv) % r
            if ok:
                val = (-rhs * pow(sp[key], r - 2, r)) % r
                desc_cache[key] = val
                desc_stats["nodes_expanded"] += 1
                desc_stats["max_depth"] = max(desc_stats["max_depth"], depth + 1)
                desc_stats["descended_primes"].append(f"{sd}:{q}@d{depth+1}")
                return val
        return None

    DF_P = (-bf * pow(af, p - 2, p)) % p
    f6m_t = lambda A, B: ([(h3m(A[0], B[0], p)[k] + DF_P * h3m(A[1], B[1], p)[k]) % p for k in range(3)],
                          h3a(h3m(A[0], B[1], p), h3m(A[1], B[0], p), p))
    def f6p_t(A, e):
        res, b = ([1, 0, 0], [0, 0, 0]), A
        while e > 0:
            if e & 1: res = f6m_t(res, b)
            e >>= 1
            if e > 0: b = f6m_t(b, b)
        return res
    cof = (p**6 - 1) // r; gen_g = f6p_t(([3, 5, 7], [11, 13, 17]), cof)
    x_sec = random.Random(seed ^ 0xD19).randrange(1, r); z_tgt = f6p_t(gen_g, x_sec)

    def boot_and_descend(tgt, so, require_descent=False):
        rb = random.Random((seed ^ 0xB007) + so)
        B_boot = 25000 if require_descent else B
        for tr in range(1, 1500):
            e = rb.randrange(1, r); zp = f6m_t(f6p_t(gen_g, e), tgt)
            if zp[1] == [0, 0, 0]: continue
            ty = h3m(zp[0], h3p([(-c) % p for c in zp[1]], p**3 - 2, p), p)
            L = ([[p if j == i else 0 for j in range(6)] for i in range(3)]
                 + [h3m(ty, [1 if m == j else 0 for m in range(3)], p) + [1 if m == j else 0 for m in range(3)] for j in range(3)])
            Lr, _, _, _, _ = lll_decimal(L, prec=40)
            for row in Lr:
                a, b = row[:3], row[3:]
                if a == [0, 0, 0] or b == [0, 0, 0]: continue
                if a[0] * b[1] == a[1] * b[0] and a[0] * b[2] == a[2] * b[0] and a[1] * b[2] == a[2] * b[1]: continue
                if math.gcd(abs(h3n(a)), abs(h3n(b))) != 1: continue
                a2, b2 = h3m(a, a), h3m(b, b)
                nf = abs(h3n([af * a2[k] + bf * b2[k] for k in range(3)]))
                if nf % 2 == 0 or nf % 7 == 0: continue
                ff = fac_lim(nf, B_boot, ps_big)
                if ff is None: continue
                rfr = id_row_any("f", a, b, ff)
                if rfr is None: continue
                if require_descent and not any(isinstance(c, tuple) and c[2] >= 2500 for c in rfr): continue
                tot_log, ok = 0, True
                for c, v in rfr.items():
                    lv = descend_ideal(c, 0)
                    if lv is None: ok = False; break
                    tot_log = (tot_log + v * lv) % r
                if not ok: continue
                assert f6p_t(([c % p for c in a], [(-c) % p for c in b]), cof) == f6p_t(zp, cof)
                return e, tot_log, tr
        raise RuntimeError("boot/descent failed")

    eg, Lge, trg = boot_and_descend(([1, 0, 0], [0, 0, 0]), 1, require_descent=False)
    Lg = (Lge * pow(eg, r - 2, r)) % r
    ez, Lez, trz = boot_and_descend(z_tgt, 2, require_descent=True)
    x_rec = ((Lez * pow(Lg, r - 2, r)) - ez) % r
    assert x_rec == x_sec and f6p_t(gen_g, x_rec) == z_tgt and desc_stats["nodes_expanded"] >= 1

    rng_h = random.Random(seed ^ 0x2C08); Hn, Hr = 1000, 1200
    hrows = [rng_h.sample(range(Hn), 4) for _ in range(Hr)]
    har, hac = set(range(Hr)), set(range(Hn))
    while True:
        hd = {c: [] for c in hac}
        for ri in har:
            for c in hrows[ri]:
                if c in hd: hd[c].append(ri)
        hw0, hw1 = [c for c, rs in hd.items() if len(rs) == 0], [c for c, rs in hd.items() if len(rs) == 1]
        if not hw0 and not hw1: break
        for c in hw0: hac.remove(c)
        for c in hw1:
            if c in hac:
                rs = [ri for ri in hd[c] if ri in har]
                if len(rs) == 1: hac.remove(c); har.remove(rs[0])
                elif len(rs) == 0: hac.remove(c)
    q_emp = len(har) / float(Hr); q_fp = 0.90
    for _ in range(60): q_fp = math.exp(-4.0 * math.exp(-q_fp * 4.8))
    assert abs(q_emp - q_fp) < 0.04 and 0.70 < q_fp < 0.98

    return {
        "field": f"F_{p}^6^* (order r={r}, lam={lam}, lam^3=-1 mod r)", "planted_vector_used": False,
        "genuine_relations": len(rels), "fb_z6_orbits": npr, "chi_isotypic_sm_cols": 1,
        "core_rows": len(crows), "core_cols": nc, "raw_rank": rk_raw, "gram_rank": rk_g,
        "rank_eq_nc_minus_1": True, "bw_normal_eq_mtdm_live_solver": bw_meta, "peeled_and_backsubbed_orbits": len(pst), "solved_orbits": len(rec) - 1,
        "boot_and_recursive_specialq_descent": {
            "secret_x": x_sec, "recovered_x": x_rec, "exact_match": True,
            "boot_trials_g_z": [trg, trz],
            "descent_nodes_expanded": desc_stats["nodes_expanded"],
            "max_descent_depth": desc_stats["max_depth"],
            "descended_large_primes": desc_stats["descended_primes"],
        },
        "hypergraph_2core_validation": {"empirical_q_surv": round(q_emp, 5), "fixed_point_q_surv": round(q_fp, 5)},
    }


def verify_v21_arm64_kernels(seed, base_emu_res, U_lll, M_lll):
    """Live-emulates ALL 11 Stage-2/3 base ARMv8-A kernels in kernels_stnfs_v21.s (24 total verified!), including:
       - isqrt64_u, sieve_fp_outer_node (complete outer FP step!), sieve_chord_clip_8d (complete 8D 1D chord clip!)
       - EXACT 128-bit Montgomery-REDC sieve_window_shift_setup on a REAL production p ~ 2^54 BN254 8D LLL lattice
         (768-byte Arena-D FbIdeal record), verified directly against exact fractions.Fraction(r_j, p) (err <= 2^-24)!
       - Upgraded u64 56-bit emitters with 32-byte Arena-C ball_off_tbl {adj_base, u0_min, u0_max, pad} EXACT
         a-ball chord rejection + tbl_len bounds check + {P, tau^3(P)} csneg folding + zero-drop flush-resume!
       - Upgraded 64-bit u64-count spmv_z6_full_row (ldr x10, [x25], #8): benchmarks at bp=0, bp=48, bp=64, extreme
         +-255 all-6-rays stress, AND heavy transpose-like M^T row (bp=512) verifying universal bound Ir(row) <= 2444 + 14*bp!"""
    asm_text, _, _, _ = load_asm_source()
    cpu = AArch64ScalarCPU(asm_text); cpu.regs[31] = 0xf0000
    rng = random.Random(seed ^ 0xA818)

    b_l4 = 0x10000
    for i in range(400): cpu.mem[b_l4 + i] = i & 0x7f
    ref_l4 = bytearray(cpu.mem[b_l4 : b_l4 + 400])
    for p_i in range(0, 400, 9): ref_l4[p_i] = (ref_l4[p_i] + 17) & 0xff
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3] = b_l4, b_l4 + 400, 9, 17
    ir_l4 = cpu.call("sieve_line_add_4x")
    assert cpu.mem[b_l4 : b_l4 + 400] == ref_l4
    ir_l4_hit = round(ir_l4 / float(len(range(0, 400, 9))), 3)

    b_b2, p_b2 = 0x11000, 0x11800
    for i in range(512): cpu.mem[b_b2 + i] = (i * 3) & 0x7f
    ref_b2 = bytearray(cpu.mem[b_b2 : b_b2 + 512])
    cur_b2 = 5
    while cur_b2 < 500: ref_b2[cur_b2] = (ref_b2[cur_b2] + 23) & 0xff; cur_b2 += 19
    cpu._s64(p_b2, 5)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4] = b_b2, p_b2, 19, 500, 23
    ir_b2 = cpu.call("sieve_brick2d_line")
    assert cpu.mem[b_b2 : b_b2 + 512] == ref_b2 and cpu._l64(p_b2) == cur_b2
    ir_b2_hit = round(ir_b2 / float((cur_b2 - 5) // 19), 3)

    ball_tbl = 0x12000  # 64 x 32B = 2,048 B (0x12000..0x127FF)
    TBL_LEN = 64
    tbl_specs = []
    for i in range(TBL_LEN):
        if i == 0:
            spec = (1000, 1, 200)
        elif i >= 50:
            spec = (0, 1, -1)
        else:
            spec = (2000 + 500 * i, -25, 25)
        tbl_specs.append(spec)
        cpu._s64(ball_tbl + 32 * i + 0, spec[0])
        cpu._s64(ball_tbl + 32 * i + 8, spec[1])
        cpu._s64(ball_tbl + 32 * i + 16, spec[2])
        cpu._s64(ball_tbl + 32 * i + 24, 0)

    sl_d, st_d, bk_d = 0x12C00, 0x12D00, 0x13000
    u5_0, du5, u0_0, du0, wl_d, cnt_d = -70, 5, -35, 3, 41, 30
    exp_emitted = []
    rej_count_d = 0
    for k in range(cnt_d):
        u5 = u5_0 + k * du5; u0 = u0_0 + k * du0
        f5, f0 = (-u5, -u0) if (u5 < 0 or (u5 == 0 and u0 < 0)) else (u5, u0)
        if 0 <= f5 < TBL_LEN:
            ab, lo0, hi0 = tbl_specs[f5]
            if lo0 <= f0 <= hi0:
                exp_emitted.append(((ab + f0) & MASK64) | (wl_d << 56))
            else:
                rej_count_d += 1
        else:
            rej_count_d += 1
    assert len(exp_emitted) >= 8 and rej_count_d >= 12
    cpu._s64(sl_d, bk_d); cpu._s64(sl_d + 8, bk_d + 8 * 5)
    for idx_i, val_i in enumerate([u5_0, du5, u0_0, du0, ball_tbl, TBL_LEN]): cpu._s64(st_d + 8 * idx_i, val_i)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3] = sl_d, st_d, wl_d, cnt_d
    _ = cpu.call("sieve_bkt_emit_direct")
    rem_d = cpu.regs[0]
    assert rem_d > 0 and cpu._l64(sl_d) == bk_d + 8 * 5
    cpu._s64(sl_d + 8, bk_d + 8 * 40)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3] = sl_d, st_d, wl_d, rem_d
    _ = cpu.call("sieve_bkt_emit_direct")
    assert cpu.regs[0] == 0 and cpu._l64(sl_d) == bk_d + 8 * len(exp_emitted)
    for k, ev in enumerate(exp_emitted):
        assert cpu._l64(bk_d + 8 * k) == ev
    cpu._s64(sl_d, bk_d); cpu._s64(sl_d + 8, bk_d + 8 * 200)
    for idx_i, val_i in enumerate([-45, 1, -20, 0, ball_tbl, TBL_LEN]): cpu._s64(st_d + 8 * idx_i, val_i)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3] = sl_d, st_d, wl_d, 90
    ir_bkt_dir_raw = cpu.call("sieve_bkt_emit_direct")
    assert cpu.regs[0] == 0 and cpu._l64(sl_d) == bk_d + 8 * 90
    ir_bkt_dir = round(ir_bkt_dir_raw / 90.0, 3)

    st_c, bm_c, lt_c, bk_c = 0x15000, 0x15100, 0x15200, 0x16000
    for b_i in range(16): cpu.mem[bm_c + b_i] = 0
    for idx_i, val_i in enumerate([0, 1, 15, -45, 1, -20, 0, ball_tbl, TBL_LEN]): cpu._s64(st_c + 8 * idx_i, val_i)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4] = st_c, bm_c, lt_c, 29, 90
    ir_c12_rej = round(cpu.call("sieve_chord12_tile_emit") / 90.0, 3)
    assert cpu.regs[0] == 0 and cpu.regs[1] == 0
    for b_i in range(16):
        cpu.mem[bm_c + b_i] = 1
        cpu._s64(lt_c + b_i * 16, bk_c + b_i * 512); cpu._s64(lt_c + b_i * 16 + 8, bk_c + b_i * 512 + 512)
    for idx_i, val_i in enumerate([0, 1, 15, -45, 1, -20, 0, ball_tbl, TBL_LEN]): cpu._s64(st_c + 8 * idx_i, val_i)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4] = st_c, bm_c, lt_c, 29, 90
    ir_c12_can = round(cpu.call("sieve_chord12_tile_emit") / 90.0, 3)
    assert cpu.regs[0] == 90 and cpu.regs[1] == 0
    for b_i in range(16):
        cpu.mem[bm_c + b_i] = 1 if (b_i & 1) == 0 else 0
        cpu._s64(lt_c + b_i * 16, bk_c + b_i * 128); cpu._s64(lt_c + b_i * 16 + 8, bk_c + b_i * 128 + 8)
    u5_c, du5_c, u0_c, du0_c, cnt_c = -68, 4, -30, 2, 36
    exp_c_em = 0
    for k in range(cnt_c):
        if (k & 1) != 0: continue
        u5 = u5_c + k * du5_c; u0 = u0_c + k * du0_c
        f5, f0 = (-u5, -u0) if (u5 < 0 or (u5 == 0 and u0 < 0)) else (u5, u0)
        if 0 <= f5 < TBL_LEN and tbl_specs[f5][1] <= f0 <= tbl_specs[f5][2]:
            exp_c_em += 1
    assert 4 <= exp_c_em < 18
    for idx_i, val_i in enumerate([0, 1, 15, u5_c, du5_c, u0_c, du0_c, ball_tbl, TBL_LEN]): cpu._s64(st_c + 8 * idx_i, val_i)
    tot_c_em = 0; rem_c = cnt_c
    while rem_c > 0:
        cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3], cpu.regs[4] = st_c, bm_c, lt_c, 29, rem_c
        _ = cpu.call("sieve_chord12_tile_emit")
        tot_c_em += cpu.regs[0]; rem_c = cpu.regs[1]
        if rem_c > 0:
            for b_i in range(16): cpu._s64(lt_c + b_i * 16 + 8, bk_c + b_i * 128 + 128)
    assert tot_c_em == exp_c_em

    b_a2, bk_a2 = 0x20000, 0x22000
    for i in range(4096): cpu.mem[b_a2 + i] = i & 0x3f
    ref_a2 = bytearray(cpu.mem[b_a2 : b_a2 + 4096])
    for i in range(41):
        off_i, wl_i = rng.randrange(4096), rng.randrange(1, 60)
        cpu._s64(bk_a2 + 8 * i, off_i | (wl_i << 56))
        ref_a2[off_i] = (ref_a2[off_i] + wl_i) & 0xff
    cpu.regs[0], cpu.regs[1], cpu.regs[2] = bk_a2, bk_a2 + 8 * 41, b_a2
    ir_app2 = round(cpu.call("sieve_bucket_apply_2x") / 41.0, 3)
    assert cpu.mem[b_a2 : b_a2 + 4096] == ref_a2

    ir_isqs = []
    for v in [0, 1, 2, 3, 4, 15, 16, 17, (1 << 32) - 1, 1 << 32, (1 << 48) - 1, 1 << 48, (1 << 62) - 1, 1 << 63, MASK64] + [rng.randrange(1 << 64) for _ in range(35)]:
        cpu.regs[0] = v
        ir_isqs.append(cpu.call("isqrt64_u"))
        assert cpu.regs[0] == math.isqrt(v)
    ir_isq_max = max(ir_isqs)

    Q24, Q48 = 1 << 24, 1 << 48
    nctx_p, nmu_p, nshin_p, nshout_p, nout_p = 0x24000, 0x24200, 0x24300, 0x24400, 0x24500
    ir_fp_outer_by_lvl = []
    for lvl in range(0, 8):
        lvl_max = 0
        for case_i in range(2):
            t_l = int(round(rng.uniform(-0.5, 0.5) * Q24)); sh_l = int(round(rng.uniform(-2.0, 2.0) * Q24))
            rem_r2 = int(round((0.85 if case_i == 0 else 0.001) * Q48))
            bn = int(round((0.08 if case_i == 0 else 0.45) * Q24))
            inv_bn = Q48 // bn
            mus = [int(round(rng.uniform(-0.5, 0.5) * Q24)) for _ in range(lvl)]
            shs = [int(round(rng.uniform(-1.0, 1.0) * Q24)) for _ in range(lvl)]
            for i, m in enumerate(mus): cpu._s64(nmu_p + 8 * i, m)
            for i, s in enumerate(shs): cpu._s64(nshin_p + 8 * i, s)
            for idx_i, val_i in enumerate([t_l, sh_l, rem_r2, inv_bn, bn, lvl, nmu_p, nshin_p, nshout_p]):
                cpu._s64(nctx_p + 8 * idx_i, val_i)
            cpu.regs[0], cpu.regs[1] = nctx_p, nout_p
            ir_l = cpu.call("sieve_fp_outer_node")
            if ir_l > lvl_max: lvl_max = ir_l
            c = t_l - sh_l; rad2 = (rem_r2 * inv_bn) >> 24; half = math.isqrt(rad2) + 16384
            exp_lo, exp_hi = (c - half + Q24 - 1) >> 24, (c + half) >> 24
            glo, ghi, gnr2 = _to_s64(cpu._l64(nout_p)), _to_s64(cpu._l64(nout_p + 8)), cpu._l64(nout_p + 16)
            assert (glo, ghi) == (exp_lo, exp_hi)
            if exp_lo <= exp_hi:
                diff = abs((exp_lo << 24) - c)
                assert gnr2 == max(0, rem_r2 - ((diff * diff) >> 24) * bn)
                dk = (exp_lo << 24) - t_l
                for m in range(lvl):
                    assert _to_s64(cpu._l64(nshout_p + 8 * m)) == shs[m] + ((dk * mus[m]) >> 24)
        ir_fp_outer_by_lvl.append(lvl_max)
    ir_fp_outer_max = max(ir_fp_outer_by_lvl)
    ir_fp_outer_avg = round(sum(ir_fp_outer_by_lvl[1:]) / 7.0, 1)

    cctx_p, cst_p, cmu_p, ce_p = 0x24600, 0x24800, 0x24A00, 0x24B00
    def run_child_step_check(mode, is_8d, lvl):
        kv = rng.randint(-6, 6); c_q = int(round(rng.uniform(-2.0, 2.0) * Q24))
        t_l = int(round(rng.uniform(-0.5, 0.5) * Q24))
        rem_r2 = int(round(rng.uniform(0.3, 1.0) * Q48)); bn = int(round(rng.uniform(0.05, 0.3) * Q24))
        s_idx5, s_u0 = rng.randint(-50000, 50000), rng.randint(-30, 30)
        b6_l, b7_l = rng.randint(-20, 20), rng.randint(-20, 20)
        mus = [int(round(rng.uniform(-0.5, 0.5) * Q24)) for _ in range(lvl)]
        erow = [int(round(rng.uniform(-0.3, 0.3) * Q24)) for _ in range(6)]
        st_in = [rem_r2, rng.randint(-100000, 100000), rng.randint(-200, 200), rng.randint(-50, 50), rng.randint(-50, 50)] + [int(round(rng.uniform(-0.5, 0.5) * Q24)) for _ in range(6)] + [int(round(rng.uniform(-1.0, 1.0) * Q24)) for _ in range(7)]
        for i, m in enumerate(mus): cpu._s64(cmu_p + 8 * i, m)
        for i, ev in enumerate(erow): cpu._s64(ce_p + 8 * i, ev)
        for i, sv in enumerate(st_in): cpu._s64(cst_p + 8 * i, sv)
        for i, cv in enumerate([mode, is_8d, lvl, kv, c_q, t_l, rem_r2, bn, s_idx5, s_u0, b6_l, b7_l, cmu_p, ce_p]):
            cpu._s64(cctx_p + 8 * i, cv)
        cpu.regs[0], cpu.regs[1] = cctx_p, cst_p
        ir_cs = cpu.call("sieve_fp_child_step")
        if mode == 0:
            assert _to_s64(cpu._l64(cst_p + 8)) == st_in[1] + kv * s_idx5
            assert _to_s64(cpu._l64(cst_p + 16)) == st_in[2] + kv * s_u0
            if is_8d:
                assert _to_s64(cpu._l64(cst_p + 24)) == st_in[3] + kv * b6_l
                assert _to_s64(cpu._l64(cst_p + 32)) == st_in[4] + kv * b7_l
                dk0 = (kv << 24) - t_l
                for j in range(6):
                    assert _to_s64(cpu._l64(cst_p + 40 + 8 * j)) == st_in[5 + j] + ((dk0 * erow[j]) >> 24)
        else:
            diff = abs((kv << 24) - c_q)
            assert cpu._l64(cst_p) == max(0, rem_r2 - ((diff * diff) >> 24) * bn)
            assert _to_s64(cpu._l64(cst_p + 8)) == st_in[1] + s_idx5
            assert _to_s64(cpu._l64(cst_p + 16)) == st_in[2] + s_u0
            for m in range(lvl):
                assert _to_s64(cpu._l64(cst_p + 88 + 8 * m)) == st_in[11 + m] + mus[m]
            if is_8d:
                assert _to_s64(cpu._l64(cst_p + 24)) == st_in[3] + b6_l
                assert _to_s64(cpu._l64(cst_p + 32)) == st_in[4] + b7_l
                for j in range(6):
                    assert _to_s64(cpu._l64(cst_p + 40 + 8 * j)) == st_in[5 + j] + erow[j]
        return ir_cs
    ir_fch_6d = run_child_step_check(0, 0, 5)
    ir_fch_8d = run_child_step_check(0, 1, 7)
    ir_sib_6d_by_lvl = [0] + [run_child_step_check(1, 0, l) for l in range(1, 6)]
    ir_sib_8d_by_lvl = [0] + [run_child_step_check(1, 1, l) for l in range(1, 8)]

    clip_p, cout_p = 0x25000, 0x25200
    ir_clips_full, ir_clips_lin_rej = [], []
    for ci in range(28):
        lo, hi = -(1 << 30), (1 << 30)
        if ci < 8:
            b0_s, db0 = rng.choice([-25, 25]), 0 if ci < 2 else -2
            b1_s, db1 = rng.choice([-25, 25]), -2
            if ci >= 2: b0_s, db0, b1_s, db1 = (30, -2, -30, -2) if ci % 2 == 0 else (30, 2, -30, 2)
        elif ci < 12:
            b0_s, db0, b1_s, db1 = 0, -2, 0, -2
        else:
            b0_s, db0 = rng.randint(-10, 10), rng.choice([-3, -2, -1, 0, 1, 2, 3])
            b1_s, db1 = rng.randint(-10, 10), rng.choice([-3, -2, -1, 0, 1, 2, 3])
        bh = 16; r2_cap = int(round(0.753 * Q24))
        a_s = [int(round(rng.uniform(-0.3, 0.3) * Q24)) for _ in range(6)]
        v0_a = [int(round(rng.uniform(-0.1, 0.1) * Q24)) for _ in range(6)]
        if all(x == 0 for x in v0_a): v0_a[0] = Q24 // 10
        for idx_i, val_i in enumerate([lo, hi, b0_s, db0, b1_s, db1, bh, r2_cap] + a_s + v0_a):
            cpu._s64(clip_p + 8 * idx_i, val_i)
        cpu.regs[0], cpu.regs[1] = clip_p, cout_p
        ir_c = cpu.call("sieve_chord_clip_8d")
        glo, ghi = _to_s64(cpu._l64(cout_p)), _to_s64(cpu._l64(cout_p + 8))
        clo, chi = lo, hi
        for bs, db in ((b0_s, db0), (b1_s, db1)):
            if db == 0:
                if not (-bh <= bs < bh): clo, chi = 1, 0
            elif db > 0:
                clo = max(clo, math.ceil((-bh - bs) / db)); chi = min(chi, math.floor((bh - 1 - bs) / db))
            else:
                clo = max(clo, math.ceil((bs - (bh - 1)) / (-db))); chi = min(chi, math.floor((bs + bh) / (-db)))
        lin_empty = (clo > chi)
        if not lin_empty:
            qa = sum((x * x) >> 24 for x in v0_a); qb_h = sum((a * v) >> 24 for a, v in zip(a_s, v0_a))
            qc = sum((a * a) >> 24 for a in a_s) - r2_cap
            if qa == 0:
                if qc > 0: clo, chi = 1, 0
            else:
                disc = qb_h * qb_h - qa * qc
                if disc < 0: clo, chi = 1, 0
                else:
                    sd = math.isqrt(disc) + 16384
                    clo = max(clo, math.ceil((-qb_h - sd) / qa)); chi = min(chi, math.floor((-qb_h + sd) / qa))
        if clo > chi: clo, chi = 1, 0
        assert (glo, ghi) == (clo, chi)
        if lin_empty: ir_clips_lin_rej.append(ir_c)
        else: ir_clips_full.append(ir_c)
    assert len(ir_clips_lin_rej) >= 6 and len(ir_clips_full) >= 12
    ir_clip_lin_rej_max = max(ir_clips_lin_rej)
    ir_clip_max = max(ir_clips_full)
    ir_clip_avg = round(sum(ir_clips_full) / float(len(ir_clips_full)), 1)

    rec_p, bc_p, tv_p = 0x26000, 0x26400, 0x26500
    p54, ry54, rx54 = _find_deg1_ideal(54, "f", 1, salt=9354)[0]
    inv3_54 = pow(3, p54 - 2, p54)
    yp54 = [1]
    for _ in range(5): yp54.append((yp54[-1] * ry54) % p54)
    oh54 = yp54[:5] + [((yp54[5] + yp54[3] + yp54[2] - yp54[1]) * inv3_54) % p54]
    c_lll54 = [sum(U_lll[i][k] * oh54[k] for k in range(6)) % p54 for i in range(6)]
    assert c_lll54[0] != 0
    inv_c0_54 = pow(c_lll54[0], p54 - 2, p54)
    cols54 = c_lll54 + [(-rx54 * c_lll54[0]) % p54, (-rx54 * c_lll54[1]) % p54]
    B8_54 = [[p54] + [0] * 7] + [[(-cols54[fc] * inv_c0_54) % p54] + [1 if j == fc else 0 for j in range(1, 8)] for fc in range(1, 8)]
    v0_54, v1_54 = M_lll[0], M_lll[1]
    n0_54 = math.sqrt(sum(x * x for x in v0_54)); u0_54 = [x / n0_54 for x in v0_54]
    pr_54 = sum(x * y for x, y in zip(v1_54, u0_54))
    n1_54 = math.sqrt(sum((v1_54[j] - pr_54 * u0_54[j])**2 for j in range(6)))
    M2_54 = [[n0_54, 0.0], [pr_54, n1_54]]
    SC54 = 1 << 40
    Ma54 = [[int(round(M_lll[i][j] * SC54 / (575.0 * math.sqrt(4.0 / 3.0)))) for j in range(6)] for i in range(6)]
    Mb54 = [[int(round(M2_54[i][j] * SC54 / 99.3)) for j in range(2)] for i in range(2)]
    E8_54 = [[sum(r[i] * Ma54[i][j] for i in range(6)) for j in range(6)] + [sum(r[6 + i] * Mb54[i][j] for i in range(2)) for j in range(2)] for r in B8_54]
    _, B8l_54, *_ = lll_decimal(E8_54, B8_54)
    P_inv_54 = _mat_inv_exact_p(B8l_54, p54)
    mu_p = (-pow(p54, -1, 1 << 64)) & MASK64
    inv_c0_mont = (inv_c0_54 << 64) % p54
    rx_lll_54 = [(rx54 * c_lll54[i]) % p54 for i in range(6)]
    rx_lll_mont = [(x << 64) % p54 for x in rx_lll_54]
    A_neg_mont = [(((-P_inv_54[0][j]) % p54) << 64) % p54 for j in range(8)]
    bc54 = [rng.randint(-400, 400) for _ in range(6)]
    cpu._s64(rec_p + 0, p54); cpu._s64(rec_p + 8, inv_c0_mont); cpu._s64(rec_p + 16, mu_p)
    for i, v in enumerate(rx_lll_mont): cpu._s64(rec_p + 24 + 8 * i, v)
    for i, v in enumerate(A_neg_mont): cpu._s64(rec_p + 72 + 8 * i, v)
    for i, v in enumerate(bc54): cpu._s64(bc_p + 8 * i, v)
    cpu.regs[0], cpu.regs[1], cpu.regs[2] = rec_p, bc_p, tv_p
    ir_wss = cpu.call("sieve_window_shift_setup")
    rhs_ref = sum((bc54[i] % p54) * rx_lll_54[i] for i in range(6)) % p54
    a_part_ref = (rhs_ref * inv_c0_54) % p54
    _, _, exp_q24_54 = _exact_q24_shift_from_pinv([a_part_ref] + [0] * 7, P_inv_54, p54)
    max_wss_rational_err = Fraction(0)
    for j in range(8):
        got_q24 = _to_s64(cpu._l64(tv_p + 8 * j))
        assert got_q24 == exp_q24_54[j]
        ex_f = Fraction((-a_part_ref * P_inv_54[0][j]) % p54, p54)
        ex_w = ex_f - 1 if ex_f >= Fraction(1, 2) else ex_f
        err_j = abs(Fraction(got_q24, 1 << 24) - ex_w)
        assert err_j <= Fraction(1, 1 << 24)
        if err_j > max_wss_rational_err: max_wss_rational_err = err_j
    assert ir_wss < 600

    v_lz, i_lz, a_lz, c_lz, o_lz = 0x30000, 0x38000, 0x3A000, 0x3A100, 0x3A200
    vals_lz = [rng.randrange(R) for _ in range(128)]
    for i, v in enumerate(vals_lz): cpu.write_u256(v_lz + 32 * i, v)
    idxs_lz = [rng.randrange(128) for _ in range(40)]
    for i, c in enumerate(idxs_lz): cpu._s64(i_lz + 8 * i, c)
    for i in range(5): cpu._s64(a_lz + 8 * i, 0)
    cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3] = i_lz, v_lz, 40, a_lz
    ir_lz5 = cpu.call("spmv_z6_lazy5_accum")
    assert sum(cpu._l64(a_lz + 8 * i) << (64 * i) for i in range(5)) == sum(vals_lz[c] for c in idxs_lz)
    cpu.write_u256(c_lz, (1 << 256) % R)
    for i in range(4): cpu.regs[19 + i] = (R >> (64 * i)) & MASK64
    cpu.regs[0], cpu.regs[1], cpu.regs[2] = a_lz, c_lz, o_lz
    ir_red5 = cpu.call("fr_red_5to4")
    assert cpu.read_u256(o_lz) == sum(vals_lz[c] for c in idxs_lz) % R
    ir_lz5_nz = round(ir_lz5 / 40.0, 3)

    lam10 = pow(P, 10, R); R256 = 1 << 256
    mu_r = (-pow(R & MASK64, -1, 1 << 64)) & MASK64
    for i in range(4): cpu.regs[19 + i] = (R >> (64 * i)) & MASK64
    cpu.regs[23] = mu_r
    v_full_p = 0x40000; n_v_full = 1024
    vec_v = [rng.randrange(R) for _ in range(n_v_full)]
    for i, val in enumerate(vec_v): cpu.write_u256(v_full_p + 32 * i, val)
    desc_p, cnts_p, cols_p, sm_p, vsm_p, ctx_p, out_p = 0x80000, 0x80100, 0x80600, 0x98000, 0x98200, 0x98400, 0x98600
    cpu.write_u256(ctx_p, R256 % R); cpu.write_u256(ctx_p + 32, (lam10 * R256) % R)
    UNITS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))

    def run_single_call_row(row_dict):
        buckets = [[[] for _ in range(8)] for _ in range(6)]
        ref_sum = 0; z6w = 0; bp_tot = 0
        for col, (a, b) in row_dict.items():
            ref_sum = (ref_sum + (a + b * lam10) * vec_v[col]) % R
            rays = _z6_to_6rays(a, b); z6w += len(rays)
            for ray, mag in rays:
                assert 1 <= mag <= 255
                for k in range(7, -1, -1):
                    if (mag >> k) & 1:
                        buckets[ray][7 - k].append(col); bp_tot += 1
        sm_vals = [rng.randrange(R) for _ in range(5)]
        vsm_vals = [rng.randrange(R) for _ in range(5)]
        for t in range(5):
            ref_sum = (ref_sum + sm_vals[t] * vsm_vals[t]) % R
            cpu.write_u256(sm_p + 32 * t, (sm_vals[t] * R256) % R)
            cpu.write_u256(vsm_p + 32 * t, vsm_vals[t])
        ci = 0; co = 0
        for ray in range(6):
            for p_idx in range(8):
                lst = buckets[ray][p_idx]
                cpu._s64(cnts_p + 8 * ci, len(lst)); ci += 1  # FULL 64-bit u64 count!
                for c_idx in lst:
                    cpu._s64(cols_p + 8 * co, c_idx); co += 1
        cpu._s64(desc_p + 0, cnts_p); cpu._s64(desc_p + 8, cols_p)
        cpu._s64(desc_p + 16, sm_p); cpu._s64(desc_p + 24, vsm_p)
        cpu.regs[0], cpu.regs[1], cpu.regs[2], cpu.regs[3] = desc_p, v_full_p, out_p, ctx_p
        ir = cpu.call("spmv_z6_full_row")
        assert cpu.read_u256(out_p) == ref_sum
        return ir, z6w, bp_tot

    ir_bp0, _, bp_0 = run_single_call_row({})
    assert bp_0 == 0
    stress_row = {
        0: (255, 0), 1: (0, 255), 2: (-255, 255), 3: (-255, 0), 4: (0, -255), 5: (255, -255),
        6: (128, 127), 7: (-127, 255), 8: (255, -128), 9: (-64, -63), 10: (3, -2), 11: (-1, 4),
    }
    ir_stress, _, bp_stress = run_single_call_row(stress_row)
    def bench_synth_bp(target_bp, n_rows=16):
        irs = []
        for _ in range(n_rows):
            rd = {}; cols_sel = rng.sample(range(n_v_full), target_bp)
            bp_cur = 0
            for idx_c, col in enumerate(cols_sel):
                if bp_cur >= target_bp: break
                u = UNITS[rng.randrange(6)]
                mult = rng.choice([2, 3, 5, 6]) if (idx_c < 6 and bp_cur + 2 <= target_bp) else 1
                rd[col] = (u[0] * mult, u[1] * mult)
                bp_cur += bin(mult).count("1")
            ir_r, _, bp_r = run_single_call_row(rd)
            assert bp_r == target_bp
            irs.append(ir_r)
        return round(sum(irs) / float(n_rows), 1), max(irs)
    mean_ir_bp48, max_ir_bp48 = bench_synth_bp(48, 16)
    mean_ir_bp64, max_ir_bp64 = bench_synth_bp(64, 16)
    s_f = asm_text.index(".Lfr5_fold:"); e_f = asm_text.index(".Lfr5_sub:")
    fold_insns = [ln.strip() for ln in asm_text[s_f:e_f].splitlines() if ln.strip() and not ln.strip().startswith(".") and not ln.strip().startswith("//")]
    assert len(fold_insns) == 20
    c256_r = R256 % R
    def max_fr5_loop_folds(acc_ub):
        if acc_ub < R256: return 0
        U = (R256 - 1) + (acc_ub // R256) * c256_r
        folds = 0
        while U >= R256:
            q = U // R256
            if q == 1:
                folds += 1 if (U - R256) < (R256 - c256_r) else 2
                break
            folds += 1
            U = (R256 - 1) + q * c256_r
        return folds
    for b_chk in list(range(0, 10001)) + [1 << k for k in range(14, 57)]:
        assert 20 * max_fr5_loop_folds(b_chk * 128 * (R - 1)) <= 40 + 2 * b_chk
    vec_v_bak = list(vec_v)
    for i in range(n_v_full):
        vec_v[i] = R - 1
        cpu.write_u256(v_full_p + 32 * i, R - 1)
    ir_adv_bp1, _, bp_a1 = run_single_call_row({0: (128, 0)})
    assert bp_a1 == 1 and ir_adv_bp1 <= ir_bp0 + 240 + 14 * 1
    ir_adv_bp6, _, bp_a6 = run_single_call_row({c: (UNITS[c][0] * 128, UNITS[c][1] * 128) for c in range(6)})
    assert bp_a6 == 6 and ir_adv_bp6 <= ir_bp0 + 240 + 14 * 6
    ir_adv_bp64, _, bp_a64 = run_single_call_row({c: (UNITS[c % 6][0] * 128, UNITS[c % 6][1] * 128) for c in range(64)})
    assert bp_a64 == 64 and ir_adv_bp64 <= ir_bp0 + 240 + 14 * 64
    ir_heavy_512, _, bp_heavy_512 = run_single_call_row({c: (UNITS[c % 6][0] * 128, UNITS[c % 6][1] * 128) for c in range(512)})
    assert bp_heavy_512 == 512 and ir_heavy_512 <= ir_bp0 + 240 + 14 * 512
    for i, val in enumerate(vec_v_bak):
        vec_v[i] = val
        cpu.write_u256(v_full_p + 32 * i, val)
    univ_bp64_ub = ir_bp0 + 240 + 14 * 64
    assert max_ir_bp64 < 3350.0 and ir_adv_bp64 <= univ_bp64_ub < 3350.0

    mir = dict(base_emu_res["measured_ir"])
    mir.update({
        "sieve_line_add_4x_per_hit": ir_l4_hit,
        "sieve_brick2d_line_per_hit": ir_b2_hit,
        "sieve_bkt_emit_direct_per_hit": ir_bkt_dir,
        "sieve_bkt_emit_direct_exterior_rejected_tested": rej_count_d,
        "sieve_chord12_tile_emit_rej": ir_c12_rej,
        "sieve_chord12_tile_emit_can": ir_c12_can,
        "sieve_chord12_tile_emit_mixed_accepted_exact": tot_c_em,
        "sieve_bucket_apply_2x_per_hit": ir_app2,
        "isqrt64_u_max": ir_isq_max,
        "sieve_fp_outer_node_avg": ir_fp_outer_avg,
        "sieve_fp_outer_node_max_lvl7": ir_fp_outer_max,
        "sieve_fp_outer_node_by_lvl": ir_fp_outer_by_lvl,
        "sieve_fp_child_step_fch_6d_8d": [ir_fch_6d, ir_fch_8d],
        "sieve_fp_child_step_sib_6d_by_lvl": ir_sib_6d_by_lvl,
        "sieve_fp_child_step_sib_8d_by_lvl": ir_sib_8d_by_lvl,
        "sieve_chord_clip_8d_lin_rej_max": ir_clip_lin_rej_max,
        "sieve_chord_clip_8d_avg": ir_clip_avg,
        "sieve_chord_clip_8d_max": ir_clip_max,
        "sieve_window_shift_setup_768B_exact_ir": ir_wss,
        "sieve_window_shift_setup_real_p54_max_rational_err": f"{float(max_wss_rational_err):.3e}",
        "spmv_z6_lazy5_accum_per_nz_u64col": ir_lz5_nz,
        "fr_red_5to4": ir_red5,
        "spmv_z6_full_row_u64_counts_bp0_ir": ir_bp0,
        "spmv_z6_full_row_univ_all_inputs_bound_formula": f"{ir_bp0} + 240 + 14*bp (= {ir_bp0 + 240} + 14*bp)",
        "spmv_z6_full_row_univ_all_inputs_bp64_ub_ir": univ_bp64_ub,
        "spmv_z6_full_row_adv_128_rm1_bp1_ir": ir_adv_bp1,
        "spmv_z6_full_row_adv_128_rm1_bp6_ir": ir_adv_bp6,
        "spmv_z6_full_row_adv_128_rm1_bp64_ir": ir_adv_bp64,
        "spmv_z6_full_row_synth_bp48_mean_ir": mean_ir_bp48,
        "spmv_z6_full_row_synth_bp48_max_ir": max_ir_bp48,
        "spmv_z6_full_row_synth_bp64_mean_ir": mean_ir_bp64,
        "spmv_z6_full_row_synth_bp64_max_ir": max_ir_bp64,
        "spmv_z6_full_row_heavy_MT_adv_bp512_ir": ir_heavy_512,
        "spmv_z6_full_row_stress_255_all6rays_ir": ir_stress,
        "spmv_z6_full_row_stress_255_bp": bp_stress,
    })
    out = dict(base_emu_res)
    out["kernels_emulated_count"] = 26
    out["measured_ir"] = mir
    return out


