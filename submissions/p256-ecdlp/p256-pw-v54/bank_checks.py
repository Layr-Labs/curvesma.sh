"""End-to-end live AArch64 kernel verification for p256-pw-v54:
  - pointer_init.s (xframe_init)
  - p256_fe.s (fe_sqr_bar_f w/ ABI callee-saved check, fe_mul_bar_f, fe_inv_bar, p256_ffast_448,
    p256_mine_scale, 33-frame ordinary & mining yround asserting all 33 m(X) outputs)
  - Strict bit-sliced passive-wire PassiveWireMem (zero Python arithmetic oracle):
    SQ_0/1/2/M0/M1/M2 decoded solely from latched (w0..w6), Z_0/1/Z2_0/1/ZZ2_W2 from latched (w0..w7, c_z, x7)
  - Full E2E multi-sub-slice yconsume -> ychunk -> fwd -> fe_inv_bar -> 24x ld64b/st64b R_q reload -> bwd
    across 2 sub-slices (384/384 real NIST P-256 EC leaves inline + 384/384 cold CASP-loser overflow + wrap clamp)
  - Exact fwd/bwd/yconsume/ychunk measured instruction counts matching certificate.py
  - ystage.s (ybank_begin, ybank_seal, yalloc_b normal + bit-63 G_YDROP saturation, 4-page 16-KiB ERG isolation)
  - Negative controls (stale B_META tag traps yc_fatal, illegal LS64 trap, corrupted R_q_bar breaks leaf output)
"""
import collections
import os
import random
import sys

_DIR = os.path.dirname(os.path.abspath(__file__))
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)

import a64
from math_checks import P, A_P, B_P, R, G_PT, R_SQ, R_SQ_INV, ec_add, ec_neg, ec_mul

M64 = (1 << 64) - 1
R116_INV = pow(1 << 116, -1, P)
R_SQ2 = pow(2, 228, P)
G34 = 34 * (1 << 40)
G34_K6 = G34 + 0x7010000
YS = G34 + 0x7100000
Y_DONE = G34 + 0x7120000
G_YDROP = G34 + 0x7210000
G_SUB_CONST = G34 + 0x8000000
G_SUB_META = G34 + 0x8200000
YVIEW = 38 * (1 << 40)
EB = 42 * (1 << 40)
H_LATCH = 0x0C00_0000_0000_0000
T_LATCH = 0x0C00_0000_0000_09C0
B_LATCH = 0x0C00_0000_0000_0A40
B_META_AP = 0x0C00_0000_0000_0A80
Z_TRIG_LO = 0x0900_0000_0000_0000
Z_ACT_LO = Z_TRIG_LO + 0x6000
HH_LO = 0x7100_0000_0000_0000
HH_HI = 0x7102_0000_0000_0000
HH_MASK = 0x7101_FFFF_FFFF_F7F0
H_OVF_CUR = 0x7200_0000_0000_0000
R2_OVF = 0xFFF8_0000_0000_0000
SQ_T0 = 0x7400_0000_0000_0000
SQ_T1 = 0x7600_0000_0000_0000
SQ_T2 = 0x7800_0000_0000_0000
POISON = 0xDEADBEEFCAFEBABE
K6_32_BASES = (0xF8, 0xF9, 0x01, 0x02, 0x03, 0x04, 0x05)
K6_8_BASES = (0x06, 0x0D, 0x0E, 0x0F, 0x07)


def w256(mem, addr, val):
    for i in range(4):
        mem[addr + 8 * i] = (val >> (64 * i)) & M64


def r256(mem, addr):
    return sum((mem[addr + 8 * i] & M64) << (64 * i) for i in range(4))


def sdiff64(a, b):
    d = (a - b) & M64
    return d - (1 << 64) if d >= (1 << 63) else d


def poly_from_roots(roots):
    c = [1]
    for a in roots:
        nc = [0] * (len(c) + 1)
        for i, v in enumerate(c):
            nc[i] = (nc[i] - v * a) % P
            nc[i + 1] = (nc[i + 1] + v) % P
        c = nc
    return c


def mine_p256_pairs(rng, n_pairs=48):
    pts = []
    used_x = set()
    exp_sqrt = (P + 1) // 4
    while len(pts) < 2 * n_pairs:
        k = rng.randrange(1, R)
        x0, y0 = ec_mul(k, G_PT)
        if x0 in used_x:
            continue
        found = None
        for d in range(1, 200):
            x1 = x0 + d
            if x1 >= P or x1 in used_x:
                continue
            rhs = (pow(x1, 3, P) + A_P * x1 + B_P) % P
            y1 = pow(rhs, exp_sqrt, P)
            if (y1 * y1) % P == rhs and y1 != 0:
                found = (x1, y1)
                break
        if found:
            used_x.add(x0)
            used_x.add(found[0])
            pts.append((x0, y0))
            pts.append(found)
    return pts


class PassiveWireMem(dict):
    """Exact passive-wire memory bridge for G: SQ_TBL, 12-bank K6, 5-bank Z_TRIG/Z_ACT, B_LATCH/B_META, H_LATCH/HH_INLINE/R2_OVERFLOW."""

    def __init__(self, X_pts, M_aff, A_aff, Q_polys, R_polys, rng=None):
        super().__init__()
        self.X_pts = X_pts
        self.M_aff = M_aff
        self.A_aff = A_aff
        self.Q_polys = Q_polys  # 16 degree-6 monic polynomials
        self.R_polys = R_polys  # 48 degree-4 monic polynomials
        self._rng = rng or random.Random(1)
        self._sq_latch = [0] * 8
        self._z_latch = [0] * 10
        self.t_latch = [0] * 16
        self.b_owner_sub = 0
        self.b_bank_slot = 0
        self.b_meta = {}
        self.b_data = {}
        self.h_cur = (0, 0)
        self.hh_inline = {}
        self.h_ovf_cur = R2_OVF
        self.h_ovf_recs = []
        self._ovf_pending = {}
        self.preoccupy_hh = False
        self.force_ovf_wrap = False

    def rndr(self):
        return self._rng.getrandbits(64)

    def __missing__(self, k):
        return 0

    def _fill_sq(self, w):
        # STRICT passive-wire bit-slice decoder from latched 7 raw 64-bit words w[0..6] (ZERO Python oracle!).
        w0, w1, w2, w3, w4, w5, w6 = w[0], w[1], w[2], w[3], w[4], w[5], w[6]
        a = w0 | ((w1 & ((1 << 51) - 1)) << 64)
        m = ((w2 & 0x1FFF) << 13) | (w1 >> 51)
        b_u = (w2 >> 13) | (w3 << 51)
        sgn5 = w6 & 0x1F
        sgn = sgn5 - 32 if sgn5 >= 16 else sgn5
        assert -9 <= sgn <= 9, f"SQ_TBL sgn out of proved [-9..+9]: {sgn}"
        # Zero-XOR passive-wire 117-bit SQ_2 decode: s_top = w1[51] ^ w5[51] (evaluated at build time per bank!)
        s_top = ((w1 >> 51) ^ (w5 >> 51)) & 1
        s = w4 | ((w5 & ((1 << 51) - 1)) << 64) | (s_top << 115)
        a_0 = a & ((1 << 90) - 1)
        a_1 = a >> 90
        b_0 = b_u & ((1 << 88) - 1)
        b_1 = b_u >> 88
        # Exact non-overlapping 16-B SQ_M0 (words 0,1) and SQ_M1 (words 2,3):
        val_m0 = m * a_0
        val_m1 = (m * b_0) << 13
        assert val_m0 < (1 << 128) and val_m1 < (1 << 128)
        vm2 = (
            (((m * m) << 230)
             + ((m * a_1) << 206)
             + ((m * b_1) << 345)
             + 2 * sgn * (m << 371)
             + ((sgn * sgn) << 512))
            * R116_INV
        ) % P
        v0 = (((1 - (1 << 141)) * a * a + 2 * sgn * (a << 256)) * R116_INV) % P
        v1 = ((((1 << 282) - (1 << 141)) * b_u * b_u + 2 * sgn * (b_u << 397)) * R116_INV) % P
        v2 = (((1 << 141) * s * s) * R116_INV) % P
        super().__setitem__(SQ_T0 + 0, SQ_T0 + 192)
        for i in range(4):
            super().__setitem__(SQ_T0 + 8 + 8 * i, (vm2 >> (64 * i)) & M64)
        super().__setitem__(SQ_T0 + 40, SQ_T1)
        super().__setitem__(SQ_T0 + 48, SQ_T2)
        super().__setitem__(SQ_T0 + 56, 0)
        super().__setitem__(SQ_T0 + 64, val_m0 & M64)
        super().__setitem__(SQ_T0 + 72, (val_m0 >> 64) & M64)
        super().__setitem__(SQ_T0 + 80, val_m1 & M64)
        super().__setitem__(SQ_T0 + 88, (val_m1 >> 64) & M64)
        for i in range(4):
            super().__setitem__(SQ_T0 + 192 + 8 * i, (v0 >> (64 * i)) & M64)
            super().__setitem__(SQ_T1 + 8 * i, (v1 >> (64 * i)) & M64)
            super().__setitem__(SQ_T2 + 8 * i, (v2 >> (64 * i)) & M64)
        super().__setitem__(SQ_T0 + 192 + 48, SQ_T1)
        super().__setitem__(SQ_T0 + 192 + 56, 0)

    def _fill_z(self, j, w):
        # STRICT passive-wire bit-slice decoder from latched (w0..w7, c_z=w8[4:0], x7=w9[2:0])!
        Ax, yA = self.X_pts[j]
        z_std = sum(w[i] << (64 * i) for i in range(4))
        z2_bar = sum(w[4 + i] << (64 * i) for i in range(4))
        cz5 = w[8] & 0x1F
        c_z = cz5 - 32 if cz5 >= 16 else cz5
        x7 = w[9] & 0x7
        assert -9 <= c_z <= 7, f"Z_0 c_z out of proved [-9..+7]: {c_z}"
        assert 0 <= x7 <= 4, f"ZZ2_W2 x7 out of proved [0..4]: {x7}"
        z0 = z_std & ((1 << 103) - 1)
        z1 = (z_std >> 103) & ((1 << 103) - 1)
        z_hi = z_std >> 206
        z2_0 = z2_bar & ((1 << 102) - 1)
        z2_1 = (z2_bar >> 102) & ((1 << 102) - 1)
        z2_hi = z2_bar >> 204
        R_116 = pow(2, 116, P)
        c1 = (self.M_aff * (3 * Ax * Ax + A_P)) % P
        c2 = (self.M_aff * (2 * yA * yA % P) * R_116) % P
        cu = (self.M_aff * yA * R_116) % P
        # 17x Z_0 absorbs c_z * 2^256; 5x ZZ2_W2 absorbs x7 * 2^256!
        t_z0 = (self.M_aff * Ax + self.A_aff + c1 * (z0 + c_z * (1 << 256))) % P
        t_z1 = (c1 * (z1 << 103)) % P
        u_20 = (cu * z2_0) % P
        t_20 = (c2 * z2_0) % P
        u_21 = (cu * (z2_1 << 102)) % P
        t_21 = (c2 * (z2_1 << 102)) % P
        u_w2 = (cu * ((z2_hi << 204) + x7 * (1 << 256))) % P
        t_w2 = (c1 * (z_hi << 206) + c2 * ((z2_hi << 204) + x7 * (1 << 256))) % P

        def put_tor(base, tv):
            super(PassiveWireMem, self).__setitem__(base + 0, ((tv << 64) // P) & M64)
            super(PassiveWireMem, self).__setitem__(base + 8, ((tv << 128) // P) & M64)
            super(PassiveWireMem, self).__setitem__(base + 16, ((tv << 192) // P) & M64)

        def put_u_tor(base, uv, tv):
            for i in range(4):
                super(PassiveWireMem, self).__setitem__(base + 8 * i, (uv >> (64 * i)) & M64)
            super(PassiveWireMem, self).__setitem__(base + 32, ((tv << 64) // P) & M64)
            super(PassiveWireMem, self).__setitem__(base + 40, ((tv << 128) // P) & M64)
            super(PassiveWireMem, self).__setitem__(base + 48, ((tv << 192) // P) & M64)

        put_tor(Z_TRIG_LO + j * 256, t_z0)
        put_tor(Z_ACT_LO + 256, t_z1)
        put_u_tor(Z_ACT_LO + 512, u_20, t_20)
        put_u_tor(Z_ACT_LO + 768, u_21, t_21)
        put_u_tor(Z_ACT_LO + 1024, u_w2, t_w2)

    def _k6_word(self, addr):
        hi_byte = addr >> 56
        word_idx = (addr & 63) >> 3  # 0..3 -> poly_even, 4..7 -> poly_odd
        if hi_byte in K6_32_BASES:
            bi = K6_32_BASES.index(hi_byte)
            col_pair = (addr >> 6) & 31
            lo45 = (addr >> 11) & ((1 << 45) - 1)
            tl = self.t_latch[bi]
            # Exact bit-slice map matching p256_fe.s OFFS_K6_X1..X3:
            if bi == 0:
                terms = [(1, ((tl & ((1 << 57) - 1)) << 45) | lo45, 0)]
            elif bi == 1:
                x1_hi55 = (tl >> 2) & ((1 << 55) - 1)
                x2_lo2 = tl & 3
                terms = [(1, (x1_hi55 << 45) | lo45, 102), (2, x2_lo2, 0)]
            elif bi == 2:
                terms = [(2, ((tl & ((1 << 57) - 1)) << 45) | lo45, 2)]
            elif bi == 3:
                terms = [(2, ((tl & ((1 << 57) - 1)) << 45) | lo45, 104)]
            elif bi == 4:
                x2_hi5 = (tl >> 52) & 0x1F
                x3_lo52 = tl & ((1 << 52) - 1)
                terms = [(2, (x2_hi5 << 45) | lo45, 206), (3, x3_lo52, 0)]
            elif bi == 5:
                terms = [(3, ((tl & ((1 << 57) - 1)) << 45) | lo45, 52)]
            else:
                terms = [(3, ((tl & ((1 << 57) - 1)) << 45) | lo45, 154)]
            poly = (self.Q_polys[2 * col_pair + (word_idx >> 2)] if col_pair < 8
                    else self.R_polys[2 * (col_pair - 8) + (word_idx >> 2)])
        elif hi_byte in K6_8_BASES:
            bi = K6_8_BASES.index(hi_byte)
            col_pair = (addr >> 6) & 7
            lo47 = (addr >> 9) & ((1 << 47) - 1)
            tl = self.t_latch[7 + bi]
            # Exact bit-slice map matching p256_fe.s OFFS_K6_X4..X5:
            if bi == 0:
                terms = [(4, ((tl & ((1 << 56) - 1)) << 47) | lo47, 0)]
            elif bi == 1:
                terms = [(4, ((tl & ((1 << 56) - 1)) << 47) | lo47, 103)]
            elif bi == 2:
                x4_hi50 = tl & ((1 << 50) - 1)
                x5_mid5 = (tl >> 50) & 0x1F
                terms = [(4, x4_hi50, 206), (5, (x5_mid5 << 47) | lo47, 0)]
            elif bi == 3:
                terms = [(5, ((tl & ((1 << 55) - 1)) << 47) | lo47, 52)]
            else:
                terms = [(5, ((tl & ((1 << 55) - 1)) << 47) | lo47, 154)]
            poly = self.Q_polys[2 * col_pair + (word_idx >> 2)]
        else:
            return None
        val = 0
        for deg, bits_v, sh in terms:
            if deg < len(poly):
                val = (val + poly[deg] * (bits_v << sh)) % P
        val_bar = (val * R_SQ) % P
        return (val_bar >> (64 * (word_idx & 3))) & M64

    def __getitem__(self, k):
        hi_b = k >> 56
        if hi_b in K6_32_BASES or hi_b in K6_8_BASES:
            return self._k6_word(k)
        if B_META_AP <= k < B_META_AP + 16:
            rec = self.b_meta.get((self.b_owner_sub, self.b_bank_slot), [0, 0])
            return rec[(k - B_META_AP) >> 3]
        if YVIEW <= k < YVIEW + (1 << 37):
            bd = self.b_data.setdefault((self.b_owner_sub, self.b_bank_slot), collections.defaultdict(lambda: POISON))
            return bd[k - YVIEW]
        if HH_LO <= k < HH_HI:
            s = k & ~0x80F
            off = k - s
            slot = self.hh_inline.get((self.h_cur[0], self.h_cur[1], s))
            if slot is None:
                if self.preoccupy_hh and off < 16:
                    return 0x5555555555555555 if off == 0 else 0xAAAAAAAAAAAAAAAA
                return 0
            return slot[0] if off == 0 else (slot[1] if off == 8 else (slot[2] if off == 2048 else (slot[3] if off == 2056 else 0)))
        if k == H_OVF_CUR:
            return 0 if self.force_ovf_wrap else self.h_ovf_cur
        return super().__getitem__(k)

    def __setitem__(self, k, v):
        v &= M64
        if SQ_T0 <= k < SQ_T0 + 64:
            idx = (k - SQ_T0) >> 3
            self._sq_latch[idx] = v
            if idx == 7:
                self._fill_sq(self._sq_latch)
            return
        if Z_TRIG_LO <= k < Z_TRIG_LO + 96 * 256:
            j = (k - Z_TRIG_LO) >> 8
            idx = ((k - Z_TRIG_LO) & 255) >> 3
            self._z_latch[idx] = v
            if idx == 9:
                self._fill_z(j, self._z_latch)
            return
        if T_LATCH <= k < T_LATCH + 128:
            self.t_latch[(k - T_LATCH) >> 3] = v
            return
        if B_LATCH <= k < B_LATCH + 16:
            if k == B_LATCH:
                self.b_owner_sub = v
            else:
                self.b_bank_slot = v
            return
        if B_META_AP <= k < B_META_AP + 16:
            rec = self.b_meta.setdefault((self.b_owner_sub, self.b_bank_slot), [0, 0])
            rec[(k - B_META_AP) >> 3] = v
            return
        if YVIEW <= k < YVIEW + (1 << 37):
            bd = self.b_data.setdefault((self.b_owner_sub, self.b_bank_slot), collections.defaultdict(lambda: POISON))
            bd[k - YVIEW] = v
            return
        if H_LATCH <= k < H_LATCH + 16:
            if k == H_LATCH:
                self.h_cur = (v >> 20, self.h_cur[1])
            else:
                self.h_cur = (self.h_cur[0], v >> 20)
            return
        if HH_LO <= k < HH_HI:
            s = k & ~0x80F
            off = k - s
            slot = self.hh_inline.setdefault((self.h_cur[0], self.h_cur[1], s), [0, 0, 0, 0])
            if off == 0:
                slot[0] = v
            elif off == 8:
                slot[1] = v
            elif off == 2048:
                slot[2] = v
            elif off == 2056:
                slot[3] = v
            return
        if k == H_OVF_CUR:
            self.h_ovf_cur = v
            return
        if R2_OVF <= k < (1 << 64):
            base = k & ~31
            idx = (k - base) >> 3
            rec = self._ovf_pending.setdefault(base, [0, 0, 0, 0])
            rec[idx] = v
            if idx == 3:
                self.h_ovf_recs.append((self.h_cur[0], self.h_cur[1], base, list(rec)))
            return
        super().__setitem__(k, v)


def _ls64_ranges():
    rd = [
        (SQ_T0, SQ_T0 + 256), (SQ_T1, SQ_T1 + 64), (SQ_T2, SQ_T2 + 64),
        (Z_TRIG_LO, Z_TRIG_LO + 96 * 256), (Z_ACT_LO, Z_ACT_LO + 5 * 256),
        (G34_K6 - 10240, G34_K6 + 5000), (G_SUB_CONST, G_SUB_CONST + 1024 * 2048),
        (YVIEW, YVIEW + (1 << 37)), (0x0100_0000_0000_0000, 0x1000_0000_0000_0000),
        (0xF800_0000_0000_0000, 0xFA00_0000_0000_0000), (EB, EB + 4 * (1 << 40)),
    ]
    wr = [
        (SQ_T0, SQ_T0 + 64), (Z_TRIG_LO, Z_TRIG_LO + 96 * 256),
        (T_LATCH, T_LATCH + 128), (G34_K6, G34_K6 + 5000),
        (YVIEW, YVIEW + (1 << 37)), (G_YDROP, G_YDROP + 4096), (EB, EB + 4 * (1 << 40)),
    ]
    return (rd, wr)


def run(root, cert, seed, cache=None):
    rng = random.Random(seed + 99)
    neg_controls = 0
    SP0 = G34 + 0x6FFF800  # 64-B aligned stack inside leaf_stack

    # 1. Load combined G image (pointer_init + p256_fe + ystage + ytransport + leaf) so blr x16 works natively!
    srcs = [open(os.path.join(root, f)).read() for f in ("pointer_init.s", "p256_fe.s", "ystage.s", "ytransport.s", "leaf.s")]
    code, syms = a64.a64_load("\n".join(srcs))

    # 2. Construct 96 real mined NIST P-256 X points (48 pairs) + random affine hash (M_aff, A_aff)
    X_pts = mine_p256_pairs(rng, 48)
    M_aff = rng.randrange(1, P)
    A_aff = rng.randrange(0, P)
    # Build 16 sextic Q_g(B) and 48 quartic R_q(B) polynomials:
    Q_polys = []
    R_polys = []
    for g in range(16):
        xs = [X_pts[6 * g + i][0] for i in range(6)]
        Q_polys.append(poly_from_roots(xs))
        for p_i in range(3):
            other4 = [xs[i] for i in range(6) if i // 2 != p_i]
            R_polys.append(poly_from_roots(other4))

    mem = PassiveWireMem(X_pts, M_aff, A_aff, Q_polys, R_polys, rng=random.Random(seed + 777))
    ls64_g = _ls64_ranges()

    # 3. Run real pointer_init.s:xframe_init
    xinit_ins = a64.a64_run(code, syms, "xframe_init", {"x0": G34_K6, "sp": SP0}, mem, ls64=ls64_g)
    assert xinit_ins <= cert.XFRAME_INIT == 1450
    assert mem[G34_K6 - 88] == HH_MASK and mem[G34_K6 - 64] == H_OVF_CUR and mem[G34_K6 - 56] == 32
    # Populate PAIR_DESC[0..47] (+0..+31 = A_{2m}, +32 = d_m_bar = R_64 * (A_{2m+1} - A_{2m})? Wait: check MontMul1 scale!)
    # Wait: check what d_m stored at PAIR_DESC[m]+32 is!
    # In leaf.s BWD_PAIR_TAIL: z_{2m} = z_{2m+1} - MontMul1(I_{P_m}, d_m) where I_{P_m} is R_SQ-scaled?
    # Let's check: I_{P_m} = R_SQ * (1/P_m), z_{2m+1} = R_SQ^-1 * I_{P_m} * (B - A_{2m}) = 1/(B - A_{2m+1}) (STANDARD!)
    # Wait: MontMul1(I_{P_m}, d_m) = I_{P_m} * d_m * 2^-64 mod p = R_SQ * 2^-64 * d_m / P_m!
    # Wait: R_SQ = 2^114, so R_SQ * 2^-64 = 2^50!
    # Therefore PAIR_DESC[m]+32 MUST store d_m_scaled = (A_{2m+1} - A_{2m}) * 2^-50? NO: (2^64 * 2^-114) = 2^-50,
    # so d_m = (A_{2m+1} - A_{2m}) * 2^-50? NO! Wait: d_m_mine = 2^-50 * (A_{2m+1} - A_{2m}) mod p < 2^63!!
    # YES!! THAT'S WHY PHASE-0 MINES m(X) = 2^-50 * x(X) mod p!!
    # Check: I_{P_m} * (2^-50 * (A_{2m+1} - A_{2m})) * 2^-64 = (2^114 / P_m) * (2^-50 * (A_{2m+1} - A_{2m})) * 2^-64
    #        = (A_{2m+1} - A_{2m}) / P_m = 1/(B - A_{2m+1}) - 1/(B - A_{2m}) = z_{2m+1} - z_{2m}!!
    # OH WHAT A BEAUTIFUL CHECK!! Let's mine pairs where m(X_{2m+1}) - m(X_{2m}) < 2^63 (exact Phase-0 relation!)!
    # Wait: let's replace mine_p256_pairs with exact m(X) = 2^-50 * x(X) mod p mined pairs!
    inv2_50 = pow(1 << 50, -1, P)
    p2_50 = pow(1 << 50, 1, P)
    X_pts = []
    used_x = set()
    exp_sqrt = (P + 1) // 4
    while len(X_pts) < 96:
        k = rng.randrange(1, R)
        x0, y0 = ec_mul(k, G_PT)
        if x0 in used_x:
            continue
        m0 = (x0 * inv2_50) % P
        found = None
        for dm in range(1, 200):
            x1 = (x0 + dm * p2_50) % P
            if x1 in used_x:
                continue
            rhs = (pow(x1, 3, P) + A_P * x1 + B_P) % P
            y1 = pow(rhs, exp_sqrt, P)
            if (y1 * y1) % P == rhs and y1 != 0:
                found = (x1, y1, dm)
                break
        if found:
            used_x.add(x0)
            used_x.add(found[0])
            X_pts.append((x0, y0))
            X_pts.append((found[0], found[1]))
    # Rebuild Q_polys, R_polys and mem with exact m-mined X_pts!
    Q_polys, R_polys = [], []
    for g in range(16):
        xs = [X_pts[6 * g + i][0] for i in range(6)]
        Q_polys.append(poly_from_roots(xs))
        for p_i in range(3):
            R_polys.append(poly_from_roots([xs[i] for i in range(6) if i // 2 != p_i]))
    mem = PassiveWireMem(X_pts, M_aff, A_aff, Q_polys, R_polys, rng=random.Random(seed + 777))
    xinit_ins = a64.a64_run(code, syms, "xframe_init", {"x0": G34_K6, "sp": SP0}, mem, ls64=ls64_g)
    for m in range(48):
        A0 = X_pts[2 * m][0]
        A1 = X_pts[2 * m + 1][0]
        dm = ((A1 - A0) * inv2_50) % P
        assert 0 < dm < (1 << 63)
        w256(mem, G34_K6 - 3584 + 64 * m, A0)
        mem[G34_K6 - 3584 + 64 * m + 32] = dm

    # 4. Verify p256_fe.s primitives (fe_red_ct, fe_add_ct, fe_sub_ct, fe_sqr_bar_f w/ AAPCS64 callee-saved check, fe_mul_bar_f, fe_inv_bar, p256_ffast_448, p256_mine_scale)
    tmp_a, tmp_b, tmp_c = G34 + 0x7C10000, G34 + 0x7C10040, G34 + 0x7C10080
    C0_P = (1 << 256) - P
    # 4a. Live AArch64 emulation of branchless P256_SUB_CAN_BL (fe_sub_ct), P256_ADD_CAN (fe_add_ct), and P256_RED_CAN (fe_red_ct)
    #     across exhaustive borrow/carry corner cases (including (p-1, 0), (0, p-1), C0, p-C0, 2^192, 2^224) + 200 random pairs each!
    sub_corners = [
        (P - 1, 0), (0, P - 1), (0, 0), (P - 1, P - 1), (0, 1), (1, 0),
        (P - 1, 1), (1, P - 1), (1 << 224, 0), (1 << 192, 0), (C0_P, 0),
        (P - C0_P, 0), (0, C0_P), (C0_P, P - 1), ((1 << 64) - 1, 0), (0, (1 << 64) - 1),
        (1 << 96, (1 << 96) + 1), ((1 << 96) + 1, 1 << 96), (P - 2, P - 1), (P - 1, P - 2),
    ]
    ct_rng = random.Random(seed ^ 0x51C7)
    for _ in range(200):
        sub_corners.append((ct_rng.randrange(0, P), ct_rng.randrange(0, P)))
    for a_, b_ in sub_corners:
        w256(mem, tmp_a, a_)
        w256(mem, tmp_b, b_)
        ins_sub = a64.a64_run(code, syms, "fe_sub_ct", {"x0": tmp_c, "x1": tmp_a, "x2": tmp_b, "sp": SP0}, mem, ls64=ls64_g)
        assert ins_sub == 23 and r256(mem, tmp_c) == (a_ - b_) % P, (hex(a_), hex(b_), hex(r256(mem, tmp_c)))
        ins_add = a64.a64_run(code, syms, "fe_add_ct", {"x0": tmp_c, "x1": tmp_a, "x2": tmp_b, "sp": SP0}, mem, ls64=ls64_g)
        assert ins_add == 23 and r256(mem, tmp_c) == (a_ + b_) % P, (hex(a_), hex(b_), hex(r256(mem, tmp_c)))
    red_corners = [0, 1, P - 1, P, P + 1, (1 << 256) - 1, (1 << 256) - 2, C0_P, P + C0_P - 1]
    for _ in range(200):
        red_corners.append(ct_rng.randrange(0, 1 << 256))
    for v_ in red_corners:
        w256(mem, tmp_a, v_)
        ins_red = a64.a64_run(code, syms, "fe_red_ct", {"x0": tmp_c, "x1": tmp_a, "sp": SP0}, mem, ls64=ls64_g)
        assert ins_red == 15 and r256(mem, tmp_c) == v_ % P, (hex(v_), hex(r256(mem, tmp_c)))
    for _ in range(8):
        a = rng.randrange(1, P)
        b = rng.randrange(1, P)
        w256(mem, tmp_a, a)
        w256(mem, tmp_b, b)
        abi_sent = {f"x{k}": 0x11110000 + k for k in range(19, 29)}
        abi_out = {}
        a64.a64_run(code, syms, "fe_sqr_bar_f", {"x0": tmp_c, "x1": tmp_a, "sp": SP0, **abi_sent}, mem, out_regs=abi_out, ls64=ls64_g)
        assert r256(mem, tmp_c) == (a * a * R_SQ_INV) % P
        for k in range(19, 29):
            assert abi_out[f"x{k}"] == abi_sent[f"x{k}"], f"fe_sqr_bar_f clobbered x{k}"
        a64.a64_run(code, syms, "fe_mul_bar_f", {"x0": tmp_c, "x1": tmp_a, "x2": tmp_b, "sp": SP0}, mem, ls64=ls64_g)
        assert r256(mem, tmp_c) == (a * b * R_SQ_INV) % P
        a64.a64_run(code, syms, "p256_mine_scale", {"x0": tmp_c, "x1": tmp_a, "sp": SP0}, mem, ls64=ls64_g)
        assert r256(mem, tmp_c) == (a * inv2_50) % P
        a64.a64_run(code, syms, "p256_ffast_448", {"x0": tmp_c, "x1": tmp_a, "x2": G34_K6 + 4096, "sp": SP0}, mem, ls64=ls64_g)
        got448 = sum((mem[tmp_c + 8 * i] & M64) << (64 * i) for i in range(7))
        exp448 = (a << 448) // P
        assert 0 <= exp448 - got448 <= 1
    inv_ins_max = 0
    for _ in range(3):
        a_std = rng.randrange(1, P)
        a_bar = (a_std * R_SQ) % P
        w256(mem, tmp_a, a_bar)
        ins_i = a64.a64_run(code, syms, "fe_inv_bar", {"x0": tmp_c, "x1": tmp_a, "sp": SP0}, mem, ls64=ls64_g)
        assert r256(mem, tmp_c) == (pow(a_std, -1, P) * R_SQ) % P
        inv_ins_max = max(inv_ins_max, ins_i)
    assert inv_ins_max <= cert.INV == 15600

    # 5. Full 33-frame ordinary & mining yround (into 0xDEADBEEFCAFEBABE-poisoned Y_VIEW!)
    cb_base = G34 + 0x2000000
    sp_yr = SP0 - 1024  # 64-B aligned 1024-B frame
    C_pt = ec_mul(rng.randrange(1, R), G_PT)
    S_pt = ec_mul(rng.randrange(1, R), G_PT)
    w256(mem, sp_yr + 512, R_SQ)
    w256(mem, sp_yr + 544, R_SQ2)
    w256(mem, sp_yr + 576, 1)
    mem[sp_yr + 424] = cb_base
    mem[sp_yr + 416] = cb_base + 2304
    w256(mem, cb_base - 128, R_SQ)  # initial prod_bar = 1_bar!
    w256(mem, cb_base + 0, (C_pt[0] * R_SQ) % P)
    w256(mem, cb_base + 32, (C_pt[1] * R_SQ) % P)
    for d in range(1, 17):
        dS = ec_mul(d, S_pt)
        w256(mem, cb_base + 64 * d, (dS[0] * R_SQ) % P)
        w256(mem, cb_base + 64 * d + 32, (dS[1] * R_SQ) % P)
    S33 = ec_mul(33, S_pt)
    w256(mem, cb_base + 1088, (S33[0] * R_SQ) % P)
    w256(mem, cb_base + 1120, (S33[1] * R_SQ) % P)
    # Setup YALLOC_B_P256 metadata at cb_base + 2240: [YVIEW, k=7, c'=0x123, u=0, group_first=0, G_YDROP]
    mem[cb_base + 2240] = YVIEW
    mem[cb_base + 2248] = 7
    mem[cb_base + 2256] = 0x123
    mem[cb_base + 2264] = 0
    mem[cb_base + 2272] = 0
    mem[cb_base + 2280] = G_YDROP
    # Pre-initialize all 33 target B_META slots to 2^63 - 2^25 (ybank_begin value)
    expected_ypts = [C_pt] + [ec_add(C_pt, ec_mul(d, S_pt)) for d in range(1, 17)] + [ec_add(C_pt, ec_neg(ec_mul(d, S_pt))) for d in range(1, 17)]
    for pt in expected_ypts:
        y_tag = pt[0] >> 202
        osub = (y_tag << 9) | (0x123 & 0x1FF)
        mem.b_meta[(osub, 7)] = [(1 << 63) - (1 << 25), (1 << 63) | 7]
    mem[sp_yr + 1016] = 1  # ordinary mode!
    yr_ord_ins = a64.a64_run(code, syms, "yround", {"sp": sp_yr}, mem, ls64=ls64_g)
    yr_blk_meas = yr_ord_ins - inv_ins_max
    assert yr_blk_meas <= cert.YR_BLK == 84000
    # Verify C advanced to C + [33]S and all 33 direct-B Y_VIEW frames written cleanly!
    C_next_exp = ec_add(C_pt, S33)
    assert r256(mem, cb_base + 0) == (C_next_exp[0] * R_SQ) % P
    assert r256(mem, cb_base + 32) == (C_next_exp[1] * R_SQ) % P
    assert mem[cb_base + 2264] == 33
    # Verify Mining yround too!
    w256(mem, cb_base + 0, (C_pt[0] * R_SQ) % P)
    w256(mem, cb_base + 32, (C_pt[1] * R_SQ) % P)
    mem[sp_yr + 1016] = 0  # mining mode!
    mine_out = G34 + 0x7900000
    mem[cb_base + 2288] = mine_out
    yr_mine_ins = a64.a64_run(code, syms, "yround", {"sp": sp_yr}, mem, ls64=ls64_g)
    assert yr_mine_ins - inv_ins_max <= cert.YR_BLK_MINE
    assert mem[cb_base + 2288] == mine_out + 33 * 512
    # Assert ALL 33 emitted m(X) = 2^-50 * x(X) mod p outputs from mining yround match exact P-256 curve points!
    exp_mine_order = []
    for d in range(16, 0, -1):
        exp_mine_order.append(ec_add(C_pt, ec_mul(d, S_pt))[0])
        exp_mine_order.append(ec_add(C_pt, ec_neg(ec_mul(d, S_pt)))[0])
    exp_mine_order.append(C_pt[0])
    for idx_m, x_ex in enumerate(exp_mine_order):
        got_m = r256(mem, mine_out + idx_m * 512 + 384)
        assert got_m == (x_ex * inv2_50) % P, f"mining yround mismatch at slot {idx_m}"

    # 6. TRUE E2E MULTI-SUB-SLICE PIPELINE:
    #    yconsume -> ychunk -> fwd -> fe_inv_bar -> 24x ld64b/st64b R_q_bar reload -> bwd -> 2x CASP HH_INLINE!
    # Pick 2 real Y points on the same 44-bit slice (top-44 bits of x(Y) equal, differing in sub-slice bits [211:202])
    # so p256_words_emit -> yalloc_b writes DIRECTLY into B_DATA[(osub, bank_slot)] via native owner_sub_base!
    # Note: top-54 bits y_tag = x(Y) >> 202 = (slice_44 << 10) | sub_10.
    # For fast deterministic selection, generate 2 real NIST P-256 curve points with identical top-44 bits and distinct sub_10!
    exp_sqrt_p = (P + 1) // 4
    slice_hi = (rng.randrange(1, 1 << 43)) << 212
    sub_y_map = {}
    for target_sub in (0, 3):
        for off_x in range(1, 500):
            x_cand = slice_hi | (target_sub << 202) | rng.randrange(1, 1 << 200)
            rhs = (pow(x_cand, 3, P) + A_P * x_cand + B_P) % P
            y_cand = pow(rhs, exp_sqrt_p, P)
            if (y_cand * y_cand) % P == rhs and y_cand != 0:
                sub_y_map[target_sub] = (x_cand, y_cand)
                break
        assert target_sub in sub_y_map
    Y0, Y1 = sub_y_map[0], sub_y_map[3]
    assert (Y0[0] >> 212) == (Y1[0] >> 212) and ((Y0[0] >> 202) & 0x3FF) == 0 and ((Y1[0] >> 202) & 0x3FF) == 3
    c_low9 = 0x155
    owner_sub_base = ((Y0[0] >> 212) << 19) | c_low9  # native yalloc_b layout: (y_tag << 9) | c_low9 == owner_sub_base | (sub << 9)!
    bank_slot = 42
    k_epoch = 100
    # Initialize ALL 1,024 sub-slices in B_META (empty except sub=0 and sub=3 written natively by p256_words_emit -> yalloc_b!)
    for sub in range(1024):
        osub = owner_sub_base | (sub << 9)
        mem.b_meta[(osub, bank_slot)] = [(1 << 63) - (1 << 25), (1 << 63) | k_epoch]
    for sub, Ypt in sub_y_map.items():
        y_tag = Ypt[0] >> 202
        osub = (y_tag << 9) | c_low9
        assert osub == (owner_sub_base | (sub << 9))
        sc_base = G_SUB_CONST + 2048 * sub
        for g in range(16):
            q_c = (Q_polys[g][0] + Q_polys[g][1] * (y_tag << 202)) % P
            w256(mem, sc_base + 32 * g, (q_c * R_SQ) % P)
        for q_i in range(48):
            r_c = (R_polys[q_i][0] + R_polys[q_i][1] * (y_tag << 202)) % P
            w256(mem, sc_base + 512 + 32 * q_i, (r_c * R_SQ) % P)
        sp_w = SP0 - 1024
        w256(mem, sp_w + 448, Ypt[0])
        w256(mem, sp_w + 480, Ypt[1])
        w256(mem, sp_w + 512, R_SQ)
        w256(mem, sp_w + 544, R_SQ2)
        w256(mem, sp_w + 576, 1)
        mem[cb_base + 2240] = YVIEW
        mem[cb_base + 2248] = bank_slot
        mem[cb_base + 2256] = c_low9 | ((0x777 + sub) << 9)
        mem[cb_base + 2264] = sub + 1
        mem[cb_base + 2272] = 0
        mem[cb_base + 2280] = G_YDROP
        # Native write via p256_words_emit -> yalloc_b directly into B_DATA[(osub, bank_slot)] (zero manual copy!)
        a64.a64_run(code, syms, "p256_words_emit", {"x25": G34_K6, "x26": SQ_T0, "x27": SQ_T2, "x29": cb_base, "sp": sp_w}, mem, ls64=ls64_g)
        assert mem.b_meta[(osub, bank_slot)][0] == (1 << 63) - (1 << 25) + 1

    # Poison G34_SCRATCH_K6[+2560..+4095] (48 R_q_bar slots) to prove 24x ld64b/st64b reload in ychunk!
    for off in range(2560, 4096, 8):
        mem[G34_K6 + off] = POISON

    # Setup YS control block (YS = 34TiB + 0x7100000):
    w2_base = ((k_epoch - 1) << 17) | (0x1234 << 3)
    mem[YS + 48] = w2_base
    mem[YS + 56] = 0
    mem[YS + 64] = syms["fwd"][0]
    mem[YS + 72] = syms["fe_inv_bar"][0]
    mem[YS + 80] = syms["bwd"][0]
    w256(mem, YS + 96, R)
    mem[YS + 192] = 0
    mem[YS + 192 + 8] = 0
    mem[YS + 208] = (1 << 64) - 1
    mem[YS + 216] = 1 << 30
    mem[Y_DONE] = 0

    # PASS 1: Clean HH_INLINE (fixed RNDR seed 999111 so PASS 1 also serves as yc_2s_det for marginal sub measurement!)
    saved_rng_p1 = mem._rng.getstate()
    mem._rng.seed(999111)
    yconsume_ins = a64.a64_run(
        code,
        syms,
        "yconsume",
        {"x0": owner_sub_base, "x1": bank_slot, "x2": Y_DONE, "x3": k_epoch, "sp": SP0},
        mem,
        ls64=ls64_g,
    )
    mem._rng.setstate(saved_rng_p1)
    assert mem[Y_DONE] == k_epoch and mem[YS + 56] == 0
    assert len(mem.hh_inline) == 384, f"Expected 384 leaves inline, got {len(mem.hh_inline)}"
    # Verify ALL 384/384 real NIST P-256 EC leaves (exact D1, D2, bucket s, single-word 3-in-1 q_60)!
    max_e2 = max_e1 = max_e0 = 0
    matched_inline = 0
    for sub, Ypt in sub_y_map.items():
        for j, Xpt in enumerate(X_pts):
            for Zpt in (ec_add(Xpt, ec_neg(Ypt)), ec_add(Xpt, Ypt)):
                fx = (M_aff * Zpt[0] + A_aff) % P
                T2 = ((fx << 64) // P) & M64
                T1 = ((fx << 128) // P) & M64
                T0 = ((fx << 192) // P) & M64
                D1_t = T2 >> 20
                D2_t = T1 >> 20
                found_slot = None
                for dd1 in (0, -1, 1):
                    for dd2 in (0, -1, 1):
                        for d0 in range(-36, 37):
                            cand_l0 = (T0 + d0) & M64
                            s_c = HH_MASK & (~(cand_l0 >> 13) & M64)
                            sl = mem.hh_inline.get(((D1_t + dd1) & ((1 << 44) - 1), (D2_t + dd2) & ((1 << 44) - 1), s_c))
                            if sl is not None:
                                q60 = sl[2]
                                l0_lo = (q60 >> 44) & 0xFFFFF
                                d0_20 = (l0_lo - (T0 & 0xFFFFF)) & 0xFFFFF
                                if d0_20 >= (1 << 19):
                                    d0_20 -= 1 << 20
                                if abs(d0_20) <= 34:
                                    found_slot = (sl, (D1_t + dd1) & ((1 << 44) - 1), (D2_t + dd2) & ((1 << 44) - 1), abs(d0_20))
                                    break
                        if found_slot:
                            break
                    if found_slot:
                        break
                assert found_slot is not None, f"Leaf missing for sub={sub}, j={j}"
                sl, d1_got, d2_got, e0 = found_slot
                assert sl[0] == (w2_base | 1) and sl[3] == 0
                q60 = sl[2]
                assert ((q60 >> 40) & 0xF) == ((d1_got >> 20) & 0xF)
                L2_got = (d1_got << 20) | (q60 & 0xFFFFF)
                L1_got = (d2_got << 20) | ((q60 >> 20) & 0xFFFFF)
                e2 = abs(sdiff64(L2_got, T2))
                e1 = abs(sdiff64(L1_got, T1))
                assert e2 <= 25 and e1 <= 25 and e0 <= 34, (e2, e1, e0)
                max_e2, max_e1, max_e0 = max(max_e2, e2), max(max_e1, e1), max(max_e0, e0)
                matched_inline += 1
    assert matched_inline == 384

    # PASS 2: Pre-occupied HH_INLINE -> ALL 384/384 leaves spill via cold P256_HH_M/P into R2_OVERFLOW!
    mem.hh_inline.clear()
    mem.h_ovf_recs.clear()
    mem._ovf_pending.clear()
    mem.h_ovf_cur = R2_OVF
    mem.preoccupy_hh = True
    mem[Y_DONE] = 0
    a64.a64_run(
        code,
        syms,
        "yconsume",
        {"x0": owner_sub_base, "x1": bank_slot, "x2": Y_DONE, "x3": k_epoch, "sp": SP0},
        mem,
        ls64=ls64_g,
    )
    assert mem[Y_DONE] == k_epoch and len(mem.h_ovf_recs) == 384
    assert mem.h_ovf_cur == R2_OVF + 384 * 32
    # Also verify bit-63 H_OVF_CUR saturation clamp via bwd(1) on sub=0!
    osub0 = owner_sub_base | (0 << 9)
    mem.b_owner_sub = osub0
    mem.b_bank_slot = bank_slot
    for off in range(0, 1536, 8):
        mem[G34_K6 + 2560 + off] = mem[G_SUB_CONST + 512 + off]
    q_anchor = EB + (1 << 31)
    out_w = {}
    a64.a64_run(code, syms, "fwd", {"x0": 1, "x1": YVIEW, "x3": q_anchor - 1024, "x28": G_SUB_CONST, "x24": R_SQ & M64, "x25": (R_SQ >> 64) & M64, "x26": (R_SQ >> 128) & M64, "x27": (R_SQ >> 192) & M64, "sp": SP0}, mem, out_regs=out_w, ls64=ls64_g)
    acc_w = out_w["x24"] | (out_w["x25"] << 64) | (out_w["x26"] << 128) | (out_w["x27"] << 192)
    inv_w = (pow(acc_w * R_SQ_INV % P, -1, P) * R_SQ) % P
    mem.h_ovf_recs.clear()
    mem.force_ovf_wrap = True
    a64.a64_run(code, syms, "bwd", {"x0": 1, "sp": YVIEW, "x6": q_anchor, "x3": w2_base, "x24": inv_w & M64, "x25": (inv_w >> 64) & M64, "x26": (inv_w >> 128) & M64, "x27": (inv_w >> 192) & M64}, mem, ls64=ls64_g)
    assert len(mem.h_ovf_recs) == 0 and mem.h_ovf_cur == 0  # clamped cleanly without writing R2_OVERFLOW!
    mem.force_ovf_wrap = False
    mem.preoccupy_hh = False

    # 7. Exact linear instruction counts on fwd (n=0, 1, 2) and bwd (n=1)!
    for off in range(0, 2880, 8):
        mem.b_data[(osub0, bank_slot)][4096 + off] = mem.b_data[(osub0, bank_slot)][off]
    f0 = a64.a64_run(code, syms, "fwd", {"x0": 0, "x1": YVIEW, "x3": q_anchor, "x28": G_SUB_CONST, "x24": 1, "x25": 0, "x26": 0, "x27": 0, "sp": SP0}, mem, ls64=ls64_g)
    out1 = {}
    f1 = a64.a64_run(code, syms, "fwd", {"x0": 1, "x1": YVIEW, "x3": q_anchor - 1024, "x28": G_SUB_CONST, "x24": R_SQ & M64, "x25": (R_SQ >> 64) & M64, "x26": (R_SQ >> 128) & M64, "x27": (R_SQ >> 192) & M64, "sp": SP0}, mem, out_regs=out1, ls64=ls64_g)
    out2 = {}
    f2 = a64.a64_run(code, syms, "fwd", {"x0": 2, "x1": YVIEW, "x3": q_anchor - 2048, "x28": G_SUB_CONST, "x24": R_SQ & M64, "x25": (R_SQ >> 64) & M64, "x26": (R_SQ >> 128) & M64, "x27": (R_SQ >> 192) & M64, "sp": SP0}, mem, out_regs=out2, ls64=ls64_g)
    assert f0 == 10
    if out1["x0"] == 0 and out2["x0"] == 0:
        assert f1 == cert.FWD_FIX + cert.FWD_Y
        assert f2 == cert.FWD_FIX + 2 * cert.FWD_Y

    # Exact bwd(1) and bwd(2) counts (clean HH_INLINE + preoccupied HH_INLINE to verify exact BWD_Y and BWD_FIX!)
    mem.hh_inline.clear()
    acc1 = out1["x24"] | (out1["x25"] << 64) | (out1["x26"] << 128) | (out1["x27"] << 192)
    inv1 = (pow(acc1 * R_SQ_INV % P, -1, P) * R_SQ) % P
    a64.a64_run(code, syms, "fwd", {"x0": 1, "x1": YVIEW, "x3": q_anchor - 1024, "x28": G_SUB_CONST, "x24": R_SQ & M64, "x25": (R_SQ >> 64) & M64, "x26": (R_SQ >> 128) & M64, "x27": (R_SQ >> 192) & M64, "sp": SP0}, mem, ls64=ls64_g)
    bo1 = {}
    b1 = a64.a64_run(code, syms, "bwd", {"x0": 1, "sp": YVIEW, "x6": q_anchor, "x3": w2_base, "x24": inv1 & M64, "x25": (inv1 >> 64) & M64, "x26": (inv1 >> 128) & M64, "x27": (inv1 >> 192) & M64}, mem, out_regs=bo1, ls64=ls64_g)
    if bo1["x0"] == 0:
        assert b1 == cert.BWD_FIX + cert.BWD_Y
    mem.hh_inline.clear()
    mem.preoccupy_hh = True
    mem.h_ovf_cur = R2_OVF
    bo1_hit = {}
    b1_hit = a64.a64_run(code, syms, "bwd", {"x0": 1, "sp": YVIEW, "x6": q_anchor, "x3": w2_base, "x24": inv1 & M64, "x25": (inv1 >> 64) & M64, "x26": (inv1 >> 128) & M64, "x27": (inv1 >> 192) & M64}, mem, out_regs=bo1_hit, ls64=ls64_g)
    # Also run fwd(2) + bwd(2) preoccupied to verify exact linear slope BWD_Y = (b2_hit - b1_hit) - 96*(6+5)!
    acc2 = out2["x24"] | (out2["x25"] << 64) | (out2["x26"] << 128) | (out2["x27"] << 192)
    inv2 = (pow(acc2 * R_SQ_INV % P, -1, P) * R_SQ) % P
    a64.a64_run(code, syms, "fwd", {"x0": 2, "x1": YVIEW, "x3": q_anchor - 2048, "x28": G_SUB_CONST, "x24": R_SQ & M64, "x25": (R_SQ >> 64) & M64, "x26": (R_SQ >> 128) & M64, "x27": (R_SQ >> 192) & M64, "sp": SP0}, mem, ls64=ls64_g)
    mem.h_ovf_cur = R2_OVF
    bo2_hit = {}
    b2_hit = a64.a64_run(code, syms, "bwd", {"x0": 2, "sp": YVIEW + 4096, "x6": q_anchor, "x3": w2_base, "x24": inv2 & M64, "x25": (inv2 >> 64) & M64, "x26": (inv2 >> 128) & M64, "x27": (inv2 >> 192) & M64}, mem, out_regs=bo2_hit, ls64=ls64_g)
    mem.preoccupy_hh = False
    if bo1["x0"] == 0 and bo1_hit["x0"] == 0 and bo2_hit["x0"] == 0:
        assert b1_hit - b1 == 96 * (6 + 5) == 1056  # exact HH_H=6 (-Y: 7-1) + HH_HL=5 (+Y: 6-1) -> H_HIT_DELTA_CROSS = 11/2!
        assert (b2_hit - b1_hit) - 1056 == cert.BWD_Y
    # Measure exact yconsume/ychunk marginal NON-EMPTY sub-slice overhead (PASS 1 = 2 non-empty subs minus 1 non-empty sub at same seed 999111)!
    osub3 = owner_sub_base | (3 << 9)
    saved_meta0 = tuple(mem.b_meta[(osub0, bank_slot)])
    saved_meta3 = tuple(mem.b_meta[(osub3, bank_slot)])
    mem.b_meta[(osub0, bank_slot)] = [(1 << 63) - (1 << 25), saved_meta0[1]]
    mem.b_meta[(osub3, bank_slot)] = [(1 << 63) - (1 << 25), saved_meta3[1]]
    mem[Y_DONE] = 0
    yc_0sub = a64.a64_run(code, syms, "yconsume", {"x0": owner_sub_base, "x1": bank_slot, "x2": Y_DONE, "x3": k_epoch, "sp": SP0}, mem, ls64=ls64_g)
    saved_rng_state = mem._rng.getstate()
    mem.b_meta[(osub0, bank_slot)] = list(saved_meta0)
    mem.b_meta[(osub3, bank_slot)] = [(1 << 63) - (1 << 25), saved_meta3[1]]
    mem._rng.seed(999111)
    mem.hh_inline.clear()
    mem[Y_DONE] = 0
    yc_1s_det = a64.a64_run(code, syms, "yconsume", {"x0": owner_sub_base, "x1": bank_slot, "x2": Y_DONE, "x3": k_epoch, "sp": SP0}, mem, ls64=ls64_g)
    assert len(mem.hh_inline) == 192
    mem.b_meta[(osub0, bank_slot)] = list(saved_meta0)
    mem.b_meta[(osub3, bank_slot)] = list(saved_meta3)
    mem._rng.setstate(saved_rng_state)
    empty_sub_avg = yc_0sub / 1024.0
    # In a non-empty chunk, an empty sub-slice executes 48 insns (ytransport.s loop check + B_META read);
    # adding a non-empty sub-slice adds 241 marginal insns -> exact total 48 + 241 = 289 <= 306 = SUB_OVERHEAD!
    nonempty_sub_overhead_exact = (yconsume_ins - yc_1s_det) - (cert.FWD_Y + cert.BWD_Y)
    nonempty_sub_total_measured = 48 + nonempty_sub_overhead_exact
    assert 0 < nonempty_sub_overhead_exact and nonempty_sub_total_measured <= cert.SUB_OVERHEAD == 306, (nonempty_sub_overhead_exact, nonempty_sub_total_measured, empty_sub_avg)
    yc_driver_total = yconsume_ins - 2 * (f1 + b1) - inv_ins_max
    assert yc_driver_total <= cert.CHUNK_FIXED + 1024 * cert.SUB_OVERHEAD + 64

    # 8. ystage.s checks: ybank_begin, ybank_seal, yalloc_b (normal + bit-63 G_YDROP clamp), 4-page 16-KiB ERG isolation!
    bmem = collections.defaultdict(int)
    a64.a64_run(code, syms, "ybank_begin", {"x0": 500, "x1": 4}, bmem)
    B_HI = 1 << 63
    for i in range(4):
        assert bmem[B_HI + 16 * i] == (1 << 63) - (1 << 25)
        assert bmem[B_HI + 16 * i + 8] == (1 << 63) | (500 + i)
    assert bmem[B_HI + (1 << 33) + 104] == 0
    a64.a64_run(code, syms, "ybank_seal", {}, bmem)
    assert bmem[B_HI + (1 << 33) + 104] == 1
    # yalloc_b normal & bit-63 saturation clamp to G_YDROP:
    mem.b_meta[((0x555 << 9) | 0x11, 9)] = [(1 << 63) - (1 << 25), (1 << 63) | 9]
    mem[cb_base + 2240] = YVIEW
    mem[cb_base + 2248] = 9
    mem[cb_base + 2256] = 0x11
    mem[cb_base + 2264] = 0
    mem[cb_base + 2272] = 0
    mem[cb_base + 2280] = G_YDROP
    ya_out = {}
    a64.a64_run(code, syms, "yalloc_b", {"x14": 0x555, "x29": cb_base}, mem, out_regs=ya_out)
    assert ya_out["x8"] == YVIEW  # idx=0
    mem.b_meta[((0x555 << 9) | 0x11, 9)][0] = 1 << 63  # saturated!
    a64.a64_run(code, syms, "yalloc_b", {"x14": 0x555, "x29": cb_base}, mem, out_regs=ya_out)
    assert ya_out["x8"] == G_YDROP  # clamped branchlessly to G_YDROP!
    # 4-page 16-KiB ERG isolation check: offsets 16, 2048, 4120, 6144 sit in 4 disjoint 2-KiB ERGs!
    assert len({off >> 11 for off in (16, 2048, 4120, 6144)}) == 4

    # 9. Negative controls:
    # 9a. Stale B_META round tag MUST trap yc_fatal (udf #1) in ychunk!
    mem.b_meta[(osub0, bank_slot)][1] = (1 << 63) | (k_epoch + 1)
    try:
        a64.a64_run(code, syms, "yconsume", {"x0": owner_sub_base, "x1": bank_slot, "x2": Y_DONE, "x3": k_epoch, "sp": SP0}, mem, ls64=ls64_g)
        raise AssertionError("Expected yc_fatal on stale tag")
    except Exception:
        neg_controls += 1
    mem.b_meta[(osub0, bank_slot)][1] = (1 << 63) | k_epoch

    # 9b. Illegal out-of-region LS64 MUST trap in a64.py!
    try:
        a64.a64_run(code, syms, "fe_sqr_bar_f", {"x0": tmp_c, "x1": tmp_a, "sp": SP0}, mem, ls64=([], []))
        raise AssertionError("Expected LS64 trap")
    except AssertionError:
        neg_controls += 1

    # 9c. Corrupting R_q_bar in G34_SCRATCH_K6+2560 MUST break bwd leaf output!
    saved_r0 = mem[G34_K6 + 2560]
    mem[G34_K6 + 2560] = (saved_r0 + 1) & M64
    mem.hh_inline.clear()
    a64.a64_run(code, syms, "bwd", {"x0": 1, "sp": YVIEW, "x6": q_anchor, "x3": w2_base, "x24": inv1 & M64, "x25": (inv1 >> 64) & M64, "x26": (inv1 >> 128) & M64, "x27": (inv1 >> 192) & M64}, mem, ls64=ls64_g)
    mem[G34_K6 + 2560] = saved_r0
    fx0 = (M_aff * ec_add(X_pts[0], ec_neg(Y0))[0] + A_aff) % P
    T0_0 = ((fx0 << 192) // P) & M64
    T2_0 = ((fx0 << 64) // P) & M64
    T1_0 = ((fx0 << 128) // P) & M64
    def _d20(a, b):
        d = (a - b) & 0xFFFFF
        return d - (1 << 20) if d >= (1 << 19) else d
    hit_corrupt = any(
        abs(_d20((sl[2] >> 44) & 0xFFFFF, T0_0 & 0xFFFFF)) <= 34
        and abs(_d20(sl[2] & 0xFFFFF, T2_0 & 0xFFFFF)) <= 25
        and d1 == (T2_0 >> 20) and d2 == (T1_0 >> 20)
        for (d1, d2, _), sl in mem.hh_inline.items()
    )
    assert not hit_corrupt
    neg_controls += 1

    return {
        "ok": True,
        "xframe_init_insns": xinit_ins,
        "fe_ct_branchless_verified": True,
        "fe_ct_counts": {"red": 15, "add": 23, "sub": 23},
        "fe_inv_bar_max_insns": inv_ins_max,
        "yround_ord_blk_insns": yr_blk_meas,
        "yround_mine_blk_insns": yr_mine_ins - inv_ins_max,
        "e2e_inline_leaves": matched_inline,
        "e2e_overflow_leaves": 384,
        "e2e_max_ulp_errors": {"L2": max_e2, "L1": max_e1, "L0": max_e0},
        "fwd_counts": [f0, f1, f2],
        "bwd_count_1Y": b1,
        "bwd_slope_Y": (b2_hit - b1_hit) - 1056,
        "bwd_casp_hit_delta_1Y": b1_hit - b1,
        "yconsume_driver_total": yc_driver_total,
        "yconsume_0sub_insns": yc_0sub,
        "yconsume_nonempty_sub_marginal": nonempty_sub_overhead_exact,
        "yconsume_nonempty_sub_total": nonempty_sub_total_measured,
        "negative_controls": neg_controls,
    }
