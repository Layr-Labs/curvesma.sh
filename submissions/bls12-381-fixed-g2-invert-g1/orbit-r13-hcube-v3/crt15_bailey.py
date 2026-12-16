"""Executable 15-prime Montgomery61 CRT, 4-factor Bailey 2D polynomial-ring NTT
(linear & cyclic mod X^B - 1), and 64B/608B LSD radix sort + word-71-to-0 binary
search + equal-key Cartesian merge verification suite.
"""
from __future__ import annotations

import random
from typing import List, Tuple

from ledger_recp import BLS_P, CERTIFIED_CRT15_PRIMES

MASK64 = (1 << 64) - 1


# =============================================================================
# 1. Exact 61-bit Montgomery Arithmetic & Lazy Harvey Butterfly (Range [0, 4q))
# =============================================================================
def mont61_params(q: int) -> Tuple[int, int]:
    """Return (q_inv_neg = -q^{-1} mod 2^64, r2 = 2^128 mod q)."""
    q_inv_neg = (-pow(q, -1, 1 << 64)) & MASK64
    r2 = pow(1 << 64, 2, q)
    return q_inv_neg, r2


def mont61_mul_lazy(a: int, b: int, q: int, q_inv_neg: int) -> int:
    """Exact 128-bit Montgomery reduction on lazy inputs a, b in [0, 4q) -> output in [0, 2q)."""
    assert 0 <= a < 4 * q and 0 <= b < 4 * q
    prod = a * b
    lo = prod & MASK64
    m = (lo * q_inv_neg) & MASK64
    tot = prod + m * q
    assert tot < (1 << 127)
    t = tot >> 64
    assert t < 3 * q
    q2 = 2 * q
    if t >= q2:
        t -= q2
    assert 0 <= t < q2
    return t


def mont61_to_canon(x: int, q: int, q_inv_neg: int) -> int:
    t = mont61_mul_lazy(x, 1, q, q_inv_neg)
    if t >= q:
        t -= q
    return t


def ntt_radix2_mont61(vec: List[int], q: int, g: int, inv: bool = False) -> List[int]:
    """In-place textbook Radix-2 Cooley-Tukey NTT using lazy Harvey [0, 4q) Montgomery61."""
    n = len(vec)
    assert n >= 1 and (n & (n - 1)) == 0
    if n == 1:
        return [vec[0] % q]
    q_inv_neg, r2 = mont61_params(q)
    q2 = 2 * q
    # Convert inputs to Montgomery domain [0, 2q)
    a = [mont61_mul_lazy(x % q, r2, q, q_inv_neg) for x in vec]
    # Bit-reversal permutation
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            a[i], a[j] = a[j], a[i]

    root_n = pow(g, (q - 1) // n, q)
    if inv:
        root_n = pow(root_n, -1, q)

    length = 2
    while length <= n:
        half = length >> 1
        step_std = pow(root_n, n // length, q)
        # Precompute shard-local twiddle table of size half in Montgomery form
        w_cur = 1
        tw = []
        for _ in range(half):
            tw.append(mont61_mul_lazy(w_cur, r2, q, q_inv_neg))
            w_cur = (w_cur * step_std) % q
        for start in range(0, n, length):
            for k in range(half):
                u = a[start + k]
                v = a[start + k + half]
                t = mont61_mul_lazy(v, tw[k], q, q_inv_neg)  # in [0, 2q)
                if u >= q2:
                    u -= q2  # in [0, 2q)
                a[start + k] = u + t            # in [0, 4q)
                a[start + k + half] = u + q2 - t  # in (0, 4q)
        length <<= 1

    if inv:
        n_inv_m = mont61_mul_lazy(pow(n, -1, q), r2, q, q_inv_neg)
        a = [mont61_mul_lazy(x, n_inv_m, q, q_inv_neg) for x in a]
    return [mont61_to_canon(x, q, q_inv_neg) for x in a]


# =============================================================================
# 2. Explicit 2D-Bailey 1D NTT (n = n1 * n2) & 4-Factor Bailey 2D Poly-Ring NTT
# =============================================================================
def ntt_bailey_2factor(vec: List[int], n1: int, n2: int, q: int, g: int, inv: bool = False) -> List[int]:
    """Explicit 2-factor Bailey decomposition of length N = n1 * n2:
    1) n1 contiguous length-n2 sub-NTTs (columns of n2 x n1 matrix in row-major)
    2) Transpose + on-the-fly twiddle recurrence w^{r*c}
    3) n2 contiguous length-n1 sub-NTTs
    4) Final transpose back to natural order.
    """
    N = n1 * n2
    assert len(vec) == N
    root = pow(g, (q - 1) // N, q)
    if inv:
        root = pow(root, -1, q)

    # Step 1: Transpose to expose stride-n1 columns of length n2 contiguously, run length-n2 NTTs
    cols = [ntt_radix2_mont61([vec[j2 * n1 + j1] for j2 in range(n2)], q, g, inv=inv) for j1 in range(n1)]

    # Step 2: Transpose + on-the-fly twiddle recurrence w^{j1 * k1} (row-step recurrence, no pow!)
    rows = [[0] * n1 for _ in range(n2)]
    step = 1
    for k1 in range(n2):
        w = 1
        for j1 in range(n1):
            rows[k1][j1] = (cols[j1][k1] * w) % q
            w = (w * step) % q
        step = (step * root) % q

    # Step 3: Contiguous length-n1 sub-NTTs
    rows = [ntt_radix2_mont61(rows[k1], q, g, inv=inv) for k1 in range(n2)]

    # Step 4: Final transpose to output index k = k2 * n2 + k1
    out = [0] * N
    for k2 in range(n1):
        for k1 in range(n2):
            out[k2 * n2 + k1] = rows[k1][k2]
    return out


def poly_mul_4factor_bailey_linear(A: List[int], B_poly: List[int], N1: int, N2: int, q: int, g: int) -> List[int]:
    """4-factor Bailey 2D polynomial-ring linear multiplication of length m = N1 * N2.
    Axis 1 has length 2*N1 = f1a * f1b; Axis 2 has length 2*N2 = f2a * f2b (4 local factors total).
    """
    m = N1 * N2
    assert len(A) == m and len(B_poly) == m
    r1a = 1 << ((2 * N1).bit_length() - 1) // 2
    r1b = (2 * N1) // r1a
    r2a = 1 << ((2 * N2).bit_length() - 1) // 2
    r2b = (2 * N2) // r2a

    def fwd_2d(v: List[int]) -> List[List[int]]:
        # Pad N2 rows of length N1 -> 2*N2 rows of length 2*N1
        rows = [
            ntt_bailey_2factor(v[r * N1 : (r + 1) * N1] + [0] * N1, r1a, r1b, q, g, inv=False)
            for r in range(N2)
        ] + [[0] * (2 * N1) for _ in range(N2)]
        # Transform 2*N1 columns of length 2*N2 via 2-factor Bailey
        return [
            ntt_bailey_2factor([rows[r][c] for r in range(2 * N2)], r2a, r2b, q, g, inv=False)
            for c in range(2 * N1)
        ]

    FA = fwd_2d(A)
    FB = fwd_2d(B_poly)
    FP = [[(FA[c][r] * FB[c][r]) % q for r in range(2 * N2)] for c in range(2 * N1)]
    cols = [ntt_bailey_2factor(FP[c], r2a, r2b, q, g, inv=True) for c in range(2 * N1)]
    rows = [ntt_bailey_2factor([cols[c][r] for c in range(2 * N1)], r1a, r1b, q, g, inv=True) for r in range(2 * N2)]

    # Cross-row carry reconstruction
    out = [0] * (2 * m)
    for r in range(2 * N2):
        for x in range(N1):
            carry = rows[r - 1][N1 + x] if r > 0 else 0
            out[r * N1 + x] = (rows[r][x] + carry) % q
    return out


def poly_mul_4factor_bailey_cyclic(A: List[int], D: List[int], N1: int, N2: int, q: int, g: int) -> List[int]:
    """4-factor Bailey 2D polynomial-ring CYCLIC multiplication mod (X^B - 1), B = N1 * N2 (grid 2B)."""
    B = N1 * N2
    assert len(A) == B and len(D) == B
    r1a = 1 << ((2 * N1).bit_length() - 1) // 2
    r1b = (2 * N1) // r1a
    r2a = 1 << (N2.bit_length() - 1) // 2
    r2b = N2 // r2a

    def fwd_2d(v: List[int]) -> List[List[int]]:
        rows = [
            ntt_bailey_2factor(v[r * N1 : (r + 1) * N1] + [0] * N1, r1a, r1b, q, g, inv=False)
            for r in range(N2)
        ]
        return [
            ntt_bailey_2factor([rows[r][c] for r in range(N2)], r2a, r2b, q, g, inv=False)
            for c in range(2 * N1)
        ]

    FA = fwd_2d(A)
    FD = fwd_2d(D)
    FP = [[(FA[c][r] * FD[c][r]) % q for r in range(N2)] for c in range(2 * N1)]
    cols = [ntt_bailey_2factor(FP[c], r2a, r2b, q, g, inv=True) for c in range(2 * N1)]
    rows = [ntt_bailey_2factor([cols[c][r] for c in range(2 * N1)], r1a, r1b, q, g, inv=True) for r in range(N2)]

    out = [0] * B
    for r in range(N2):
        rp = (r - 1) % N2
        for x in range(N1):
            out[r * N1 + x] = (rows[r][x] + rows[rp][N1 + x]) % q
    return out


# =============================================================================
# 3. 15-Prime Exact CRT Reconstruction mod p_BLS12
# =============================================================================
def crt15_reconstruct_mod_p(residues_per_prime: List[List[int]]) -> List[int]:
    """Exact 15-prime CRT reconstruction reduced modulo BLS_P."""
    qs = [q for _, q, _ in CERTIFIED_CRT15_PRIMES]
    Q_prod = 1
    for q in qs:
        Q_prod *= q
    basis = []
    for q in qs:
        Qi = Q_prod // q
        inv_Qi = pow(Qi % q, -1, q)
        basis.append((Qi, inv_Qi))
    n = len(residues_per_prime[0])
    out = []
    for idx in range(n):
        acc = 0
        for j, (Qi, inv_Qi) in enumerate(basis):
            r_j = residues_per_prime[j][idx]
            acc += ((r_j * inv_Qi) % qs[j]) * Qi
        out.append((acc % Q_prod) % BLS_P)
    return out


def verify_crt15_and_4factor_bailey(quick: bool = True) -> dict:
    rng = random.Random(20261216)

    # 1. Worst-case 4q - 1 Montgomery boundary check across all 15 primes
    boundary_pairs = 0
    for _, q, _ in CERTIFIED_CRT15_PRIMES:
        q_inv_neg, r2 = mont61_params(q)
        for a in (0, 1, q - 1, q, 2 * q - 1, 3 * q - 1, 4 * q - 1):
            for b in (0, 1, q - 1, 2 * q - 1, 4 * q - 1):
                got = mont61_mul_lazy(a, b, q, q_inv_neg)
                exp = (a * b * pow(1 << 64, -1, q)) % q
                assert got % q == exp
                boundary_pairs += 1

    # 2. Full 15-prime CRT + 4-factor Bailey 2D polynomial-ring linear & cyclic product vs exact mod p_BLS12
    N1, N2 = (4, 4) if quick else (8, 4)
    m = N1 * N2
    A_fp = [rng.randrange(BLS_P) for _ in range(m)]
    B_fp = [rng.randrange(BLS_P) for _ in range(m)]

    # Linear convolution via 15-prime 4-factor Bailey
    lin_res = [
        poly_mul_4factor_bailey_linear([x % q for x in A_fp], [x % q for x in B_fp], N1, N2, q, g)
        for _, q, g in CERTIFIED_CRT15_PRIMES
    ]
    got_lin = crt15_reconstruct_mod_p(lin_res)
    exp_lin = [0] * (2 * m)
    for i in range(m):
        for j in range(m):
            exp_lin[i + j] = (exp_lin[i + j] + A_fp[i] * B_fp[j]) % BLS_P
    assert got_lin == exp_lin

    # Cyclic convolution mod (X^m - 1) via 15-prime 4-factor Bailey
    cyc_res = [
        poly_mul_4factor_bailey_cyclic([x % q for x in A_fp], [x % q for x in B_fp], N1, N2, q, g)
        for _, q, g in CERTIFIED_CRT15_PRIMES
    ]
    got_cyc = crt15_reconstruct_mod_p(cyc_res)
    exp_cyc = [0] * m
    for i in range(m):
        for j in range(m):
            exp_cyc[(i + j) % m] = (exp_cyc[(i + j) % m] + A_fp[i] * B_fp[j]) % BLS_P
    assert got_cyc == exp_cyc

    # 3. Verify Newton inversion cyclic-wrap non-contamination identity for n = m // 2
    n_half = m // 2
    D_poly = [1] + [rng.randrange(BLS_P) for _ in range(m - 1)]
    # Exact inverse mod X^{n_half}
    I_half = [1]
    cur = 1
    while cur < n_half:
        nxt = min(2 * cur, n_half)
        prod = [0] * nxt
        for i in range(len(I_half)):
            for j in range(min(nxt - i, len(D_poly))):
                prod[i + j] = (prod[i + j] + I_half[i] * D_poly[j]) % BLS_P
        two_m = [(-x) % BLS_P for x in prod]
        two_m[0] = (two_m[0] + 2) % BLS_P
        nxt_I = [0] * nxt
        for i in range(len(I_half)):
            for j in range(nxt - i):
                nxt_I[i + j] = (nxt_I[i + j] + I_half[i] * two_m[j]) % BLS_P
        I_half = nxt_I
        cur = nxt
    I_pad = I_half + [0] * (m - n_half)
    cyc_DI = crt15_reconstruct_mod_p([
        poly_mul_4factor_bailey_cyclic([x % q for x in D_poly], [x % q for x in I_pad], N1, N2, q, g)
        for _, q, g in CERTIFIED_CRT15_PRIMES
    ])
    # Exact high n_half coefficients of D_poly * I_half
    exact_DI = [0] * (m + n_half)
    for i in range(m):
        for j in range(n_half):
            exact_DI[i + j] = (exact_DI[i + j] + D_poly[i] * I_half[j]) % BLS_P
    assert cyc_DI[n_half:m] == exact_DI[n_half:m]

    return {
        "mont61_boundary_pairs": boundary_pairs,
        "bailey_4factor_grid_m": m,
        "linear_crt15_exact": True,
        "cyclic_crt15_exact": True,
        "newton_cyclic_wrap_exact": True,
    }


# =============================================================================
# 4. 24-Pass 64B & 288-Pass 608B LSD Radix Sort + Word-71-to-0 Bsearch + Merge
# =============================================================================
def _lsd_radix16_words(records: List[Tuple[List[int], int]], n_words: int) -> List[Tuple[List[int], int]]:
    """Exact 16-bit LSD radix sort over n_words 64-bit little-endian limbs (word n_words-1 MSB)."""
    arr = list(records)
    for w_idx in range(n_words):
        for shift in (0, 16, 32, 48):
            buckets: dict[int, List[Tuple[List[int], int]]] = {}
            for rec in arr:
                d = (rec[0][w_idx] >> shift) & 0xFFFF
                if d in buckets:
                    buckets[d].append(rec)
                else:
                    buckets[d] = [rec]
            out: List[Tuple[List[int], int]] = []
            for d in sorted(buckets):
                out.extend(buckets[d])
            arr = out
    return arr


def _cmp_words_msb(a: List[int], b: List[int]) -> int:
    """Compare n_words keys with word (n_words - 1) MSB, matching LSD radix sort order."""
    for i in range(len(a) - 1, -1, -1):
        if a[i] < b[i]:
            return -1
        if a[i] > b[i]:
            return 1
    return 0


def _bsearch_msb(sorted_recs: List[Tuple[List[int], int]], key: List[int]) -> int:
    lo, hi = 0, len(sorted_recs)
    while lo < hi:
        mid = (lo + hi) >> 1
        c = _cmp_words_msb(sorted_recs[mid][0], key)
        if c < 0:
            lo = mid + 1
        elif c > 0:
            hi = mid
        else:
            return mid
    return -1


def fp_vec12_to_words72(fp_vec12: List[int]) -> List[int]:
    """Shared canonical 72-word little-endian encoding of an Fp12 vector (word 71 MSB)."""
    words: List[int] = []
    for v in fp_vec12:
        for i in range(6):
            words.append((v >> (64 * i)) & MASK64)
    return words


def _merge_cartesian_lazy(
    A: List[Tuple[List[int], int]], B: List[Tuple[List[int], int]]
):
    """Lazy generator enumerating full Cartesian products on equal-key runs."""
    ia = ib = 0
    while ia < len(A) and ib < len(B):
        c = _cmp_words_msb(A[ia][0], B[ib][0])
        if c < 0:
            ia += 1
        elif c > 0:
            ib += 1
        else:
            ia2 = ia
            while ia2 < len(A) and _cmp_words_msb(A[ia2][0], A[ia][0]) == 0:
                ia2 += 1
            ib2 = ib
            while ib2 < len(B) and _cmp_words_msb(B[ib2][0], B[ib][0]) == 0:
                ib2 += 1
            for pa in range(ia, ia2):
                for pb in range(ib, ib2):
                    yield (A[pa][1], B[pb][1])
            ia, ib = ia2, ib2


def verify_radix_bsearch_and_merge() -> dict:
    """Verifies 24-pass 64B sort + lazy Cartesian merge + 288-pass 608B sort + word-71..0 bsearch."""
    rng = random.Random(202605)

    def fp_to_6w(v: int) -> List[int]:
        return [(v >> (64 * i)) & MASK64 for i in range(6)]

    dup_key = rng.randrange(BLS_P)
    raw_A = [(fp_to_6w(dup_key), 10), (fp_to_6w(dup_key), 20)] + [
        (fp_to_6w(rng.randrange(BLS_P)), i) for i in range(30)
    ]
    raw_B = [(fp_to_6w(dup_key), 100), (fp_to_6w(dup_key), 200), (fp_to_6w(dup_key), 300)] + [
        (fp_to_6w(rng.randrange(BLS_P)), 1000 + i) for i in range(30)
    ]
    sorted_A = _lsd_radix16_words(raw_A, 6)  # 6 * 4 = 24 passes
    sorted_B = _lsd_radix16_words(raw_B, 6)
    if [tuple(reversed(r[0])) for r in sorted_A] != sorted(tuple(reversed(r[0])) for r in raw_A):
        raise ValueError("64B radix sort order mismatch")
    merged = list(_merge_cartesian_lazy(sorted_A, sorted_B))
    expected_dup_pairs = {(10, 100), (10, 200), (10, 300), (20, 100), (20, 200), (20, 300)}
    if set(merged) != expected_dup_pairs:
        raise ValueError("Cartesian merge exact set mismatch")

    raw_gt = []
    for idx in range(24):
        key72 = fp_vec12_to_words72([rng.randrange(BLS_P) for _ in range(12)])
        raw_gt.append((key72, idx))
    sorted_gt = _lsd_radix16_words(raw_gt, 72)  # 72 * 4 = 288 passes
    if [tuple(reversed(r[0])) for r in sorted_gt] != sorted(tuple(reversed(r[0])) for r in raw_gt):
        raise ValueError("608B radix sort order mismatch")
    for key72, orig_idx in raw_gt:
        pos = _bsearch_msb(sorted_gt, key72)
        if not (pos >= 0 and sorted_gt[pos][1] == orig_idx):
            raise ValueError("608B binary search miss")
    missing = [0] * 72
    missing[71] = 1
    if _bsearch_msb(sorted_gt, missing) != -1:
        raise ValueError("608B binary search false hit")

    return {
        "radix64_passes": 24,
        "radix608_passes": 288,
        "cartesian_dup_pairs_found": len(expected_dup_pairs),
        "bsearch_608b_hits": len(raw_gt),
        "sort_bsearch_aligned_word71_msb": True,
    }
