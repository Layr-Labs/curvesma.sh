"""Evidence for rho6-canonical-class-walk-v2 (stdlib only, deterministic per seed).

Four parts, all reported in one JSON object on stdout:

1. certificate: recomputes the submitted production cost bound from the
   constants in proof.md with exact integers and 90-digit decimals and checks
   that the submitted time_log2 upper-bounds log2(total work). Also recomputes
   the failure-probability budget of proof.md section 4 from the stated rates.
2. production: algebraic checks on the real secp256k1 parameters (beta,
   lambda, six-element class canonicalisation, coefficient tracking through
   ordinary transitions and a doubling escape).
3. toy: the complete v2 algorithm (canonical class walk, distinguished points,
   checkpoint cycle detection with doubling escape, distinct-state trail
   counter u = t - w*e with hard cap, bounded coin sampling, collision re-walk,
   solving and verification) on a small prime-order curve y^2 = x^3 + 7. It
   also checks the counter invariant "distinct states in the trail >= u" and
   "repeats <= w per escape" on every trail.
4. cycle_rates: fruitless-cycle entry rates at n = 16, 64, 256, 1024, compared
   with 1/(6n), to show the scaling used by H3.

Toy results are evidence only at toy scale. They do not establish
production-scale behaviour, costs or memory.
"""
import json
import math
import random
import sys
from decimal import Decimal, getcontext, ROUND_CEILING
from fractions import Fraction

# ---------------------------------------------------------------- arithmetic


def inv(a, m):
    return pow(a, -1, m)


def add(P, Q, p):
    """Complete affine addition (None = infinity); used for setup/toy."""
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0]:
        if (P[1] + Q[1]) % p == 0:
            return None
        lam = 3 * P[0] * P[0] * inv(2 * P[1], p) % p
    else:
        lam = (Q[1] - P[1]) * inv(Q[0] - P[0], p) % p
    x = (lam * lam - P[0] - Q[0]) % p
    return (x, (lam * (P[0] - x) - P[1]) % p)


def mul(k, P, p):
    R = None
    while k:
        if k & 1:
            R = add(R, P, p)
        P = add(P, P, p)
        k >>= 1
    return R


def doublings(P, bits, p):
    out = []
    for _ in range(bits):
        out.append(P)
        P = add(P, P, p)
    return out


def combo(c, d, G2, Q2, p):
    """[c]G + [d]Q from precomputed power-of-two multiples (toy speed-up)."""
    R = None
    i = 0
    while c or d:
        if c & 1:
            R = add(R, G2[i], p)
        if d & 1:
            R = add(R, Q2[i], p)
        c >>= 1
        d >>= 1
        i += 1
    return R


def cube_root_of_unity(m):
    g = 2
    while True:
        z = pow(g, (m - 1) // 3, m)
        if z != 1:
            return z
        g += 1


class Curve:
    def __init__(self, p, b, r, G):
        self.p, self.b, self.r, self.G = p, b, r, G
        beta = cube_root_of_unity(p)
        lam = cube_root_of_unity(r)
        if mul(lam, G, p) != (beta * G[0] % p, G[1]):
            lam = lam * lam % r
        assert mul(lam, G, p) == (beta * G[0] % p, G[1])
        self.beta, self.lam = beta, lam
        self.sig = {(i, s): (s * pow(lam, i, r)) % r for i in range(3) for s in (1, -1)}

    def canon(self, P):
        """Canonical class representative: least of x, beta*x, -x-beta*x; even y.

        Returns (point, sigma) with point = [sigma] P, sigma in {+-lambda^i}.
        """
        p = self.p
        x, y = P
        x1 = self.beta * x % p
        x2 = (-x - x1) % p
        i, xm = 0, x
        if x1 < xm:
            i, xm = 1, x1
        if x2 < xm:
            i, xm = 2, x2
        s = 1
        if y & 1:
            y, s = p - y, -1
        return (xm, y), self.sig[(i, s)]


def bounded_scalar(rng, r, bits, attempts=2):
    """Rejection sampling with a hard cap; None means abort (failure)."""
    for _ in range(attempts):
        v = rng.getrandbits(bits)
        if v < r:
            return v
    return None


# ---------------------------------------------------------------- certificate

R_SECP = 0xfffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141
P_SECP = 0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffefffffc2f
G_SECP = (0x79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798,
          0x483ada7726a3c4655da4fbfc0e1108a8fd17b448a68554199c47d08ffb10d4b8)
CLAIM = Fraction(127579019, 1000000)


def certificate():
    getcontext().prec = 90
    L2 = Decimal(2).ln()

    def lg(v):
        v = Fraction(v)
        return (Decimal(v.numerator).ln() - Decimal(v.denominator).ln()) / L2

    N = (R_SECP - 1) // 6 + 1
    kappa = Decimal(102) / 100
    c = 2 * (Decimal(5) / 3).ln()          # exp(-k^2/(2 kappa^2 N)) = 3/5
    k = int((kappa * (c * N).sqrt()).to_integral_value(rounding=ROUND_CEILING))
    W, D = 2 ** 12, 2 ** 38
    R1 = -(-k * 100 // (99 * W))            # 0.99 * W * R1 >= k
    S = W * (R1 + D)                         # lockstep slots in the round schedule
    B = Fraction(7, 4) * S * (1 + Fraction(1, 256))   # unified work budget (units)
    comp = {
        "budget_B": B,
        "last_operation_overrun": 2 ** 12 + 5,
        "collision_rewalks": 2 ** 54,
        "table_precompute": 2 ** 32,
        "setup": 2 ** 20,
        "verification_output": 2 ** 13,
    }
    T = sum(comp.values())
    pre = comp["table_precompute"] + comp["setup"]
    starts_max = int(B // 2 ** 12) + W
    mem_worst = starts_max * 136 + 2 ** 20 * 128 + W * 512 + 2 ** 20
    theta = Fraction(1, 2 ** 32)
    mem_expected = int(S * theta * Fraction(1025, 1024) + W) * 136 + 2 ** 20 * 128 + W * 512 + 2 ** 20
    lgT = lg(T)
    claim_dec = Decimal(CLAIM.numerator) / CLAIM.denominator
    # failure budget (proof.md section 4), using only the stated rates
    rho_det, rho_undet, rho_loop = 2.0 ** -21, 2.0 ** -64, 2.0 ** -64
    waste_rate = rho_det * 44 + rho_undet * (2 ** 38 + 2 ** 12) + rho_loop * 14 * 2 ** 40
    f_waste = waste_rate / 0.01
    overhead_rate = 1.25 * rho_det + (2 ** 12 + 5) * 2.0 ** -32 * (1 + 2 ** -10)
    f_budget = overhead_rate / (1.75 / 256)
    # proof.md 4.4: two visits x (a) long-u, (b) many-escape, (c) trap/loop
    # trails, plus path terms (d) no DP in 2^37 distinct, (e) trap on path,
    # (f) round overrun of the D tail.
    slots_per_trail = 13 * 2 ** 40
    f_a = 2 * (2.0 ** -32 * (1 + 2 ** -10)) * math.exp(-32) * slots_per_trail
    f_b = 2 * rho_det * slots_per_trail / 2 ** 33
    f_c = 2 * (rho_undet + rho_loop) * slots_per_trail
    f_d = math.exp(-32)
    f_e = 2 ** 38 * (rho_undet + rho_loop)
    f_f = (2 ** 38 * rho_det) / (2 ** 37 / 44)
    f_detect = f_a + f_b + f_c + f_d + f_e + f_f
    f_misc = 2.0 ** -60
    p_success = 0.40 - f_waste - f_budget - f_detect - f_misc
    return {
        "N_classes_log2": float(lg(N)),
        "k_fresh_visits": k, "k_log2": float(lg(k)),
        "rounds_R1": R1, "S_slots_log2": float(lg(S)),
        "components_log2": {n: float(lg(v)) for n, v in comp.items()},
        "total_units_log2_40dp": str(+lgT)[:44],
        "claim": f"{CLAIM.numerator}/{CLAIM.denominator}",
        "claim_upper_bounds_total": claim_dec >= lgT,
        "claim_margin_bits": float(claim_dec - lgT),
        "preprocessing_log2": float(lg(pre)),
        "memory_worst_case_bytes_log2": float(lg(mem_worst)),
        "memory_expected_bytes_log2": float(lg(mem_expected)),
        "collision_prob_at_k_under_H1": float(1 - (-(Decimal(k) ** 2) / (2 * kappa ** 2 * N)).exp()),
        "failure_budget": {"waste_markov": f_waste, "budget_markov": f_budget,
                           "detection": f_detect,
                           "detection_terms": {"a_long_u": f_a, "b_many_escapes": f_b,
                                               "c_trap_or_loop_trail": f_c, "d_no_dp_on_path": f_d,
                                               "e_trap_on_path": f_e, "f_tail_rounds": f_f},
                           "misc": f_misc,
                           "success_lower_bound": p_success,
                           "success_ge_0_39": p_success >= 0.39},
    }


# ---------------------------------------------------------------- production

def production_checks(rng):
    C = Curve(P_SECP, 7, R_SECP, G_SECP)
    p, r = C.p, C.r
    out = {"beta_cubed_is_1": pow(C.beta, 3, p) == 1 and C.beta != 1,
           "lambda_cubed_is_1": pow(C.lam, 3, r) == 1 and C.lam != 1,
           "lambda_G_equals_betaGx_Gy": mul(C.lam, C.G, p) == (C.beta * C.G[0] % p, C.G[1]),
           "beta2x_equals_minus_x_minus_betax": True,
           "r_mod_6": r % 6, "p_mod_3": p % 3,
           "rejection_prob_per_256bit_draw_log2": math.log2((2 ** 256 - r) / 2 ** 256)}
    inv_ok = canon_ok = sigma_ok = True
    for _ in range(3):
        s = rng.randrange(1, r)
        P = mul(s, C.G, p)
        x, y = P
        if (C.beta * C.beta * x - (-x - C.beta * x)) % p:
            out["beta2x_equals_minus_x_minus_betax"] = False
        ref, sig = C.canon(P)
        if mul(sig * s % r, C.G, p) != ref:
            sigma_ok = False
        for i in range(3):
            for sign in (1, -1):
                Pv = (pow(C.beta, i, p) * x % p, sign * y % p)
                if mul(pow(C.lam, i, r) * sign * s % r, C.G, p) != Pv:
                    inv_ok = False
                if C.canon(Pv)[0] != ref:
                    canon_ok = False
    out.update({"six_variants_are_lambda_multiples": inv_ok,
                "canonical_rep_class_invariant": canon_ok,
                "canonical_sigma_tracks_scalar": sigma_ok})
    x = rng.randrange(1, r)
    Q = mul(x, C.G, p)
    n = 16
    cj = [rng.randrange(r) for _ in range(n)]
    dj = [rng.randrange(r) for _ in range(n)]
    A = [add(mul(cj[j], C.G, p), mul(dj[j], Q, p), p) for j in range(n)]
    a, b = rng.randrange(r), rng.randrange(1, r)
    R, sig = C.canon(add(mul(a, C.G, p), mul(b, Q, p), p))
    a, b = a * sig % r, b * sig % r
    for step in range(25):
        if step == 12:
            R, sig = C.canon(add(R, R, p))
            a, b = 2 * a * sig % r, 2 * b * sig % r
            continue
        j = R[0] & (n - 1)
        R, sig = C.canon(add(R, A[j], p))
        a, b = (a + cj[j]) * sig % r, (b + dj[j]) * sig % r
    out["coefficient_tracking_25_steps"] = add(mul(a, C.G, p), mul(b, Q, p), p) == R
    return out


# ---------------------------------------------------------------- toy model

TOY = Curve(191402479, 7, 191423413, (62985812, 102761491))


class Abort(Exception):
    pass


class Walker:
    """The v2 algorithm with toy constants (one curve, one secret)."""

    def __init__(self, C, Q, rng, n, dbits, w, L, tmax, hard):
        self.C, self.Q, self.rng = C, Q, rng
        self.n, self.ibits, self.dmask = n, n.bit_length() - 1, (1 << dbits) - 1
        self.w, self.L, self.tmax, self.hard = w, L, tmax, hard
        p, r = C.p, C.r
        self.bits = r.bit_length()
        self.G2, self.Q2 = doublings(C.G, self.bits, p), doublings(Q, self.bits, p)
        self.cj, self.dj, self.A = [], [], []
        for _ in range(n):
            c, d = self.scalar(), self.scalar()
            P = combo(c, d, self.G2, self.Q2, p)
            if P is None:
                raise Abort("table identity")
            self.cj.append(c)
            self.dj.append(d)
            self.A.append(P)
        self.stats = {"cycle_events": {}, "escape_slots": 0, "abandoned_u": 0,
                      "abandoned_hard": 0, "exceptional": 0, "dps": 0,
                      "useless_collisions": 0, "trails_checked": 0,
                      "counter_invariant_violations": 0, "repeat_bound_violations": 0}

    def scalar(self):
        # production cap: 2 draws (failure <= 2^-256); toy r is 28 bits with
        # rejection rate ~0.29, so the toy cap is 64 draws (failure <= 2^-115).
        v = bounded_scalar(self.rng, self.C.r, self.bits, attempts=64)
        if v is None:
            raise Abort("sampler cap")
        return v

    def is_dp(self, P):
        return (P[0] >> self.ibits) & self.dmask == 0

    def step(self, R, a=None, b=None):
        j = R[0] & (self.n - 1)
        Aj = self.A[j]
        if Aj[0] == R[0]:
            raise Abort("exceptional addition")
        S, sig = self.C.canon(add(R, Aj, self.C.p))
        if a is None:
            return S, None, None
        r = self.C.r
        return S, (a + self.cj[j]) * sig % r, (b + self.dj[j]) * sig % r

    def escape(self, R, ell, a=None, b=None):
        best = cur = (R, a, b)
        for _ in range(ell - 1):
            cur = self.step(*cur)
            if cur[0][0] < best[0][0]:
                best = cur
        Rm, am, bm = best
        D, sig = self.C.canon(add(Rm, Rm, self.C.p))
        if am is None:
            return D, None, None
        r = self.C.r
        return D, 2 * am * sig % r, 2 * bm * sig % r

    def trail(self, st, a=None, b=None):
        """One t-increment of a trail. st = [R, t, e, cp]. Returns (event, slots)."""
        R, t, e, cp = st
        R, a, b = self.step(R, a, b)
        t += 1
        slots = 1
        ph = t % self.w
        if ph == 0:
            cp = R[0]
        elif ph <= self.L and cp is not None and R[0] == cp:
            ev = self.stats["cycle_events"]
            ev[ph] = ev.get(ph, 0) + 1
            R, a, b = self.escape(R, ph, a, b)   # ph-1 re-walk slots + 1 doubling
            slots += ph
            self.stats["escape_slots"] += ph
            e += 1
            cp = None
        st[0], st[1], st[2], st[3] = R, t, e, cp
        if self.is_dp(R):
            return "dp", slots, a, b
        if t - self.w * e > self.tmax:
            return "abandon_u", slots, a, b
        if t > self.hard:
            return "abandon_hard", slots, a, b
        return None, slots, a, b

    def new_start(self):
        a0, b0 = self.scalar(), self.scalar()
        if b0 == 0:
            raise Abort("b = 0")
        P = combo(a0, b0, self.G2, self.Q2, self.C.p)
        if P is None:
            raise Abort("start identity")
        R, sig = self.C.canon(P)
        return R, a0 * sig % self.C.r, b0 * sig % self.C.r

    def rewalk(self, start):
        R, a, b = start
        st = [R, 0, 0, R[0]]
        while True:
            ev, _, a, b = self.trail(st, a, b)
            if ev == "dp":
                return st[0], a, b
            if ev is not None:
                raise AssertionError("re-walk diverged")


def toy_instance(rng, n, dbits, W, w, L, tmax, hard, kq, slot_cap):
    C = TOY
    secret = rng.randrange(C.r)
    Q = mul(secret, C.G, C.p)
    if Q is None:
        return {"solved": True, "correct": True, "first_collision_fresh": None, "slots": 0,
                "stats": {}, "collision_le_k": {q: False for q in kq}, "aborted": None}
    try:
        wk = Walker(C, Q, rng, n, dbits, w, L, tmax, hard)
    except Abort as exc:
        return {"solved": False, "aborted": str(exc), "first_collision_fresh": None,
                "slots": 0, "stats": {}, "collision_le_k": {q: False for q in kq}}
    trail_id = 0
    walks = []

    def fresh_walk():
        nonlocal trail_id
        R0, a, b = wk.new_start()
        trail_id += 1
        return {"st": [R0, 0, 0, R0[0]], "id": trail_id, "start": (R0, a, b),
                "seen": {R0[0]}}

    visited, dp_table = {}, {}
    fresh, slots, first_collision = 0, 0, None
    result = {"solved": False, "aborted": None}

    def close_trail(wlk):
        # counter invariant: distinct states >= u = t - w*e (absent intra-trail
        # coincidences), and t - distinct <= w*e (repeats per escape <= w).
        R, t, e, _ = wlk["st"]
        wk.stats["trails_checked"] += 1
        distinct = len(wlk["seen"]) - 1   # states after the start
        if distinct < t - w * e:
            wk.stats["counter_invariant_violations"] += 1
        if t - distinct > w * e:
            wk.stats["repeat_bound_violations"] += 1

    try:
        walks = [fresh_walk() for _ in range(W)]
        for wlk in walks:
            visited.setdefault(wlk["st"][0][0], wlk["id"])
        while slots < slot_cap and not result["solved"]:
            for wi in range(W):
                wlk = walks[wi]
                ev, used, _, _ = wk.trail(wlk["st"])
                slots += used
                R = wlk["st"][0]
                wlk["seen"].add(R[0])
                owner = visited.get(R[0])
                if owner is None:
                    visited[R[0]] = wlk["id"]
                    fresh += 1
                elif owner != wlk["id"] and first_collision is None:
                    first_collision = fresh
                if ev is None:
                    continue
                close_trail(wlk)
                if ev == "dp":
                    wk.stats["dps"] += 1
                    prev = dp_table.get(R[0])
                    if prev is not None and prev["id"] != wlk["id"]:
                        R1, a1, b1 = wk.rewalk(prev["start"])
                        R2, a2, b2 = wk.rewalk(wlk["start"])
                        assert R1 == R2 == R
                        if (b1 - b2) % C.r == 0:
                            wk.stats["useless_collisions"] += 1
                        else:
                            x = (a2 - a1) * inv(b1 - b2, C.r) % C.r
                            result = {"solved": True, "aborted": None,
                                      "correct": x == secret and mul(x, C.G, C.p) == Q}
                            break
                    else:
                        dp_table[R[0]] = {"id": wlk["id"], "start": wlk["start"]}
                else:
                    wk.stats[ev] += 1
                walks[wi] = fresh_walk()
    except Abort as exc:
        result = {"solved": False, "aborted": str(exc)}
    result.update({"first_collision_fresh": first_collision, "slots": slots, "stats": wk.stats,
                   "collision_le_k": {q: (first_collision is not None and first_collision <= k)
                                      for q, k in kq.items()}})
    return result


def cycle_rates(rng, n, steps, w, L):
    """Walks without DPs, restarted every 1024 slots (far below sqrt(N), so
    the toy walk never closes its own rho cycle): fruitless-cycle entry rate
    per slot vs 1/(6n)."""
    C = TOY
    Q = mul(rng.randrange(1, C.r), C.G, C.p)
    wk = Walker(C, Q, rng, n, 1, w, L, 1 << 60, 1 << 60)
    wk.is_dp = lambda P: False
    slots = 0
    while slots < steps:
        R, _, _ = wk.new_start()
        st = [R, 0, 0, R[0]]
        seg = 0
        while seg < 1024:
            _, used, _, _ = wk.trail(st)
            seg += used
        slots += seg
    events = wk.stats["cycle_events"]
    tot = sum(events.values())
    two = events.get(2, 0)
    return {"n": n, "slots": slots, "events_by_length": {str(k): v for k, v in sorted(events.items())},
            "events_per_slot": tot / slots, "two_cycles_per_slot": two / slots,
            "predicted_2cycle_rate_1_over_6n": 1 / (6 * n),
            "ratio_two_cycle_to_prediction": (two / slots) * 6 * n,
            "escape_slots_fraction": wk.stats["escape_slots"] / slots}


def main():
    cfg = json.load(sys.stdin)
    rng = random.Random(cfg["seed"])
    out = {"certificate": certificate(), "production": production_checks(rng)}
    C = TOY
    Ntoy = (C.r - 1) // 6 + 1
    kq = {f"{q:.1f}": math.ceil(math.sqrt(-2 * Ntoy * math.log(1 - q))) for q in (0.2, 0.4, 0.6, 0.8)}
    n, dbits, W, w, L = 1024, 5, 8, 8, 6
    tmax, hard = 64 << dbits, 256 << dbits
    inst = [toy_instance(rng, n, dbits, W, w, L, tmax, hard, kq, 60000) for _ in range(cfg["instances"])]
    m = len(inst)
    firsts = [i["first_collision_fresh"] for i in inst if i["first_collision_fresh"] is not None]

    def tot(key):
        return sum(i["stats"].get(key, 0) for i in inst)

    agg = {"curve": {"p": C.p, "b": C.b, "r": C.r, "G": C.G, "classes_N": Ntoy},
           "params": {"n": n, "dp_bits": dbits, "walks": W, "w": w, "L": L,
                      "tmax_distinct": tmax, "hard_cap_t": hard},
           "instances": m,
           "solved": sum(i["solved"] for i in inst),
           "solved_correct": sum(i.get("correct", False) for i in inst),
           "aborted": [i["aborted"] for i in inst if i["aborted"]],
           "useless_collisions": tot("useless_collisions"),
           "abandoned_u": tot("abandoned_u"), "abandoned_hard": tot("abandoned_hard"),
           "cycle_events": sum(sum(i["stats"].get("cycle_events", {}).values()) for i in inst),
           "escape_slots": tot("escape_slots"),
           "trails_checked": tot("trails_checked"),
           "counter_invariant_violations": tot("counter_invariant_violations"),
           "repeat_bound_violations": tot("repeat_bound_violations"),
           "total_slots": sum(i["slots"] for i in inst),
           "mean_first_collision_fresh": sum(firsts) / len(firsts),
           "predicted_mean_sqrt_pi_N_over_2": math.sqrt(math.pi * Ntoy / 2),
           "first_collision_cdf": {q: {"k": k, "empirical": sum(i["collision_le_k"][q] for i in inst) / m,
                                       "random_mapping": float(q)} for q, k in kq.items()}}
    out["toy"] = agg
    out["cycle_rates"] = [cycle_rates(rng, nn, cfg["cycle_steps"] * f, 8, 6)
                          for nn, f in ((16, 1), (64, 1), (256, 2), (1024, 4))]
    out["all_checks_pass"] = (out["certificate"]["claim_upper_bounds_total"]
                              and out["certificate"]["failure_budget"]["success_ge_0_39"]
                              and all(v for v in out["production"].values() if isinstance(v, bool))
                              and agg["solved_correct"] == agg["solved"]
                              and agg["counter_invariant_violations"] == 0
                              and agg["repeat_bound_violations"] == 0)
    out["scope"] = ("certificate is exact arithmetic on proof.md constants; production checks are "
                    "algebraic only; toy runs are evidence at toy scale only")
    print(json.dumps(out, default=str))


if __name__ == "__main__":
    main()
