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
LF = 59
LG = 59
S_SCHIROKAUER = 40
A_SIEVE = 640
Q1_MIN = 42.0
Q1_MAX = 60.0
Q2_MIN = 20.0
Q2_MAX = 40.0
SPECIAL_Q_SIDE = "f"
B_BOOT = 300.0
DESCENT_LEVELS = [195.0, 120.0, 78.0, 59.0]
CLAIMED_BOUND = 113.8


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


def lll_reduce_exact(basis: list[list[int]], delta_num: int = 99, delta_den: int = 100) -> list[list[int]]:
    n = len(basis)
    m = len(basis[0])
    b = [row[:] for row in basis]

    def dot(u: list[int], v: list[int]) -> int:
        return sum(x * y for x, y in zip(u, v))

    mu = [[Fraction(0)] * n for _ in range(n)]
    B = [Fraction(0)] * n

    def update_gs(start: int) -> None:
        for i in range(start, n):
            mu[i][i] = Fraction(1)
            for j in range(i):
                s = Fraction(dot(b[i], b[j]), 1) - sum(mu[i][k] * mu[j][k] * B[k] for k in range(j))
                mu[i][j] = s / B[j]
            B[i] = Fraction(dot(b[i], b[i]), 1) - sum(mu[i][k] * mu[i][k] * B[k] for k in range(i))

    update_gs(0)
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q != 0:
                b[k] = [b[k][c] - q * b[j][c] for c in range(m)]
                for l in range(j + 1):
                    mu[k][l] -= q * mu[j][l]
        if B[k] >= (Fraction(delta_num, delta_den) - mu[k][k - 1] ** 2) * B[k - 1]:
            k += 1
        else:
            b[k], b[k - 1] = b[k - 1], b[k]
            update_gs(max(0, k - 1))
            k = max(k - 1, 1)
    return b


def pair_norms(a: list[int], b: list[int], c_shift: int) -> tuple[int, int]:
    c1 = [c_shift, 1]
    c2 = poly_mul_z(c1, c1)
    c3 = poly_mul_z(c2, c1)
    c4 = poly_mul_z(c2, c2)
    c5 = poly_mul_z(c4, c1)
    c6 = poly_mul_z(c4, c2)
    a2, b2 = poly_mul_z(a, a), poly_mul_z(b, b)
    yb2 = poly_mul_z(c1, b2)
    g_poly = [
        (a2[i] if i < len(a2) else 0) - U_VAL * (yb2[i] if i < len(yb2) else 0)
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
    return norm_exact_h6(f_poly), norm_exact_h6(g_poly)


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

    # 1) Measure 12-dim LLL Hermite factor on a 32-bit subfield-invariant boot lattice (det = p_toy^6)
    p_toy = 4294967291
    q_toy = [rng.randrange(p_toy) for _ in range(6)]
    boot_basis = [[p_toy if j == i else 0 for j in range(12)] for i in range(6)]
    for i in range(6):
        yi = [1 if j == i else 0 for j in range(6)]
        boot_basis.append(poly_mul_mod(q_toy, yi, p_toy, H_POLY) + yi)
    boot_red = lll_reduce_exact(boot_basis)
    hermite_c = max(abs(x) for x in boot_red[0]) / (p_toy**0.5)
    u_boot_bound = max(1, int(math.ceil(hermite_c * math.isqrt(p))))
    # Measure exact Bareiss N_g(u0 + u1*x) for LLL-sized boot vector
    boot_norms = []
    for _ in range(5):
        u0 = [rng.randint(-u_boot_bound, u_boot_bound) for _ in range(6)]
        u1 = [rng.randint(-u_boot_bound, u_boot_bound) for _ in range(6)]
        _, ng_boot = pair_norms(u0, u1, c_shift)
        if ng_boot > 0:
            boot_norms.append(log2_abs_int(ng_boot))
    n_boot_bits = sum(boot_norms) / len(boot_norms)

    # 2) Build an explicit 12x12 composite special-q lattice L_(q1, q2) and sample 40 vectors inside it!
    q1 = 16777213  # 24-bit prime
    q2 = 65521     # 16-bit prime
    q_prod = q1 * q2
    y0 = rng.randrange(q_prod)
    x0 = rng.randrange(q_prod)
    sq_basis = [[q_prod if j == 0 else 0 for j in range(12)]]
    y0_pows = [pow(y0, i, q_prod) for i in range(6)]
    for i in range(1, 6):
        row = [0] * 12
        row[0] = (-y0_pows[i]) % q_prod
        row[i] = 1
        sq_basis.append(row)
    for i in range(6):
        row = [0] * 12
        row[0] = (x0 * y0_pows[i]) % q_prod
        row[6 + i] = 1
        sq_basis.append(row)
    sq_red = lll_reduce_exact(sq_basis)
    # Sample 40 vectors in [-A_SIEVE, A_SIEVE]^12 over sq_red, measuring exact Bareiss norms modulo q_prod
    nfs, ngs = [], []
    q_prod_bits = math.log2(q_prod)
    for _ in range(n_samples):
        a_coeff = max(2, int(round(A_SIEVE / (q_prod ** (1.0 / 12.0)))))
        coeffs = [rng.randint(-a_coeff, a_coeff) for _ in range(12)]
        vec = [sum(coeffs[k] * sq_red[k][j] for k in range(12)) for j in range(12)]
        nf, ng = pair_norms(vec[:6], vec[6:], c_shift)
        if nf > 0 and ng > 0:
            if SPECIAL_Q_SIDE == "g":
                nfs.append(log2_abs_int(nf))
                ngs.append(log2_abs_int(ng) - q_prod_bits)
            else:
                nfs.append(log2_abs_int(nf) - q_prod_bits)
                ngs.append(log2_abs_int(ng))

    mean_nf = sum(nfs) / len(nfs)
    mean_ng = sum(ngs) / len(ngs)
    return {
        "p_bits": p.bit_length(),
        "r_bits": r.bit_length(),
        "h6_irred_mod_p": True,
        "g_irred_over_fp6": True,
        "exact_bareiss_det": True,
        "boot_lll_hermite_c": hermite_c,
        "measured_boot_norm_bits": n_boot_bits,
        "sq_lattice_samples": len(nfs),
        "A_sieve": A_SIEVE,
        "sample_cofactor_nf_bits": mean_nf,
        "sample_cofactor_ng_bits": mean_ng,
    }


def compute_ledger(cof_nf: float, cof_ng: float, n_boot_bits: float) -> dict:
    # Measured cofactor bit-lengths in special-q lattice already have q_prod divided out;
    # adjust by (q_avg - q_prod_bits) if target special-q differs from 60-bit sample
    q_avg = 0.5 * (Q1_MIN + Q1_MAX) + 0.5 * (Q2_MIN + Q2_MAX)
    delta_q = q_avg - math.log2(16777213 * 65521)
    if SPECIAL_Q_SIDE == "g":
        pf = dickman_rho(cof_nf / LF)
        pg = dickman_rho((cof_ng - delta_q) / LG)
        deg_ratio = 4.0
    else:
        pf = dickman_rho((cof_nf - delta_q) / LF)
        pg = dickman_rho(cof_ng / LG)
        deg_ratio = 6.0

    fb = (2**LF) / (LF * math.log(2)) + (2**LG) / (LG * math.log(2))
    # 0LP with 1.2x full relations over Z/rZ (zero SGE)
    m_req = 1.2 * fb
    n_q1 = (2**Q1_MAX) / (Q1_MAX * math.log(2)) - (2**Q1_MIN) / (Q1_MIN * math.log(2))
    n_q2 = (2**Q2_MAX) / (Q2_MAX * math.log(2)) - (2**Q2_MIN) / (Q2_MIN * math.log(2))
    v_box = (((2 * A_SIEVE + 1) ** 12) / (2.0 * (2.0**q_avg))) * n_q1 * n_q2
    v_req = (1.5 * m_req) / (pf * pg)
    assert v_box >= v_req, f"v_box={v_box:.3e} < v_req={v_req:.3e}"

    # Mertens hit density for primes in [2^8, 2^LF] (3 insns/hit) + 3 threshold + 3 cofac
    h_hits = math.log(LF / 8.0)
    insns_sieve = 3.0 * math.ceil(h_hits) + 3.0 + 3.0
    w_fb = (fb * 400.0) / C_UNIT
    w_sieve = (v_req * insns_sieve) / C_UNIT
    w_filter = (m_req * 100.0) / C_UNIT

    # Linear Algebra: N_mat = FB + S_SCHIROKAUER; 24 small (+-1,+-2) at 24 insns + S dense Z/rZ at 196 insns
    n_mat = fb + S_SCHIROKAUER
    insns_row = 24.0 * 24.0 + S_SCHIROKAUER * 196.0
    # Schirokauer map evaluation for m_req relations + B=4 Wiedemann + BM
    w_schirokauer_eval = (m_req * S_SCHIROKAUER * 255.0 * 144.0) / C_UNIT
    w_la = (2.0 * n_mat * n_mat * insns_row) / C_UNIT + w_schirokauer_eval

    # Boot: 12-dim LLL + ECM filter across all candidates + full factorization of winner
    p_smooth = dickman_rho(n_boot_bits / B_BOOT)
    b1_bits = B_BOOT / 5.5
    p_ecm = dickman_rho(B_BOOT / b1_bits)
    limbs = math.ceil(n_boot_bits / 64.0)
    insns_1curve = 1.44 * (2.0**b1_bits) * 11.0 * 3.0 * (limbs**2)
    k_boot_max = math.floor(n_boot_bits / LF)
    w_boot = (insns_1curve * (1.0 / (p_smooth * p_ecm) + k_boot_max / p_ecm)) / C_UNIT

    # Explicit multi-level special-q descent tree
    w_descent = 0.0
    nodes = k_boot_max
    prev_b = B_BOOT
    for b_next in DESCENT_LEVELS:
        nf_lv = deg_ratio * prev_b + 80.0
        ng_lv = prev_b + 65.0
        p_lv = dickman_rho(nf_lv / b_next) * dickman_rho(ng_lv / b_next)
        b1_lv = b_next / 5.5
        p_ecm_lv = dickman_rho(b_next / b1_lv)
        limbs_lv = math.ceil(nf_lv / 64.0)
        c_lv = (1.44 * (2.0**b1_lv) * 11.0 * 3.0 * (limbs_lv**2)) / (p_lv * p_ecm_lv)
        w_descent += (nodes * c_lv) / C_UNIT
        nodes *= (math.floor(nf_lv / LF) + math.floor(ng_lv / LG))
        prev_b = b_next

    w_verify = 2000.0
    e_run = w_fb + w_sieve + w_filter + w_la + w_boot + w_descent + w_verify
    if IS_MOV:
        e_run += 100.0

    # Peak memory census (<= 2^66 bytes): FB (16B) + relations (208B: (a,b) + 24 indices) + B=4 Wiedemann vectors (4*32B)
    mem_bytes = fb * 16.0 + m_req * 208.0 + 4.0 * n_mat * 32.0
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0, f"peak_mem_log2={peak_mem_log2:.2f} > 66.0"

    lo_run = Fraction(95, 100)
    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.4f} > {CLAIMED_BOUND}"
    return {
        "v_box_log2": math.log2(v_box),
        "v_req_log2": math.log2(v_req),
        "w_sieve_log2": math.log2(w_sieve),
        "w_la_log2": math.log2(w_la),
        "w_boot_log2": math.log2(w_boot),
        "w_descent_log2": math.log2(w_descent),
        "peak_mem_log2": peak_mem_log2,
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
    led = compute_ledger(inv["sample_cofactor_nf_bits"], inv["sample_cofactor_ng_bits"], inv["measured_boot_norm_bits"])
    print(json.dumps({"ok": True, "construction": inv, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
