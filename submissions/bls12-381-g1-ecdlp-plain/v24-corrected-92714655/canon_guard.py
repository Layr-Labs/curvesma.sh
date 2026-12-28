"""Canonical <p input guard API (clean-room reference implementation).

Contract: every Fp coordinate passed to a native/emulated kernel is a
6-limb little-endian unsigned 384-bit integer in [0, P). The guard performs an
exact 6-limb subtraction chain against P; final carry C=1 iff x >= P.
Rejection must leave the kernel uncalled and the output buffer untouched.
Native AArch64 wrapper ABI: status in x0 (0 accepted, 1 rejected).
"""
from fractions import Fraction

P_HEX = "1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab"
P = int(P_HEX, 16)
MASK64 = (1 << 64) - 1
LIMBS = 6


def limbs_of(x):
    if not (0 <= x < (1 << 384)):
        raise ValueError("integer outside 384-bit limb domain")
    return [(x >> (64 * i)) & MASK64 for i in range(LIMBS)]


def int_of_limbs(limbs):
    if len(limbs) != LIMBS:
        raise ValueError("need exactly 6 limbs")
    v = 0
    for i, l in enumerate(limbs):
        if not (0 <= l <= MASK64):
            raise ValueError("limb outside u64")
        v |= l << (64 * i)
    return v


P_LIMBS = limbs_of(P)
HALF_P = (P - 1) // 2


def canon_check_limbs(coords, ncoords=None, p_limbs=P_LIMBS):
    """Exact 6-limb unsigned compare against P.

    coords is a flat sequence of 6*ncoords u64 limbs. Returns 0 iff every
    coordinate is < P, else 1. This is a reference model of canon_check_w8.
    """
    if ncoords is None:
        ncoords = len(coords) // LIMBS
    if len(coords) != LIMBS * ncoords:
        raise ValueError("coordinate buffer length mismatch")
    for k in range(ncoords):
        r = 0  # borrow/carry accumulator, 0 or 1
        borrow = 0
        for i in range(LIMBS):
            a = int(coords[LIMBS * k + i]) & MASK64
            b = p_limbs[i]
            diff = a - b - borrow
            borrow = 1 if diff < 0 else 0
        # final C = 1 - borrow; x >= P iff borrow == 0
        if borrow == 0:
            return 1
    return 0


def canon_check_ints(values):
    for x in values:
        if not (0 <= x < P):
            return 1
    return 0


def guard_cost_accepted(ncoords):
    """Accepted wrapper cost in Ir: 24 coords leaf=255, 12 coords others=133."""
    if ncoords <= 0 or ncoords % 12:
        raise ValueError("wrapper guards 12-coordinate blocks (or leaf 24)")
    return 4 + (ncoords // 12) * 122 + 7


def guard_cost_any(ncoords):
    return guard_cost_accepted(ncoords)


def guard_rejected_cost_limbs(k):
    """Rejection Ir when coordinate k (0-based in first buffer) fails."""
    return 6 + 10 * k + 2


def guard_standalone_cost(ncoords):
    return 13 * ncoords + 9


def guarded_call_ints(values, inner, out_sentinel=None):
    """Call inner only if all values canonical; output untouched on rejection."""
    out = list(out_sentinel) if out_sentinel is not None else []
    if canon_check_ints(values) != 0:
        return 1, out
    return 0, inner(values)


def guarded_call_limbs(coords, ncoords, inner, out_sentinel=None):
    out = list(out_sentinel) if out_sentinel is not None else []
    if canon_check_limbs(coords, ncoords) != 0:
        return 1, out
    return 0, inner(coords)


def boundary_vectors():
    return {
        "zero": 0, "one": 1, "half_p": HALF_P, "p_minus_1": P - 1,
        "p": P, "p_plus_1": P + 1, "two_p_minus_1": 2 * P - 1,
        "seven_p": 7 * P, "max_384": (1 << 384) - 1,
    }


def self_test():
    vec = boundary_vectors()
    checks = []
    for name, x in vec.items():
        want = 0 if x < P else 1
        got = canon_check_limbs(limbs_of(x), 1)
        checks.append((name, got == want))
        arr = [x] * 12
        got12 = canon_check_limbs([l for v in arr for l in limbs_of(v)], 12)
        checks.append((name + "_x12", got12 == want))
    # mixed last-coordinate noncanonical must reject
    mixed = [1] * 11 + [P]
    got_mixed = canon_check_limbs([l for v in mixed for l in limbs_of(v)], 12)
    checks.append(("mixed_last_reject", got_mixed == 1))
    # guard leaves output untouched and inner uncalled on rejection
    called = {"n": 0}
    def inner(v):
        called["n"] += 1
        return ["mutated"]
    st, out = guarded_call_ints([0, P], inner, out_sentinel=["sentinel"])
    checks.append(("reject_untouched_uncalled", st == 1 and out == ["sentinel"] and called["n"] == 0))
    st2, out2 = guarded_call_ints([0, P - 1], lambda v: ["ok"], out_sentinel=["sentinel"])
    checks.append(("accept_calls", st2 == 0 and out2 == ["ok"] and called["n"] == 0))
    # cost API matches cr-canon-guard measured costs
    checks.append(("cost_leaf_24", guard_cost_accepted(24) == 255 and guard_cost_any(24) == 255))
    checks.append(("cost_12", guard_cost_accepted(12) == 133 and guard_cost_any(12) == 133))
    checks.append(("cost_standalone", guard_standalone_cost(12) == 165 and guard_standalone_cost(24) == 321))
    return checks


if __name__ == "__main__":
    res = self_test()
    bad = [n for n, ok in res if not ok]
    print("canon_guard self_test:", f"{len(res)-len(bad)}/{len(res)} PASS", "bad=", bad)
    raise SystemExit(1 if bad else 0)
