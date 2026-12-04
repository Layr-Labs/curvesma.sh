"""Independent definition checks; no production-scale execution."""
import json, pathlib, hashlib, sys
HERE = next(p for p in (pathlib.Path(__file__).resolve().parent, pathlib.Path("/snapshot/files"), pathlib.Path.cwd()) if (p / "certificate.py").is_file())
sys.path.insert(0, str(HERE))
from fractions import Fraction as F
import certificate as c
assert not c.FAILED, c.FAILED
# Definition-bound schedule inequalities, independent of float seed/root loops.
D = 45000**56; T = (256 * 15500000000)**32
for i, m in enumerate(c.MQ1):
    target = T * i**56
    assert m**32 * D <= target < (m + 1)**32 * D
qq = [b - a for a, b in zip(c.MQ1, c.MQ1[1:])]
assert qq == c.Q1G and len(qq) == 45000 and sum(qq) == 256 * 15500000000
assert max(qq) < 1024 * (1 << 26) and min(qq) > (1 << 14)
assert c.BANK_SLOTS == 1 << 26 and c.N_BANK == (1 << 48) * 1024
assert all((q + (1 << 26) - 1) // (1 << 26) <= 1024 for q in qq)
# Independent check of 81-pair (t1,i1,t2,i2) averaged D_LAB_SYM and single-leaf domination:
_wh81 = [max(c.ERRH9[t1][i1][1], c.ERRH9[t2][i2][1]) - min(c.ERRH9[t1][i1][0], c.ERRH9[t2][i2][0])
         for t1 in range(3) for i1 in range(3) for t2 in range(3) for i2 in range(3)]
_wl81 = [max(c.ERRL9[t1][i1][1], c.ERRL9[t2][i2][1]) - min(c.ERRL9[t1][i1][0], c.ERRL9[t2][i2][0])
         for t1 in range(3) for i1 in range(3) for t2 in range(3) for i2 in range(3)]
assert _wh81 == c.WH81 and _wl81 == c.WL81 and all(d <= c.D_LAB_SYM for d in c.D_LAB_SINGLE)
assert c.LAM_UNFILT == c.S_MINE_TOT * c.S_MINE_TOT * c.P_BUCKET_MAX
assert c._K_CORR == 256 and c._K_DEF == (1 << 26) and c._K_CLN == 64 and c._OVF_CRES < c._OVF_CND
assert c._OVF_R_EXTRA < F(1, 1 << 13)
# Direct-home proof anchors and signed cap gaps independently recomputed.
assert c.N_REL == 0 and c.N_HOME == (1 << 88) and c.ALLN == c.NODES + c.N_HOME
home_mean = c.S_MINE_TOT * F(6 * (1 << 162), c.r - 1)
home_threshold = c.CAP_H // 32736
home_exponent = F(88) + F(3, 2) * home_mean - home_threshold
assert home_exponent < -200 and home_exponent == c._MINE_HOME_EXPONENT
assert c.P_A_SMALL_HI == F((1 << 250) + 7 * c.SQRT_P_UP * c.B1_FOURIER + 2, c.r - 1)
assert c.BWD_INC == c.BWD_INC_MAX - 2 + (2 * c.D_WLT + F(36 * c.C0, c.r - 1)) + c.P_A_SMALL_HI
assert c.P_SAME_A_ALL < F(1, 1 << 39) and c.D_XMINE_ALL < F(1, 1 << 140) and c.P_MINE_ZERO_ALL < F(1, 1 << 140)
assert c.TFULL["cs"] < F(1, 1 << 79) and c.D_DROP < F(1, 1 << 26)
assert c.CAP_H - c.FIXED_LEAVES - (c.TFULL["Sp"] * c.cf + 1) - c.CAP_H // 4 > 0
# Independent 4-strip horizontal slice + L2 + Hasse-Weil/Schmidt checks for HH_INLINE (~p[61:19]):
def _h_ind(x):
    if x <= F(1, 3): return x
    if x <= F(1, 2): return (1 - x) / 2
    if x <= F(2, 3): return (3 * x - 1) / 2
    return F(1, 2)
def _h4_ind(t): return sum(_h_ind(t + F(k, 4)) for k in range(4))
assert max(_h4_ind(t) for t in (F(0), F(1, 12), F(1, 6), F(1, 4))) == F(3, 2)
_pts4 = (F(0), F(1, 12), F(1, 6), F(1, 4))
assert F(9, 4) * sum((_h4_ind(a)**2 + _h4_ind(a) * _h4_ind(b) + _h4_ind(b)**2) * (b - a) / 3 for a, b in zip(_pts4, _pts4[1:])) == F(1037, 1024) == c.F4_L2
assert c.KB_C131 <= F(376, 1000) * c.KB_BUCKET and c.PAIRM_L2 < F(102, 100) * F(1, 1 << 131)
assert pow((-7) % c.p, (c.p - 1) // 3, c.p) != 1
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
# Sanity check against a fixed historical reference constant (not part of the self-contained Claim):
assert c.CLAIM < F(122897053444563165, 10**15) - F(10, 1000)
# Gate is minimal for the stated success lower bound.
assert c.P_GATE * c.LO_RUN >= F(39, 100)
assert F(c.K_GATE - 1, 1 << 128) * c.LO_RUN < F(39, 100)
assert c.E_TOTAL == 256 + F(c.K_GATE, 1 << 128) * sum(c.ROWS)
assert len(c.ROWS) == 27 and all(row >= 0 for row in c.ROWS)
# Independent Eisenstein 3-window class population and measured n=1,2,3 census (classes B and C).
table_counts = {'B': [5013, 5758, 6503], 'C': [5013, 5758, 6503]}
assert set(c.EIS) == {'B', 'C'}
for cl, counts in table_counts.items():
    assert [c.tbldk_count(n, cl) for n in (1, 2, 3)] == counts
    assert all(4268 + n * (486 + 6 * c.EISR3[cl]) < count for n, count in enumerate(counts, 1))
# Independent census of shared table banks (169-FAM decode map, global BT (96,96,64) at FAM=118,119,168,
# global SQ_0 (2^64 x 32 PiB), SQ_1 (2^64 x 32 PiB) & SQ_2 (2^64 x 64 PiB), per-pool P1 (96,96,64) w/ 48x2^64 64-B W2 (FAM 120..167),
# E/G/F (R=45, 2048-B), FWD/A2/A3 (R=46, 1024-B), A4/A5 (R=48, 256-B)).
pools = 1 << 15; w3 = (86, 85, 85); wf = (89, 89)
s3 = sum(1 << w for w in w3); sf = sum(1 << w for w in wf)
banks_eg_pool = 2 * sum((1 << w) >> 45 for w in w3)
banks_f_pool = sum((1 << w) >> 45 for w in wf)
banks_fwd_pool = sum((1 << w) >> 46 for w in wf)
banks_a23_pool = 2 * sum((1 << w) >> 46 for w in w3)
banks_a45_pool = 2 * sum((1 << w) >> 48 for w in w3)
banks_p1_w2_pool = 48 * (1 << 64)
banks_p1_w0_pool = 48 * (1 << 64)
banks_p1_w1_pool = 48 * (1 << 64)
banks_bt01_global = 2 * (1 << 64)
banks_bt2_global = 1 << 64
banks_bt_global = banks_bt01_global + banks_bt2_global
banks_sq0_global = 1 << 64
banks_sq1_global = 1 << 64
banks_sq2_global = 1 << 64
n_t_64p = pools * (banks_eg_pool + banks_f_pool + banks_fwd_pool + banks_a23_pool + banks_a45_pool)
n_t_large = banks_bt_global + n_t_64p
n_t_w0 = pools * banks_p1_w0_pool
n_t_w1 = pools * banks_p1_w1_pool
n_t_w2 = pools * banks_p1_w2_pool
assert (c.N_T_BT == banks_bt_global and c.N_T_64P == n_t_64p and c.N_T_LARGE == n_t_large
        and c.N_T_W0 == n_t_w0 and c.N_T_W1 == n_t_w1 and c.N_T_W2 == n_t_w2
        and c.N_T_SQ0 == banks_sq0_global and c.N_T_SQ1 == banks_sq1_global and c.N_T_SQ2 == banks_sq2_global
        and c.N_T == n_t_large + n_t_w0 + n_t_w1 + n_t_w2 + banks_sq0_global + banks_sq1_global + banks_sq2_global)
# Independent row and bank-setup build census.
bt_build_rows = 40 * (2 * (1 << 96) + (1 << 64))
bt_build_banks = 3 * (1 << 64) * (10 + (1 << 15))
sq0_build_rows = F(57, 4) * (1 << 113)
sq0_build_banks = banks_sq0_global * (36 + (1 << 15))
sq1_build_rows = F(57, 4) * (1 << 113)
sq1_build_banks = banks_sq1_global * (36 + (1 << 15))
sq2_build_rows = F(57, 4) * (1 << 114)
sq2_build_banks = banks_sq2_global * (36 + (1 << 15))
p1_build_rows = pools * 48 * (F(7247, 512) * ((1 << 96) + (1 << 96)) + 40 * (1 << 64))
p1_build_banks = pools * 48 * (2 * (1 << 64) * (24 + (1 << 15)) + (1 << 64) * (26 + (1 << 15)))
eg_build_rows = pools * 2 * (8 * 745) * s3
eg_build_banks = pools * banks_eg_pool * (8 * 4268 + (1 << 15))
f_build_rows = pools * (8 * 745) * sf
f_build_banks = pools * banks_f_pool * (8 * 4268 + (1 << 15))
fwd_build_rows = pools * 640 * sf
fwd_build_banks = pools * banks_fwd_pool * (92 + (1 << 15))
a23_build_rows = pools * 2 * 640 * s3
a23_build_banks = pools * banks_a23_pool * (92 + (1 << 15))
a45_build_rows = pools * 2 * 160 * s3
a45_build_banks = pools * banks_a45_pool * (26 + (1 << 15))
assert sum(c.T_BUILD_ROWS.values()) == bt_build_rows + sq0_build_rows + sq1_build_rows + sq2_build_rows + p1_build_rows + eg_build_rows + f_build_rows + fwd_build_rows + a23_build_rows + a45_build_rows
assert sum(c.T_BUILD_BANKS.values()) == bt_build_banks + sq0_build_banks + sq1_build_banks + sq2_build_banks + p1_build_banks + eg_build_banks + f_build_banks + fwd_build_banks + a23_build_banks + a45_build_banks
assert c.BT2_PRIV_BUILD == 0
priv_gen = 8 * (4268 + (1 << 45) * (487 + 6 * 43)) + (92 + 640 * (1 << 45))
assert c.XTBLD_PRIV == priv_gen
t_node = ((1 << 20) // 32) * 2 * 256 + ((1 << 22) + (1 << 21)) + 48 * (1 << 17) + 196 * 256 + 4096
t_barrier = 7 * (40 * (c.N_T + c.NODES + 1) + 2 * (c.N_T + c.NODES + 1) * 256)
assert c.T_NODE == t_node and c.T_BUILD_BARRIER == t_barrier
assert c.ROWS[7] == c.NODES * priv_gen + c.T_BUILD_OTHER + c.E_P1_CARRY + c.N_T * t_node + c.T_BUILD_BARRIER + c.NODES * 16
assert c.ROWS[8] == bt_build_rows + bt_build_banks == c.T_BUILD_BT
tablecheck = dict(fixed_intercept=4268, row_base=487, measured_counts=table_counts,
                  n_t_large=str(n_t_large), n_t_64p=str(n_t_64p), n_t_bt2=str(banks_bt2_global), n_t_w0=str(n_t_w0), n_t_w1=str(n_t_w1), n_t_w2=str(n_t_w2), banks_total=str(c.N_T),
                  private_per_generator=str(priv_gen), old_486_price_rejected=True,
                  scope='Independent table-population arithmetic and comparison with measured finite assembly counts.')
# Independent byte census: disjoint populated intervals, plus shared code/stack reserve.
bank = (1 << 63) + (1 << 31) + 3 * (1 << 24) + (1 << 20) + (2 << 20)
assert bank == c.B_BYTES
tbank = (1 << 38) + (1 << 24) + (2 << 20) + (1 << 20) + (2 << 20)
tbt2 = 64 + (1 << 24) + (2 << 20) + (1 << 20) + (2 << 20)
t64p = (1 << 56) + (1 << 24) + (2 << 20) + (1 << 20) + (2 << 20)
tsq0 = (1 << 55) + (1 << 24) + (2 << 20) + (1 << 20) + (2 << 20)
tsq1 = (1 << 55) + (1 << 24) + (2 << 20) + (1 << 20) + (2 << 20)
tsq2 = (1 << 56) + (1 << 24) + (2 << 20) + (1 << 20) + (2 << 20)
tw0 = (1 << 38) + (1 << 24) + (2 << 20) + (1 << 20) + (2 << 20)
tw1 = (1 << 38) + (1 << 24) + (2 << 20) + (1 << 20) + (2 << 20)
tw2 = 64 + (1 << 24) + (2 << 20) + (1 << 20) + (2 << 20)
assert tbank == c.T_BYTES == sum(b - a for _, a, b in c.T_MEM_REGIONS) + (3 << 20)
assert tbt2 == c.T_W2_BYTES and t64p == c.T_64P_BYTES and tw0 == c.T_W0_BYTES and tw1 == c.T_W1_BYTES and tw2 == c.T_W2_BYTES and tsq0 == c.T_SQ0_BYTES and tsq1 == c.T_SQ1_BYTES and tsq2 == c.T_SQ2_BYTES
assert c.PEAK_BYTES == (c.NODES + 1) * c.G_BYTES + (1 << 88) * c.H_BYTES + (1 << 58) * bank + banks_bt01_global * tbank + banks_bt2_global * tbt2 + n_t_64p * t64p + n_t_w0 * tw0 + n_t_w1 * tw1 + n_t_w2 * tw2 + banks_sq0_global * tsq0 + banks_sq1_global * tsq1 + banks_sq2_global * tsq2 + c.FABRIC_BYTES
assert c.FABRIC_BYTES == (c.ALLN + (1 << 58) + c.N_T + 1) * (4 * 65536 + (1 << 20))
assert c.PEAK_BYTES < (1 << 142)
A = 0xd100000000000000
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
assert not any(nm == "BT2_38_PRIV" for nm, _, _ in c.G_MEM_REGIONS)
assert ("HH_INLINE", 0x7000_0000_0000_0000, 0x7000_0000_0000_0000 + (1 << 43) * 32) in c.H_MEM_REGIONS
assert ("H_OVF_CUR", 0x7200_0000_0000_0000, 0x7200_0000_0000_0000 + 4096) in c.H_MEM_REGIONS
assert ("R2_OVERFLOW", 0x7ff8_0000_0000_0000, 0x7ff8_0000_0000_0000 + c.CAP_H * 32) in c.H_MEM_REGIONS
assert 0x7ff8_0000_0000_0000 + c.CAP_H * 32 == 0x8000_0000_0000_0000
assert ("HH_OVF", 0x4200_0000_0000_0000, 0x4200_0000_0000_0000 + (1 << 41) * 8) in c.H_MEM_REGIONS
assert any(lo <= expect["H"] + 4 * 65536 + 24576 and expect["H"] + 5 * 65536 <= hi for _, lo, hi in c.H_MEM_REGIONS)
for role, base in c.PROGRAM_BASES.items():
    assert any(lo <= base and base + (1 << 20) <= hi for _, lo, hi in c.ROLE_MAPS[role])
assert c.G_BYTES == sum(b - a for _, a, b in c.G_MEM_REGIONS) + (3 << 20)
assert c.H_BYTES == sum(b - a for _, a, b in c.H_MEM_REGIONS) + (3 << 20)
# Broken old maps fail containment, not just a region-name comparison.
for role, base, removed in [("H", expect["H"], "H_GENERIC"), ("H", 0x7000_0000_0000_0000, "HH_INLINE"), ("G", 84 << 40, "CN")]:
    old = [v for v in c.ROLE_MAPS[role] if v[0] != removed]
    assert not any(lo <= base and base + 64 <= hi for _, lo, hi in old)
for m in (c.G_MEM_REGIONS, c.H_MEM_REGIONS, c.B_MEM_REGIONS, c.T_SQ0_MEM_REGIONS, c.T_SQ1_MEM_REGIONS, c.T_SQ2_MEM_REGIONS) + tuple(c.T_BANK_REGIONS(f) for f in c._ALL_T_FAMS):
    rows = sorted(m, key=lambda v: v[1]); assert all(0 <= a < b <= 1 << 64 for _, a, b in rows)
    assert all(b <= d for (_, a, b), (_, d, e) in zip(rows, rows[1:]))
assert ("T", "builder_stack", 0x800000, 0x810000) in c.SERVICE_SPANS
assert ("G", "builder_stack", G + 0x7c00000, G + 0x7c10000) in c.SERVICE_SPANS
for q in qq:
    nb = (q + (1 << 26) - 1) // (1 << 26)
    anchored_bound = 4 * q + 3 * nb * (64 + 62 + 128) + 63
    charged = 3 * 4096 * nb + 8 * q + 4096
    assert charged >= anchored_bound
    assert c.bank_control(q) == (1 << 48) * charged + 256
assert c.COLD_SCHEDULE == 45001 * 46 * 16 * 65536 and c.COLD_SCHEDULE < 1 << 42
assert c.COLD_EXPLICIT_BOUND <= c.COLD_PROTOCOL_ALLOWANCE
assert c.PROGRAM_BYTES == 1 << 20
controls = {'old_bank_capacity_fails': max(qq) > 2 * (1 << 26),
            'score_one_grid_step_low_fails': loglo > c.CLAIM - F(1, 10**15),
            'gate_one_unit_low_fails': F(c.K_GATE - 1, 1 << 128) * c.LO_RUN < F(39, 100),
            'omit_B_changes_memory': c.PEAK_BYTES - (1 << 58) * bank != c.PEAK_BYTES}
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
assert c.D_PAIR_INVERSE == F(584 * (c.C0 + 1) * c.CH, c.r - 1)
assert c.D_PAIR_INVERSE_CHAIN == F(584 * (c.C0 + 1) * c.L_CHAIN, c.r - 1)
assert c.PAIR_INVERSE_ALL == c.NODES * c.Q1GD * c.CHK * c.D_PAIR_INVERSE
assert c.PAIR_INVERSE_ALL >= c.NODES * c.Q1GD * c.D_PAIR_INVERSE_CHAIN
paircheck = dict(cases=cases, max_fiber=largest, invalid_six_fiber_control=over6,
                 chain_budget=str(c.D_PAIR_INVERSE_CHAIN), nominal_chunk_budget=str(c.D_PAIR_INVERSE),
                 global_budget=str(c.PAIR_INVERSE_ALL), explicit_batch_addition=True,
                 scope='Independent finite fiber and exact-price check; finite fields do not prove production success.')
summary = c.summary()
print(json.dumps(dict(all_checks_pass=True, source_sha256=hashlib.sha256(pathlib.Path(c.__file__).read_bytes()).hexdigest(),
                      independent_schedule_boundaries=len(c.MQ1), independent_log_interval_bits=320,
                      definition_checks=['exact_schedule', 'atanh_log_interval', 'minimal_gate', '27_row_sum', 'B_map_and_peak', 'bank_control_envelope', 'cold_schedule', 'request_cursor_monitor_backing', 'ancillary_probability_anchors', 'signed_cap_gaps', 'all_role_generic_and_program_backing', 'direct_home_maps_and_four_strip_c131'],
                      controls=controls, paircheck=paircheck, tablecheck=tablecheck, summary=summary)))
