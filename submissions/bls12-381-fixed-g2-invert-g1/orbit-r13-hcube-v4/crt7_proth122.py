"""Executable verification of the 7x122-bit Proth-2^85 (q_lo64 == 1) Direct 1D CRT NTT,
2-limb ARMv8.0-A Proth Montgomery multiplication (zero overflow), Garner CRT7 mod BLS_P,
Newton cyclic-wrap non-contamination, and 24/288-pass radix + word-71..0 binary search."""
from __future__ import annotations

import random
from typing import Dict, List, Tuple

from ledger_recp import BLS_P, CERTIFIED_CRT7_PRIMES

MASK64 = (1 << 64) - 1
MASK16 = 0xFFFF


def mont122_proth_mul_exact(a: int, b: int, q: int) -> int:
    """Exact 2-limb ARMv8.0-A Proth-2^85 Montgomery mul (q = q1 * 2^64 + 1, -q^{-1} mod 2^64 == -1):
    computes (a * b * 2^{-128}) mod q in [0, q) for any a, b in [0, 2*q) with zero overflow."""
    q1 = q >> 64
    a0, a1 = a & MASK64, a >> 64
    b0, b1 = b & MASK64, b >> 64
    t00 = a0 * b0
    t01 = a0 * b1
    t10 = a1 * b0
    t11 = a1 * b1
    p0 = t00 & MASK64
    s1 = (t00 >> 64) + (t01 & MASK64) + (t10 & MASK64)
    p1 = s1 & MASK64
    s2 = (s1 >> 64) + (t01 >> 64) + (t10 >> 64) + (t11 & MASK64)
    p2 = s2 & MASK64
    p3 = (s2 >> 64) + (t11 >> 64)
    if p3 >= (1 << 64):
        raise ValueError("2x2 product overflow")

    # Step 1: clear p0 using q = (q1 << 64) + 1 (m0 = -p0 mod 2^64)
    m0 = (-p0) & MASK64
    c0 = 1 if p0 != 0 else 0
    mq0 = m0 * q1
    u1 = p1 + c0 + (mq0 & MASK64)
    p1 = u1 & MASK64
    u2 = p2 + (u1 >> 64) + (mq0 >> 64)
    p2 = u2 & MASK64
    p3 = p3 + (u2 >> 64)
    if p3 >= (1 << 64):
        raise ValueError("Step-1 reduction overflow")

    # Step 2: clear p1 using q = (q1 << 64) + 1 (m1 = -p1 mod 2^64)
    m1 = (-p1) & MASK64
    c1 = 1 if p1 != 0 else 0
    mq1 = m1 * q1
    v2 = p2 + c1 + (mq1 & MASK64)
    r0 = v2 & MASK64
    v3 = p3 + (v2 >> 64) + (mq1 >> 64)
    r1 = v3 & MASK64
    if (v3 >> 64) != 0:
        raise ValueError("Step-2 reduction overflow")
    res = r0 | (r1 << 64)
    if res >= 2 * q:
        raise ValueError("Montgomery result >= 2*q")
    if res >= q:
        res -= q
    return res


def ntt_1d_modq(arr: List[int], q: int, root_N: int, inverse: bool = False) -> List[int]:
    """Direct 1D iterative Radix-2 NTT modulo 122-bit Proth prime q using exact Proth Montgomery mul."""
    n = len(arr)
    if n <= 1:
        return list(arr)
    log_n = n.bit_length() - 1
    R = (1 << 128) % q
    R2 = (R * R) % q
    # Convert to Montgomery domain
    out = [mont122_proth_mul_exact(x % q, R2, q) for x in arr]
    # Bit-reversal permutation
    for i in range(n):
        j = 0
        t = i
        for _ in range(log_n):
            j = (j << 1) | (t & 1)
            t >>= 1
        if i < j:
            out[i], out[j] = out[j], out[i]
    w_base = pow(root_N, -1, q) if inverse else root_N
    step = 2
    while step <= n:
        half = step >> 1
        w_step = mont122_proth_mul_exact(pow(w_base, n // step, q), R2, q)
        for start in range(0, n, step):
            w = R  # 1 in Montgomery domain
            for k in range(half):
                u = out[start + k]
                v = mont122_proth_mul_exact(out[start + k + half], w, q)
                s_val = u + v
                if s_val >= q:
                    s_val -= q
                d_val = u - v
                if d_val < 0:
                    d_val += q
                out[start + k] = s_val
                out[start + k + half] = d_val
                w = mont122_proth_mul_exact(w, w_step, q)
        step <<= 1
    if inverse:
        inv_n_m = mont122_proth_mul_exact(pow(n, -1, q), R2, q)
        out = [mont122_proth_mul_exact(x, inv_n_m, q) for x in out]
    # Convert out of Montgomery domain
    return [mont122_proth_mul_exact(x, 1, q) for x in out]


def garner_crt7_mod_p(residues: List[int]) -> int:
    """Exact 7-prime 122-bit Garner CRT reconstruction modulo BLS_P."""
    qs = [q for _, q, _ in CERTIFIED_CRT7_PRIMES]
    v = [0] * 7
    for k in range(7):
        acc = residues[k] % qs[k]
        prod_q = 1
        for m in range(k):
            acc = (acc - v[m] * prod_q) % qs[k]
            prod_q = (prod_q * qs[m]) % qs[k]
        v[k] = (acc * pow(prod_q, -1, qs[k])) % qs[k]
    val_mod_p = 0
    base_p = 1
    for k in range(7):
        val_mod_p = (val_mod_p + (v[k] % BLS_P) * base_p) % BLS_P
        base_p = (base_p * (qs[k] % BLS_P)) % BLS_P
    return val_mod_p


def poly_mul_crt7_1d(a: List[int], b: List[int], n: int) -> List[int]:
    """Direct 1D length-n cyclic convolution over F_p[X] via 7x122-bit Proth-2^85 NTT + Garner CRT7."""
    a_pad = [x % BLS_P for x in a] + [0] * (n - len(a))
    b_pad = [x % BLS_P for x in b] + [0] * (n - len(b))
    per_prime = []
    for _, q, g in CERTIFIED_CRT7_PRIMES:
        root_n = pow(g, (q - 1) // n, q)
        fa = ntt_1d_modq(a_pad, q, root_n, inverse=False)
        fb = ntt_1d_modq(b_pad, q, root_n, inverse=False)
        fc = [(fa[i] * fb[i]) % q for i in range(n)]
        per_prime.append(ntt_1d_modq(fc, q, root_n, inverse=True))
    return [garner_crt7_mod_p([per_prime[p_i][i] for p_i in range(7)]) for i in range(n)]


def verify_crt7_and_1d_ntt(quick: bool = True) -> Dict:
    """Verify 7x122-bit Proth Montgomery boundary pairs, 1D linear/cyclic CRT7 NTT vs schoolbook,
    and Newton cyclic-wrap non-contamination identity."""
    rng = random.Random(20261216)
    boundary_pairs = 0
    for _, q, _ in CERTIFIED_CRT7_PRIMES:
        r_inv = pow(1 << 128, -1, q)
        edge_vals = [0, 1, q - 1, q, 2 * q - 1, (q >> 1) + 7, q + (q >> 1)]
        for a in edge_vals:
            for b in edge_vals:
                got = mont122_proth_mul_exact(a, b, q)
                if got != (a * b * r_inv) % q:
                    raise ValueError("Proth-122 Montgomery boundary mismatch")
                boundary_pairs += 1

    # Direct 1D linear & cyclic CRT7 NTT vs exact schoolbook mod BLS_P
    m_deg = 16 if quick else 32
    A = [rng.randrange(BLS_P) for _ in range(m_deg)]
    B = [rng.randrange(BLS_P) for _ in range(m_deg)]
    lin_exp = [0] * (2 * m_deg)
    for i in range(m_deg):
        for j in range(m_deg):
            lin_exp[i + j] = (lin_exp[i + j] + A[i] * B[j]) % BLS_P
    lin_got = poly_mul_crt7_1d(A, B, 2 * m_deg)
    if lin_got != lin_exp:
        raise ValueError("1D linear CRT7 polynomial multiplication mismatch")

    cyc_exp = [0] * m_deg
    for i in range(m_deg):
        for j in range(m_deg):
            cyc_exp[(i + j) % m_deg] = (cyc_exp[(i + j) % m_deg] + A[i] * B[j]) % BLS_P
    cyc_got = poly_mul_crt7_1d(A, B, m_deg)
    if cyc_got != cyc_exp:
        raise ValueError("1D cyclic CRT7 polynomial multiplication mismatch")

    # Newton cyclic-wrap non-contamination check: D(0)=1, I_n = D^{-1} mod X^n -> (D_{2n}*I_n mod X^{2n}-1)[n:2n] == H1
    n_step = m_deg // 2
    D_2n = [1] + [rng.randrange(BLS_P) for _ in range(2 * n_step - 1)]
    I_n = [1]
    for k in range(1, n_step):
        acc = 0
        for j in range(1, k + 1):
            acc = (acc + D_2n[j] * I_n[k - j]) % BLS_P
        I_n.append((-acc) % BLS_P)
    # Full linear product D_2n * I_n (deg <= 3n - 2)
    full_prod = [0] * (3 * n_step)
    for i in range(2 * n_step):
        for j in range(n_step):
            full_prod[i + j] = (full_prod[i + j] + D_2n[i] * I_n[j]) % BLS_P
    H1_exact = full_prod[n_step : 2 * n_step]
    cyc_2n = poly_mul_crt7_1d(D_2n, I_n, 2 * n_step)
    if cyc_2n[n_step : 2 * n_step] != H1_exact:
        raise ValueError("Newton cyclic-wrap non-contamination mismatch")

    return {
        "mont122_boundary_pairs": boundary_pairs,
        "ntt_1d_degree_m": m_deg,
        "linear_crt7_exact": True,
        "cyclic_crt7_exact": True,
        "newton_cyclic_wrap_exact": True,
    }


# =============================================================================
# Shared 72-Word GT Serialization, Radix Sort, & Word-71..0 Binary Search Tests
# =============================================================================
def fp_vec12_to_words72(vec12: List[int]) -> List[int]:
    if len(vec12) != 12:
        raise ValueError("Expected 12 Fp coordinates")
    words: List[int] = []
    for c in vec12:
        x = c % BLS_P
        for k in range(6):
            words.append((x >> (64 * k)) & MASK64)
    return words


def _cmp_words_msb(a: List[int], b: List[int]) -> int:
    for i in range(len(a) - 1, -1, -1):
        if a[i] != b[i]:
            return -1 if a[i] < b[i] else 1
    return 0


def _lsd_radix16_words(records: List[Tuple[List[int], object]], n_words: int) -> List[Tuple[List[int], object]]:
    arr = list(records)
    n_passes = n_words * 4
    for p in range(n_passes):
        w_idx = p >> 2
        shift = (p & 3) * 16
        buckets: Dict[int, List[Tuple[List[int], object]]] = {}
        for rec in arr:
            d = (rec[0][w_idx] >> shift) & MASK16
            if d in buckets:
                buckets[d].append(rec)
            else:
                buckets[d] = [rec]
        out: List[Tuple[List[int], object]] = []
        for d in sorted(buckets):
            out.extend(buckets[d])
        arr = out
    return arr


def _bsearch_words_msb(sorted_tbl: List[Tuple[List[int], object]], target: List[int]) -> Tuple[bool, object]:
    lo, hi = 0, len(sorted_tbl) - 1
    while lo <= hi:
        mid = (lo + hi) >> 1
        c = _cmp_words_msb(sorted_tbl[mid][0], target)
        if c == 0:
            return True, sorted_tbl[mid][1]
        if c < 0:
            lo = mid + 1
        else:
            hi = mid - 1
    return False, None


def verify_radix_bsearch_and_merge() -> Dict:
    rng = random.Random(20261216)
    recs_608 = []
    for idx in range(24):
        w72 = fp_vec12_to_words72([rng.randrange(BLS_P) for _ in range(12)])
        recs_608.append((w72, idx))
    s608 = _lsd_radix16_words(recs_608, 72)
    for k in range(len(s608) - 1):
        if _cmp_words_msb(s608[k][0], s608[k + 1][0]) > 0:
            raise ValueError("288-pass 608B radix sort order mismatch")
    hits = 0
    for w72, idx in recs_608:
        ok, got = _bsearch_words_msb(s608, w72)
        if not ok or got != idx:
            raise ValueError("608B word-71..0 binary search mismatch")
        hits += 1

    # 9-pass 142-bit / 12-pass 192-bit 40B radix sort + linear min-pair merge
    dup_k = [111, 222, 333]
    list_a = [(dup_k, 10), (dup_k, 3), (dup_k, 25)] + [
        ([rng.randrange(1 << 64) for _ in range(3)], 100 + i) for i in range(12)
    ]
    list_b = [(dup_k, 40), (dup_k, 7)] + [
        ([rng.randrange(1 << 64) for _ in range(3)], 200 + i) for i in range(12)
    ]
    sa = _lsd_radix16_words(list_a, 3)
    sb = _lsd_radix16_words(list_b, 3)
    ia, ib, dup_pairs = 0, 0, 0
    min_pair = None
    while ia < len(sa) and ib < len(sb):
        c = _cmp_words_msb(sa[ia][0], sb[ib][0])
        if c < 0:
            ia += 1
        elif c > 0:
            ib += 1
        else:
            ja = ia
            min_i = sa[ia][1]
            while ja < len(sa) and _cmp_words_msb(sa[ja][0], sa[ia][0]) == 0:
                if sa[ja][1] < min_i:
                    min_i = sa[ja][1]
                ja += 1
            jb = ib
            min_j = sb[ib][1]
            while jb < len(sb) and _cmp_words_msb(sb[jb][0], sb[ib][0]) == 0:
                if sb[jb][1] < min_j:
                    min_j = sb[jb][1]
                jb += 1
            dup_pairs += (ja - ia) * (jb - ib)
            if sa[ia][0] == dup_k:
                min_pair = (min_i, min_j)
            ia, ib = ja, jb
    if dup_pairs != 6 or min_pair != (3, 7):
        raise ValueError("40B radix + linear min-pair merge mismatch")

    return {
        "radix40_passes": 12,
        "radix608_passes": 288,
        "bsearch_608b_hits": hits,
        "cartesian_dup_pairs_found": dup_pairs,
        "linear_min_pair": list(min_pair),
        "sort_bsearch_aligned_word71_msb": True,
    }
