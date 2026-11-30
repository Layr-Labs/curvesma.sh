"""Evidence for rho6-canonical-class-walk (stdlib only, deterministic per seed).

Three parts, all reported in one JSON object on stdout:

1. certificate: recomputes the submitted production cost bound from the
   constants in proof.md with exact integers / 90-digit decimals and checks
   that the submitted time_log2 is an upper bound on log2(total work).
2. production: algebraic checks on the real secp256k1 parameters (beta,
   lambda, six-element class canonicalisation, coefficient tracking through
   ordinary steps and a doubling escape).
3. toy: the complete algorithm (canonical class walk, n-adding steps,
   distinguished points, fruitless-cycle detection and doubling escape,
   trail cap, collision solving and verification) on a small prime-order
   j=0 curve y^2 = x^3 + 7, plus fruitless-cycle rate measurements.

Toy results are evidence only at toy scale. They do not establish
production-scale behaviour, costs or memory.
"""
import json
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


def on_curve(P, b, p):
    return P is None or (P[1] * P[1] - P[0] ** 3 - b) % p == 0


def cube_roots(m):
    """Nontrivial cube root of unity modulo prime m (m = 1 mod 3)."""
    g = 2
    while True:
        z = pow(g, (m - 1) // 3, m)
        if z != 1:
            return z
        g += 1


class Curve:
    def __init__(self, p, b, r, G):
        self.p, self.b, self.r, self.G = p, b, r, G
        beta = cube_roots(p)
        lam = cube_roots(r)
        if mul(lam, G, p) != (beta * G[0] % p, G[1]):
            lam = lam * lam % r
        assert mul(lam, G, p) == (beta * G[0] % p, G[1])
        self.beta, self.lam = beta, lam
        # sigma scalars for (i, sign): canonical point = sigma * input point
        self.sig = {(i, s): (s * pow(lam, i, r)) % r for i in range(3) for s in (1, -1)}

    def canon(self, P):
        """Canonical representative of the class {+-zeta^i P}.

        x-part: the least integer among x, beta*x, beta^2*x = -x - beta*x;
        y-part: the even one of y, p - y.  Returns (point, sigma) with
        point = [sigma] P, sigma in {+-lambda^i}.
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


# ---------------------------------------------------------------- certificate

R_SECP = 0xfffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141
P_SECP = 0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffefffffc2f
G_SECP = (0x79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798,
          0x483ada7726a3c4655da4fbfc0e1108a8fd17b448a68554199c47d08ffb10d4b8)
CLAIM = Fraction(127573547, 1000000)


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
    W, D, DBITS = 2 ** 12, 2 ** 37, 32
    R1 = -(-k * 100 // (99 * W))            # rounds so that 0.99 * W * R1 >= k
    S = W * (R1 + D)                         # ordinary step slots
    X_max = -(-S // 2 ** 14)                 # escape doublings cap
    E_max = 2 * (S >> DBITS) + 2 + 2 ** 13   # trail-end (DP/abandon/restart) cap
    step_units = Fraction(1000 + 750, 1000)  # reference op + 750 instructions
    comp = {
        "ordinary_steps": step_units * S,
        "escape_doublings": 3 * X_max,
        "trail_ends": E_max * (2 ** 12 + 3),
        "collision_rewalks": 2 ** 48,
        "table_precompute": 2 ** 28,
        "setup": 2 ** 20,
        "verification_output": 2 ** 13,
    }
    T = sum(comp.values())
    pre = comp["table_precompute"] + comp["setup"]
    mem = 2 * E_max * 112 + 2 ** 16 * 128 + W * 512 + 2 ** 20
    lgT = lg(T)
    claim_dec = Decimal(CLAIM.numerator) / CLAIM.denominator
    return {
        "N_classes_log2": float(lg(N)),
        "k_fresh_visits": k, "k_log2": float(lg(k)),
        "rounds_R1": R1, "S_step_slots_log2": float(lg(S)),
        "X_max_log2": float(lg(X_max)), "E_max_log2": float(lg(E_max)),
        "components_log2": {n: float(lg(v)) for n, v in comp.items()},
        "total_units_log2_40dp": str(+lgT)[:44],
        "claim": f"{CLAIM.numerator}/{CLAIM.denominator}",
        "claim_upper_bounds_total": claim_dec >= lgT,
        "claim_margin_bits": float(claim_dec - lgT),
        "preprocessing_log2": float(lg(pre)),
        "memory_bytes_log2": float(lg(mem)),
        "collision_prob_at_k_under_H1": float(1 - (-(Decimal(k) ** 2) / (2 * kappa ** 2 * N)).exp()),
    }


# ---------------------------------------------------------------- production

def production_checks(rng):
    C = Curve(P_SECP, 7, R_SECP, G_SECP)
    p, r = C.p, C.r
    out = {"beta_cubed_is_1": pow(C.beta, 3, p) == 1 and C.beta != 1,
           "lambda_cubed_is_1": pow(C.lam, 3, r) == 1 and C.lam != 1,
           "lambda_G_equals_betaGx_Gy": mul(C.lam, C.G, p) == (C.beta * C.G[0] % p, C.G[1]),
           "beta2x_equals_minus_x_minus_betax": True,
           "r_mod_6": r % 6, "p_mod_3": p % 3}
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
    # coefficient tracking through 24 ordinary steps and one doubling escape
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


class Walker:
    """The production algorithm with toy constants (one curve, one secret)."""

    def __init__(self, C, Q, rng, n, dbits, W, w, L, tmax):
        self.C, self.Q, self.rng = C, Q, rng
        self.n, self.ibits, self.dmask = n, n.bit_length() - 1, (1 << dbits) - 1
        self.W, self.w, self.L, self.tmax = W, w, L, tmax
        p, r = C.p, C.r
        bits = r.bit_length()
        self.G2, self.Q2 = doublings(C.G, bits, p), doublings(Q, bits, p)
        while True:
            self.cj = [rng.randrange(r) for _ in range(n)]
            self.dj = [rng.randrange(r) for _ in range(n)]
            self.A = [combo(self.cj[j], self.dj[j], self.G2, self.Q2, p) for j in range(n)]
            if all(P is not None for P in self.A):
                break
        self.stats = {"cycle_events": {}, "escape_steps": 0, "abandoned": 0,
                      "exceptional": 0, "dps": 0, "useless_collisions": 0}

    def is_dp(self, P):
        return (P[0] >> self.ibits) & self.dmask == 0

    def step(self, R, a=None, b=None):
        """One ordinary step; returns (R', a', b') or None on exceptional add."""
        j = R[0] & (self.n - 1)
        Aj = self.A[j]
        if Aj[0] == R[0]:
            return None
        S, sig = self.C.canon(add(R, Aj, self.C.p))
        if a is None:
            return S, None, None
        r = self.C.r
        return S, (a + self.cj[j]) * sig % r, (b + self.dj[j]) * sig % r

    def escape(self, R, ell, a=None, b=None):
        """Walk the detected cycle once, double its least-x point."""
        best = (R, a, b)
        cur = (R, a, b)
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

    def trail(self, R, t, cp, a=None, b=None):
        """Advance a trail by one transition; shared by search and re-walk.

        Returns (R, t, cp, a, b, event) with event in
        {None, 'dp', 'abandon', 'exceptional'} and the number of step slots used.
        """
        nxt = self.step(R, a, b)
        if nxt is None:
            return R, t, cp, a, b, "exceptional", 1
        R, a, b = nxt
        t += 1
        used = 1
        ph = t % self.w
        if ph == 0:
            cp = R[0]
        elif ph <= self.L and R[0] == cp:
            ev = self.stats["cycle_events"]
            ev[ph] = ev.get(ph, 0) + 1
            R, a, b = self.escape(R, ph, a, b)
            used += ph
            self.stats["escape_steps"] += ph
            t += 1
            cp = None
        if self.is_dp(R):
            return R, t, cp, a, b, "dp", used
        if t > self.tmax:
            return R, t, cp, a, b, "abandon", used
        return R, t, cp, a, b, None, used

    def new_start(self):
        C, r = self.C, self.C.r
        while True:
            a0, b0 = self.rng.randrange(r), self.rng.randrange(1, r)
            P = combo(a0, b0, self.G2, self.Q2, C.p)
            if P is not None:
                R, sig = C.canon(P)
                return R, (a0, b0), a0 * sig % r, b0 * sig % r

    def rewalk(self, start):
        R, a, b = start["R0"], start["a"], start["b"]
        t, cp = 0, R[0]
        while True:
            R, t, cp, a, b, ev, _ = self.trail(R, t, cp, a, b)
            if ev == "dp":
                return R, a, b
            if ev is not None:
                raise AssertionError("re-walk diverged")


def toy_instance(rng, n, dbits, W, w, L, tmax_mult, kq, slot_cap):
    C = TOY
    secret = rng.randrange(C.r)
    Q = mul(secret, C.G, C.p)
    if Q is None:
        return {"secret_zero": True, "solved": True, "correct": True}
    wk = Walker(C, Q, rng, n, dbits, W, w, L, tmax_mult << dbits)
    walks = []
    trail_id = 0

    def fresh_walk():
        nonlocal trail_id
        R0, ab0, a, b = wk.new_start()
        trail_id += 1
        return {"R": R0, "t": 0, "cp": R0[0], "id": trail_id,
                "start": {"R0": R0, "a": a, "b": b}}

    walks = [fresh_walk() for _ in range(W)]
    visited = {}
    for wlk in walks:
        visited.setdefault(wlk["R"][0], wlk["id"])
    dp_table = {}
    fresh = 0
    first_collision = None
    slots = 0
    result = {"solved": False}
    while slots < slot_cap and not result["solved"]:
        for wi in range(W):
            wlk = walks[wi]
            R, t, cp, _, _, ev, used = wk.trail(wlk["R"], wlk["t"], wlk["cp"])
            slots += used
            wlk["R"], wlk["t"], wlk["cp"] = R, t, cp
            owner = visited.get(R[0])
            if owner is None:
                visited[R[0]] = wlk["id"]
                fresh += 1
            elif owner != wlk["id"] and first_collision is None:
                first_collision = fresh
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
                        result = {"solved": True, "correct": x == secret and mul(x, C.G, C.p) == Q}
                        break
                else:
                    dp_table[R[0]] = {"id": wlk["id"], "start": wlk["start"]}
                walks[wi] = fresh_walk()
            elif ev == "abandon":
                wk.stats["abandoned"] += 1
                walks[wi] = fresh_walk()
            elif ev == "exceptional":
                wk.stats["exceptional"] += 1
                walks[wi] = fresh_walk()
    result.update({"first_collision_fresh": first_collision, "fresh_at_end": fresh,
                   "slots": slots, "stats": wk.stats,
                   "collision_le_k": {q: (first_collision is not None and first_collision <= k)
                                      for q, k in kq.items()}})
    return result


def cycle_rates(rng, n, steps, w, L):
    """Single long walk without DPs: fruitless-cycle entry rate vs 1/(6n)."""
    C = TOY
    Q = mul(rng.randrange(1, C.r), C.G, C.p)
    wk = Walker(C, Q, rng, n, 1, 1, w, L, 1 << 60)
    wk.is_dp = lambda P: False
    R, _, _, _ = wk.new_start()
    t, cp, slots = 0, R[0], 0
    while slots < steps:
        R, t, cp, _, _, ev, used = wk.trail(R, t, cp)
        slots += used
        if ev == "exceptional":
            R, _, _, _ = wk.new_start()
    events = wk.stats["cycle_events"]
    tot = sum(events.values())
    return {"n": n, "slots": slots, "events_by_length": {str(k): v for k, v in sorted(events.items())},
            "events_per_slot": tot / slots, "predicted_2cycle_rate_1_over_6n": 1 / (6 * n),
            "escape_slots_fraction": wk.stats["escape_steps"] / slots}


def main():
    cfg = json.load(sys.stdin)
    rng = random.Random(cfg["seed"])
    out = {"certificate": certificate(), "production": production_checks(rng)}
    C = TOY
    Ntoy = (C.r - 1) // 6 + 1
    import math
    kq = {f"{q:.1f}": math.ceil(math.sqrt(-2 * Ntoy * math.log(1 - q))) for q in (0.2, 0.4, 0.6, 0.8)}
    inst = [toy_instance(rng, 1024, 5, 8, 8, 6, 64, kq, 60000) for _ in range(cfg["instances"])]
    m = len(inst)
    firsts = [i["first_collision_fresh"] for i in inst if i["first_collision_fresh"] is not None]
    agg = {"curve": {"p": C.p, "b": C.b, "r": C.r, "G": C.G, "classes_N": Ntoy},
           "params": {"n": 1024, "dp_bits": 5, "walks": 8, "w": 8, "L": 6, "tmax": 64 << 5},
           "instances": m,
           "solved": sum(i["solved"] for i in inst),
           "solved_correct": sum(i.get("correct", False) for i in inst),
           "useless_collisions": sum(i["stats"]["useless_collisions"] for i in inst),
           "abandoned_trails": sum(i["stats"]["abandoned"] for i in inst),
           "exceptional_adds": sum(i["stats"]["exceptional"] for i in inst),
           "cycle_events": sum(sum(i["stats"]["cycle_events"].values()) for i in inst),
           "escape_slots": sum(i["stats"]["escape_steps"] for i in inst),
           "total_slots": sum(i["slots"] for i in inst),
           "mean_first_collision_fresh": sum(firsts) / len(firsts),
           "predicted_mean_sqrt_pi_N_over_2": math.sqrt(math.pi * Ntoy / 2),
           "first_collision_cdf": {q: {"k": k, "empirical": sum(i["collision_le_k"][q] for i in inst) / m,
                                       "random_mapping": float(q)} for q, k in kq.items()}}
    out["toy"] = agg
    out["cycle_rates"] = [cycle_rates(rng, n, cfg["cycle_steps"], 8, 6) for n in (16, 64)]
    out["all_checks_pass"] = (out["certificate"]["claim_upper_bounds_total"]
                              and all(v for k, v in out["production"].items()
                                      if isinstance(v, bool))
                              and agg["solved_correct"] == agg["solved"])
    out["scope"] = ("certificate is exact arithmetic on proof.md constants; production checks are "
                    "algebraic only; toy runs are evidence at toy scale only")
    print(json.dumps(out, default=str))


if __name__ == "__main__":
    main()
