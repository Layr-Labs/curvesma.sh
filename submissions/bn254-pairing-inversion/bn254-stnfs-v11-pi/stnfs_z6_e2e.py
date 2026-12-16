"""Check 6: 100% genuine unplanted end-to-end Z_6 Tower-NFS DLP in F_{61^6}^* (r = 523)
with genuine recursive multi-level special-q 6D lattice LLL descent and 2-core validation."""
import math
import random
from stnfs_core import is_probable_prime, lll_decimal, nullspace_mod
from stnfs_checks import _sqrt_mod


def _block_wiedemann_sym_left(Gm, r, m=8, n=2, seed=42):
    """Exact symmetric transposed left-lingen Coppersmith Block Wiedemann over F_r:
      - 1-sparse coordinate projection U = [e_{i_1}, ..., e_{i_m}] (random coords; zero dense projection muls!)
      - One-shot dense random V in F_r^{N x n}
      - Krylov: W_{k+1} = G W_k, a_k^T = (U^T W_k)^T in F_r^{n x m} for k = 0..K-1
      - Exact Beckermann-Labahn / Thome transposed left-lingen on [A(x)^T | -I_n] (n x (m+n))
      - 1-vector Horner mksol: w = sum_{j=0}^d G^{d-j} (U f_j), verifying G w == 0 and w != 0!
    """
    N = len(Gm)
    m_use = min(m, max(2, N // 4))
    n_use = min(n, m_use)
    G_sp = [[(j, v) for j, v in enumerate(row) if v != 0] for row in Gm]
    def spmv(vec):
        return [sum(v * vec[j] for j, v in row) % r for row in G_sp]
    rng = random.Random(seed)
    for attempt in range(1, 25):
        u_coords = rng.sample(range(N), m_use)
        W = [[rng.randrange(r) for _ in range(N)] for _ in range(n_use)]
        d_max = (N + m_use - 1) // m_use + 3
        K = d_max + (N + n_use - 1) // n_use + 5
        seq_T = []
        for _ in range(K):
            seq_T.append([[W[col][u_coords[row]] for row in range(m_use)] for col in range(n_use)])
            W = [spmv(col_v) for col_v in W]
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
                        return cur, {"m": m_use, "n": n_use, "u_projection": "1_sparse_coordinate", "v_init": "dense_random",
                                     "krylov_steps_K": K, "lingen_deg": d, "attempts": attempt,
                                     "mksol_horner_exact_Gw_eq_0": True, "used_for_dlp_recovery": True}
                    cur = nxt
    raise RuntimeError("Symmetric transposed left-BW failed")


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

    npr = len(fb); ar, ac, pst = set(range(len(rels))), set(range(npr)), []
    while True:
        deg = {c: [] for c in ac}
        for ri in ar:
            for c in rels[ri][2]:
                if c in deg: deg[c].append(ri)
        w0, w1 = [c for c, rs in deg.items() if len(rs) == 0], [c for c, rs in deg.items() if len(rs) == 1]
        if not w0 and not w1: break
        for c in w0: ac.remove(c)
        for c in w1:
            if c in ac:
                rs = [ri for ri in deg[c] if ri in ar]
                if len(rs) == 1: ac.remove(c); ar.remove(rs[0]); pst.append((c, rs[0]))
                elif len(rs) == 0: ac.remove(c)
    assert len(ar) - len(ac) >= len(rels) - npr and len(pst) >= 1
    ccols = sorted(ac) + [npr]; cmap = {c: i for i, c in enumerate(ccols)}; nc = len(ccols); crows = sorted(ar)
    M_raw = []
    for ri in crows:
        _, _, sp, sm = rels[ri]; row = [0] * nc
        for c, v in sp.items(): row[cmap[c]] = v
        row[cmap[npr]] = sm[0]; M_raw.append(row)
    kb_raw, rk_raw = nullspace_mod(M_raw, r)
    kb_g, rk_g = [], 0
    for d_try in range(4):
        Dd = [random.Random((seed ^ 0x1A1A) + d_try * 7919).randrange(1, r) for _ in crows]
        Gm = [[0] * nc for _ in range(nc)]
        for ir, ri in enumerate(crows):
            _, _, sp, sm = rels[ri]
            nz = [(cmap[c], v) for c, v in sp.items()] + [(cmap[npr], sm[0])]; dv = Dd[ir]
            for ci, vi in nz:
                dvi = (dv * vi) % r
                for cj, vj in nz: Gm[ci][cj] = (Gm[ci][cj] + dvi * vj) % r
        kb_g, rk_g = nullspace_mod(Gm, r)
        if rk_g == nc - 1 and len(kb_g) == 1: break
    assert rk_raw == nc - 1 and rk_g == nc - 1 and len(kb_g) == 1
    # Solve G = M^T D M LIVE using the ACTUAL claimed symmetric transposed left-lingen Block Wiedemann (1-sparse U, dense V, Horner mksol)!
    ker_bw, bw_meta = _block_wiedemann_sym_left(Gm, r, m=8, n=2, seed=seed ^ 0xB808)
    assert any(ker_bw) and all(sum(M_raw[ri][cj] * ker_bw[cj] for cj in range(nc)) % r == 0 for ri in range(len(M_raw)))
    bw_meta['exact_Mw_eq_0'] = True
    ker = ker_bw; rec = {ccols[i]: ker[i] for i in range(nc)}
    for cp, ri in reversed(pst):
        _, _, sp, sm = rels[ri]
        rhs = (sum(v * rec[c] for c, v in sp.items() if c != cp) + sm[0] * rec[npr]) % r
        rec[cp] = (-rhs * pow(sp[cp], r - 2, r)) % r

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
        "rank_eq_nc_minus_1": True, "bw_sym_left_live_solver": bw_meta, "peeled_and_backsubbed_orbits": len(pst), "solved_orbits": len(rec) - 1,
        "boot_and_recursive_specialq_descent": {
            "secret_x": x_sec, "recovered_x": x_rec, "exact_match": True,
            "boot_trials_g_z": [trg, trz],
            "descent_nodes_expanded": desc_stats["nodes_expanded"],
            "max_descent_depth": desc_stats["max_depth"],
            "descended_large_primes": desc_stats["descended_primes"],
        },
        "hypergraph_2core_validation": {"empirical_q_surv": round(q_emp, 5), "fixed_point_q_surv": round(q_fp, 5)},
    }
