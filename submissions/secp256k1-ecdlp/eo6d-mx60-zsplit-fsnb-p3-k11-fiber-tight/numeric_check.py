"""Independent definition checks for 12-FAM Joint-Packed K6 (MX=60, 312-FAM); no production-scale execution."""
import json, pathlib, hashlib, sys
HERE = next(p for p in (pathlib.Path(__file__).resolve().parent, pathlib.Path("/snapshot/files"), pathlib.Path.cwd()) if (p / "certificate.py").is_file())
sys.path.insert(0, str(HERE))
from fractions import Fraction as F
import certificate as c
assert not c.FAILED, c.FAILED
# Definition-bound schedule inequalities, independent of float seed/root loops.
D = 120000**28; T = 13220000000000**32
for i, m in enumerate(c.MQ1):
    target = T * i**28
    assert m**32 * D <= target < (m + 1)**32 * D
qq = [b - a for a, b in zip(c.MQ1, c.MQ1[1:])]
assert qq == c.Q1G and len(qq) == 120000 and sum(qq) == 13220000000000
assert max(qq) == 475278167 and min(qq) == 96395884 and max(qq) <= 8 * (1 << 26) and min(qq) > (1 << 26)
assert c.BANK_SLOTS == 1 << 26 and c.N_SUB == 1024 and c.N_BANK == (1 << 53) * 32 * c.N_SUB and c.K_S == 54 and c.WK6_7 == (102,) * 7
assert c.R_POOL == 16 and c.N_POOLS == 512 and c.LOG2_POOLS == 9 and c.MAX_POOL_GEN == (1 << 49) and c.K_NEED_MINE == 15360
assert all(2 <= (q + (1 << 26) - 1) // (1 << 26) <= 8 for q in qq)
# Independent check of 324-pair (sgn1,t1,i1,sgn2,t2,i2) averaged D_LAB_SYM and single-leaf domination:
_wh324 = [max(c.ERRH18[r1][i1][1], c.ERRH18[r2][i2][1]) - min(c.ERRH18[r1][i1][0], c.ERRH18[r2][i2][0])
          for r1 in range(6) for i1 in range(3) for r2 in range(6) for i2 in range(3)]
_wl324 = [max(c.ERRL18[r1][i1][1], c.ERRL18[r2][i2][1]) - min(c.ERRL18[r1][i1][0], c.ERRL18[r2][i2][0])
          for r1 in range(6) for i1 in range(3) for r2 in range(6) for i2 in range(3)]
assert _wh324 == c.WH324 and _wl324 == c.WL324 and all(d <= c.D_LAB_SYM for d in c.D_LAB_SINGLE)
assert c.LAM_UNFILT == c.S_MINE_TOT * c.S_MINE_TOT * c.P_BUCKET_MAX
assert c._K_CORR == 6 and c._K_DEF == (1 << 33) and c._K_CLN == 2048 and c._OVF_CRES < c._OVF_CND
assert c._OVF2_R_EXTRA <= c._OVF_R_EXTRA <= c._OVF4_R_EXTRA < F(1, 1 << 16)
# Direct-home proof anchors and signed cap gaps independently recomputed.
assert c.N_REL == 0 and c.N_HOME == (1 << 88) and c.ALLN == c.NODES + c.N_HOME
home_mean = c.S_MINE_TOT * F(6 * (1 << 157), c.r - 1)
home_threshold = c.CAP_H // 32736
home_exponent = F(88) + F(3, 2) * home_mean - home_threshold
assert home_exponent < -200 and home_exponent == c._MINE_HOME_EXPONENT
assert c.P_A_SMALL_HI == F((1 << 245) + 7 * c.SQRT_P_UP * c.B1_FOURIER + 2, c.r - 1)
assert c.P_FS_BORROW == 0 and c.BWD_INC == c.BWD_INC_BASE
assert c.D_WRAP_CHAIN == F(6 * c.L_CHAIN, c.r - 1) and c.NODES_ACT == (2047 * c.NODES) // 2048
assert c.EPS_SLICE_HI == F(c.N_SMALL_HI + 43, c.r) and c.EPS_SLICE_LO == F(c.N_SMALL_LO - 42, c.r) and c.SLICE_SURV_HI == 1 - c.EPS_SLICE_LO
assert c.P_SAME_A_ALL < F(1, 1 << 39) and c.D_XMINE_ALL < F(1, 1 << 140) and c.P_MINE_ZERO_ALL < F(1, 1 << 140)
assert c.TFULL["cs"] < F(1, 1 << 79) and c.D_DROP < F(1, 1 << 26)
assert c.CAP_H - c.FIXED_LEAVES - (c.TFULL["Sp"] * c.cf + 1) - c.CAP_H_DEF > 0
# Independent 8-sub-interval horizontal slice + L2 + Hasse-Weil/Schmidt checks for HH_INLINE (~p[61:25],~p[23:17]):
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
assert c.PAIRM_L4_OVF < F(101, 100) * F(32, 1 << 396) and c.PAIRM_L4_OVF < c.PAIRM_L2 * c.S2_OVF_MAX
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
# Independent census of shared table banks (312-FAM 5-bank joint ZZ2_W2 + 12-FAM joint K6 decode map:
# global SQ_0 (2^65 x 64 PiB), SQ_1 (2^65 x 64 PiB), w1[51]-split SQ_2 (2^67 x 64 PiB), SQ_M0/M1/M2, BETA_0..2;
# per-pool asymmetric 5-bank Z(103,103,50)+Z2(102,102,52) x MX=60 (60x2x2^64 128-TiB Z_0/Z_1 + 60x3x2^64 64-TiB Z2_0/Z2_1/ZZ2_W2);
# per-pool 7-bank K6_32 (102x7; R=45, 2,048-B) + 5-bank K6_8 (103x2,102x3; R=47, 512-B)).
pools = 512; wk6_7 = (102, 102, 102, 102, 102, 102, 102); wk6_5 = (103, 103, 102, 102, 102)
sk6_7 = sum(1 << w for w in wk6_7); sk6_5 = sum(1 << w for w in wk6_5)
banks_k6_32_pool = sum((1 << w) >> 45 for w in wk6_7)
banks_k6_8_pool = sum((1 << w) >> 47 for w in wk6_5)
banks_z128_pool = 2 * 60 * (1 << 64)
banks_z64_pool = 3 * 60 * (1 << 64)
banks_sq0_global = 1 << 65
banks_sq1_global = 1 << 65
banks_sq2_global = 1 << 67
banks_sqm0_global = 1 << 46
banks_sqm1_global = 1 << 51
banks_sqm2_global = 1 << 66
banks_beta0_global = 1 << 40
banks_beta1_global = 1 << 39
banks_beta2_global = 1 << 39
banks_beta_global = banks_beta0_global + banks_beta1_global + banks_beta2_global
n_t_64p = pools * (banks_k6_32_pool + banks_k6_8_pool)
n_t_z128 = pools * banks_z128_pool
n_t_z64 = pools * banks_z64_pool
assert (c.N_T_64P == n_t_64p and c.N_T_Z128 == n_t_z128 and c.N_T_Z64 == n_t_z64
        and c.N_T_SQ0 == banks_sq0_global and c.N_T_SQ1 == banks_sq1_global and c.N_T_SQ2 == banks_sq2_global
        and c.N_T_SQM0 == banks_sqm0_global and c.N_T_SQM1 == banks_sqm1_global and c.N_T_SQM2 == banks_sqm2_global
        and c.N_T_BETA0 == banks_beta0_global and c.N_T_BETA1 == banks_beta1_global and c.N_T_BETA2 == banks_beta2_global
        and c.N_T == n_t_64p + n_t_z128 + n_t_z64 + banks_sq0_global + banks_sq1_global + banks_sq2_global + banks_sqm0_global + banks_sqm1_global + banks_sqm2_global + banks_beta_global)
# Independent row and bank-setup build census (exact-run-length UDIV Dirichlet builders + 4096x 2-limb tbld_fe1 + 1D-Dirichlet tbld_sq_dir/tbld_sq2_dir + linear tbld_sq_m0/m2 + tbld_beta448).
sq0_row = F(5121, 512) + F(360, 32767) + F(2 * 1 * 32768 * (131072 * 64 + 256), 1 << 50)
sq1_row = F(5121, 512) + F(360, 32767) + F(2 * 1 * 32768 * (131072 * 64 + 256), 1 << 50)
sq2_row = F(4097, 512) + F(380, 32767) + F(160, 1 << 18) + F(2 * 1 * 32768 * (131072 * 64 + 256), 1 << 50)
sq0_build_rows = sq0_row * (1 << 115)
sq0_build_banks = banks_sq0_global * ((1 << 23) + (1 << 15))
sq1_build_rows = sq1_row * (1 << 115)
sq1_build_banks = banks_sq1_global * ((1 << 23) + (1 << 15))
sq2_build_rows = sq2_row * (1 << 117)
sq2_build_banks = banks_sq2_global * ((1 << 23) + (1 << 15))
sqm0_build_rows = F(25, 8) * (1 << 98)
sqm0_build_banks = banks_sqm0_global * (64 + (1 << 15))
sqm1_build_rows = F(25, 8) * (1 << 94)
sqm1_build_banks = banks_sqm1_global * (64 + (1 << 15))
sqm2_build_rows = F(513, 128) * (1 << 116)
sqm2_build_banks = banks_sqm2_global * (8192 + (1 << 15))
beta_build_rows = F(73, 8) * ((1 << 86) + (1 << 85) + (1 << 85))
beta_build_banks = banks_beta_global * (15 + (1 << 15))
p1_39 = F(20481, 2048) + F(524, 5734) + F(819 * 5734 * 5734, 1 << 39)
p1_38 = F(20481, 2048) + F(524, 4551) + F(819 * 4551 * 4551, 1 << 38)
p1_45 = F(20481, 2048) + F(524, 22934) + F(819 * 22934 * 22934, 1 << 45)
p1_47 = F(20481, 2048) + F(524, 36406) + F(819 * 36406 * 36406, 1 << 47)
fe1_39_row = F(6193, 1024) + F(1170 * 2710 * 2710, 1 << 39)
fe1_38_row = F(6193, 1024) + F(1170 * 2710 * 2710, 1 << 38)
o2_38 = F(10433, 1024) + F(260, 2185) + F(500 * 2185 * 173 * 173, 1 << 38)
z0_row = 2 * p1_39 + fe1_39_row
z20_row = 2 * p1_38 + o2_38
zz2_row = 2 * p1_38 + fe1_38_row
z_build_rows = pools * 60 * (2 * z0_row * (1 << 103) + (2 * z20_row + zz2_row) * (1 << 102))
z_build_banks = pools * 60 * (3 * (1 << 64) * (394 + (1 << 15)) + 2 * (1 << 64) * (500 + (1 << 15)))
k6_32_build_rows = pools * (20 * p1_45) * sk6_7
k6_32_build_banks = pools * banks_k6_32_pool * (3200 + (1 << 15))
k6_8_build_rows = pools * (5 * p1_47) * sk6_5
k6_8_build_banks = pools * banks_k6_8_pool * (800 + (1 << 15))
assert sum(c.T_BUILD_ROWS.values()) == sq0_build_rows + sq1_build_rows + sq2_build_rows + sqm0_build_rows + sqm1_build_rows + sqm2_build_rows + beta_build_rows + z_build_rows + k6_32_build_rows + k6_8_build_rows
assert sum(c.T_BUILD_BANKS.values()) == sq0_build_banks + sq1_build_banks + sq2_build_banks + sqm0_build_banks + sqm1_build_banks + sqm2_build_banks + beta_build_banks + z_build_banks + k6_32_build_banks + k6_8_build_banks
assert c.E_Z_CARRY == 0 and c.Y_TRANSPORT == 0
priv_gen = 0
assert c.XTBLD_PRIV == priv_gen
t_node = ((5 << 20) // 32) * 2 * 256 + ((1 << 22) + (1 << 21)) + 60 * (1 << 17) + 248 * 256 + 4096
t_sq_barrier = 7 * (40 * (c.N_T_SQ0 + c.N_T_SQ1 + c.N_T_SQ2 + c.N_T_SQM0 + c.N_T_SQM1 + c.N_T_SQM2 + c.N_T_BETA + c.NODES + 1) + 2 * (c.N_T_SQ0 + c.N_T_SQ1 + c.N_T_SQ2 + c.N_T_SQM0 + c.N_T_SQM1 + c.N_T_SQM2 + c.N_T_BETA + c.NODES + 1) * 256)
t_barrier = 7 * (40 * (c.N_T + c.NODES + 1) + 2 * (c.N_T + c.NODES + 1) * 256)
assert c.T_NODE == t_node and c.T_SQ_BARRIER == t_sq_barrier and c.T_BUILD_BARRIER == t_barrier
assert c.ROWS[7] == c.NODES * priv_gen + c.T_BUILD_ALL + c.E_Z_CARRY + c.N_T * t_node + t_sq_barrier + t_barrier + c.NODES * 16
tablecheck = dict(tbld_fwd_formula="3200 + 20*(20481/2048+524/22934+819*22934^2/2^45)*n", tbld_16_formula="180 + 320*n",
                  tbld_4_formula="800 + 5*(20481/2048+524/36406+819*36406^2/2^47)*n",
                  tbld_fe1_formula="74 + (6193/1024+1170*2710^2/2^R)*n (R=39 for Z_0/Z_1, R=38 for ZZ2_W2)", tbld_o2_fe1_ub="180 + (10433/1024+260/2185+500*2185*173^2/2^38)*n",
                  tbld_sq_dir_ub="SQ0/1:5121/512+360/32767+vhead, SQ2:4097/512+380/32767+160/2^18+vhead, SQM0/1:25/8, SQM2:513/128+8192", tbld_beta448_exact="15 + (73/8)*n",
                  e_z_carry=0, y_transport=0, dirichlet_search_bound=str(c.DIRICHLET_SEARCH_BOUND),
                  n_t_64p=str(n_t_64p), n_t_z128=str(n_t_z128), n_t_z64=str(n_t_z64), banks_total=str(c.N_T),
                  private_per_generator=str(priv_gen),
                  scope='Independent 312-FAM asymmetric 5-bank Z(103,103,50)+Z2(102,102,52) + 12-FAM joint K6_32/K6_8 2-limb Dirichlet-stride table-population and exact builder arithmetic.')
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
                  + n_t_z128 * tz128 + n_t_z64 * tz64 + n_t_64p * t64p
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
assert c.W_DET_MAX > 9 * c.G_GROUPS * c.BARRIER + sum(c.WGL[g] + c.WGR[g] + c.WGG_FIX[g] + c.EXCH_ROW for g in range(c.G_GROUPS))
assert c.K_MINE_FILT == 11 and c.KEYBITS == 87 and c.NBATCH_MINE == 385019264 * 256 and c.OVF_CHAIN_VISIT == 6 and c.OVF_CHAIN_VISIT_DANGER == 6 and c.OVF_P0_CHAIN_VISIT == 7 and c.OVF_P0_LS1 == 8
assert c.OVF_SCAN_REC == F(12577, 1792) and c.OVF_SCAN_GRP == 178 and c.YR_WORDS_NEW == 1166 and c.YR_BLK == 51291 and c.YR_BLK_MINE == 14475 and c.INV == 13136
assert c.INV_MAX == 14210 and c.YR_FIX_MAX == 14220 and c.YR_BLK_MAX == 56722 and c.YR_BLK_MINE_MAX == 17779
assert c.INV_MAX >= 14208 and c.YR_FIX_MAX >= 14214 and c.YR_BLK_MAX >= 10 + 2047 + 54665 and c.YR_BLK_MINE_MAX >= 10 + 2047 + 15722
assert c.INV_FAST <= c.INV <= c.INV_MAX and c.YR_FIX_FAST < c.YR_FIX <= c.YR_FIX_MAX and c.YR_BLK_FAST < c.YR_BLK <= c.YR_BLK_MAX and c.YR_BLK_MINE_FAST < c.YR_BLK_MINE <= c.YR_BLK_MINE_MAX
assert c.H_HIT_DELTA_CROSS == F(6479, 1080) and c.H_HIT_DELTA == 7 and c.BWD_BASE_2Y == 78849 and c.BWD_BASE_1Y == 39426 and c.W_Z == (103, 103, 50) and c.W_Z2 == (102, 102, 52) and c.FIX_EXTRA["SHX"] == 18
assert c.D_2D_STAR == (abs(F((c.p - 1)**2 * (c.r - 3), 9 * c.p * c.p) - F(c.r - 1, 9)) + 2 + 36 * (c.B1_FOURIER**4) * (6 * c.SQRT_P_UP + 1)) / (c.r - 1)
assert c.D_4D_STAR == (abs(F((c.p - 1)**4 * (c.r - 5), 81 * c.p**4) - F(c.r - 1, 81)) + 4 + ((6 * c.B1_FOURIER**2)**4) * (12 * c.SQRT_P_UP + 1)) / (c.r - 1)
assert c.D_5D_STAR == (abs(F((c.p - 1)**5 * (c.r - 6), 243 * c.p**5) - F(c.r - 1, 243)) + 5 + ((6 * c.B1_FOURIER**2)**5) * (15 * c.SQRT_P_UP + 1)) / (c.r - 1)
assert c.PJ_MEAN == F(4, 3) + c.JPATH * (2 * c.D_WJ + F(1, c.r - 1))
assert c.P_TKT_TAIL.denominator <= (1 << 256) and c.POIS_LT_K.denominator <= (1 << 256)
def _wpc_ind(a_, b_):
    pa, ua, qma, qka = a_; pb, ub, qmb, qkb = b_
    return min(pa * (qmb + qkb), pb * (qma + qka), min(pa * qmb, pb * qma) + min(pa * qkb, ub * qma) + min(ua * qmb, pb * qka) + min(ua * qkb, ub * qka))
def _wpd_ind(a_):
    pa, ua, qma, qka = a_
    return min(pa * (qma + qka), pa * qma + ua * (qma + qka))
def _wpq_ind(s1_, s2_, same_=False):
    return sum(_wpd_ind(a_) if (same_ and i_ == j_) else _wpc_ind(a_, b_) for i_, a_ in enumerate(s1_) for j_, b_ in enumerate(s2_))
_wlt_sym_ind = (F(1, 4) * _wpq_ind(c._WLT_STRATA_E, c._WLT_STRATA_E, True)
                + F(1, 4) * _wpq_ind(c._WLT_STRATA_O, c._WLT_STRATA_O, True)
                + F(1, 2) * _wpq_ind(c._WLT_STRATA_E, c._WLT_STRATA_O, False))
assert c.WLT_SYM_4Q == _wlt_sym_ind and c.WLT_PAIR_COEF == 2 * c.D_WLT + _wlt_sym_ind
assert len(c.WLT) == 9 and not hasattr(c, "_WLT_P_2UP") and c._OVF_CORRUPT == 2 * 3 * 256 * c.M_G * c.L_CHAIN * c.LEAVES * c.MX and c._OVF4_CORRUPT == 2 * 4 * 256 * c.M_G * c.L_CHAIN * c.LEAVES * c.MX
assert c.FIX_BATCH == 220 * c.CH and c.ZERO_INIT == (1 << 88) * (((1 << 22) + (1 << 18)) * c.ZERO_PASS + 6)
assert c.N_SLICE_HI == (1 << 212) + 7 * c.SQRT_P_UP * c.B1_FOURIER + 2 and c.SLICE_FAC == F(c.N_SLICE_HI * (1 << 44), c.r - 1)
assert c.TFULL["d_p2"] >= c.LA * c.SG_FULL * c.D_WLT * c.cf / c.CAP_H_DEF
assert c.TFULL["d_rq"] >= 2 * c.KB_172 * c.LEAVES * c.Q1GD * c.Q2 * c.SLICE_FAC * (c.RHO * c.SG_FULL * c.WLT_PAIR_COEF + c.DWS) / (c.REQ_CAP - 2 * c.L_CHAIN - 200000)
assert c.ROWS[23] == (c.NBAR_ALLOW + 5 - 9 * c.G_GROUPS + 9 * F(sum(c.PHIN), 1 << 256)) * c.BARRIER
for q in qq:
    nb = (q + (1 << 26) - 1) // (1 << 26)
    anchored_bound = 4 * q + 3 * nb * (64 + 62 + 128) + 63
    charged = 3 * 4096 * nb + 8 * q + 4096
    assert charged >= anchored_bound
    assert c.bank_control(q) == (1 << 53) * c.N_SUB * charged + 256
assert c.COLD_SCHEDULE == 120001 * 46 * 16 * 65536 and c.COLD_SCHEDULE < 1 << 43
assert c.COLD_EXPLICIT_BOUND <= c.COLD_PROTOCOL_ALLOWANCE
assert c.PROGRAM_BYTES == 5 << 20
controls = {'single_bank_capacity_fails': max(qq) > (1 << 26),
            'score_one_grid_step_low_fails': loglo > c.CLAIM - F(1, 10**15),
            'gate_one_unit_low_fails': F(c.K_GATE - 1, 1 << 128) * c.LO_RUN < F(39, 100),
            'omit_B_changes_memory': peak_without_B < c.PEAK_BYTES and peak_without_B != c.PEAK_BYTES}
assert all(controls.values())
for f, expect_str in [(F(-123451, 10000), '-12.3451'), (F(-123451, 10000) + F(1, 10**6), '-12.3450')]:
    assert c.dec_up(f, 4) == expect_str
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
assert c.D_PAIR_INVERSE == F(730 * (c.C0 + 1) * c.CH, c.r - 1)
assert c.D_PAIR_INVERSE_CHAIN == F(730 * (c.C0 + 1) * c.L_CHAIN, c.r - 1)
assert c.PAIR_INVERSE_ALL == c.NODES * c.Q1GD * c.D_PAIR_INVERSE_CHAIN
assert c.CHK * c.D_PAIR_INVERSE >= c.D_PAIR_INVERSE_CHAIN
# Independent exact checks for the combined pure-certificate tighteners.
def _cd64(n_, k_): return (c.p + (1 << k_) - 1) // (1 << k_)
_gen_mul_env = 35840 + 64 * (6144 + 512 + 2560 + 64) + 2560 + 30000 + 4096 + 8192
assert _gen_mul_env == 674608 == c.GEN_MUL
assert c.CHAIN_SET == 2 * c.GEN_MUL + 17 * c.CHAIN_ADD
assert c.GEN_MINE_Y == c.YR_MINE * ((c.NBATCH_MINE // c.YB) * c.YR_FIX + c.NBATCH_MINE * c.YR_BLK_MINE) + c.NBATCH_MINE * (c.CHAIN_SET + c.GEN_MUL + 3 * c.COIN_SCALAR + 96)
_wlt_terms = [(6, 2**66, 2), (6, 2**63 + 2, 2), (24, 9, 1), (12, 2**66, 2), (12, 5, 1), (12, 5, 1), (12, 5, 1), (12, 5, 1), (12, 3, 1)]
assert c.WLT == _wlt_terms
_wlt_exact = sum(F(f * ((w - 1) * c.C0 * _cd64(c.p, 64 * l) + c.C0), c.r - 1) for f, w, l in _wlt_terms)
_sqm2_exact = F(6 * ((1 << 26) - 1) * (1 << 26) * (1 << 140), c.r - 1)
_sqfold_exact = F(12 * (3 * c.C0 * _cd64(c.p, 64) + c.C0), c.r - 1)
assert c.SQ_M2_ADD_BAD == _sqm2_exact and c.SQ_FOLD_BAD == _sqfold_exact
assert c.D_WLT == _wlt_exact + _sqm2_exact + _sqfold_exact
assert all(c._wlt_p(f, w, l) == F(f * ((w - 1) * c.C0 * _cd64(c.p, 64 * l) + c.C0), c.r - 1) for f, w, l in _wlt_terms)
_nshx_exact = (c.C0 - 1) * ((1 << 64) - 1) // 2
_ntrig_exact = (c.C0 - 1) * ((1 << 64) - 1) * (1 << 127)
_fold_t = (2**66 - 5) * c.C0
_fix_fold_t = ((2**66 - 5) * 2**128 + 1) * c.C0
_fix_lk7_t = (13 * 2**192 + 1) * c.C0
assert c.N_SHX == _nshx_exact and c.N_TRIG_SHX == _ntrig_exact == (1 << 128) * _nshx_exact
assert 2730 == 30 * 1 + 30 * 36 + 30 * 36 + 90 * 6 and 380 == 10 * 1 + 10 * 1 + 10 * 36
assert c.SITES == [(c.L_CHAIN, _nshx_exact, 2730), (c.L_CHAIN, _fold_t, 380)]
assert c.D_SITES == F(c.L_CHAIN * (2730 * _nshx_exact + 380 * _fold_t), c.r - 1)
assert c.FIXUPS == [("BLK", 10 * c.L_CHAIN, _fix_lk7_t, 36), ("SHX", c.L_CHAIN, _ntrig_exact, 2730), ("FDX", c.L_CHAIN, _fix_fold_t, 380)]
_fix_sum = sum(F(n * bad * mult, c.r - 1) for _, n, bad, mult in c.FIXUPS)
assert c.E_FIX == _fix_sum + c.CHK * c.D_BATCH * c.FIX_BATCH + 2 * c.Q2 * c.D_WLT
_dbatch_exact = F(c.CH, c.L_CHAIN) * (c.D_SITES + c.Q2 * F(6 * (c.C0 + 1), c.r - 1) + c.D_PAIR_INVERSE_CHAIN + c.D_WRAP_CHAIN) + 256 * c.CH * c.D_YGEN + c.D_WRAP_CHAIN
assert c.D_BATCH == _dbatch_exact
_deff_exact = F(c.CH, c.L_CHAIN) * (c.D_SITES + c.Q2 * F(6 * (c.C0 + 1), c.r - 1) + c.D_PAIR_INVERSE_CHAIN) + 256 * c.CH * c.D_YGEN
assert _deff_exact < c.D_BATCH
tighteningcheck = dict(gen_mul=c.GEN_MUL, chain_set=c.CHAIN_SET, gen_mine_y=str(c.GEN_MINE_Y), n_shx=str(c.N_SHX), n_trig_shx=str(c.N_TRIG_SHX), d_sites_log2=round(float(c.D_SITES), 0) if False else str(c.D_SITES), fixups_sites_weight=(2730, 380), d_wlt=str(c.D_WLT))
paircheck = dict(cases=cases, max_fiber=largest, invalid_six_fiber_control=over6,
                 chain_budget=str(c.D_PAIR_INVERSE_CHAIN), nominal_chunk_budget=str(c.D_PAIR_INVERSE),
                 global_budget=str(c.PAIR_INVERSE_ALL), explicit_batch_addition=True,
                 scope='Independent finite fiber and exact-price check; finite fields do not prove production success.')
summary = c.summary()
print(json.dumps(dict(all_checks_pass=True, source_sha256=hashlib.sha256(pathlib.Path(c.__file__).read_bytes()).hexdigest(),
                      independent_schedule_boundaries=len(c.MQ1), independent_log_interval_bits=320,
                      independent_table_checks=tablecheck, independent_pair_inverse_checks=paircheck, independent_tightening_checks=tighteningcheck,
                      controls=controls, certificate=summary), indent=2))
