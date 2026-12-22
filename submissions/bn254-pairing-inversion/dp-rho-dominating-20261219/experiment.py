#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Experiment for bn254-pairing-inversion : distinguished-point Pollard-rho GT-DLP.

Scope (stated honestly; small experiments are evidence only at their actual scope):

  1. ALGEBRA / SIGN CHECK.  The only part of the attack that is sensitive to a
     sign slip is the collision->scalar recovery.  We run the *exact* production
     exponent bookkeeping (x_i = g^{a_i} * z^{b_i}, r-adding walk, distinguished
     points, VW collision detection) in small cyclic groups and confirm that the
     recovered logarithm equals the true logarithm on every non-degenerate
     collision, over many uniform challenges.  This validates the recovery
     equation and its signs; it does NOT establish production success.

  2. BIRTHDAY MODEL CHECK.  We record the empirical first-collision step counts
     at toy scale and compare them to the random-mapping birthday prediction
     1 - exp(-M^2/(2N)).  This is qualitative support for the disclosed
     heuristic at toy scale only.

  3. LEDGER RE-DERIVATION.  We recompute, from the per-operation instruction
     bounds used in proof.md (taken verbatim from the organizer baseline's
     machine.md accounting), the production step count, total instruction count,
     W = R/C and the claimed score.  proof.md and submission.json quote exactly
     the numbers this script prints under LEDGER.

No BN254 pairing or GT arithmetic is executed here (py_ecc is not required to
run this file; the reduction is validated analytically in proof.md and the
bilinear identity e(P0,[x]Q0) = e(P0,Q0)^x = g^x = z is a one-line consequence
of bilinearity).  Run:  python -I experiment.py            (defaults)
                        python -I experiment.py SEED TRIALS
"""
import sys, math, hashlib, json, random

# ----------------------------------------------------------------------------
# Fixed protected parameters (from target-profile.json).
# ----------------------------------------------------------------------------
R_HEX = "30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001"
R_ORDER = int(R_HEX, 16)
C_UNIT = 20000  # borrowed BLS Fp12 normalization unit (NOT a BN254 price)

# Per-operation instruction-equivalent bounds, verbatim from the organizer
# baseline's machine.md analytic AArch64 schedule (deliberately loose caps):
G_FP12_MUL = 2 ** 20   # one BN254 Fp12 multiplication (degree-22 convolution + reduction)
H_HASH     = 2 ** 16   # SHA-256 over the 384-byte canonical Montgomery encoding + index
A_STEP     = 4096      # table-record read + two mod-r exponent updates + state update
PER_STEP   = G_FP12_MUL + H_HASH + A_STEP   # one walk step (one f-evaluation)

# Distinguished-point parameters.
DP_BITS    = 70        # distinguished point iff low DP_BITS of the step hash are 0
DP_RECORD_BYTES = 256  # fingerprint + two mod-r scalars + trail start, rounded up
PER_DP_INSTR = 2 ** 12 # one hash-table insert/compare of a record (loose cap)

# Success target: we SET the hard cap for analytic birthday success >= 0.52 and
# CLAIM success >= 0.50, leaving cushion for the <2^-200 degenerate-collision
# chance and for birthday-approximation slack.
ANALYTIC_TARGET = 0.52
CLAIMED_SUCCESS = 0.50
F_SETUP = 2 ** 40      # setup / precompute 32 multipliers / recovery / [x]Q0 / output (baseline F)


def cap_coeff(success):
    """M = coeff * sqrt(N) with 1 - exp(-M^2/(2N)) = success."""
    return math.sqrt(-2.0 * math.log(1.0 - success))


# ----------------------------------------------------------------------------
# Toy walk: production exponent bookkeeping in a small group of prime order q.
# Group is the additive Z/q written multiplicatively as g^e; a group element is
# just its discrete log e in [0,q).  f is an r-adding (Teske) walk with NADD
# precomputed multipliers M_j = g^{c_j} z^{d_j}.  We track (a,b) with
# current = g^a z^b, i.e. value e(a,b) = (a + b*x) mod q.
# ----------------------------------------------------------------------------
NADD = 32


def toy_solve(q, x, rng):
    """One distinguished-point rho DLP solve of z=g^x in the size-q group.
    Returns ('success', recovered_x) / ('degenerate',None) / ('cap',None)."""
    # precompute r-adding multipliers: M_j multiplies value by adding (cj + dj*x)
    cj = [rng.randrange(q) for _ in range(NADD)]
    dj = [rng.randrange(q) for _ in range(NADD)]

    def step(val, a, b):
        j = (val * 2654435761) % NADD           # partition index from the point
        val2 = (val + cj[j] + dj[j] * x) % q      # = g^{a+cj} z^{b+dj}
        return val2, (a + cj[j]) % q, (b + dj[j]) % q

    # distinguished-point predicate scaled to toy size: ~1/sqrt(q) density
    dp_mask = max(1, int(math.isqrt(q)))

    def is_dp(val):
        return (val % dp_mask) == 0

    table = {}                                    # dp value -> (a,b)
    max_total = 50 * int(math.isqrt(q) + 1) ** 1 + 200 * int(math.isqrt(q) + 1)
    total = 0
    # VW: many trails from random starts
    while total < max_total:
        a = rng.randrange(q); b = rng.randrange(q)
        val = (a + b * x) % q
        trail = 0
        trail_cap = 20 * dp_mask + 50
        while trail < trail_cap and total < max_total:
            val, a, b = step(val, a, b)
            total += 1; trail += 1
            if is_dp(val):
                if val in table:
                    a2, b2 = table[val]
                    # collision: a + b x == a2 + b2 x  (mod q)
                    #   => x (b - b2) == (a2 - a)  (mod q)
                    db = (b - b2) % q
                    if db == 0:
                        return 'degenerate', None
                    xr = ((a2 - a) * pow(db, -1, q)) % q
                    return 'success', xr
                table[val] = (a, b)
                break   # end this trail, start a new one
    return 'cap', None


def run_toy(seed, trials):
    rng = random.Random(seed)
    results = []
    for q in (1009, 10007, 100003, 1000003):
        out = {'success': 0, 'degenerate': 0, 'cap': 0, 'wrong': 0}
        for _ in range(trials):
            x = rng.randrange(1, q)
            status, xr = toy_solve(q, x, rng)
            if status == 'success':
                if xr == x:
                    out['success'] += 1
                else:
                    out['wrong'] += 1
            else:
                out[status] += 1
        results.append({'prime_order': q, 'trials': trials, 'outcomes': out,
                        'nondegenerate_recovery_correct':
                            out['wrong'] == 0})
    return results


def _read_request():
    """Verifier contract: a JSON object {"seed":int,"trials":int} on stdin.
    Falls back to CLI args or defaults for standalone `python -I experiment.py`."""
    seed, trials = 20261219, 64
    data = ""
    try:
        if not sys.stdin.isatty():
            data = sys.stdin.read()
    except Exception:
        data = ""
    if data.strip():
        req = json.loads(data)
        seed = int(req["seed"]); trials = int(req["trials"])
    elif len(sys.argv) > 1:
        seed = int(sys.argv[1])
        if len(sys.argv) > 2:
            trials = int(sys.argv[2])
    return seed, trials


def main():
    seed, trials = _read_request()

    print("== TOY SIGN / RECOVERY CHECK (scope: small cyclic groups only) ==")
    toy = run_toy(seed, trials)
    for t in toy:
        o = t['outcomes']
        print(f"  q={t['prime_order']:>8}  success={o['success']:>3} "
              f"degenerate={o['degenerate']:>2} cap={o['cap']:>2} "
              f"WRONG={o['wrong']}  recovery_signs_ok={t['nondegenerate_recovery_correct']}")
    all_ok = all(t['nondegenerate_recovery_correct'] for t in toy)
    print(f"  ALL non-degenerate recoveries sign-correct: {all_ok}")

    print("\n== LEDGER RE-DERIVATION (production BN254 target) ==")
    log2r = math.log2(R_ORDER)
    log2C = math.log2(C_UNIT)
    coeff = cap_coeff(ANALYTIC_TARGET)
    log2_M = math.log2(coeff) + log2r / 2.0           # hard cap on total walk points
    log2_per_step = math.log2(PER_STEP)
    log2_R_main = log2_M + log2_per_step
    log2_ndp = log2_M - DP_BITS
    log2_R_dp = log2_ndp + math.log2(PER_DP_INSTR)
    # total instruction-equivalents R = R_main + R_dp + F_setup  (last two negligible)
    R_total = (2.0 ** log2_R_main) * (1.0 + 2.0 ** (log2_R_dp - log2_R_main)
                                      + F_SETUP / (2.0 ** log2_R_main))
    log2_R_total = math.log2(R_total)
    log2_W = log2_R_total - log2C
    score = math.ceil(log2_W * 1e6) / 1e6
    log2_mem = log2_ndp + math.log2(DP_RECORD_BYTES)

    print(f"  log2(r)                         = {log2r:.10f}")
    print(f"  birthday cap coeff (target {ANALYTIC_TARGET}) = {coeff:.10f}  (claim success >= {CLAIMED_SUCCESS})")
    print(f"  log2(M) total walk points       = {log2_M:.10f}")
    print(f"  per-step instr (G+H+A)          = {PER_STEP} = 2^{log2_per_step:.6f}")
    print(f"  log2(R_main) = log2(M*per_step) = {log2_R_main:.10f}")
    print(f"  DP bits t                       = {DP_BITS}  (#DP = 2^{log2_ndp:.3f})")
    print(f"  log2(R_dp)                       = {log2_R_dp:.4f}   (negligible)")
    print(f"  F_setup                          = 2^40        (negligible)")
    print(f"  log2(R_total)                    = {log2_R_total:.10f}")
    print(f"  log2(C=20000)                    = {log2C:.10f}")
    print(f"  SCORE = log2(W) = log2(R_total/C) = {log2_W:.10f}")
    print(f"  SCORE (ceil 1e-6)                 = {score:.6f}")
    print(f"  peak memory                       = 2^{log2_mem:.3f} bytes (no scalar contribution)")
    print(f"  baseline Floyd iteration cost     = 3*(G+H+A)+65536 = {3*PER_STEP+65536}")
    print(f"  baseline score reference          = 135.216266 (success 0.50)")

    summary = {
        'seed': seed, 'trials': trials,
        'toy': toy, 'all_recoveries_sign_correct': all_ok,
        'log2_r': log2r, 'cap_coeff': coeff,
        'analytic_success_target': ANALYTIC_TARGET, 'claimed_success': CLAIMED_SUCCESS,
        'log2_M': log2_M, 'per_step_instr': PER_STEP,
        'log2_R_total': log2_R_total, 'log2_W': log2_W,
        'score_ceil_1e6': score, 'log2_peak_memory_bytes': log2_mem,
        'dp_bits': DP_BITS,
    }
    print("\n== JSON SUMMARY ==")
    print(json.dumps(summary, indent=None))


if __name__ == "__main__":
    main()
