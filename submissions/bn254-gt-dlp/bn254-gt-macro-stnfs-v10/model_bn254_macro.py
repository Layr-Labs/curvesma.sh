#!/usr/bin/env python3
"""bn254-gt-macro-stnfs-v10: First-principles 15-row STNFS ledger, clipped-ellipsoid 0-start scan_and_zero
byte-score sieve, 45-lattice discrete bnd_ov E3, Z[zeta_3] 5-SM chi-isotypic Schur-BW LA, H3 & Stage-4."""
import json
import math
from math import log, log2, exp, sqrt, ceil, floor, pi, log1p
from fractions import Fraction
from decimal import Decimal, localcontext
from pathlib import Path

LN2 = log(2.0)
GAMMA_E = 0.5772156649015329
C_UNIT = 20000.0
U_BN = 0x44e992b44a6909f1
R_BN = 0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001
H_COEFFS = [3, -4, 0, 2, 1, -2, 1]
ZK_NUM = [
    [3, 0, 0, 0, 0, 0],
    [0, 3, 0, 0, 0, 0],
    [9, -4, -5, 1, 3, -2],
    [0, 2, 1, -2, 0, 1],
    [6, 1, -1, -1, 3, -1],
    [-6, 6, 6, 0, -3, 3],
]
NTT2_52_PRIMES = (1677690 * (1 << 40) + 1, 1677600 * (1 << 40) + 1)

_DATA_CACHE = {}
_LV_CACHE = {}


def load_data(base_dir=None):
    if base_dir is None:
        p = Path("/snapshot/files")
        base_dir = p if p.is_dir() else Path(__file__).resolve().parent
    base_dir = Path(base_dir)
    key = str(base_dir)
    if key in _DATA_CACHE:
        return _DATA_CACHE[key]
    d = json.loads((base_dir / "data_calibrated.json").read_text())
    pq = json.loads((base_dir / "pool_quad.json").read_text())
    hist = []
    for kx_s, flat in pq["hist_by_kx"].items():
        kx = int(kx_s)
        for i in range(0, len(flat), 2):
            hist.append([kx, flat[i], flat[i + 1]])
    pq["hist"] = hist
    d["pool_quad"] = pq
    _DATA_CACHE[key] = d
    return d


# 1. DICKMAN RHO (220-DIGIT), NTT3/SRT & CAVALLAR PEEL_EI
_RHO_C = None
_RHO_TAB = None
_RHO_STEP = 0.01
_RHO_N = 4000


def _init_rho():
    global _RHO_C, _RHO_TAB
    if _RHO_TAB is not None:
        return
    with localcontext() as ctx:
        ctx.prec = 220
        Z, O = Decimal(0), Decimal(1)
        F = [None, [O] + [Z] * 279]
        for J in range(2, 43):
            K, A = F[J - 1], [Z] * 280
            for D in range(279):
                A[D + 1] = (K[D] + D * A[D]) / (J * (D + 1))
            A[0] = K[0] - sum(A[1:])
            F.append(A)
        _RHO_C = [None] + [tuple(float(x) for x in reversed(A[:140])) for A in F[1:]]

    def _ex(u):
        if u <= 1.0:
            return 1.0
        E = int(u) + (1 if u > int(u) else 0)
        if E >= len(_RHO_C):
            return 1e-300
        H = E - u
        v = 0.0
        for c in _RHO_C[E]:
            v = v * H + c
        return max(v, 1e-300)

    _RHO_TAB = [_ex(i * _RHO_STEP) for i in range(_RHO_N + 2)]


def rho(u):
    if u <= 1.0:
        return 1.0
    _init_rho()
    idx = u / _RHO_STEP
    i = int(idx)
    if i >= _RHO_N:
        return 1e-300
    f = idx - i
    return _RHO_TAB[i] * (1.0 - f) + _RHO_TAB[i + 1] * f


def rho_db(u, bits):
    if u <= 1.0:
        return 1.0
    return max(rho(u) - (GAMMA_E / LN2) * rho(u - 1.0) / bits, 1e-300)


def ntt_ab(m, t=1.0, d=1.0):
    if m <= 1:
        return 150.0 * d
    if m > (1 << 56):
        return d * ntt3_F(m) if d > 1 else 3.0 * ntt3_F(ceil(m / 2.0)) + 20.0 * m
    A = max(2, ceil(log2(m)))
    B = float(1 << A)
    C = 44.2 if A > 55 else 39.7 if A > 53 else 29.55 if A >= 5 else 29.85 if A >= 3 else 30.5
    S = t * C * B * A + d * (150.0 * B + (512.0 * B if B > 67108864 else 0.0))
    if A >= 3 and A - 2 <= 54 and 3 * (1 << (A - 2)) >= m:
        K = 3.0 * float(1 << (A - 2))
        P = A - 2
        X = 39.7 if P > 51 else 29.55 if P >= 5 else 29.85 if P >= 3 else 30.5
        S = min(S, t * X * K * P + d * (258.0 * K + (512.0 * K if K > 67108864 else 0.0)))
    if A >= 4 and A - 3 <= 51 and 5 * (1 << (A - 3)) >= m:
        L = 5.0 * float(1 << (A - 3))
        Q = A - 3
        Y = 29.55 if Q >= 5 else 29.85 if Q >= 3 else 30.5
        S = min(S, t * Y * L * Q + d * (318.0 * L + (512.0 * L if L > 67108864 else 0.0)))
    return S


def ntt3_F(M_prod):
    return ntt_ab(ceil(max(M_prod, 1.0)))


def _kar_sb(n):
    return 6.0 * n * n + 16.0 * n + 20.0 if n <= 16 else min(6.0 * n * n + 16.0 * n + 20.0, 3.0 * _kar_sb((n + 1) // 2) + 28.0 * n)


_MUL_CACHE = {}


def mul_F(M_prod, two=False):
    F = ceil(max(M_prod, 1.0))
    key = (F, two)
    if key in _MUL_CACHE:
        return _MUL_CACHE[key]
    T = max(1, ceil(F / 2.0))
    H = 5.0 / 3.0 if two else 1.0
    D = 2.0 if two else 1.0
    C = ntt_ab(F, H, D)
    if T <= 512:
        C = min(C, D * _kar_sb(T))
    V = NTT2_52_PRIMES[0] * NTT2_52_PRIMES[1]
    for U in (54, 52, 50, 48, 46, 44):
        G = ceil(F * 64.0 / U)
        if G <= (1 << 40) and G * ((1 << U) - 1) ** 2 < V:
            B = max(2, ceil(log2(G)))
            O = 16.0 * D * F
            J = float(1 << B)
            W = 29.55 if B >= 5 else 29.85 if B >= 3 else 30.5
            C = min(C, (2.0 / 3.0) * H * W * J * B + D * (81.0 * J + (512.0 * J if J > 67108864 else 0.0)) + O)
            if B >= 3 and 3 * (1 << (B - 2)) >= G:
                K = 3.0 * float(1 << (B - 2))
                P = B - 2
                X = 29.55 if P >= 5 else 29.85 if P >= 3 else 30.5
                C = min(C, (2.0 / 3.0) * H * X * K * P + D * (153.0 * K + (512.0 * K if K > 67108864 else 0.0)) + O)
            if B >= 4 and 5 * (1 << (B - 3)) >= G:
                L = 5.0 * float(1 << (B - 3))
                Q = B - 3
                Y = 29.55 if Q >= 5 else 29.85 if Q >= 3 else 30.5
                C = min(C, (2.0 / 3.0) * H * Y * L * Q + D * (193.0 * L + (512.0 * L if L > 67108864 else 0.0)) + O)
    _MUL_CACHE[key] = C
    return C


def pbits(lo, hi, cap=0.30):
    def ag(a, b):
        return 1.000028 * (2.0**b - (2.0**a if a else 0.0)) / LN2 if a == 0 else 1.000028 * (2.0**b) / LN2
    mid = 0.5 * hi
    return (ag(lo, mid) if (not lo or lo < mid) else 0.0) + cap * ag(max(lo, mid) if lo else mid, hi)


def srt_cost(pb, leaf=7, L=None, c_leaf=32768.0):
    J = ceil(pb / 64.0)
    if L is None:
        M = max(2, ceil(log2((J + 1.0) / leaf)))
        return min(srt_cost(pb, leaf, a, c_leaf) for a in range(max(1, M - 3), M + 2))
    K = L + 4
    B = lambda j: leaf * (2**j)
    O = sum((2 ** (L - a)) * (mul_F(2 * B(a - 1)) + 4.0 * B(a - 1)) for a in range(1, L + 1))
    P = sum((2 ** (L - a)) * (mul_F(B(a) + K, True) + 4.0 * (B(a - 1) + K)) for a in range(1, L + 1))
    return (O + P + 3.0 * mul_F(2.0 * (max(J, B(L)) + K))) / (2**L) + c_leaf


def Q_pi(x):
    b = x * LN2
    return x - log2(b) + log2(1.0 + 1.0 / b + 2.0 / (b * b))


def log2_U_z6(lf, lg):
    a = 2.0 ** Q_pi(lf) / 6.0
    b = 2.0 ** Q_pi(lg) / 6.0
    c = (2.0 ** (0.5 * lf) / (0.5 * lf * LN2) + 2.0 ** (0.5 * lg) / (0.5 * lg * LN2)) / 6.0
    return log2(a + b + c)


def peel_EI_exact(lf, lg, nf, ng):
    O = log2_U_z6(lf, lg)
    E = []
    for P_v, B_v in ((nf, lf), (ng, lg)):
        Q = P_v / B_v
        R = int(round((B_v - 30.0) * 10))
        for S in range(R):
            I = 30.0 + S * 0.1
            F_b = I + 0.1
            J = rho(Q - F_b / B_v) / max(rho(Q), 1e-300)
            E.append((2.0 ** (O - F_b) * 6.0 * J, J * log(F_b / I)))

    def solve_h(e_val):
        h = 1.0
        for _ in range(100):
            s = 0.0
            omh = 1.0 - h
            for lam, wt in E:
                c = lam * e_val
                if c < 100.0:
                    s += wt * exp(-c * omh)
            nh = 1.0 - exp(-s)
            if abs(nh - h) < 1e-10:
                return nh
            h = nh
        return h

    def surplus(e_val):
        h = solve_h(e_val)
        g = e_val * (1.0 - h)
        s = 0.0
        for lam, wt in E:
            b = lam * g
            s += (wt / lam) * (1.0 - (1.0 + b) * exp(-b) if b < 100.0 else 1.0)
        return h, g - s

    lo, hi = 0.005, 0.5
    for _ in range(32):
        mid = 0.5 * (lo + hi)
        if surplus(mid)[1] <= 2e-5:
            lo = mid
        else:
            hi = mid
    exc_crit = hi
    exc_op = exc_crit * (0.0394 / 0.037349)
    h_op, _ = surplus(exc_op)
    return exc_crit, exc_op, h_op


def _primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[:2] = b"\x00\x00"
    for i in range(2, int(sqrt(n)) + 1):
        if s[i]:
            s[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if s[i]]


def _exp_series(weights, norm, length):
    K = [i * weights[i] for i in range(length, -1, -1)]
    G = [exp(-norm)] + [0.0] * length
    b = 1
    while b <= length and weights[b] == 0.0:
        b += 1
    f = length
    while f >= b and weights[f] == 0.0:
        f -= 1
    if b > length:
        return G
    sp = getattr(math, "sumprod", None)
    for e in range(b, length + 1):
        i0 = 0 if e <= f else e - f
        if sp is not None:
            G[e] = sp(K[length - (e - i0) : length - b + 1], G[i0 : e - b + 1]) / e
        else:
            acc = 0.0
            k_off = length - (e - i0)
            for j in range(e - b + 1 - i0):
                acc += K[k_off + j] * G[i0 + j]
            G[e] = acc / e
    return G


# 2. BSGS MONTGOMERY ECM & EXACT-1B STAGE-4 BOOT/DESCENT DP
def mulmod_ir_exact(bits):
    """Exact scalar AArch64 multi-limb Montgomery multiplication instruction count:
    L = ceil(bits/64) limbs, schoolbook CIOS = 10*L^2 + 30*L, Karatsuba for L > 12."""
    L = max(1, ceil(bits / 64.0))
    sb = 10.0 * L * L + 30.0 * L
    if L <= 12:
        return sb
    Lh = (L + 1) // 2
    return min(sb, 3.0 * mulmod_ir_exact(Lh * 64) + 80.0 * L)


def ecm_curve_p1(b_bits, B1, B2, cal_factor=0.85):
    """Conservative finite-parameter 1-curve Montgomery ECM detection probability for a b-bit prime:
    uses unconditional Montgomery torsion 4 | #E(F_p) (cofactor b' = b - 2), Dickman Stage-1 +
    exact Stage-2 1-LP integral on (B1, B2], conservatively scaled by cal_factor = 0.85."""
    bp = max(1.0, b_bits - 2.0)
    l1, l2 = log2(B1), log2(B2)
    if bp <= l1:
        return cal_factor
    p_s1 = rho(bp / l1)
    hi = min(bp, l2)
    p_s2 = 0.0
    if hi > l1:
        M_int = 40
        h = (hi - l1) / M_int
        for i in range(M_int):
            t = l1 + (i + 0.5) * h
            p_s2 += rho((bp - t) / l1) * (h / t)
    return min(0.999, cal_factor * (p_s1 + p_s2))


def ecm_curve_mulmods(B1, B2):
    """Explicit Rosser-Schoenfeld upper bound on Montgomery Stage-1 + BSGS Stage-2 mulmods per curve:
    Stage 1: psi(B1)/ln2 <= 1.03883 * B1 / ln2 bits * 11 mulmods/bit (xDBLADD) + 20 setup.
    Stage 2: BSGS with D in {210, 2310, 30030} (baby + giant + 3 mulmods/prime + 256 GCD)."""
    s1 = 11.0 * (1.03883 * B1 / LN2) + 20.0
    if B2 <= B1:
        return s1
    D = 30030 if B2 >= 1e7 else (2310 if B2 >= 1e5 else 210)
    baby = (D / 4.0) * 6.0 + 30.0
    giant = (ceil((B2 - B1) / float(D)) + 4.0) * 6.0 + 11.0 * (log2(D) + log2(max(B1, D)) + 2.0)
    pr_cnt = 1.25506 * B2 / log(max(B2, 3.0))
    return s1 + baby + giant + 3.0 * pr_cnt + 256.0


def p0_h5_exploratory(mu, p0_floor=0.001, p0_mult=1.0):
    """Disclosed exploratory-v1 node-failure heuristic (H5, matching the 2/(mu+2) / p0_floor=0.001
    family used in accepted exploratory STNFS bounds): at fixed DP-planned radius R with mu >= 500,
    p0(mu) = min(1.0, p0_mult * max(2.0 / (mu + 2.0), p0_floor)). No adaptive-radius rescaling
    and no unconditional node-failure theorem are claimed."""
    return min(1.0, p0_mult * max(2.0 / (mu + 2.0), p0_floor))


_CONV_NZ_CACHE = {}


def _convolve_trunc(a, b, L):
    la = min(L, len(a) - 1)
    while la > 0 and a[la] == 0.0:
        la -= 1
    a0 = 0
    while a0 <= la and a[a0] == 0.0:
        a0 += 1
    if a0 > la:
        return [0.0] * (L + 1)
    bid = id(b)
    nz = _CONV_NZ_CACHE.get(bid)
    if nz is None:
        nz = [(j, v) for j, v in enumerate(b[: L + 1]) if v != 0.0]
        if len(_CONV_NZ_CACHE) < 256:
            _CONV_NZ_CACHE[bid] = nz
    out = [0.0] * (L + 1)
    if len(nz) * 2 < (la - a0 + 1):
        for j, bv in nz:
            hi = min(la, L - j)
            if hi < a0:
                break
            for i in range(a0, hi + 1):
                out[i + j] += a[i] * bv
        return out
    lb = min(L, len(b) - 1)
    while lb > 0 and b[lb] == 0.0:
        lb -= 1
    fa = a[a0 : la + 1]
    br = b[lb::-1]
    sp = math.sumprod
    for s in range(a0, min(L, la + lb) + 1):
        i0 = max(a0, s - lb)
        i1 = min(la, s)
        if i0 <= i1:
            out[s] = sp(fa[i0 - a0 : i1 - a0 + 1], br[lb - s + i0 : lb - s + i1 + 1])
    return out


def _band_dist_pure(lo_b, hi_b, L):
    w = [0.0] * (L + 1)
    nrm = 0.0
    if lo_b < 14.0:
        for p in _primes_upto((1 << 14) - 1):
            lp = log2(p)
            if lp < lo_b or lp >= hi_b:
                continue
            idx = round(lp)
            t = 1.0 / p
            nrm += -log1p(-t)
            pw = t
            for a in range(1, L + 1):
                if a * idx > L:
                    break
                w[a * idx] += pw / a
                pw *= t
                if pw < 1e-30:
                    break
    a_lo = max(lo_b, 14.0)
    if a_lo < hi_b:
        h = 0.25
        M = ceil((hi_b - a_lo) / h)
        h = (hi_b - a_lo) / M
        for m in range(M):
            k = a_lo + (m + 0.5) * h
            idx = round(k)
            for a in range(1, 6):
                if a * idx > L:
                    break
                val = exp(-(a - 1) * LN2 * k) * h / (a * k)
                if val < 1e-30:
                    break
                w[a * idx] += val
                nrm += val
    return _exp_series(w, nrm, L), nrm


_DESC_DISTS = None
_DESC_ECM_BEST = {}
_DESC_SIDE_CACHE = {}
_BOOT_CACHE = {}


def _get_desc_dists(used_s):
    global _DESC_DISTS
    L_D = 1080
    ECM_EDGES = (16, 28, 40, 52, 64, 76, 88, 100, 112, 124, 136, 148, 160)
    if _DESC_DISTS is None:
        D_all, _ = _band_dist_pure(0.0, float(L_D), L_D)
        D_lt13, _ = _band_dist_pure(0.0, 13.0, L_D)
        BAND_D = {}
        for e in ECM_EDGES:
            BAND_D[(e, L_D)], _ = _band_dist_pure(float(e), float(L_D), L_D)
        for i in range(len(ECM_EDGES) - 1):
            BAND_D[(ECM_EDGES[i], ECM_EDGES[i + 1])], _ = _band_dist_pure(float(ECM_EDGES[i]), float(ECM_EDGES[i + 1]), L_D)
        _DESC_DISTS = {"L_D": L_D, "ECM_EDGES": ECM_EDGES, "D_all": D_all, "D_lt13": D_lt13, "D_s_13": {}, "D_uns_13": {}, "BAND_D": BAND_D}
    st = _DESC_DISTS
    for s in used_s:
        if s not in st["D_s_13"]:
            ds13, _ = _band_dist_pure(13.0, float(s), L_D)
            da = st["BAND_D"].get((s, L_D))
            if da is None:
                da, _ = _band_dist_pure(float(s), float(L_D), L_D)
                st["BAND_D"][(s, L_D)] = da
            st["D_s_13"][s] = ds13
            st["D_uns_13"][s] = _convolve_trunc(st["D_lt13"], da, L_D)
    return st


def _best_ecm_gate(b_hi, cal_factor=0.85):
    bi = int(ceil(b_hi))
    key = (bi, round(cal_factor, 3))
    res = _DESC_ECM_BEST.get(key)
    if res is not None:
        return res
    best = None
    for k2 in range(16, min(116, 2 * bi + 4)):
        B1 = int(round(2.0 ** (0.5 * k2)))
        B2 = B1 * 40
        if B2 > 5e11:
            continue
        p1 = ecm_curve_p1(bi, B1, B2, cal_factor=cal_factor)
        if p1 <= 1e-8 or p1 >= 0.999:
            continue
        mm = ecm_curve_mulmods(B1, B2)
        sc = mm / (-log(1.0 - p1))
        if best is None or sc < best[0]:
            best = (sc, p1, mm, B1, B2)
    _DESC_ECM_BEST[key] = best
    return best


def eval_stage4_live(
    B_OP, lU, eop, hop, ngr, C_T, stage4_plan,
    lll_boot_cap=1.4e9, lll_desc_cap=28.0e6, minkowski_on=True, free_mr_boot_on=True,
    p0_floor=0.001, p0_mult=1.0, desc_ecm_mult=1.0, ecm_cal=0.85,
):
    """Exact 1-bit first-principles Stage-4 evaluator: 12-gate union-bound Boot (Gate 1 exact TD <= 2^16,
    Gates 2..12 under H5-ECM) + 386-node D1-D4 2-pass resieve descent (clipped 12D-ball 0-start scan_and_zero,
    exact D2b prime extraction via resieve_check_32x, D3 exact TD/div/ECM, D4 CZ splitting) + H5 fixed-R."""
    N_BOOT = 1720  # Conservative over 20-target 1280-cand BN254 MONIC_M1 L_boot^bal(T) rho-eq 1717.75b (mean 1717.91b)
    B_BOOT = int(stage4_plan.get("B_boot", 184))
    B_LAST = int(stage4_plan.get("B_last", 146))
    C_MID = C_T + 4.6
    VOL12_C = log2(pi**6 / 720.0)
    log2_Uball = lambda R: VOL12_C + 12.0 * log2(R)
    gates_opt = [(int(a), int(b)) for a, b in stage4_plan["gates_opt"]]
    ecm_by_b = {int(r["b"]): r for r in stage4_plan["ecm_bsgs_gates"]}

    # 1. Multi-Factor Union-Bound 12-Gate Progressive Boot (cached by gate/ECM spec & ecm_cal)
    boot_key = (
        B_BOOT, B_LAST, round(ecm_cal, 3), tuple(gates_opt),
        tuple((int(r["b"]), int(r["B1"]), int(r["B2"]), int(r["n_curves"])) for r in stage4_plan["ecm_bsgs_gates"]),
    )
    boot_cached = _BOOT_CACHE.get(boot_key)
    if boot_cached is None:
        L_B = N_BOOT + 20
        D_all_b, _ = _band_dist_pure(0.0, float(N_BOOT), L_B)
        Z_N_b = D_all_b[N_BOOT]
        bnds_b = [0.0] + [float(g[0]) for g in gates_opt] + [float(B_BOOT)]
        bands_b = [_band_dist_pure(bnds_b[i], bnds_b[i + 1], L_B)[0] for i in range(len(bnds_b) - 1)]
        lo_t, hi_t = bnds_b[-2], bnds_b[-1]
        w_t = [0.0] * (L_B + 1)
        n_t = 0.0
        h = 0.25
        m_cnt = ceil((hi_t - lo_t) / h)
        h = (hi_t - lo_t) / m_cnt
        for m in range(m_cnt):
            k = lo_t + (m + 0.5) * h
            idx = round(k)
            val = h / k
            if idx <= L_B:
                w_t[idx] += val
                n_t += val
        p0_t = exp(-n_t)
        D_tail_1lp = [0.0] * (L_B + 1)
        D_tail_1lp[0] = p0_t
        for i in range(L_B + 1):
            D_tail_1lp[i] += p0_t * w_t[i]

        dist = [0.0] * (L_B + 1)
        dist[0] = 1.0
        boot_ecm_pre = 0.0
        p_pass = 1.0
        sum_miss_union = 0.0
        for k, (bg, cg) in enumerate(gates_opt):
            cof_in = N_BOOT if k == 0 else gates_opt[k - 1][1]
            if k == 0:
                # Gate 1 (b <= 16): exact trial division over all 6,542 primes <= 2^16 (p_miss = 0 unconditionally!)
                boot_ecm_pre += p_pass * (6542.0 * 500.0)
            else:
                b_prev = gates_opt[k - 1][0]
                M_k = cof_in // b_prev
                sp = ecm_by_b[bg]
                B1, B2, nc = int(sp["B1"]), int(sp["B2"]), int(sp["n_curves"])
                p1 = ecm_curve_p1(bg, B1, B2, cal_factor=ecm_cal)
                miss_k = M_k * ((1.0 - p1) ** nc)
                sum_miss_union += miss_k
                mm_tot = nc * ecm_curve_mulmods(B1, B2)
                boot_ecm_pre += p_pass * mm_tot * mulmod_ir_exact(cof_in)
            dist = _convolve_trunc(dist, bands_b[k], L_B)
            s_min = max(0, N_BOOT - cg)
            for i in range(s_min):
                dist[i] = 0.0
            for i in range(N_BOOT + 1, L_B + 1):
                dist[i] = 0.0
            p_pass = sum(dist)
        det_union = max(1e-9, 1.0 - sum_miss_union)
        boot_p_cap = det_union * sum(dist[i] * D_tail_1lp[N_BOOT - i] for i in range(N_BOOT + 1)) / Z_N_b
        boot_cached = (boot_ecm_pre, p_pass, det_union, boot_p_cap)
        _BOOT_CACHE[boot_key] = boot_cached
    boot_ecm_pre, p_pass, det_union, boot_p_cap = boot_cached
    boot_ecm_ir = boot_ecm_pre + p_pass * ((64.0 * 200.0 * mulmod_ir_exact(200)) if free_mr_boot_on else 1.0e12)
    lll_amort = (lll_boot_cap + 15.0e6) / 64.0

    # 2. Exact 1-Bit First-Principles Descent Evaluation Across All Planned Nodes
    omit_plan = stage4_plan["omit_plan"]
    bot_plan = stage4_plan["bot_plan"]
    int_plan = stage4_plan["int_plan"]
    step_q = float(stage4_plan["step_q"])
    used_s = sorted(set(
        [int(r[2]) for r in omit_plan]
        + [int(r[2]) for side in ("f", "g") for r in bot_plan[side]]
        + [int(r[2]) for side in ("f", "g") for r in int_plan[side]]
    ))
    st = _get_desc_dists(used_s)
    ECM_EDGES = st["ECM_EDGES"]
    nf0_desc = 365.0 if minkowski_on else 372.0
    ng0_desc = 460.0 if minkowski_on else 463.0
    ct_shift = C_T - 55.0

    def eval_plan_node(a_q, b_q, side, rec, force_Bc=None):
        Bc_f = float(rec[0]) if force_Bc is None else float(force_Bc)
        R = int(rec[1])
        s = int(rec[2])
        tf_g, tf_f, ea = float(rec[3]), float(rec[4]), float(rec[5])
        Bc_i = int(floor(Bc_f + 1e-9))
        if s > Bc_i:
            s = max(sv for sv in used_s if sv <= Bc_i) if any(sv <= Bc_i for sv in used_s) else used_s[0]
        while True:
            vq = log2_Uball(R)
            V = 2.0**vq
            dr = (b_q + vq - 88.3308) / 12.0
            nf = nf0_desc + 48.0 * dr - (a_q if side == "f" else 0.0)
            ng = ng0_desc + 12.0 * dr - (a_q if side == "g" else 0.0)
            pf0 = rho_db(nf / Bc_f, nf)
            pg0 = rho_db(ng / Bc_f, ng)
            rg, ps_g, cg = eval_desc_side_retention(ng, s, Bc_i, tf_g, ea, ecm_cal=ecm_cal)
            rf, ps_f, cf = eval_desc_side_retention(nf, s, Bc_i, tf_f, ea, ecm_cal=ecm_cal)
            pg = 0.98 * pg0 * rg
            pf = 0.98 * pf0 * rf
            mu = V * pg * pf * 0.45
            if mu >= 500.0 or R >= 165:
                break
            R += 1
        lll_ir = lll_desc_cap if b_q <= 65.0 else lll_boot_cap
        pi_s = 1.25506 * (2.0**s) / (s * LN2)
        # FULL 2-PASS RESIEVING (D2a score sieve + D2b exact resieve prime-factor extraction):
        #   Both passes pay full lll_desc_cap (28.0M Ir, incl. 2% exact Bareiss fallback reserve!) on ALL 2.05 * pi(2^s) ideals!
        #   D2a = 6.95 (emit_pt_ld64b_32x 4.5625 + copy 0.5625 + apply_va_128x 1.265625 = 6.390625 * 1.087 pad);
        #   D2b = 9.25 (emit_direct_ldadd_8x 4.25 + copy 0.5625 + resieve_check_32x 4.00 [compiled 3.71875] + 0.4375 pad) -> 16.20 Ir/hit!
        setup_ir = 2.0 * 2.05 * pi_s * lll_desc_cap
        # Clipped 12D-ball U_ball(R) fused 0-start scan_and_zero on BOTH f & g arenas (exact chord avg L12 = 63*pi/256 * R)
        L12_R = (63.0 * pi / 256.0) * R
        nb12 = (L12_R + 1.0 + 63.0) / 64.0
        saz_d2a = 2.0 * 1.066 * (22.0 + 0.5 * max(0.0, nb12 - 0.5) * 26.0 + 0.5 * 11.0) / L12_R
        ir_cell = 2.0 * log(s / 13.0) * 16.20 + saz_d2a
        sieve_ir = V * ir_cell + setup_ir
        cof_ir = desc_ecm_mult * V * (ps_f * cg + pg * cf)
        win_cof_ir = 0.0
        if Bc_i > 2 * s:
            b_lim = Bc_i // 2
            w_edges = [s] + [e for e in ECM_EDGES if s < e <= b_lim]
            if w_edges[-1] < b_lim:
                w_edges.append(b_lim)
            wm_each = 1e-6 / max(1, len(w_edges) - 1)
            for wi in range(len(w_edges) - 1):
                wlo, whi = w_edges[wi], w_edges[wi + 1]
                wM = max(1, Bc_i // max(wlo, 14))
                _, wp1, wmm, _, _ = _best_ecm_gate(whi, cal_factor=ecm_cal)
                wnc = max(1, ceil(log(wm_each / wM) / log(1.0 - wp1)))
                win_cof_ir += 2.0 * wnc * wmm * mulmod_ir_exact(Bc_i)
        child_ir = 18.0 * 50000.0 * mulmod_ir_exact(Bc_f) + 1.0e7 + win_cof_ir
        return lll_ir + sieve_ir + cof_ir + child_ir, mu, nf, ng, R, s

    # 2A. 60-bin [C_T - 6.0, C_T) omitted-prime leaf band
    u_b = N_BOOT / float(B_BOOT)
    ru_b = rho(u_b)
    omit_w = omit_phi = 0.0
    mu_min = 1e9
    p0_max = 0.0
    max_R = 0
    max_s = 0
    for k, rec in enumerate(omit_plan):
        qa = (C_T - 6.0) + 0.1 * k
        qb = qa + 0.1
        qm = 0.5 * (qa + qb)
        kap = rho(ngr / B_OP - qb / B_OP) / rho(ngr / B_OP)
        M_q = (2.0 ** (lU - qb)) * 6.0 * eop * (1.0 - hop) * kap
        p_omit = exp(-0.60 * M_q)
        w_q, mu_q, _, _, r_u, s_u = eval_plan_node(qa, qb, "g", rec, force_Bc=round(qa, 1))
        p0_q = p0_h5_exploratory(mu_q, p0_floor=p0_floor, p0_mult=p0_mult)
        mu_min = min(mu_min, mu_q)
        p0_max = max(p0_max, p0_q)
        max_R = max(max_R, r_u)
        max_s = max(max_s, s_u)
        wt_r = (rho(u_b - qm / B_BOOT) / ru_b) * (0.1 / qm)
        omit_w += 4.0 * wt_r * p_omit * w_q
        omit_phi += 4.0 * wt_r * p_omit * p0_q

    # 2B. 46-bin 0.1-bit bottom band [C_T, C_MID] -> C_T
    n_sub = 46
    bot_w = {"f": [], "g": []}
    bot_p = {"f": [], "g": []}
    bot_R = {"f": [], "g": []}
    for k in range(n_sub):
        a = C_T + 0.1 * k
        b = a + 0.1
        for side in ("f", "g"):
            w_ir, mu_q, _, _, r_u, s_u = eval_plan_node(a, b, side, bot_plan[side][k], force_Bc=C_T)
            p0_q = p0_h5_exploratory(mu_q, p0_floor=p0_floor, p0_mult=p0_mult)
            mu_min = min(mu_min, mu_q)
            p0_max = max(p0_max, p0_q)
            max_R = max(max_R, r_u)
            max_s = max(max_s, s_u)
            bot_w[side].append(w_ir)
            bot_p[side].append(p0_q)
            bot_R[side].append(r_u)

    # 2C. Internal DAG [C_MID, B_BOOT]
    n_int = len(int_plan["g"])
    W_int = {"f": [0.0] * n_int, "g": [0.0] * n_int}
    P_int = {"f": [0.0] * n_int, "g": [0.0] * n_int}
    for j in range(n_int):
        a = C_MID + j * step_q
        if a >= float(B_BOOT) - 1e-9:
            break
        b = min(float(B_BOOT), a + step_q)
        for side in ("f", "g"):
            rec = int_plan[side][j]
            Bc_use = C_T if abs(float(rec[0]) - 55.0) < 1e-6 else max(C_T, float(rec[0]) + ct_shift)
            w_s, mu_q, nf, ng, r_u, s_u = eval_plan_node(a, b, side, rec, force_Bc=Bc_use)
            p_s = p0_h5_exploratory(mu_q, p0_floor=p0_floor, p0_mult=p0_mult)
            mu_min = min(mu_min, mu_q)
            p0_max = max(p0_max, p_s)
            max_R = max(max_R, r_u)
            max_s = max(max_s, s_u)
            cw = cp = 0.0
            if Bc_use > C_T + 1e-9:
                for s2, Ns in (("f", nf), ("g", ng)):
                    u = Ns / Bc_use
                    ru = rho(u)
                    if ru <= 1e-290:
                        cw = 1e300
                        break
                    for k in range(n_sub):
                        tm = C_T + 0.1 * (k + 0.5)
                        if tm > Bc_use + 1e-9:
                            break
                        wt = (rho(u - tm / Bc_use) / ru) * (0.1 / tm)
                        cw += wt * bot_w[s2][k]
                        cp += wt * bot_p[s2][k]
                    for jj in range(j):
                        ja = C_MID + jj * step_q
                        jb = min(float(B_BOOT), ja + step_q)
                        if jb > Bc_use + 1e-9:
                            break
                        tm = 0.5 * (ja + jb)
                        wt = (rho(u - tm / Bc_use) / ru) * ((jb - ja) / tm)
                        cw += wt * W_int[s2][jj]
                        cp += wt * P_int[s2][jj]
            W_int[side][j] = w_s + cw
            P_int[side][j] = p_s + cp

    # 3. Exact 1D Nested-Suffix Pareto Knapsack
    bins_knap = [(C_T + 0.1 * k, C_T + 0.1 * (k + 1), bot_p["g"][k]) for k in range(n_sub)]
    p_lp_max = 0.0
    for j in range(n_int):
        a = C_MID + j * step_q
        if a >= float(B_BOOT) - 1e-9:
            break
        b = min(float(B_BOOT), a + step_q)
        if b <= B_LAST + 1e-9:
            bins_knap.append((a, b, P_int["g"][j]))
        else:
            p_lp_max = max(p_lp_max, P_int["g"][j])
    C_max = max(c for _, c in gates_opt)
    best_p = 0.0
    s_bins = sorted(bins_knap, key=lambda x: x[0], reverse=True)
    s_gates = sorted(gates_opt, key=lambda x: x[0], reverse=True)
    for has_lp in (0, 1):
        dp = {0: 0.0} if has_lp == 0 else {int(floor(2.0 * B_LAST)): p_lp_max}
        gi = 0
        for b_lo, b_hi, phi_b in s_bins:
            while gi < len(s_gates) and s_gates[gi][0] >= b_hi - 1e-9:
                cap_u = int(floor(2.0 * s_gates[gi][1]))
                dp = {s: v for s, v in dp.items() if s <= cap_u}
                gi += 1
            if not dp:
                break
            cur_cap = int(floor(2.0 * (s_gates[gi][1] if gi < len(s_gates) else C_max)))
            w_u = max(1, int(floor(2.0 * b_lo)))
            arr = [-1.0] * (cur_cap + 1)
            for s, v in dp.items():
                if s <= cur_cap and v > arr[s]:
                    arr[s] = v
            for s in range(cur_cap - w_u + 1):
                if arr[s] >= 0.0 and arr[s] + phi_b > arr[s + w_u]:
                    arr[s + w_u] = arr[s] + phi_b
            dp = {s: v for s, v in enumerate(arr) if v >= 0.0}
        while gi < len(s_gates):
            cap_u = int(floor(2.0 * s_gates[gi][1]))
            dp = {s: v for s, v in dp.items() if s <= cap_u}
            gi += 1
        if dp:
            best_p = max(best_p, max(dp.values()))

    phi_knap = best_p + omit_phi
    e_runs = 1.0 / max(1e-9, 1.0 - phi_knap)
    dw1 = omit_w
    for k in range(n_sub):
        tm = C_T + 0.1 * (k + 0.5)
        dw1 += (rho(u_b - tm / B_BOOT) / ru_b) * (0.1 / tm) * bot_w["g"][k]
    for j in range(n_int):
        ja = C_MID + j * step_q
        if ja >= float(B_BOOT) - 1e-9:
            break
        jb = min(float(B_BOOT), ja + step_q)
        tm = 0.5 * (ja + jb)
        dw1 += (rho(u_b - tm / B_BOOT) / ru_b) * ((jb - ja) / tm) * W_int["g"][j]
    two_dag_u = log2(2.0 * e_runs * dw1 / C_UNIT)
    two_boot_u = log2(2.0 * e_runs * (boot_ecm_ir + lll_amort) / boot_p_cap / C_UNIT)
    two_logs_u = log2(2.0**two_dag_u + 2.0**two_boot_u)
    span_desc = 2 * max_R + 1
    stride_desc_b0 = (span_desc + 63) & ~63  # 64B-aligned innermost stride (256 B) so ST64B never crosses rows
    desc_score_node_bytes = 2 * stride_desc_b0 * (span_desc**6) + (128 << 20)
    desc_emitter_bytes = (span_desc**5) * 8 + (1 << 32)
    return {
        "B_boot": B_BOOT,
        "B_last": B_LAST,
        "two_boot_u": two_boot_u,
        "two_dag_u": two_dag_u,
        "two_logs_u": two_logs_u,
        "phi_knap": phi_knap,
        "e_runs": e_runs,
        "boot_p_cap": boot_p_cap,
        "boot_det_union": det_union,
        "boot_ecm_ir": boot_ecm_ir,
        "omit_phi": omit_phi,
        "mu_min": round(mu_min, 4),
        "p0_max": round(p0_max, 6),
        "max_R": max_R,
        "max_sieve_bits": max_s,
        "bot_R_g_range": [min(bot_R["g"]), max(bot_R["g"])],
        "desc_score_node_log2_bytes": round(log2(desc_score_node_bytes), 4),
        "desc_emitter_log2_bytes": round(log2(desc_emitter_bytes), 4),
    }


def eval_desc_side_retention(Ni_raw, s, Bc_i, tf, ea, ecm_cal=0.85):
    """Public helper returning (ret_rat, p_sieve, cof_cell) from the exact 1-bit D3 convolution chain."""
    L_D = 1080
    Ni = max(32, min(L_D - 10, int(round(Ni_raw))))
    T0 = max(int(Bc_i), min(Ni, int(round(Ni * tf))))
    key = (Ni, int(s), int(Bc_i), T0, round(ea, 2), round(ecm_cal, 3))
    cached = _DESC_SIDE_CACHE.get(key)
    if cached is not None:
        return cached
    st = _get_desc_dists([int(s)])
    L_D, ECM_EDGES = st["L_D"], st["ECM_EDGES"]
    D_all, D_lt13, D_s_13, D_uns_13, BAND_D = st["D_all"], st["D_lt13"], st["D_s_13"], st["D_uns_13"], st["BAND_D"]
    sp_dot = math.sumprod
    u0 = max(0, Ni - T0)
    ds13, duns = D_s_13[int(s)], D_uns_13[int(s)]
    p_sieve = sp_dot(ds13[u0 : Ni + 1], duns[Ni - u0 :: -1] if Ni > u0 else duns[:1]) / D_all[Ni]
    cof_cell = p_sieve * (16660.0 + 310000.0 + 48000.0 + 64.0 * T0 * mulmod_ir_exact(T0))
    dist_s = _convolve_trunc(([0.0] * u0) + ds13[u0 : Ni + 1], D_lt13, Ni)
    b_max = min(int(Bc_i), T0 // 2)
    edges = [int(s)] + [e for e in ECM_EDGES if int(s) < e <= b_max]
    if edges[-1] < b_max:
        edges.append(b_max)
    m_each = 0.02 / max(1, len(edges) - 1)
    c_prev = T0
    for idx in range(len(edges) - 1):
        b_lo, b_hi = edges[idx], edges[idx + 1]
        da = BAND_D.get((b_lo, L_D))
        if da is None:
            da, _ = _band_dist_pure(float(b_lo), float(L_D), L_D)
            BAND_D[(b_lo, L_D)] = da
        u_a, u_b = max(0, Ni - c_prev), min(Ni, Ni - int(Bc_i))
        p_reach = sp_dot(dist_s[u_a : u_b + 1], da[Ni - u_a : Ni - u_b - 1 : -1] if Ni > u_b else da[Ni - u_a :: -1]) / D_all[Ni] if u_b >= u_a else 0.0
        M_j = max(1, c_prev // max(b_lo, 14))
        _, p1, mm, _, _ = _best_ecm_gate(b_hi, cal_factor=ecm_cal)
        nc = max(1, ceil(log(m_each / M_j) / log(1.0 - p1)))
        cof_cell += p_reach * nc * mm * mulmod_ir_exact(c_prev)
        bd = BAND_D.get((b_lo, b_hi))
        if bd is None:
            bd, _ = _band_dist_pure(float(b_lo), float(b_hi), L_D)
            BAND_D[(b_lo, b_hi)] = bd
        dist_s = _convolve_trunc(dist_s, bd, Ni)
        if ea > 0.0 and idx < len(edges) - 2:
            c_next = max(int(Bc_i), int(round(T0 - ea * (T0 - int(Bc_i)) * (idx + 1) / float(len(edges) - 1))))
            if c_next < c_prev:
                for u in range(max(0, Ni - c_next)):
                    dist_s[u] = 0.0
                c_prev = c_next
    b_end = edges[-1]
    if int(Bc_i) > b_end:
        bd = BAND_D.get((b_end, int(Bc_i)))
        if bd is None:
            bd, _ = _band_dist_pure(float(b_end), float(Bc_i), L_D)
            BAND_D[(b_end, int(Bc_i))] = bd
        dist_s = _convolve_trunc(dist_s, bd, Ni)
    dtail = BAND_D.get((int(Bc_i), L_D))
    if dtail is None:
        dtail, _ = _band_dist_pure(float(Bc_i), float(L_D), L_D)
        BAND_D[(int(Bc_i), L_D)] = dtail
    p_acc = 0.98 * (dist_s[Ni] * dtail[0]) / D_all[Ni]
    r_ref = rho(Ni / float(Bc_i))
    ret_rat = min(1.0, (p_acc / (0.98 * r_ref))) if r_ref > 1e-300 else 0.0
    out_v = (ret_rat, p_sieve, cof_cell)
    _DESC_SIDE_CACHE[key] = out_v
    return out_v


# 3. COMPLETE FIRST-PRINCIPLES 15-ROW LEDGER
def _interp1d(x, xs, ys):
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i])
            return ys[i] * (1.0 - t) + ys[i + 1] * t
    return ys[-1]


_BS_CACHE = {}


_BS_GF_CACHE = {}


def eval_bytescore_g(B_bits=64.5, ng_bits=460.0, slack_bits=82.4, delta_g=2.95, pmin_bits=19.0):
    """First-principles uint8_t STADDB mod-256 + 0x80 high-bit byte-score sieve model (step=0.25 b)."""
    key = (round(B_bits, 3), round(ng_bits, 2), round(slack_bits, 2), round(delta_g, 3), round(pmin_bits, 2))
    if key in _BS_CACHE:
        return _BS_CACHE[key]
    step, tilt = 0.25, 0.05
    gf_key = (round(B_bits, 3), round(delta_g, 3), round(pmin_bits, 2))
    if gf_key in _BS_GF_CACHE:
        cS, cMg, cMs, den, q_dist = _BS_GF_CACHE[gf_key]
    else:
        L = ceil(500.0 / step)
        W_S, W_Mg, W_Ms = [0.0] * (L + 1), [0.0] * (L + 1), [0.0] * (L + 1)
        N_S = N_Mg = N_Ms = 0.0
        for p in _primes_upto((1 << 14) - 1)[2:]:
            lp = log2(p)
            idx = round(lp / step)
            T = exp(tilt * idx * step - LN2 * lp)
            N_S += -log1p(-T)
            Z = T
            for a in range(1, L + 1):
                j = a * idx
                if j > L:
                    break
                W_S[j] += Z / a
                Z *= T
                if Z < 1e-25:
                    break
        for lo, hi, is_S in ((14.0, pmin_bits, True), (pmin_bits, B_bits, False)):
            hs = step / 4.0
            M = ceil((hi - lo) / hs)
            hs = (hi - lo) / M
            for m in range(M):
                lp = lo + (m + 0.5) * hs
                idx = round(lp / step)
                for e in range(1, 9):
                    q = e * idx
                    if q > L:
                        break
                    val = exp(e * tilt * idx * step - (e - 1) * LN2 * lp) * hs / (e * lp)
                    if val < 1e-25:
                        break
                    if is_S:
                        N_S += val
                        W_S[q] += val
                    else:
                        N_Mg += val
                        W_Mg[q] += val
                        sgn = -1.0 if (e % 2 == 0) else 1.0
                        N_Ms += sgn * val
                        W_Ms[q] += sgn * val
        cS = _exp_series(W_S, N_S, L)
        cMg = _exp_series(W_Mg, N_Mg, L)
        cMs = _exp_series(W_Ms, N_Ms, L)
        den = _exp_series([W_S[i] + W_Mg[i] for i in range(L + 1)], N_S + N_Mg, L)
        half = int(round((delta_g / 2.0) / step))
        ker = [1.0 / (2 * half + 1)] * (2 * half + 1)
        q_dist = {0: 1.0}
        for _ in range(12):
            nd = {}
            for pos, pr in q_dist.items():
                for o, kp in enumerate(ker):
                    np = pos + (o - half)
                    nd[np] = nd.get(np, 0.0) + pr * kp
            q_dist = nd
        _BS_GF_CACHE[gf_key] = (cS, cMg, cMs, den, q_dist)
    n = round(ng_bits / step)
    # Precompute cumulative sums for O(1) lookup (exact, 30x faster!)
    ps_ms = [0.0] * (n + 1)
    ps_mg = [0.0] * (n + 1)
    acc_ms = acc_mg = 0.0
    for r in range(n + 1):
        acc_ms += cS[r] * cMs[n - r]
        acc_mg += cS[r] * cMg[n - r]
        ps_ms[r] = acc_ms
        ps_mg[r] = acc_mg
    # Conservative +-0.25b slab-spread margin (>800x worst-case 0.000302b on g_{M1} = c*a^2 + b^2)
    s_ret = 0.0
    for q_off, qp in q_dist.items():
        a = min(n, floor((slack_bits - 0.25) / step) - q_off)
        if a >= 0:
            s_ret += qp * ps_ms[a]
    ret_g = s_ret / den[n]
    r0 = rho(ng_bits / B_bits)
    max_q = max(abs(k) for k in q_dist)
    sl_max_b = slack_bits + 0.25 + delta_g + max_q * step + 1.0
    n_t = max(1, int(ceil((sl_max_b - B_bits) / step)))
    t_rows = []
    for k in range(n_t):
        t = B_bits + (k + 0.5) * step
        n2 = round((ng_bits - t) / step)
        a_hi = min(n2, int(ceil((sl_max_b - t) / step)) + 2)
        pref = [0.0] * (a_hi + 1)
        acc2 = 0.0
        inv_d2 = (1.0 / t) * rho((ng_bits - t) / B_bits) * step / den[n2]
        for r in range(a_hi + 1):
            acc2 += cS[r] * cMg[n2 - r]
            pref[r] = acc2 * inv_d2
        t_rows.append((t, pref))
    fp_tot = 0.0
    for q_off, qp in q_dist.items():
        sl_eff = slack_bits + 0.25 + delta_g - q_off * step
        a0 = min(n, floor(sl_eff / step))
        sub_t = r0 * (ps_mg[a0] / den[n] if a0 >= 0 else 0.0)
        if sl_eff > B_bits:
            for t, pref in t_rows:
                if t >= sl_eff:
                    break
                a2 = min(len(pref) - 1, floor((sl_eff - t) / step))
                if a2 >= 0:
                    sub_t += pref[a2]
        fp_tot += qp * sub_t
    out = {"ret_g": ret_g, "fp_mult": fp_tot / r0, "delta_g": delta_g, "slack_bits": slack_bits}
    _BS_CACHE[key] = out
    return out


def compute_ledger(
    base_dir=None,
    B_override=None,
    C_t_override=None,
    use_db=True,
    lat_b2_extra=0.0,
    mont4_ir=210.0,
    lll_band2_cap=28.0e6,
    lll_boot_cap=1.4e9,
    minkowski_on=True,
    free_mr_boot_on=True,
    exact_stage4=True,
    cof_mult=1.0,
    p0_floor=0.001,
    p0_mult=1.0,
    desc_ecm_mult=1.0,
    ecm_cal=0.85,
    h3_cap_mult=1.0,
):
    data = load_data(base_dir)
    op = data["operating_point"]
    B_OP = op["lf"] if B_override is None else float(B_override)
    C_T = op["C_t"] if C_t_override is None else float(C_t_override)
    pq = data["pool_quad"]
    pool_hist, n_pts_jv, f_tr, aspect = pq["hist"], pq["n_pts_jv"], pq["f_trunc"], pq["aspect"]
    pj = data["pj_23719"]
    crt_list, ef_crt, eg_crt = pj["crt_bins"], pj["ef_bits"], pj["eg_bits"]
    det_G = 184832.0
    # 0-start byte-score sieve (Delta_g = 2.95, global threshold 128 counts = 377.6b, exact per-ng-bin GF!)
    delta_g = 2.95
    cut_g_bits = 128.0 * delta_g
    bs_by_b = {}
    for nb in range(380, 476):
        sl = nb - cut_g_bits
        if sl < 20.0:
            bs_by_b[nb] = (0.0, 0.0)
        else:
            r_bs = eval_bytescore_g(B_OP, ng_bits=float(nb), slack_bits=sl, delta_g=delta_g, pmin_bits=19.0)
            bs_by_b[nb] = (r_bs["ret_g"], r_bs["fp_mult"])
    PRIM_FRAC = 0.683542
    ALPHA_F, ALPHA_G = -0.995, -0.946

    by_bf, bg_marg = {}, {}
    for bf, bg, w in crt_list:
        by_bf.setdefault(bf, []).append((bg, w))
        bg_marg[bg] = bg_marg.get(bg, 0.0) + w
    u_kx = sorted({x[0] for x in pool_hist})
    u_ky = sorted({x[1] for x in pool_hist})
    u_bf = sorted({x[0] for x in crt_list})
    u_bg = sorted({x[1] for x in crt_list})
    bf_lists = [by_bf[bf] for bf in u_bf]
    rho_fn = rho_db if use_db else (lambda u, _b: rho(u))
    sp_dot = math.sumprod

    JV_INV = 1.5066  # 6*SE conservative bound from 1,000,000-pt pool_quad.json (frac_jv=0.666564, SE=0.000471)

    def fp_yield(lV):
        Vt = 2.0**lV
        frac_use = 1.0 / JV_INV
        Ra = ((Vt * 12.0 * 720.0 * det_G) / ((pi**6) * (aspect**6) * f_tr * frac_use)) ** (1.0 / 12.0)
        lr = log2(Ra)
        pf_m = {kx: [rho_fn((0.5 * kx + 48.0 * lr - 0.5 * bf + ef_crt + ALPHA_F) / B_OP, 0.5 * kx + 48.0 * lr) for bf in u_bf] for kx in u_kx}
        pg_m = {ky: {bg: rho_fn((0.5 * ky + 12.0 * lr - 0.5 * bg + eg_crt + ALPHA_G) / B_OP, 0.5 * ky + 12.0 * lr) for bg in u_bg} for ky in u_ky}
        rg_ky = {ky: bs_by_b[max(380, min(475, round(0.5 * ky + 12.0 * lr)))][0] for ky in u_ky}
        g_by_bf = {ky: [rg_ky[ky] * sum(w * pg_m[ky][bg] for bg, w in lst) for lst in bf_lists] for ky in u_ky}
        tot = nf_a = ng_a = 0.0
        for kx, ky, cnt in pool_hist:
            wc = cnt * sp_dot(pf_m[kx], g_by_bf[ky])
            tot += wc
            nf_a += wc * (0.5 * kx + 48.0 * lr)
            ng_a += wc * (0.5 * ky + 12.0 * lr)
        return Vt * PRIM_FRAC * (tot / n_pts_jv), nf_a / tot, ng_a / tot, Ra

    lU = log2_U_z6(B_OP, B_OP)
    lv_key = (str(base_dir), round(B_OP, 4), bool(use_db), delta_g)
    if lv_key in _LV_CACHE:
        lV, nfr, ngr, Ra, ec, eop, hop = _LV_CACHE[lv_key]
    else:
        nfr, ngr = op["nf_rel_raw"], op["ng_rel_raw"]
        lo, hi = 86.0, 90.0
        for p_it in range(2):
            ec, eop, hop = peel_EI_exact(B_OP, B_OP, nfr, ngr)
            targ = eop * (2.0**lU) * (2.0**0.005)
            if p_it == 1:
                lo, hi = lV - 0.02, lV + 0.02
            for _ in range(24 if p_it == 0 else 16):
                mid = 0.5 * (lo + hi)
                if fp_yield(mid)[0] >= targ:
                    hi = mid
                else:
                    lo = mid
            lV = hi
            _, nfr, ngr, Ra = fp_yield(lV)
        ec, eop, hop = peel_EI_exact(B_OP, B_OP, nfr, ngr)
        _LV_CACHE[lv_key] = (lV, nfr, ngr, Ra, ec, eop, hop)
    V_reg = 2.0**lV
    AU = lU + log2(eop) + 0.005
    lr = log2(Ra)

    # Band-2 harmonic integral (exact compiled clang Ir + certified LLL + 45-lattice discrete bnd_ov under H2)
    e3_tbl = data["e3_calibration"]
    xs = [r["logp"] for r in e3_tbl]
    ys_raw = [r["raw_ir"] for r in e3_tbl]
    ys_bnd = [r["bnd_ov"] for r in e3_tbl]
    ys_bld = [(r["bld_M_no_lll"] * 1e6 + lll_band2_cap) for r in e3_tbl]
    n_grid = 246
    d_lp = (B_OP - 41.0) / (n_grid - 1)
    lat_b2_s = lat_lll_s = bnd_hits_s = 0.0
    for i in range(n_grid):
        lp = 41.0 + i * d_lp
        lat_b2_s += (_interp1d(lp, xs, ys_raw) * 1.015 / lp) * d_lp
        bnd_hits_s += (_interp1d(lp, xs, ys_bnd) * 1.015 / lp) * d_lp
        lat_lll_s += 0.32 * ((2.0**lp) / lp) * (_interp1d(lp, xs, ys_bld) * 1.05) * d_lp
    lat_b2 = lat_b2_s * JV_INV + lat_b2_extra
    bnd_hits_cell = bnd_hits_s * JV_INV * 1.10  # +10% empirical discrete shell margin over 45-lattice fpylll mean
    lat_lll = lat_lll_s / V_reg

    # First-principles COF (exact per-ky-bin ret_g(ng) and fp_mult(ng)!)
    Cc_f = srt_cost(pbits(0, B_OP, 0.08), leaf=7)
    Cd_f = srt_cost(pbits(0, B_OP, 0.08), leaf=6)
    Ce_g = srt_cost(pbits(0, 19.0, 0.16), leaf=8, L=8, c_leaf=35100.0)
    pg_by_ky = {ky: sum(w * rho_fn((0.5 * ky + 12.0 * lr - 0.5 * bg + eg_crt + ALPHA_G) / B_OP, 0.5 * ky + 12.0 * lr) for bg, w in bg_marg.items()) for ky in u_ky}
    cof_prim = pg_fp_mean = pg_tot_w = ret_w_sum = fp_w_sum = 0.0
    for kx, ky, cnt in pool_hist:
        pg_c = pg_by_ky[ky]
        nb = max(380, min(475, round(0.5 * ky + 12.0 * lr)))
        rg_k, fm_k = bs_by_b[nb]
        f_srt = Cd_f if (0.5 * kx + 48.0 * lr) + 1.0 <= 384.0 else Cc_f
        cof_prim += cnt * pg_c * (fm_k * (8130.0 + Ce_g + 64.0) + rg_k * (16660.0 + f_srt + 64.0))
        pg_fp_mean += cnt * pg_c * fm_k
        pg_tot_w += cnt * pg_c
        ret_w_sum += cnt * pg_c * rg_k
        fp_w_sum += cnt * pg_c * fm_k
    cof_prim /= n_pts_jv
    pg_fp_mean /= n_pts_jv
    ret_g_pool_mean = ret_w_sum / max(1e-300, pg_tot_w)
    fp_mult_pool_mean = fp_w_sum / max(1e-300, pg_tot_w)
    cof_exact = cof_mult * (PRIM_FRAC * cof_prim + (1.0 - PRIM_FRAC) * (pg_fp_mean * 8130.0) + (2.0**AU / V_reg) * (2.0**23.45 + 2.0**22.12))

    # Exact O_h Minkowski geometry, 1.010x-dilated score[a_5][b_5..b_1][b_0] bounds & clipped scan_and_zero cost
    c_starts = [(-0.9485 + 0.663j), (1.066 + 1.0915j), (0.8825 + 0.4285j)]
    c_roots = []
    for z0 in c_starts:
        z = z0
        for _ in range(15):
            fv = sum(H_COEFFS[k] * (z**k) for k in range(7))
            dv = sum(k * H_COEFFS[k] * (z ** (k - 1)) for k in range(1, 7))
            z -= fv / dv
        c_roots.extend([z, z.conjugate()])
    Y_oh = [[sum(ZK_NUM[i][m] * (r**m) for m in range(6)) / 3.0 for r in c_roots] for i in range(6)]
    G_oh = [[sum((Y_oh[i][k] * Y_oh[j][k].conjugate()).real for k in range(6)) for j in range(6)] for i in range(6)]

    def _det_f(M):
        n = len(M)
        A = [row[:] for row in M]
        d = 1.0
        for k in range(n):
            piv = max(range(k, n), key=lambda r: abs(A[r][k]))
            if piv != k:
                A[k], A[piv] = A[piv], A[k]
                d = -d
            d *= A[k][k]
            for i in range(k + 1, n):
                f = A[i][k] / A[k][k]
                for j in range(k + 1, n):
                    A[i][j] -= f * A[k][j]
        return d

    def _inv_diag(M):
        n = len(M)
        A = [M[i][:] + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
        for c in range(n):
            piv = max(range(c, n), key=lambda r: abs(A[r][c]))
            A[c], A[piv] = A[piv], A[c]
            inv = 1.0 / A[c][c]
            A[c] = [x * inv for x in A[c]]
            for r in range(n):
                if r != c:
                    f = A[r][c]
                    A[r] = [A[r][j] - f * A[c][j] for j in range(2 * n)]
        return [A[i][n + i] for i in range(n)]

    G5_schur = [[G_oh[i][j] - G_oh[i][5] * G_oh[5][j] / G_oh[5][5] for j in range(5)] for i in range(5)]
    det_G5 = _det_f(G5_schur)
    g_inv_d = _inv_diag(G_oh)
    Ac, Bc_r = Ra * sqrt(0.85), Ra * aspect * sqrt(0.85)
    Va = (1.0 / 6.0) * (pi**3 / 6.0) * (Ac**6) / sqrt(det_G)
    Vb = 0.5 * (pi**3 / 6.0) * (Bc_r**6) / sqrt(det_G)
    N5 = (1.0 / 6.0) * (8.0 * pi**2 / 15.0) * (Ac**5) / sqrt(det_G5)

    # Guarded 1.035x untruncated E_12 arena (covers 45-lat max 2*delta_q = 0.0274 at p=2^64.5, Q=14) + 64B-aligned stride_b1
    GUARD = 1.035
    Rb = Ra * aspect
    max_a = [int(ceil(GUARD * Ra * sqrt(g_inv_d[k]))) for k in range(6)]
    max_b = [int(ceil(GUARD * Rb * sqrt(g_inv_d[k]))) for k in range(6)]
    span_a = [2 * m + 1 for m in max_a]
    span_b_half5 = [2 * m + 1 for m in max_b[:5]] + [max_b[5] + 1]
    stride_b1 = (span_b_half5[0] + 63) & ~63
    box_a5 = 1
    for s in span_a[:5]:
        box_a5 *= s
    slab_b_bytes = stride_b1
    for s in span_b_half5[1:]:
        slab_b_bytes *= s
    local_arena_bytes = span_a[5] * slab_b_bytes
    emitter_ram_bytes = (1 << 62) + box_a5 * 16 + (1 << 32)  # 2 cursor tables (interior + boundary shell)
    score_node_ram_bytes = local_arena_bytes + (128 << 20) + 115000 * 2

    # Exact untruncated E_12 scan_and_zero_ellipsoid_line_64b (22/26/11 insns) + zero_va_32x on E3 boundary shell
    L0_e12_avg = (231.0 * pi / 1024.0) * Rb / sqrt(G_oh[0][0])
    V_e12_ratio = JV_INV / f_tr
    n_blk_avg = (L0_e12_avg + 1.0 + 63.0) / 64.0
    saz_chord_ir = 22.0 + 0.5 * (n_blk_avg - 0.5) * 26.0 + 0.5 * 11.0
    saz_exact_cell = saz_chord_ir * (V_e12_ratio / L0_e12_avg)
    saz_charged = saz_exact_cell * 1.066  # +6.6% outer 4D loop, prologue/epilogue & cold-path pad
    zero_bnd_charged = bnd_hits_cell * (42.0 / 32.0) * 1.05 + bnd_hits_cell * 0.50  # zero_va_32x (+5%) + emit-tail pad
    init_scan = saz_charged + zero_bnd_charged

    # Band-1 apply (rep_lo, compiled apply_va_128x = 162/128 = 1.265625 Ir/hit) & total Stage-1/2 collection
    rep_lo = log(41.0 / 19.0) * (162.0 / 128.0 + 0.0600)
    tot_cell = rep_lo + lat_b2 + lat_lll + init_scan + cof_exact
    coll_u = lV + log2(tot_cell) - log2(C_UNIT)

    # Deterministic AM-GM supremum over untruncated E_12 (Ra, Rb) & 0-start zero-wraparound proof
    W_emb = [-(r**5) + r**4 - r**2 - 2.0 * r for r in c_roots]
    C_emb = [(U_BN + 1) * wk + 2.0 for wk in W_emb]
    max_g_coeff = max(abs(x) for x in C_emb)
    min_g_coeff = min(abs(x) for x in C_emb)
    sup_ng_bits = 6.0 * log2((max_g_coeff * (Ra**2) + Rb**2) / 6.0)
    inf_ng_bits = sum(log2(abs(x)) for x in C_emb)
    eps_slab_ub = (Ra**4) * (Rb**2) / (32.0 * min_g_coeff)
    slab_spread_ub = 6.0 * log2(1.0 / (1.0 - eps_slab_ub))
    k_max_sieved = floor(sup_ng_bits / 19.0)
    score_max_ub = floor(sup_ng_bits / delta_g) + ceil(0.5 * k_max_sieved)
    desc_score_max_ub = floor(510.0 / 3.5) + ceil(0.5 * floor(510.0 / 13.0))
    bytescore_wrap_ok = (score_max_ub < 256) and (desc_score_max_ub < 256) and (slab_spread_ub < 0.001)

    # Lists (Band-1 shard build)
    DC = 1.001 * 0.5 * (2.0 ** Q_pi(36.0) - 2.0 ** Q_pi(19.0))
    DD = 1.001 * 0.5 * (2.0 ** Q_pi(41.0) - 2.0 ** Q_pi(36.0))
    Bl = 1.001 * 0.5 * (2.0**64) / (64.0 * LN2 - 1.0)
    Bm = 1.001 * 0.5 * ((2.0**72) / (72.0 * LN2 - 1.0) - (2.0**64) / (64.0 * LN2 - 1.0))
    Bn = 1.001 * 0.5 * ((2.0**82) / (82.0 * LN2 - 1.0) - (2.0**72) / (72.0 * LN2 - 1.0))
    FJ = (DC + 1.0) * (6.33 * Vb * (125.0 / 27.0)) + (DD + 1.0) * (6.33 * Vb) + 4.75 * ((Bl * 2 * 423 * 256 + Bm * 2 * 12 * 32) * 8.0 + Bn * 2)
    t_sh, N_B = 1 << 23, 1 << 18
    FN = Va * (1e3 + 12 * log2(Va)) + Vb * (1e3 + 12 * log2(Vb)) + 16 * (1 << 37) + 1.035 * (t_sh + N_B) * Vb + t_sh * (4.4 * Va + 8.4 * N5) + 128.0 * t_sh * N5
    lists_u = log2((FJ + FN) / C_UNIT)

    # Stage-3 LA & GEN: UNMODIFIED Cavallar M_prod (ZERO rows dropped!) + Cauchy-Binet Gram M_prod^T D M_prod
    # Simultaneous 4-cap envelope audited programmatically against the zero-gap [2, 2^64.5] 2^22..2^27 ladder!
    h3c = data["h3_caps"]
    NC_CAP = h3c["NC_CAP"] * h3_cap_mult
    NR_CAP = h3c["NR_CAP"] * h3_cap_mult
    W_ROW = h3c["W_ROW"]
    K5_CAP = h3c["K5_CAP"]
    lad_all = data["h3_ladder_64_5"]
    lad_27 = [r for r in lad_all if r["log2_U"] == 27]
    h3_caps_ok = (
        len(lad_all) >= 6
        and all(r["mean_nc_U"] < h3c["NC_CAP"] and r["mean_nr_U"] < h3c["NR_CAP"] and r["max_w_tot"] < W_ROW for r in lad_all)
        and len(lad_27) == 1
        and lad_27[0]["max_nc_U"] < h3c["NC_CAP"]
        and lad_27[0]["max_nr_U"] < h3c["NR_CAP"]
        and lad_27[0]["max_k5"] < K5_CAP
        and lad_27[0]["min_nc"] >= 45
        and lad_27[0].get("max_abs_ab", 0) <= 2047
    )
    N_c = 2.0 ** (lU + log2(NC_CAP))
    N_r_unmod = 2.0 ** (lU + log2(NR_CAP))
    rc_ratio = NR_CAP / NC_CAP
    # Exact 5-SM chi-isotypic Z[zeta_3] 2-stage 3-bucket Schur-Complement BW:
    #   z_zeta3_row_combine_diag (HW-PMU 624.77 -> 656.0 Ir/row), z_zeta3_col_combine (HW-PMU 383.89 -> 416.0 Ir/col),
    #   bt_dot5_lazy_bw (HW-PMU 580.60 -> 608.0 Ir/col)
    d_sm = 5
    z3_row_ir = 656.0 * (mont4_ir / 210.0)
    z3_col_ir = 416.0 * (mont4_ir / 210.0)
    mac4_ir = mont4_ir + 75.0
    bt5_ir = 608.0 * (mont4_ir / 210.0)
    A_sp = rc_ratio * (2.0 * W_ROW * K5_CAP + z3_row_ir) + z3_col_ir
    A_krylov = A_sp + bt5_ir + 28.0
    cav_sm_ir = (2.0 ** (lU + log2(6.0e-6))) * d_sm * mac4_ir
    pre_ir = (
        cav_sm_ir
        + d_sm * N_r_unmod * (W_ROW * K5_CAP + z3_col_ir + mac4_ir)
        + (d_sm * d_sm) * N_r_unmod * mac4_ir
        + d_sm * N_c * (A_sp + 24.0)
        + (d_sm * d_sm + d_sm) * N_c * mac4_ir
        + N_r_unmod * (W_ROW * K5_CAP + z3_col_ir + d_sm * mac4_ir)
    )
    best_la = None
    for m_bw in (256, 384, 512, 640, 768, 1024):
        for n_bw in (24, 32, 40, 48):
            DU = (1.0 + 1.0 / 128.0) * N_c * (1.0 / m_bw + 1.0 / n_bw) + 6.0
            Br = N_c * (1.0 / m_bw + 1.0 / n_bw)
            Fl = DU / Br
            Fm = max(Br, (1.0 + 1.0 / 128.0) * N_c / n_bw + 4.0) / Br
            A_eval = A_sp + n_bw * mac4_ir + 270.0
            schur_ir = DU * d_sm * (n_bw * n_bw) * mac4_ir + (d_sm**3 + n_bw**3) * mac4_ir + n_bw * DU * d_sm * 1200.0
            Fn = A_krylov * (n_bw / m_bw + 1.0) * Fl + (1.0 / m_bw + 1.0 / n_bw) * A_eval * Fm
            Fo = (m_bw + n_bw) * 270.0
            la_v = log2((N_c * N_c * Fn + N_c * Fo + pre_ir + schur_ir + 3 * (2.0**80) + 2.0**78 + 2.0**20) / C_UNIT)
            gen_v = log2(4.0 * ((m_bw + n_bw) ** 3) * ceil(log2(DU)) * (ntt3_F(18.0 * DU) + 640.0 * DU) / C_UNIT)
            bv = log2(2.0**la_v + 2.0**gen_v)
            if best_la is None or bv < best_la[0]:
                Bs = ceil(n_bw / 8.0)
                Da = (
                    N_c * (512.0 * Bs + (2 * d_sm + n_bw + 2) * 32.0)
                    + 2.0 * N_r_unmod * W_ROW * 8.0
                    + N_r_unmod * (8.0 + n_bw * 32.0 + d_sm * 32.0)
                    + (2.0**55.04) * Bs + 65.0 * (2.0**53)
                )
                Db = (3.0 * (m_bw + n_bw) * m_bw + m_bw * n_bw) * DU * 32.0
                best_la = (bv, la_v, gen_v, m_bw, n_bw, log2(Da + Db), A_eval)
    _, la_u, gen_u, mbw, nbw, mem_la, A_eval_sel = best_la

    # Stage-4 (exact 1-bit first-principles evaluator over all 434 plan nodes + multi-factor union-bound Boot)
    if exact_stage4:
        st4_res = eval_stage4_live(
            B_OP, lU, eop, hop, ngr, C_T, data["stage4"],
            lll_boot_cap=lll_boot_cap, lll_desc_cap=lll_band2_cap,
            minkowski_on=minkowski_on, free_mr_boot_on=free_mr_boot_on,
            p0_floor=p0_floor, p0_mult=p0_mult, desc_ecm_mult=desc_ecm_mult, ecm_cal=ecm_cal,
        )
        two_logs_u = st4_res["two_logs_u"]
        e_runs = st4_res["e_runs"]
        boot_p_cap = st4_res["boot_p_cap"]
        desc_score_l2 = st4_res["desc_score_node_log2_bytes"]
        desc_emit_l2 = st4_res["desc_emitter_log2_bytes"]
    else:
        st4_sum = data["stage4"]["summary"]
        st4_res = st4_sum
        two_logs_u = st4_sum["two_logs_u"]
        e_runs = st4_sum["e_runs"]
        boot_p_cap = st4_sum["boot_p_cap"]
        desc_score_l2 = st4_sum["desc_score_node_log2_bytes"]
        desc_emit_l2 = st4_sum["desc_emitter_log2_bytes"]

    # Remaining 10 rows (first-principles formulas, incl. one-time boot zeroing of 2^16 physical score nodes + Stage-4 score node)
    N_fb = 1.25506 * (2.0**B_OP) / (B_OP * LN2)
    N_rels = 2.0**AU
    boot_zero_ir = (1 << 16) * ((score_node_ram_bytes / 256.0) * 10.0 + 115000.0 * 16.0) + (2.0 * 256.0 * (231**6) / 256.0) * 10.0
    chi_setup_ir = 2.0 * (N_fb * 65536.0 + N5 * 4096.0 + float(1 << 36)) + boot_zero_ir
    chi_setup_u = log2(chi_setup_ir / C_UNIT)

    fb_u = log2(N_fb) + 23.4 - log2(C_UNIT)
    Fz = ceil(B_OP - 6.0 + 0.53)
    gtree_u = log2(2.0 * sum((2.0 ** (B_OP - 6.0 + 0.53 - a - 1)) * (ntt3_F(2.0 ** (a + 1)) + 3.0 * (2.0 ** (a + 1))) for a in range(Fz)) / C_UNIT)
    L_r = ceil(AU)
    J_fg = ceil(pbits(0, B_OP, 0.24) / 64.0)
    ir_one_pass = (sum((N_rels / (2**j)) * (mul_F(14 * (2**j)) + 2.0 * mul_F(14 * (2**j), True)) for j in range(1, L_r + 1))
                   + max(1.0, J_fg / (14.0 * N_rels)) * 3.0 * mul_F(2.0 * 14.0 * N_rels) + N_rels * 50000.0)
    split_u = log2(4.0 * ceil(B_OP) * ir_one_pass / C_UNIT)
    canon_u = log2(N_rels * 6e3 + Va * 2e2 + Vb * 2e2) - log2(C_UNIT)
    sm_u = AU + log2(24 * (2 * 508) * (6 * 1685 + 400) + 12 * 508 * 1685 + 1e6) - log2(C_UNIT)
    cursor_reset_ir = (2.0**29) * float(box_a5) * 2.0 * 1.125  # both interior + boundary cursor tables
    misc_ir = (2.0**53 + 2.0**40 + 64.0 * N5 + 2.0 ** (AU + 30.4) + 2.0 ** (AU + 14.0) + cursor_reset_ir
               + 8.0 * N5 * 50.0 + log(B_OP / 41.0) * JV_INV * V_reg / 2041.0 * 28.0
               + N_B * (257552.0 + 8192.0 * Ce_g) + (1 << 50) * (Cc_f + Cd_f))
    misc_u = log2(misc_ir / C_UNIT)

    m12_ir = 75.0 * 286.0 + 6875.0
    verify_ir = 508.0 * m12_ir + 5000.0
    verify_u = log2(verify_ir / C_UNIT)
    cert_ir = 10000.0 * 30.0 * mont4_ir + 2.0 * verify_ir + float(1 << 55)
    cert_u = log2(cert_ir / C_UNIT)

    wrapper_ir = verify_ir + 16.0 * (6.0 * 12.0 * 254.0 * m12_ir) + 1.0e6 + (N_r_unmod + N_c * nbw) * 64.0
    wrapper_u = log2(wrapper_ir / C_UNIT)

    rows_comp = {
        "collection": coll_u,
        "chi_setup": chi_setup_u,
        "la": la_u,
        "gen": gen_u,
        "lists": lists_u,
        "two_logs": two_logs_u,
        "canon": canon_u,
        "sm": sm_u,
        "misc": misc_u,
        "fb": fb_u,
        "split": split_u,
        "gtree": gtree_u,
        "cert": cert_u,
        "verify": verify_u,
        "wrapper": wrapper_u,
    }
    exp_run_comp = log2(sum(2.0**v for v in rows_comp.values()))
    N_c_cap = ceil(NC_CAP * (2.0**lU))
    fail_terms = {
        "cauchy_binet_gram_and_bw": 5.0 * N_c_cap / float(2**64) + (2.0 * N_c_cap + d_sm) / float(R_BN - 1),
        "split_abort": (2.0**split_u) / (2.0**112 - 2.0**84 / C_UNIT),
        "unified_run_meter": (2.0**exp_run_comp) / (2.0**112),
        "miller_rabin_64r": (2.0**69) * (2.0**-128),
        "group_order_boot_and_sm": (8.0 + 2.0 * e_runs / boot_p_cap) / float(R_BN),
        "descent_fail_las_vegas": 0.0,
        "numerical_lll_certified_exact": 0.0,
    }
    succ_exact = 1.0 - sum(fail_terms.values())
    decl = data["declared"]
    B_rat = Fraction(f"{decl['succ_decl']:.6f}")
    K_gate = decl["K_gate"]
    gate_ok = (Fraction(K_gate, 1 << 64) * B_rat >= Fraction(39, 100)) and (Fraction(K_gate - 1, 1 << 64) * B_rat < Fraction(39, 100))
    claim_comp = log2(1.0 + float(Fraction(K_gate, 1 << 64)) * (2.0**exp_run_comp))

    rows_parity = {k: (decl["rows"][k] >= rows_comp[k] - 1e-9) for k in rows_comp}
    all_rows_ok = all(rows_parity.values())
    claim_ok = decl["claim_decl"] >= claim_comp
    em_l2 = log2(emitter_ram_bytes)
    sc_l2 = log2(score_node_ram_bytes)
    s_decl = decl.get("storage_max_log2_bytes", {})
    s_actual = {
        "emitter_node": em_l2,
        "score_node": sc_l2,
        "la_owner_node": mem_la,
        "descent_score_node_max": desc_score_l2,
        "descent_emitter_node_max": desc_emit_l2,
    }
    all_below_63 = all(v < 63.0 for v in s_actual.values())
    all_within_decl = all(s_actual[k] <= float(s_decl[k]) for k in s_actual) if s_decl else True
    storage_ok = all_below_63 and all_within_decl

    return {
        "ok": all_rows_ok and claim_ok and gate_ok and (succ_exact >= decl["succ_decl"]) and storage_ok and bytescore_wrap_ok and h3_caps_ok,
        "log2_V": round(lV, 6),
        "log2_U": round(lU, 6),
        "exc_crit": round(ec, 6),
        "exc_op": round(eop, 6),
        "peel_h": round(hop, 6),
        "tot_cell": round(tot_cell, 5),
        "bytescore_g_audit": {
            "mode": "0_start_clipped_E12_scan_and_zero_plus_bnd_zero_va",
            "delta_g": delta_g,
            "global_cut_bits": round(cut_g_bits, 2),
            "ret_g_comp": round(ret_g_pool_mean, 6),
            "fp_mult_comp": round(fp_mult_pool_mean, 4),
            "sup_ng_bits_amgm": round(sup_ng_bits, 2),
            "inf_ng_bits_nonzero_a": round(inf_ng_bits, 2),
            "slab_spread_bits_ub": float(f"{slab_spread_ub:.2e}"),
            "arena_guard_factor": GUARD,
            "stride_b1_bytes": stride_b1,
            "L0_e12_avg_bytes": round(L0_e12_avg, 2),
            "V_e12_over_V_reg": round(V_e12_ratio, 4),
            "saz_exact_ir_per_cell": round(saz_exact_cell, 5),
            "saz_charged_ir_per_cell": round(saz_charged, 5),
            "bnd_hits_per_cell_ub": round(bnd_hits_cell, 5),
            "zero_bnd_charged_ir_per_cell": round(zero_bnd_charged, 5),
            "init_scan_total_ir_per_cell": round(init_scan, 5),
            "score_max_ub": score_max_ub,
            "desc_score_max_ub": desc_score_max_ub,
            "zero_wraparound_proved": bytescore_wrap_ok,
        },
        "h3_caps_audit": {
            "NC_CAP": NC_CAP,
            "NR_CAP": NR_CAP,
            "W_ROW": W_ROW,
            "K5_CAP": K5_CAP,
            "all4_caps_dominate_6scale_means_and_27_10seeds": h3_caps_ok,
        },
        "per_cell": {
            "rep_lo": round(rep_lo, 5),
            "lat_b2": round(lat_b2, 5),
            "lat_lll": round(lat_lll, 5),
            "scan_and_zero_clipped": round(init_scan, 5),
            "cof": round(cof_exact, 5),
        },
        "bw": [mbw, nbw],
        "stage3_rows_dropped": 0,
        "schur_bw_ir_per_col": {"A_sp": round(A_sp, 2), "bt5_dense": round(bt5_ir, 2), "A_krylov": round(A_krylov, 2), "A_eval": round(A_eval_sel, 2)},
        "storage_log2_bytes": {
            "emitter_node": round(em_l2, 4),
            "score_node": round(sc_l2, 4),
            "la_owner_node": round(mem_la, 4),
            "descent_score_node_max": desc_score_l2,
            "descent_emitter_node_max": desc_emit_l2,
            "declared_upper_bounds": s_decl,
            "all_below_63": all_below_63,
            "all_le_declared_bounds": all_within_decl,
            "cursor_entries": box_a5,
            "n_score_nodes_log2": round(log2(N5), 4),
        },
        "stage4": {k: v for k, v in st4_res.items() if k != "eval_side_1b_helper"},
        "rows_comp": {k: round(v, 9) for k, v in rows_comp.items()},
        "rows_decl": decl["rows"],
        "all_rows_decl_ge_comp": all_rows_ok,
        "exp_run_comp": round(exp_run_comp, 9),
        "exp_run_decl": decl["exp_run"],
        "succ_exact": round(succ_exact, 10),
        "succ_decl": decl["succ_decl"],
        "K_gate": K_gate,
        "gate_exact_ok": gate_ok,
        "claim_comp": round(claim_comp, 9),
        "claim_decl": decl["claim_decl"],
        "claim_decl_ge_comp": claim_ok,
    }


def run_sensitivity(base_dir=None):
    base = compute_ledger(base_dir=base_dir, exact_stage4=True)
    cases = [
        ("baseline_shipped", {"exact_stage4": False}),
        ("plain_dickman_rho", {"use_db": False, "exact_stage4": False}),
        ("C_t_54_5_conservative", {"C_t_override": 54.5, "exact_stage4": True}),
        ("lat_b2_plus_0.5_ir", {"lat_b2_extra": 0.5, "exact_stage4": False}),
        ("lat_b2_plus_1.0_ir", {"lat_b2_extra": 1.0, "exact_stage4": False}),
        ("cof_2x_higher", {"cof_mult": 2.0, "exact_stage4": False}),
        ("h3_caps_2x_higher", {"h3_cap_mult": 2.0, "exact_stage4": False}),
        ("lll_fallback_10pct", {"lll_band2_cap": 51.34e6, "lll_boot_cap": 5.10e9, "exact_stage4": True}),
        ("p0_2x_higher", {"p0_mult": 2.0, "exact_stage4": True}),
        ("ecm_cal_0_70", {"ecm_cal": 0.70, "exact_stage4": True}),
        ("desc_ecm_2x_higher", {"desc_ecm_mult": 2.0, "exact_stage4": True}),
    ]
    out = {}
    for name, kw in cases:
        res = compute_ledger(base_dir=base_dir, **kw)
        out[name] = {
            "claim_comp": res["claim_comp"],
            "delta_bits": round(res["claim_comp"] - base["claim_comp"], 6),
        }
    return {"ok": True, "cases": out}


def run_ablation(base_dir=None):
    """Independent ablation of all 4 architectural pillars (every toggle strictly worsens claim)."""
    base = compute_ledger(base_dir=base_dir, exact_stage4=True)
    # 1. Pillar 1 off: Bareiss LLL (293.36M Band-2, 41.0B Boot) instead of Certified Pure-Int Homotopy (28M / 1.4B)
    p1_off = compute_ledger(base_dir=base_dir, lll_band2_cap=293.36e6, lll_boot_cap=41.0e9, exact_stage4=True)
    # 2. Pillar 2 off: +0.85 Ir/cell (reverting single-hop flat-b linear E3 back to 2-hop/overhead)
    p2_off = compute_ledger(base_dir=base_dir, lat_b2_extra=0.85, exact_stage4=False)
    # 3. Pillar 3 off: Reverting operating point from (64.5, 64.5) to (63.5, 63.5) and mont4 210 -> 286 Ir
    p3_off = compute_ledger(base_dir=base_dir, B_override=63.5, C_t_override=54.4, mont4_ir=286.0, exact_stage4=True)
    # 4. Pillar 4 off: Plain LLL descent (nf0=372, ng0=463) + expensive SIQS boot instead of Minkowski + Free-MR Boot
    p4_off = compute_ledger(base_dir=base_dir, minkowski_on=False, free_mr_boot_on=False, exact_stage4=True)

    states = {
        "shipped_all_4_pillars_on": base["claim_comp"],
        "pillar1_certified_lll_off": p1_off["claim_comp"],
        "pillar2_flat_b_e3_off": p2_off["claim_comp"],
        "pillar3_op64_5_mont4_off": p3_off["claim_comp"],
        "pillar4_minkowski_freemer_off": p4_off["claim_comp"],
    }
    monotone_ok = all(states[k] > states["shipped_all_4_pillars_on"] for k in states if k != "shipped_all_4_pillars_on")
    return {
        "ok": monotone_ok,
        "all_pillars_strictly_improve": monotone_ok,
        "claims": {k: round(v, 6) for k, v in states.items()},
        "deltas_bits": {k: round(v - states["shipped_all_4_pillars_on"], 6) for k, v in states.items()},
    }
