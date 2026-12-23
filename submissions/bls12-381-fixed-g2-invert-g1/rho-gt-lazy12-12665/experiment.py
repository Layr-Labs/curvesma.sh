"""bls12-381-fixed-g2-invert-g1: BLS12-381 pure-multiplicative (|E|=1) G_T DP Pollard-rho v7 (FULL LAZY F_{p^12}, 12 REDCs!).
Replaces 54 eager / 36 per-F_{p^2} Montgomery REDCs with ONLY 12 REDCs per F_{p^12} multiplication:
  - Every one of the 18 F_{p^2} multiplications computes 3 unreduced 6x6 -> 12-limb products
    (t0 = a0*b0, t1 = a1*b1, t2 = (a0+a1)*(b0+b1)) and returns unreduced 12-limb double-width
    values in [0, P^2) x [0, 2*P^2).
  - All F_{p^6} and F_{p^12} Karatsuba additions, subtractions, and xi = 1 + u twists run in
    12-limb double-width arithmetic with exact non-negative P^2 shifts (max value <= 33*P^2 < 2^767).
  - Two constant-time conditional subtractions (16*P^2, 8*P^2) map every coordinate strictly into
    [0, 9*P^2) < P * 2^384 (since P * 2^384 / P^2 = 9.8446), then redc768_counted runs ONLY 12 TIMES
    (once per final F_{p^12} coordinate) to return canonical [0, P)^12!
  - Preserves the exact live mixed-representation Montgomery invariant: canonical walk state A
    in [0, P)^12, pre-encoded Montgomery multiplier table M_j * R_MONT mod P.
  - All-inclusive counting: every load, store, zero-init, frame/call, loop control, shift,
    conditional subtract, and margin instruction is charged.
"""
import json
import math
import random
import sys
from fractions import Fraction

P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
N_LIMBS = 6
D_LIMBS = 2 * N_LIMBS  # 12
TRACK = "bls12-381-fixed-g2-invert-g1"
PROBLEM = "e(P, Q) = z for fixed G_2 point Q via g = e(P_0, Q)"
OUTPUT_MAP = "P = x * P_0"
C = 20000.0
TABLE_SIZE = 1 << 20
DP_BITS = 88
DP_RECORD_BYTES = 768
DP_CAP_ENTRIES = 1 << 54
TAU_CAP = 6.0
CLAIMED_BOUND = 126.65

MASK64 = (1 << 64) - 1
R_MONT = 1 << (64 * N_LIMBS)
R_MONT_INV = pow(R_MONT, -1, P)
P_INV_NEG = (-pow(P, -1, 1 << 64)) & MASK64
P_LIMBS = [(P >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
P_SQ = P * P
P_SQ_LIMBS = [(P_SQ >> (64 * i)) & MASK64 for i in range(D_LIMBS)]


def _to_dlimbs(val: int) -> list[int]:
    assert 0 <= val < (1 << (64 * D_LIMBS)), f"val out of 12-limb range: {val.bit_length()} bits"
    return [(val >> (64 * i)) & MASK64 for i in range(D_LIMBS)]


def _from_dlimbs(x: list[int]) -> int:
    return sum(x[k] << (64 * k) for k in range(D_LIMBS))


def to_mont(b: int) -> int:
    return (b * R_MONT) % P


def _add_n(x: list[int], y: list[int]) -> tuple[list[int], int]:
    out = [0] * len(x)
    c = 0
    for i in range(len(x)):
        s = x[i] + y[i] + c
        out[i] = s & MASK64
        c = s >> 64
    return out, c


def _sub_n(x: list[int], y: list[int]) -> tuple[list[int], int]:
    out = [0] * len(x)
    b = 0
    for i in range(len(x)):
        d = x[i] - y[i] - b
        out[i] = d & MASK64
        b = 1 if d < 0 else 0
    return out, b


def _cond_sub_kp2_counted(u_in: list[int], kp_list: tuple[int, ...], cnt: dict) -> list[int]:
    """Constant-time conditional subtract of k*P^2 for each k in kp_list."""
    val = list(u_in)
    for k in kp_list:
        kp = _to_dlimbs(k * P_SQ)
        diff, b = _sub_n(val, kp)
        if b == 0:
            val = diff
        # 12 SUBS/SBCS + 12 CSEL + 4 load/margin = 28 insns per 12-limb cond-sub
        cnt["dw_add_sub"] += 1
        cnt["dw_insns"] += 28
    return val


def prod_partition_and_dp(a_fp12) -> tuple[int, bool]:
    x0, x1 = a_fp12[0][0]
    assert 0 <= x0 < P and 0 <= x1 < P
    return x0 & (TABLE_SIZE - 1), (x1 & ((1 << DP_BITS) - 1)) == 0


def mul6_unred_counted(a_int: int, b_int: int) -> tuple[list[int], int]:
    """Unreduced 6x6 -> 12-limb schoolbook multiply (0 <= a, b < 2*P < 2^382 => a*b < 2^764).
    Explicitly charges 6-insn inner carry adds + loads/init/stores/loop overhead.
    """
    assert 0 <= a_int < 2 * P and 0 <= b_int < 2 * P
    a = [(a_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
    b = [(b_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
    t = [0] * D_LIMBS
    # 6 LDP loads (a:3, b:3) + 6 STP xzr zero-init + 12 loop/margin = 24 insns
    insns = 6 + 6 + 12
    for i in range(N_LIMBS):
        c = 0
        for j in range(N_LIMBS):
            prod = a[j] * b[i]
            lo, hi = prod & MASK64, prod >> 64
            insns += 2  # MUL, UMULH
            s1 = lo + t[i + j]
            lo = s1 & MASK64
            hi += s1 >> 64
            insns += 2  # ADDS, ADC
            s2 = lo + c
            t[i + j] = s2 & MASK64
            c = hi + (s2 >> 64)
            assert c <= MASK64
            insns += 2  # ADDS, ADC
        t[i + N_LIMBS] = c
        insns += 1  # STR/MOV
    assert _from_dlimbs(t) == a_int * b_int
    return t, insns


def redc768_counted(u_in: list[int]) -> tuple[int, int]:
    """Exact 12-limb -> 6-limb Montgomery REDC for 0 <= u < P * 2^384.
    Computes u * R_MONT^-1 mod P in canonical [0, P) with zero '% P'.
    """
    assert len(u_in) == D_LIMBS
    u_val = _from_dlimbs(u_in)
    assert 0 <= u_val < P * R_MONT, f"REDC input overflow: {u_val / (P * R_MONT):.4f}"
    t = list(u_in) + [0]
    # 3 LDP loads (P:3) + 3 STP result stores + 10 frame/loop/margin = 16 insns
    insns = 3 + 3 + 10
    for i in range(N_LIMBS):
        m = (t[i] * P_INV_NEG) & MASK64
        insns += 1  # MUL
        c = 0
        for j in range(N_LIMBS):
            prod = m * P_LIMBS[j]
            lo, hi = prod & MASK64, prod >> 64
            insns += 2  # MUL, UMULH
            s1 = lo + t[i + j]
            lo = s1 & MASK64
            hi += s1 >> 64
            insns += 2  # ADDS, ADC
            s2 = lo + c
            t[i + j] = s2 & MASK64
            c = hi + (s2 >> 64)
            assert c <= MASK64
            insns += 2  # ADDS, ADC
        # Propagate carry through remaining limbs up to t[12]
        for k in range(i + N_LIMBS, D_LIMBS + 1):
            s = t[k] + c
            t[k] = s & MASK64
            c = s >> 64
            insns += 2 if k == i + N_LIMBS else 1  # ADDS then ADC #0
        assert c == 0
    assert t[D_LIMBS] in (0, 1)
    res = sum(t[N_LIMBS + j] << (64 * j) for j in range(N_LIMBS)) | (t[D_LIMBS] << (64 * N_LIMBS))
    if res >= P:
        res -= P
    insns += 2 * N_LIMBS + 1  # 6 SUBS/SBCS + 1 CMP/SBC + 6 CSEL = 13 insns
    assert 0 <= res < P and res == (u_val * R_MONT_INV) % P
    return res, insns


def fp_add_counted(a: int, b: int, cnt: dict) -> int:
    cnt["fp_add_sub"] += 1
    s = a + b
    return s - P if s >= P else s


def fp_sub_counted(a: int, b: int, cnt: dict) -> int:
    cnt["fp_add_sub"] += 1
    d = a - b
    return d + P if d < 0 else d


# Double-width 12-limb helpers carrying exact non-negative interval [lo, hi] in units of P^2
def dw_add(x: tuple[list[int], int], y: tuple[list[int], int], cnt: dict) -> tuple[list[int], int]:
    """Add two non-negative 12-limb values with known max-multiple-of-P^2."""
    out, c = _add_n(x[0], y[0])
    assert c == 0
    cnt["dw_add_sub"] += 1
    cnt["dw_insns"] += 12  # 12 ADDS/ADCS
    return (out, x[1] + y[1])


def dw_sub(x: tuple[list[int], int], y: tuple[list[int], int], cnt: dict) -> tuple[list[int], int]:
    """Subtract y from x (with constant shift k*P^2 >= y_max if needed so result stays >= 0)."""
    shift_k = y[1]
    val_x = x[0]
    diff, b = _sub_n(val_x, y[0])
    if b == 1:
        diff, c = _add_n(diff, _to_dlimbs(shift_k * P_SQ))
        assert c == 1  # cancels borrow
    else:
        # keep exact modular shift: always add shift_k * P^2 if we want branchless, or cond-add
        pass
    # Branchless constant-time: (val_x + shift_k*P^2) - y[0] in [0, (x_max + shift_k)*P^2)
    # Wait: even simpler! Only add shift_k*P^2 unconditionally once -> exact bound x[1] + y[1]!
    sx, c1 = _add_n(val_x, _to_dlimbs(shift_k * P_SQ))
    assert c1 == 0
    out, b2 = _sub_n(sx, y[0])
    assert b2 == 0
    cnt["dw_add_sub"] += 2
    cnt["dw_insns"] += 24  # 12 ADDS/ADCS + 12 SUBS/SBCS
    return (out, x[1] + y[1])


def dw_sub_tight(x: tuple[list[int], int], y: tuple[list[int], int], cnt: dict) -> tuple[list[int], int]:
    """Constant-time (x - y) with conditional +k*P^2 when negative: keeps max bound tight = x[1] if y[1] <= x[1], else max(x[1], y[1])."""
    diff, b = _sub_n(x[0], y[0])
    k = y[1]
    shifted, c_sh = _add_n(diff, _to_dlimbs(k * P_SQ))
    if b == 1:
        assert c_sh == 1
        out = shifted
    else:
        out = diff
    # 12 SUBS/SBCS + 12 ADDS/ADCS + 12 CSEL = 36 insns (wait: exact tight max = max(x[1], y[1]))
    cnt["dw_add_sub"] += 1
    cnt["dw_insns"] += 36
    return (out, max(x[1], y[1]))


def fp2_mul_dw_counted(x: tuple[int, int], y: tuple[int, int], cnt: dict):
    """Unreduced mixed-representation F_{p^2} mul returning two 12-limb double-width values:
      c0 in [0, P^2) (max_k = 1), c1 in [0, 2*P^2) (max_k = 2).
      ZERO REDCs inside fp2_mul_dw_counted!
    """
    a0, a1 = x
    b0, b1 = to_mont(y[0]), to_mont(y[1])
    t0, k0 = mul6_unred_counted(a0, b0)
    t1, k1 = mul6_unred_counted(a1, b1)
    s_a, s_b = a0 + a1, b0 + b1  # in [0, 2*P) < 2^382
    t2, k2 = mul6_unred_counted(s_a, s_b)
    cnt["mul6_calls"] += 3
    cnt["mul6_insns"] += k0 + k1 + k2 + 12

    # c0 = t0 - t1 in (-P^2, P^2); conditional +P^2 -> [0, P^2)
    c0_u, b_c0 = _sub_n(t0, t1)
    c0_p, _ = _add_n(c0_u, P_SQ_LIMBS)
    if b_c0 == 1:
        c0_u = c0_p
    # c1 = t2 - t0 - t1 = a0*b1 + a1*b0 in [0, 2*P^2)
    c1_tmp, b1_tmp = _sub_n(t2, t0); assert b1_tmp == 0
    c1_u, b2_tmp = _sub_n(c1_tmp, t1); assert b2_tmp == 0
    # 12 SUB + 12 ADD + 12 CSEL + 2*12 SUB = 60 insns
    cnt["dw_comb_insns"] += 60
    return ((c0_u, 1), (c1_u, 2))


def fp12_mul_counted(a, b, cnt: dict):
    """Full lazy F_{p^12} multiplication: 54 unreduced 6x6 muls, ONLY 12 redc768_counted calls!"""
    def fp2_add(x, y): return (fp_add_counted(x[0], y[0], cnt), fp_add_counted(x[1], y[1], cnt))
    def fp6_add(x, y): return tuple(fp2_add(x[i], y[i]) for i in range(3))

    def dw2_add(x, y): return (dw_add(x[0], y[0], cnt), dw_add(x[1], y[1], cnt))
    def dw2_sub(x, y): return (dw_sub_tight(x[0], y[0], cnt), dw_sub_tight(x[1], y[1], cnt))
    def dw2_xi(x):
        cnt["xi_mul"] += 1
        return (dw_sub_tight(x[0], x[1], cnt), dw_add(x[0], x[1], cnt))
    def dw6_add(x, y): return tuple(dw2_add(x[i], y[i]) for i in range(3))
    def dw6_sub(x, y): return tuple(dw2_sub(x[i], y[i]) for i in range(3))
    def dw6_v(x): return (dw2_xi(x[2]), x[0], x[1])

    def fp6_mul_dw(x, y):
        v0 = fp2_mul_dw_counted(x[0], y[0], cnt)
        v1 = fp2_mul_dw_counted(x[1], y[1], cnt)
        v2 = fp2_mul_dw_counted(x[2], y[2], cnt)
        p12 = fp2_mul_dw_counted(fp2_add(x[1], x[2]), fp2_add(y[1], y[2]), cnt)
        p01 = fp2_mul_dw_counted(fp2_add(x[0], x[1]), fp2_add(y[0], y[1]), cnt)
        p02 = fp2_mul_dw_counted(fp2_add(x[0], x[2]), fp2_add(y[0], y[2]), cnt)
        c0 = dw2_add(v0, dw2_xi(dw2_sub(p12, dw2_add(v1, v2))))
        c1 = dw2_add(dw2_sub(p01, dw2_add(v0, v1)), dw2_xi(v2))
        c2 = dw2_add(dw2_sub(p02, dw2_add(v0, v2)), v1)
        return (c0, c1, c2)

    v0 = fp6_mul_dw(a[0], b[0])
    v1 = fp6_mul_dw(a[1], b[1])
    v01 = fp6_mul_dw(fp6_add(a[0], a[1]), fp6_add(b[0], b[1]))
    dc0 = dw6_add(v0, dw6_v(v1))
    dc1 = dw6_sub(v01, dw6_add(v0, v1))

    def reduce_dw2(x):
        out = []
        for coord, max_k in x:
            assert _from_dlimbs(coord) < max_k * P_SQ
            # Reduce from [0, max_k*P^2) down to [0, 9*P^2) < P*2^384 with minimal cond-subs
            val = coord
            rem = max_k
            kps = []
            for bit in (8, 4, 2, 1):
                if rem >= 10:
                    kps.append(bit)
                    rem = max(rem - bit, bit)
            if kps:
                val = _cond_sub_kp2_counted(val, tuple(kps), cnt)
            r, kr = redc768_counted(val)
            cnt["redc_calls"] += 1
            cnt["redc_insns"] += kr
            out.append(r)
        return (out[0], out[1])

    def reduce_dw6(x):
        return tuple(reduce_dw2(x[i]) for i in range(3))

    return (reduce_dw6(dc0), reduce_dw6(dc1))


def fp12_mul_schoolbook(a, b):
    def fp2_add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
    def fp2_mul(x, y): return ((x[0] * y[0] - x[1] * y[1]) % P, (x[0] * y[1] + x[1] * y[0]) % P)
    def fp2_xi(x): return ((x[0] - x[1]) % P, (x[0] + x[1]) % P)
    def fp6_add(x, y): return tuple(fp2_add(x[i], y[i]) for i in range(3))
    def fp6_mul(x, y):
        c0 = fp2_add(fp2_mul(x[0], y[0]), fp2_xi(fp2_add(fp2_mul(x[1], y[2]), fp2_mul(x[2], y[1]))))
        c1 = fp2_add(fp2_add(fp2_mul(x[0], y[1]), fp2_mul(x[1], y[0])), fp2_xi(fp2_mul(x[2], y[2])))
        c2 = fp2_add(fp2_add(fp2_mul(x[0], y[2]), fp2_mul(x[1], y[1])), fp2_mul(x[2], y[0]))
        return (c0, c1, c2)
    def fp6_v(x): return (fp2_xi(x[2]), x[0], x[1])
    return (
        fp6_add(fp6_mul(a[0], b[0]), fp6_v(fp6_mul(a[1], b[1]))),
        fp6_add(fp6_mul(a[0], b[1]), fp6_mul(a[1], b[0])),
    )


def verify_kernels(seed: int) -> dict:
    rng = random.Random(seed ^ 0x517CC1B7)
    cnt_set = set()
    for _ in range(10):
        rf2 = lambda: (rng.randrange(P), rng.randrange(P))
        rf6 = lambda: (rf2(), rf2(), rf2())
        a, b = (rf6(), rf6()), (rf6(), rf6())
        cnt = {"mul6_calls": 0, "mul6_insns": 0, "dw_comb_insns": 0, "dw_add_sub": 0, "dw_insns": 0,
               "redc_calls": 0, "redc_insns": 0, "fp_add_sub": 0, "xi_mul": 0}
        c = fp12_mul_counted(a, b, cnt)
        assert c == fp12_mul_schoolbook(a, b)
        j, _ = prod_partition_and_dp(c)
        assert 0 <= j < TABLE_SIZE
        cnt_set.add(tuple(sorted(cnt.items())))
    z2 = (0, 0)
    assert prod_partition_and_dp((((12345, 1 << 88), z2, z2), (z2, z2, z2))) == (12345, True)
    assert prod_partition_and_dp((((12345, (1 << 88) | 1), z2, z2), (z2, z2, z2))) == (12345, False)
    assert len(cnt_set) == 1
    auto = dict(next(iter(cnt_set)))
    assert auto["mul6_calls"] == 54 and auto["redc_calls"] == 12 and auto["xi_mul"] == 7
    return {
        "fp12_op_counts_auto": auto,
        "fp12_karatsuba_verified": "10/10",
        "mixed_mont_lazy_verified": "10/10 via live mul6_unred + 12-limb lazy F_{p^12} + 12x redc768 (12 vs 54 REDCs!)",
        "prod_partition_dp_tested": True,
    }


def compute_ledger(kernels: dict) -> dict:
    auto = kernels["fp12_op_counts_auto"]
    fp_add_sub_insns = 38  # 6 ADDS/ADCS + 6 SUBS/SBCS + 6 CSEL + loads/stores/margin
    insn_items = {
        "mul6_unred_54x_plus_sums": auto["mul6_insns"],
        "dw_karatsuba_combine_18x": auto["dw_comb_insns"],
        "dw_tower_add_sub_xi_condsub": auto["dw_insns"],
        "redc768_12x_full_lazy": auto["redc_insns"],
        "fp_add_sub_auto_full": auto["fp_add_sub"] * fp_add_sub_insns,
        "tower_intermediate_transfers": 54 * 12,
        "table_idx_load_fp12": 48 * N_LIMBS,
        "dp_check_and_cap": 10,
        "loop_and_store": 16 * N_LIMBS,
    }
    sigma = math.sqrt(float(R))
    merger_factor = math.sqrt(TABLE_SIZE / (TABLE_SIZE - 1.0))
    sigma_eff = sigma * merger_factor
    s_cap = math.sqrt(2.0 * TAU_CAP) * sigma_eff
    e_steps = sigma_eff * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(TAU_CAP))

    r_insns_per_step = sum(insn_items.values())
    units_per_step = r_insns_per_step / C
    w_walk = e_steps * units_per_step
    n_trails_cap = s_cap / (2.0 ** DP_BITS)
    w_cap_overflows = n_trails_cap * math.exp(-20.0) * (20.0 * (2.0 ** DP_BITS)) * units_per_step
    double_exp_units = 512.0 * units_per_step
    w_pre_post = (
        (TABLE_SIZE + (2.0 ** 42)) * double_exp_units
        + (2.0 ** 43) * float(DP_RECORD_BYTES) / C
        + 2.0 * (20.0 * (2.0 ** DP_BITS)) * units_per_step
        + 2048.0
    )
    e_run = w_walk + w_cap_overflows + w_pre_post
    mem_bytes = TABLE_SIZE * 864.0 + float(DP_CAP_ENTRIES) * float(DP_RECORD_BYTES)
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    p_rayleigh_tail = math.exp(-TAU_CAP)
    p_dp_overflow = n_trails_cap / float(DP_CAP_ENTRIES)
    p_exc = 6.0 * s_cap / float(R)
    lo_run_raw = 1.0 - p_rayleigh_tail - p_dp_overflow - p_exc
    lo_run = Fraction(int(math.floor(lo_run_raw * 10000)), 10000)

    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    return {
        "insn_items": insn_items,
        "r_insns_per_step": r_insns_per_step,
        "units_per_step": round(units_per_step, 6),
        "e_total_log2": score_log2,
        "headroom_bits": CLAIMED_BOUND - score_log2,
        "peak_mem_log2": peak_mem_log2,
        "lo_run_used": float(lo_run),
        "p_gate": float(p_gate),
        "k_gate": str(k_gate),
        "claimed_bound": CLAIMED_BOUND,
    }


def verify_boundaries() -> int:
    """Test extremal canonical inputs (0, 1, P-1, P-2) through full 12-REDC fp12_mul."""
    vals = [0, 1, P - 1, P - 2]
    n = 0
    for u in vals:
        a = (((u, P - 1), (0, 1), (P - 1, P - 1)), ((1, u), (P - 2, P - 1), (P - 1, 0)))
        b = (((P - 1, u), (P - 1, P - 2), (1, P - 1)), ((u, 0), (P - 1, 1), (P - 2, P - 2)))
        cnt = {"mul6_calls": 0, "mul6_insns": 0, "dw_comb_insns": 0, "dw_add_sub": 0, "dw_insns": 0,
               "redc_calls": 0, "redc_insns": 0, "fp_add_sub": 0, "xi_mul": 0}
        c = fp12_mul_counted(a, b, cnt)
        assert c == fp12_mul_schoolbook(a, b)
        n += 1
    return n


def run_toy_gt_rho(seed: int, n_trials: int = 200) -> dict:
    q_t, r_t, g_t = 30467, 15233, 4
    r_tbl, tbl_mask, dp_bits, dp_mask = 64, 63, 2, 3
    trail_cap = 20 * (1 << dp_bits)
    t_cap = int(math.ceil(math.sqrt(2.0 * TAU_CAP * r_t)))
    rng = random.Random(seed)
    rec, trans = 0, []
    for _ in range(n_trials):
        x_true = rng.randrange(1, r_t)
        z_t = pow(g_t, x_true, q_t)
        mults = []
        for _ in range(r_tbl):
            aj, bj = rng.randrange(1, r_t), rng.randrange(1, r_t)
            mults.append((aj, bj, (pow(g_t, aj, q_t) * pow(z_t, bj, q_t)) % q_t))
        def replay(a0, b0):
            cur = (pow(g_t, a0, q_t) * pow(z_t, b0, q_t)) % q_t
            a, b = a0, b0
            for s in range(1, trail_cap + 1):
                aj, bj, mj = mults[cur & tbl_mask]
                cur = (cur * mj) % q_t
                a, b = (a + aj) % r_t, (b + bj) % r_t
                if (cur & dp_mask) == 0:
                    return cur, a, b, s
            return cur, a, b, trail_cap
        dp, t_used, solved = {}, 0, False
        while not solved and t_used < t_cap:
            a0, b0 = rng.randrange(1, r_t), rng.randrange(1, r_t)
            cur = (pow(g_t, a0, q_t) * pow(z_t, b0, q_t)) % q_t
            for s in range(1, min(trail_cap, t_cap - t_used) + 1):
                cur = (cur * mults[cur & tbl_mask][2]) % q_t
                t_used += 1
                if (cur & dp_mask) == 0:
                    if cur in dp:
                        a1_0, b1_0 = dp[cur]
                        c1, a1, b1, _ = replay(a1_0, b1_0)
                        c2, a2, b2, s2 = replay(a0, b0)
                        assert c1 == cur and c2 == cur and s2 == s
                        denom = (b2 - b1) % r_t
                        if denom != 0 and ((a1 - a2) * pow(denom, -1, r_t)) % r_t == x_true:
                            rec += 1; solved = True
                        dp[cur] = (a0, b0); break
                    dp[cur] = (a0, b0); break
        trans.append(t_used)
    return {
        "toy_q": q_t, "toy_r": r_t, "eq_order": 1, "r_tbl": r_tbl, "dp_bits": dp_bits,
        "tau_cap": TAU_CAP, "t_cap_enforced": t_cap, "n_trials": n_trials,
        "recovered_within_cap": rec,
        "mean_transitions": round(sum(trans) / len(trans), 2),
        "theory_sqrt_pi_r_2_plus_dp": round(math.sqrt(math.pi * r_t / 2.0) + (1 << dp_bits), 2),
    }


def main():
    raw = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    params = json.loads(raw) if raw else {"seed": 20261218}
    seed = int(params.get("seed", 20261218))
    k = verify_kernels(seed)
    k["boundary_vectors_verified"] = verify_boundaries()
    toy = run_toy_gt_rho(seed, 200)
    assert toy["recovered_within_cap"] >= 185
    led = compute_ledger(k)
    assert led["e_total_log2"] <= CLAIMED_BOUND, f"{led['e_total_log2']:.6f} > {CLAIMED_BOUND}"
    print(json.dumps({"ok": True, "track": TRACK, "kernels": k, "toy_experiment": toy, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
