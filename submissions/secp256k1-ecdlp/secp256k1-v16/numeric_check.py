"""Independent definition checks for 17-FAM Joint-Packed K8 (MX=64, r=4 Octad, 337-FAM); no production-scale execution."""
import json, pathlib, hashlib, sys
HERE = next(p for p in (pathlib.Path(__file__).resolve().parent, pathlib.Path("/snapshot/files"), pathlib.Path.cwd()) if (p / "certificate.py").is_file())
sys.path.insert(0, str(HERE))
from fractions import Fraction as F
import certificate as c
assert not c.FAILED, c.FAILED
# Definition-bound schedule inequalities, independent of float seed/root loops.
D = 140000**3; T = (256 * 23294000000)**4
for i, m in enumerate(c.MQ1):
    m2 = m * m; m4 = m2 * m2; m1 = m + 1; m1 *= m1; m1 *= m1
    target = T * (i * i * i)
    assert m4 * D <= target < m1 * D
qq = [b - a for a, b in zip(c.MQ1, c.MQ1[1:])]
assert qq == c.Q1G and len(qq) == 140000 and sum(qq) == 256 * 23294000000
assert max(qq) == 823925624 and min(qq) == 31946086 and max(qq) <= 25 * (1 << 25) and max(qq) > 24 * (1 << 25)
assert c.BANK_SLOTS == 1 << 25 and c.N_SUB == 1024 and c.N_BANK == (1 << 53) * 32 * c.N_SUB and c.K_S == 53 and c.WK8_01 == (101, 102)
assert c.R_POOL == 32 and c.N_POOLS == 1024 and c.LOG2_POOLS == 10 and c.MAX_POOL_GEN == (1 << 48) and c.K_NEED_MINE == 8192
assert all(1 <= (q + (1 << 25) - 1) // (1 << 25) <= 31 for q in qq)
# Independent check of 324-pair (sgn1,t1,i1,sgn2,t2,i2) averaged D_LAB_SYM and single-leaf domination:
_wh324 = [max(c.ERRH18[r1][i1][1], c.ERRH18[r2][i2][1]) - min(c.ERRH18[r1][i1][0], c.ERRH18[r2][i2][0])
          for r1 in range(6) for i1 in range(3) for r2 in range(6) for i2 in range(3)]
_wl324 = [max(c.ERRL18[r1][i1][1], c.ERRL18[r2][i2][1]) - min(c.ERRL18[r1][i1][0], c.ERRL18[r2][i2][0])
          for r1 in range(6) for i1 in range(3) for r2 in range(6) for i2 in range(3)]
assert _wh324 == c.WH324 and _wl324 == c.WL324 and all(d <= c.D_LAB_SYM for d in c.D_LAB_SINGLE)
assert c.B1_MINE == 112 and c.B2_MINE == (1 << 145) and c.MU_POOL_LO > c.K_NEED_MINE
assert c._DEL_OCT == (F(16, 1) * (c.N1_MINE_HI**7) / (6 * (c.B2_MINE**6)) + F(64, 7) * (c.N1_MINE_HI**6) / (4 * (c.B2_MINE**5)) + F(16, 3) * (c.N1_MINE_HI**5) / (2 * (c.B2_MINE**4)) + 32 * (c.MU_POOL_HI**2) * (1 + c.PTS_MINE_CHAIN) / c.S_HALF)
assert c._K_CORR == 6 and c._K_DEF == (1 << 33) and c._K_CLN == 2048 and c._OVF_CRES < c._OVF_CND
assert c._OVF2_R_EXTRA <= c._OVF_R_EXTRA <= c._OVF4_R_EXTRA < F(1, 1 << 16)
# Direct-home proof anchors and signed cap gaps independently recomputed.
assert c.N_REL == 0 and c.N_HOME == (1 << 88) and c.ALLN == c.NODES + c.N_HOME
home_mean = F(c.S_MINE_EMIT + c.E_S1_PAIRS, c.N_HOME)
home_threshold = c.CAP_H // c.PTS_MINE_CHAIN
home_exponent = F(88) + F(3, 2) * home_mean - home_threshold
assert home_exponent < -200 and home_exponent == c._MINE_HOME_EXPONENT
assert c.P_A_SMALL_HI == 1 and c.K_MINE_FILT == 0
assert c.P_FS_BORROW == 0 and c.BWD_INC == c.BWD_INC_BASE
assert c.D_WRAP_CHAIN == F(6 * c.L_CHAIN, c.r - 1) and c.NODES_ACT == c.NODES
assert c.EPS_SLICE_HI == 0 and c.EPS_SLICE_LO == 0 and c.SLICE_SURV_HI == 1
assert c.P_SAME_A_ALL < F(1, 1 << 39) and c.D_XMINE_ALL < F(1, 1 << 140) and c.P_MINE_ZERO_ALL < F(1, 1 << 140)
assert c.TFULL["cs"] < F(1, 1 << 79) and c.D_DROP < F(1, 1 << 26)
assert c.CAP_H - c.FIXED_LEAVES - (c.TFULL["Sp"] * c.cf + 1) - c.CAP_H_DEF > 0
# Independent 4-strip horizontal slice + L2 + Factor-96 KB_173 + Hasse-Weil/Schmidt checks for HH_INLINE (~p[61:18]):
assert c.MH_B == 18 and c.KEYBITS == 85 and c.KB_173 == c.KB(173)
assert (2 * c.B_HA + 1) * 4 * (2 * c.B_HB + 1) * (2 * c.B_LA * (1 << 128) + 2 * c.FA) * (2 * c.B_L * (1 << 128) + 4 * c.FA - 2 * c.FB) < 16 * c.p * (1 << 83) * (1 + F(1, c.KBF))
def _h_ind(x):
    if x <= F(1, 3): return x
    if x <= F(1, 2): return (1 - x) / 2
    if x <= F(2, 3): return (3 * x - 1) / 2
    return F(1, 2)
def _h4_ind(t): return sum(_h_ind(t + F(k, 4)) for k in range(4))
assert max(_h4_ind(t) for t in (F(0), F(1, 12), F(1, 6), F(1, 4))) == F(3, 2)
_pts4 = (F(0), F(1, 12), F(1, 6), F(1, 4))
assert F(9, 4) * sum((_h4_ind(a)**2 + _h4_ind(a) * _h4_ind(b) + _h4_ind(b)**2) * (b - a) / 3 for a, b in zip(_pts4, _pts4[1:])) == F(1037, 1024) == c.F4_L2
assert F(27, 16) * sum((_h4_ind(a)**3 + _h4_ind(a)**2 * _h4_ind(b) + _h4_ind(a) * _h4_ind(b)**2 + _h4_ind(b)**3) * (b - a) / 4 for a, b in zip(_pts4, _pts4[1:])) == F(67967, 65536) == c.F4_L3
assert F(81, 64) * sum(sum(_h4_ind(a)**j * _h4_ind(b)**(4 - j) for j in range(5)) * (b - a) / 5 for a, b in zip(_pts4, _pts4[1:])) == F(5623281, 5242880) == c.F4_L4
assert c.F4_L4_OVF_DIFF == (32 * c.F4_L4_OVF_ALL - c.F4_L4) / 32
assert c.KB_C132 <= F(376, 1000) * c.KB_BUCKET and c.PAIRM_L2 < F(1015, 1000) * F(1, 1 << 132) and c.S1_OVF_MAX < F(90, 100) * 32 * c.KB_C132 and c.S2_OVF_MAX < F(81, 100) * 32 * (c.KB_C132 ** 2)
assert c.PAIRM_L3 < F(105, 100) * F(1, 1 << 264) and c.PAIRM_L3 < c.KB_C132 * c.PAIRM_L2
assert c.PAIRM_L4_OVF < F(102, 100) * F(32, 1 << 396) and c.PAIRM_L4_OVF < c.PAIRM_L2 * c.S2_OVF_MAX
assert c._L2_CS_UB * c._L2_CS_UB >= c.D_LAB_132_MAX * c.KB_BND_132 * c._L2_CHI_L2
assert pow((-7) % c.p, (c.p - 1) // 3, c.p) != 1 and pow(7, (c.p - 1) // 2, c.p) != 1
# Independent exact interval log: dyadic arithmetic, atanh power series.
S = 1 << 320

def cdiv(n, d): return (n + d - 1) // d

def ln_range(value):
    assert 1 <= value <= 2
    t = (value - 1) / (value + 1); lo = t.numerator * S // t.denominator; hi = cdiv(t.numerator * S, t.denominator)
    lo2 = lo * lo // S; hi2 = cdiv(hi * hi, S)
    p0, p1 = lo, hi; z0 = z1 = 0
    for j in range(180):
        z0 += p0 // (2 * j + 1); z1 += cdiv(p1, 2 * j + 1)
        p0 = p0 * lo2 // S; p1 = cdiv(p1 * hi2, S)
    tail = cdiv(9 * p1, 8 * 361)
    return F(2 * z0, S), F(2 * (z1 + tail), S)

l2, h2 = ln_range(F(2))
x = c.E_TOTAL / 1000
k = x.numerator.bit_length() - x.denominator.bit_length()
while x < F(2)**k: k -= 1
while x >= F(2)**(k + 1): k += 1
lo, hi = ln_range(x / F(2)**k)
loglo = F(k) + lo / h2; loghi = F(k) + hi / l2
assert loghi <= c.CLAIM and loglo > c.CLAIM - F(1, 10**15)
assert c.CLAIM < F(122897053444563165, 10**15) - F(10, 1000)
# Gate is minimal for the stated success lower bound.
assert c.P_GATE * c.LO_RUN >= F(39, 100)
assert F(c.K_GATE - 1, 1 << 128) * c.LO_RUN < F(39, 100)
assert c.E_TOTAL == 256 + F(c.K_GATE, 1 << 128) * sum(c.ROWS)
assert len(c.ROWS) == 26 and all(row >= 0 for row in c.ROWS)
# Independent census of shared table banks (337-FAM: 320 Q_TBL_TOOM3 + 17-FAM joint K8 decode map:
# global SQ_0 (2^65 x 64 PiB), 3-sign SQ_1 (3*2^65 x 64 PiB), 3-sign w1[51]-split SQ_2 (3*2^67 x 64 PiB), SQ_M0/M1/M2, BETA_0..2;
# per-pool 5-bank g2-routed Q_TBL_TOOM3 (96,100,100,100,68) x MX=64 + 24 X3B tables;
# per-pool 2-bank K8_01 ((101, 102); R=45, 2,048-B, 48 cols) + 15-bank K8_15 (3x(102,102,102,103,103); R=48, 256-B, 8 cols)).
pools = 1024; wk8_01 = (101, 102); wk8_15 = (102, 102, 102, 103, 103) * 3
sk8_01 = sum(1 << w for w in wk8_01); sk8_15 = sum(1 << w for w in wk8_15)
banks_k8_01_pool = sum((1 << w) >> 45 for w in wk8_01)
banks_k8_15_pool = sum((1 << w) >> 48 for w in wk8_15)
banks_z128_pool = 64 * ((1 << 57) + (1 << 61))
banks_z64_pool = 64 * (2 * (1 << 62) + (1 << 30))
banks_x3b_pool = 24 * (1 << 41)
banks_sq0_global = 1 << 65
banks_sq1_global = 3 << 65
banks_sq2_global = 3 << 67
banks_sqm0_global = 1 << 46
banks_sqm1_global = 1 << 51
banks_sqm2_global = 3 << 66
banks_beta0_global = 1 << 40
banks_beta1_global = 1 << 39
banks_beta2_global = 1 << 39
banks_beta_global = banks_beta0_global + banks_beta1_global + banks_beta2_global
n_t_64p = pools * (banks_k8_01_pool + banks_k8_15_pool)
n_t_z128 = pools * banks_z128_pool
n_t_z64 = pools * banks_z64_pool
n_t_x3b = pools * banks_x3b_pool
_rb_slices = (
    (0, 1 << 68, c.N_BANK),
    (1 << 68, (1 << 68) + (1 << 65), banks_sq0_global),
    ((1 << 68) + (1 << 66), (1 << 68) + (1 << 66) + 3 * (1 << 65), banks_sq1_global),
    ((1 << 69) + (0 << 64), (1 << 69) + (1 << 64), banks_beta_global),
    ((1 << 69) + (1 << 64), (1 << 69) + (2 << 64), banks_sqm0_global),
    ((1 << 69) + (2 << 64), (1 << 69) + (3 << 64), banks_sqm1_global),
    ((1 << 69) + (3 << 64), (1 << 69) + (4 << 64), n_t_x3b),
    ((1 << 69) + (1 << 66), (1 << 69) + (4 << 66), banks_sqm2_global),
    (1 << 70, (1 << 70) + 3 * (1 << 67), banks_sq2_global),
    (1 << 72, (1 << 72) + 17 * (1 << 67), n_t_64p),
    (1 << 74, (1 << 74) + 320 * (1 << 72), n_t_z128 + n_t_z64),
)
assert all(lo < hi and req <= hi - lo for lo, hi, req in _rb_slices)
assert all(a[1] <= b[0] for a, b in zip(_rb_slices, _rb_slices[1:])) and _rb_slices[-1][1] < (1 << 81) < (1 << 88)
assert ((1 << 69) | (3 << 64) | (1023 << 47) | (23 << 42) | (2 << 40) | ((1 << 40) - 1)) < (1 << 69) + (4 << 64)
assert ((1 << 72) | (16 << 67) | (1023 << 57) | ((1 << 57) - 1)) < (1 << 74)
assert ((1 << 74) + ((319 << 72) | (1023 << 62) | ((1 << 62) - 1))) < (1 << 81)
assert (c.N_T_64P == n_t_64p and c.N_T_Z128 == n_t_z128 and c.N_T_Z64 == n_t_z64 and c.N_T_X3B == n_t_x3b
        and c.N_T_SQ0 == banks_sq0_global and c.N_T_SQ1 == banks_sq1_global and c.N_T_SQ2 == banks_sq2_global
        and c.N_T_SQM0 == banks_sqm0_global and c.N_T_SQM1 == banks_sqm1_global and c.N_T_SQM2 == banks_sqm2_global
        and c.N_T_BETA0 == banks_beta0_global and c.N_T_BETA1 == banks_beta1_global and c.N_T_BETA2 == banks_beta2_global
        and c.N_T == n_t_64p + n_t_z128 + n_t_z64 + n_t_x3b + banks_sq0_global + banks_sq1_global + banks_sq2_global + banks_sqm0_global + banks_sqm1_global + banks_sqm2_global + banks_beta_global)
# Independent row and bank-setup build census (exact-run-length UDIV Dirichlet builders + 4096x 2-limb tbld_fe1 + 1D-Dirichlet tbld_sq_dir/tbld_sq2_dir + linear tbld_sq_m0/m2 + tbld_beta448).
sq0_row = F(5121, 512) + F(200, 65535) + F(2 * 1 * 65536 * (131072 * 64 + 256), 1 << 50)
sq1_row = F(5121, 512) + F(200, 65535) + F(2 * 1 * 65536 * (131072 * 64 + 256), 1 << 50)
sq2_row = F(4097, 512) + F(240, 131071) + F(160, 1 << 18) + F(2 * 1 * 131072 * (131072 * 64 + 256), 1 << 50)
sq0_build_rows = sq0_row * (1 << 115)
sq0_build_banks = banks_sq0_global * ((1 << 23) + (1 << 15))
sq1_build_rows = 3 * sq1_row * (1 << 115)
sq1_build_banks = banks_sq1_global * ((1 << 23) + (1 << 15))
sq2_build_rows = 3 * sq2_row * (1 << 117)
sq2_build_banks = banks_sq2_global * ((1 << 23) + (1 << 15))
sqm0_build_rows = 4 * (1 << 98)
sqm0_build_banks = banks_sqm0_global * (64 + (1 << 15))
sqm1_build_rows = 4 * (1 << 94)
sqm1_build_banks = banks_sqm1_global * (64 + (1 << 15))
sqm2_build_rows = 3 * F(513, 128) * (1 << 116)
sqm2_build_banks = banks_sqm2_global * (8192 + (1 << 15))
beta_build_rows = F(73, 8) * ((1 << 86) + (1 << 85) + (1 << 85))
beta_build_banks = banks_beta_global * (15 + (1 << 15))
p1_39 = F(20481, 2048) + F(160, 4362) + F(530 * 4362 * 4362, 1 << 39)
p1_38 = F(20481, 2048) + F(160, 3462) + F(530 * 3462 * 3462, 1 << 38)
p1_45 = F(20481, 2048) + F(160, 17447) + F(530 * 17447 * 17447, 1 << 45)
p1_48 = F(20481, 2048) + F(160, 34894) + F(530 * 34894 * 34894, 1 << 48)
fe1_39_row = F(12385, 2048) + F(64 * 5334 * 5334, 1 << 39)
fe1_38_row = F(12385, 2048) + F(64 * 5334 * 5334, 1 << 38)
o2_38 = F(10433, 1024) + F(160, 2557) + F(320 * 2557 * 145 * 145, 1 << 38)
qt_row = F(801, 8); qt_fix = 292
# Independent exact interval-to-bank-set proof for wire-only dead-quadrant skip (a,b in [0,2^96-1], c_full in [-4*2^64,5*2^64-1]):
def _qt_live_banks(lo_v, hi_v, r_bits, g2_sign):
    tot = 0; m98 = (1 << 98) - 1
    for g2 in range(4):
        sh = g2_sign * (g2 << 96)
        a0, b0 = lo_v + sh, hi_v + sh
        assert b0 - a0 < (1 << 98)
        ra, rb = a0 & m98, b0 & m98
        if (a0 >> 98) == (b0 >> 98): tot += (rb >> r_bits) - (ra >> r_bits) + 1
        else: tot += (((1 << 98) - 1) >> r_bits) - (ra >> r_bits) + 1 + (rb >> r_bits) + 1
    return tot
_c_lo, _c_hi = -(4 << 64), (5 << 64) - 1; _b96 = (1 << 96) - 1
_qt_z1_ind = F(_qt_live_banks(_c_lo, 2 * _b96 + _c_hi, 39, 1), 1 << 61)
_qt_zz2_ind = F(_qt_live_banks(-_b96 + _c_lo, _b96 + _c_hi, 38, 1), 1 << 62)
_qt_z20_ind = F(_qt_live_banks(-3 * _b96 - 4 * _c_hi, -4 * _c_lo, 38, -1), 1 << 62)
assert c.QT_DQ_Z1 >= _qt_z1_ind and c.QT_DQ_ZZ2 >= _qt_zz2_ind and c.QT_DQ_Z20 >= _qt_z20_ind
assert c.QT_DQ_Z1 == _qt_z1_ind and c.QT_DQ_ZZ2 == _qt_zz2_ind and c.QT_DQ_Z20 == _qt_z20_ind
z_build_rows = pools * 64 * qt_row * ((1 << 96) + (_qt_z1_ind + _qt_zz2_ind + _qt_z20_ind) * (1 << 100) + (1 << 68))
z_build_banks = (n_t_z128 + n_t_z64) * (qt_fix + (1 << 15))
x3b_build_rows = pools * 24 * p1_45 * ((1 << 86) + 2 * (1 << 85))
x3b_build_banks = n_t_x3b * (160 + (1 << 15))
k8_01_build_rows = pools * (24 * p1_45) * sk8_01
k8_01_build_banks = pools * banks_k8_01_pool * (24 * 160 + (1 << 15))
k8_15_build_rows = pools * (4 * p1_48) * sk8_15
k8_15_build_banks = pools * banks_k8_15_pool * (4 * 160 + (1 << 15))
assert sum(c.T_BUILD_ROWS.values()) == sq0_build_rows + sq1_build_rows + sq2_build_rows + sqm0_build_rows + sqm1_build_rows + sqm2_build_rows + beta_build_rows + z_build_rows + x3b_build_rows + k8_01_build_rows + k8_15_build_rows
assert sum(c.T_BUILD_BANKS.values()) == sq0_build_banks + sq1_build_banks + sq2_build_banks + sqm0_build_banks + sqm1_build_banks + sqm2_build_banks + beta_build_banks + z_build_banks + x3b_build_banks + k8_01_build_banks + k8_15_build_banks
assert c.E_Z_CARRY == 0 and c.Y_TRANSPORT == 0
priv_gen = 0
assert c.XTBLD_PRIV == priv_gen
t_node = ((5 << 20) // 32) * 2 * 256 + ((1 << 22) + (1 << 21)) + 64 * (1 << 17) + (4 * 64 + 8) * 256 + 4096
t_sq_barrier = 7 * (40 * (c.N_T_SQ0 + c.N_T_SQ1 + c.N_T_SQ2 + c.N_T_SQM0 + c.N_T_SQM1 + c.N_T_SQM2 + c.N_T_BETA + c.NODES + 1) + 2 * (c.N_T_SQ0 + c.N_T_SQ1 + c.N_T_SQ2 + c.N_T_SQM0 + c.N_T_SQM1 + c.N_T_SQM2 + c.N_T_BETA + c.NODES + 1) * 256)
t_barrier = 7 * (40 * (c.N_T + c.NODES + 1) + 2 * (c.N_T + c.NODES + 1) * 256)
assert c.T_NODE == t_node and c.T_SQ_BARRIER == t_sq_barrier and c.T_BUILD_BARRIER == t_barrier
assert c.ROWS[7] == c.NODES * priv_gen + c.T_BUILD_ALL + c.E_Z_CARRY + c.N_T * t_node + t_sq_barrier + t_barrier + c.NODES * 16
tablecheck = dict(tbld_k8_01_formula="3840 + 24*(20481/2048+160/17447+530*17447^2/2^45)*n",
                  tbld_k8_15_formula="640 + 4*(20481/2048+160/34894+530*34894^2/2^48)*n",
                  tbld_qt_toom3_formula="292 + (801/8)*n (64x-unrolled 2x tbld_qt_lag_pair + tbld_qt_lag_single + tbld_qt_fe1_192 + exact wire-only dead-quadrant skip)",
                  tbld_x3b_formula="160 + (20481/2048+160/17447+530*17447^2/2^45)*n",
                  tbld_sq_dir_ub="SQ0/1:5121/512+200/65535+vhead, SQ2:4097/512+240/131071+160/2^18+vhead, SQM0/1:4, SQM2:513/128+8192", tbld_beta448_exact="15 + (73/8)*n",
                  e_z_carry=0, y_transport=0, dirichlet_search_bound=str(c.DIRICHLET_SEARCH_BOUND),
                  n_t_64p=str(n_t_64p), n_t_z128=str(n_t_z128), n_t_z64=str(n_t_z64), n_t_x3b=str(n_t_x3b), banks_total=str(c.N_T),
                  private_per_generator=str(priv_gen),
                  scope='Independent 337-FAM g2-routed Q_TBL_TOOM3 (MX=64) + 17-FAM joint K8_01/K8_15 + 24 X3B table-population and exact builder arithmetic.')
# Independent byte census: disjoint populated intervals, plus shared code/stack reserve.
bank = (1 << 63) + (1 << 31) + 3 * (1 << 24) + (5 << 20) + (2 << 20)
assert bank == c.B_BYTES
tz128 = (1 << 47) + (1 << 24) + (2 << 20) + (5 << 20) + (2 << 20)
tz64 = (1 << 46) + (1 << 24) + (2 << 20) + (5 << 20) + (2 << 20)
t64p = (1 << 56) + (1 << 24) + (2 << 20) + (5 << 20) + (2 << 20)
tsq0 = (1 << 56) + (1 << 24) + (2 << 20) + (5 << 20) + (2 << 20)
tsq1 = (1 << 56) + (1 << 24) + (2 << 20) + (5 << 20) + (2 << 20)
tsq2 = (1 << 56) + (1 << 24) + (2 << 20) + (5 << 20) + (2 << 20)
tsqm0 = (1 << 56) + (1 << 24) + (2 << 20) + (5 << 20) + (2 << 20)
tsqm1 = (1 << 47) + (1 << 24) + (2 << 20) + (5 << 20) + (2 << 20)
tsqm2 = (1 << 56) + (1 << 24) + (2 << 20) + (5 << 20) + (2 << 20)
tbeta = (1 << 52) + (1 << 24) + (2 << 20) + (5 << 20) + (2 << 20)
assert tz128 == c.T_BYTES == sum(b - a for _, a, b in c.T_MEM_REGIONS) + (7 << 20)
assert tz64 == c.T_64T_BYTES and t64p == c.T_64P_BYTES and tsq0 == c.T_SQ0_BYTES and tsq1 == c.T_SQ1_BYTES and tsq2 == c.T_SQ2_BYTES and tsqm0 == c.T_SQM0_BYTES and tsqm1 == c.T_SQM1_BYTES and tsqm2 == c.T_SQM2_BYTES and tbeta == c.T_BETA0_BYTES == c.T_BETA1_BYTES == c.T_BETA2_BYTES
peak_without_B = ((c.NODES + 1) * c.G_BYTES + (1 << 88) * c.H_BYTES
                  + n_t_z128 * tz128 + n_t_z64 * tz64 + n_t_64p * t64p + n_t_x3b * tbeta
                  + banks_sq0_global * tsq0 + banks_sq1_global * tsq1 + banks_sq2_global * tsq2
                  + banks_sqm0_global * tsqm0 + banks_sqm1_global * tsqm1 + banks_sqm2_global * tsqm2
                  + banks_beta_global * tbeta + c.FABRIC_BYTES)
assert c.PEAK_BYTES == peak_without_B + (1 << 68) * bank
assert c.FABRIC_BYTES == (c.ALLN + (1 << 68) + c.N_T + 1) * (4 * 65536 + (1 << 20))
assert c.PEAK_BYTES < (1 << 142)
A = 0x8000000000000000
assert A % 2048 == 0
assert ("REQ_CURSOR_MONITOR", A - 2048, A) in c.G_MEM_REGIONS
assert any(lo <= A - 8 and A <= hi for _, lo, hi in c.G_MEM_REGIONS)
assert not any(lo <= A - 8 < hi for name, lo, hi in c.G_MEM_REGIONS if name != "REQ_CURSOR_MONITOR")
# Service addresses independently transcribed from emitted source and callback ABI.
G = 34 * (1 << 40); R = 192 * (1 << 40); H = 1 << 55; B = 1 << 63
expect = {"G": G + 0x7800000, "H": H - (32 << 20), "B": B + (1 << 34), "T": R + (20 << 20)}
assert expect == c.GENERIC_BASES
for role, base in expect.items():
    regs = c.ROLE_MAPS[role]
    for offset, length in [(0, 5 * 65536), (3 * 65536 + 8192, 16 * 2048)]:
        assert any(lo <= base + offset and base + offset + length <= hi for _, lo, hi in regs)
    for i in range(16):
        a = base + 3 * 65536 + 8192 + 2048 * i; b = a + 2048
        assert any(lo <= a < b <= hi for _, lo, hi in regs)
assert not any(nm in ("F_W0_PRIV", "FWD_W0_PRIV") for nm, _, _ in c.G_MEM_REGIONS)
assert ("HH_OVF", 0x7000_0000_0000_0000, 0x7000_0000_0000_0000 + (1 << 39) * 32) in c.H_MEM_REGIONS
assert ("HH_INLINE", 0x7100_0000_0000_0000, 0x7100_0000_0000_0000 + (1 << 44) * 32) in c.H_MEM_REGIONS
assert ("H_OVF_CUR", 0x7200_0000_0000_0000, 0x7200_0000_0000_0000 + 4096) in c.H_MEM_REGIONS
assert ("R2_OVERFLOW", 0xfff8_0000_0000_0000, 1 << 64) in c.H_MEM_REGIONS
assert 0xfff8_0000_0000_0000 + (c.CAP_H + 1) * 32 == (1 << 64)
assert ("NX_OVF", 0xfff4_0000_0000_0000, 0xfff8_0000_0000_0000) in c.H_MEM_REGIONS
assert any(lo <= expect["H"] + 4 * 65536 + 24576 and expect["H"] + 5 * 65536 <= hi for _, lo, hi in c.H_MEM_REGIONS)
for role, base in c.PROGRAM_BASES.items():
    assert any(lo <= base and base + (5 << 20) <= hi for _, lo, hi in c.ROLE_MAPS[role])
assert c.G_BYTES == sum(b - a for _, a, b in c.G_MEM_REGIONS) + (7 << 20)
assert c.H_BYTES == sum(b - a for _, a, b in c.H_MEM_REGIONS) + (7 << 20)
for role, base, removed in [("H", expect["H"], "H_GENERIC"), ("H", 0x7100_0000_0000_0000, "HH_INLINE"), ("H", 0x7000_0000_0000_0000, "HH_OVF"), ("G", 84 << 40, "CN")]:
    old = [v for v in c.ROLE_MAPS[role] if v[0] != removed]
    assert not any(lo <= base and base + 64 <= hi for _, lo, hi in old)
for m in (c.G_MEM_REGIONS, c.H_MEM_REGIONS, c.B_MEM_REGIONS, c.T_SQ0_MEM_REGIONS, c.T_SQ1_MEM_REGIONS, c.T_SQ2_MEM_REGIONS, c.T_SQM0_MEM_REGIONS, c.T_SQM1_MEM_REGIONS, c.T_SQM2_MEM_REGIONS, c.T_BETA0_MEM_REGIONS, c.T_BETA1_MEM_REGIONS, c.T_BETA2_MEM_REGIONS) + tuple(c.T_BANK_REGIONS(f) for f in c._ALL_T_FAMS):
    rows = sorted(m, key=lambda v: v[1]); assert all(0 <= a < b <= 1 << 64 for _, a, b in rows)
    assert all(b <= d for (_, a, b), (_, d, e) in zip(rows, rows[1:]))
assert ("T", "builder_stack", 0x800000, 0x810000) in c.SERVICE_SPANS
assert ("G", "builder_stack", G + 0x7c00000, G + 0x7c10000) in c.SERVICE_SPANS
for _role_a, _name_a, _base_a in (
    ("G", "member_offer", G + 0x7300000), ("G", "command_source", G + 0x7600000),
    ("B", "archive_control", B + (1 << 33))):
    assert (_role_a, _name_a, _base_a, _base_a + 16384) in c.SERVICE_SPANS
assert ("G", "y_drop_sink", G + 0x7210000, G + 0x7210000 + 4096) in c.SERVICE_SPANS
assert ("G", "sub_fwd_const", G + 0x8000000, G + 0x8200000) in c.SERVICE_SPANS
assert ("G", "sub_meta", G + 0x8200000, G + 0x8204000) in c.SERVICE_SPANS
assert ("G", "B_LATCH", 0x0c00_0000_0000_0a40, 0x0c00_0000_0000_0a50) in c.SERVICE_ALIASES
assert ("G", "B_META_AP", 0x0c00_0000_0000_0a80, 0x0c00_0000_0000_0a90) in c.SERVICE_ALIASES
assert c.W_DET_MAX > 9 * c.G_GROUPS * c.BARRIER + c._WGL_SUM + c._WGR_SUM + c.G_GROUPS * (c._WGG_C + c.EXCH_ROW)
assert c.K_MINE_FILT == 0 and c.OVF_CHAIN_VISIT == 6 and c.OVF_CHAIN_VISIT_DANGER == 6 and c.OVF_P0_CHAIN_VISIT == 7 and c.OVF_P0_LS1 == 8
assert c.NBATCH_MINE == 1561958491 * 256 and c.OVF_SCAN_REC == F(12577, 1792) and c.OVF_SCAN_GRP == 178
assert c.YR_WORDS_NEW == 1298 and c.YR_FIX == c.YR_FIX_FAST == c.YR_FIX_MAX == 13225 and c.YR_BLK == c.YR_BLK_FAST == c.YR_BLK_MAX == 57080 and c.YR_BLK_MINE == c.YR_BLK_MINE_FAST == c.YR_BLK_MINE_MAX == 16559 and c.INV == c.INV_FAST == c.INV_MAX == 13215
assert c.H_HIT_DELTA_CROSS == F(16301, 2304) and c.H_HIT_DELTA == 8 and c.BWD_BASE_2Y == 77880 and c.BWD_BASE_1Y == 38941 and c.W_QT == (96, 100, 100, 100, 68) and c.W_X3B == (86, 85, 85) and c.FIX_EXTRA["QSF"] == 13
assert c.D_2D_STAR == (abs(F((c.p - 1)**2 * (c.r - 3), 9 * c.p * c.p) - F(c.r - 1, 9)) + 2 + 36 * (c.B1_FOURIER**4) * (6 * c.SQRT_P_UP + 1)) / (c.r - 1)
assert c.D_4D_STAR == (abs(F((c.p - 1)**4 * (c.r - 5), 81 * c.p**4) - F(c.r - 1, 81)) + 4 + ((6 * c.B1_FOURIER**2)**4) * (12 * c.SQRT_P_UP + 1)) / (c.r - 1)
assert c.D_5D_STAR == (abs(F((c.p - 1)**5 * (c.r - 6), 243 * c.p**5) - F(c.r - 1, 243)) + 5 + ((6 * c.B1_FOURIER**2)**5) * (15 * c.SQRT_P_UP + 1)) / (c.r - 1)
assert c.D_UJ_BW == F(120 * (c.B1_FOURIER**3) * c.SQRT_P_UP, c.r - 1) < F(1, 1 << 98)
assert c.PJ_MEAN == c.SLICE_SURV_HI * F(4, 3) + c.JPATH * (2 * c.D_WJ + F(1, c.r - 1) + c.D_UJ_BW)
assert c.P_TKT_TAIL.denominator <= (1 << 256) and c.POIS_LT_K.denominator <= (1 << 256)
def _wpc_ind(a_, b_):
    pa, qa = a_; pb, qb = b_
    return min(pa * qb, pb * qa)
def _wpq_ind(s1_, s2_):
    return sum(_wpc_ind(a_, b_) for a_ in s1_ for b_ in s2_)
_wlt_sym_ind = (F(1, 4) * _wpq_ind(c._WLT_STRATA_E, c._WLT_STRATA_E)
                + F(1, 4) * _wpq_ind(c._WLT_STRATA_O, c._WLT_STRATA_O)
                + F(1, 2) * _wpq_ind(c._WLT_STRATA_E, c._WLT_STRATA_O))
assert c.WLT_SYM_4Q == _wlt_sym_ind and c.WLT_PAIR_COEF == 2 * c.D_WLT + _wlt_sym_ind
assert c.WLT == [(12, 6, 1)] * 5 and c._WLT_REGS == (12, 24, 84, 96, 96, 96, 168, 168)
assert c.D_M_MAX == F(3 * 384 * sum(c._WLT_REGS), 2) and c.D_M == F(5 * 384 * sum(c._WLT_REGS), 4)
assert c._WLT_P_2UP < F(1, 1 << 50) and sum(a[0] for a in c._WLT_STRATA_E) - c._WLT_P_2UP <= c.D_WLT and sum(a[0] for a in c._WLT_STRATA_O) - c._WLT_P_2UP == c.D_WLT
assert c.SITES == [] and c.FIXUPS == [("QSF", 16 * c.L_CHAIN, 1 << 238, 384)]
assert c.D_SITES == 0
assert c._OVF_CORRUPT == 2 * 3 * 256 * c.M_G * c.L_CHAIN * c.LEAVES * c.MX and c._OVF4_CORRUPT == 2 * 4 * 256 * c.M_G * c.L_CHAIN * c.LEAVES * c.MX
assert c.FIX_BATCH == 8 * c.CH and c.ZERO_INIT == (1 << 88) * (((1 << 22) + (1 << 18)) * c.ZERO_PASS + 6)
assert c.N_SLICE_HI == (1 << 213) + 7 * c.SQRT_P_UP * c.B1_FOURIER + 2 and c.SLICE_FAC == F(c.N_SLICE_HI * (1 << 43), c.r - 1)
assert c.TFULL["d_p2"] >= c.LA * c.SG_FULL * c.D_WLT * c.cf / c.CAP_H_DEF
assert c.TFULL["d_rq"] >= 2 * c.KB_173 * c.LEAVES * c.Q1GD * c.Q2 * c.SLICE_FAC * (c.RHO * c.SG_FULL * c.WLT_PAIR_COEF + c.DWS) / (c.REQ_CAP - 2 * c.L_CHAIN - 200000)
assert c.ROWS[23] == (c.NBAR_ALLOW + 5 - 9 * c.G_GROUPS + 9 * F(c.PHIN_SUM, 1 << 256)) * c.BARRIER
for q in qq:
    nb = (q + (1 << 25) - 1) // (1 << 25)
    anchored_bound = 4 * q + 3 * nb * (64 + 62 + 128) + 63
    charged = 3 * 4096 * nb + 8 * q + 4096
    assert charged >= anchored_bound
    assert c.bank_control(q) == (1 << 53) * c.N_SUB * charged + 256
assert c.COLD_SCHEDULE == 140001 * 46 * 16 * 65536 and c.COLD_SCHEDULE < 1 << 43
assert c.COLD_EXPLICIT_BOUND <= c.COLD_PROTOCOL_ALLOWANCE
assert c.PROGRAM_BYTES == 5 << 20
controls = {'single_bank_capacity_fails': max(qq) > (1 << 25),
            'score_one_grid_step_low_fails': loglo > c.CLAIM - F(1, 10**15),
            'gate_one_unit_low_fails': F(c.K_GATE - 1, 1 << 128) * c.LO_RUN < F(39, 100),
            'omit_B_changes_memory': peak_without_B < c.PEAK_BYTES and peak_without_B != c.PEAK_BYTES}
assert all(controls.values())
for f, expect_str in [(F(-123451, 10000), '-12.3451'), (F(-123451, 10000) + F(1, 10**6), '-12.3450')]:
    assert c.dec_up(f, 4) == expect_str
# Programmatic companion-doc sync verification against certificate.py (all 6 .md docs + submission.json):
def _lu4(v): return c.dec_up(c.least_grid_up(F(v), 10000), 4)
_cs_doc = c.summary()
_docs_txt = {fn: (HERE / fn).read_text() for fn in ("proof.md", "callbacks.md", "fabric.md", "lemmas.md", "selected-x.md", "success.md", "submission.json")}
assert "Zero-Branch" not in _docs_txt["submission.json"] and "zero-branch AAPCS64" not in _docs_txt["success.md"]
_FORBIDDEN_STALE = ("SUB_OVERHEAD = 364", "SUB_OVERHEAD=364", "CHUNK_FIXED = 13,929", "CHUNK_FIXED=13,929", "122.463131", "112 Ir/row", "K_S = 54", "(101, 101)", "101+101", "2^44 * 848,232", "9.22307e18", "383,590,849", "267,477,789", "WL = 97", "NWIN = 1,116", "149,913,600,000,000", "16,776,672", "Zero-Branch Lag-Pair", "zero-branch AAPCS64", "w2[61:17]", "w3[43:0]", "80,280,230", "302,231,454", "27,021,597", "c >> 9", "u << 44", ">> 17)", "w3 >> 44", "101 x 2", "101x2", "2 * 2^56 * 1,024", "pool < 2^9", "POOLREG` (`9b`", "44 owner-slice", "193.4001", "3*2^53", "SUB_OVERHEAD = 362", "CHUNK_FIXED = 13,927", "39,321,600,000,000", "14381/2304", "78,238", "39,120", "39119/64", "BWD_FIX = 31", "FB_FIX = 62", "XFRAME_INIT = 796", "15307897365218677/125000000000000", "3,730,544", "3,992,688", "601,299", "409,600,000,000", "10613.320917", "10,613.320917", "78,168", "39,085", "1,434", "91777/4096", "9771/16", "13,928", "13,470", "57,443", "3,731,216", "601,466", "59,301")
for _dfn, _dtxt in _docs_txt.items():
    for _bad in _FORBIDDEN_STALE:
        assert _bad not in _dtxt, f"Stale token {_bad!r} in {_dfn}"

for _n in (_cs_doc["exact_claim_decimal"], _cs_doc["exact_claim_rational"], _cs_doc["exact_gate_numerator"],
           _cs_doc["peak_memory_log2_upper_6dp"], _cs_doc["run_log2_upper_6dp"], _cs_doc["run_units_log2_upper_6dp"],
           _cs_doc["total_log2_upper_6dp"], _cs_doc["preprocessing_units_log2_upper_4dp"],
           f"{c.N_T:,}", f"{c.N_T_64P:,}", f"{c.N_T_Z64:,}", f"{c.COLD_EXPLICIT_BOUND:,}",
           _lu4(c.WLT_SYM_4Q), _lu4(c.WLT_PAIR_COEF), _lu4(c.DEFWLT), _lu4(c.DIRICHLET_SEARCH_BOUND),
           _lu4(c.COLD_EXPLICIT_BOUND), _lu4(c.T_BUILD_ALL), _lu4(sum(c.T_BYTES_DATA.values())),
           "K_S = 53", "101+102", "SUB_OVERHEAD = 363", "CHUNK_FIXED = 13,673", "38,387,712,000,000",
           "2,867", "[77,909, 79,605]", "WL = 105", "NWIN = 1,092", "QT_DQ_Z1"):
    assert _n in _docs_txt["proof.md"], f"proof.md missing {_n}"
for _rw in _cs_doc["rows"]:
    _pat = f"| {_rw['row']} |"
    _ln = next(l for l in _docs_txt["proof.md"].splitlines() if l.startswith(_pat))
    assert f"`{_rw['log2_upper_4dp']}`" in _ln and f"`~{_rw['share_pct']:.4f}%`" in _ln, (_rw, _ln)
for _fn, _req in (
    ("callbacks.md", ("32*m + (u_c ^ gf32_mul(v_c, m))", "38,387,712,000,000", "w2[61:18]", "(w3[42:0] << 15) | w2[17:3]", ">> 18)", "w3 >> 43", "65,536", "K_S = 53", _lu4(c.COLD_EXPLICIT_BOUND), _lu4(c.DIRICHLET_SEARCH_BOUND), f"{c.N_T:,}", f"{c.N_T_64P:,}")),
    ("fabric.md", (_cs_doc["peak_memory_log2_upper_6dp"], f"{c.N_T:,}", f"{c.N_T_Z128:,}", f"{c.N_T_Z64:,}", f"{c.N_T_64P:,}", f"{c.N_T_X3B:,}", _lu4(c.N_T_Z64), _lu4(sum(c.T_BYTES_DATA.values())), _lu4(c.T_BUILD_ALL), _lu4(c.H_HIT_CROSS_BND), "K_S = 53", "(101, 102)", "2^43 * 1,048,575", "43 owner-slice bits + 10 low cluster", "POOLREG` (`10b`", "(1 << 72) | (sf << 67) | (pool << 57) | bank", "QT_DQ_Z1", "QT_DQ_ZZ2", "QT_DQ_Z20", "363", "13,673")),
    ("proof.md", ("101 + 102", "3 * 2^56 * 1,024")),
    ("lemmas.md", (f"{c.QP:,}", "WL = 105", "1,092", _lu4(c.D_WJ), _lu4(c.WLT_SYM_4Q), _lu4(c.WLT_PAIR_COEF), _lu4(c.DEFWLT), _lu4(c.D_BATCH), "21`/`22`-insn", "+BETA2*e1", "1/2^20", "QT_DQ_Z1")),
    ("success.md", (_cs_doc["exact_claim_decimal"], _cs_doc["exact_gate_numerator"], "32*m + (u_c ^ gf32_mul(v_c, m))", "K_S = 53", "65,536", "8754.822425 > 8,192", _lu4(c.WLT_SYM_4Q), _lu4(c.WLT_PAIR_COEF), _lu4(c.DEFWLT), _lu4(c.P_MINE_CAPS), _lu4(c.CS_TKT), _lu4(c.D_DROP), _lu4(c.H_HIT_CROSS_BND), _lu4(c.DIRICHLET_SEARCH_BOUND), _lu4(c.COLD_EXPLICIT_BOUND), _lu4(c.D_PAIR_INVERSE), _cs_doc["cap_tails_log2"]["d_cl"], _cs_doc["cap_tails_log2"]["d_rq"])),
):
    for _tok in _req:
        assert _tok in _docs_txt[_fn], f"{_fn} missing {_tok}"

# Exhaustive finite fibers for the independently specified pair-product map.
from collections import Counter
cases = 0; largest = 0; over6 = None
for prime in (43, 61, 67, 79, 97, 127):
    pts = [(x, y) for x in range(prime) for y in range(prime) if (y * y - x * x * x - 7) % prime == 0]
    counts = Counter(y * y % prime for x, y in pts)
    assert max(counts.values()) <= 6
    for a in counts:
        for b in counts:
            if a >= b: continue
            fibers = Counter()
            for squared_y, multiplicity in counts.items():
                product = (squared_y - a) * (squared_y - b) % prime
                if product: fibers[pow(product, -1, prime)] += multiplicity
            assert max(fibers.values(), default=0) <= 12
            assert counts[a] + counts[b] <= 12
            cases += 1
            for z, multiplicity in fibers.items():
                largest = max(largest, multiplicity)
                if multiplicity > 6 and over6 is None: over6 = dict(prime=prime, A0=a, A1=b, inverse=z, fiber=multiplicity)
assert over6 is not None
assert c.D_PAIR_INVERSE == F(776 * (c.C0 + 1) * c.CH, c.r - 1)
assert c.D_PAIR_INVERSE_CHAIN == F(776 * (c.C0 + 1) * c.L_CHAIN, c.r - 1)
assert c.PAIR_INVERSE_ALL == c.NODES * c.Q1GD * c.CHK * c.D_PAIR_INVERSE
assert c.PAIR_INVERSE_ALL >= c.NODES * c.Q1GD * c.D_PAIR_INVERSE_CHAIN
paircheck = dict(cases=cases, max_fiber=largest, invalid_six_fiber_control=over6,
                 chain_budget=str(c.D_PAIR_INVERSE_CHAIN), nominal_chunk_budget=str(c.D_PAIR_INVERSE),
                 global_budget=str(c.PAIR_INVERSE_ALL), explicit_batch_addition=True,
                 scope='Independent finite fiber and exact-price check; finite fields do not prove production success.')
summary = c.summary()
print(json.dumps(dict(all_checks_pass=True, source_sha256=hashlib.sha256(pathlib.Path(c.__file__).read_bytes()).hexdigest(),
                      independent_schedule_boundaries=len(c.MQ1), independent_log_interval_bits=320,
                      independent_table_checks=tablecheck, independent_pair_inverse_checks=paircheck,
                      controls=controls, certificate=summary), indent=2))
