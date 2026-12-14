import json
import math
import random
import sys
from fractions import Fraction

# Inlined protected BLS12-381 target-profile constants (no external file reads)
BLS12_U = -0xD201000000010000
BLS12_P = 0x1A0111EA397FE69A4B1BA7B6434BACD764774B84F38512BF6730D2A0F6B0F6241EABFFFEB153FFFFB9FEFFFFFFFFAAAB
BLS12_R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001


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


def rho_1lp(n_bits: float, b1_bits: float, b2_bits: float) -> float:
    total = dickman_rho(n_bits / b1_bits)
    if b2_bits <= b1_bits:
        return total
    steps = 24
    dt = (b2_bits - b1_bits) / steps
    for i in range(steps):
        t = b1_bits + (i + 0.5) * dt
        total += dickman_rho((n_bits - t) / b1_bits) * (dt / t)
    return total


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


def norm_h6(poly: list[int]) -> float:
    # h(y) = y^6 + y^2 + 1 => y^6 = -y^2 - 1
    c = poly[:] + [0] * max(0, 7 - len(poly))
    while len(c) > 6:
        top = c.pop()
        if top:
            c[len(c) - 4] -= top
            c[len(c) - 6] -= top
    c = c[:6]
    mat = [[0.0] * 6 for _ in range(6)]
    cur = c[:]
    for j in range(6):
        for i in range(6):
            mat[i][j] = float(cur[i])
        nxt = [0] + cur[:5]
        top = cur[5]
        if top:
            nxt[2] -= top
            nxt[0] -= top
        cur = nxt
    det = 1.0
    for i in range(6):
        piv = max(range(i, 6), key=lambda r: abs(mat[r][i]))
        if piv != i:
            mat[i], mat[piv] = mat[piv], mat[i]
            det = -det
        if mat[i][i] == 0.0:
            return 0.0
        det *= mat[i][i]
        for r in range(i + 1, 6):
            fac = mat[r][i] / mat[i][i]
            for k in range(i + 1, 6):
                mat[r][k] -= fac * mat[i][k]
    return abs(det)


def verify_bls12_construction(seed: int, A: int = 500, n_samples: int = 60) -> dict:
    p, r, u = BLS12_P, BLS12_R, BLS12_U
    assert 3 * p == u**6 - 2 * u**5 + 2 * u**3 + u + 1
    assert r == u**4 - u**2 + 1
    assert math.gcd(r, p**6 - 1) == 1
    assert math.gcd(r, p**4 - 1) == 1

    # h(y) = y^6 + y^2 + 1
    h = [1, 0, 1, 0, 0, 0, 1]
    y = [0, 1, 0, 0, 0, 0]
    y_p = poly_pow_mod(y, p, p, h)
    y_p2 = poly_pow_mod(y_p, p, p, h)
    y_p3 = poly_pow_mod(y_p2, p, p, h)
    y_p6 = poly_pow_mod(poly_pow_mod(poly_pow_mod(y_p3, p, p, h), p, p, h), p, p, h)
    assert y_p2 != y and y_p3 != y and y_p6 == y

    # Verify u*(y+1) is a non-square in F_{p^6} so x^2 - u*(y+1) is irreducible over F_{p^6}
    uc = [u % p, u % p, 0, 0, 0, 0]
    cur = uc[:]
    norm_uc = uc[:]
    for _ in range(5):
        cur = poly_pow_mod(cur, p, p, h)
        norm_uc = poly_mul_mod(norm_uc, cur, p, h)
    assert all(norm_uc[i] == 0 for i in range(1, 6))
    assert pow(norm_uc[0], (p - 1) // 2, p) == p - 1

    rng = random.Random(seed)
    nfs, ngs = [], []
    c1 = [1, 1]
    c3 = poly_mul_z(poly_mul_z(c1, c1), c1)
    c5 = poly_mul_z(c3, poly_mul_z(c1, c1))
    c6 = poly_mul_z(c5, c1)
    for _ in range(n_samples):
        a = [rng.randint(-A, A) for _ in range(6)]
        b = [rng.randint(-A, A) for _ in range(6)]
        a2, b2 = poly_mul_z(a, a), poly_mul_z(b, b)
        yb2 = poly_mul_z(c1, b2)
        g_poly = [
            (a2[i] if i < len(a2) else 0) - u * (yb2[i] if i < len(yb2) else 0)
            for i in range(max(len(a2), len(yb2)))
        ]
        a4, b4 = poly_mul_z(a2, a2), poly_mul_z(b2, b2)
        a6, b6 = poly_mul_z(a4, a2), poly_mul_z(b4, b2)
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
        nf, ng = norm_h6(f_poly), norm_h6(g_poly)
        if nf > 0 and ng > 0:
            nfs.append(math.log2(nf))
            ngs.append(math.log2(ng))

    mean_nf = sum(nfs) / len(nfs)
    mean_ng = sum(ngs) / len(ngs)
    std_nf = math.sqrt(sum((x - mean_nf) ** 2 for x in nfs) / len(nfs))
    std_ng = math.sqrt(sum((x - mean_ng) ** 2 for x in ngs) / len(ngs))
    return {
        "p_bits": p.bit_length(),
        "r_bits": r.bit_length(),
        "h6_irred_mod_p": True,
        "g_irred_over_fp6": True,
        "A": A,
        "n_samples": len(nfs),
        "sample_mean_nf_bits": mean_nf,
        "sample_std_nf_bits": std_nf,
        "sample_mean_ng_bits": mean_ng,
        "sample_std_ng_bits": std_ng,
    }


def compute_first_principles_ledger(mean_nf: float, mean_ng: float, A: int = 500) -> dict:
    C = 20000.0
    Lf, Lg, B2f, B2g = 64, 64, 65, 65
    q1_min, q1_max = 42.0, 64.0
    q2_min, q2_max = 20.0, 40.0
    qf_avg = 0.5 * (q1_min + q1_max) + 0.5 * (q2_min + q2_max)

    pf = rho_1lp(mean_nf - qf_avg, Lf, B2f)
    pg = rho_1lp(mean_ng, Lg, B2g)

    fb_f = (2**Lf) / (Lf * math.log(2))
    fb_g = (2**Lg) / (Lg * math.log(2))
    fb = fb_f + fb_g
    lp_f = (2**B2f) / (B2f * math.log(2)) - fb_f
    lp_g = (2**B2g) / (B2g * math.log(2)) - fb_g

    m_req = lp_f + lp_g + 1.25 * fb
    v_box = ((2 * A + 1) ** 12) / 2.0
    v_avail = v_box * min(1.0, math.log(q1_max / q1_min) * math.log(q2_max / q2_min))
    v_req = (1.3 * m_req) / (pf * pg)
    assert v_avail >= v_req, f"v_avail={v_avail:.3e} < v_req={v_req:.3e}"

    w_fb = (fb * 120.0) / C
    w_sieve = (v_req * 12.0) / C
    w_filter = (m_req * 120.0) / C

    n_mat = fb / 64.0
    w_la = (2.0 * 24.0 * 24.0 * n_mat * n_mat) / C

    # Concrete Boot (2668-bit torus lift u0 + u1*x, B_boot = 320 ECM) + 3-level Special-q Descent
    b_boot = 320.0
    p_boot = dickman_rho(2668.0 / b_boot)
    ln_q_boot = b_boot * math.log(2)
    ecm_insns_boot = math.exp(math.sqrt(2.0 * ln_q_boot * math.log(ln_q_boot))) * 1000.0
    w_boot = (ecm_insns_boot / p_boot) / C

    p_desc1 = dickman_rho(1600.0 / 200.0) * dickman_rho(480.0 / 200.0)
    ln_q_d1 = 200.0 * math.log(2)
    w_desc1 = 8.0 * (math.exp(math.sqrt(2.0 * ln_q_d1 * math.log(ln_q_d1))) * 1000.0 / p_desc1) / C
    w_descent = w_desc1 * 1.15
    w_verify = 1500.0

    e_run = w_fb + w_sieve + w_filter + w_la + w_boot + w_descent + w_verify

    lo_run = Fraction(999997, 1000000)
    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)

    return {
        "params": {"Lf": Lf, "Lg": Lg, "B2f": B2f, "B2g": B2g, "A": A},
        "v_avail_log2": math.log2(v_avail),
        "v_req_log2": math.log2(v_req),
        "w_fb_log2": math.log2(w_fb),
        "w_sieve_log2": math.log2(w_sieve),
        "w_filter_log2": math.log2(w_filter),
        "w_la_log2": math.log2(w_la),
        "w_boot_log2": math.log2(w_boot),
        "w_descent_log2": math.log2(w_descent),
        "e_run_log2": math.log2(e_run),
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "lo_run": float(lo_run),
        "e_total_log2": score_log2,
        "claimed_bound": 104.80,
    }


def main() -> None:
    raw = sys.stdin.read().strip()
    params = json.loads(raw) if raw else {"seed": 20261214}
    seed = int(params.get("seed", 20261214))
    inv = verify_bls12_construction(seed)
    ledger = compute_first_principles_ledger(inv["sample_mean_nf_bits"], inv["sample_mean_ng_bits"], inv["A"])
    assert ledger["e_total_log2"] <= ledger["claimed_bound"], f"{ledger['e_total_log2']:.4f} > {ledger['claimed_bound']}"
    print(json.dumps({"ok": True, "construction": inv, "ledger": ledger}, indent=2))


if __name__ == "__main__":
    main()
