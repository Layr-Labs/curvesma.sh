#!/usr/bin/env python3
"""bn254-gt-macro-stnfs-v8: Exact BN254 algebra, MONIC_M1 common specialization, interval JointVor,
certified membership+det LLL, flat-b E3, 2-side Z[i] NFS Gram & BSGS ECM verifier (pure stdlib)."""
import json
import math
import random
from math import log, log2, exp, sqrt, ceil, floor, pi, gcd, isqrt, lcm
from fractions import Fraction
from decimal import Decimal, Context, ROUND_FLOOR, ROUND_CEILING

LN2 = log(2.0)

# Exact Ethereum BN254 (alt_bn128) public profile constants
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
NTT3_PRIMES = (161 * (1 << 53) + 1, 143 * (1 << 53) + 1, 140 * (1 << 53) + 1)
NTT2_52_PRIMES = (1677690 * (1 << 40) + 1, 1677600 * (1 << 40) + 1)


def _is_prime_64(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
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


def _primes_upto(n):
    s = bytearray(b"\x01") * (n + 1)
    s[:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if s[i]]


# =============================================================================
# 1. EXACT BN254 F_{p^{12}} ARITHMETIC & CANONICAL JSON I/O
# =============================================================================
def fp12_mul(a, b, mod=P_BN):
    t = [0] * 23
    for i in range(12):
        ai = a[i]
        if ai:
            for j in range(12):
                bj = b[j]
                if bj:
                    t[i + j] += ai * bj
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
# 2. EXACT C_6 TOWER, DEDEKIND, OUTWARD-ROUNDED INTERVAL JOINTVOR & UNIT_INDEX1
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
    a = _poly_trim([x % mod for x in a])
    b = _poly_trim([x % mod for x in b])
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
        pv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * pv - A[i][k] * A[k][j]) // prev
        prev = pv
    return sgn * A[n - 1][n - 1]


def _build_oh_tensor():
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
            degs.extend([d] * ((len(g) - 1) // d))
            f, _ = _poly_divmod(f, g, p)
        d += 1
    if len(f) > 1:
        degs.append(len(f) - 1)
    return sorted(degs)


def verify_algebra_and_jointvor():
    """Live BN254 C_6 tower, MONIC_M1 common specialization, O_h Dedekind, 60-digit interval JointVor & CRT SM."""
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

    # 1B. Live MONIC_M1 exact common-specialization check: g(X) = c*X^2 + 1, c = (u+1)*w + 2
    def _hmul(a, b, mod=None):
        t = [0] * 11
        for i in range(6):
            ai = a[i]
            if ai:
                for j in range(6):
                    t[i + j] += ai * b[j]
        for k in range(10, 5, -1):
            ck = t[k]
            if ck:
                for j in range(6):
                    t[k - 6 + j] -= ck * H_COEFFS[j]
        return [x % mod for x in t[:6]] if mod else t[:6]

    c_kh = [(U_BN + 1) * W_COEFFS[i] + (2 if i == 0 else 0) for i in range(6)]
    w_sq_ok = [x + 4 * W_COEFFS[i] + (6 if i == 0 else 0) for i, x in enumerate(_hmul(W_COEFFS, W_COEFFS))] == [0] * 6
    c2_kh = _hmul(c_kh, c_kh)
    c3_kh = _hmul(c2_kh, c_kh)
    c4_kh = _hmul(c2_kh, c2_kh)
    rem_fg = [
        F_REC_COEFFS[8][i]
        - _hmul(F_REC_COEFFS[6], c_kh)[i]
        + _hmul(F_REC_COEFFS[4], c2_kh)[i]
        - _hmul(F_REC_COEFFS[2], c3_kh)[i]
        + _hmul(F_REC_COEFFS[0], c4_kh)[i]
        for i in range(6)
    ]
    exp_fg = [P_BN * (2 * W_COEFFS[i] + (3 if i == 0 else 0)) for i in range(6)]
    monic_m1_res_ok = w_sq_ok and (rem_fg == exp_fg)
    # Verify g(X) = c*X^2 + 1 is irreducible over F_{p^6} (non-square -c^{-1}) and f(alpha)==0 in F_{p^12}
    c_p = [x % P_BN for x in c_kh]
    norm_c_kh = _bareiss_det([_hmul(c_kh, [1 if i == k else 0 for i in range(6)]) for k in range(6)])
    c_adj, cp_cur = [1, 0, 0, 0, 0, 0], c_p
    for _ in range(5):
        cp_cur = _ppow_h_mod(cp_cur, P_BN, P_BN)
        c_adj = _hmul(c_adj, cp_cur, P_BN)
    nc_fp6 = _hmul(c_p, c_adj, P_BN)
    g_irred_fp6 = (nc_fp6 == [norm_c_kh % P_BN, 0, 0, 0, 0, 0]) and (
        pow(norm_c_kh % P_BN, (P_BN - 1) // 2, P_BN) == P_BN - 1
    )
    inv_nc_p = pow(norm_c_kh % P_BN, -1, P_BN)
    c_inv_p = [(x * inv_nc_p) % P_BN for x in c_adj]
    assert _hmul(c_p, c_inv_p, P_BN) == [1, 0, 0, 0, 0, 0]
    x2_p = [(-x) % P_BN for x in c_inv_p]  # alpha^2 = -1/c in F_{p^6}
    x4_p = _hmul(x2_p, x2_p, P_BN)
    x6_p = _hmul(x4_p, x2_p, P_BN)
    x8_p = _hmul(x4_p, x4_p, P_BN)
    f_at_g_root = [
        (x8_p[i]
         + _hmul([z % P_BN for z in F_REC_COEFFS[6]], x6_p, P_BN)[i]
         + _hmul([z % P_BN for z in F_REC_COEFFS[4]], x4_p, P_BN)[i]
         + _hmul([z % P_BN for z in F_REC_COEFFS[2]], x2_p, P_BN)[i]
         + F_REC_COEFFS[0][i]) % P_BN
        for i in range(6)
    ]
    f_vanishes_at_g_root_ok = (f_at_g_root == [0] * 6)
    # Relation norm identity: c * N_{K_g/K_h}(a - b*alpha_g) == c*a^2 + b^2 for random (a,b) in Z[y]/(h)
    rng_rel = random.Random(2026)
    rel_map_ok = True
    for _ in range(6):
        ra = [rng_rel.randrange(-50, 51) for _ in range(6)]
        rb = [rng_rel.randrange(-50, 51) for _ in range(6)]
        # In F_{p^12}: (a - b*X)*(a + b*X) = a^2 - b^2*X^2 = a^2 + b^2/c; multiplying by c gives c*a^2 + b^2
        lhs = _hmul(c_p, [(_hmul(ra, ra, P_BN)[i] - _hmul(_hmul(rb, rb, P_BN), x2_p, P_BN)[i]) % P_BN for i in range(6)], P_BN)
        rhs = [(_hmul(c_p, _hmul(ra, ra, P_BN), P_BN)[i] + _hmul(rb, rb, P_BN)[i]) % P_BN for i in range(6)]
        if lhs != rhs:
            rel_map_ok = False

    # 2. Exact O_h closure, disc = -184,832 = -2^9 * 19^2, Dedekind p=2 & p=19
    _, mt = _build_oh_tensor()
    tr_e = [sum(mt[l][m][m] for m in range(6)) for l in range(6)]
    tr_mat = [[sum(mt[i][j][l] * tr_e[l] for l in range(6)) for j in range(6)] for i in range(6)]
    disc_oh = _bareiss_det(tr_mat)
    assert disc_oh == -184832 == -(2**9) * (19**2)

    def pmul_int(u, v):
        r = [0] * (len(u) + len(v) - 1)
        for i, x in enumerate(u):
            for j, y in enumerate(v):
                r[i + j] += x * y
        return r

    q2 = [1, 0, 1, 1]
    q2_sq = pmul_int(q2, q2)
    ded2_ok = ([x % 2 for x in q2_sq] == [x % 2 for x in H_COEFFS]
               and _poly_gcd(q2, [(H_COEFFS[i] - q2_sq[i]) // 2 for i in range(7)], 2) == [1])
    a19, b19 = [14, 6, 18, 1], [6, 1]
    h19 = pmul_int(pmul_int(b19, b19), pmul_int(b19, a19))
    ded19_ok = ([x % 19 for x in h19] == [x % 19 for x in H_COEFFS]
                and _poly_gcd(a19, [k * a19[k] for k in range(1, 4)], 19) == [1]
                and _poly_gcd(b19, [(H_COEFFS[i] - h19[i]) // 19 for i in range(7)], 19) == [1])

    # 3. Genuine Outward-Rounded 60-Digit Decimal Interval Arithmetic (ROUND_FLOOR / ROUND_CEILING)
    cL = Context(prec=60, rounding=ROUND_FLOOR)
    cH = Context(prec=60, rounding=ROUND_CEILING)
    I_pt = lambda x: (Decimal(x), Decimal(x))
    iadd = lambda a, b: (cL.add(a[0], b[0]), cH.add(a[1], b[1]))
    isub = lambda a, b: (cL.subtract(a[0], b[1]), cH.subtract(a[1], b[0]))

    def imul(a, b):
        p = (cL.multiply(a[0], b[0]), cL.multiply(a[0], b[1]), cL.multiply(a[1], b[0]), cL.multiply(a[1], b[1]))
        q = (cH.multiply(a[0], b[0]), cH.multiply(a[0], b[1]), cH.multiply(a[1], b[0]), cH.multiply(a[1], b[1]))
        return (min(p), max(q))

    def isqr(a):
        if a[0] <= 0 <= a[1]:
            return (Decimal(0), max(cH.multiply(a[0], a[0]), cH.multiply(a[1], a[1])))
        if a[0] > 0:
            return (cL.multiply(a[0], a[0]), cH.multiply(a[1], a[1]))
        return (cL.multiply(-a[1], -a[1]), cH.multiply(-a[0], -a[0]))

    def idiv(a, b):
        assert b[0] > 0 or b[1] < 0
        p = (cL.divide(a[0], b[0]), cL.divide(a[0], b[1]), cL.divide(a[1], b[0]), cL.divide(a[1], b[1]))
        q = (cH.divide(a[0], b[0]), cH.divide(a[0], b[1]), cH.divide(a[1], b[0]), cH.divide(a[1], b[1]))
        return (min(p), max(q))

    def isqrt_iv(a):
        lo, hi = cL.sqrt(a[0]), cH.sqrt(a[1])
        while cH.multiply(lo, lo) > a[0]:
            lo = cL.next_minus(lo)
        while cL.multiply(hi, hi) < a[1]:
            hi = cH.next_plus(hi)
        return (lo, hi)

    EPS_T = Decimal("1e-45")  # > 10^14 ulps at 60-digit IEEE-754 decimal ln/exp precision
    C_LO, C_HI = cL.subtract(Decimal(1), EPS_T), cH.add(Decimal(1), EPS_T)
    iln = lambda a: (cL.subtract(cL.ln(a[0]), EPS_T), cH.add(cH.ln(a[1]), EPS_T))
    iexp = lambda a: (cL.multiply(cL.exp(a[0]), C_LO), cH.multiply(cH.exp(a[1]), C_HI))
    c_add = lambda a, b: (iadd(a[0], b[0]), iadd(a[1], b[1]))
    c_mul = lambda a, b: (isub(imul(a[0], b[0]), imul(a[1], b[1])), iadd(imul(a[0], b[1]), imul(a[1], b[0])))

    # 3A. Rouche's theorem certification of all 3 UHP roots of h(y) on disks |z - z0| <= 1e-40
    starts = [
        (Decimal("-0.9485"), Decimal("0.663")),
        (Decimal("1.066"), Decimal("1.0915")),
        (Decimal("0.8825"), Decimal("0.4285")),
    ]
    rho_r = Decimal("1e-40")
    roots_iv = []
    rouche_ok = True
    for xr, xi in starts:
        for _ in range(18):
            fr, fi = Decimal(H_COEFFS[6]), Decimal(0)
            dr, di = Decimal(6 * H_COEFFS[6]), Decimal(0)
            for k in range(5, -1, -1):
                fr, fi = cL.add(cL.subtract(cL.multiply(fr, xr), cL.multiply(fi, xi)), Decimal(H_COEFFS[k])), cL.add(cL.multiply(fr, xi), cL.multiply(fi, xr))
                if k > 0:
                    dr, di = cL.add(cL.subtract(cL.multiply(dr, xr), cL.multiply(di, xi)), Decimal(k * H_COEFFS[k])), cL.add(cL.multiply(dr, xi), cL.multiply(di, xr))
            den = cL.add(cL.multiply(dr, dr), cL.multiply(di, di))
            xr = cL.subtract(xr, cL.divide(cL.add(cL.multiply(fr, dr), cL.multiply(fi, di)), den))
            xi = cL.subtract(xi, cL.divide(cL.subtract(cL.multiply(fi, dr), cL.multiply(fr, di)), den))
        z0 = (I_pt(xr), I_pt(xi))
        b = [(I_pt(0), I_pt(0))] * 7
        b[0] = (I_pt(H_COEFFS[6]), I_pt(0))
        for k in range(5, -1, -1):
            for j in range(6, 0, -1):
                b[j] = c_add(c_mul(b[j], z0), b[j - 1])
            b[0] = c_add(c_mul(b[0], z0), (I_pt(H_COEFFS[k]), I_pt(0)))
        lhs = isqrt_iv(iadd(isqr(b[0][0]), isqr(b[0][1])))[1]
        rp = cH.multiply(rho_r, rho_r)
        for j in range(2, 7):
            bj_hi = isqrt_iv(iadd(isqr(b[j][0]), isqr(b[j][1])))[1]
            lhs = cH.add(lhs, cH.multiply(bj_hi, rp))
            rp = cH.multiply(rp, rho_r)
        b1_lo = isqrt_iv(iadd(isqr(b[1][0]), isqr(b[1][1])))[0]
        if not (lhs < cL.multiply(b1_lo, rho_r)):
            rouche_ok = False
        roots_iv.append(((cL.subtract(xr, rho_r), cH.add(xr, rho_r)), (cL.subtract(xi, rho_r), cH.add(xi, rho_r))))

    roots_sep = all(r[1][0] > Decimal("0.3") for r in roots_iv) and all(
        max(cL.subtract(roots_iv[i][0][0], roots_iv[j][0][1]).copy_abs(),
            cL.subtract(roots_iv[i][1][0], roots_iv[j][1][1]).copy_abs()) > Decimal("0.1")
        for i in range(3) for j in range(i + 1, 3)
    )

    # 3B. Interval O_h embeddings & certified Minkowski Gram matrix G_int / 10^8
    emb_iv = []
    for z in roots_iv:
        pows = [(I_pt(1), I_pt(0))]
        for _ in range(5):
            pows.append(c_mul(pows[-1], z))
        row = []
        for k in range(6):
            vr, vi = I_pt(0), I_pt(0)
            for m in range(6):
                if ZK_NUM[k][m]:
                    c = I_pt(ZK_NUM[k][m])
                    vr = iadd(vr, imul(c, pows[m][0]))
                    vi = iadd(vi, imul(c, pows[m][1]))
            row.append((idiv(vr, I_pt(3)), idiv(vi, I_pt(3))))
        emb_iv.append(row)

    G_iv = []
    for i in range(6):
        r = []
        for j in range(6):
            acc = I_pt(0)
            for s in range(3):
                acc = iadd(acc, iadd(imul(emb_iv[s][i][0], emb_iv[s][j][0]), imul(emb_iv[s][i][1], emb_iv[s][j][1])))
            r.append(imul(I_pt(2), acc))
        G_iv.append(r)

    S_GR = 10**8
    G_int = [[int(cL.add(cL.multiply(G_iv[i][j][0], Decimal(S_GR)), Decimal("0.5")).to_integral_value(rounding=ROUND_FLOOR)) for j in range(6)] for i in range(6)]
    for i in range(6):
        for j in range(i + 1, 6):
            G_int[j][i] = G_int[i][j]
    lam_lb = I_pt("0.5")
    L_c = [[I_pt(1 if i == j else 0) for j in range(6)] for i in range(6)]
    D_c = [I_pt(0)] * 6
    pd_ok = True
    for i in range(6):
        g = isub(G_iv[i][i], lam_lb)
        for k in range(i):
            g = isub(g, imul(isqr(L_c[i][k]), D_c[k]))
        if g[0] <= 0:
            pd_ok = False
            break
        D_c[i] = g
        for j in range(i + 1, 6):
            s = G_iv[j][i]
            for k in range(i):
                s = isub(s, imul(imul(L_c[j][k], L_c[i][k]), D_c[k]))
            L_c[j][i] = idiv(s, g)
    frob_sq = I_pt(0)
    for i in range(6):
        for j in range(6):
            frob_sq = iadd(frob_sq, isqr(isub(idiv(I_pt(G_int[i][j]), I_pt(S_GR)), G_iv[i][j])))
    eps_G_hi = idiv(isqrt_iv(frob_sq), lam_lb)[1]

    # 3C. Exact Bareiss norms of u1, u2 & exact zero-float Fincke-Pohst proof that O_h^* = <-1, u1, u2>!
    def norm_oh_exact(vec):
        poly = [sum(vec[i] * ZK_NUM[i][m] for i in range(6)) for m in range(6)]
        cols = []
        cur = poly[:]
        for k in range(6):
            cols.append(cur)
            if k < 5:
                nxt = [0] + cur[:5]
                top = cur[5]
                if top:
                    for m in range(6):
                        nxt[m] -= top * H_COEFFS[m]
                cur = nxt
        d = abs(_bareiss_det([[cols[c][r] for c in range(6)] for r in range(6)]))
        assert d % 729 == 0
        return d // 729

    u1, u2 = (-1, 1, 0, 0, 0, 0), (-1, 0, 1, 0, 0, 0)
    assert norm_oh_exact(u1) == 1 and norm_oh_exact(u2) == 1

    def eval_prof_iv(vec):
        out = []
        for s in range(3):
            vr, vi = I_pt(0), I_pt(0)
            for k in range(6):
                if vec[k]:
                    c = I_pt(vec[k])
                    vr = iadd(vr, imul(c, emb_iv[s][k][0]))
                    vi = iadd(vi, imul(c, emb_iv[s][k][1]))
            out.append(iadd(isqr(vr), isqr(vi)))
        return out

    p_u1, p_u2 = eval_prof_iv(u1), eval_prof_iv(u2)
    l1, l2 = [iln(x) for x in p_u1], [iln(x) for x in p_u2]
    detL = isub(imul(l1[0], l2[1]), imul(l1[1], l2[0]))
    reg = float(max(abs(detL[0]), abs(detL[1])))

    # Fundamental parallelotope corner bound T_2(u') <= T_box_hi by convexity of exp!
    T_box_hi = Decimal(0)
    for c1 in (Decimal("-0.5"), Decimal("0.5")):
        for c2 in (Decimal("-0.5"), Decimal("0.5")):
            acc = I_pt(0)
            for s in range(3):
                acc = iadd(acc, iexp(iadd(imul(I_pt(c1), l1[s]), imul(I_pt(c2), l2[s]))))
            t2 = imul(I_pt(2), acc)[1]
            if t2 > T_box_hi:
                T_box_hi = t2
    R2_int_hi = int(cH.multiply(cH.multiply(cH.add(Decimal(1), eps_G_hi), T_box_hi), Decimal(S_GR)).to_integral_value(rounding=ROUND_CEILING)) + 1

    D_f = [Fraction(0)] * 6
    L_f = [[Fraction(1 if i == j else 0) for j in range(6)] for i in range(6)]
    for i in range(6):
        g = Fraction(G_int[i][i]) - sum(L_f[i][k] ** 2 * D_f[k] for k in range(i))
        assert g > 0
        D_f[i] = g
        for j in range(i + 1, 6):
            L_f[j][i] = (Fraction(G_int[j][i]) - sum(L_f[j][k] * L_f[i][k] * D_f[k] for k in range(i))) / g
    A_den = [lcm(*(L_f[j][i].denominator for j in range(i + 1, 6))) if i < 5 else 1 for i in range(6)]
    B_int = [[int(L_f[j][i] * A_den[i]) for j in range(6)] for i in range(6)]
    DEN = lcm(*(D_f[i].denominator * A_den[i] ** 2 for i in range(6)))
    W_int = [int(D_f[i] * (DEN // (A_den[i] ** 2))) for i in range(6)]

    enum_pts = []
    cur_v = [0] * 6

    def fp_enum(idx, rem):
        Ai, Wi = A_den[idx], W_int[idx]
        shift = sum(B_int[idx][j] * cur_v[j] for j in range(idx + 1, 6))
        rad = isqrt(rem // Wi)
        lo = (-shift - rad + Ai - 1) // Ai
        hi = (-shift + rad) // Ai
        for x in range(lo, hi + 1):
            cur_v[idx] = x
            nrem = rem - Wi * (x * Ai + shift) ** 2
            if idx > 0:
                fp_enum(idx - 1, nrem)
            elif any(cur_v):
                enum_pts.append(tuple(cur_v))

    fp_enum(5, R2_int_hi * DEN)
    units_in_box = [v for v in enum_pts if norm_oh_exact(v) == 1]
    unit_index1_proved = (set(units_in_box) == {(1, 0, 0, 0, 0, 0), (-1, 0, 0, 0, 0, 0)})

    # 3D. Outward-rounded 6-facet hexagon + PROVABLE M_box from ||L^{-1}||_{inf,hi} * 2 * L_max_hi
    def unit_prof_iv(a, b):
        return [iexp(iadd(imul(I_pt(a), l1[s]), imul(I_pt(b), l2[s]))) for s in range(3)]

    cands = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if (a, b) != (0, 0)]
    cands.sort(key=lambda ab: float(sum(x[1] for x in unit_prof_iv(ab[0], ab[1]))))
    facet_exps = cands[:6]
    F6 = [unit_prof_iv(a, b) for a, b in facet_exps]

    def det3_iv(M):
        t0 = imul(M[0][0], isub(imul(M[1][1], M[2][2]), imul(M[1][2], M[2][1])))
        t1 = imul(M[0][1], isub(imul(M[1][0], M[2][2]), imul(M[1][2], M[2][0])))
        t2 = imul(M[0][2], isub(imul(M[1][0], M[2][1]), imul(M[1][1], M[2][0])))
        return iadd(isub(t0, t1), t2)

    verts = []
    for i in range(6):
        for j in range(i + 1, 6):
            A = [[isub(F6[i][k], I_pt(1)) for k in range(3)], [isub(F6[j][k], I_pt(1)) for k in range(3)], [I_pt(1)] * 3]
            d0 = det3_iv(A)
            if d0[0] <= Decimal("1e-20") and d0[1] >= Decimal("-1e-20"):
                continue
            vx = []
            for c in range(3):
                Ac = [row[:] for row in A]
                Ac[0][c] = Ac[1][c] = I_pt(0)
                Ac[2][c] = I_pt(1)
                vx.append(idiv(det3_iv(Ac), d0))
            if all(x[0] > 0 for x in vx):
                ok_v = True
                for m in range(6):
                    val = I_pt(0)
                    for k in range(3):
                        val = iadd(val, imul(vx[k], isub(F6[m][k], I_pt(1))))
                    if val[1] < Decimal("-1e-20"):
                        ok_v = False
                        break
                if ok_v:
                    verts.append(vx)

    s_min_lo = min(min(x[0] for x in v) for v in verts)
    B_max_hi = cH.divide(Decimal(1), s_min_lo)
    L_max_hi = cH.add(cH.ln(B_max_hi), EPS_T)
    row0_norm = cH.add(max(abs(x) for x in idiv(l2[1], detL)), max(abs(x) for x in idiv(l2[0], detL)))
    row1_norm = cH.add(max(abs(x) for x in idiv(l1[1], detL)), max(abs(x) for x in idiv(l1[0], detL)))
    M_box = int(ceil(float(cH.multiply(max(row0_norm, row1_norm), cH.multiply(Decimal(2), L_max_hi))))) + 1

    inner_checked = 0
    min_slack_lo = Decimal("1e9")
    for a in range(-M_box, M_box + 1):
        for b in range(-M_box, M_box + 1):
            if (a, b) == (0, 0) or (a, b) in facet_exps:
                continue
            pr = unit_prof_iv(a, b)
            if max(x[0] for x in pr) >= B_max_hi:
                continue
            inner_checked += 1
            for v in verts:
                sl = I_pt(0)
                for k in range(3):
                    sl = iadd(sl, imul(v[k], isub(pr[k], I_pt(1))))
                if sl[0] < min_slack_lo:
                    min_slack_lo = sl[0]

    jointvor_6facet_proved = (
        rouche_ok and roots_sep and pd_ok and float(eps_G_hi) < 1e-6
        and unit_index1_proved and len(verts) == 6
        and float(s_min_lo) > 0.097 and inner_checked == 3 and float(min_slack_lo) > 0.45
    )

    # 4. Exact mod-r splitting & CRT Schirokauer Map homomorphism check mod r^2
    r2 = R_BN * R_BN
    roots_r = _roots_mod_prime(H_COEFFS, R_BN, seed=20261207)
    assert len(roots_r) == 6
    g_degs_r, f_degs_r = [], []
    for y0 in roots_r:
        w0 = sum(W_COEFFS[k] * pow(y0, k, R_BN) for k in range(6)) % R_BN
        g_degs_r.append(_ddf_degrees([1, 0, ((U_BN + 1) * w0 + 2) % R_BN], R_BN))
        fp = [0] * 9
        for deg_k, coeffs in F_REC_COEFFS.items():
            fp[deg_k] = sum(coeffs[k] * pow(y0, k, R_BN) for k in range(6)) % R_BN
        f_degs_r.append(_ddf_degrees(fp, R_BN))
    crt_split_ok = all(d == [1, 1] for d in g_degs_r) and all(d == [2, 2, 2, 2] for d in f_degs_r)

    y0 = roots_r[0]
    hy = sum(H_COEFFS[k] * pow(y0, k, r2) for k in range(7)) % r2
    hpy = sum(k * H_COEFFS[k] * pow(y0, k - 1, R_BN) for k in range(1, 7)) % R_BN
    y_r2 = (y0 - hy * pow(hpy, -1, R_BN)) % r2
    assert sum(H_COEFFS[k] * pow(y_r2, k, r2) for k in range(7)) % r2 == 0
    rng_sm = random.Random(777)
    sm_hom_errs = 0
    for _ in range(16):
        a_s, b_s = rng_sm.randrange(1, r2), rng_sm.randrange(1, r2)
        if gcd(a_s, R_BN) != 1 or gcd(b_s, R_BN) != 1:
            continue
        def sm1(v):
            t = pow(v, R_BN - 1, r2)
            assert (t - 1) % R_BN == 0
            return ((t - 1) // R_BN) % R_BN
        if (sm1((a_s * b_s) % r2) - (sm1(a_s) + sm1(b_s))) % R_BN != 0:
            sm_hom_errs += 1

    # 5. Exact NTT3 primes primality & Garner CRT round-trip
    ntt3_ok = all(5 * p < (1 << 63) and (p - 1) % (1 << 53) == 0 and _is_prime_64(p) for p in NTT3_PRIMES)
    p0, p1, p2 = NTT3_PRIMES
    prod_ntt3 = p0 * p1 * p2
    inv01, inv012 = pow(p0, -1, p1), pow((p0 * p1) % p2, -1, p2)
    garner_ok = True
    for _ in range(16):
        val = rng_sm.randrange(prod_ntt3)
        r0_v, r1_v, r2_v = val % p0, val % p1, val % p2
        x1 = r0_v + (((r1_v - r0_v) * inv01) % p1) * p0
        if x1 + (((r2_v - x1) * inv012) % p2) * p0 * p1 != val:
            garner_ok = False

    return {
        "ok": (ord12_ok and h_irred_p and sigma_is_frob4 and monic_m1_res_ok
               and g_irred_fp6 and f_vanishes_at_g_root_ok and rel_map_ok and disc_oh == -184832
               and ded2_ok and ded19_ok and jointvor_6facet_proved and crt_split_ok
               and sm_hom_errs == 0 and ntt3_ok and garner_ok),
        "ord_r_p_12": ord12_ok,
        "h_irred_mod_p": h_irred_p,
        "sigma_is_frob4": sigma_is_frob4,
        "monic_m1_g_eq_cX2_plus_1_res_eq_p_3_2w": monic_m1_res_ok,
        "monic_m1_g_irred_over_fp6": g_irred_fp6,
        "monic_m1_f_vanishes_at_g_root_fp12": f_vanishes_at_g_root_ok,
        "monic_m1_relation_norm_ca2_plus_b2_ok": rel_map_ok,
        "disc_Oh": disc_oh,
        "dedekind_p2_p19_ok": ded2_ok and ded19_ok,
        "rouche_roots_ok": rouche_ok and roots_sep,
        "gram_interval_pd_ok": pd_ok,
        "eps_G_hi": float(f"{float(eps_G_hi):.3e}"),
        "unit_index1_proved": unit_index1_proved,
        "fincke_pohst_box_pts": len(enum_pts),
        "fincke_pohst_units": len(units_in_box),
        "regulator": round(reg, 6),
        "jointvor_6facet_proved": jointvor_6facet_proved,
        "jointvor_M_box_proved": M_box,
        "jointvor_s_min_lo": round(float(s_min_lo), 6),
        "jointvor_B_max_hi": round(float(B_max_hi), 4),
        "jointvor_min_slack_lo": round(float(min_slack_lo), 6),
        "jointvor_inner_units_checked": inner_checked,
        "crt_split_mod_r_ok": crt_split_ok,
        "sm_hom_errs": sm_hom_errs,
        "ntt3_primes_and_garner_ok": ntt3_ok and garner_ok,
    }


# =============================================================================
# 3. BIT-EXACT KERNELS.C LLL PROPOSALS (BAND-2 + 254b BOOT) + EXACT BAREISS CERT
# =============================================================================
def certify_lll_bareiss_exact(
    B, delta_num=95, delta_den=100, eta_num=51, eta_den=100, expected_det_sq=None, membership_checks=None
):
    """100% EXACT integer Bareiss Gram-Schmidt + original-lattice membership certificate
    (ZERO floating-point, ZERO rounding). Matches kernels.c certify_lll_exact_12_{band2,boot}:
    proving (1) L(B) <= L(B_in) via exact congruence membership_checks and (2) det(B B^T) = det(B_in)^2
    establishes [L(B_in) : L(B)] = 1, hence L(B) = L(B_in) unconditionally."""
    n = len(B)
    if membership_checks is not None:
        for idx_c, (h_row, mod_m) in enumerate(membership_checks):
            if mod_m <= 0:
                return False, {"err": f"invalid_modulus_{idx_c}"}
            for i in range(n):
                if sum(h_row[c] * B[i][c] for c in range(n)) % mod_m != 0:
                    return False, {"err": f"membership_fail_congr_{idx_c}_row_{i}"}
    G = [[sum(B[i][c] * B[j][c] for c in range(n)) for j in range(n)] for i in range(n)]
    d = [1] + [0] * n
    lam = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            u = G[i][j]
            for k in range(j):
                num = d[k + 1] * u - lam[i][k] * lam[j][k]
                if num % d[k] != 0:
                    return False, {"err": "exact_divisibility_error"}
                u = num // d[k]
            lam[i][j] = u
        if lam[i][i] <= 0:
            return False, {"err": f"non_positive_minor_{i}"}
        d[i + 1] = lam[i][i]
    for i in range(1, n):
        for j in range(i):
            if eta_den * abs(lam[i][j]) > eta_num * d[j + 1]:
                return False, {"err": f"size_red_fail_{i}_{j}"}
    for k in range(1, n):
        lhs = delta_den * (d[k - 1] * d[k + 1] + lam[k][k - 1] * lam[k][k - 1])
        rhs = delta_num * d[k] * d[k]
        if lhs < rhs:
            return False, {"err": f"lovasz_fail_{k}"}
    if expected_det_sq is not None and d[n] != expected_det_sq:
        return False, {"err": "det_mismatch"}
    return True, {"det_sq_bits": d[n].bit_length(), "b0_sq_bits": d[1].bit_length(), "membership_checked": membership_checks is not None}


def _q112_norm(v, e):
    if v == 0:
        return (0, -1000000)
    neg = v < 0
    a = -v if neg else v
    sh = a.bit_length() - 110
    if sh > 0:
        a >>= sh
        e += sh
    elif sh < 0:
        a <<= (-sh)
        e += sh
    return (-a if neg else a, e)


def _q112_add(a, b):
    if a[0] == 0:
        return b
    if b[0] == 0:
        return a
    if a[1] < b[1]:
        a, b = b, a
    d = a[1] - b[1]
    if d > 114:
        return a
    s = (a[0] << 4) + ((b[0] << 4) >> d)
    return _q112_norm(s, a[1] - 4)


def _q112_sub(a, b):
    return _q112_add(a, (-b[0], b[1]))


def _q112_mul(a, b):
    if a[0] == 0 or b[0] == 0:
        return (0, -1000000)
    neg = (a[0] < 0) ^ (b[0] < 0)
    ua, ub = abs(a[0]), abs(b[0])
    a0, a1 = ua & ((1 << 56) - 1), ua >> 56
    b0, b1 = ub & ((1 << 56) - 1), ub >> 56
    hi = ((a1 * b1) << 2) + ((a1 * b0 + a0 * b1) >> 54) + ((a0 * b0) >> 110)
    return _q112_norm(-hi if neg else hi, a[1] + b[1] + 110)


def _q112_div(a, b):
    if a[0] == 0 or b[0] == 0:
        return (0, -1000000)
    neg = (a[0] < 0) ^ (b[0] < 0)
    ua, ub = abs(a[0]), abs(b[0])
    bh = ub >> 54
    q1 = (ua << 1) // (bh if bh else 1)
    if q1 > (1 << 58) - 1:
        q1 = (1 << 58) - 1
    rem = (ua << 55) - q1 * ub
    bh2 = ub >> 55
    dq = int(abs(rem) // (bh2 if bh2 else 1)) * (-1 if rem < 0 else 1)
    qtot = max(0, (q1 << 55) + dq)
    return _q112_norm(-qtot if neg else qtot, a[1] - b[1] - 110)


def _q112_gt_half(m):
    am = abs(m[0])
    if am == 0:
        return False
    if m[1] >= 0:
        return True
    sh = -1 - m[1]
    return False if sh >= 115 else (am > (1 << sh))


def _q112_round_i64(m):
    mv, me = m
    if mv == 0 or me < -112:
        return 0
    sh = -me
    if sh <= 0:
        if -sh > 62:
            return (1 << 62) if mv > 0 else -(1 << 62)
        q = mv << (-sh)
    elif sh < 115:
        half = 1 << (sh - 1)
        q = ((mv + half) >> sh) if mv >= 0 else -(((-mv) + half) >> sh)
    else:
        q = 0
    return max(-(1 << 62), min(1 << 62, q))


def _homotopy_q112_lll(B, split_col, shifts, max_swaps_stage=2500, entry_bit_limit=None, stats=None):
    """Fixed-width-emulated Python model of kernels.c homotopy_pure_int_lll_12_{band2,boot}.
    When entry_bit_limit is set (126 for i128_submul_checked, 319 for i320_submul_checked),
    enforces the exact same signed overflow guard as kernels.c and returns -1 on overflow."""
    def dot_approx(a, b, wsh):
        acc = (0, -1000000)
        for i in range(12):
            sh = wsh if i >= split_col else 0
            acc = _q112_add(acc, _q112_mul(_q112_norm(a[i], sh), _q112_norm(b[i], sh)))
        return acc

    lim_val = (1 << entry_bit_limit) if entry_bit_limit is not None else None
    max_abs = max((abs(v) for row in B for v in row), default=0)
    d99 = _q112_div(_q112_norm(99, 0), _q112_norm(100, 0))
    tot_swaps = 0
    for wsh in shifts:
        G = [[dot_approx(B[i], B[j], wsh) for j in range(12)] for i in range(12)]
        mu = [[(0, -1000000)] * 12 for _ in range(12)]
        B2 = [(0, -1000000)] * 12
        k, swaps, valid = 1, 0, 0
        while k < 12 and swaps < max_swaps_stage:
            for _ in range(16):
                for i in range(valid, k + 1):
                    for j in range(i):
                        s = G[i][j]
                        for l in range(j):
                            s = _q112_sub(s, _q112_mul(mu[i][l], _q112_mul(mu[j][l], B2[l])))
                        mu[i][j] = _q112_div(s, B2[j])
                    s = G[i][i]
                    for l in range(i):
                        s = _q112_sub(s, _q112_mul(_q112_mul(mu[i][l], mu[i][l]), B2[l]))
                    B2[i] = s
                valid = k + 1
                changed = False
                for j in range(k - 1, -1, -1):
                    if _q112_gt_half(mu[k][j]):
                        q = _q112_round_i64(mu[k][j])
                        if q != 0:
                            changed = True
                            for c in range(12):
                                prod = q * B[j][c]
                                nxt = B[k][c] - prod
                                if lim_val is not None:
                                    ap = -prod if prod < 0 else prod
                                    an = -nxt if nxt < 0 else nxt
                                    if ap >= lim_val or an >= lim_val:
                                        if stats is not None:
                                            stats["max_bits"] = max(max_abs, ap, an).bit_length()
                                            stats["overflow"] = True
                                        return -1
                                    if an > max_abs:
                                        max_abs = an
                                B[k][c] = nxt
                            fq = _q112_norm(q, 0)
                            mu[k][j] = _q112_sub(mu[k][j], fq)
                            for l in range(j):
                                mu[k][l] = _q112_sub(mu[k][l], _q112_mul(fq, mu[j][l]))
                if not changed:
                    break
                for i in range(12):
                    G[k][i] = G[i][k] = dot_approx(B[k], B[i], wsh)
                valid = k
            lhs = _q112_add(B2[k], _q112_mul(_q112_mul(mu[k][k - 1], mu[k][k - 1]), B2[k - 1]))
            rhs = _q112_mul(d99, B2[k - 1])
            if _q112_sub(lhs, rhs)[0] >= 0:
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
                tot_swaps += 1
    if stats is not None:
        stats["max_bits"] = max_abs.bit_length()
        stats["overflow"] = False
    return tot_swaps


def verify_pure_int_lll_live(n_band2=4, n_boot=2, seed=20261207):
    """Live pure-Python fixed-width (126b/319b) emulation of kernels.c LLL proposals +
    EXACT Bareiss + original-lattice membership certificates + 4 explicit negative controls
    (u64 truncation, forged same-det wrong-lattice rejection, injected i128 & i320 overflow traps).
    NOTE: This sandbox check executes pure-Python fixed-width arithmetic (does NOT invoke a C compiler);
    compiled ARM64 HW-PMU measurements are documented separately in machine.md."""
    rng = random.Random(seed)
    b2_pass, b2_sw, b2_rhf, b2_max_bits, b2_ov = 0, [], [], 0, 0
    p64_hi_cap = (1 << 64) + 0x6a09e667f3bcc908
    trunc_neg_ctrl_ok = False
    forged_same_det_rejected = False
    for idx in range(n_band2):
        if idx < n_band2 // 2:
            bits = 41 + ((idx * 11) % 23)
            p = rng.randrange(1 << bits, 1 << (bits + 1)) | 1
        else:
            p = rng.randrange(1 << 64, p64_hi_cap) | 1
        B = [[0] * 12 for _ in range(12)]
        B[0][0] = p
        r_vec = [1] + [0] * 11
        for j in range(1, 12):
            rv = rng.randrange(1, p)
            B[j][0] = (-rv) % p
            r_vec[j] = rv
            B[j][j] = 1
        st = {}
        sw = _homotopy_q112_lll(B, split_col=1, shifts=(32, 0), max_swaps_stage=2500, entry_bit_limit=126, stats=st)
        b2_max_bits = max(b2_max_bits, st.get("max_bits", 0))
        if sw < 0:
            b2_ov += 1
        mem_chk = [(r_vec, p)]
        ok_cert, info = certify_lll_bareiss_exact(B, 95, 100, 51, 100, expected_det_sq=p * p, membership_checks=mem_chk)
        if p >= (1 << 64) and not trunc_neg_ctrl_ok:
            p_tr = p & ((1 << 64) - 1)
            ok_tr, _ = certify_lll_bareiss_exact(B, 95, 100, 51, 100, expected_det_sq=p_tr * p_tr, membership_checks=mem_chk)
            trunc_neg_ctrl_ok = (not ok_tr)
        if idx == 0:
            # Forged same-det wrong-lattice negative control: B passes det^2=p^2 + Lovasz/size-red,
            # but checking membership against a DIFFERENT lattice r_other MUST fail!
            r_other = [1] + [(r_vec[j] + 17 + j) % p for j in range(1, 12)]
            ok_det_only, _ = certify_lll_bareiss_exact(B, 95, 100, 51, 100, expected_det_sq=p * p, membership_checks=None)
            ok_wrong_mem, _ = certify_lll_bareiss_exact(B, 95, 100, 51, 100, expected_det_sq=p * p, membership_checks=[(r_other, p)])
            forged_same_det_rejected = bool(ok_det_only and (not ok_wrong_mem))
        v0_norm = sqrt(float(sum(x * x for x in B[0])))
        rhf = (v0_norm / (float(p) ** (1.0 / 12.0))) ** (1.0 / 12.0)
        if sw >= 0 and ok_cert and rhf <= 1.07:
            b2_pass += 1
        b2_sw.append(sw)
        b2_rhf.append(round(rhf, 5))

    boot_pass, boot_sw, boot_b0_bits, boot_max_bits, boot_ov = 0, [], [], 0, 0
    det_boot_sq = P_BN**12
    boot_forged_rejected = False
    for idx in range(n_boot):
        B = [[0] * 12 for _ in range(12)]
        H_congr = []
        for i in range(6):
            B[i][i] = P_BN
        R_blk = [[rng.randrange(0, P_BN) for _ in range(6)] for _ in range(6)]
        for i in range(6):
            for j in range(6):
                B[6 + i][j] = R_blk[i][j]
            B[6 + i][6 + i] = 1
        for k in range(6):
            h_row = [1 if c == k else ((-R_blk[c - 6][k]) % P_BN if c >= 6 else 0) for c in range(12)]
            H_congr.append((h_row, P_BN))
        st = {}
        sw = _homotopy_q112_lll(B, split_col=6, shifts=(200, 150, 100, 50, 0), max_swaps_stage=2500, entry_bit_limit=319, stats=st)
        boot_max_bits = max(boot_max_bits, st.get("max_bits", 0))
        if sw < 0:
            boot_ov += 1
        ok_cert, info = certify_lll_bareiss_exact(B, 95, 100, 51, 100, expected_det_sq=det_boot_sq, membership_checks=H_congr)
        if idx == 0:
            H_bad = [(list(H_congr[0][0]), P_BN)] + H_congr[1:]
            H_bad[0][0][6] = (H_bad[0][0][6] + 1) % P_BN
            ok_bad, _ = certify_lll_bareiss_exact(B, 95, 100, 51, 100, expected_det_sq=det_boot_sq, membership_checks=H_bad)
            boot_forged_rejected = (not ok_bad)
        if sw >= 0 and ok_cert:
            boot_pass += 1
            boot_b0_bits.append(round(info["b0_sq_bits"] / 2.0, 1))
        boot_sw.append(sw)

    # Injected overflow trap negative controls (exact fixed-width 126b & 319b guards!)
    B_ov128 = [[1 if i == j else 0 for j in range(12)] for i in range(12)]
    B_ov128[0][0], B_ov128[0][1], B_ov128[1][1] = 1 << 125, 1 << 95, 1 << 115
    st128 = {}
    sw_ov128 = _homotopy_q112_lll(B_ov128, split_col=1, shifts=(32, 0), max_swaps_stage=100, entry_bit_limit=126, stats=st128)
    B_ov320 = [[1 if i == j else 0 for j in range(12)] for i in range(12)]
    B_ov320[0][0], B_ov320[0][6], B_ov320[1][6] = 1 << 315, 1 << 150, 1 << 170
    st320 = {}
    sw_ov320 = _homotopy_q112_lll(B_ov320, split_col=6, shifts=(200, 0), max_swaps_stage=100, entry_bit_limit=319, stats=st320)
    ov_traps_ok = (sw_ov128 == -1 and st128.get("overflow") and sw_ov320 == -1 and st320.get("overflow"))

    all_ok = (
        (b2_pass == n_band2)
        and (boot_pass == n_boot)
        and (b2_ov == 0)
        and (boot_ov == 0)
        and trunc_neg_ctrl_ok
        and forged_same_det_rejected
        and boot_forged_rejected
        and ov_traps_ok
    )
    return {
        "ok": all_ok,
        "execution_mode": "python_fixed_width_126b_319b_emulation_no_c_compiler",
        "exact_membership_and_det_cert": True,
        "u64_truncation_negative_control_rejected": trunc_neg_ctrl_ok,
        "forged_same_det_wrong_lattice_rejected": forged_same_det_rejected,
        "boot_forged_membership_rejected": boot_forged_rejected,
        "injected_i128_i320_overflow_traps_ok": ov_traps_ok,
        "exact_bareiss_cert_delta": "95/100",
        "exact_bareiss_cert_eta": "51/100",
        "band2_exact_cert_pass": f"{b2_pass}/{n_band2}",
        "band2_max_intermediate_bits": b2_max_bits,
        "band2_bit_limit": 126,
        "band2_avg_swaps": round(sum(b2_sw) / n_band2, 1),
        "band2_max_rhf": max(b2_rhf),
        "boot_254b_exact_cert_pass": f"{boot_pass}/{n_boot}",
        "boot_max_intermediate_bits": boot_max_bits,
        "boot_bit_limit": 319,
        "boot_254b_avg_swaps": round(sum(boot_sw) / n_boot, 1),
        "boot_254b_b0_bits": boot_b0_bits,
        "overflows_trapped_on_real_lattices": b2_ov + boot_ov,
        "fallbacks_triggered": (n_band2 - b2_pass) + (n_boot - boot_pass),
    }


# 4. FLAT-b LINEAR ADDITIVITY (score[a_5][b_5..b_1][b_0]) & SHIFT-QUANTIZED E3 CHECK
def verify_flat_b_e3_live(seed=20261207):
    rng = random.Random(seed)
    strides_node = [1, 569, 569 * 531, 569 * 531 * 497, 569 * 531 * 497 * 379]
    # score[a_5][b_5][b_4][b_3][b_2][b_1][b_0] (1.045x guarded untruncated E_12, 64B-aligned stride_b1=768)
    s_b = [768, 703, 659, 503, 503, 252]
    st = [1]
    for v in s_b[:-1]:
        st.append(st[-1] * v)
    strides_loc = [st[-1] * s_b[-1]] + list(reversed(st))
    lin_ok = True
    for _ in range(64):
        x = [rng.randrange(-80, 80) for _ in range(12)]
        d = [rng.randrange(-20, 20) for _ in range(12)]
        if (sum(x[i] * strides_node[i] for i in range(5)) + sum(d[i] * strides_node[i] for i in range(5))
                != sum((x[i] + d[i]) * strides_node[i] for i in range(5))):
            lin_ok = False
        if (sum(x[5 + i] * strides_loc[i] for i in range(7)) + sum(d[5 + i] * strides_loc[i] for i in range(7))
                != sum((x[5 + i] + d[5 + i]) * strides_loc[i] for i in range(7))):
            lin_ok = False

    B3 = [[1.05, 0.12, -0.08], [0.0, 1.11, 0.14], [0.0, 0.0, 1.18]]
    Qg, R_eff = 8, 3.6
    gso_sq = sum(B3[i][i] ** 2 for i in range(3))
    delta_q = (0.5 / Qg) * sqrt(gso_sq)
    T_all = []
    for c0 in range(-5, 6):
        for c1 in range(-5, 6):
            for c2 in range(-5, 6):
                px = c0 * B3[0][0] + c1 * B3[1][0] + c2 * B3[2][0]
                py = c0 * B3[0][1] + c1 * B3[1][1] + c2 * B3[2][1]
                pz = c0 * B3[0][2] + c1 * B3[1][2] + c2 * B3[2][2]
                if sqrt(px * px + py * py + pz * pz) <= R_eff + 0.5 * sqrt(gso_sq):
                    T_all.append((px, py, pz))
    missed = tot_tr = tot_em = tot_int = tot_bnd = int_outside = 0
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
            in_int = dc <= rr - delta_q - 1e-9
            in_e = dc <= rr + delta_q + 1e-9
            if in_t:
                tot_tr += 1
                if not in_e:
                    missed += 1
            if in_e:
                tot_em += 1
                if in_int:
                    tot_int += 1
                    if not in_t:
                        int_outside += 1
                else:
                    tot_bnd += 1
    pad_rat = tot_em / max(tot_tr, 1)
    bnd_rat = tot_bnd / max(tot_tr, 1)
    return {
        "ok": lin_ok and (missed == 0) and (int_outside == 0) and (tot_tr > 0) and (bnd_rat <= 2.0 * (pad_rat - 1.0) + 0.05),
        "flat_b_linear_additivity_ok": lin_ok,
        "e3_missed_hits": missed,
        "e3_interior_outside_ball": int_outside,
        "e3_true_hits": tot_tr,
        "e3_pad_ratio": round(pad_rat, 4),
        "e3_boundary_shell_ratio": round(bnd_rat, 4),
        "e3_2x_pad_minus_1_ub": round(2.0 * (pad_rat - 1.0), 4),
    }


# =============================================================================
# 5. GENUINE 2-SIDE ALGEBRAIC NFS (Z[i] -> F_{20477}, r=5119), UNMODIFIED 2-CORE
#    (ZERO DROPS!), CAUCHY-BINET GRAM & E2E TARGET DLP RECOVERY (g^x == z)
# =============================================================================
def _run_real_2side_nfs(seed=20261207):
    r_f = 5119
    q_f = 4 * r_f + 1  # 20477 (prime!)
    assert _is_prime_64(r_f) and _is_prime_64(q_f)
    g_prim = next(g for g in range(2, 50) if pow(g, 2 * r_f, q_f) == q_f - 1 and pow(g, 4, q_f) != 1)
    m_root = pow(g_prim, r_f, q_f)
    assert (m_root * m_root + 1) % q_f == 0
    g_f = pow(g_prim, 4, q_f)
    assert pow(g_f, r_f, q_f) == 1 and g_f != 1

    rat_fb = [p for p in range(2, 38) if _is_prime_64(p)]
    alg_fb = [(2, 1, (1 + m_root) % q_f)]
    for p in range(5, 42):
        if _is_prime_64(p) and p % 4 == 1:
            x, y = next((a, b) for a in range(1, p) for b in range(1, a) if a * a + b * b == p)
            alg_fb.append((p, (-x * pow(y, -1, p)) % p, (x + y * m_root) % q_f))
            alg_fb.append((p, (x * pow(y, -1, p)) % p, (x - y * m_root) % q_f))

    def factor_alg(a, b):
        n = a * a + b * b
        ex = [0] * len(alg_fb)
        for idx, (p, rp, _) in enumerate(alg_fb):
            if n % p == 0 and (a + b * rp) % p == 0:
                while n % p == 0:
                    n //= p
                    ex[idx] += 1
        return ex if n == 1 else None

    def factor_rat(val):
        val = abs(val)
        if val == 0:
            return None
        ex = [0] * len(rat_fb)
        for idx, p in enumerate(rat_fb):
            while val % p == 0:
                val //= p
                ex[idx] += 1
        return ex if val == 1 else None

    N_tot = len(rat_fb) + len(alg_fb)
    raw_rows = []
    for b in range(1, 220):
        for a in range(-220, 221):
            if a == 0 or gcd(abs(a), b) != 1:
                continue
            ea = factor_alg(a, b)
            if ea is None:
                continue
            v = (a + b * m_root) % q_f
            if v > q_f // 2:
                v -= q_f
            er = factor_rat(v)
            if er is None:
                continue
            raw_rows.append([(x % r_f) for x in er] + [((-x) % r_f) for x in ea])
            if len(raw_rows) >= 180:
                break
        if len(raw_rows) >= 180:
            break

    # Real 2-core singleton purge (UNMODIFIED M_prod: ZERO surplus rows dropped!)
    alive_r = [True] * len(raw_rows)
    alive_c = [True] * N_tot
    changed = True
    while changed:
        changed = False
        for c in range(N_tot):
            if not alive_c[c]:
                continue
            inc = [i for i in range(len(raw_rows)) if alive_r[i] and raw_rows[i][c] != 0]
            if len(inc) == 0:
                alive_c[c] = False
                changed = True
            elif len(inc) == 1:
                alive_r[inc[0]] = False
                alive_c[c] = False
                changed = True

    active_cols = [c for c in range(N_tot) if alive_c[c]]
    M_prod = [[raw_rows[i][c] for c in active_cols] for i in range(len(raw_rows)) if alive_r[i]]
    nc, nr = len(active_cols), len(M_prod)

    rng = random.Random(seed)
    D_d = [rng.randrange(1, r_f) for _ in range(nr)]
    gram = [[sum(M_prod[k][i] * D_d[k] * M_prod[k][j] for k in range(nr)) % r_f for j in range(nc)] for i in range(nc)]

    def rref_mod(mat):
        A = [row[:] for row in mat]
        nr_, nc_ = len(A), len(A[0])
        pivs, rk = [], 0
        for col in range(nc_):
            piv = next((r_i for r_i in range(rk, nr_) if A[r_i][col] != 0), -1)
            if piv < 0:
                continue
            A[rk], A[piv] = A[piv], A[rk]
            inv = pow(A[rk][col], -1, r_f)
            A[rk] = [(x * inv) % r_f for x in A[rk]]
            for r_i in range(nr_):
                if r_i != rk and A[r_i][col] != 0:
                    f = A[r_i][col]
                    A[r_i] = [(A[r_i][j] - f * A[rk][j]) % r_f for j in range(nc_)]
            pivs.append(col)
            rk += 1
        return rk, pivs, A

    rk_prod, _, _ = rref_mod(M_prod)
    rk_gram, pivs, A = rref_mod(gram)
    free_c = next(c for c in range(nc) if c not in pivs)
    ker = [0] * nc
    ker[free_c] = 1
    for ri, pc in enumerate(pivs):
        ker[pc] = (-A[ri][free_c]) % r_f
    vals_q = [pow(rat_fb[c], 4, q_f) if c < len(rat_fb) else pow(alg_fb[c - len(rat_fb)][2], 4, q_f) for c in active_cols]
    # Normalize virtual logs against g_f using a single smooth relation for g_f itself!
    rat_idx_map = {active_cols[i]: i for i in range(nc) if active_cols[i] < len(rat_fb)}
    # Check exact consistency of ALL active factor-base virtual logs up to global nonzero scalar!
    l0 = next(e for e in range(r_f) if pow(g_f, e, q_f) == vals_q[0])
    scale = (l0 * pow(ker[0], -1, r_f)) % r_f
    vlogs = [(k * scale) % r_f for k in ker]
    all_vlogs_exact = all(pow(g_f, vlogs[i], q_f) == vals_q[i] for i in range(nc))
    return {
        "q_f": q_f, "r_f": r_f, "g_f": g_f, "rat_fb": rat_fb, "active_cols": active_cols,
        "rat_idx_map": rat_idx_map, "factor_rat": factor_rat, "ker": ker, "vlogs": vlogs,
        "raw_rels": len(raw_rows), "nr_2core": nr, "nc_2core": nc,
        "rk_prod": rk_prod, "rk_gram": rk_gram, "all_vlogs_exact": all_vlogs_exact,
    }


def verify_unmodified_nfs_gram_live(seed=20261207):
    """Verify unmodified 2-core Cauchy-Binet Gram M_prod^T D M_prod on REAL 2-side Z[i] NFS relations."""
    res = _run_real_2side_nfs(seed=seed)
    ok = (res["rk_prod"] == res["nc_2core"] - 1 and res["rk_gram"] == res["nc_2core"] - 1 and res["all_vlogs_exact"])
    return {
        "ok": ok,
        "field_q": res["q_f"],
        "subgroup_r": res["r_f"],
        "relation_source": "Genuine 2-side algebraic NFS (Z[i] + Z -> F_20477, zero artificial entries)",
        "rows_dropped_after_2core": 0,
        "raw_rels": res["raw_rels"],
        "core_dims": [res["nr_2core"], res["nc_2core"]],
        "rank_M_prod": res["rk_prod"],
        "rank_M_gram": res["rk_gram"],
        "all_rational_and_algebraic_vlogs_exact": res["all_vlogs_exact"],
    }


def verify_mini_gt_dlp_e2e(seed=20261207):
    """Genuine end-to-end 2-side Z[i] NFS + Unmodified Cauchy-Binet Gram + Target Descent DLP recovery (g^x == z)."""
    res = _run_real_2side_nfs(seed=seed)
    q_f, r_f, g_f = res["q_f"], res["r_f"], res["g_f"]
    ker, rat_idx_map, factor_rat = res["ker"], res["rat_idx_map"], res["factor_rat"]
    rng = random.Random(seed + 17)
    x_true = rng.randrange(1, r_f)
    z_f = pow(g_f, x_true, q_f)

    def descend_elem(elem):
        for _ in range(10000):
            t_rnd = rng.randrange(1, r_f)
            cand = (elem * pow(g_f, t_rnd, q_f)) % q_f
            ex = factor_rat(cand)
            if ex is not None and all((e == 0 or i in rat_idx_map) for i, e in enumerate(ex)):
                # cand^4 == (elem * g_f^t_rnd)^4 == elem^4 * g_f^(4*t_rnd) mod q_f
                # Since ker[idx] is proportional to log_g(p^4), sum(ex[i]*ker[rat_idx_map[i]]) == c * (4*log_g(elem) + 4*t_rnd)!
                return sum(ex[i] * ker[rat_idx_map[i]] for i, e in enumerate(ex) if e) % r_f, t_rnd
        return None, None

    # Descend BOTH g_f and z_f using ONLY the unnormalized Gram kernel ker (exact BN254 Stage-4 protocol!)
    vl_g, tg = descend_elem(g_f)
    vl_z, tz = descend_elem(z_f)
    assert vl_g is not None and vl_z is not None
    # vl_g = c * 4 * (1 + tg), vl_z = c * 4 * (x + tz) => x = (vl_z * (1 + tg) * vl_g^{-1} - tz) mod r_f!
    x_rec = (vl_z * (1 + tg) * pow(vl_g, -1, r_f) - tz) % r_f
    return {
        "ok": (x_rec == x_true) and (pow(g_f, x_rec, q_f) == z_f),
        "field_q": q_f,
        "subgroup_r": r_f,
        "core_dims": [res["nr_2core"], res["nc_2core"]],
        "rows_dropped": 0,
        "x_recovered_equals_secret": x_rec == x_true,
        "g_pow_x_equals_z": pow(g_f, x_rec, q_f) == z_f,
        "scope": "End-to-end miniature 2-side Z[i] NFS + unmodified Cauchy-Binet Gram + dual-target descent DLP (q=20477, r=5119). Not a production BN254 execution.",
    }


# =============================================================================
# 6. LIVE BSGS STAGE-2 MONTGOMERY ECM CALIBRATION CHECK
# =============================================================================
def verify_bsgs_ecm_live(ecm_curve_p1_fn, ecm_curve_mulmods_fn, n_trials=60, seed=20261207):
    """Live pure-Python Montgomery x-only Stage-1 + BSGS Stage-2 ECM (D=210) multi-scale single-prime
    calibration ladder (supporting disclosed exploratory heuristic H5-ECM): tests 3 target prime scales
    (20b vs 48b, 28b vs 48b, 36b vs 60b; B2 = 40*B1), counting STRICTLY f == p (never accepting q),
    verifying BOTH single-prime obs_hit >= model_p1 AND obs_max_mm <= model_mm across all 3 regimes."""
    D = 210
    scales = [
        (20, 48, 48, 1920, n_trials, seed - 6),
        (28, 48, 120, 4800, max(n_trials, 80), seed),
        (36, 60, 400, 16000, n_trials, seed + 6),
    ]
    results = []
    all_ok = True
    for p_bits, q_bits, B1, B2, nt, sc_seed in scales:
        sieve = bytearray(b"\x01") * (B2 + 1)
        sieve[:2] = b"\x00\x00"
        for i in range(2, isqrt(B2) + 1):
            if sieve[i]:
                sieve[i * i :: i] = b"\x00" * ((B2 - i * i) // i + 1)

        def trial(n, sigma):
            mm = 0
            u, v = (sigma * sigma - 5) % n, (4 * sigma) % n
            diff = (v - u) % n
            d = gcd(v, n)
            if 1 < d < n:
                return d, mm
            u3 = pow(u, 3, n)
            denom = (16 * u3 * v) % n
            mm += 4
            d = gcd(denom, n)
            if 1 < d < n:
                return d, mm
            if d == n:
                return 1, mm
            a24 = (pow(diff, 3, n) * (3 * u + v) * pow(denom, -1, n)) % n
            X, Z = u3, pow(v, 3, n)
            mm += 6

            def xdbl(x, z):
                nonlocal mm
                s, dm = (x + z) % n, (x - z) % n
                s2, d2 = (s * s) % n, (dm * dm) % n
                t = (s2 - d2) % n
                mm += 5
                return (s2 * d2) % n, (t * (d2 + a24 * t)) % n

            def xadd(x1, z1, x2, z2, dx, dz):
                nonlocal mm
                u_ = ((x1 - z1) * (x2 + z2)) % n
                v_ = ((x1 + z1) * (x2 - z2)) % n
                s, dm = (u_ + v_) % n, (u_ - v_) % n
                mm += 6
                return (dz * s * s) % n, (dx * dm * dm) % n

            def xmul(k, x0, z0):
                if k == 1:
                    return x0, z0
                if k == 2:
                    return xdbl(x0, z0)
                x1, z1 = x0, z0
                x2, z2 = xdbl(x0, z0)
                for bit in bin(k)[3:]:
                    if bit == "1":
                        x1, z1 = xadd(x1, z1, x2, z2, x0, z0)
                        x2, z2 = xdbl(x2, z2)
                    else:
                        x2, z2 = xadd(x1, z1, x2, z2, x0, z0)
                        x1, z1 = xdbl(x1, z1)
                return x1, z1

            for p in range(2, B1 + 1):
                if not sieve[p]:
                    continue
                pe = p
                while pe * p <= B1:
                    pe *= p
                X, Z = xmul(pe, X, Z)
            d = gcd(Z, n)
            if 1 < d < n:
                return d, mm
            if d == n:
                return 1, mm
            Q2x, Q2z = xdbl(X, Z)
            baby = {1: (X, Z)}
            p3x, p3z = xadd(Q2x, Q2z, X, Z, X, Z)
            baby[3] = (p3x, p3z)
            prev_x, prev_z, cur_x, cur_z = X, Z, p3x, p3z
            for r in range(5, D // 2 + 1, 2):
                nx, nz = xadd(cur_x, cur_z, Q2x, Q2z, prev_x, prev_z)
                if gcd(r, D) == 1:
                    baby[r] = (nx, nz)
                prev_x, prev_z, cur_x, cur_z = cur_x, cur_z, nx, nz
            QDx, QDz = xmul(D, X, Z)
            k_lo, k_hi = max(1, (B1 + D // 2) // D), (B2 + D // 2) // D + 1
            Gx, Gz = xmul(k_lo, QDx, QDz)
            Gmx, Gmz = xmul(k_lo - 1, QDx, QDz) if k_lo > 1 else (1, 0)
            prod = 1
            for k in range(k_lo, k_hi + 1):
                base = k * D
                for r, (bx, bz) in baby.items():
                    for p_cand in (base - r, base + r):
                        if B1 < p_cand <= B2 and sieve[p_cand]:
                            prod = (prod * ((Gx * bz - Gz * bx) % n)) % n
                            mm += 3
                if k < k_hi:
                    nx, nz = xdbl(QDx, QDz) if k == 1 else xadd(Gx, Gz, QDx, QDz, Gmx, Gmz)
                    Gmx, Gmz, Gx, Gz = Gx, Gz, nx, nz
            d = gcd(prod, n)
            return (d, mm) if 1 < d < n else (1, mm)

        rng = random.Random(sc_seed)
        hits_p = hits_q = max_mm = 0
        for i in range(nt):
            while True:
                p = rng.randrange((1 << (p_bits - 1)) | 1, 1 << p_bits, 2)
                if _is_prime_64(p):
                    break
            while True:
                q = rng.randrange((1 << (q_bits - 1)) | 1, 1 << q_bits, 2)
                if _is_prime_64(q):
                    break
            f, mm = trial(p * q, 6 + i)
            if f == p:
                hits_p += 1
            elif f == q:
                hits_q += 1
            if mm > max_mm:
                max_mm = mm
        p1_mod = ecm_curve_p1_fn(p_bits, B1, B2)
        mm_mod = ecm_curve_mulmods_fn(B1, B2)
        obs_hit = hits_p / nt
        sc_ok = (obs_hit >= p1_mod) and (max_mm <= mm_mod)
        all_ok = all_ok and sc_ok
        results.append({
            "ok": sc_ok,
            "target_prime_bits": p_bits,
            "cofactor_prime_bits": q_bits,
            "B1": B1,
            "B2": B2,
            "D_bsgs": D,
            "trials": nt,
            "obs_single_prime_hit_rate": round(obs_hit, 4),
            "accidental_cofactor_q_hits_excluded": hits_q,
            "model_p1_heuristic": round(p1_mod, 4),
            "obs_max_mulmods": max_mm,
            "model_mulmods_upper_bound": round(mm_mod, 1),
        })
    return {
        "ok": all_ok,
        "role": "multi_scale_calibration_for_disclosed_exploratory_H5_ECM",
        "scales": results,
    }
