"""Executable mathematical reference for the fixed-G1 pairing-inversion baseline.

This module is an EXECUTABLE SPECIFICATION of the mathematics in proof.md, not
the priced scalar implementation (see machine.md for the instruction-level
cost accounting). It provides:

  * BLS12-381 Fp12 arithmetic in the protected polynomial basis
    Fp[w]/(w^12 - 2*w^6 + 2) with coefficient lists [c0,...,c11],
  * a construction of an order-r element of GT without py_ecc (final
    exponentiation of a random Fp12 element),
  * the single-walk, store-all-points Pollard-rho discrete-logarithm solver in
    a generic cyclic group, matching the loop order and recovery of proof.md.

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
# Generic single-walk, store-all-points Pollard-rho discrete logarithm.
#
# Solves z = g^x in a cyclic group of prime order `order`, returning x.
# The walk state is (Y, a, b) with the invariant Y = g^a * z^b. A balanced
# partition selects one of L precomputed increments M_j = g^{c_j} * z^{d_j};
# every visited group element is stored, so the first repeated value is the
# rho closure and is detected immediately (proof.md, "store-all variant").
# The cap is N = ceil(c_T * isqrt(order)) steps.
# ---------------------------------------------------------------------------


def rho_dlp(order, x, mul, scalar_mul, encode, coins, L=32, c_T=1.2):
    """Return (recovered_x_or_None, steps, outcome).

    Arguments model the real attack exactly:
      mul(U, V)          -> group product (one dense group multiplication)
      scalar_mul(G, k)   -> G^k (used only in one-off setup, not per step)
      encode(Y)          -> injective byte/int key for the collision table
      coins              -> random.Random source of fresh algorithm coins
    `g` is the group generator and `z = g^x` the target, both built from x so
    that the solver never receives x itself.
    """
    import math

    g = scalar_mul(_GEN, 1)  # abstract generator handle
    z = scalar_mul(_GEN, x % order)  # target group element g^x

    # L fresh increments M_j = g^{c_j} z^{d_j} with labels (c_j, d_j).
    incs = []
    for _ in range(L):
        c = coins.randrange(order)
        d = coins.randrange(order)
        Mj = mul(scalar_mul(_GEN, c), scalar_mul(z, d))
        incs.append((Mj, c, d))

    # Fresh random start Y0 = g^{a0} z^{b0}.
    a = coins.randrange(order)
    b = coins.randrange(order)
    Y = mul(scalar_mul(_GEN, a), scalar_mul(z, b))

    N = int(math.isqrt(order) * c_T) + 1
    seen = {}
    seen[encode(Y)] = (a, b)

    for _ in range(N):
        j = _partition(encode(Y), L)
        Mj, c, d = incs[j]
        Y = mul(Y, Mj)              # one dense group multiplication per step
        a = (a + c) % order
        b = (b + d) % order
        key = encode(Y)
        if key in seen:
            A, B = seen[key]
            denom = (b - B) % order
            if denom == 0:
                return None, N, "degenerate"
            x_rec = ((A - a) * pow(denom, -1, order)) % order
            # attack-side verification: g^{x_rec} == z
            if scalar_mul(_GEN, x_rec) == z:
                return x_rec, N, "success"
            return None, N, "verification_failed"
        seen[key] = (a, b)

    return None, N, "cap"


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
