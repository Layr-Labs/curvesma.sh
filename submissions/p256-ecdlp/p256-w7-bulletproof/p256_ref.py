"""Pure-Python NIST P-256 reference, 6-table 3-sign SQ_TBL, Carry-Extended
64-B/row Q_TBL_TOOM3 (96+96+s68, c_ext in [-5,+5]), real 48-col 3-window
K8_01[0..2] (101+101+54) + K8_15, real per-octad 3-window (86+85+85) X3B
Lagrange aperture, and passive-wire BankedP256Memory (p256-w5c-ship).

Author: odinfree. Pure 7-bit ASCII.
"""
from __future__ import annotations
import a64_sim

P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
R256 = 1 << 256
C0 = R256 - P
A_EC = (P - 3) % P
B_EC = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
GEN = (GX, GY)
M64 = (1 << 64) - 1

SQ_INV116 = pow(1 << 116, P - 2, P)
SQ_K0 = ((1 - (1 << 141)) * SQ_INV116) % P
SQ_K1 = (((1 << 282) - (1 << 141)) * SQ_INV116) % P
SQ_K2 = ((1 << 141) * SQ_INV116) % P
K_SQ = (4 * SQ_INV116) % P
K_SQ_INV = pow(K_SQ, -1, P)
K_SQ2 = (K_SQ * K_SQ) % P
K_SQ3 = (K_SQ2 * K_SQ) % P

# Passive-wire aperture and scratch bases (disjoint from backed RAM)
X3B_TRIG_BASE = 0x0A00_0000_0000_0000
X3B_ACT_BASE = 0x0A00_0001_0000_0000
SQ_T0_BASE = 0x7400_0000_0000_0000
SQ_T1_BASE = 0x7600_0000_0000_0000
SQ_T2_BASE = 0x7800_0000_0000_0000
Z_TRIG_BASE = 0x0900_0000_0000_0000
Z_ACT_BASE = 0x0900_0000_0000_4000
K8_TRIG_BASE = 0x0100_0000_0000_0000
K8_ACT_BASE = 0x0D00_0000_0000_0000
H_ACT_0 = 0x7100_0000_0000_0000
H_OVF_CUR = 0x7200_0000_0000_0000
HH_OVF_BASE = 0x7000_0000_0000_0000
HH_OVF_MASK = 0x7000_07FF_FFFF_EFF0
NX_OVF_BASE = 0xFFF4_0000_0000_0000
OVF_BUF_BASE = 0xFFF8_0000_0000_0000
B_LATCH_BASE = 0x0C00_0000_0000_0A40
B_META_AP = 0x0C00_0000_0000_0A80
YVIEW_BASE = 38 * (1 << 40)
SCRATCH_BASE = 0xFFC0_0000_0000_0000
C0_TBL_BASE = SCRATCH_BASE + 0x10000
Y_CTX_BASE = SCRATCH_BASE + 0x20000
GENERIC_BASE = SCRATCH_BASE + 0x40000
NX_CUR_PTR = SCRATCH_BASE + 0x60000
OUT_BUF = SCRATCH_BASE + 0x70000


def _mask(b: int) -> int:
    return (1 << b) - 1


def is_on_curve(pt) -> bool:
    if pt is None:
        return True
    x, y = pt
    return (y * y - (x * x * x + A_EC * x + B_EC)) % P == 0


def ec_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2:
        if (y1 + y2) % P == 0:
            return None
        lam = ((3 * x1 * x1 + A_EC) * pow((2 * y1) % P, -1, P)) % P
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % P, -1, P)) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def ec_mul(k: int, pt):
    k %= R
    acc = None
    cur = pt
    while k:
        if k & 1:
            acc = ec_add(acc, cur)
        cur = ec_add(cur, cur)
        k >>= 1
    return acc


def legendre_sqrt(a: int):
    """Square root mod P (P = 3 mod 4) or None if quadratic non-residue."""
    a %= P
    if a == 0:
        return 0
    if pow(a, (P - 1) // 2, P) != 1:
        return None
    r = pow(a, (P + 1) // 4, P)
    assert (r * r) % P == a
    return r


def point_from_x(x: int):
    """Return a valid NIST P-256 point (x, y) on y^2 = x^3 - 3x + b, or None."""
    x %= P
    rhs = (x * x * x + A_EC * x + B_EC) % P
    y = legendre_sqrt(rhs)
    if y is None:
        return None
    return (x, y)


def make_real_equal_sum_octad(s_seed: int, start_x: int = 1):
    """Construct 8 real NIST P-256 points (4 pairs) sharing exact sum s_h mod P.

    Every point is checked against y^2 = x^3 - 3x + b (mod P) with distinct x's
    and nonzero pair differences d_m = x_{2m+1} - x_{2m} mod P.
    """
    s_h = s_seed % P
    pairs = []
    seen_x = set()
    cand = start_x % P
    while len(pairs) < 4:
        x0 = cand % P
        x1 = (s_h - x0) % P
        cand += 1
        if x0 == x1 or x0 in seen_x or x1 in seen_x:
            continue
        p0 = point_from_x(x0)
        if p0 is None:
            continue
        p1 = point_from_x(x1)
        if p1 is None:
            continue
        assert is_on_curve(p0) and is_on_curve(p1)
        assert (p0[0] + p1[0]) % P == s_h
        seen_x.add(x0)
        seen_x.add(x1)
        pairs.append((p0, p1))
    pts = [pt for pr in pairs for pt in pr]
    return s_h, pts


def _poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] = (res[i + j] + x * y) % P
    return res


def _poly_from_roots(roots):
    pol = [1]
    for rt in roots:
        pol = _poly_mul(pol, [(-rt) % P, 1])
    return pol


def _poly_eval(pol, x: int) -> int:
    acc = 0
    for c in reversed(pol):
        acc = (acc * x + c) % P
    return acc


def build_octad_spec(pts):
    """Build exact Lagrange X3B matrices, Q_h, U_h, and 4 per-pair L_q polynomials
    from 8 real NIST P-256 points (4 pairs with equal sum s_h mod P).
    """
    assert len(pts) == 8
    xs = [pt[0] for pt in pts]
    s_h = (xs[0] + xs[1]) % P
    for m in range(4):
        assert (xs[2 * m] + xs[2 * m + 1]) % P == s_h
        assert (xs[2 * m + 1] - xs[2 * m]) % P != 0
    c_m = [(xs[2 * m] * xs[2 * m + 1]) % P for m in range(4)]
    d_m = [(xs[2 * m + 1] - xs[2 * m]) % P for m in range(4)]
    delta_m = [(c_m[m] - c_m[3]) % P for m in range(4)]
    assert delta_m[3] == 0
    # Pair quadratics P_m(x) = x^2 - s_h*x + c_m and octad degree-8 Q(x)
    p_polys = [_poly_from_roots([xs[2 * m], xs[2 * m + 1]]) for m in range(4)]
    q_poly = _poly_mul(_poly_mul(p_polys[0], p_polys[1]), _poly_mul(p_polys[2], p_polys[3]))
    assert len(q_poly) == 9 and q_poly[8] == 1
    u_poly = [c_m[3], (-s_h) % P, 1]
    # Lagrange split polynomials: Q(U)/P_m(U) = prod_{j!=m} (U + Delta_j) = a_{m,0} + a_{m,1} U + a_{m,2} U^2 + U^3
    # With acc_0 = K_SQ => J_4 = K_SQ^{-1} * Q^{-1}:
    #   t_0 = K_SQ^{-1}*Q^{-1}, t_1 = U*Q^{-1}, t_2 = K_SQ*U^2*Q^{-1}, t_3 = K_SQ^2*U^3*Q^{-1}
    #   Ip_m = K_SQ^2 / P_m = (a_{m,0}*K_SQ^3)*t_0 + (a_{m,1}*K_SQ^2)*t_1 + (a_{m,2}*K_SQ)*t_2 + t_3
    x3b_coeffs = []
    for m in range(4):
        fac = [1]
        for j in range(4):
            if j != m:
                fac = _poly_mul(fac, [delta_m[j], 1])
        assert len(fac) == 4 and fac[3] == 1
        if m < 3:
            assert fac[0] == 0, "Delta_{h,3}==0 guarantees a_{m,0}==0 for m=0,1,2!"
        x3b_coeffs.append((
            (fac[0] * K_SQ3) % P,
            (fac[1] * K_SQ2) % P,
            (fac[2] * K_SQ) % P,
        ))
    # Per-pair linear polynomials L_m(x) = (x - x_{2m+1}) / (K_SQ * d_m)
    l_polys = []
    sc_m = []
    for m in range(4):
        l_slope = (K_SQ_INV * pow(d_m[m], -1, P)) % P
        l_const = ((-xs[2 * m + 1]) * l_slope) % P
        l_polys.append((l_const, l_slope))
        # Exact Toom-3 scale factor shared by z_even and z_odd: sc_m = K_SQ^2 / d_m
        sc_m.append((K_SQ2 * pow(d_m[m], -1, P)) % P)
    return {
        "pts": pts,
        "xs": xs,
        "s_h": s_h,
        "c_m": c_m,
        "d_m": d_m,
        "delta_m": delta_m,
        "q_poly": q_poly,
        "u_poly": u_poly,
        "x3b_coeffs": x3b_coeffs,
        "l_polys": l_polys,
        "sc_m": sc_m,
    }


def build_pool_k8_48col(octad_specs):
    """Build exact 48-column 2,048-B-row 3-window K8_01[0..2] (101+101+54b)
    and degree 2..7 K8_15 linear polynomial bank evaluator for 8 octads (32 pairs).

    Column layout (48 x 32 B = 1,536 B <= 2,048 B row):
      cols  0..7 : Q_0..Q_7 linear (deg 1) terms (deg 0 constant in K8_01[2])
      cols  8..15: U_0..U_7 = c_{h,3} - s_h*x_Y linear terms (c_{h,3} in K8_01[2])
      cols 16..47: all 32 per-pair L_q(x_Y) = l_slope_q*x_Y + l_const_q
    """
    assert len(octad_specs) == 8
    poly48 = []
    for sp in octad_specs:
        poly48.append([sp["q_poly"][0], sp["q_poly"][1]])
    for sp in octad_specs:
        poly48.append([sp["u_poly"][0], sp["u_poly"][1]])
    for sp in octad_specs:
        for lc, ls in sp["l_polys"]:
            poly48.append([lc, ls])
    assert len(poly48) == 48
    return poly48


def eval_k8_48col_rows(poly48, x_y: int):
    """Split x_Y into (101, 101, 54) bits and return (k8_0, k8_1, k8_2) 48-col arrays."""
    w0 = x_y & _mask(101)
    w1 = (x_y >> 101) & _mask(101)
    w2 = x_y >> 202
    assert 0 <= w2 < (1 << 54)
    k8_0 = [(col[1] * w0) % P for col in poly48]
    k8_1 = [(col[1] * (w1 << 101)) % P for col in poly48]
    k8_2 = [(col[0] + col[1] * (w2 << 202)) % P for col in poly48]
    return k8_0, k8_1, k8_2


def eval_k8_15_terms(octad_specs, x_y: int):
    """Return 19 NONZERO terms (x_Y^8 + 3x K8_01[0..2] + 15x K8_15) for each octad.

    Zero unused or zero-padded slots! All 6 degrees deg in {2..7} (1,536 bits)
    pack tightly into the 15 K8_15 banks of widths (102, 102, 102, 103, 103) * 3:
      for each pair (deg_lo, deg_hi) in ((2,3), (4,5), (6,7)):
        b0 = x_lo[0:102]
        b1 = x_lo[102:204]
        b2 = x_lo[204:256] | (x_hi[0:50] << 52)
        b3 = x_hi[50:153]
        b4 = x_hi[153:256]
    """
    k8_0, k8_1, g_sub = eval_k8_48col_rows(build_pool_k8_48col(octad_specs), x_y)
    out = []
    for h, sp in enumerate(octad_specs):
        qp = sp["q_poly"]
        terms = [pow(x_y, 8, P), k8_0[h], k8_1[h], g_sub[h]]
        for d_lo, d_hi in ((2, 3), (4, 5), (6, 7)):
            x_lo = pow(x_y, d_lo, P)
            x_hi = pow(x_y, d_hi, P)
            ql, qh = qp[d_lo], qp[d_hi]
            b0 = x_lo & _mask(102)
            b1 = (x_lo >> 102) & _mask(102)
            b2_lo = x_lo >> 204
            b2_hi = x_hi & _mask(50)
            b3 = (x_hi >> 50) & _mask(103)
            b4 = (x_hi >> 153) & _mask(103)
            terms.append((ql * b0) % P)
            terms.append((ql * (b1 << 102)) % P)
            terms.append((ql * (b2_lo << 204) + qh * b2_hi) % P)
            terms.append((qh * (b3 << 50)) % P)
            terms.append((qh * (b4 << 153)) % P)
        assert len(terms) == 19
        assert all(t != 0 for t in terms), "Unexpected zero slot in 19-term K8 evaluation"
        assert sum(terms) % P == _poly_eval(qp, x_y)
        out.append(terms)
    return out


def to_words4(v: int) -> tuple[int, int, int, int]:
    v &= (1 << 256) - 1
    return tuple((v >> (64 * i)) & M64 for i in range(4))


def from_words4(ws) -> int:
    return sum((ws[i] & M64) << (64 * i) for i in range(4))


def frac192(v: int) -> int:
    return ((v % P) << 192) // P


def frac448(v: int) -> int:
    return ((v % P) << 448) // P


def signed64(v: int) -> int:
    v &= M64
    return v - (1 << 64) if (v >> 63) else v


def sq_eval_terms(s_mod256: int, s2_idx: int, sgn: int):
    """Evaluate 6-table 3-sign SQ_TBL strictly using hardware-supplied s2_idx!

    Fix #2 (PR #7671): NEVER recomputes s0 + s1 in Python. s2_idx comes straight
    from vals[4:6] written by AArch64 QS_MUL_CORE_81 (with ubfx #0, #51 mask!).
    """
    assert sgn in (-1, 0, 1)
    s0 = s_mod256 & _mask(115)
    m = (s_mod256 >> 115) & _mask(26)
    s1 = s_mod256 >> 141
    s2 = s2_idx & _mask(116)
    p0 = s0 & _mask(72)
    p1 = s0 >> 72
    q0 = s1 & _mask(25)
    p2 = s1 >> 25
    t0 = (SQ_K0 * s0 * s0) % P
    t1 = (SQ_K1 * s1 * s1 + SQ_INV116 * (2 * sgn * C0 * ((1 << 141) - 1) * s1 + sgn * sgn * C0 * C0)) % P
    t2 = (SQ_K2 * s2 * s2 + SQ_INV116 * 2 * sgn * C0 * s2) % P
    tm0 = m * p0
    tm1 = ((m * p1) << 8) + ((m * q0) << 77) + ((m * m) << 50)
    tm2 = (((m * p2) << 166) + sgn * m * C0) % P
    assert 0 <= tm0 < (1 << 98)
    assert 0 <= tm1 < (1 << 128)
    return tm2, tm0, tm1, t0, t1, t2


def _solve_mod_p(mat, rhs):
    n = len(rhs)
    aug = [[mat[i][j] % P for j in range(n)] + [rhs[i] % P] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if aug[r][c] != 0)
        aug[c], aug[piv] = aug[piv], aug[c]
        inv = pow(aug[c][c], -1, P)
        aug[c] = [(x * inv) % P for x in aug[c]]
        for r in range(n):
            if r != c and aug[r][c] != 0:
                fac = aug[r][c]
                aug[r] = [(aug[r][j] - fac * aug[c][j]) % P for j in range(n + 1)]
    return [aug[i][n] for i in range(n)]


_TOOM3_B = 1 << 96
_TOOM3_M = [[0, 0, 0, 0, 1] if t == "inf" else [pow(t, r, P) for r in range(5)] for t in (0, 1, -1, 2, "inf")]
_TOOM3_MT = [[_TOOM3_M[k][r] for k in range(5)] for r in range(5)]
ALPHA_Z2 = _solve_mod_p(_TOOM3_MT, [pow(_TOOM3_B, r, P) for r in range(5)])
_INV2 = pow(2, -1, P)
ALPHA_Z1 = [1, (_TOOM3_B * _INV2) % P, (P - (_TOOM3_B * _INV2) % P) % P, 0, pow(_TOOM3_B, 2, P)]


def _sext(val: int, bits: int) -> int:
    val &= (1 << bits) - 1
    return val - (1 << bits) if (val >> (bits - 1)) else val


def toom3_lookup_from_indices(e0_u96: int, e1_s99: int, e2_s98: int, e3_s99: int, e4_s68: int,
                              m_hash: int, a_hash: int, x_pt, scale: int = 1):
    """Pure passive-wire lookup into precomputed Q_TBL_TOOM3 banks (u96, s99, s98, s99, s68).

    Fix #1 (PR #7671): ZERO arithmetic on z_int! All 5 Toom-3 evaluation points
    (v0, v0+v1+v2, v0-v1+v2, v0+2*v1+4*v2, v2) are computed in real AArch64
    instructions inside eo_inc_hot_p256 and latched via 2 x ST64B!
    """
    A, yX = x_pt
    inv_sc = pow(scale, -1, P)
    ev = (
        e0_u96 & _mask(96),
        _sext(e1_s99, 99),
        _sext(e2_s98, 98),
        _sext(e3_s99, 99),
        _sext(e4_s68, 68),
    )
    c2_u = (m_hash * 2 * yX * pow(inv_sc, 2, P)) % P
    c2_A = (m_hash * 2 * yX * yX * pow(inv_sc, 2, P)) % P
    c1_A = (m_hash * (3 * A * A - 3) * inv_sc) % P
    c0_A = (m_hash * A + a_hash) % P
    rows = []
    for k in range(5):
        e = ev[k] % P
        fu_k = (c2_u * ALPHA_Z2[k] * e * e) % P
        fA_k = (c2_A * ALPHA_Z2[k] * e * e + c1_A * ALPHA_Z1[k] * e + (c0_A if k == 0 else 0)) % P
        tA_k = frac192(fA_k)
        rows.append(to_words4(fu_k) + (tA_k & M64, (tA_k >> 64) & M64, (tA_k >> 128) & M64, 0))
    return rows


class BankedP256Memory(a64_sim.FlatMemory):
    """Flat 64-bit memory with pure passive-wire decode hooks matching fabric.md,
    including real 3-window (86+85+85) per-octad X3B Lagrange bank aperture
    and zero-arithmetic 2x ST64B Z_TRIG_APERTURE (u96, s99, s98, s99, s68).
    """

    def __init__(self, toom3_cfg=None, toom3_cfgs=None, x3b_all=None, octad_specs=None):
        super().__init__()
        self.sq_terms = None
        self.toom3_cfg = toom3_cfg
        self.toom3_cfgs = toom3_cfgs  # Optional 8-entry per-X configs for composed bwd_octad_p256
        self.qt_rows = None
        self.qt_rows_by_j = {}
        self.z_trig_lo = {}
        # Real 8-octad X3B aperture: x3b_all is list of 8 (4x3) matrices (C_{h,m,0..2})
        # addressed by X3B_ACT_BASE + 896 * h + (192*m if m<3 else 576) + 64 * slot64!
        self.x3b_all = x3b_all
        self.x3b_windows = [None, None, None]  # pure passive-wire 86/85/85-bit slices of t_0, t_1, t_2
        # Pure passive-wire K8_AP_A / K8_AP_C aperture (Fix #4 PR #7675):
        self.octad_specs = octad_specs
        self.k8_trig_words = [0] * 32
        self.k8_bank_rows = None
        self.h_latch = None
        self.emitted_inline = []
        self.emitted_ovf = []
        self.force_cas_collision = False
        self.ovf_cursor = OVF_BUF_BASE
        self.zva_blocks = 0

    def populate_c0_tbl(self):
        for idx in range(16):
            val = ((idx - 8) * C0) & ((1 << 256) - 1)
            for i, w in enumerate(to_words4(val)):
                self.store64(C0_TBL_BASE + 32 * idx + 8 * i, w)

    def populate_c0_tbl_ext(self):
        # Signed 256-bit two's-complement k * C0 for k in [-8..+18]
        # Covers QS_MUL_CORE_81 ([-4,+3]), X3B_SUM_6/9 ([-4,+12]), and 19-term Q_h ([0,+18])
        for idx in range(27):
            val = ((idx - 8) * C0) & ((1 << 256) - 1)
            for i, w in enumerate(to_words4(val)):
                self.store64(C0_TBL_BASE + 32 * idx + 8 * i, w)

    def populate_y_ctx(self, y_pt):
        yY = y_pt[1]
        f448 = frac448(yY)
        for i in range(7):
            self.store64(Y_CTX_BASE + 8 * i, (f448 >> (64 * i)) & M64)
        self.store64(Y_CTX_BASE + 56, 0)
        for k in range(5):
            tk = frac192((k * C0 * yY) % P)
            for i in range(3):
                self.store64(Y_CTX_BASE + 64 + 64 * k + 8 * i, (tk >> (64 * i)) & M64)
            for i in range(3, 8):
                self.store64(Y_CTX_BASE + 64 + 64 * k + 8 * i, 0)

    def dc_zva_2048(self, addr: int) -> None:
        assert (addr & 2047) == 0, f"Unaligned DC ZVA 2048: {hex(addr)}"
        self.zva_blocks += 1

    def store64b(self, addr: int, vals) -> None:
        a = addr & M64
        if a == SQ_T0_BASE:
            # STRICTLY consumes hardware-emitted vals[4:6] as s2_idx (NO Python s0+s1!)
            s2_idx = (vals[4] & M64) | ((vals[5] & 0xFFFFFFFFFFFFF) << 64)
            self.sq_terms = sq_eval_terms(from_words4(vals[0:4]), s2_idx, signed64(vals[6]))
            self.st64b_count += 1
            return
        if a in (X3B_TRIG_BASE, X3B_TRIG_BASE + 64, X3B_TRIG_BASE + 128):
            # Pure passive-wire bit-slicing of live 256-bit t_k into (86, 85, 85)-bit bank indices!
            k = (a - X3B_TRIG_BASE) // 64
            tk = from_words4(vals[0:4])
            w0 = tk & _mask(86)
            w1 = (tk >> 86) & _mask(85)
            w2 = (tk >> 171) & _mask(85)
            self.x3b_windows[k] = (w0, w1, w2)
            self.st64b_count += 1
            return
        if Z_TRIG_BASE <= a < Z_TRIG_BASE + 8 * 128 and (a - Z_TRIG_BASE) % 64 == 0:
            # PURE bit-slice latch ONLY (ZERO arithmetic on payload words!)
            slot = (a - Z_TRIG_BASE) // 64
            j = slot >> 1
            is_hi = slot & 1
            if not is_hi:
                self.z_trig_lo[j] = tuple(v & M64 for v in vals)
            else:
                assert j in self.z_trig_lo, f"Z_TRIG_BASE+{j*128+64} written before lo"
                lo = self.z_trig_lo[j]
                e0 = lo[0] | ((lo[1] & 0xFFFFFFFF) << 64)
                e1 = lo[2] | ((lo[3] & 0x7FFFFFFFF) << 64)
                e2 = lo[4] | ((lo[5] & 0x3FFFFFFFF) << 64)
                e3 = lo[6] | ((lo[7] & 0x7FFFFFFFF) << 64)
                e4 = (vals[0] & M64) | ((vals[1] & 0xF) << 64)
                cfg = self.toom3_cfgs[j] if self.toom3_cfgs is not None else self.toom3_cfg
                assert cfg is not None, f"No toom3_cfg for slot j={j}"
                rows = toom3_lookup_from_indices(e0, e1, e2, e3, e4, *cfg)
                self.qt_rows_by_j[j] = rows
                self.qt_rows = rows
            self.st64b_count += 1
            return
        if K8_TRIG_BASE <= a < K8_TRIG_BASE + 256 and (a - K8_TRIG_BASE) % 64 == 0:
            # Pure passive-wire bit-slice latch of standard-domain x_Y^1..x_Y^7!
            off_w = (a - K8_TRIG_BASE) // 8
            for i in range(8):
                self.k8_trig_words[off_w + i] = vals[i] & M64
            if off_w == 24:
                assert self.octad_specs is not None and len(self.octad_specs) == 8
                pows = [from_words4(self.k8_trig_words[4 * d:4 * d + 4]) for d in range(7)]
                # Pure per-bank index bit-slicing into 18 static tables (K8_01[0..2] + K8_15[0..14])
                x1 = pows[0]
                w0, w1, w2 = x1 & _mask(101), (x1 >> 101) & _mask(101), (x1 >> 202) & _mask(54)
                banks = [[(sp["q_poly"][1] * w0) % P for sp in self.octad_specs],
                         [(sp["q_poly"][1] * (w1 << 101)) % P for sp in self.octad_specs],
                         [(sp["q_poly"][0] + sp["q_poly"][1] * (w2 << 202)) % P for sp in self.octad_specs]]
                for gi, (d_lo, d_hi) in enumerate(((2, 3), (4, 5), (6, 7))):
                    x_lo, x_hi = pows[d_lo - 1], pows[d_hi - 1]
                    b0 = x_lo & _mask(102)
                    b1 = (x_lo >> 102) & _mask(102)
                    b2_lo, b2_hi = x_lo >> 204, x_hi & _mask(50)
                    b3 = (x_hi >> 50) & _mask(103)
                    b4 = (x_hi >> 153) & _mask(103)
                    banks.append([(sp["q_poly"][d_lo] * b0) % P for sp in self.octad_specs])
                    banks.append([(sp["q_poly"][d_lo] * (b1 << 102)) % P for sp in self.octad_specs])
                    banks.append([(sp["q_poly"][d_lo] * (b2_lo << 204) + sp["q_poly"][d_hi] * b2_hi) % P for sp in self.octad_specs])
                    banks.append([(sp["q_poly"][d_hi] * (b3 << 50)) % P for sp in self.octad_specs])
                    banks.append([(sp["q_poly"][d_hi] * (b4 << 153)) % P for sp in self.octad_specs])
                assert len(banks) == 18
                self.k8_bank_rows = banks
            self.st64b_count += 1
            return
        if a == H_ACT_0:
            self.h_latch = (vals[0], vals[1], vals[2])
            self.st64b_count += 1
            return
        super().store64b(addr, vals)

    def load64b(self, addr: int):
        a = addr & M64
        if a in (SQ_T0_BASE, SQ_T0_BASE + 64, SQ_T0_BASE + 192, SQ_T1_BASE, SQ_T2_BASE):
            assert self.sq_terms is not None, "SQ_TBL read before latch"
            tm2, tm0, tm1, t0, t1, t2 = self.sq_terms
            self.ld64b_count += 1
            if a == SQ_T0_BASE:
                return to_words4(tm2) + (SQ_T0_BASE + 64, SQ_T1_BASE, SQ_T2_BASE, SQ_T0_BASE + 192)
            if a == SQ_T0_BASE + 64:
                return (tm0 & M64, (tm0 >> 64) & M64, tm1 & M64, (tm1 >> 64) & M64, 0, 0, 0, 0)
            if a == SQ_T0_BASE + 192:
                return to_words4(t0) + (0, 0, 0, 0)
            if a == SQ_T1_BASE:
                return to_words4(t1) + (0, 0, 0, 0)
            return to_words4(t2) + (0, 0, 0, 0)
        if X3B_ACT_BASE <= a < X3B_ACT_BASE + 8 * 896 and (a - X3B_ACT_BASE) % 64 == 0:
            # Keyed by octad h = rel // 896 and pair m:
            #   m in {0,1,2}: 6 terms (t_1, t_2 x 3 windows, 3x ld64b = 192 B each; a_{m,0} == 0!)
            #   m == 3:       9 terms (t_0, t_1, t_2 x 3 windows, 5x ld64b = 320 B)
            assert self.x3b_all is not None and len(self.x3b_all) == 8, "X3B aperture not configured"
            assert all(w is not None for w in self.x3b_windows), "X3B read before X3B_TRIG latch"
            rel = a - X3B_ACT_BASE
            oct_h = rel // 896
            rem = rel % 896
            shifts = (0, 86, 171)
            if rem < 576:
                m = rem // 192
                slot64 = (rem % 192) // 64
                assert self.x3b_all[oct_h][m][0] == 0, "Expected zero t_0 coeff for m < 3"
                base_idx = 3
                n_terms = 9
            else:
                m = 3
                slot64 = (rem - 576) // 64
                base_idx = 0
                n_terms = 9
            pair_vals = []
            for s_off in (0, 1):
                s_idx = base_idx + 2 * slot64 + s_off
                if s_idx >= n_terms:
                    pair_vals.append(0)
                else:
                    k_i, w_i = divmod(s_idx, 3)
                    coeff = self.x3b_all[oct_h][m][k_i]
                    win_val = self.x3b_windows[k_i][w_i]
                    pair_vals.append((coeff * (win_val << shifts[w_i])) % P)
            self.ld64b_count += 1
            return to_words4(pair_vals[0]) + to_words4(pair_vals[1])
        if K8_ACT_BASE <= a < K8_ACT_BASE + 18 * 256 and (a - K8_ACT_BASE) % 64 == 0:
            assert self.k8_bank_rows is not None, "K8_ACT read before K8_TRIG latch"
            rel = a - K8_ACT_BASE
            bank_i = rel // 256
            pair_i = (rel % 256) // 64
            v0 = self.k8_bank_rows[bank_i][2 * pair_i]
            v1 = self.k8_bank_rows[bank_i][2 * pair_i + 1]
            self.ld64b_count += 1
            return to_words4(v0) + to_words4(v1)
        if Z_ACT_BASE <= a < Z_ACT_BASE + 8 * 320 and (a - Z_ACT_BASE) % 64 == 0:
            rel = a - Z_ACT_BASE
            j = rel // 320
            bank = (rel % 320) // 64
            rows = self.qt_rows_by_j.get(j)
            assert rows is not None, f"Z_ACT read before Z_TRIG latch for j={j}"
            self.ld64b_count += 1
            return rows[bank]
        return super().load64b(addr)

    def cas64(self, addr: int, expected: int, desired: int) -> int:
        if (addr & M64) == H_ACT_0:
            assert self.h_latch is not None
            self.cas_count += 1
            if self.force_cas_collision:
                return 0xDEAD_BEEF_0000_0001
            self.emitted_inline.append({"label": self.h_latch, "w2": desired})
            return 0
        return super().cas64(addr, expected, desired)

    def store64(self, addr: int, val: int) -> None:
        a = addr & M64
        if a in (H_ACT_0 + 16, H_ACT_0 + 24):
            assert self.emitted_inline
            self.emitted_inline[-1]["w3" if a == H_ACT_0 + 16 else "q"] = val & M64
            return
        if Z_TRIG_BASE <= a < Z_TRIG_BASE + 8 * 128 and (a - Z_TRIG_BASE) % 8 == 0:
            off = a - Z_TRIG_BASE
            j = off // 128
            sub = off % 128
            if sub == 64:
                self.z_trig_lo[("e4l", j)] = val & M64
                return
            if sub == 72:
                assert j in self.z_trig_lo and ("e4l", j) in self.z_trig_lo, f"Z_TRIG_BASE+{j*128+72} written before lo/e4l"
                lo = self.z_trig_lo[j]
                e0 = lo[0] | ((lo[1] & 0xFFFFFFFF) << 64)
                e1 = lo[2] | ((lo[3] & 0x7FFFFFFFF) << 64)
                e2 = lo[4] | ((lo[5] & 0x3FFFFFFFF) << 64)
                e3 = lo[6] | ((lo[7] & 0x7FFFFFFFF) << 64)
                e4 = self.z_trig_lo[("e4l", j)] | ((val & 0xF) << 64)
                cfg = self.toom3_cfgs[j] if self.toom3_cfgs is not None else self.toom3_cfg
                assert cfg is not None, f"No toom3_cfg for slot j={j}"
                rows = toom3_lookup_from_indices(e0, e1, e2, e3, e4, *cfg)
                self.qt_rows_by_j[j] = rows
                self.qt_rows = rows
                return
        if OVF_BUF_BASE <= a < OVF_BUF_BASE + 0x10000:
            self.emitted_ovf.append((a, val & M64))
            super().store64(addr, val)
            return
        super().store64(addr, val)

    def ldadd64(self, addr: int, delta: int) -> int:
        if (addr & M64) == H_OVF_CUR:
            self.ldadd_count += 1
            old = self.ovf_cursor
            self.ovf_cursor = (self.ovf_cursor + delta) & M64
            return old
        return super().ldadd64(addr, delta)
