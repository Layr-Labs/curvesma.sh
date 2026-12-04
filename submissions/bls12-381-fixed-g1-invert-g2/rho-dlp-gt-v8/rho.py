"""Executable mathematical reference for the fixed-G1 pairing-inversion baseline.

This module is an EXECUTABLE SPECIFICATION of the mathematics in proof.md, not
the priced scalar implementation (see machine.md for the instruction-level
cost accounting). It provides:

  * BLS12-381 Fp12 arithmetic in the protected polynomial basis
    Fp[w]/(w^12 - 2*w^6 + 2) with coefficient lists [c0,...,c11],
  * a construction of an order-r element of GT without py_ecc (final
    exponentiation of a random Fp12 element),
  * the Floyd (tortoise-and-hare) Pollard-rho discrete-logarithm solver in a
    generic cyclic group, matching the loop order and recovery of proof.md,
    using O(1) memory and a fixed amount of work per iteration.

Only Python's standard library is used, so it runs inside the shared verifier's
credential-free Docker runner. Toy additive groups are used for statistical
walk evidence; GT arithmetic is exercised for full-width invariant checks.
Neither constitutes a production-size discrete-log computation or a proof of the
success probability at r; those are the disclosed heuristics of proof.md.
"""

# ---------------------------------------------------------------------------
# BLS12-381 field parameters (public profile constants).
# ---------------------------------------------------------------------------

P = int(
    "1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f624"
    "1eabfffeb153ffffb9feffffffffaaab",
    16,
)
R = int(
    "73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001",
    16,
)

# Reduction for Fp12 = Fp[w]/(w^12 - 2 w^6 + 2):  w^12 == 2 w^6 - 2.
ONE12 = (1,) + (0,) * 11


def fp12_mul(a, b, p=P):
    """Dense Fp12 multiplication in the protected polynomial basis."""
    # degree <=22 convolution
    t = [0] * 23
    for i in range(12):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(12):
            t[i + j] = (t[i + j] + ai * b[j]) % p
    # reduce w^k, k=22..12, using w^12 = 2 w^6 - 2
    for k in range(22, 11, -1):
        ck = t[k]
        if ck:
            t[k - 6] = (t[k - 6] + 2 * ck) % p
            t[k - 12] = (t[k - 12] - 2 * ck) % p
            t[k] = 0
    return tuple(t[:12])


def fp12_pow(a, e, p=P):
    """Square-and-multiply exponentiation in Fp12."""
    result = ONE12
    base = a
    while e > 0:
        if e & 1:
            result = fp12_mul(result, base, p)
        e >>= 1
        if e:
            base = fp12_mul(base, base, p)
    return result


def fp12_is_one(a):
    return tuple(a) == ONE12


def gt_generator(seed_coeffs, p=P, r=R):
    """Map a nonzero Fp12 element to GT by the final exponentiation u^((p^12-1)/r).

    For all but a 1/r fraction of inputs the image has exact order r. The caller
    checks g^r == 1 and g != 1.
    """
    cof = (p**12 - 1) // r
    return fp12_pow(tuple(c % p for c in seed_coeffs), cof, p)


# ---------------------------------------------------------------------------
# Generic Floyd (tortoise-and-hare) Pollard-rho discrete logarithm.
#
# Solves z = g^x in a cyclic group of prime order `order`, returning x.
# A walk state is (Y, a, b) with the invariant Y = g^a * z^b, advanced by one
# step  Y <- Y * M_{part(Y)} , (a,b) <- (a+c_j, b+d_j).  Floyd advances a
# tortoise once and a hare twice per iteration and compares the two group
# elements.  This uses O(1) memory (two states plus the fixed L-entry increment
# table) and a FIXED, worst-case-bounded amount of work per iteration: three
# group multiplications, six scalar additions, and one equality comparison --
# no table, no lookup, no distinguished points.  The budget is
# K = ceil(c_T * isqrt(order)) iterations.  If the first repeat occurs at step
# T = mu + lambda <= K, Floyd's meeting index k_F satisfies mu <= k_F <= mu+lambda
# <= K, so detection is guaranteed within K iterations (proof.md, Sec. 2-3).
# ---------------------------------------------------------------------------


def rho_dlp_floyd(order, x, mul, scalar_mul, encode, coins, L=1024, c_T=1.2):
    """Return (recovered_x_or_None, iterations_budget, outcome).

    Arguments model the real attack exactly:
      mul(U, V)          -> group product (one dense group multiplication)
      scalar_mul(G, k)   -> G^k (used only in one-off setup, not per step)
      encode(Y)          -> injective byte/int encoding used by the partition
                            and by the fixed-size equality comparison
      coins              -> random.Random source of fresh algorithm coins
    `g` is the group generator and `z = g^x` the target, both built from x so
    that the solver never receives x itself.
    """
    import math

    z = scalar_mul(_GEN, x % order)  # target group element g^x

    # L fresh increments M_j = g^{c_j} z^{d_j} with labels (c_j, d_j).
    incs = []
    for _ in range(L):
        c = coins.randrange(order)
        d = coins.randrange(order)
        Mj = mul(scalar_mul(_GEN, c), scalar_mul(z, d))
        incs.append((Mj, c, d))

    def step(Y, a, b):
        j = _partition(encode(Y), L)
        Mj, c, d = incs[j]
        return (mul(Y, Mj), (a + c) % order, (b + d) % order)

    # Fresh random start Y0 = g^{a0} z^{b0}.
    a0 = coins.randrange(order)
    b0 = coins.randrange(order)
    Y0 = mul(scalar_mul(_GEN, a0), scalar_mul(z, b0))

    tort = (Y0, a0, b0)
    hare = (Y0, a0, b0)
    K = int(math.isqrt(order) * c_T) + 1

    for _ in range(K):
        tort = step(*tort)             # 1 group multiplication
        hare = step(*step(*hare))      # 2 group multiplications
        if encode(tort[0]) == encode(hare[0]):
            _, a, b = tort
            _, A, B = hare
            denom = (B - b) % order
            if denom == 0:
                return None, K, "degenerate"
            x_rec = ((a - A) * pow(denom, -1, order)) % order
            # attack-side verification: g^{x_rec} == z
            if scalar_mul(_GEN, x_rec) == z:
                return x_rec, K, "success"
            return None, K, "verification_failed"

    return None, K, "cap"


# A sentinel generator handle; the abstract scalar_mul interprets it.
_GEN = object()


def _partition(key, L):
    """Balanced partition into L buckets from the element encoding.

    Randomness of the walk comes from the fresh increments, so the partition
    only needs to be balanced (proof.md). A cheap mix of the low bits suffices;
    cryptographic hashing is unnecessary.
    """
    if isinstance(key, (bytes, bytearray)):
        v = int.from_bytes(key[:8], "little")
    else:
        v = int(key)
    v = (v ^ (v >> 29)) * 0x9E3779B97F4A7C15
    return (v >> 17) % L


# ---------------------------------------------------------------------------
# v5: Floyd run to completion + run gate.
#
# rho_dlp_floyd_complete runs the SAME Floyd walk as rho_dlp_floyd but with no
# fixed budget: it iterates until the tortoise and hare meet (bounded by a
# termination cap K_cap = order, which never prevents a meeting because the
# meeting index k_F <= mu + lambda <= order in every functional graph).  It
# returns (recovered_x_or_None, k_F, outcome) where k_F is the exact number of
# iterations performed -- the quantity whose expectation E[k_F] <= sqrt(pi*order/2)
# is measured by experiment.py.  gate_opens() is the independent run gate.
# ---------------------------------------------------------------------------

# Production run-gate constant: K/2^64 = 0.390000000000000000041..., chosen so
# that (K/2^64)*(1 - 1/r) >= 0.39 for the protected 255-bit r.
GATE_K = 7194230188746725131
GATE_DEN = 1 << 64


def gate_opens(coins):
    """Draw one fresh unbiased 64-bit coin; return True iff the run is opened."""
    return coins.randrange(GATE_DEN) < GATE_K


def rho_dlp_floyd_complete(order, x, mul, scalar_mul, encode, coins, L=1024):
    """Run Floyd to its first collision (no fixed budget).

    Identical walk/recovery to rho_dlp_floyd; returns (recovered_or_None, k_F,
    outcome) with k_F the exact iteration count at the Floyd meeting.
    """
    z = scalar_mul(_GEN, x % order)

    incs = []
    for _ in range(L):
        c = coins.randrange(order)
        d = coins.randrange(order)
        Mj = mul(scalar_mul(_GEN, c), scalar_mul(z, d))
        incs.append((Mj, c, d))

    def step(Y, a, b):
        j = _partition(encode(Y), L)
        Mj, c, d = incs[j]
        return (mul(Y, Mj), (a + c) % order, (b + d) % order)

    a0 = coins.randrange(order)
    b0 = coins.randrange(order)
    Y0 = mul(scalar_mul(_GEN, a0), scalar_mul(z, b0))

    tort = (Y0, a0, b0)
    hare = (Y0, a0, b0)
    k_cap = order - 1  # detected runs have k_F <= r-1 < r (counts sum to k_F != 0 mod r);
    #                    cap-hit requires T=mu+lambda=r (visits all r nodes), prob <= 2^-r

    k = 0
    while k < k_cap:
        k += 1
        tort = step(*tort)            # 1 group multiplication
        hare = step(*step(*hare))     # 2 group multiplications
        if encode(tort[0]) == encode(hare[0]):
            _, a, b = tort
            _, A, B = hare
            denom = (B - b) % order
            if denom == 0:
                return None, k, "degenerate"
            x_rec = ((a - A) * pow(denom, -1, order)) % order
            if scalar_mul(_GEN, x_rec) == z:
                return x_rec, k, "success"
            return None, k, "verification_failed"

    return None, k, "cap"  # reached only when T=mu+lambda=order (all nodes visited), prob <= 2^-order
