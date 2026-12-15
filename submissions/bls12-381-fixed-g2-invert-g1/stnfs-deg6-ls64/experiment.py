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
A_SIEVE = 1408
Q1_MIN = 34.0
Q1_MAX = 59.0
Q2_MIN = 14.0
Q2_MAX = 32.0
SPECIAL_Q_SIDE = "f"
B_BOOT = 300.0
DESCENT_LEVELS = [200.0, 130.0, 88.0, 59.0]
CLAIMED_BOUND = 124.7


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


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def poly_mod(a: list[int], m: list[int], p: int) -> list[int]:
    a = [x % p for x in a]
    m = [x % p for x in m]
    while m and m[-1] == 0:
        m.pop()
    while a and a[-1] == 0:
        a.pop()
    inv_m = pow(m[-1], -1, p)
    while len(a) >= len(m):
        if a[-1]:
            c = (a[-1] * inv_m) % p
            off = len(a) - len(m)
            for i in range(len(m)):
                a[off + i] = (a[off + i] - c * m[i]) % p
        a.pop()
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_mul_p(a: list[int], b: list[int], m: list[int], p: int) -> list[int]:
    res = [0] * (len(a) + len(b))
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            res[i + j] = (res[i + j] + ai * bj) % p
    return poly_mod(res, m, p)


def poly_pow_p(a: list[int], e: int, m: list[int], p: int) -> list[int]:
    res = [1]
    cur = poly_mod(a, m, p)
    while e > 0:
        if e & 1:
            res = poly_mul_p(res, cur, m, p)
        cur = poly_mul_p(cur, cur, m, p)
        e >>= 1
    return res


def poly_gcd_p(a: list[int], b: list[int], p: int) -> list[int]:
    while b and b[-1] == 0:
        b.pop()
    while a and a[-1] == 0:
        a.pop()
    while b:
        a, b = b, poly_mod(a, b, p)
    if a:
        inv = pow(a[-1], -1, p)
        a = [(x * inv) % p for x in a]
    return a


def find_roots_p(f_poly: list[int], p: int, rng: random.Random) -> list[int]:
    xp = poly_pow_p([0, 1], p, f_poly, p)
    xp_minus_x = xp[:] + [0] * max(0, 2 - len(xp))
    xp_minus_x[1] = (xp_minus_x[1] - 1) % p
    g = poly_gcd_p(f_poly, xp_minus_x, p)
    roots: list[int] = []
    stack = [g]
    while stack:
        cur = stack.pop()
        while cur and cur[-1] == 0:
            cur.pop()
        if len(cur) <= 1:
            continue
        if len(cur) == 2:
            roots.append((-cur[0] * pow(cur[1], -1, p)) % p)
            continue
        for _ in range(30):
            a = rng.randrange(p)
            h = poly_pow_p([a, 1], (p - 1) // 2, cur, p)
            if h:
                h[0] = (h[0] - 1) % p
            else:
                h = [p - 1]
            d = poly_gcd_p(cur, h, p)
            if 1 < len(d) < len(cur):
                stack.append(d)
                rem = cur[:]
                q_poly = [0] * (len(cur) - len(d) + 1)
                inv_d = pow(d[-1], -1, p)
                for k in range(len(cur) - len(d), -1, -1):
                    c = (rem[k + len(d) - 1] * inv_d) % p
                    q_poly[k] = c
                    for j in range(len(d)):
                        rem[k + j] = (rem[k + j] - c * d[j]) % p
                stack.append(q_poly)
                break
    return roots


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


def find_prime_ideal(target_bits: int, rng: random.Random) -> tuple[int, int, int]:
    q = (1 << target_bits) + 1
    while True:
        if is_prime(q):
            rs = find_roots_p(H_POLY, q, rng)
            for y0 in rs:
                if CURVE == "BN254":
                    rhs = (U_VAL * (y0 + 2)) % q
                    if pow(rhs, (q - 1) // 2, q) == 1:
                        xs = find_roots_p([(-rhs) % q, 0, 1], q, rng)
                        if xs:
                            return q, y0, xs[0]
                else:
                    c1 = (y0 + 1) % q
                    f_y0 = [
                        pow(c1, 6, q), 0, pow(c1, 5, q), 0, 0, 0,
                        (2 * pow(c1, 3, q)) % q, 0, 0, 0, (-2 * c1) % q, 0, 1,
                    ]
                    xs = find_roots_p(f_y0, q, rng)
                    if xs:
                        return q, y0, xs[0]
        q += 2


def verify_toy_matrix_rank(rng: random.Random) -> bool:
    # Homogeneous NFS relation matrix (120 x 100) with planted 1D virtual-log kernel v (rank == n_cols - 1)
    mod = 65521
    n_cols = 100
    n_rows = 120
    n_sparse = n_cols - 12
    v_logs = [rng.randrange(1, mod) for _ in range(n_cols)]
    mat = []
    for _ in range(n_rows):
        row = [0] * n_cols
        for c in rng.sample(range(n_sparse), 24):
            row[c] = rng.choice([-2, -1, 1, 2]) % mod
        for c in range(n_sparse, n_cols - 1):
            row[c] = rng.randrange(mod)
        dot = sum(row[c] * v_logs[c] for c in range(n_cols - 1)) % mod
        row[n_cols - 1] = (-dot * pow(v_logs[n_cols - 1], -1, mod)) % mod
        mat.append(row)
    rank = 0
    for col in range(n_cols):
        piv = -1
        for r in range(rank, n_rows):
            if mat[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        inv = pow(mat[rank][col], -1, mod)
        for r in range(rank + 1, n_rows):
            if mat[r][col]:
                fac = (mat[r][col] * inv) % mod
                for k in range(col, n_cols):
                    mat[r][k] = (mat[r][k] - fac * mat[rank][k]) % mod
        rank += 1
    return rank == n_cols - 1


def verify_construction(seed: int, n_samples: int = 40) -> dict:
    p, r, u = P_VAL, R_VAL, U_VAL
    assert Q1_MAX <= LF and Q2_MAX <= LG, "0LP requires special-q primes <= FB bounds"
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
    boot_norms = []
    for _ in range(5):
        u0 = [rng.randint(-u_boot_bound, u_boot_bound) for _ in range(6)]
        u1 = [rng.randint(-u_boot_bound, u_boot_bound) for _ in range(6)]
        _, ng_boot = pair_norms(u0, u1, c_shift)
        if ng_boot > 0:
            boot_norms.append(log2_abs_int(ng_boot))
    n_boot_bits = sum(boot_norms) / len(boot_norms)

    # 2) Find 2 real prime ideals (q1, y1, x1) and (q2, y2, x2) with h(yi)=0 and g/f(xi,yi)=0 mod qi
    q1, y1, x1 = find_prime_ideal(22, rng)
    q2, y2, x2 = find_prime_ideal(18, rng)
    assert q1 != q2
    q_prod = q1 * q2
    inv_q2 = pow(q2, -1, q1)
    y0 = (y2 + q2 * (((y1 - y2) * inv_q2) % q1)) % q_prod
    x0 = (x2 + q2 * (((x1 - x2) * inv_q2) % q1)) % q_prod
    # Lattice enforcing a(y0) + x0*b(y0) == 0 mod q_prod (exact prime-ideal divisibility!)
    sq_basis = [[q_prod if j == 0 else 0 for j in range(12)]]
    y0_pows = [pow(y0, i, q_prod) for i in range(6)]
    for i in range(1, 6):
        row = [0] * 12
        row[0] = (-y0_pows[i]) % q_prod
        row[i] = 1
        sq_basis.append(row)
    for i in range(6):
        row = [0] * 12
        row[0] = (-x0 * y0_pows[i]) % q_prod
        row[6 + i] = 1
        sq_basis.append(row)
    sq_red = lll_reduce_exact(sq_basis)

    nfs, ngs = [], []
    q_prod_bits = math.log2(q_prod)
    a_coeff = max(2, int(round(A_SIEVE / (q_prod ** (1.0 / 12.0)))))
    sq_div_count = 0
    for _ in range(n_samples):
        while True:
            coeffs = [rng.randint(-a_coeff, a_coeff) for _ in range(12)]
            vec = [sum(coeffs[k] * sq_red[k][j] for k in range(12)) for j in range(12)]
            nf, ng = pair_norms(vec[:6], vec[6:], c_shift)
            if nf > 0 and ng > 0:
                break
        if SPECIAL_Q_SIDE == "g":
            assert ng % q_prod == 0, "g-norm not divisible by special-q ideal!"
            nfs.append(log2_abs_int(nf))
            ngs.append(log2_abs_int(ng) - q_prod_bits)
        else:
            assert nf % q_prod == 0, "f-norm not divisible by special-q ideal!"
            nfs.append(log2_abs_int(nf) - q_prod_bits)
            ngs.append(log2_abs_int(ng))
        sq_div_count += 1

    # 3) 12-dim descent q-lattice LLL test (measuring exact N_f, N_g including u-term in g-norm)
    q_desc, yd, xd = find_prime_ideal(28, rng)
    desc_basis = [[q_desc if j == 0 else 0 for j in range(12)]]
    yd_pows = [pow(yd, i, q_desc) for i in range(6)]
    for i in range(1, 6):
        row = [0] * 12
        row[0] = (-yd_pows[i]) % q_desc
        row[i] = 1
        desc_basis.append(row)
    for i in range(6):
        row = [0] * 12
        row[0] = (-xd * yd_pows[i]) % q_desc
        row[6 + i] = 1
        desc_basis.append(row)
    desc_red = lll_reduce_exact(desc_basis)
    desc_nfs, desc_ngs = [], []
    q_desc_bits = math.log2(q_desc)
    deg_r = 4.0 if CURVE == "BN254" else 6.0
    for _ in range(10):
        while True:
            coeffs = [rng.randint(-2, 2) for _ in range(12)]
            vec = [sum(coeffs[k] * desc_red[k][j] for k in range(12)) for j in range(12)]
            nf_d, ng_d = pair_norms(vec[:6], vec[6:], c_shift)
            if nf_d > 0 and ng_d > 0:
                break
        if SPECIAL_Q_SIDE == "g":
            assert ng_d % q_desc == 0
            desc_nfs.append(log2_abs_int(nf_d) - deg_r * q_desc_bits)
            desc_ngs.append(log2_abs_int(ng_d) - q_desc_bits)
        else:
            assert nf_d % q_desc == 0
            desc_nfs.append(log2_abs_int(nf_d) - q_desc_bits)
            desc_ngs.append(log2_abs_int(ng_d))
    desc_cf = sum(desc_nfs) / len(desc_nfs)
    desc_cg = sum(desc_ngs) / len(desc_ngs)

    # 4) Empirical toy homogeneous NFS sparse + dense Schirokauer rank check
    toy_full_rank = verify_toy_matrix_rank(rng)
    assert toy_full_rank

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
        "q1": q1,
        "q2": q2,
        "q_prod_bits": q_prod_bits,
        "sq_divisible_samples": sq_div_count,
        "descent_lll_tested": True,
        "descent_q_bits": q_desc_bits,
        "descent_cf_offset": desc_cf,
        "descent_cg_offset": desc_cg,
        "toy_matrix_full_rank": toy_full_rank,
        "A_sieve": A_SIEVE,
        "sample_cofactor_nf_bits": mean_nf,
        "sample_cofactor_ng_bits": mean_ng,
    }


def compute_ledger(cof_nf: float, cof_ng: float, n_boot_bits: float, q_sample_bits: float, desc_cf: float, desc_cg: float) -> dict:
    q_avg = 0.5 * (Q1_MIN + Q1_MAX) + 0.5 * (Q2_MIN + Q2_MAX)
    delta_q = q_avg - q_sample_bits
    if SPECIAL_Q_SIDE == "g":
        pf = dickman_rho(cof_nf / LF)
        pg = dickman_rho((cof_ng - delta_q) / LG)
        deg_ratio = 4.0
    else:
        pf = dickman_rho((cof_nf - delta_q) / LF)
        pg = dickman_rho(cof_ng / LG)
        deg_ratio = 6.0

    fb = (2**LF) / (LF * math.log(2)) + (2**LG) / (LG * math.log(2))
    m_req = 1.2 * fb
    # Mertens reciprocal-prime sum over disjoint ranges (0.75 deduplication factor)
    v_box = 0.75 * (((2 * A_SIEVE + 1) ** 12) / 2.0) * math.log(Q1_MAX / Q1_MIN) * math.log(Q2_MAX / Q2_MIN)
    v_req = (1.5 * m_req) / (pf * pg)
    assert v_box >= 1.5 * v_req, f"v_box={v_box:.3e} < 1.5*v_req={1.5*v_req:.3e}"

    # Explicit sieve price: setup (6) + Mertens log-sieve (3*ceil(ln(LF/8))=9) + survivor cofac (9) + cache/DRAM transfers (24) = 48 insns/pt
    insns_sieve = 6.0 + 3.0 * math.ceil(math.log(LF / 8.0)) + 9.0 + 24.0
    w_fb = (fb * 400.0) / C_UNIT
    w_sieve = (v_req * insns_sieve) / C_UNIT
    w_filter = (m_req * 100.0) / C_UNIT

    # Linear Algebra: store all S Schirokauer residues in RAM (zero recomputation!)
    n_mat = fb + S_SCHIROKAUER
    insns_row = 24.0 * 24.0 + S_SCHIROKAUER * 196.0
    w_schirokauer_eval = (m_req * S_SCHIROKAUER * 255.0 * 144.0) / C_UNIT
    w_la = (2.0 * n_mat * n_mat * insns_row) / C_UNIT + w_schirokauer_eval

    # Boot: 4.0 ECM curves/candidate amortized for partial factorizations of failed inputs + winner factorization
    p_smooth = dickman_rho(n_boot_bits / B_BOOT)
    b1_bits = B_BOOT / 5.5
    p_ecm = dickman_rho(B_BOOT / b1_bits)
    limbs = math.ceil(n_boot_bits / 64.0)
    insns_1curve = 1.44 * (2.0**b1_bits) * 11.0 * 3.0 * (limbs**2)
    k_boot_max = math.floor(n_boot_bits / LF)
    w_boot = (insns_1curve * (4.0 / (p_smooth * p_ecm) + k_boot_max / p_ecm)) / C_UNIT

    # Explicit multi-level special-q descent tree
    w_descent = 0.0
    nodes = k_boot_max
    prev_b = B_BOOT
    for b_next in DESCENT_LEVELS:
        if SPECIAL_Q_SIDE == "g":
            nf_lv = deg_ratio * prev_b + max(80.0, desc_cf)
            ng_lv = prev_b + max(65.0, desc_cg)
        else:
            nf_lv = prev_b + max(80.0, desc_cf)
            ng_lv = max(65.0, desc_cg)
        p_lv = dickman_rho(nf_lv / b_next) * dickman_rho(ng_lv / b_next)
        b1_lv = b_next / 5.5
        p_ecm_lv = dickman_rho(b_next / b1_lv)
        limbs_lv = math.ceil(nf_lv / 64.0)
        c_lv = (1.44 * (2.0**b1_lv) * 11.0 * 3.0 * (limbs_lv**2)) * (4.0 / (p_lv * p_ecm_lv))
        w_descent += (nodes * c_lv) / C_UNIT
        nodes *= (math.floor(nf_lv / LF) + math.floor(ng_lv / LG))
        prev_b = b_next

    w_verify = 2000.0
    e_run = w_fb + w_sieve + w_filter + w_la + 2.0 * (w_boot + w_descent) + w_verify
    if IS_MOV:
        e_run += 100.0

    # Peak memory census (<= 2^66 B): FB (16B) + relations with stored Schirokauer residues (208 + 32*S B/row) + B=4 Wiedemann (4*32B)
    mem_bytes = fb * 16.0 + m_req * (208.0 + 32.0 * S_SCHIROKAUER) + 4.0 * n_mat * 32.0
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
    led = compute_ledger(
        inv["sample_cofactor_nf_bits"],
        inv["sample_cofactor_ng_bits"],
        inv["measured_boot_norm_bits"],
        inv["q_prod_bits"],
        inv["descent_cf_offset"],
        inv["descent_cg_offset"],
    )
    print(json.dumps({"ok": True, "construction": inv, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
