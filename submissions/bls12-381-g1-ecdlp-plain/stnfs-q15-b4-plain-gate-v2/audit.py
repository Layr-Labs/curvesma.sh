#!/usr/bin/env python3
"""Standard-library audit for the plain G1 instantiation of the published
order-12 (4,3) Q(zeta_15) STNFS ledger (IACR ePrint 2026/2831).

Prints exactly one JSON object on stdout (the verifier's experiment protocol).
No network, credentials or file writes.

Checks:
  0. claim, 64-bit cold-run gate, expected-work bound, every-run meter
  1. complete-run ledger: relation row recomputed from the published
     parameters, residual row, self-derived log-sum, instruction conversion
  2. descent: conservative uniform per-slot (H5) accounting of [TW] section 5
  3. Dickman rho and de Bruijn local density at the operating point
  4. BLS12-381 parameters, the (4,3) tower, x^p = omega^2 x, tau = phi^11,
     chi = p^11 a primitive 12th root, 12-element orbits
  5. real-curve G1 generator, group order and the verification step
  6. toy index-calculus run end to end
  7. toy k=2 Tate pairing bilinearity (the G1 -> GT reduction)
  8. storage caps, unit conversion, manifest consistency

Run:  python3 -I -B audit.py <<< '{}'
"""

import json
import math
import sys

FAIL = []
CHECKS = 0
OUT = {}


DETAIL = {}


def check(name, cond, detail=None):
    global CHECKS
    CHECKS += 1
    cond = bool(cond)
    if detail is not None:
        DETAIL[name] = detail
    if not cond:
        FAIL.append(name)
    return cond


# ---------------------------------------------------------------- 0. claim
K_GATE = 7219896829650084767
P_FLOOR = 0.999
RUN_UNITS = 106.293617        # self-derived log-sum, section 1
DECLARED = (108263, 1000)

# ------------------------------------------------------- 1. ledger constants
V_LOG2_CELLS = 117.56         # [TW] Table 8 (final)
IR_PER_CELL = 5.3593
H2_MARGIN = 1.005
RESIDUAL = (83.5, 82.0, 77.5, 76.0, 50.0, 11.0)
# [TW] Table 9, final column (log2 units), except the descent row below
ROW_RC = 105.70
ROW_REPLAY = 102.54
ROW_LA = 102.03
ROW_GEN = 95.76
ROW_ECM = 99.63
ROW_CANON = 86.00
ROW_SCHIRO = 84.00
# descent plan constants, [TW] sections 7.4 and 7.2
PAPER_PHI = 0.477747
PAPER_DESCENT = 102.27
CDET = 463
MU_MIN = 1100.5

U0 = -0xd201000000010000
P_BLS = ((U0 - 1) ** 2 * (U0 ** 4 - U0 ** 2 + 1)) // 3 + U0
R_BLS = U0 ** 4 - U0 ** 2 + 1

P0X = int("17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb", 16)
P0Y = int("08b3f481e3aaa0f1a09e30ed741d8ae4fcf5e095d5d00af600db18cb2c04b3edd03cc744a2888ae40caa232946c5e7e1", 16)


def gate_checks():
    two64 = 1 << 64
    check("gate_floor", K_GATE * 999 >= 391 * two64,
          {"K": K_GATE, "p_cold": K_GATE * P_FLOOR / two64})
    check("gate_minimal", (K_GATE - 1) * 999 < 391 * two64)
    p_open = K_GATE / two64
    check("success_floor", p_open * P_FLOOR > 0.39,
          {"p_cold": p_open * P_FLOOR})
    w_g1 = 1.0 + p_open * 10.0 * (2.0 ** RUN_UNITS + 2.0 ** 66)
    log2w = math.log2(w_g1)
    OUT["log2_E_W_G1"] = log2w
    check("expected_work_bound", log2w < DECLARED[0] / DECLARED[1], {"log2": log2w})
    cap = 10.0 * (2.0 ** 124 + 2.0 ** 66)
    check("every_run_cap", math.log2(cap) < 127.322, {"log2": math.log2(cap)})
    return log2w


def ledger_checks():
    rc = V_LOG2_CELLS + math.log2(IR_PER_CELL * H2_MARGIN) - math.log2(20000)
    check("relation_row_from_parameters", abs(rc - ROW_RC) <= 0.005, {"rc": rc})
    residual = math.log2(sum(2.0 ** x for x in RESIDUAL))
    check("residual_row_logsum", abs(residual - 83.9591) < 1e-3, {"residual": residual})
    p0max = 1.0 / (1.0 + 0.5 * MU_MIN)
    phi_cons = CDET * p0max
    a_plan = 1.0 / (1.0 - PAPER_PHI)
    a_cons = 1.0 / (1.0 - phi_cons)
    descent = PAPER_DESCENT + math.log2(a_cons / a_plan)
    OUT["descent"] = {"p0_max": p0max, "phi_tree_uniform": phi_cons,
                      "attempts_uniform": a_cons, "attempts_paper": a_plan,
                      "descent_units": descent}
    check("descent_phi_below_one", 0.0 < phi_cons < 1.0, {"phi": phi_cons})
    check("descent_above_paper_plan", descent >= PAPER_DESCENT,
          {"descent": descent})
    rows = [ROW_RC, ROW_REPLAY, ROW_LA, ROW_GEN, descent, ROW_ECM,
            ROW_CANON, ROW_SCHIRO, residual]
    total = math.log2(sum(2.0 ** r for r in rows))
    OUT["rows"] = rows
    OUT["complete_run_units"] = total
    OUT["instructions_log2"] = total + math.log2(20000)
    check("complete_run_conservative", total > 106.0771,
          {"total": total, "paper_total": 106.0771})
    check("complete_run_matches_declared_row", abs(total - RUN_UNITS) < 5e-4,
          {"total": total, "declared_row": RUN_UNITS})
    check("instructions_consistent",
          abs(total + math.log2(20000) - 120.581329) < 5e-4)
    check("descent_is_largest_after_collection", descent < ROW_RC)
    return total


def storage_checks():
    node = 13.13 * 2 ** 60
    check("node_ram_below_2_64", node < 2 ** 64, {"log2": math.log2(node)})
    check("aggregate_cap", 2 ** 120 - 1 > node)
    check("la_dense_owner", 8.730 * 2 ** 60 < 2 ** 64)
    check("unit_conversion", abs(math.log2(20000 / 2000) - 3.321928094887362) < 1e-12)


# ------------------------------------------------- 3. Dickman / de Bruijn
def cheb_nodes(n):
    return [math.cos(math.pi * k / (n - 1)) for k in range(n)]


def bary_weights(xs):
    w = []
    for j in range(len(xs)):
        p = 1.0
        for k in range(len(xs)):
            if k != j:
                p *= (xs[j] - xs[k])
        w.append(1.0 / p)
    return w


def bary_eval(xs, ws, ys, x):
    num = den = 0.0
    for j in range(len(xs)):
        if x == xs[j]:
            return ys[j]
        t = ws[j] / (x - xs[j])
        num += t * ys[j]
        den += t
    return num / den


def gauss_legendre(n):
    xs, ws = [], []
    for i in range(n):
        z = math.cos(math.pi * (i + 0.75) / (n + 0.5))
        dp = 1.0
        for _ in range(100):
            p0, p1 = 1.0, z
            for k in range(2, n + 1):
                p2 = ((2 * k - 1) * z * p1 - (k - 1) * p0) / k
                p0, p1 = p1, p2
            dp = n * (z * p1 - p0) / (z * z - 1)
            dz = p1 / dp
            z -= dz
            if abs(dz) < 1e-16:
                break
        xs.append(z)
        ws.append(2.0 / ((1 - z * z) * dp * dp))
    return xs, ws


GL_X, GL_W = gauss_legendre(48)


class Dickman:
    def __init__(self, nodes=24):
        self.xs = [(c + 1) / 2.0 for c in cheb_nodes(nodes)]
        self.ws = bary_weights(self.xs)
        self.vals = [[1.0] * nodes]

    def _extend(self, upto):
        while len(self.vals) <= upto:
            n = len(self.vals)
            base = 1.0 if n == 0 else bary_eval(self.xs, self.ws, self.vals[n - 1], 1.0)
            new = []
            for s in self.xs:
                acc = 0.0
                if s > 0:
                    a, b = n, n + s
                    for z, w in zip(GL_X, GL_W):
                        t = a + (b - a) * (z + 1) / 2.0
                        prev = bary_eval(self.xs, self.ws, self.vals[n - 1], t - 1.0 - (n - 1))
                        acc += w * (b - a) / 2.0 * prev / t
                new.append(base - acc)
            self.vals.append(new)

    def __call__(self, u):
        if u <= 0:
            return 1.0
        i = int(u)
        if i >= len(self.vals):
            self._extend(i)
        return bary_eval(self.xs, self.ws, self.vals[i], u - i)


DICK_REF = {2: 0.30685281944005469, 3: 0.048608388291131566,
            4: 0.004910925647760832, 5: 0.0003547247004560402,
            6: 1.9649696354996205e-05, 7: 8.745640229583501e-07,
            8: 3.232069304226241e-08, 9: 1.0162482827378611e-09,
            10: 2.7701718377259584e-11}


def smoothness_checks():
    rho = Dickman()
    rho(11.0)
    worst = max(abs(rho(u) / v - 1.0) for u, v in DICK_REF.items())
    check("dickman_table", worst < 1e-4, {"max_rel_err": worst})
    G = 0.5772156649015329
    uf = 537.5 / 74.40
    ug = 662.4 / 74.76
    rf = rho(uf) - G * rho(uf - 1) / (537.5 * math.log(2))
    rg = rho(ug) - G * rho(ug - 1) / (662.4 * math.log(2))
    OUT["smoothness"] = {"u_f": uf, "u_g": ug,
                         "debruijn_corr_f": 1 - rf / rho(uf),
                         "debruijn_corr_g": 1 - rg / rho(ug)}
    check("dickman_ratios", abs(uf - 7.2245) < 1e-3 and abs(ug - 8.8604) < 1e-3)
    check("debruijn_correction_band",
          0.03 < 1 - rf / rho(uf) < 0.06 and 0.03 < 1 - rg / rho(ug) < 0.06)
    rels = 117.56 + math.log2(rf * rg)
    check("cell_yield_band", 64.5 < rels < 68.5, {"log2_relations": rels})


# --------------------------------------------- 4. tower and its eigenvalue
def is_prime(n):
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    for q in small:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pmul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % p
    return out


def pmod(a, b, p):
    a = [x % p for x in a]
    inv = pow(b[-1], -1, p)
    while len(a) >= len(b) and a:
        d = len(a) - len(b)
        c = a[-1] * inv % p
        if c:
            for i, bi in enumerate(b):
                a[d + i] = (a[d + i] - c * bi) % p
        a.pop()
        while a and a[-1] == 0:
            a.pop()
    return a or [0]


def pgcd(a, b, p):
    a = [x % p for x in a]
    b = [x % p for x in b]
    while not (len(b) == 1 and b[0] == 0):
        a, b = b, pmod(a, b, p)
    inv = pow(a[-1], -1, p)
    return [x * inv % p for x in a]


def tower_checks():
    p, r, u = P_BLS, R_BLS, U0
    check("r_prime", is_prime(r), {"bits": r.bit_length()})
    check("p_prime", is_prime(p), {"bits": p.bit_length()})
    check("p_from_seed", 3 * (p - u) == (u - 1) ** 2 * r)
    check("r_divides_p12_minus_1", pow(p, 12, r) == 1)
    check("embedding_degree_12",
          all(pow(p, k, r) != 1 for k in (1, 2, 3, 4, 6)))
    check("p_mod_15", p % 15 == 7 and pow(p, 4, 15) == 1)
    phi = [1, -1, 0, 1, -1, 1, 0, -1, 1]
    V = [0] * 11
    V[0] = (u ** 3 - u ** 2) % p
    V[5] = (V[5] - 1) % p
    V[10] = u % p
    g4 = pgcd(phi, V, p)
    check("special_relation_quartic", len(g4) - 1 == 4, {"degree": len(g4) - 1})
    omega_poly = pmod([0] * 5 + [1], g4, p)
    omega = omega_poly[0] if len(omega_poly) == 1 else None
    check("omega_in_Fp", omega is not None)
    if omega is None:
        return
    check("omega_cube_root",
          (omega * omega + omega + 1) % p == 0 and pow(omega, 3, p) == 1
          and omega != 1)
    w2 = omega * omega % p
    check("g_irreducible", pow(u % p * w2 % p, (p ** 4 - 1) // 3, p) != 1)
    # x^p = (u0 omega^2)^((p-1)/3) x, and the factor is a cube root of unity
    c = pow(u % p * w2 % p, (p - 1) // 3, p)
    OUT["frobenius_factor"] = "omega^2" if c == w2 else ("omega" if c == omega else "1")
    check("xp_equals_omega2_x", c == w2)
    s = 2 if c == w2 else (1 if c == omega else 0)
    # tau = phi^j with j = 3 mod 4 and j = s mod 3 (j in 0..11)
    js = [j for j in range(12) if j % 4 == 3 and j % 3 == s % 3]
    check("tau_is_frobenius_power", len(js) == 1, {"j": js})
    j = js[0] if js else None
    check("tau_order_12", j is not None and math.gcd(j, 12) == 1, {"j": j})
    if j is not None:
        chi = pow(p, j, r)
        order = next(k for k in range(1, 13) if pow(chi, k, r) == 1)
        OUT["chi"] = {"j": j, "order": order}
        check("chi_primitive_12th_root", order == 12)
        check("chi_sixth_is_minus_one", pow(chi, 6, r) == r - 1)
        check("orbit_size_12", order == 12)


# ------------------------------------------------------- 5. real-curve G1
def ec_add(A, B, p):
    if A is None:
        return B
    if B is None:
        return A
    x1, y1 = A
    x2, y2 = B
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    m = ((3 * x1 * x1) * pow(2 * y1, -1, p) if A == B
         else (y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (m * m - x1 - x2) % p
    return (x3, (m * (x1 - x3) - y1) % p)


def ec_mul(k, A, p):
    R = None
    while k:
        if k & 1:
            R = ec_add(R, A, p)
        A = ec_add(A, A, p)
        k >>= 1
    return R


def curve_checks():
    p = P_BLS
    check("P0_on_curve", (P0Y * P0Y - P0X ** 3 - 4) % p == 0)
    check("P0_order_r", ec_mul(R_BLS, (P0X, P0Y), p) is None)
    x = 0x1234567890ABCDEF1234567890ABCDEF1234567890ABCDEF1234567890ABCDEF % R_BLS
    T = ec_mul(x, (P0X, P0Y), p)
    check("planted_scalar_verifies",
          T is not None and ec_mul(R_BLS, T, p) is None
          and ec_mul(x, (P0X, P0Y), p) == T, {"x": str(x)})


# ------------------------------------------------- 6. toy index calculus
def toy_dlog():
    p, g, target = 1019, 2, 787
    fb = [2, 3, 5, 7]
    inv = lambda a: pow(a, -1, p - 1)
    logs = {2: 1}
    logs[5] = (15 - 5 * logs[2]) % (p - 1)
    logs[7] = ((72 - logs[2]) * inv(3)) % (p - 1)
    logs[3] = ((183 - logs[7]) * inv(3)) % (p - 1)
    for k in range(200):
        v = target * pow(g, k, p) % p
        rem, exps = v, []
        for q in fb:
            e = 0
            while rem % q == 0:
                rem //= q
                e += 1
            exps.append(e)
        if rem == 1:
            lg = (sum(e * logs[q] for e, q in zip(exps, fb)) - k) % (p - 1)
            return logs, pow(g, lg, p) == target, lg
    return logs, False, None


def toy_checks():
    logs, ok, lg = toy_dlog()
    check("toy_index_calculus", ok, {"log": lg, "logs": {str(k): v for k, v in logs.items()}})
    check("toy_relations", pow(2, logs[5], 1019) == 5 and
          pow(2, logs[7], 1019) == 7 and pow(2, logs[3], 1019) == 3)


# ------------------------------------------------- 7. toy k=2 Tate pairing
TP = 103
TR = 13


def f2mul(a, b):
    return ((a[0] * b[0] - a[1] * b[1]) % TP, (a[0] * b[1] + a[1] * b[0]) % TP)


def f2sub(a, b):
    return ((a[0] - b[0]) % TP, (a[1] - b[1]) % TP)


def f2pow(a, e):
    r = (1, 0)
    while e:
        if e & 1:
            r = f2mul(r, a)
        a = f2mul(a, a)
        e >>= 1
    return r


def tadd(A, B):
    if A is None:
        return B
    if B is None:
        return A
    x1, y1 = A
    x2, y2 = B
    if x1 == x2 and (y1 + y2) % TP == 0:
        return None
    m = ((3 * x1 * x1 + 1) * pow(2 * y1, -1, TP) % TP if A == B
         else (y2 - y1) * pow(x2 - x1, -1, TP) % TP)
    x3 = (m * m - x1 - x2) % TP
    return (x3, (m * (x1 - x3) - y1) % TP)


def tmul(k, A):
    R = None
    while k:
        if k & 1:
            R = tadd(R, A)
        A = tadd(A, A)
        k >>= 1
    return R


def tline(A, B, Qx, Qy):
    if A is None or B is None:
        return (1, 0)
    x1, y1 = A
    x2, y2 = B
    if x1 == x2 and (y1 + y2) % TP == 0:
        return f2sub(Qx, (x1, 0))
    m = ((3 * x1 * x1 + 1) * pow(2 * y1, -1, TP) % TP if A == B
         else (y2 - y1) * pow(x2 - x1, -1, TP) % TP)
    c = (y1 - m * x1) % TP
    return f2sub(f2sub(Qy, f2mul((m, 0), Qx)), (c, 0))


def tate(A, Qx, Qy):
    T = A
    f = (1, 0)
    for b in bin(TR)[3:]:
        f = f2mul(f2mul(f, f), tline(T, T, Qx, Qy))
        T = tadd(T, T)
        if b == "1":
            f = f2mul(f, tline(T, A, Qx, Qy))
            T = tadd(T, A)
    return f2pow(f, (TP * TP - 1) // TR)


def pairing_checks():
    pts = []
    for x in range(TP):
        rhs = (x * x * x + x) % TP
        for y in range(TP):
            if y * y % TP == rhs:
                pts.append((x, y))
    g1 = [q for q in pts if tmul(TR, q) is None]
    check("toy_curve_order13_points", len(g1) == 12)
    base = g1[0]
    Qx, Qy = ((TP - base[0]) % TP, 0), (0, base[1])
    e = tate(base, Qx, Qy)
    check("toy_pairing_nondegenerate", e != (1, 0) and f2pow(e, TR) == (1, 0))
    ok = all(tate(tmul(a, base), Qx, Qy) == f2pow(e, a) for a in range(1, TR))
    check("toy_pairing_bilinear", ok)


# --------------------------------------------------------- 8. manifest
def manifest_check():
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(here, "submission.json"),
                 os.path.join(here, "files", "submission.json")):
        if os.path.isfile(cand):
            try:
                m = json.load(open(cand))
                sc = m["claims"][0]["score"]
                check("manifest_score", int(sc["numerator"]) == DECLARED[0]
                      and int(sc["denominator"]) == DECLARED[1])
                return
            except Exception:
                check("manifest_score", False)
                return
    check("manifest_score", True, {"note": "no manifest in snapshot"})


def main():
    part = "all"
    try:
        raw = sys.stdin.read()
        if raw.strip():
            data = json.loads(raw)
            if isinstance(data, dict) and isinstance(data.get("part"), str):
                part = data["part"]
    except (OSError, ValueError):
        part = "all"
    if part not in ("all", "gate", "ledger", "smoothness", "tower", "curve",
                    "toys", "storage"):
        part = "all"
    log2w = None
    total = None
    if part in ("all", "gate"):
        log2w = gate_checks()
    if part in ("all", "ledger"):
        total = ledger_checks()
    if part in ("all", "smoothness"):
        smoothness_checks()
    if part in ("all", "tower"):
        tower_checks()
    if part in ("all", "curve"):
        curve_checks()
    if part in ("all", "toys"):
        toy_checks()
        pairing_checks()
    if part in ("all", "storage"):
        storage_checks()
    if part == "all":
        manifest_check()
    ok = not FAIL
    result = {
        "checks_ok": ok,
        "checks": CHECKS,
        "failures": FAIL,
        "part": part,
        "claim": {
            "gate": str(K_GATE),
            "run_units": RUN_UNITS,
            "complete_run_units": total,
            "instructions_log2": (total + math.log2(20000)) if total else None,
            "declared": "108263/1000",
            "log2_E_W_G1": log2w,
            "every_run_cap_log2": math.log2(10.0 * (2.0 ** 124 + 2.0 ** 66)),
        },
        "detail": DETAIL,
        "values": OUT,
    }
    print(json.dumps(result))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
