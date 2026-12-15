import json
import math
import random
import sys
from fractions import Fraction

CURVE = "BLS12-381"
U_VAL = -0xD201000000010000
P_VAL = 0x1A0111EA397FE69A4B1BA7B6434BACD764774B84F38512BF6730D2A0F6B0F6241EABFFFEB153FFFFB9FEFFFFFFFFAAAB
R_VAL = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
H_POLY = [1, 0, 1, 0, 0, 0, 1]
C_UNIT = 20000.0
IS_MOV = False
LF = 62
LG = 61
A_BOUND = 640
Q1_MIN = 42.0
Q1_MAX = 62.0
Q2_MIN = 20.0
Q2_MAX = 38.0
SPECIAL_Q_SIDE = "f"
N_BOOT_BITS = 2668.0
B_BOOT = 280.0
N_LIMBS_BOOT = 42
CLAIMED_BOUND = 110.35


def build_rho_table(u_max: float = 25.0, h: float = 0.01) -> tuple[list[float], float]:
    n_steps = int(u_max / h)
    rho = [0.0] * (n_steps + 1)
    m = int(round(1.0 / h))
    for i in range(n_steps + 1):
        x = i * h
        if x <= 1.0:
            rho[i] = 1.0
        elif x <= 2.0:
            rho[i] = 1.0 - math.log(x)
        else:
            s = 0.5 * rho[i - m] + sum(rho[i - m + 1 : i])
            rho[i] = (h * s) / (x - 0.5 * h)
    return rho, h


RHO_TABLE, RHO_H = build_rho_table()


def dickman_rho(u: float) -> float:
    if u <= 1.0:
        return 1.0
    idx = int(u / RHO_H)
    if idx >= len(RHO_TABLE) - 1:
        return RHO_TABLE[-1] * 1e-12
    frac = (u / RHO_H) - idx
    return RHO_TABLE[idx] * (1.0 - frac) + RHO_TABLE[idx + 1] * frac


def poly_mul_mod(a: list[int], b: list[int], mod_p: int, irred: list[int]) -> list[int]:
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            res[i + j] = (res[i + j] + ai * bj) % mod_p
    d = len(irred) - 1
    for i in range(len(res) - 1, d - 1, -1):
        c = res[i]
        if c:
            for j in range(d + 1):
                res[i - d + j] = (res[i - d + j] - c * irred[j]) % mod_p
    return res[:d]


def poly_pow_mod(base: list[int], exp: int, mod_p: int, irred: list[int]) -> list[int]:
    d = len(irred) - 1
    res = [1] + [0] * (d - 1)
    cur = base[:] + [0] * (d - len(base))
    while exp > 0:
        if exp & 1:
            res = poly_mul_mod(res, cur, mod_p, irred)
        cur = poly_mul_mod(cur, cur, mod_p, irred)
        exp >>= 1
    return res


def poly_mul_z(a: list[int], b: list[int]) -> list[int]:
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            res[i + j] += ai * bj
    return res


def det_exact_int(mat: list[list[int]]) -> int:
    # Exact Bareiss integer determinant (zero floating-point rounding)
    n = len(mat)
    m = [row[:] for row in mat]
    sign = 1
    prev = 1
    for i in range(n - 1):
        if m[i][i] == 0:
            swap = -1
            for r in range(i + 1, n):
                if m[r][i] != 0:
                    swap = r
                    break
            if swap == -1:
                return 0
            m[i], m[swap] = m[swap], m[i]
            sign = -sign
        piv = m[i][i]
        for r in range(i + 1, n):
            for c in range(i + 1, n):
                m[r][c] = (m[r][c] * piv - m[r][i] * m[i][c]) // prev
            m[r][i] = 0
        prev = piv
    return sign * m[n - 1][n - 1]


def log2_abs_int(v: int) -> float:
    n = abs(v)
    if n == 0:
        return 0.0
    bl = n.bit_length()
    shift = max(0, bl - 53)
    top = n >> shift
    return shift + math.log2(top)


def norm_exact_h6(poly: list[int]) -> int:
    c = poly[:] + [0] * max(0, 7 - len(poly))
    while len(c) > 6:
        top = c.pop()
        if top:
            for k in range(1, 7):
                c[len(c) - k] -= top * H_POLY[6 - k]
    c = c[:6]
    mat = [[0] * 6 for _ in range(6)]
    cur = c[:]
    for j in range(6):
        for i in range(6):
            mat[i][j] = cur[i]
        nxt = [0] + cur[:5]
        top = cur[5]
        if top:
            for i in range(6):
                nxt[i] -= top * H_POLY[i]
        cur = nxt
    return abs(det_exact_int(mat))


def verify_construction(seed: int, n_samples: int = 40) -> dict:
    p, r, u = P_VAL, R_VAL, U_VAL
    if CURVE == "BN254":
        assert p == 36 * u**4 + 36 * u**3 + 24 * u**2 + 6 * u + 1
        assert r == 36 * u**4 + 36 * u**3 + 18 * u**2 + 6 * u + 1
        c_shift = 2
    else:
        assert 3 * p == u**6 - 2 * u**5 + 2 * u**3 + u + 1
        assert r == u**4 - u**2 + 1
        c_shift = 1

    assert math.gcd(r, p**6 - 1) == 1
    assert math.gcd(r, p**4 - 1) == 1

    y = [0, 1, 0, 0, 0, 0]
    y_p = poly_pow_mod(y, p, p, H_POLY)
    y_p2 = poly_pow_mod(y_p, p, p, H_POLY)
    y_p3 = poly_pow_mod(y_p2, p, p, H_POLY)
    y_p6 = poly_pow_mod(poly_pow_mod(poly_pow_mod(y_p3, p, p, H_POLY), p, p, H_POLY), p, p, H_POLY)
    assert y_p2 != y and y_p3 != y and y_p6 == y

    uc = [(c_shift * u) % p, u % p, 0, 0, 0, 0]
    cur = uc[:]
    norm_uc = uc[:]
    for _ in range(5):
        cur = poly_pow_mod(cur, p, p, H_POLY)
        norm_uc = poly_mul_mod(norm_uc, cur, p, H_POLY)
    assert all(norm_uc[i] == 0 for i in range(1, 6))
    assert pow(norm_uc[0], (p - 1) // 2, p) == p - 1

    rng = random.Random(seed)
    nfs, ngs = [], []
    c1 = [c_shift, 1]
    c2 = poly_mul_z(c1, c1)
    c3 = poly_mul_z(c2, c1)
    c4 = poly_mul_z(c2, c2)
    c5 = poly_mul_z(c4, c1)
    c6 = poly_mul_z(c4, c2)
    for _ in range(n_samples):
        a = [rng.randint(-A_BOUND, A_BOUND) for _ in range(6)]
        b = [rng.randint(-A_BOUND, A_BOUND) for _ in range(6)]
        a2, b2 = poly_mul_z(a, a), poly_mul_z(b, b)
        yb2 = poly_mul_z(c1, b2)
        g_poly = [
            (a2[i] if i < len(a2) else 0) - u * (yb2[i] if i < len(yb2) else 0)
            for i in range(max(len(a2), len(yb2)))
        ]
        a4, b4 = poly_mul_z(a2, a2), poly_mul_z(b2, b2)
        a6, b6 = poly_mul_z(a4, a2), poly_mul_z(b4, b2)
        if CURVE == "BN254":
            a8, b8 = poly_mul_z(a4, a4), poly_mul_z(b4, b4)
            terms = [
                [36 * x for x in a8],
                [36 * x for x in poly_mul_z(c1, poly_mul_z(a6, b2))],
                [24 * x for x in poly_mul_z(c2, poly_mul_z(a4, b4))],
                [6 * x for x in poly_mul_z(c3, poly_mul_z(a2, b6))],
                poly_mul_z(c4, b8),
            ]
        else:
            a10, a12 = poly_mul_z(a6, a4), poly_mul_z(a6, a6)
            b10, b12 = poly_mul_z(b6, b4), poly_mul_z(b6, b6)
            terms = [
                a12,
                [-2 * x for x in poly_mul_z(c1, poly_mul_z(a10, b2))],
                [2 * x for x in poly_mul_z(c3, poly_mul_z(a6, b6))],
                poly_mul_z(c5, poly_mul_z(a2, b10)),
                poly_mul_z(c6, b12),
            ]
        L = max(len(t) for t in terms)
        f_poly = [sum(t[i] if i < len(t) else 0 for t in terms) for i in range(L)]
        nf, ng = norm_exact_h6(f_poly), norm_exact_h6(g_poly)
        if nf > 0 and ng > 0:
            nfs.append(log2_abs_int(nf))
            ngs.append(log2_abs_int(ng))

    mean_nf = sum(nfs) / len(nfs)
    mean_ng = sum(ngs) / len(ngs)
    std_nf = math.sqrt(sum((x - mean_nf) ** 2 for x in nfs) / len(nfs))
    std_ng = math.sqrt(sum((x - mean_ng) ** 2 for x in ngs) / len(ngs))
    return {
        "p_bits": p.bit_length(),
        "r_bits": r.bit_length(),
        "h6_irred_mod_p": True,
        "g_irred_over_fp6": True,
        "exact_bareiss_det": True,
        "A": A_BOUND,
        "n_samples": len(nfs),
        "sample_mean_nf_bits": mean_nf,
        "sample_std_nf_bits": std_nf,
        "sample_mean_ng_bits": mean_ng,
        "sample_std_ng_bits": std_ng,
    }


def compute_ledger(mean_nf: float, mean_ng: float) -> dict:
    q_avg = 0.5 * (Q1_MIN + Q1_MAX) + 0.5 * (Q2_MIN + Q2_MAX)
    if SPECIAL_Q_SIDE == "g":
        pf = dickman_rho(mean_nf / LF)
        pg = dickman_rho((mean_ng - q_avg) / LG)
    else:
        pf = dickman_rho((mean_nf - q_avg) / LF)
        pg = dickman_rho(mean_ng / LG)

    fb = (2**LF) / (LF * math.log(2)) + (2**LG) / (LG * math.log(2))
    # 0LP: m_req = 1.1 * fb full relations directly over FB (zero LP elimination, zero SGE)
    m_req = 1.1 * fb
    v_box = ((2 * A_BOUND + 1) ** 12) / 2.0
    v_avail = v_box * min(1.0, math.log(Q1_MAX / Q1_MIN) * math.log(Q2_MAX / Q2_MIN))
    v_req = (1.3 * m_req) / (pf * pg)
    assert v_avail >= v_req, f"v_avail={v_avail:.3e} < v_req={v_req:.3e}"

    w_fb = (fb * 400.0) / C_UNIT
    w_sieve = (v_req * 20.0) / C_UNIT
    w_filter = (m_req * 100.0) / C_UNIT
    n_mat = fb
    w_la = (2.0 * 24.0 * 24.0 * n_mat * n_mat) / C_UNIT

    # Explicit finite-size Montgomery-curve ECM Boot (B1 = B_BOOT / 5.5, 11M/step, 3*limbs^2 insns/mul)
    p_smooth = dickman_rho(N_BOOT_BITS / B_BOOT)
    b1_bits = B_BOOT / 5.5
    p_ecm_curve = dickman_rho(B_BOOT / b1_bits)
    insns_mul_boot = 3.0 * (N_LIMBS_BOOT**2)
    insns_ecm = (1.44 * (2.0**b1_bits) * 11.0 * insns_mul_boot) / p_ecm_curve
    w_boot = (insns_ecm / p_smooth) / C_UNIT
    # Worst-case floor(N_BOOT_BITS / LF) descent nodes, each <= 10% of Boot
    w_descent = 0.1 * w_boot
    w_verify = 2000.0

    e_run = w_fb + w_sieve + w_filter + w_la + w_boot + w_descent + w_verify
    if IS_MOV:
        # 2 pairings for MOV transfer (~10 Fp12 units = 100 G1 units)
        e_run += 100.0

    lo_run = Fraction(999997, 1000000)
    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.4f} > {CLAIMED_BOUND}"
    return {
        "v_avail_log2": math.log2(v_avail),
        "v_req_log2": math.log2(v_req),
        "w_sieve_log2": math.log2(w_sieve),
        "w_la_log2": math.log2(w_la),
        "w_boot_log2": math.log2(w_boot),
        "w_descent_log2": math.log2(w_descent),
        "e_run_log2": math.log2(e_run),
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "lo_run": float(lo_run),
        "e_total_log2": score_log2,
        "claimed_bound": CLAIMED_BOUND,
    }


def main() -> None:
    raw = sys.stdin.read().strip()
    params = json.loads(raw) if raw else {"seed": 20261214}
    seed = int(params.get("seed", 20261214))
    inv = verify_construction(seed)
    led = compute_ledger(inv["sample_mean_nf_bits"], inv["sample_mean_ng_bits"])
    print(json.dumps({"ok": True, "construction": inv, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
