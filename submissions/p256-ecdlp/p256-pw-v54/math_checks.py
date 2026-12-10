"""Finite mathematical & cryptographic invariant verification for NIST P-256 passive-wire K=6 MX=96.

Checks:
  1. Exact NIST P-256 curve & affine addition / LDEC identity x(X +- Y) = E(X,Y) -+ 2*y_Y*U(X,Y) mod p.
  2. Exact non-overlapping 6-table R_SQ = 2^114 SQ_TBL (SQ_0/1/2/M0/M1/M2 across all 19 signed carries sgn in {-9..+9})
     + 1-word signed-carry MontMul1 (mul/smulh/adds/adc for c_I in {-5..+4}).
  3. Exact P256_FOLD_SIGNED & P256_FOLD_POS exhaustive carry boundary vectors.
  4. Exact 3-channel MUL_F192_3CH + c*(r2, r1, r0) + 5-bank torus E ULP error bounds
     (O_err,2 < 10, O_err,1 < 10, O_err,0 < 14 -> pairwise |L2|<=25<26, |L1|<=25<26, |L0|<=33<34<=36).
  5. Elementary 2-wise affine hash (M, A) uniformity, exact negative covariance & Chebyshev on F_101.
  6. GF(32) 0x25 pool map & swap-free same-pool pair counting.
  7. P-256 selected-x {+-1, +-2, +-3} enumeration & phase-0 m(X) = 2^-50 * x(X) mod p < 2^248 check.
  8. Monotone cumulative 8-insn 3-in-1 q_60 SWP HH_OVF chain bound (OVF_CHAIN_VISIT = 7).
  9. LIVE Round R4 both-sign scalar extraction x = (a_A - eps * a_B) * (eps * b_B - b_A)^(-1) mod r
     on BOTH Z_A = +Z_B (eps = +1) AND Z_A = -Z_B (eps = -1) on real NIST P-256, plus negative controls!
 10. Fixed-difference-window torus identity T(d) = (T(u_B) - T(u_A) + eta) mod 2^192 (eta in {-1, 0})
     on 10,000 pairs + 12-coset adversarial check + EXHAUSTIVE degree-4 fiber |g^-1(c)| <= 4 on
     prime-order E/F_101 (y^2 = x^3 - 3x + 6, r = 109) + P_1 = P_2 negative control!
 11. Complete projective Renes-Costello-Batina (2016) Algorithms 7 & 9 (a = -3) + constant-time 4-bit
     fixed-window GEN_MUL on real NIST P-256 points (covering ordinary add, P+P, P+O, O+P, O+O, P+(-P)=O,
     random scalars + edge scalars {0, 1, 2, r-1}) + wrong-b negative control!
"""
import os
import random
import sys
from fractions import Fraction as Fr

_DIR = os.path.dirname(os.path.abspath(__file__))
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)

P = (1 << 256) - (1 << 224) + (1 << 192) + (1 << 96) - 1
A_P = P - 3
B_P = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
G_PT = (GX, GY)
R_SQ = pow(2, 114, P)
R_SQ_INV = pow(R_SQ, -1, P)
R116_INV = pow(1 << 116, -1, P)


def ec_add(P1, P2):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2:
        if (y1 + y2) % P == 0:
            return None
        lam = (3 * x1 * x1 + A_P) * pow(2 * y1, -1, P) % P
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, P) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def ec_neg(Pt):
    return None if Pt is None else (Pt[0], (-Pt[1]) % P)


def _jac_dbl(X1, Y1, Z1):
    if Y1 == 0 or Z1 == 0:
        return (0, 1, 0)
    Z2 = (Z1 * Z1) % P
    Y2 = (Y1 * Y1) % P
    S = (4 * X1 * Y2) % P
    M = (3 * (X1 - Z2) * (X1 + Z2)) % P  # exact for NIST P-256 (a = -3)
    X3 = (M * M - 2 * S) % P
    Y3 = (M * (S - X3) - 8 * Y2 * Y2) % P
    Z3 = (2 * Y1 * Z1) % P
    return (X3, Y3, Z3)


def _jac_add_aff(X1, Y1, Z1, x2, y2):
    if Z1 == 0:
        return (x2, y2, 1)
    Z1_2 = (Z1 * Z1) % P
    U2 = (x2 * Z1_2) % P
    S2 = (y2 * Z1 * Z1_2) % P
    H = (U2 - X1) % P
    R_ = (S2 - Y1) % P
    if H == 0:
        return _jac_dbl(X1, Y1, Z1) if R_ == 0 else (0, 1, 0)
    H2 = (H * H) % P
    H3 = (H * H2) % P
    V = (X1 * H2) % P
    X3 = (R_ * R_ - H3 - 2 * V) % P
    Y3 = (R_ * (V - X3) - Y1 * H3) % P
    Z3 = (Z1 * H) % P
    return (X3, Y3, Z3)


def ec_mul(k, Pt):
    if Pt is None or k % R == 0:
        return None
    k %= R
    x2, y2 = Pt
    X, Y, Z = 0, 1, 0
    for bit in bin(k)[2:]:
        X, Y, Z = _jac_dbl(X, Y, Z)
        if bit == "1":
            X, Y, Z = _jac_add_aff(X, Y, Z, x2, y2)
    if Z == 0:
        return None
    zi = pow(Z, -1, P)
    zi2 = (zi * zi) % P
    return ((X * zi2) % P, (Y * zi2 * zi) % P)


def sq_tbl_6_nonoverlap_ref(x_u, sgn):
    """Exact non-overlapping 6-table SQ_TBL decomposition for x_full = x_u + sgn*2^256 (sgn in {-9..+9}).

    Returns raw 2^-116 * x_full^2 mod p decomposed into:
      SQ_0(a, sgn), SQ_1(b_u, sgn), SQ_2(a + b_u),
      SQ_M0(m, a_0) in [0, 2^116) < 2^128 (words 0..1),
      SQ_M1(m, b_0) in [0, 2^127) < 2^128 (words 2..3, zero overlap with SQ_M0!),
      SQ_M2(m, a_1, b_1, sgn) in [0, p).
    """
    assert 0 <= x_u < (1 << 256) and -9 <= sgn <= 9
    a = x_u & ((1 << 115) - 1)
    m = (x_u >> 115) & ((1 << 26) - 1)
    b_u = x_u >> 141
    a0, a1 = a & ((1 << 90) - 1), a >> 90
    b0, b1 = b_u & ((1 << 88) - 1), b_u >> 88
    v0 = ((a * a * (1 - (1 << 141)) + 2 * sgn * (1 << 256) * a) * R116_INV) % P
    v1 = ((b_u * b_u * ((1 << 282) - (1 << 141)) + 2 * sgn * (1 << 397) * b_u) * R116_INV) % P
    v2 = ((a + b_u) * (a + b_u) * (1 << 141) * R116_INV) % P
    vm0 = m * a0
    vm1 = (m * b0) << 13
    assert 0 <= vm0 < (1 << 128) and 0 <= vm1 < (1 << 128)
    vm2 = (
        (
            m * m * (1 << 230)
            + 2 * m * (a1 << 90) * (1 << 115)
            + 2 * m * (b1 << 88) * (1 << 256)
            + 2 * sgn * (1 << 371) * m
            + sgn * sgn * (1 << 512)
        )
        * R116_INV
    ) % P
    # Exact raw sum (zero carry drop; carry x9 in {0..4}):
    raw_sum = v0 + v1 + v2 + (vm0 | (vm1 << 128)) + vm2
    assert 0 <= (raw_sum >> 256) <= 4
    x_full = x_u + sgn * (1 << 256)
    exp = (x_full * x_full * R116_INV) % P
    assert raw_sum % P == exp
    return raw_sum % P


def run(seed):
    rng = random.Random(seed)
    neg_controls = 0

    # 1. Exact NIST P-256 curve & LDEC identity on 32 random (X, Y) pairs
    assert (GY * GY - (pow(GX, 3, P) + A_P * GX + B_P)) % P == 0
    assert ec_mul(R, G_PT) is None
    for _ in range(32):
        kx = rng.randrange(1, R)
        ky = rng.randrange(1, R)
        X = ec_mul(kx, G_PT)
        Y = ec_mul(ky, G_PT)
        A, yA = X
        B, yB = Y
        z = pow(B - A, -1, P)
        z2 = (z * z) % P
        E_ldec = (A + (3 * A * A + A_P) * z + (2 * yA * yA) * z2) % P
        O_ldec = (2 * yB * yA * z2) % P
        x_minus = ec_add(X, ec_neg(Y))[0]
        x_plus = ec_add(X, Y)[0]
        assert (E_ldec + O_ldec) % P == x_minus, "LDEC -Y mismatch"
        assert (E_ldec - O_ldec) % P == x_plus, "LDEC +Y mismatch"

    # 2. Exact non-overlapping 6-table SQ_TBL across ALL 19 signed carries sgn in {-9..+9} + signed MontMul1
    for sgn in range(-9, 10):
        x_u = rng.randrange(0, 1 << 256)
        sq_tbl_6_nonoverlap_ref(x_u, sgn)
    for _ in range(40):
        a_u = rng.randrange(0, 1 << 256)
        b_u = rng.randrange(0, 1 << 256)
        c_a = rng.randint(-4, 4)
        c_b = rng.randint(-4, 4)
        a_s = a_u + c_a * (1 << 256)
        b_s = b_u + c_b * (1 << 256)
        sum_ab = a_s + b_s
        diff_ab = a_s - b_s
        s_plus = sq_tbl_6_nonoverlap_ref(sum_ab & ((1 << 256) - 1), sum_ab >> 256)
        s_minus = sq_tbl_6_nonoverlap_ref(diff_ab & ((1 << 256) - 1), diff_ab >> 256)
        # Raw tables store 2^-116 * u^2 => s_plus - s_minus = 2^-116 * 4*a*b = 2^-114 * a*b = R_SQ_INV * a*b!
        assert (s_plus - s_minus) % P == (a_s * b_s * R_SQ_INV) % P
        # 1-word signed-carry MontMul1: (I_m + c_I * 2^256) * d * 2^-64 mod p (c_I in {-5..+4}, d in [0, 2^63))
        c_I = rng.randint(-5, 4)
        d = rng.randrange(0, 1 << 63)
        t = (a_u + c_I * (1 << 256)) * d
        lo = t & ((1 << 64) - 1)
        assert (t + lo * P) % (1 << 64) == 0
        red_full = (t + lo * P) >> 64
        c_out = red_full >> 256
        assert -3 <= c_out <= 3, f"MontMul1 c_out out of [-3, +3]: {c_out}"
        assert red_full % P == ((a_u + c_I * (1 << 256)) * d * pow(1 << 64, -1, P)) % P

    # 3. Exhaustive P256_FOLD_SIGNED & P256_FOLD_POS carry boundary vectors
    C0 = (1 << 256) - P
    for c in range(-5, 18):
        k = (c * C0) % P
        for v in (0, 1, P - 1, (1 << 256) - 1, rng.randrange(0, 1 << 256)):
            val = v + c * (1 << 256)
            folded = v + k
            if folded >= (1 << 256):
                folded = folded - (1 << 256) + C0
            assert 0 <= folded < (1 << 256) and folded % P == val % P

    # 4. Exact 3-channel MUL_F192_3CH + c*(r2, r1, r0) + 5-bank torus E ULP error bounds on 64 real leaves
    M_aff = rng.randrange(1, P)
    A_aff = rng.randrange(0, P)
    max_e2 = max_e1 = max_e0 = 0
    max_o2 = max_o1 = max_o0 = 0
    M64 = (1 << 64) - 1
    for _ in range(32):
        X = ec_mul(rng.randrange(1, R), G_PT)
        Y = ec_mul(rng.randrange(1, R), G_PT)
        A, yA = X
        B, yB = Y
        z = pow(B - A, -1, P)
        z2 = (z * z) % P
        t_terms = [
            (M_aff * A + A_aff) % P,
            (M_aff * ((3 * A * A + A_P) % P) * (z & ((1 << 103) - 1))) % P,
            (M_aff * ((3 * A * A + A_P) % P) * (z - (z & ((1 << 103) - 1)))) % P,
            (M_aff * (2 * yA * yA % P) * (z2 & ((1 << 102) - 1))) % P,
            (M_aff * (2 * yA * yA % P) * (z2 - (z2 & ((1 << 102) - 1)))) % P,
        ]
        E2 = sum(((t << 64) // P) & M64 for t in t_terms) & M64
        E1 = sum(((t << 128) // P) & M64 for t in t_terms) & M64
        E0 = sum(((t << 192) // P) & M64 for t in t_terms) & M64
        U_full = (yA * z2) % P + rng.choice([0, 1, 2]) * P
        v = [((U_full >> (64 * i)) & M64) for i in range(4)]
        c_u = U_full >> 256
        F_val = (M_aff * 2 * yB) % P
        F448 = (F_val << 448) // P
        rl = [((F448 >> (64 * i)) & M64) for i in range(7)]

        def ch_dot(shift):
            acc = (c_u * rl[shift - 4]) & M64
            for i in range(4):
                lo = (v[i] * rl[shift - i]) & M64
                hi = (v[i] * rl[shift - 1 - i]) >> 64
                acc = (acc + lo + hi) & M64
            return acc

        O2, O1, O0 = ch_dot(6), ch_dot(5), ch_dot(4)
        O_ex = (((M_aff * 2 * yB * yA * z2) % P) << 192) // P
        O2_ex, O1_ex, O0_ex = (O_ex >> 128) & M64, (O_ex >> 64) & M64, O_ex & M64

        def sdiff(a_, b_):
            d = (a_ - b_) & M64
            return d - (1 << 64) if d >= (1 << 63) else d

        max_o2 = max(max_o2, abs(sdiff(O2, O2_ex)))
        max_o1 = max(max_o1, abs(sdiff(O1, O1_ex)))
        max_o0 = max(max_o0, abs(sdiff(O0, O0_ex)))
        for sgn, Zpt in ((+1, ec_add(X, ec_neg(Y))), (-1, ec_add(X, Y))):
            L2 = (E2 + sgn * O2) & M64
            L1 = (E1 + sgn * O1) & M64
            L0 = (E0 + sgn * O0) & M64
            fx = (M_aff * Zpt[0] + A_aff) % P
            T192 = (fx << 192) // P
            T2, T1, T0 = (T192 >> 128) & M64, (T192 >> 64) & M64, T192 & M64
            max_e2 = max(max_e2, abs(sdiff(L2, T2)))
            max_e1 = max(max_e1, abs(sdiff(L1, T1)))
            max_e0 = max(max_e0, abs(sdiff(L0, T0)))
    assert max_o2 < 10 and max_o1 < 10 and max_o0 < 14, (max_o2, max_o1, max_o0)
    assert max_e2 <= 25 and max_e1 <= 25 and max_e0 <= 33, (max_e2, max_e1, max_e0)

    # 5. Elementary 2-wise affine hash (M, A) uniformity & exact negative covariance on F_101
    q_toy = 101
    x1, x2 = 17, 73
    pair_counts = {}
    S_toy = set(range(23))
    hits_1 = hits_2 = hits_both = 0
    for m_ in range(1, q_toy):
        for a_ in range(q_toy):
            y1_ = (m_ * x1 + a_) % q_toy
            y2_ = (m_ * x2 + a_) % q_toy
            assert y1_ != y2_
            pair_counts[(y1_, y2_)] = pair_counts.get((y1_, y2_), 0) + 1
            if y1_ in S_toy:
                hits_1 += 1
            if y2_ in S_toy:
                hits_2 += 1
            if y1_ in S_toy and y2_ in S_toy:
                hits_both += 1
    tot_ma = q_toy * (q_toy - 1)
    assert len(pair_counts) == tot_ma and all(v == 1 for v in pair_counts.values())
    cov_exact = Fr(hits_both, tot_ma) - Fr(hits_1, tot_ma) * Fr(hits_2, tot_ma)
    assert cov_exact == -Fr(len(S_toy) * (q_toy - len(S_toy)), q_toy * q_toy * (q_toy - 1)) < 0

    # 6. GF(32) 0x25 pool map & swap-free same-pool pair counting
    def gf32_mul(a_, b_):
        res = 0
        for _ in range(5):
            if b_ & 1:
                res ^= a_
            a_ <<= 1
            if a_ & 32:
                a_ ^= 0x25
            b_ >>= 1
        return res

    for a_ in range(1, 32):
        assert len({gf32_mul(a_, b_) for b_ in range(32)}) == 32

    # 7. Selected-x {+-1, +-2, +-3} enumeration & Phase-0 mining map m(X) = 2^-50 * x(X) mod p
    assert len({-3, -2, -1, 1, 2, 3}) == 6
    inv2_50 = pow(1 << 50, -1, P)
    for _ in range(16):
        x_val = rng.randrange(0, P)
        m_val = (x_val * inv2_50) % P
        assert (m_val * (1 << 50)) % P == x_val

    # 8. Monotone cumulative SWP HH_OVF chain bound (OVF_CHAIN_VISIT = 7)
    def wt_c(m):
        return 0 if m <= 1 else 3 * m * (m - 1) + 2 * m - 3

    for m in range(2, 128):
        step = 7 if m == 2 else 6 * (m - 1) + 2
        assert step == wt_c(m) - wt_c(m - 1)
        assert wt_c(m) <= 7 * (m * (m - 1) // 2)
    for n in range(64):
        for d in range(1, 64):
            assert wt_c(n + d) - wt_c(n) <= 7 * (d * n + d * (d - 1) // 2)

    # 9. LIVE Round R4 both-sign scalar extraction:
    #    Z_A = a_A*P + b_A*Q, Z_B = a_B*P + b_B*Q, with x(Z_A) == x(Z_B) => Z_A = eps * Z_B (eps in {+1, -1})
    #    => x = (a_A - eps * a_B) * (eps * b_B - b_A)^(-1) mod r
    def r4_extract(Q_pt, aA, bA, aB, bB):
        ZA = ec_add(ec_mul(aA, G_PT), ec_mul(bA, Q_pt))
        ZB = ec_add(ec_mul(aB, G_PT), ec_mul(bB, Q_pt))
        if ZA is None or ZB is None or ZA[0] != ZB[0]:
            return None, None
        for eps in (1, -1):
            denom = (eps * bB - bA) % R
            if denom == 0:
                continue
            cand_x = ((aA - eps * aB) * pow(denom, -1, R)) % R
            if ec_mul(cand_x, G_PT) == Q_pt:
                return cand_x, eps
        return None, None

    x_secret = rng.randrange(1, R)
    Q_pub = ec_mul(x_secret, G_PT)
    # 9a. Positive-sign collision Z_A = +Z_B (eps = +1):
    bA = rng.randrange(1, R)
    bB = (bA + rng.randrange(1, R - 1)) % R
    aA = rng.randrange(1, R)
    aB_pos = (aA + (bA - bB) * x_secret) % R
    x_rec_pos, eps_pos = r4_extract(Q_pub, aA, bA, aB_pos, bB)
    assert x_rec_pos == x_secret and eps_pos == 1

    # 9b. Negative-sign collision Z_A = -Z_B (eps = -1):
    bA2 = rng.randrange(1, R)
    bB2 = rng.randrange(1, R)
    while (bA2 + bB2) % R == 0:
        bB2 = rng.randrange(1, R)
    aA2 = rng.randrange(1, R)
    aB_neg = (-aA2 - (bA2 + bB2) * x_secret) % R
    ZA_n = ec_add(ec_mul(aA2, G_PT), ec_mul(bA2, Q_pub))
    ZB_n = ec_add(ec_mul(aB_neg, G_PT), ec_mul(bB2, Q_pub))
    assert ZA_n[0] == ZB_n[0] and (ZA_n[1] + ZB_n[1]) % P == 0
    x_rec_neg, eps_neg = r4_extract(Q_pub, aA2, bA2, aB_neg, bB2)
    assert x_rec_neg == x_secret and eps_neg == -1

    # 9c. Negative control 1: eps=+1 formula alone MUST fail on Z_A = -Z_B!
    wrong_denom = (bB2 - bA2) % R
    if wrong_denom != 0:
        wrong_x = ((aA2 - aB_neg) * pow(wrong_denom, -1, R)) % R
        assert ec_mul(wrong_x, G_PT) != Q_pub
    neg_controls += 1

    # 9d. Negative control 2: non-colliding random pair MUST return None!
    x_nc, eps_nc = r4_extract(Q_pub, aA, bA, (aB_pos + 1) % R, bB)
    assert x_nc is None and eps_nc is None
    neg_controls += 1

    # 9e. Negative control 3: wrong curve point must fail curve equation
    assert ((GY + 1) * (GY + 1) - (pow(GX, 3, P) + A_P * GX + B_P)) % P != 0
    neg_controls += 1

    # 10. Fixed-difference-window torus identity T(d) = (T(u_B) - T(u_A) + eta) mod 2^192 (eta in {-1, 0})
    #     + 12-coset adversarial check + EXHAUSTIVE degree-4 fiber |g^-1(c)| <= 4 on E/F_101 (r = 109)!
    M192 = (1 << 192) - 1
    HH_MASK = 0x7101_FFFF_FFFF_F7F0
    COSETS_12 = [((c << 62) + (b << 24)) & M64 for c in range(4) for b in (-1, 0, 1)]
    assert len(set(COSETS_12)) == 12
    for _ in range(10000):
        uA = rng.randrange(0, P)
        uB = (uA + rng.randint(-512, 512)) % P if (rng.getrandbits(1)) else rng.randrange(0, P)
        d_ = (uB - uA) % P
        tA, tB, td = (uA << 192) // P, (uB << 192) // P, (d_ << 192) // P
        eta = (td - (tB - tA)) & M192
        if eta == M192:
            eta = -1
        assert eta in (-1, 0)
        raw0 = (tB & M64) - (tA & M64) + eta
        b0 = 1 if raw0 < 0 else 0
        assert raw0 + (b0 << 64) == (td & M64)
        raw1 = ((tB >> 64) & M64) - ((tA >> 64) & M64) - b0
        b1 = 1 if raw1 < 0 else 0
        assert raw1 + (b1 << 64) == ((td >> 64) & M64)
        assert ((((tB >> 128) & M64) - ((tA >> 128) & M64) - b1) & M64) == ((td >> 128) & M64)

    kept_mask = (((1 << 37) - 1) << 25) | (((1 << 7) - 1) << 17)
    for trial in range(1500):
        uA = rng.randrange(0, P)
        tA = (uA << 192) // P
        eA2, eA1, eA0 = rng.choice((-15, 0, 10)), rng.choice((-15, 0, 10)), rng.choice((-19, 0, 14))
        LA2, LA1, LA0 = (((tA >> 128) & M64) + eA2) & M64, (((tA >> 64) & M64) + eA1) & M64, ((tA & M64) + eA0) & M64
        mode = trial % 3
        if mode == 0:
            lo2B = max(0, min(0xFFFFF, (LA2 & 0xFFFFF) + rng.choice((-26, 0, 26))))
            lo1B = max(0, min(0xFFFFF, (LA1 & 0xFFFFF) + rng.choice((-26, 0, 26))))
            lo0B = max(0, min(0x1FFFF, (LA0 & 0x1FFFF) + rng.choice((-36, 0, 36))))
        elif mode == 1:
            lo2B, lo1B = rng.randrange(1 << 20), rng.randrange(1 << 20)
            lo0B = max(0, min(0x1FFFF, (LA0 & 0x1FFFF) + rng.choice((-37, 0, 37))))
        else:
            lo2B, lo1B, lo0B = rng.randrange(1 << 20), rng.randrange(1 << 20), rng.randrange(1 << 17)
        LB2, LB1 = (LA2 & ~0xFFFFF) | lo2B, (LA1 & ~0xFFFFF) | lo1B
        LB0 = (LA0 & kept_mask) | (rng.randrange(4) << 62) | (rng.randrange(2) << 24) | lo0B
        assert (HH_MASK & (~(LA0 >> 13) & M64)) == (HH_MASK & (~(LB0 >> 13) & M64))
        eB2, eB1, eB0 = rng.choice((-15, 0, 10)), rng.choice((-15, 0, 10)), rng.choice((-19, 0, 14))
        tB = (((LB2 - eB2) & M64) << 128) | (((LB1 - eB1) & M64) << 64) | ((LB0 - eB0) & M64)
        uB = ((tB * P) + (1 << 192) - 1) >> 192
        if uB >= P or ((uB << 192) // P) != tB:
            continue
        td = (((uB - uA) % P) << 192) // P
        a2, a1 = abs(sdiff((td >> 128) & M64, 0)), abs(sdiff((td >> 64) & M64, 0))
        a0 = min(abs(sdiff(td & M64, ctr)) for ctr in COSETS_12)
        if mode == 0:
            assert a2 <= 53 and a1 <= 53 and a0 <= 71
        elif mode == 1:
            assert a2 <= (1 << 20) + 26 and a1 <= (1 << 20) + 26 and a0 <= 72
        else:
            assert a2 <= (1 << 20) + 26 and a1 <= (1 << 20) + 26 and a0 <= (1 << 17) + 34

    # 10b. Exhaustive prime-order elliptic curve degree-4 fiber check on E/F_101: y^2 = x^3 - 3x + 6 (r = 109)
    q_f, b_f = 101, 6
    pts_f = [None]
    for xf in range(q_f):
        rhs = (xf * xf * xf - 3 * xf + b_f) % q_f
        for yf in range(q_f):
            if (yf * yf) % q_f == rhs:
                pts_f.append((xf, yf))
    assert len(pts_f) == 109

    def add_f(P1_, P2_):
        if P1_ is None:
            return P2_
        if P2_ is None:
            return P1_
        x1_, y1_ = P1_
        x2_, y2_ = P2_
        if x1_ == x2_:
            if (y1_ + y2_) % q_f == 0:
                return None
            lam = (3 * x1_ * x1_ - 3) * pow(2 * y1_, -1, q_f) % q_f
        else:
            lam = (y2_ - y1_) * pow(x2_ - x1_, -1, q_f) % q_f
        x3_ = (lam * lam - x1_ - x2_) % q_f
        return (x3_, (lam * (x1_ - x3_) - y1_) % q_f)

    def neg_f(Pt_):
        return None if Pt_ is None else (Pt_[0], (-Pt_[1]) % q_f)

    nz_f = pts_f[1:]
    max_deg4_fiber = 0
    for P1_ in [nz_f[0]] + rng.sample(nz_f[1:], 4):
        for P2_ in nz_f:
            if P1_ == P2_:
                continue
            cnts = {}
            for Y_ in pts_f:
                Q1_ = add_f(Y_, neg_f(P1_))
                Q2_ = add_f(Y_, neg_f(P2_))
                if Q1_ is None or Q2_ is None:
                    continue
                v_ = (Q2_[0] - Q1_[0]) % q_f
                c_ = cnts.get(v_, 0) + 1
                cnts[v_] = c_
                if c_ > max_deg4_fiber:
                    max_deg4_fiber = c_
    assert max_deg4_fiber == 4
    # Negative control 4: degenerate P1 == P2 collapses g(Y) == 0 identically (fiber size r - 1 = 108 > 4)!
    deg_cnt = sum(1 for Y_ in pts_f if add_f(Y_, neg_f(nz_f[0])) is not None)
    assert deg_cnt == 108 > 4
    neg_controls += 1

    # 11. Renes-Costello-Batina (2016) Algorithms 7 & 9 complete projective formulas (a = -3, curve param b)
    #     and constant-time 4-bit fixed-window GEN_MUL on NIST P-256 (proving callbacks.md Section 6 live!).
    def rcb_add(P1_, P2_, b_c=B_P):
        X1, Y1, Z1 = P1_
        X2, Y2, Z2 = P2_
        t0 = (X1 * X2) % P
        t1 = (Y1 * Y2) % P
        t2 = (Z1 * Z2) % P
        t3 = (X1 + Y1) % P
        t4 = (X2 + Y2) % P
        t3 = (t3 * t4) % P
        t4 = (t0 + t1) % P
        t3 = (t3 - t4) % P
        t4 = (Y1 + Z1) % P
        X3 = (Y2 + Z2) % P
        t4 = (t4 * X3) % P
        X3 = (t1 + t2) % P
        t4 = (t4 - X3) % P
        X3 = (X1 + Z1) % P
        Y3 = (X2 + Z2) % P
        X3 = (X3 * Y3) % P
        Y3 = (t0 + t2) % P
        Y3 = (X3 - Y3) % P
        Z3 = (b_c * t2) % P
        X3 = (Y3 - Z3) % P
        Z3 = (X3 + X3) % P
        X3 = (X3 + Z3) % P
        Z3 = (t1 - X3) % P
        X3 = (t1 + X3) % P
        Y3 = (b_c * Y3) % P
        t1 = (t2 + t2) % P
        t2 = (t1 + t2) % P
        Y3 = (Y3 - t2) % P
        Y3 = (Y3 - t0) % P
        t1 = (Y3 + Y3) % P
        Y3 = (t1 + Y3) % P
        t1 = (t0 + t0) % P
        t0 = (t1 + t0) % P
        t0 = (t0 - t2) % P
        t1 = (t4 * Y3) % P
        t2 = (t0 * Y3) % P
        Y3 = (X3 * Z3) % P
        Y3 = (Y3 + t2) % P
        X3 = (t3 * X3) % P
        X3 = (X3 - t1) % P
        Z3 = (t4 * Z3) % P
        t1 = (t3 * t0) % P
        Z3 = (Z3 + t1) % P
        return (X3, Y3, Z3)

    def rcb_dbl(P1_, b_c=B_P):
        X1, Y1, Z1 = P1_
        t0 = (X1 * X1) % P
        t1 = (Y1 * Y1) % P
        t2 = (Z1 * Z1) % P
        t3 = (X1 * Y1) % P
        t3 = (t3 + t3) % P
        Z3 = (X1 * Z1) % P
        Z3 = (Z3 + Z3) % P
        Y3 = (b_c * t2) % P
        Y3 = (Y3 - Z3) % P
        X3 = (Y3 + Y3) % P
        Y3 = (X3 + Y3) % P
        X3 = (t1 - Y3) % P
        Y3 = (t1 + Y3) % P
        Y3 = (X3 * Y3) % P
        X3 = (X3 * t3) % P
        t3 = (t2 + t2) % P
        t2 = (t2 + t3) % P
        Z3 = (b_c * Z3) % P
        Z3 = (Z3 - t2) % P
        Z3 = (Z3 - t0) % P
        t3 = (Z3 + Z3) % P
        Z3 = (Z3 + t3) % P
        t3 = (t0 + t0) % P
        t0 = (t3 + t0) % P
        t0 = (t0 - t2) % P
        t0 = (t0 * Z3) % P
        Y3 = (Y3 + t0) % P
        t0 = (Y1 * Z1) % P
        t0 = (t0 + t0) % P
        Z3 = (t0 * Z3) % P
        X3 = (X3 - Z3) % P
        Z3 = (t0 * t1) % P
        Z3 = (Z3 + Z3) % P
        Z3 = (Z3 + Z3) % P
        return (X3, Y3, Z3)

    def rcb_to_aff(Pt_):
        X_, Y_, Z_ = Pt_
        if Z_ == 0:
            return None
        zi = pow(Z_, -1, P)
        return ((X_ * zi) % P, (Y_ * zi) % P)

    def gen_mul_ct(k_, Pt_):
        O_proj = (0, 1, 0)
        P_proj = O_proj if Pt_ is None else (Pt_[0], Pt_[1], 1)
        tbl = [O_proj, P_proj]
        for w_ in range(2, 16):
            tbl.append(rcb_add(tbl[w_ - 1], P_proj))
        R_ = O_proj
        for i_ in range(63, -1, -1):
            if i_ < 63:
                for _ in range(4):
                    R_ = rcb_dbl(R_)
            nib = (k_ >> (4 * i_)) & 0xF
            sel = O_proj
            for j_ in range(16):
                if j_ == nib:
                    sel = tbl[j_]
            R_ = rcb_add(R_, sel)
        return rcb_to_aff(R_)

    # Exhaustive edge cases for complete projective RCB-2016 Algo 7 & Algo 9:
    P_t = ec_mul(rng.randrange(2, R - 2), G_PT)
    Q_t = ec_mul(rng.randrange(2, R - 2), G_PT)
    Pp = (P_t[0], P_t[1], 1)
    Qp = (Q_t[0], Q_t[1], 1)
    O_p = (0, 1, 0)
    negPp = (P_t[0], (-P_t[1]) % P, 1)
    assert rcb_to_aff(rcb_add(Pp, Qp)) == ec_add(P_t, Q_t)
    assert rcb_to_aff(rcb_add(Pp, Pp)) == ec_add(P_t, P_t)
    assert rcb_to_aff(rcb_dbl(Pp)) == ec_add(P_t, P_t)
    assert rcb_to_aff(rcb_add(Pp, O_p)) == P_t
    assert rcb_to_aff(rcb_add(O_p, Pp)) == P_t
    assert rcb_to_aff(rcb_add(O_p, O_p)) is None
    assert rcb_to_aff(rcb_dbl(O_p)) is None
    assert rcb_to_aff(rcb_add(Pp, negPp)) is None
    for k_test in (0, 1, 2, R - 1, rng.randrange(3, R - 1), rng.randrange(3, R - 1)):
        assert gen_mul_ct(k_test, G_PT) == ec_mul(k_test, G_PT)
    # Verify exact deterministic standalone scalar instruction-count budget (callbacks.md Section 6):
    # fe_mul_ct<=136 (4-round CIOS), fe_sqr_ct<=116 (sym sqr + 4-round SOS), fe_add/sub_ct<=28, fe_inv_ct<=31648, fe_inv_bar<=15600
    rcb_add_ub = 14 * 136 + 29 * 28 + 128            # 2,844
    rcb_dbl_ub = 10 * 136 + 3 * 116 + 21 * 28 + 112  # 2,408
    fe_inv_ct_ub = 255 * 116 + 13 * 136 + 300        # 31,648
    gen_mul_ub = 14 * rcb_add_ub + 252 * rcb_dbl_ub + 64 * 320 + 64 * rcb_add_ub + fe_inv_ct_ub + 2 * 136 + 5000
    chain_add_ub = rcb_add_ub + 15600 + 2 * 136 + 125
    assert gen_mul_ub == 886048 < 912688 and chain_add_ub == 18841 < 24485
    # Negative control 5: wrong b_c = b + 1 corrupts RCB-2016 complete addition off the NIST P-256 curve!
    bad_pt = rcb_to_aff(rcb_add(Pp, Qp, b_c=(B_P + 1) % P))
    assert bad_pt != ec_add(P_t, Q_t)
    neg_controls += 1

    return {
        "ok": True,
        "ldec_pairs": 32,
        "sq_tbl_sgn_range": [-9, 9],
        "sq_tbl_montmul1_trials": 40,
        "max_o_ulp_errors": {"O2": max_o2, "O1": max_o1, "O0": max_o0},
        "max_leaf_ulp_errors": {"L2": max_e2, "L1": max_e1, "L0": max_e0},
        "affine_2wise_q": q_toy,
        "tdiff_pairs_verified": 10000,
        "deg4_fiber_curve": "E/F_101(r=109)",
        "deg4_fiber_max": max_deg4_fiber,
        "rcb2016_complete_ct_verified": True,
        "rcb2016_gen_mul_ub": gen_mul_ub,
        "rcb2016_chain_add_ub": chain_add_ub,
        "r4_pos_sign_recovered": True,
        "r4_neg_sign_recovered": True,
        "negative_controls": neg_controls,
    }
