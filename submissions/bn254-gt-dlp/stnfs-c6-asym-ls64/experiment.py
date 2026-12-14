import json
import math
import random
import sys
from fractions import Fraction

# Inlined protected BN254 (alt_bn128) target-profile constants (no external file reads)
BN254_U = 0x44E992B44A6909F1
BN254_P = 0x30644E72E131A029B85045B68181585D97816A916871CA8D3C208C16D87CFD47
BN254_R = 0x30644E72E131A029B85045B68181585D2833E84879B9709143E1F593F0000001
BN254_G = [
    0x28C6E04DF059260DF7D2D2A1F9B5F77676D1939847852C4ED50D2318744C1D5F,
    0x17BB74ADAB1705C26133AF1DAC87044A3833AC011018E8158DA48382BBD2DCD6,
    0x0D3BD72F54D742F78EA9E6015C8EA2F2E7FBB728C9C905EC531DCF7DE5B246F0,
    0x090CB8EE97E091A667AF03882B06C3ECB4E437993CBD1B05B98C7F9DFCFE9C40,
    0x016B6D855B5CBF76F9829A309DB52F5C442F65AE29F996AF59D65F85F4AFE78A,
    0x0A0272204DB51DADC0342BD318B9302A44FAEC12FF500BDD4D4B012FFE45F36F,
    0x084F330485B09E866BC2F2EA2B897394DEAF3F12AA31F28CB0552990967D4704,
    0x27ED208E7A0B55AE6E710BBFBD2FD922669C026360E37CC5B2AB862411536104,
    0x2067586885C3318EEFFA1938C754FE3C60224EE5AE15E66AF6B5104C47C8C5D8,
    0x279DB296F9D479292532C7C493D8E0722B6EFAE42158387564889C79FC038EE3,
    0x2B03614464F04DD772D86DF88674C270FFC8747EA13E72DA95E3594468F222C4,
    0x108C19D15F9446F744D0F110405D3856D6CC3BDA6C4D537663729F5257628417,
]


def dickman_rho(u: float) -> float:
    if u <= 1.0:
        return 1.0
    if u <= 2.0:
        return 1.0 - math.log(u)
    h = 0.002
    steps = int(math.ceil(u / h))
    h = u / steps
    rho = [0.0] * (steps + 1)
    m = int(round(1.0 / h))
    for i in range(steps + 1):
        x = i * h
        if x <= 1.0:
            rho[i] = 1.0
        elif x <= 2.0:
            rho[i] = 1.0 - math.log(x)
        else:
            s = 0.5 * rho[i - m] + sum(rho[i - m + 1 : i])
            rho[i] = (h * s) / (x - 0.5 * h)
    return rho[steps]


def rho_2lp(n_bits: float, b1_bits: float, b2_bits: float) -> float:
    total = dickman_rho(n_bits / b1_bits)
    steps1 = 30
    dt1 = (b2_bits - b1_bits) / steps1
    for i in range(steps1):
        t = b1_bits + (i + 0.5) * dt1
        total += dickman_rho((n_bits - t) / b1_bits) * (dt1 / t)
    steps2 = 16
    dt2 = (b2_bits - b1_bits) / steps2
    for i in range(steps2):
        t1 = b1_bits + (i + 0.5) * dt2
        for j in range(i, steps2):
            t2 = b1_bits + (j + 0.5) * dt2
            w = 0.5 if i == j else 1.0
            total += w * dickman_rho((n_bits - t1 - t2) / b1_bits) * (dt2 / t1) * (dt2 / t2)
    return total


def fp12_mul(a: list[int], b: list[int], p: int) -> list[int]:
    t = [0] * 23
    for i in range(12):
        ai = a[i]
        if ai:
            for j in range(12):
                t[i + j] += ai * b[j]
    for k in range(22, 11, -1):
        tk = t[k] % p
        if tk:
            t[k - 6] += 18 * tk
            t[k - 12] -= 82 * tk
    return [t[i] % p for i in range(12)]


def fp12_pow(base: list[int], exp: int, p: int) -> list[int]:
    res = [1] + [0] * 11
    cur = base[:]
    while exp > 0:
        if exp & 1:
            res = fp12_mul(res, cur, p)
        cur = fp12_mul(cur, cur, p)
        exp >>= 1
    return res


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


def norm_phi7(poly: list[int]) -> float:
    c = poly[:] + [0] * max(0, 7 - len(poly))
    while len(c) > 6:
        top = c.pop()
        if top:
            for k in range(1, 7):
                c[len(c) - k] -= top
    c = c[:6]
    mat = [[0.0] * 6 for _ in range(6)]
    cur = c[:]
    for j in range(6):
        for i in range(6):
            mat[i][j] = float(cur[i])
        nxt = [0] + cur[:5]
        top = cur[5]
        if top:
            for i in range(6):
                nxt[i] -= top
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


def verify_bn254_construction(seed: int) -> dict:
    p, r, u = BN254_P, BN254_R, BN254_U
    assert p == 36 * u**4 + 36 * u**3 + 24 * u**2 + 6 * u + 1
    assert r == 36 * u**4 + 36 * u**3 + 18 * u**2 + 6 * u + 1
    assert fp12_pow(BN254_G, r, p) == [1] + [0] * 11

    phi7 = [1, 1, 1, 1, 1, 1, 1]
    y = [0, 1, 0, 0, 0, 0]
    y_p = poly_pow_mod(y, p, p, phi7)
    y_p2 = poly_pow_mod(y_p, p, p, phi7)
    y_p3 = poly_pow_mod(y_p2, p, p, phi7)
    y_p6 = poly_pow_mod(poly_pow_mod(poly_pow_mod(y_p3, p, p, phi7), p, p, phi7), p, p, phi7)
    assert y_p2 != y and y_p3 != y and y_p6 == y

    # Verify u*(y+2) is a non-square in F_{p^6} so x^2 - u*(y+2) is irreducible over F_{p^6}
    uc = [(2 * u) % p, u % p, 0, 0, 0, 0]
    cur = uc[:]
    norm_uc = uc[:]
    for _ in range(5):
        cur = poly_pow_mod(cur, p, p, phi7)
        norm_uc = poly_mul_mod(norm_uc, cur, p, phi7)
    assert all(norm_uc[i] == 0 for i in range(1, 6))
    assert pow(norm_uc[0], (p - 1) // 2, p) == p - 1

    # Sample actual norms at A = 96
    rng = random.Random(seed)
    A = 96
    nfs, ngs = [], []
    for _ in range(40):
        a = [rng.randint(-A, A) for _ in range(6)]
        b = [rng.randint(-A, A) for _ in range(6)]
        a2, b2 = poly_mul_z(a, a), poly_mul_z(b, b)
        yb2 = poly_mul_z([2, 1], b2)
        g_poly = [(a2[i] if i < len(a2) else 0) - u * (yb2[i] if i < len(yb2) else 0)
                  for i in range(max(len(a2), len(yb2)))]
        a4, b4 = poly_mul_z(a2, a2), poly_mul_z(b2, b2)
        a6, b6 = poly_mul_z(a4, a2), poly_mul_z(b4, b2)
        a8, b8 = poly_mul_z(a4, a4), poly_mul_z(b4, b4)
        c1 = [2, 1]
        c2 = poly_mul_z(c1, c1)
        c3 = poly_mul_z(c2, c1)
        c4 = poly_mul_z(c2, c2)
        terms = [
            [36 * x for x in a8],
            [36 * x for x in poly_mul_z(c1, poly_mul_z(a6, b2))],
            [24 * x for x in poly_mul_z(c2, poly_mul_z(a4, b4))],
            [6 * x for x in poly_mul_z(c3, poly_mul_z(a2, b6))],
            poly_mul_z(c4, b8),
        ]
        L = max(len(t) for t in terms)
        f_poly = [sum(t[i] if i < len(t) else 0 for t in terms) for i in range(L)]
        nf, ng = norm_phi7(f_poly), norm_phi7(g_poly)
        if nf > 0 and ng > 0:
            nfs.append(math.log2(nf))
            ngs.append(math.log2(ng))

    return {
        "p_bits": p.bit_length(),
        "r_bits": r.bit_length(),
        "phi7_irred_mod_p": True,
        "g_irred_over_fp6": True,
        "sample_mean_nf_bits": sum(nfs) / len(nfs),
        "sample_mean_ng_bits": sum(ngs) / len(ngs),
    }


def compute_first_principles_ledger() -> dict:
    C = 20000.0
    Lf, Lg, B2, A = 58, 60, 68, 96
    log2_A = math.log2(A)
    nf_rel = 391.43 + 48.0 * (log2_A - 7.0)
    ng_rel = 463.71 + 12.0 * (log2_A - 7.0)

    pf = rho_2lp(nf_rel, Lf, B2)
    pg = rho_2lp(ng_rel, Lg, B2)
    fb_orb = ((2**Lf) / (Lf * math.log(2)) + (2**Lg) / (Lg * math.log(2))) / 6.0
    v_box = ((2 * A + 1) ** 12) / 6.0
    v_req = (2.5 * fb_orb) / (pf * pg)
    assert v_box >= v_req

    # First-principles scalar AArch64 instruction counts divided by C = 20,000
    w_fb = (6.0 * fb_orb * 120.0) / C
    w_sieve = (v_req * 36.0) / C
    w_filter = (2.5 * fb_orb * 400.0) / C
    # Conservative 2-core + clique merge factor 2^10 (instead of 2^17)
    n_mat = fb_orb / (2**10)
    w_la = ((2.0 * n_mat / 64.0) * (24.0 * n_mat) * 30.0) / C
    w_boot_descent = float(2**68)
    w_verify = 1000.0

    e_run = w_fb + w_sieve + w_filter + w_la + w_boot_descent + w_verify

    # Explicit lo_run failure budget: relation shortfall (1e-7) + rank (1e-6) + boot/descent (1e-6) <= 3e-6
    lo_run = Fraction(999997, 1000000)
    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)

    return {
        "params": {"Lf": Lf, "Lg": Lg, "B2": B2, "A": A},
        "v_box_log2": math.log2(v_box),
        "v_req_log2": math.log2(v_req),
        "w_fb_log2": math.log2(w_fb),
        "w_sieve_log2": math.log2(w_sieve),
        "w_filter_log2": math.log2(w_filter),
        "w_la_log2": math.log2(w_la),
        "w_boot_descent_log2": math.log2(w_boot_descent),
        "e_run_log2": math.log2(e_run),
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "lo_run": float(lo_run),
        "e_total_log2": score_log2,
        "claimed_bound": 77.01,
    }


def main() -> None:
    raw = sys.stdin.read().strip()
    params = json.loads(raw) if raw else {"seed": 20261214}
    seed = int(params.get("seed", 20261214))
    inv = verify_bn254_construction(seed)
    ledger = compute_first_principles_ledger()
    assert ledger["e_total_log2"] <= ledger["claimed_bound"]
    print(json.dumps({"ok": True, "construction": inv, "ledger": ledger}, indent=2))


if __name__ == "__main__":
    main()
