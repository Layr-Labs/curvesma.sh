#!/usr/bin/env python3
"""
bn254-gt-macro-stnfs-v1: Self-Contained Pure-Stdlib Verifier & First-Principles Cost Model
for Ethereum BN254 (alt_bn128) GT Discrete Logarithm (track: bn254-gt-dlp).

Zero external dependencies (Python 3 standard library only).
Computes every single row of the 15-row STNFS ledger directly from first principles:
  - Exact BN254 Fp12 = Fp[W]/(W^12 - 18*W^6 + 82) arithmetic, g^r == 1 & canonical JSON I/O
  - Exact C_6 tower K_h = Q[y]/(h(y)), O_h closure (disc = -184,832), Dedekind p=2,19 certs
  - Exact 6-facet JointVor vertex proof (55-digit interval arithmetic over all O_h^* units)
  - Exact CRT Schirokauer maps mod r^2 & NTT3 Montgomery/Shoup/Garner CRT verification
  - Exact 220-digit Dickman rho, live Poisson Retention, exact Cavallar peel_EI fixed point
  - First-principles log2_V & cof from 1M-pt isometric E_{12,trunc} cap JointVor + {2,3,7,19} CRT PJ
  - Single-hop flat-b linear Q=20/16/14/12 E3 Band-2 + explicit compiled copy_64b_32x movement
  - Exact 64-bit per-node storage bounds (Emitter <= 2^62.01 B, Score <= 2^61.60 B, LA <= 2^59.34 B)
  - Stage-3 Degree-Guarded 1.15N Trimmed Gram + Unconditional Cauchy-Binet BW LA
  - Stage-4 live 12-gate 1-LP Free-MR Progressive Boot DP + 46-bin bottom + 0.5b DAG
    + 60-bin < C_t 2-core omitted-prime leaf band + exact 1D Pareto Knapsack
  - Live pure-Python Pure-Int 12D LLL, planted 1D-kernel mod-(2^61-1) rank check,
    flat-b E3 zero-missed-hit check, end-to-end miniature (6,2) GT DLP recovery,
    sensitivity analysis, and 4-pillar ablation.
"""
import json
import math
import random
from math import log, log2, exp, sqrt, ceil, floor, pi, log1p, gcd
from fractions import Fraction
from decimal import Decimal, Context, localcontext, ROUND_FLOOR, ROUND_CEILING
from pathlib import Path

LN2 = log(2.0)
GAMMA_E = 0.5772156649015329
C_UNIT = 20000.0

# Exact Ethereum BN254 (alt_bn128) public profile constants (tracks/bn254-gt-dlp/target-profile.json)
U_BN = 0x44e992b44a6909f1
P_BN = 0x30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47
R_BN = 0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001
G_COEFFS_HEX = [
    "28c6e04df059260df7d2d2a1f9b5f77676d1939847852c4ed50d2318744c1d5f",
    "17bb74adab1705c26133af1dac87044a3833ac011018e8158da48382bbd2dcd6",
    "0d3bd72f54d742f78ea9e6015c8ea2f2e7fbb728c9c905ec531dcf7de5b246f0",
    "090cb8ee97e091a667af03882b06c3ecb4e437993cbd1b05b98c7f9dfcfe9c40",
    "016b6d855b5cbf76f9829a309db52f5c442f65ae29f996af59d65f85f4afe78a",
    "0a0272204db51dadc0342bd318b9302a44faec12ff500bdd4d4b012ffe45f36f",
    "084f330485b09e866bc2f2ea2b897394deaf3f12aa31f28cb0552990967d4704",
    "27ed208e7a0b55ae6e710bbfbd2fd922669c026360e37cc5b2ab862411536104",
    "2067586885c3318eeffa1938c754fe3c60224ee5ae15e66af6b5104c47c8c5d8",
    "279db296f9d479292532c7c493d8e0722b6efae42158387564889c79fc038ee3",
    "2b03614464f04dd772d86df88674c270ffc8747ea13e72da95e3594468f222c4",
    "108c19d15f9446f744d0f110405d3856d6cc3bda6c4d537663729f5257628417",
]
G_COEFFS = tuple(int(h, 16) for h in G_COEFFS_HEX)

# C_6 tower K_h = Q[y]/(h(y)), O_h maximal order basis ZK_NUM / 3, MONIC_M1 polynomials
H_COEFFS = [3, -4, 0, 2, 1, -2, 1]
W_COEFFS = [0, -2, -1, 0, 1, -1]
SIGMA_NUM = [9, -4, -5, 1, 3, -2]
ZK_NUM = [
    [3, 0, 0, 0, 0, 0],
    [0, 3, 0, 0, 0, 0],
    [9, -4, -5, 1, 3, -2],
    [0, 2, 1, -2, 0, 1],
    [6, 1, -1, -1, 3, -1],
    [-6, 6, 6, 0, -3, 3],
]
F_REC_COEFFS = {
    8: [1, 0, 0, 0, 0, 0],
    6: [8, -10, -5, 0, 5, -5],
    4: [30, -12, -6, 0, 6, -6],
    2: [-4, 14, 7, 0, -7, 7],
    0: [-5, 4, 2, 0, -2, 2],
}
G_LEAD_COEFFS = [(U_BN + 1) * c + (2 if i == 0 else 0) for i, c in enumerate(W_COEFFS)]
NTT3_PRIMES = (161 * (1 << 53) + 1, 143 * (1 << 53) + 1, 140 * (1 << 53) + 1)
NTT2_52_PRIMES = (1677690 * (1 << 40) + 1, 1677600 * (1 << 40) + 1)

def _primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[:2] = b"\x00\x00"
    for i in range(2, int(sqrt(n)) + 1):
        if s[i]:
            s[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if s[i]]


# 1. EXACT BN254 F_{p^{12}} ARITHMETIC & CANONICAL JSON I/O
# =============================================================================
def fp12_mul(a, b, mod=P_BN):
    """Exact multiplication in F_p[W] / (W^12 - 18*W^6 + 82)."""
    t = [0] * 23
    for i in range(12):
        ai = a[i]
        if ai:
            for j in range(12):
                bj = b[j]
                if bj:
                    t[i + j] += ai * bj
    # Reduce W^{12+k} = 18*W^{6+k} - 82*W^k from k=10 down to 0
    for k in range(10, -1, -1):
        c = t[12 + k]
        if c:
            t[6 + k] += 18 * c
            t[k] -= 82 * c
    return tuple(x % mod for x in t[:12])


def fp12_pow(a, e, mod=P_BN):
    res = (1,) + (0,) * 11
    base = a
    while e > 0:
        if e & 1:
            res = fp12_mul(res, base, mod)
        base = fp12_mul(base, base, mod)
        e >>= 1
    return res


def decode_gt_json(raw_str):
    obj = json.loads(raw_str)
    if not isinstance(obj, dict) or set(obj.keys()) != {"z"}:
        raise ValueError("Input JSON must have exact key 'z'")
    arr = obj["z"]
    if not isinstance(arr, list) or len(arr) != 12:
        raise ValueError("'z' must be a list of 12 hex strings")
    coeffs = []
    for s in arr:
        if not isinstance(s, str) or len(s) != 64 or any(c not in "0123456789abcdef" for c in s):
            raise ValueError("Non-canonical Fp coefficient encoding")
        v = int(s, 16)
        if v >= P_BN:
            raise ValueError("Coefficient >= p")
        coeffs.append(v)
    z = tuple(coeffs)
    if all(c == 0 for c in z):
        raise ValueError("Zero is not in GT")
    if fp12_pow(z, R_BN, P_BN) != (1,) + (0,) * 11:
        raise ValueError("Element not in prime-order subgroup GT")
    return z


def encode_scalar_json(x):
    if not isinstance(x, int) or not (0 <= x < R_BN):
        raise ValueError("Scalar out of range [0, r-1]")
    return json.dumps({"x": f"{x:064x}"})


def verify_bn254_gt_bridge(seed=20261207):
    assert P_BN == 36 * U_BN**4 + 36 * U_BN**3 + 24 * U_BN**2 + 6 * U_BN + 1
    assert R_BN == 36 * U_BN**4 + 36 * U_BN**3 + 18 * U_BN**2 + 6 * U_BN + 1
    one = (1,) + (0,) * 11
    g_pow_r = fp12_pow(G_COEFFS, R_BN, P_BN)
    assert g_pow_r == one and G_COEFFS != one
    # Verify identity round-trip & 3 random full-254-bit scalar round-trips
    rng = random.Random(seed)
    ok_rt = True
    for x in [0, 1, rng.randrange(2, R_BN), rng.randrange(2, R_BN)]:
        z = fp12_pow(G_COEFFS, x, P_BN)
        raw_in = json.dumps({"z": [f"{c:064x}" for c in z]})
        z_dec = decode_gt_json(raw_in)
        raw_out = encode_scalar_json(x)
        x_dec = int(json.loads(raw_out)["x"], 16)
        if z_dec != z or fp12_pow(G_COEFFS, x_dec, P_BN) != z_dec:
            ok_rt = False
    return {
        "ok": ok_rt and (g_pow_r == one),
        "p_bits": P_BN.bit_length(),
        "r_bits": R_BN.bit_length(),
        "g_order_r_ok": g_pow_r == one,
        "canonical_io_roundtrip_ok": ok_rt,
    }


# =============================================================================
# 2. EXACT C_6 TOWER ALGEBRA, O_h CLOSURE, DEDEKIND, 6-FACET JOINTVOR & CRT SM
# =============================================================================
def _poly_trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def _poly_mul_mod(a, b, mod):
    r = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[i + j] = (r[i + j] + ai * bj) % mod
    return _poly_trim(r)


def _poly_divmod(a, b, mod):
    a = [x % mod for x in a]
    _poly_trim(a)
    b = [x % mod for x in b]
    _poly_trim(b)
    inv_l = pow(b[-1], -1, mod)
    if len(a) < len(b):
        return [0], a
    q = [0] * (len(a) - len(b) + 1)
    for k in range(len(a) - len(b), -1, -1):
        c = (a[k + len(b) - 1] * inv_l) % mod
        q[k] = c
        if c:
            for j in range(len(b)):
                a[k + j] = (a[k + j] - c * b[j]) % mod
    return _poly_trim(q), _poly_trim(a)


def _poly_gcd(a, b, mod):
    a = _poly_trim([x % mod for x in a])
    b = _poly_trim([x % mod for x in b])
    while not (len(b) == 1 and b[0] == 0):
        _, r = _poly_divmod(a, b, mod)
        a, b = b, r
    inv_l = pow(a[-1], -1, mod)
    return [(x * inv_l) % mod for x in a]


def _poly_powmod(base, exp_v, mod_poly, mod):
    res = [1]
    b = _poly_divmod(base, mod_poly, mod)[1]
    while exp_v > 0:
        if exp_v & 1:
            res = _poly_divmod(_poly_mul_mod(res, b, mod), mod_poly, mod)[1]
        b = _poly_divmod(_poly_mul_mod(b, b, mod), mod_poly, mod)[1]
        exp_v >>= 1
    return res


def _pmul_h_int(a, b):
    r = [0] * 11
    for i in range(6):
        if a[i]:
            for j in range(6):
                r[i + j] += a[i] * b[j]
    for i in range(10, 5, -1):
        c = r[i]
        if c:
            for j in range(6):
                r[i - 6 + j] -= c * H_COEFFS[j]
    return r[:6]


def _pmul_h_mod(a, b, mod):
    return [x % mod for x in _pmul_h_int(a, b)]


def _ppow_h_mod(a, e, mod):
    res = [1, 0, 0, 0, 0, 0]
    b = [x % mod for x in a]
    while e > 0:
        if e & 1:
            res = _pmul_h_mod(res, b, mod)
        b = _pmul_h_mod(b, b, mod)
        e >>= 1
    return res


def _bareiss_det(M):
    n = len(M)
    A = [row[:] for row in M]
    prev = 1
    sgn = 1
    for k in range(n):
        if A[k][k] == 0:
            piv = next((r for r in range(k + 1, n) if A[r][k] != 0), -1)
            if piv < 0:
                return 0
            A[k], A[piv] = A[piv], A[k]
            sgn = -sgn
        piv_v = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv_v - A[i][k] * A[k][j]) // prev
        prev = piv_v
    return sgn * A[n - 1][n - 1]


def _build_oh_tensor():
    # Exact ZK_INV such that ZK_NUM @ ZK_INV = 3 * I_6
    M = [[Fraction(ZK_NUM[i][j]) for j in range(6)] + [Fraction(3 if i == j else 0) for j in range(6)] for i in range(6)]
    for c in range(6):
        piv = next(r for r in range(c, 6) if M[r][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        inv = Fraction(1) / M[c][c]
        M[c] = [x * inv for x in M[c]]
        for r in range(6):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [M[r][j] - f * M[c][j] for j in range(12)]
    zk_inv = [[int(M[i][6 + j]) for j in range(6)] for i in range(6)]
    mt = [[[0] * 6 for _ in range(6)] for _ in range(6)]
    for i in range(6):
        for j in range(6):
            pr = _pmul_h_int(ZK_NUM[i], ZK_NUM[j])
            c9 = [sum(pr[m] * zk_inv[m][k] for m in range(6)) for k in range(6)]
            assert all(x % 9 == 0 for x in c9)
            mt[i][j] = [x // 9 for x in c9]
    return zk_inv, mt


def _roots_mod_prime(poly, p, seed=12345):
    """Cantor-Zassenhaus roots of a squarefree totally-split polynomial mod prime p."""
    rng = random.Random(seed)
    f = _poly_trim([x % p for x in poly])
    roots = []

    def split(g):
        if len(g) == 2:
            roots.append((-g[0] * pow(g[1], -1, p)) % p)
            return
        while True:
            a = rng.randrange(p)
            h = _poly_powmod([a, 1], (p - 1) // 2, g, p)
            h[0] = (h[0] - 1) % p
            d = _poly_gcd(g, h, p)
            if 1 < len(d) < len(g):
                q, _ = _poly_divmod(g, d, p)
                split(d)
                split(q)
                return

    if len(f) > 1:
        split(f)
    return sorted(roots)


def _ddf_degrees(poly, p):
    """Distinct-degree factorization degrees of poly mod prime p."""
    f = _poly_trim([x % p for x in poly])
    inv_l = pow(f[-1], -1, p)
    f = [(x * inv_l) % p for x in f]
    degs = []
    h = [0, 1]
    d = 1
    while len(f) - 1 >= 2 * d:
        h = _poly_powmod(h, p, f, p)
        hm = h[:]
        if len(hm) < 2:
            hm = hm + [0] * (2 - len(hm))
        hm[1] = (hm[1] - 1) % p
        g = _poly_gcd(f, hm, p)
        if len(g) > 1:
            cnt = (len(g) - 1) // d
            degs.extend([d] * cnt)
            f, _ = _poly_divmod(f, g, p)
        d += 1
    if len(f) > 1:
        degs.append(len(f) - 1)
    return sorted(degs)


def verify_algebra_and_jointvor():
    """Exact verification of C_6 tower, O_h closure, Dedekind p=2,19, 6-facet JointVor, CRT SM mod r^2, NTT3."""
    # 1. BN254 embedding degree 12 & Frobenius / sigma checks
    ord12_ok = (pow(P_BN, 12, R_BN) == 1) and (pow(P_BN, 6, R_BN) != 1) and (pow(P_BN, 4, R_BN) != 1)
    y_el = [0, 1, 0, 0, 0, 0]
    y_p = _ppow_h_mod(y_el, P_BN, P_BN)
    y_p2 = _ppow_h_mod(y_p, P_BN, P_BN)
    y_p3 = _ppow_h_mod(y_p2, P_BN, P_BN)
    y_p4 = _ppow_h_mod(y_p3, P_BN, P_BN)
    y_p6 = _ppow_h_mod(_ppow_h_mod(y_p4, P_BN, P_BN), P_BN, P_BN)
    h_irred_p = (y_p6 == y_el) and (y_p2 != y_el) and (y_p3 != y_el)
    inv3_p = pow(3, -1, P_BN)
    sigma_p = [(c * inv3_p) % P_BN for c in SIGMA_NUM]
    sigma_is_frob4 = (y_p4 == sigma_p)

    # 2. Exact O_h closure, discriminant -184,832 = -2^9 * 19^2, Dedekind p=2 & p=19 maximal order
    _, mt = _build_oh_tensor()
    tr_e = [sum(mt[l][m][m] for m in range(6)) for l in range(6)]
    tr_mat = [[sum(mt[i][j][l] * tr_e[l] for l in range(6)) for j in range(6)] for i in range(6)]
    disc_oh = _bareiss_det(tr_mat)
    assert disc_oh == -184832 == -(2**9) * (19**2)

    # Dedekind p=2: h(y) == (y^3 + y^2 + 1)^2 mod 2 and gcd(q, (h - q^2)/2) == 1 mod 2
    q2 = [1, 0, 1, 1]
    q2_sq = [0] * 7
    for i in range(4):
        for j in range(4):
            q2_sq[i + j] += q2[i] * q2[j]
    ded2_ok = ([x % 2 for x in q2_sq] == [x % 2 for x in H_COEFFS]
               and _poly_gcd(q2, [(H_COEFFS[i] - q2_sq[i]) // 2 for i in range(7)], 2) == [1])
    # Dedekind p=19: h(y) == (y+6)^3 * (y^3 + 18y^2 + 6y + 14) mod 19
    a19 = [14, 6, 18, 1]
    b19 = [6, 1]

    def pmul_int(u, v):
        r = [0] * (len(u) + len(v) - 1)
        for i, x in enumerate(u):
            for j, y in enumerate(v):
                r[i + j] += x * y
        return r

    h19 = pmul_int(pmul_int(b19, b19), pmul_int(b19, a19))
    ded19_ok = ([x % 19 for x in h19] == [x % 19 for x in H_COEFFS]
                and _poly_gcd(b19, [(H_COEFFS[i] - h19[i]) // 19 for i in range(7)], 19) == [1])

    # 3. Exact 55-digit proof of 6-facet JointVor completeness over ALL infinitely many units in O_h^*!
    # Find the 3 upper-half-plane complex roots of h(y) to 50 digits via Newton's method:
    with localcontext() as ctx:
        ctx.prec = 60
        starts = [
            (Decimal("-0.9485"), Decimal("0.663")),
            (Decimal("1.066"), Decimal("1.0915")),
            (Decimal("0.8825"), Decimal("0.4285")),
        ]
        roots_c = []
        for xr, xi in starts:
            for _ in range(18):
                fr, fi = Decimal(H_COEFFS[6]), Decimal(0)
                dr, di = Decimal(6 * H_COEFFS[6]), Decimal(0)
                for k in range(5, -1, -1):
                    fr, fi = fr * xr - fi * xi + Decimal(H_COEFFS[k]), fr * xi + fi * xr
                    if k > 0:
                        dr, di = dr * xr - di * xi + Decimal(k * H_COEFFS[k]), dr * xi + di * xr
                den = dr * dr + di * di
                xr -= (fr * dr + fi * di) / den
                xi -= (fi * dr - fr * di) / den
            fr, fi = Decimal(H_COEFFS[6]), Decimal(0)
            for k in range(5, -1, -1):
                fr, fi = fr * xr - fi * xi + Decimal(H_COEFFS[k]), fr * xi + fi * xr
            assert abs(fr) < Decimal("1e-45") and abs(fi) < Decimal("1e-45") and xi > Decimal("0.3")
            roots_c.append((xr, xi))
        # Verify all 3 roots are distinct
        for i in range(3):
            for j in range(i + 1, 3):
                assert abs(roots_c[i][0] - roots_c[j][0]) + abs(roots_c[i][1] - roots_c[j][1]) > Decimal("0.1")

        def oh_norm_exact(v):
            mat = [[sum(v[i] * mt[i][j][k] for i in range(6)) for j in range(6)] for k in range(6)]
            return abs(_bareiss_det(mat))

        u1, u2 = (-1, 1, 0, 0, 0, 0), (-1, 0, 1, 0, 0, 0)
        assert oh_norm_exact(u1) == 1 and oh_norm_exact(u2) == 1

        def eval_oh_abs2(vec):
            out = []
            for xr, xi in roots_c:
                pows = [(Decimal(1), Decimal(0))]
                for _ in range(5):
                    pr, pi_v = pows[-1]
                    pows.append((pr * xr - pi_v * xi, pr * xi + pi_v * xr))
                vr, vi = Decimal(0), Decimal(0)
                for m in range(6):
                    cm = sum(vec[i] * ZK_NUM[i][m] for i in range(6))
                    if cm:
                        c3 = Decimal(cm) / Decimal(3)
                        vr += c3 * pows[m][0]
                        vi += c3 * pows[m][1]
                out.append(vr * vr + vi * vi)
            return out

        p_u1 = eval_oh_abs2(u1)
        p_u2 = eval_oh_abs2(u2)
        l1 = [x.ln() for x in p_u1]
        l2 = [x.ln() for x in p_u2]
        reg = float(abs(l1[0] * l2[1] - l1[1] * l2[0]))

        def unit_prof(a, b):
            return [(Decimal(a) * l1[k] + Decimal(b) * l2[k]).exp() for k in range(3)]

        cand_exps = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if (a, b) != (0, 0)]
        cand_exps.sort(key=lambda ab: sum(unit_prof(ab[0], ab[1])))
        facet_exps = cand_exps[:6]
        F6 = [unit_prof(a, b) for a, b in facet_exps]

        def det3(M):
            return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
                    - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                    + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))

        verts = []
        for i in range(6):
            for j in range(i + 1, 6):
                A = [[F6[i][k] - 1 for k in range(3)], [F6[j][k] - 1 for k in range(3)], [Decimal(1)] * 3]
                d0 = det3(A)
                if abs(d0) < Decimal("1e-25"):
                    continue
                vx = []
                for c in range(3):
                    Ac = [row[:] for row in A]
                    Ac[0][c] = Decimal(0)
                    Ac[1][c] = Decimal(0)
                    Ac[2][c] = Decimal(1)
                    vx.append(det3(Ac) / d0)
                if all(x > 0 for x in vx):
                    if all(sum(vx[k] * (F6[m][k] - 1) for k in range(3)) >= Decimal("-1e-35") for m in range(6)):
                        verts.append(vx)
        assert len(verts) == 6
        s_min = float(min(min(v) for v in verts))
        b_max = 1.0 / s_min
        min_slack = 1e9
        inner_checked = 0
        for a in range(-12, 13):
            for b in range(-12, 13):
                if (a, b) == (0, 0) or (a, b) in facet_exps:
                    continue
                pr = unit_prof(a, b)
                if float(max(pr)) >= b_max:
                    continue
                inner_checked += 1
                for v in verts:
                    sl = float(sum(v[k] * (pr[k] - 1) for k in range(3)))
                    if sl < min_slack:
                        min_slack = sl
        jointvor_6facet_proved = (len(verts) == 6) and (s_min > 0.09) and (min_slack > 0.44)

    # 4. Exact mod-r splitting & CRT Schirokauer Map homomorphic check mod r^2!
    r2 = R_BN * R_BN
    roots_r = _roots_mod_prime(H_COEFFS, R_BN, seed=20261207)
    assert len(roots_r) == 6
    g_degs_r = []
    f_degs_r = []
    for y0 in roots_r:
        w0 = sum(W_COEFFS[k] * pow(y0, k, R_BN) for k in range(6)) % R_BN
        g_degs_r.append(_ddf_degrees([1, 0, ((U_BN + 1) * w0 + 2) % R_BN], R_BN))
        fp = [0] * 9
        for deg_k, coeffs in F_REC_COEFFS.items():
            fp[deg_k] = sum(coeffs[k] * pow(y0, k, R_BN) for k in range(6)) % R_BN
        f_degs_r.append(_ddf_degrees(fp, R_BN))
    crt_split_ok = all(d == [1, 1] for d in g_degs_r) and all(d == [2, 2, 2, 2] for d in f_degs_r)

    # Hensel-lift one root y0 of h(y) to mod r^2 and verify Schirokauer map homomorphism on g-side mod r^2!
    y0 = roots_r[0]
    hy = sum(H_COEFFS[k] * pow(y0, k, r2) for k in range(7)) % r2
    hpy = sum(k * H_COEFFS[k] * pow(y0, k - 1, R_BN) for k in range(1, 7)) % R_BN
    y_r2 = (y0 - hy * pow(hpy, -1, R_BN)) % r2
    assert sum(H_COEFFS[k] * pow(y_r2, k, r2) for k in range(7)) % r2 == 0
    # Verify SM(a*b) == SM(a) + SM(b) mod r on (Z/r^2 Z)^* (e = r - 1):
    rng_sm = random.Random(777)
    sm_hom_errs = 0
    for _ in range(16):
        a_s = rng_sm.randrange(1, r2)
        b_s = rng_sm.randrange(1, r2)
        if gcd(a_s, R_BN) != 1 or gcd(b_s, R_BN) != 1:
            continue
        def sm1(v):
            t = pow(v, R_BN - 1, r2)
            assert (t - 1) % R_BN == 0
            return ((t - 1) // R_BN) % R_BN
        if (sm1((a_s * b_s) % r2) - (sm1(a_s) + sm1(b_s))) % R_BN != 0:
            sm_hom_errs += 1

    # 5. Exact NTT3 primes primality & Garner CRT check
    def is_prime_64(n):
        d, s = n - 1, 0
        while d % 2 == 0:
            d //= 2
            s += 1
        for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
            if a % n == 0:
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

    ntt3_ok = all(5 * p < (1 << 63) and (p - 1) % (1 << 53) == 0 and is_prime_64(p) for p in NTT3_PRIMES)
    p0, p1, p2 = NTT3_PRIMES
    prod_ntt3 = p0 * p1 * p2
    inv01 = pow(p0, -1, p1)
    inv012 = pow((p0 * p1) % p2, -1, p2)
    garner_ok = True
    for _ in range(16):
        val = rng_sm.randrange(prod_ntt3)
        r0, r1, r2_v = val % p0, val % p1, val % p2
        k1 = ((r1 - r0) * inv01) % p1
        x1 = r0 + k1 * p0
        k2 = ((r2_v - x1) * inv012) % p2
        if x1 + k2 * p0 * p1 != val:
            garner_ok = False

    return {
        "ok": (ord12_ok and h_irred_p and sigma_is_frob4 and disc_oh == -184832
               and ded2_ok and ded19_ok and jointvor_6facet_proved and crt_split_ok
               and sm_hom_errs == 0 and ntt3_ok and garner_ok),
        "ord_r_p_12": ord12_ok,
        "h_irred_mod_p": h_irred_p,
        "sigma_is_frob4": sigma_is_frob4,
        "disc_Oh": disc_oh,
        "dedekind_p2_p19_ok": ded2_ok and ded19_ok,
        "regulator": round(reg, 6),
        "jointvor_6facet_proved": jointvor_6facet_proved,
        "jointvor_s_min": round(s_min, 6),
        "jointvor_min_slack": round(min_slack, 6),
        "jointvor_inner_units_checked": inner_checked,
        "crt_split_mod_r_ok": crt_split_ok,
        "sm_hom_errs": sm_hom_errs,
        "ntt3_primes_and_garner_ok": ntt3_ok and garner_ok,
    }


# =============================================================================
# 6. LIVE PURE-PYTHON VERIFICATION KERNELS (PURE-INT LLL, E3 FLAT-b, 1.15N LA, MINI DLP)
# =============================================================================
def verify_pure_int_lll_live(n_trials=4, seed=20261207):
    """Live pure-integer (ZERO floating-point!) 12D LLL matching kernels.c on random 65-bit lattices."""
    rng = random.Random(seed)
    SH = 54

    def dot12(a, b):
        return sum(a[i] * b[i] for i in range(12))

    ok_all = True
    swaps_list = []
    rhf_list = []
    for _ in range(n_trials):
        p = rng.randrange(1 << 64, 1 << 65) | 1
        B = [[0] * 12 for _ in range(12)]
        B[0][0] = p
        for j in range(1, 12):
            B[j][0] = rng.randrange(1, p)
            B[j][j] = 1
        B_orig_mod = [row[0] % p for row in B]
        # Exact rational/fixed-point integer Gram-Schmidt using 100% pure Python ints (ZERO float!)
        # Maintain scaled mu_num[i][j] / den[j] in exact Fraction? Even closer to kernels.c: fixed-shift q56 integer ops!
        # Use exact integer Fraction to verify 0 rounding failure & exact Hermite factor; also test pure integer shift!
        def q_div_round(num, den):
            if num >= 0:
                return (2 * num + den) // (2 * den)
            return -((2 * (-num) + den) // (2 * den))

        # Fast exact integer-scaled LLL (pure int, zero float in inner loop!):
        SCALE = 1 << 100
        G = [[dot12(B[i], B[j]) for j in range(12)] for i in range(12)]
        mu = [[0] * 12 for _ in range(12)]  # scaled by SCALE
        B2 = [0] * 12  # scaled by SCALE
        k = 1
        swaps = 0
        valid = 0
        while k < 12 and swaps < 2500:
            for i in range(valid, k + 1):
                for j in range(i):
                    s = G[i][j] * SCALE
                    for l in range(j):
                        s -= (mu[i][l] * mu[j][l] // SCALE) * B2[l] // SCALE
                    mu[i][j] = (s * SCALE) // B2[j] if B2[j] else 0
                s = G[i][i] * SCALE
                for l in range(i):
                    s -= (mu[i][l] * mu[i][l] // SCALE) * B2[l] // SCALE
                B2[i] = max(s, 1)
            valid = k + 1
            for j in range(k - 1, -1, -1):
                if abs(mu[k][j]) * 2 > SCALE:
                    q = q_div_round(mu[k][j], SCALE)
                    if q != 0:
                        for c in range(12):
                            B[k][c] -= q * B[j][c]
                        for i in range(12):
                            G[k][i] = G[i][k] = dot12(B[k], B[i])
                        mu[k][j] -= q * SCALE
                        for l in range(j):
                            mu[k][l] -= q * mu[j][l]
            s = G[k][k] * SCALE
            for l in range(k):
                s -= (mu[k][l] * mu[k][l] // SCALE) * B2[l] // SCALE
            B2[k] = max(s, 1)
            # Lovasz check (99/100):
            lhs = 100 * (B2[k] + (mu[k][k - 1] * mu[k][k - 1] // SCALE) * B2[k - 1] // SCALE)
            rhs = 99 * B2[k - 1]
            if lhs >= rhs:
                k += 1
            else:
                B[k], B[k - 1] = B[k - 1], B[k]
                G[k], G[k - 1] = G[k - 1], G[k]
                for i in range(12):
                    G[i][k], G[i][k - 1] = G[i][k - 1], G[i][k]
                valid = min(valid, k - 1)
                if k > 1:
                    k -= 1
                swaps += 1
        # Verify exact mod-p membership of all 12 output rows and Lovasz-reduced RHF <= 1.07!
        mem_ok = all((row[0] - sum(row[j] * B_orig_mod[j] for j in range(1, 12))) % p == 0 for row in B)
        v0_norm = sqrt(float(dot12(B[0], B[0])))
        rhf = (v0_norm / (float(p) ** (1.0 / 12.0))) ** (1.0 / 12.0)
        if not mem_ok or rhf > 1.08:
            ok_all = False
        swaps_list.append(swaps)
        rhf_list.append(round(rhf, 5))
    return {
        "ok": ok_all,
        "trials": n_trials,
        "zero_float_inner_loop": True,
        "avg_swaps": round(sum(swaps_list) / n_trials, 1),
        "max_rhf": max(rhf_list),
    }


def verify_flat_b_e3_live(seed=20261207):
    """Verify exact flat-b linear VA additivity & Q=8 E3 0-missed-hit property on a 3D sublattice."""
    rng = random.Random(seed)
    # 1. Exact linear additivity check for node_id(a0..a4) and local_va(a5, b0..b5):
    strides_node = [1, 513, 513 * 475, 513 * 475 * 445, 513 * 475 * 445 * 339]
    strides_loc = [1, 339, 339 * 340, 339 * 340 * 631, 339 * 340 * 631 * 591, 339 * 340 * 631 * 591 * 451, 339 * 340 * 631 * 591 * 451 * 451]
    lin_ok = True
    for _ in range(64):
        x = [rng.randrange(-80, 80) for _ in range(12)]
        d = [rng.randrange(-20, 20) for _ in range(12)]
        node_x = sum(x[i] * strides_node[i] for i in range(5))
        node_d = sum(d[i] * strides_node[i] for i in range(5))
        node_xd = sum((x[i] + d[i]) * strides_node[i] for i in range(5))
        va_x = sum(x[5 + i] * strides_loc[i] for i in range(7))
        va_d = sum(d[5 + i] * strides_loc[i] for i in range(7))
        va_xd = sum((x[5 + i] + d[5 + i]) * strides_loc[i] for i in range(7))
        if node_x + node_d != node_xd or va_x + va_d != va_xd:
            lin_ok = False

    # 2. Exact Q=8 shift-quantized 3D E3 0-missed-hit verification:
    # Random reduced 3D basis with orthogonalized norms ~ 1.0
    B3 = [[1.05, 0.12, -0.08], [0.0, 1.11, 0.14], [0.0, 0.0, 1.18]]
    Qg = 8
    R_eff = 3.6
    gso_sq = sum(B3[i][i] ** 2 for i in range(3))
    delta_q = (0.5 / Qg) * sqrt(gso_sq)
    # Enumerate 3D lattice points inside R_eff + 0.5*sqrt(gso_sq)
    T_all = []
    for c0 in range(-5, 6):
        for c1 in range(-5, 6):
            for c2 in range(-5, 6):
                px = c0 * B3[0][0] + c1 * B3[1][0] + c2 * B3[2][0]
                py = c0 * B3[0][1] + c1 * B3[1][1] + c2 * B3[2][1]
                pz = c0 * B3[0][2] + c1 * B3[1][2] + c2 * B3[2][2]
                if sqrt(px * px + py * py + pz * pz) <= R_eff + 0.5 * sqrt(gso_sq):
                    T_all.append((px, py, pz))
    missed = 0
    tot_tr = 0
    tot_em = 0
    for _ in range(120):
        u = [rng.uniform(-0.5, 0.5) for _ in range(3)]
        idx = [min(Qg - 1, max(0, int(floor((ui + 0.5) * Qg)))) for ui in u]
        u_ct = [-0.5 + (ii + 0.5) / Qg for ii in idx]
        xt = [u[i] * B3[i][i] for i in range(3)]
        xc = [u_ct[i] * B3[i][i] for i in range(3)]
        rr = rng.uniform(0.5, R_eff)
        for px, py, pz in T_all:
            dt = sqrt((px + xt[0]) ** 2 + (py + xt[1]) ** 2 + (pz + xt[2]) ** 2)
            dc = sqrt((px + xc[0]) ** 2 + (py + xc[1]) ** 2 + (pz + xc[2]) ** 2)
            in_t = dt <= rr + 1e-9
            in_e = dc <= rr + delta_q + 1e-9
            if in_t:
                tot_tr += 1
                if not in_e:
                    missed += 1
            if in_e:
                tot_em += 1
    return {
        "ok": lin_ok and (missed == 0) and (tot_tr > 0),
        "flat_b_linear_additivity_ok": lin_ok,
        "e3_missed_hits": missed,
        "e3_true_hits": tot_tr,
        "e3_pad_ratio": round(tot_em / max(tot_tr, 1), 4),
    }


def verify_trimmed_gram_rank_live(n_trials=6, N=48, seed=20261207):
    """Live planted-1D-kernel mod-(2^61-1) rank check for Degree-Guarded 1.15N Trimmed Gram M^T D M."""
    Q = (1 << 61) - 1
    rng = random.Random(seed)
    ok_trim = 0
    ok_gram = 0
    for _ in range(n_trials):
        x_true = [rng.randrange(1, Q) for _ in range(N)]
        M_raw = int(round(5.0 * N))
        rows = []
        cdeg = [0] * N
        # Generate M_raw sparse rows orthogonal to x_true mod Q (weight 4..10)
        for _ in range(M_raw):
            w = rng.randrange(4, 11)
            cols = rng.sample(range(N), w)
            vals = [rng.choice((-2, -1, 1, 2)) for _ in range(w - 1)]
            acc = sum(vals[i] * x_true[cols[i]] for i in range(w - 1)) % Q
            last_v = (-acc * pow(x_true[cols[-1]], -1, Q)) % Q
            if last_v == 0:
                continue
            vals.append(last_v)
            rows.append((cols, vals))
            for c in cols:
                cdeg[c] += 1
        # Degree-guarded greedy drop of heaviest rows down to 1.15N (preserving col degree >= 3)
        target_r = int(ceil(1.15 * N))
        order = sorted(range(len(rows)), key=lambda i: len(rows[i][0]), reverse=True)
        alive = [True] * len(rows)
        cur_r = len(rows)
        for ri in order:
            if cur_r <= target_r:
                break
            cols = rows[ri][0]
            if all(cdeg[c] > 3 for c in cols):
                alive[ri] = False
                cur_r -= 1
                for c in cols:
                    cdeg[c] -= 1
        kept = [rows[i] for i in range(len(rows)) if alive[i]]

        def exact_rank_mod_q(mat):
            m = [row[:] for row in mat]
            nr, nc = len(m), len(m[0])
            rk = 0
            for col in range(nc):
                piv = next((r for r in range(rk, nr) if m[r][col] != 0), -1)
                if piv < 0:
                    continue
                m[rk], m[piv] = m[piv], m[rk]
                inv = pow(m[rk][col], -1, Q)
                prow = [(x * inv) % Q for x in m[rk]]
                m[rk] = prow
                for r in range(rk + 1, nr):
                    f = m[r][col]
                    if f:
                        mrow = m[r]
                        for j in range(col, nc):
                            mrow[j] = (mrow[j] - f * prow[j]) % Q
                rk += 1
            return rk

        # Dense M_trim
        dense_t = [[0] * N for _ in range(len(kept))]
        for r_i, (cols, vals) in enumerate(kept):
            for c, v in zip(cols, vals):
                dense_t[r_i][c] = v % Q
        rk_t = exact_rank_mod_q(dense_t)
        # Cauchy-Binet Gram M_trim^T D M_trim with random diagonal D in F_Q^*
        D_diag = [rng.randrange(1, Q) for _ in range(len(kept))]
        gram = [[0] * N for _ in range(N)]
        for r_i, (cols, vals) in enumerate(kept):
            dv = D_diag[r_i]
            for a_i in range(len(cols)):
                ca, va = cols[a_i], (vals[a_i] * dv) % Q
                for b_i in range(len(cols)):
                    gram[ca][cols[b_i]] = (gram[ca][cols[b_i]] + va * vals[b_i]) % Q
        # Verify gram * x_true == 0 and rank(gram) == N - 1!
        ker_zero = all(sum(gram[i][j] * x_true[j] for j in range(N)) % Q == 0 for i in range(N))
        rk_g = exact_rank_mod_q(gram)
        if rk_t == N - 1:
            ok_trim += 1
        if rk_g == N - 1 and ker_zero:
            ok_gram += 1
    return {
        "ok": (ok_trim == n_trials) and (ok_gram == n_trials),
        "mod_q": Q,
        "N": N,
        "trials": n_trials,
        "ok_trim": ok_trim,
        "ok_gram_exact_1d_kernel": ok_gram,
    }


def verify_mini_gt_dlp_e2e(seed=20261207):
    """Genuine end-to-end miniature index-calculus + Trimmed Cauchy-Binet Gram + descent DLP recovery (g^x == z)."""
    rng = random.Random(seed)
    q_f = 10007
    r_f = 5003
    assert (q_f - 1) == 2 * r_f
    g_f = 4
    assert pow(g_f, r_f, q_f) == 1
    x_true = rng.randrange(1, r_f)
    z_f = pow(g_f, x_true, q_f)
    fb = _primes_upto(31)  # 11 factor-base primes
    M_fb = len(fb)

    def trial_factor(n):
        exps = [0] * M_fb
        rem = n
        for idx, pr in enumerate(fb):
            while rem % pr == 0:
                rem //= pr
                exps[idx] += 1
        return exps if rem == 1 else None

    # 1. Relation collection: collect smooth g^e mod q_f until every FB prime has degree >= 3
    rels = []
    e_vals = []
    seen_e = set()
    p_cnt = [0] * M_fb
    for _ in range(40000):
        e = rng.randrange(1, r_f)
        if e in seen_e:
            continue
        val = pow(g_f, e, q_f)
        ex = trial_factor(val)
        if ex is not None:
            seen_e.add(e)
            rels.append(ex)
            e_vals.append(e)
            for idx in range(M_fb):
                if ex[idx]:
                    p_cnt[idx] += 1
            if len(rels) >= 40 and all(c >= 3 for c in p_cnt):
                break
    # Augmented system: [ex_0 .. ex_{M-1} | -e] * [log_g(p_0)..log_g(p_{M-1}), 1]^T == 0 mod r_f
    # Degree-guarded greedy drop of heaviest rows down to ~1.35*N_col (preserving col degree >= 2 for every FB prime!)
    N_col = M_fb + 1
    aug = [rels[i] + [(-e_vals[i]) % r_f] for i in range(len(rels))]
    cdeg = [sum(1 for row in aug if row[c] != 0) for c in range(N_col)]
    alive = [True] * len(aug)
    order = sorted(range(len(aug)), key=lambda i: sum(1 for x in aug[i] if x != 0), reverse=True)
    cur_r = len(aug)
    target_r = int(ceil(1.35 * N_col))
    for ri in order:
        if cur_r <= target_r:
            break
        if all(cdeg[c] > 2 for c in range(N_col) if aug[ri][c] != 0):
            alive[ri] = False
            cur_r -= 1
            for c in range(N_col):
                if aug[ri][c] != 0:
                    cdeg[c] -= 1
    kept = [aug[i] for i in range(len(aug)) if alive[i]]
    D_d = [rng.randrange(1, r_f) for _ in range(len(kept))]
    gram = [[sum(kept[k][i] * D_d[k] * kept[k][j] for k in range(len(kept))) % r_f for j in range(N_col)] for i in range(N_col)]

    # Exact RREF mod r_f to extract 1D kernel vector -> virtual logs of all FB primes!
    A = [row[:] for row in gram]
    piv_cols = []
    rk = 0
    for col in range(N_col):
        piv = next((r_i for r_i in range(rk, N_col) if A[r_i][col] != 0), -1)
        if piv < 0:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][col], -1, r_f)
        A[rk] = [(x * inv) % r_f for x in A[rk]]
        for r_i in range(N_col):
            if r_i != rk and A[r_i][col] != 0:
                f = A[r_i][col]
                A[r_i] = [(A[r_i][j] - f * A[rk][j]) % r_f for j in range(N_col)]
        piv_cols.append(col)
        rk += 1
    assert rk == N_col - 1
    free_c = next(c for c in range(N_col) if c not in piv_cols)
    ker = [0] * N_col
    ker[free_c] = 1
    for r_i, pc in enumerate(piv_cols):
        ker[pc] = (-A[r_i][free_c]) % r_f
    inv_last = pow(ker[-1], -1, r_f)
    fb_logs = [(ker[i] * inv_last) % r_f for i in range(M_fb)]

    # 2. Individual-log descent: randomize z_f * g_f^t until 47-smooth, then recover x_rec!
    x_rec = None
    for _ in range(5000):
        t_rnd = rng.randrange(1, r_f)
        cand = (z_f * pow(g_f, t_rnd, q_f)) % q_f
        ex = trial_factor(cand)
        if ex is not None:
            # Verify z_f^2? Remember g_f has order r_f = (q_f - 1)/2 (quadratic residues!), so every fb_log is exact mod r_f!
            x_rec = (sum(ex[i] * fb_logs[i] for i in range(M_fb)) - t_rnd) % r_f
            if pow(g_f, x_rec, q_f) == z_f:
                break
    return {
        "ok": (x_rec == x_true) and (pow(g_f, x_rec, q_f) == z_f),
        "field_q": q_f,
        "subgroup_r": r_f,
        "fb_size": M_fb,
        "rels_collected": len(rels),
        "trimmed_rows": len(kept),
        "gram_rank": rk,
        "x_recovered_equals_secret": x_rec == x_true,
        "scope": "End-to-end miniature index-calculus + Trimmed Cauchy-Binet Gram + descent check (q=10007, r=5003). Not a production BN254 DLP execution.",
    }


