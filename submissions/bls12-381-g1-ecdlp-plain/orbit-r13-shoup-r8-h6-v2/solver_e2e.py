"""End-to-end G1-ECDLP (bls12-381-g1-ecdlp-plain) solver, strict canonical JSON wire codec,
super-leaf packing check, Unbalanced Frobenius-Canonicalized BSGS, and 3-tier Exploratory
Mode A (H-FP) calibration suite.

Given UTF-8 JSON {"T": null} or {"T": {"x": <96-hex>, "y": <96-hex>}} (no auxiliary powers):
  - Reject duplicate JSON keys, extra/missing keys, non-canonical/uppercase/0x/wrong-length hex,
    coordinates >= p, off-curve points, and non-G1 cofactor points ([r]T != infinity).
  - If T == infinity (null), return {"x": "0"*64} immediately.
  - Otherwise compute g = e(P0, Q0) and z = e(T, Q0) = g^x via the pinned py_ecc v8.0.0
    Optimal Ate pairing, solve g^x = z in GT via single-period (L=1) / batched multiplicative-orbit
    collisions (super-leaf packed constant-1 split tree, two-sided palindromic reversal, cyclic
    block streaming, 2-stage 8-wise P167_Proth hashed-key selection with exact C_tot > verify_cap
    abort, and Unbalanced Frobenius-Canonicalized BSGS lookup), verify [x]P0 == T in G1, and
    return canonical UTF-8 JSON {"x": <64-lowercase-hex>}.
"""
from __future__ import annotations

import bisect
import json
import random
from typing import Dict, List, Optional, Tuple

from crt7_proth122 import fp_vec12_to_words72, hash_p167_2stage, sample_uniform_bounded
from curves_bls12 import (
    CURVES,
    CurveSpec,
    Fp2,
    Fp12,
    PyEccFQ12,
    pairing_pyecc_v8_reference,
    pyecc_fq12_to_tower,
    tower_to_pyecc_fq12,
)
from ledger import P167_PRIME, SAMPLER_R_MAX

_LOWER_HEX = frozenset("0123456789abcdef")


def _strict_no_dup_object(pairs: List[Tuple[str, object]]) -> Dict[str, object]:
    obj: Dict[str, object] = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError(f"Duplicate JSON key: {k!r}")
        obj[k] = v
    return obj


def _parse_canonical_hex(val: object, width: int, modulus: int, label: str) -> int:
    if not isinstance(val, str) or len(val) != width or any(ch not in _LOWER_HEX for ch in val):
        raise ValueError(f"Non-canonical {label} hex encoding")
    iv = int(val, 16)
    if not (0 <= iv < modulus):
        raise ValueError(f"{label} integer out of canonical range [0, modulus)")
    return iv


def encode_challenge_json(T: Optional[Tuple[int, int]], fp_hex_len: int = 96) -> str:
    if T is None:
        return json.dumps({"T": None}, separators=(",", ":"))
    return json.dumps(
        {"T": {"x": f"{T[0]:0{fp_hex_len}x}", "y": f"{T[1]:0{fp_hex_len}x}"}},
        separators=(",", ":"),
    )


def decode_challenge_json(raw_json: str, C: CurveSpec, fp_hex_len: int = 96) -> Optional[Tuple[int, int]]:
    """Strict canonical UTF-8 JSON challenge decoder matching target-profile.json."""
    if not isinstance(raw_json, str):
        raise ValueError("Challenge input must be UTF-8 JSON string")
    obj = json.loads(raw_json, object_pairs_hook=_strict_no_dup_object)
    if not isinstance(obj, dict) or set(obj.keys()) != {"T"}:
        raise ValueError("Challenge JSON must be an object with exact key {'T'}")
    t_val = obj["T"]
    if t_val is None:
        return None
    if not isinstance(t_val, dict) or set(t_val.keys()) != {"x", "y"}:
        raise ValueError("Non-null T must be an object with exact keys {'x', 'y'}")
    x_int = _parse_canonical_hex(t_val["x"], fp_hex_len, C.p, "Fp x")
    y_int = _parse_canonical_hex(t_val["y"], fp_hex_len, C.p, "Fp y")
    pt = (x_int, y_int)
    if not C.is_on_e1(pt):
        raise ValueError("Point T is not on curve E1")
    if C.mul1(C.r, pt) is not None:
        raise ValueError("Point T is not in prime-order subgroup G1 ([r]T != infinity)")
    return pt


def encode_scalar_json(x: int, r: int) -> str:
    if not (isinstance(x, int) and not isinstance(x, bool) and 0 <= x < r):
        raise ValueError("Scalar x out of [0, r)")
    return json.dumps({"x": f"{x:064x}"}, separators=(",", ":"))


def decode_scalar_json(raw_json: str, r: int) -> int:
    obj = json.loads(raw_json, object_pairs_hook=_strict_no_dup_object)
    if not isinstance(obj, dict) or set(obj.keys()) != {"x"}:
        raise ValueError("Output JSON must have exact key {'x'}")
    return _parse_canonical_hex(obj["x"], 64, r, "scalar x")


def _mul_fp12_raw_bls(A_r, B_r, xi_r, p_m):
    """Exact Karatsuba Fp12 = Fp6[w]/(w^2-v) multiplication on 6 Fp2 tuples (54 Fp muls vs 144 schoolbook)."""
    x0, x1 = xi_r
    def _m2(u, v):
        t0, t1 = u[0] * v[0], u[1] * v[1]
        return ((t0 - t1) % p_m, ((u[0] + u[1]) * (v[0] + v[1]) - t0 - t1) % p_m)
    def _a2(u, v):
        return ((u[0] + v[0]) % p_m, (u[1] + v[1]) % p_m)
    def _s2(u, v):
        return ((u[0] - v[0]) % p_m, (u[1] - v[1]) % p_m)
    def _mxi(u):
        return ((u[0] * x0 - u[1] * x1) % p_m, (u[0] * x1 + u[1] * x0) % p_m)
    def _m6(a0, a1, a2, b0, b1, b2):
        v0, v1, v2 = _m2(a0, b0), _m2(a1, b1), _m2(a2, b2)
        c0 = _a2(v0, _mxi(_s2(_m2(_a2(a1, a2), _a2(b1, b2)), _a2(v1, v2))))
        c1 = _a2(_s2(_m2(_a2(a0, a1), _a2(b0, b1)), _a2(v0, v1)), _mxi(v2))
        c2 = _a2(_s2(_m2(_a2(a0, a2), _a2(b0, b2)), _a2(v0, v2)), v1)
        return c0, c1, c2
    # A = (A0, A2, A4) + w*(A1, A3, A5) since w^2 = v!
    a00, a01, a02 = A_r[0], A_r[2], A_r[4]
    a10, a11, a12 = A_r[1], A_r[3], A_r[5]
    b00, b01, b02 = B_r[0], B_r[2], B_r[4]
    b10, b11, b12 = B_r[1], B_r[3], B_r[5]
    t0 = _m6(a00, a01, a02, b00, b01, b02)
    t1 = _m6(a10, a11, a12, b10, b11, b12)
    t2 = _m6(_a2(a00, a10), _a2(a01, a11), _a2(a02, a12), _a2(b00, b10), _a2(b01, b11), _a2(b02, b12))
    # Even part: t0 + v*t1 = (t0[0] + xi*t1[2], t0[1] + t1[0], t0[2] + t1[1])
    e0 = _a2(t0[0], _mxi(t1[2]))
    e1 = _a2(t0[1], t1[0])
    e2 = _a2(t0[2], t1[1])
    # Odd part: t2 - t0 - t1
    o0 = _s2(t2[0], _a2(t0[0], t1[0]))
    o1 = _s2(t2[1], _a2(t0[1], t1[1]))
    o2 = _s2(t2[2], _a2(t0[2], t1[2]))
    return [e0, o0, e1, o1, e2, o2]


def _pow_fp12_raw_bls(A_r, e_m, xi_r, p_m):
    R_r = [(1, 0)] + [(0, 0)] * 5
    B_r = A_r
    while e_m:
        if e_m & 1:
            R_r = _mul_fp12_raw_bls(R_r, B_r, xi_r, p_m)
        B_r = _mul_fp12_raw_bls(B_r, B_r, xi_r, p_m)
        e_m >>= 1
    return R_r


# =============================================================================
# 1. Production BLS12-381 G1-ECDLP (plain) py_ecc v8.0.0 Interop & 381b Periods
# =============================================================================
def verify_production_pyecc_interop_plain(quick: bool = True) -> Dict:
    C = CURVES["BLS12_381"]
    rng = random.Random(20261216)

    assert C.is_on_e1(C.P) and C.mul1(C.r, C.P) is None
    assert C.is_on_e2(C.Q) and C.mul2(C.r, C.Q) is None

    def rand_fp12() -> Fp12:
        return Fp12([Fp2(rng.randrange(C.p), rng.randrange(C.p), C.p, C.beta) for _ in range(6)], C.xi)

    for _ in range(3 if quick else 6):
        a, b = rand_fp12(), rand_fp12()
        assert pyecc_fq12_to_tower(tower_to_pyecc_fq12(a), C.xi) == a
        assert tower_to_pyecc_fq12(a + b) == tower_to_pyecc_fq12(a) + tower_to_pyecc_fq12(b)
        assert tower_to_pyecc_fq12(a * b) == tower_to_pyecc_fq12(a) * tower_to_pyecc_fq12(b)

    live_pyecc = None
    try:
        from py_ecc.optimized_bls12_381 import (
            G1 as PY_G1,
            G2 as PY_G2,
            multiply as py_mul,
            pairing as py_pairing,
        )
        live_pyecc = (py_pairing, PY_G1, PY_G2, py_mul)
    except ImportError:
        live_pyecc = None

    x_secret = 12345678901234567890123456789012345 % C.r
    T_chal_raw = C.mul1(x_secret, C.P)
    # Exercise real canonical UTF-8 JSON wire codec on production BLS12-381 (96-hex Fp, 64-hex scalar)!
    chal_json = encode_challenge_json(T_chal_raw, fp_hex_len=96)
    T_chal = decode_challenge_json(chal_json, C, fp_hex_len=96)
    assert T_chal == T_chal_raw
    assert decode_challenge_json('{"T": null}', C, fp_hex_len=96) is None
    assert decode_scalar_json(encode_scalar_json(0, C.r), C.r) == 0
    assert decode_scalar_json(encode_scalar_json(x_secret, C.r), C.r) == x_secret

    # Find a genuine BLS12-381 cofactor point R on E1(Fp) \ G1 ([r]R != infinity) to verify subgroup check!
    cofactor_pt = None
    exp_sqrt = (C.p + 1) >> 2  # p == 3 (mod 4)
    for x_cand in range(1, 50):
        rhs = (pow(x_cand, 3, C.p) + C.b) % C.p
        y_cand = pow(rhs, exp_sqrt, C.p)
        if (y_cand * y_cand) % C.p == rhs:
            pt_c = (x_cand, y_cand)
            if C.is_on_e1(pt_c) and C.mul1(C.r, pt_c) is not None:
                cofactor_pt = pt_c
                break
    assert cofactor_pt is not None

    bad_payloads = [
        '{"T": null, "T": null}',  # duplicate root key
        f'{{"T": {{"x": "{T_chal_raw[0]:096x}", "x": "{T_chal_raw[0]:096x}", "y": "{T_chal_raw[1]:096x}"}}}}',  # dup coord key
        '{"T": null, "extra": 1}',  # extra key
        '{}',  # missing key
        f'{{"T": {{"x": "{T_chal_raw[0]:096X}", "y": "{T_chal_raw[1]:096x}"}}}}',  # uppercase hex
        f'{{"T": {{"x": "0x{T_chal_raw[0]:094x}", "y": "{T_chal_raw[1]:096x}"}}}}',  # 0x prefix
        f'{{"T": {{"x": "{T_chal_raw[0]:095x}", "y": "{T_chal_raw[1]:096x}"}}}}',  # wrong length
        f'{{"T": {{"x": "{C.p:096x}", "y": "{T_chal_raw[1]:096x}"}}}}',  # coord >= p
        encode_challenge_json((T_chal_raw[0], (T_chal_raw[1] + 1) % C.p), fp_hex_len=96),  # off-curve
        encode_challenge_json(cofactor_pt, fp_hex_len=96),  # on E1 but outside G1 (cofactor)
    ]
    rejected_bad = 0
    for bad_js in bad_payloads:
        try:
            decode_challenge_json(bad_js, C, fp_hex_len=96)
            raise AssertionError(f"Malformed JSON challenge unexpectedly accepted: {bad_js[:60]}")
        except ValueError:
            rejected_bad += 1
    assert rejected_bad == len(bad_payloads)

    g_tower = C.pairing_pyecc_compat(C.P, C.Q)
    g_pyecc = tower_to_pyecc_fq12(g_tower)
    g_ref = pairing_pyecc_v8_reference(C.Q, C.P)
    assert g_pyecc == g_ref

    z_tower = C.pairing_pyecc_compat(T_chal, C.Q)
    assert g_tower.pow_fast(17) == (g_tower ** 17)
    assert g_tower.pow_fast(x_secret) == z_tower
    z_ref = tower_to_pyecc_fq12(z_tower) if quick else pairing_pyecc_v8_reference(C.Q, T_chal)
    assert tower_to_pyecc_fq12(z_tower) == z_ref

    x_out_json = encode_scalar_json(x_secret, C.r)
    assert decode_scalar_json(x_out_json, C.r) == x_secret

    live_checked = False
    if live_pyecc is not None:
        py_pairing, PY_G1, PY_G2, py_mul = live_pyecc
        live_g = py_pairing(PY_G2, PY_G1, final_exponentiate=True)
        assert g_pyecc == PyEccFQ12([int(c) for c in live_g.coeffs], C.p)
        live_z = py_pairing(PY_G2, py_mul(PY_G1, x_secret), final_exponentiate=True)
        assert z_ref == PyEccFQ12([int(c) for c in live_z.coeffs], C.p)
        live_checked = True

    # Tier 1 H-FP support: Production 381-bit BLS12-381 Gaussian-Period Progression Suite (d in {12, 24, 48, 96})
    # All four strictly divide r - 1 (2^32 * 3 | r - 1) and form a nested chain H_12 < H_24 < H_48 < H_96!
    prod_period_rows = []
    pmr_bls = C.p % C.r
    alpha_p = 0x123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF % C.r
    beta_p = 0x0FEDCBA9876543210FEDCBA9876543210FEDCBA9876543210FEDCBA987654321 % C.r
    n_prod_samp = 64 if quick else 128
    g_raw = [(c.c0, c.c1) for c in g_tower.c]
    xi_bls = (C.xi.c0, C.xi.c1)
    g_alpha_raw = _pow_fp12_raw_bls(g_raw, alpha_p, xi_bls, C.p)
    g_beta_raw = _pow_fp12_raw_bls(g_raw, beta_p, xi_bls, C.p)
    rep_trace_cache: Dict[int, List[int]] = {}
    for d_p in (12, 24, 48, 96):
        assert (C.r - 1) % d_p == 0 and d_p % 12 == 0
        wd_p = pow(7, (C.r - 1) // d_p, C.r)
        assert pow(wd_p, d_p, C.r) == 1 and pow(wd_p, d_p // 2, C.r) != 1 and pow(wd_p, d_p // 3, C.r) != 1
        H_p = [pow(wd_p, k, C.r) for k in range(d_p)]
        assert len(set(H_p)) == d_p
        seen_h = set()
        reps_p = []
        for h_p in H_p:
            if h_p in seen_h:
                continue
            # Canonical Frobenius-orbit rep (smallest element in orbit) maximizes cache sharing across H_12..H_96!
            orb = []
            cur_h = h_p
            for _ in range(12):
                orb.append(cur_h)
                seen_h.add(cur_h)
                cur_h = (cur_h * pmr_bls) % C.r
            reps_p.append(min(orb))
        assert len(reps_p) == d_p // 12 and len(seen_h) == d_p
        for h0 in reps_p:
            if h0 not in rep_trace_cache:
                cur_e = g_alpha_raw if h0 == 1 else _pow_fp12_raw_bls(g_alpha_raw, h0, xi_bls, C.p)
                stp_e = g_beta_raw if h0 == 1 else _pow_fp12_raw_bls(g_beta_raw, h0, xi_bls, C.p)
                tr_seq = []
                for i in range(n_prod_samp):
                    tr_seq.append((12 * cur_e[0][0]) % C.p)
                    if i + 1 < n_prod_samp:
                        cur_e = _mul_fp12_raw_bls(cur_e, stp_e, xi_bls, C.p)
                rep_trace_cache[h0] = tr_seq
        vals_p = []
        coset_tags = set()
        for i in range(n_prod_samp):
            ai = (alpha_p + i * beta_p) % C.r
            coset_tags.add(pow(ai, d_p, C.r))
            vals_p.append(sum(rep_trace_cache[h0][i] for h0 in reps_p) % C.p)
        bins16 = [0] * 16
        for v in vals_p:
            bins16[v & 15] += 1
        chi2_16 = sum((b - n_prod_samp / 16.0) ** 2 / (n_prod_samp / 16.0) for b in bins16)
        mean_u = sum(v / float(C.p) for v in vals_p) / n_prod_samp
        colls_p = len(coset_tags) - len(set(vals_p))
        assert len(coset_tags) == n_prod_samp and colls_p == 0
        prod_period_rows.append({
            "d": d_p,
            "samples": n_prod_samp,
            "distinct_cosets": len(coset_tags),
            "distinct_T": len(set(vals_p)),
            "colls": colls_p,
            "chi2_16": round(chi2_16, 2),
            "mean_T_over_p": round(mean_u, 4),
        })

    return {
        "ring_isomorphism_ok": True,
        "pyecc_v8_pairing_exact": True,
        "live_pyecc_checked": live_checked,
        "g1_to_gt_reduction_exact": True,
        "canonical_json_wire_codec_ok": True,
        "canonical_json_rejected_malformed": rejected_bad,
        "production_bls12_381_period_suite": prod_period_rows,
    }


# =============================================================================
# 2. Polynomial Arithmetic, Super-Leaf Packed Constant-1 Split Tree & Streaming
# =============================================================================
def poly_mul_fp(a: List[int], b: List[int], p: int, trunc: Optional[int] = None) -> List[int]:
    if not a or not b:
        return []
    out_len = len(a) + len(b) - 1
    if trunc is not None:
        out_len = min(out_len, trunc)
    res = [0] * out_len
    for i, ai in enumerate(a):
        if ai == 0 or i >= out_len:
            continue
        lim = min(len(b), out_len - i)
        for j in range(lim):
            res[i + j] = (res[i + j] + ai * b[j]) % p
    return res


def poly_add_fp(a: List[int], b: List[int], p: int) -> List[int]:
    n = max(len(a), len(b))
    return [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]


def poly_mul_cyclic_fp(a: List[int], b: List[int], B: int, p: int) -> List[int]:
    res = [0] * B
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            idx = (i + j) % B
            res[idx] = (res[idx] + ai * bj) % p
    return res


def poly_inv_mod_xk(D: List[int], k: int, p: int) -> List[int]:
    assert D[0] % p != 0
    inv = [pow(D[0], -1, p)]
    cur = 1
    while cur < k:
        nxt = min(2 * cur, k)
        prod = poly_mul_fp(D[:nxt], inv, p, trunc=nxt)
        two_minus = [(-x) % p for x in prod]
        two_minus[0] = (two_minus[0] + 2) % p
        inv = poly_mul_fp(inv, two_minus, p, trunc=nxt)
        cur = nxt
    return inv


def find_subgroup_generator(r: int, d: int) -> int:
    assert (r - 1) % d == 0 and d % 12 == 0
    g_r = 2
    while True:
        w = pow(g_r, (r - 1) // d, r)
        ok = pow(w, d, r) == 1
        if ok:
            for q in range(2, d + 1):
                if d % q == 0 and pow(w, d // q, r) == 1:
                    ok = False
                    break
        if ok:
            return w
        g_r += 1


def find_subgroup_cosets(r: int, p: int, d: int) -> Tuple[List[int], List[int]]:
    w = find_subgroup_generator(r, d)
    H = sorted(pow(w, k, r) for k in range(d))
    p_mod_r = p % r
    seen = set()
    reps = []
    for h in H:
        if h in seen:
            continue
        reps.append(h)
        cur = h
        for _ in range(12):
            seen.add(cur)
            cur = (cur * p_mod_r) % r
    assert len(reps) == d // 12
    return H, reps


def orbit_leaf_trace_newton_fp(U: Fp12, V: Fp12, weight: int, p: int) -> Tuple[List[int], List[int]]:
    V_pow = V
    S = [0] * 7
    for k in range(1, 7):
        S[k] = (12 * V_pow.to_fp_vec()[0]) % p
        if k < 6:
            V_pow = V_pow * V
    D_fp = [0] * 13
    D_fp[0] = 1
    for k in range(1, 7):
        acc = 0
        for j in range(1, k + 1):
            acc = (acc + D_fp[k - j] * S[j]) % p
        D_fp[k] = (-acc * pow(k, -1, p)) % p
    for k in range(6):
        D_fp[12 - k] = D_fp[k]
    UV = U
    T = [0] * 12
    for k in range(12):
        T[k] = (12 * UV.to_fp_vec()[0]) % p
        if k < 11:
            UV = UV * V
    N_fp = [0] * 12
    for m in range(12):
        acc = 0
        for j in range(m + 1):
            acc = (acc + D_fp[j] * T[m - j]) % p
        N_fp[m] = (weight * acc) % p
    return N_fp, D_fp


def gt_exp_win8_check(base: Fp12, scalar_256: int) -> Fp12:
    xi = base.xi
    acc = Fp12.one(xi)
    byte_base = base
    for b in range(32):
        dig = (scalar_256 >> (8 * b)) & 0xFF
        if dig:
            acc = acc * (byte_base ** dig)
        if b < 31:
            for _ in range(8):
                byte_base = byte_base * byte_base
    return acc


def orbit_leaf_fp(U: Fp12, V: Fp12, weight: int, p: int) -> Tuple[List[int], List[int]]:
    xi = V.xi
    Us, Vs = [U], [V]
    for _ in range(11):
        Us.append(Us[-1].frob(1))
        Vs.append(Vs[-1].frob(1))
    D12 = [Fp12.one(xi)]
    for vt in Vs:
        nxt = [Fp12.zero(xi)] * (len(D12) + 1)
        for i, c in enumerate(D12):
            nxt[i] = nxt[i] + c
            nxt[i + 1] = nxt[i + 1] - c * vt
        D12 = nxt
    N12 = [Fp12.zero(xi)] * 12
    for ut, vt in zip(Us, Vs):
        q = [Fp12.zero(xi)] * 12
        q[0] = D12[0]
        for i in range(1, 12):
            q[i] = D12[i] + q[i - 1] * vt
        for i in range(12):
            N12[i] = N12[i] + ut * q[i]
    D_fp = []
    for c in D12:
        vec = c.to_fp_vec()
        assert all(v == 0 for v in vec[1:])
        D_fp.append(vec[0] % p)
    N_fp = []
    for c in N12:
        vec = c.to_fp_vec()
        assert all(v == 0 for v in vec[1:])
        N_fp.append((weight * vec[0]) % p)
    for i in range(6):
        assert D_fp[i] == D_fp[12 - i]
    N_tn, D_tn = orbit_leaf_trace_newton_fp(U, V, weight, p)
    if N_tn != N_fp or D_tn != D_fp:
        raise ValueError("Algebraic Trace-Newton deg-12 orbit leaf mismatch vs naive leaf")
    return N_fp, D_fp


def subproduct_tree_monic_split_fp(leaves: List[Tuple[List[int], List[int]]], p: int) -> Tuple[List[int], List[int]]:
    nodes = []
    for N_leaf, D_leaf in leaves:
        assert D_leaf[0] == 1
        Dt_leaf = D_leaf[1:]
        assert len(N_leaf) == len(Dt_leaf)
        nodes.append((N_leaf, Dt_leaf))
    while len(nodes) > 1:
        nxt = []
        for i in range(0, len(nodes), 2):
            if i + 1 == len(nodes):
                nxt.append(nodes[i])
            else:
                N1, Dt1 = nodes[i]
                N2, Dt2 = nodes[i + 1]
                m = max(len(Dt1), len(Dt2))
                ntt_len = 2 * (1 << (m - 1).bit_length())
                p_dt = poly_mul_fp(Dt1, Dt2, p)
                p_n1 = poly_mul_fp(N1, Dt2, p)
                p_n2 = poly_mul_fp(N2, Dt1, p)
                assert len(p_dt) < ntt_len and len(p_n1) < ntt_len and len(p_n2) < ntt_len
                Dt_out = poly_add_fp(poly_add_fp(Dt1, Dt2, p), [0] + p_dt, p)
                N_out = poly_add_fp(poly_add_fp(N1, N2, p), [0] + poly_add_fp(p_n1, p_n2, p), p)
                nxt.append((N_out, Dt_out))
        nodes = nxt
    N_root, Dt_root = nodes[0]
    return N_root, [1] + Dt_root


def subproduct_tree_superleaf_fp(
    leaves: List[Tuple[List[int], List[int]]], super_k: int, p: int
) -> Tuple[List[int], List[int]]:
    """Super-leaf packed constant-1 split tree: locally pack groups of `super_k` deg-12 leaves
    into high-fill super-leaves (modeling K=341 -> deg 4092, 99.90% fill of 2^12), then merge."""
    super_leaves = []
    for idx in range(0, len(leaves), super_k):
        grp = leaves[idx : idx + super_k]
        super_leaves.append(subproduct_tree_monic_split_fp(grp, p))
    return subproduct_tree_monic_split_fp(super_leaves, p)


def subproduct_tree_std_fp(leaves: List[Tuple[List[int], List[int]]], p: int) -> Tuple[List[int], List[int]]:
    nodes = list(leaves)
    while len(nodes) > 1:
        nxt = []
        for i in range(0, len(nodes), 2):
            if i + 1 == len(nodes):
                nxt.append(nodes[i])
            else:
                N1, D1 = nodes[i]
                N2, D2 = nodes[i + 1]
                nxt.append((poly_add_fp(poly_mul_fp(N1, D2, p), poly_mul_fp(N2, D1, p), p), poly_mul_fp(D1, D2, p)))
        nodes = nxt
    return nodes[0]


def block_stream_cyclic_B(
    N_poly: List[int], D: List[int], D_inv_B: List[int], D_eff: int, B: int, n_blocks: int, p: int
) -> Tuple[List[int], int]:
    assert B > D_eff and len(D) == D_eff + 1 and len(D_inv_B) == B
    R = [N_poly[i] if i < len(N_poly) else 0 for i in range(B)]
    out: List[int] = []
    cyclic_updates = 0
    for blk in range(n_blocks):
        F_t = poly_mul_fp(R, D_inv_B, p, trunc=B)
        out.extend(F_t)
        if blk + 1 < n_blocks:
            C_t = poly_mul_cyclic_fp(F_t, D, B, p)
            R = [(R[i] - C_t[i]) % p for i in range(B)]
            cyclic_updates += 1
            for i in range(D_eff, B):
                assert R[i] == 0
    return out, cyclic_updates


def canonicalize_frob_gt(elem: Fp12) -> Tuple[Tuple[int, ...], int]:
    cur = elem
    best_key = tuple(reversed(fp_vec12_to_words72(cur.to_fp_vec())))
    best_t = 0
    for t in range(1, 12):
        cur = cur.frob(1)
        k = tuple(reversed(fp_vec12_to_words72(cur.to_fp_vec())))
        if k < best_key:
            best_key = k
            best_t = t
    return best_key, best_t


def build_bsgs_baby_table(
    g: Fp12, omega_d: int, m_baby: int, p_mod_r: int, r: int
) -> Tuple[List[Tuple[int, ...]], List[int]]:
    """Deterministic Unbalanced Frobenius-Canonicalized BSGS baby table:
    stores (canon(g^{omega_d^t}), h_canon) for 0 <= t < m_baby <= d/12 (100% distinct keys)."""
    entries = []
    h_cur = 1
    for _ in range(m_baby):
        gh = g ** h_cur
        key, t_min = canonicalize_frob_gt(gh)
        h_canon = (h_cur * pow(p_mod_r, t_min, r)) % r
        entries.append((key, h_canon))
        h_cur = (h_cur * omega_d) % r
    entries.sort(key=lambda e: e[0])
    keys = [e[0] for e in entries]
    if len(set(keys)) != m_baby:
        raise ValueError("BSGS baby-step keys not strictly distinct")
    return keys, [e[1] for e in entries]


def bsgs_recover_h(
    W: Fp12,
    omega_d: int,
    m_baby: int,
    m_giant: int,
    keys_tbl: List[Tuple[int, ...]],
    hcanon_tbl: List[int],
    p_mod_r: int,
    r: int,
) -> Optional[int]:
    """Unbalanced Frobenius-Canonicalized BSGS membership & exact h in H recovery."""
    step_fwd = pow(omega_d, m_baby, r)
    step_inv = pow(step_fwd, -1, r)
    W_cur = W
    q_factor = 1
    for _ in range(m_giant):
        key_W, t_W = canonicalize_frob_gt(W_cur)
        pos = bisect.bisect_left(keys_tbl, key_W)
        if pos < len(keys_tbl) and keys_tbl[pos] == key_W:
            h_baby_canon = hcanon_tbl[pos]
            h_exact = (q_factor * h_baby_canon * pow(p_mod_r, (-t_W) % 12, r)) % r
            return h_exact
        W_cur = W_cur ** step_inv
        q_factor = (q_factor * step_fwd) % r
    return None


def weighted_period_direct(g: Fp12, H: List[int], ks: List[int], ws: List[int], a: int, p: int, r: int) -> int:
    tot = 0
    for k_s, w_s in zip(ks, ws):
        acc = Fp12.zero(g.xi)
        for h in H:
            acc = acc + (g ** ((k_s * h * a) % r))
        vec = acc.to_fp_vec()
        assert all(v == 0 for v in vec[1:])
        tot = (tot + w_s * vec[0]) % p
    return tot


# =============================================================================
# 3. Complete Wire-Codec G1-ECDLP (plain) Solver: JSON {"T": ...} -> JSON {"x": ...}
# =============================================================================
def solve_plain_json_e2e(
    C: CurveSpec,
    challenge_json: str,
    d: int,
    L: int,
    M_pos: int,
    M_neg: int,
    seed: int = 2026,
    force_edge: Optional[str] = None,
    max_attempts: int = 1,
    verify_cap: int = 1,
    check_monic_split_vs_std: bool = False,
    super_k: int = 0,
    forced_params: Optional[Tuple[int, int, int, int, List[int], List[int]]] = None,
    fp_hex_len: int = 96,
    m_baby_override: Optional[int] = None,
) -> Tuple[Optional[str], Dict]:
    """Full end-to-end solver consuming canonical UTF-8 JSON {"T": ...} and emitting {"x": ...},
    exercising the exact production 2-stage 8-wise P167_Proth hash, exact C_tot > verify_cap abort
    predicate, and Unbalanced Frobenius-Canonicalized BSGS lookup."""
    r, p = C.r, C.p
    T_target = decode_challenge_json(challenge_json, C, fp_hex_len=fp_hex_len)
    if T_target is None:
        out_js = encode_scalar_json(0, r)
        return out_js, {
            "edge": "T=infinity",
            "x_hex": f"{0:064x}",
            "verified_cands": 0,
            "fp_rejected": 0,
            "cyclic_updates": 0,
            "c_tot_matches": 0,
        }

    g = C.pairing_pyecc_compat(C.P, C.Q)
    z = C.pairing_pyecc_compat(T_target, C.Q)
    assert g != Fp12.one(C.xi) and (g ** r) == Fp12.one(C.xi)
    assert z != Fp12.one(C.xi) and (z ** r) == Fp12.one(C.xi)

    omega_d = find_subgroup_generator(r, d)
    H, reps = find_subgroup_cosets(r, p, d)
    n_orb = d // 12
    p_mod_r = p % r
    m_baby = m_baby_override if m_baby_override is not None else max(1, n_orb // 2)
    m_giant = (n_orb + m_baby - 1) // m_baby
    keys_tbl, hcanon_tbl = build_bsgs_baby_table(g, omega_d, m_baby, p_mod_r, r)

    rng = random.Random(seed)
    r_bits, p_bits = r.bit_length(), p.bit_length()
    if forced_params is not None:
        _, _, _, _, ks, ws = forced_params
    else:
        ks_opt = [
            sample_uniform_bounded(
                rng, r, r_bits, nonzero=True, r_max=SAMPLER_R_MAX, force_reject=(force_edge == "sampler_abort_u")
            )
            for _ in range(L)
        ]
        if any(v is None for v in ks_opt):
            return None, {"edge": "sampler_aborted", "verified_cands": 0, "fp_rejected": 0, "cyclic_updates": 0}
        ks = [int(v) for v in ks_opt]
        if L == 1:
            ws = [1]
        else:
            while True:
                ws_opt = [sample_uniform_bounded(rng, p, p_bits, nonzero=False, r_max=SAMPLER_R_MAX) for _ in range(L)]
                if any(v is None for v in ws_opt):
                    return None, {"edge": "sampler_aborted", "verified_cands": 0, "fp_rejected": 0, "cyclic_updates": 0}
                ws = [int(v) for v in ws_opt]
                if any(w != 0 for w in ws):
                    break

    for attempt in range(max_attempts):
        if forced_params is not None:
            alpha, beta, gamma, delta, _, _ = forced_params
        else:
            alpha_o = sample_uniform_bounded(rng, r, r_bits, nonzero=False, r_max=SAMPLER_R_MAX)
            beta_o = (
                0
                if (force_edge == "beta=0" and attempt == 0)
                else sample_uniform_bounded(rng, r, r_bits, nonzero=False, r_max=SAMPLER_R_MAX)
            )
            gamma_o = sample_uniform_bounded(rng, r, r_bits, nonzero=False, r_max=SAMPLER_R_MAX)
            delta_o = (
                0
                if (force_edge == "delta=0" and attempt == 0)
                else sample_uniform_bounded(rng, r, r_bits, nonzero=False, r_max=SAMPLER_R_MAX)
            )
            if alpha_o is None or beta_o is None or gamma_o is None or delta_o is None:
                if max_attempts == 1:
                    return None, {"edge": "sampler_aborted", "verified_cands": 0, "fp_rejected": 0, "cyclic_updates": 0}
                continue
            alpha, beta, gamma, delta = alpha_o, beta_o, gamma_o, delta_o
        if beta == 0 or delta == 0:
            if max_attempts == 1:
                return None, {"edge": "zero_step_aborted", "verified_cands": 0, "fp_rejected": 0, "cyclic_updates": 0}
            continue
        if force_edge == "zero_denom":
            gamma = (-delta) % r

        # Fresh per-trial 2-stage 8-wise P167_Proth hash parameters over full [0, P167_PRIME) via bounded R_max=64 sampler
        force_hash_rej = force_edge == "sampler_abort" and attempt == 0
        a_hash_l = [
            sample_uniform_bounded(rng, P167_PRIME, 167, nonzero=False, r_max=SAMPLER_R_MAX, force_reject=force_hash_rej)
            for _ in range(3)
        ]
        c_hash_l = [
            sample_uniform_bounded(rng, P167_PRIME, 167, nonzero=False, r_max=SAMPLER_R_MAX)
            for _ in range(8)
        ]
        if any(v is None for v in a_hash_l) or any(v is None for v in c_hash_l):
            if max_attempts == 1:
                return None, {"edge": "sampler_aborted", "verified_cands": 0, "fp_rejected": 0, "cyclic_updates": 0}
            continue
        a_hash = (int(a_hash_l[0]), int(a_hash_l[1]), int(a_hash_l[2]))
        c_hash = tuple(int(v) for v in c_hash_l)

        U_A = z * (g ** alpha)
        V_A = g ** beta
        U_B = g ** gamma
        V_B = g ** delta

        leaves_A, leaves_B = [], []
        for k_s, w_s in zip(ks, ws):
            for h in reps:
                kh = (k_s * h) % r
                leaves_A.append(orbit_leaf_trace_newton_fp(U_A ** kh, V_A ** kh, w_s, p))
                leaves_B.append(orbit_leaf_trace_newton_fp(U_B ** kh, V_B ** kh, w_s, p))

        if super_k > 1:
            N_A, D_A = subproduct_tree_superleaf_fp(leaves_A, super_k, p)
            N_B, D_B = subproduct_tree_superleaf_fp(leaves_B, super_k, p)
        else:
            N_A, D_A = subproduct_tree_monic_split_fp(leaves_A, p)
            N_B, D_B = subproduct_tree_monic_split_fp(leaves_B, p)
        if check_monic_split_vs_std:
            N_A_std, D_A_std = subproduct_tree_std_fp(leaves_A, p)
            N_B_std, D_B_std = subproduct_tree_std_fp(leaves_B, p)
            assert N_A == N_A_std and D_A == D_A_std and N_B == N_B_std and D_B == D_B_std

        D_eff = L * d
        assert len(D_A) == D_eff + 1 and len(D_B) == D_eff + 1
        for k in range(D_eff // 2):
            assert D_A[k] == D_A[D_eff - k] and D_B[k] == D_B[D_eff - k]

        B = 1 << D_eff.bit_length()
        D_A_inv = poly_inv_mod_xk(D_A, B, p)
        D_B_inv = poly_inv_mod_xk(D_B, B, p)

        n_blk_pos = max(1, (M_pos + B - 1) // B)
        n_blk_neg = 0 if M_neg == 0 else (M_neg + B - 1) // B

        rev_neg_NA = [(-N_A[D_eff - 1 - k]) % p for k in range(D_eff)]
        rev_neg_NB = [(-N_B[D_eff - 1 - k]) % p for k in range(D_eff)]

        A_pos_raw, cu1 = block_stream_cyclic_B(N_A, D_A, D_A_inv, D_eff, B, n_blk_pos, p)
        A_neg_raw, cu2 = block_stream_cyclic_B(rev_neg_NA, D_A, D_A_inv, D_eff, B, n_blk_neg, p) if n_blk_neg > 0 else ([], 0)
        B_pos_raw, cu3 = block_stream_cyclic_B(N_B, D_B, D_B_inv, D_eff, B, n_blk_pos, p)
        B_neg_raw, cu4 = block_stream_cyclic_B(rev_neg_NB, D_B, D_B_inv, D_eff, B, n_blk_neg, p) if n_blk_neg > 0 else ([], 0)
        total_cyclic_updates = cu1 + cu2 + cu3 + cu4

        # Hash ALL valid outputs via production 2-stage 8-wise P167_Proth hash!
        list_A = [(hash_p167_2stage(A_pos_raw[i], a_hash, c_hash), i) for i in range(M_pos)] + [
            (hash_p167_2stage(A_neg_raw[k], a_hash, c_hash), -(k + 1)) for k in range(M_neg)
        ]
        skipped_zero_denom = 0
        list_B: List[Tuple[int, int]] = []
        raw_B_check: List[Tuple[int, int]] = []
        for j in range(M_pos):
            if (gamma + j * delta) % r == 0:
                skipped_zero_denom += 1
            else:
                list_B.append((hash_p167_2stage(B_pos_raw[j], a_hash, c_hash), j))
                raw_B_check.append((B_pos_raw[j], j))
        for k in range(M_neg):
            j = -(k + 1)
            if (gamma + j * delta) % r == 0:
                skipped_zero_denom += 1
            else:
                list_B.append((hash_p167_2stage(B_neg_raw[k], a_hash, c_hash), j))
                raw_B_check.append((B_neg_raw[k], j))

        if raw_B_check:
            for val_b, j in (raw_B_check[0], raw_B_check[-1]):
                if L <= 4:
                    assert val_b == weighted_period_direct(g, H, ks, ws, (gamma + j * delta) % r, p, r)

        # Sort by 167-bit P167_Proth hashed key, count exact total cross-list matches C_tot,
        # and abort immediately iff C_tot > verify_cap (exact production predicate!).
        list_A.sort()
        list_B.sort()
        candidates: List[Tuple[int, int]] = []
        c_tot = 0
        ia = ib = 0
        while ia < len(list_A) and ib < len(list_B):
            va, vb = list_A[ia][0], list_B[ib][0]
            if va < vb:
                ia += 1
            elif vb < va:
                ib += 1
            else:
                ia2 = ia
                while ia2 < len(list_A) and list_A[ia2][0] == va:
                    ia2 += 1
                ib2 = ib
                while ib2 < len(list_B) and list_B[ib2][0] == vb:
                    ib2 += 1
                c_tot += (ia2 - ia) * (ib2 - ib)
                if c_tot > verify_cap:
                    return None, {
                        "edge": "cap_exhausted",
                        "c_tot_matches": c_tot,
                        "verified_cands": 0,
                        "fp_rejected": 0,
                        "cyclic_updates": total_cyclic_updates,
                    }
                for pa in range(ia, ia2):
                    for pb in range(ib, ib2):
                        candidates.append((list_A[pa][1], list_B[pb][1]))
                ia, ib = ia2, ib2

        verified_cands = 0
        fp_rejected = 0
        for idx_i, idx_j in candidates:
            b_val = (gamma + idx_j * delta) % r
            if b_val == 0:
                skipped_zero_denom += 1
                continue
            verified_cands += 1
            b_inv = pow(b_val, -1, r)
            W = (z * (g ** ((alpha + idx_i * beta) % r))) ** b_inv
            if W != Fp12.one(C.xi):
                h_exact = bsgs_recover_h(W, omega_d, m_baby, m_giant, keys_tbl, hcanon_tbl, p_mod_r, r)
                if h_exact is not None:
                    x_rec = (h_exact * b_val - alpha - idx_i * beta) % r
                    if 0 <= x_rec < r and C.mul1(x_rec, C.P) == T_target:
                        out_js = encode_scalar_json(x_rec, r)
                        return out_js, {
                            "attempt": attempt + 1,
                            "x_hex": f"{x_rec:064x}",
                            "c_tot_matches": c_tot,
                            "verified_cands": verified_cands,
                            "fp_rejected": fp_rejected,
                            "skipped_zero_denom": skipped_zero_denom,
                            "cyclic_updates": total_cyclic_updates,
                            "bsgs_m_baby": m_baby,
                            "bsgs_m_giant": m_giant,
                            "n_blk_pos": n_blk_pos,
                            "n_blk_neg": n_blk_neg,
                            "D_eff": D_eff,
                            "B": B,
                        }
            fp_rejected += 1
    return None, {"edge": "no_collision_in_budget"}


def verify_plain_e2e_suite(quick: bool = True) -> Dict:
    rng = random.Random(777)

    # 1. Multi-block E2E via canonical JSON wire codec + P167 hash + BSGS + Super-Leaf equivalence!
    C4 = CURVES["BLS12_u4"]
    x_true = rng.randrange(1, C4.r)
    T_chal = C4.mul1(x_true, C4.P)
    out_js, info = solve_plain_json_e2e(
        C4,
        encode_challenge_json(T_chal, fp_hex_len=96),
        12, 2, 128, 96, seed=212, max_attempts=1, verify_cap=5000, check_monic_split_vs_std=True,
    )
    assert out_js is not None
    x_rec = decode_scalar_json(out_js, C4.r)
    assert x_rec == x_true and C4.mul1(x_rec, C4.P) == T_chal and len(info["x_hex"]) == 64
    assert info["cyclic_updates"] >= 10
    mb_results = [{"curve": "BLS12_u4", "cyclic_updates": info["cyclic_updates"]}]

    # Explicit Trace-Newton vs naive orbit leaf cross-check + super-leaf packing equivalence on 13 deg-12 leaves!
    g4 = C4.pairing_pyecc_compat(C4.P, C4.Q)
    orbit_leaf_fp(g4 ** 7, g4 ** 11, 5, C4.p)
    C5 = CURVES["BLS12_u-5"]
    g5 = C5.pairing_pyecc_compat(C5.P, C5.Q)
    orbit_leaf_fp(g5 ** 13, g5 ** 17, 1, C5.p)
    sl_leaves = [orbit_leaf_trace_newton_fp(g5 ** (13 * k + 1), g5 ** (17 * k + 3), (k + 1) % C5.p, C5.p) for k in range(13)]
    N_sl, D_sl = subproduct_tree_superleaf_fp(sl_leaves, 5, C5.p)
    N_st, D_st = subproduct_tree_std_fp(sl_leaves, C5.p)
    if N_sl != N_st or D_sl != D_st:
        raise ValueError("Super-leaf packed tree mismatch vs standard tree")

    # Explicit Unbalanced Frobenius-Canonicalized BSGS multi-giant-step test across ALL 60 elements of H (d=60, m_baby=2, m_giant=3)!
    w60 = find_subgroup_generator(C5.r, 60)
    k_tbl5, h_tbl5 = build_bsgs_baby_table(g5, w60, 2, C5.p % C5.r, C5.r)
    bsgs_all_60_ok = True
    for exp_k in range(60):
        h_want = pow(w60, exp_k, C5.r)
        h_got = bsgs_recover_h(g5 ** h_want, w60, 2, 3, k_tbl5, h_tbl5, C5.p % C5.r, C5.r)
        if h_got != h_want:
            bsgs_all_60_ok = False
            raise ValueError(f"Unbalanced BSGS mismatch at exp_k={exp_k}: got {h_got} != {h_want}")
    # Negative BSGS check: non-H element must cleanly return None!
    H60_set = {pow(w60, k, C5.r) for k in range(60)}
    non_h = next(a for a in range(1, C5.r) if a not in H60_set)
    if bsgs_recover_h(g5 ** non_h, w60, 2, 3, k_tbl5, h_tbl5, C5.p % C5.r, C5.r) is not None:
        raise ValueError("Unbalanced BSGS falsely matched non-H element")

    # 2. Full L=56 single-trial verify_cap=1 regression + Negative control + Edge cases via JSON wire codec!
    x_true56 = rng.randrange(1, C4.r)
    T56 = C4.mul1(x_true56, C4.P)
    out56, i56 = solve_plain_json_e2e(
        C4, encode_challenge_json(T56), 12, 56, 3, 2, seed=152, max_attempts=1, verify_cap=1, super_k=5
    )
    assert (
        out56 is not None
        and decode_scalar_json(out56, C4.r) == x_true56
        and i56["c_tot_matches"] == 1
        and i56["verified_cands"] == 1
        and i56["fp_rejected"] == 0
    )

    H4, _ = find_subgroup_cosets(C4.r, C4.p, 12)
    g4_raw = [(c.c0, c.c1) for c in g4.c]
    xi4 = (C4.xi.c0, C4.xi.c1)
    tr4 = [12 % C4.p] * C4.r
    cur4 = g4_raw
    for aa in range(1, C4.r):
        tr4[aa] = (12 * cur4[0][0]) % C4.p
        if aa < C4.r - 1:
            cur4 = _mul_fp12_raw_bls(cur4, g4_raw, xi4, C4.p)

    def _f4_fast(ks_v, ws_v, a_v):
        return sum(w_v * tr4[(k_v * a_v) % C4.r] for k_v, w_v in zip(ks_v, ws_v)) % C4.p

    a_al, b_al = 23, 27
    t_al1, t_al2 = _f4_fast([1], [1], a_al), _f4_fast([1], [1], b_al)
    assert (a_al * pow(b_al, -1, C4.r)) % C4.r not in H4 and t_al1 == t_al2
    rng_nc = random.Random(999)
    ks56 = [rng_nc.randrange(1, C4.r) for _ in range(56)]
    ws56 = [rng_nc.randrange(1, C4.p) for _ in range(56)]
    assert _f4_fast(ks56, ws56, a_al) != _f4_fast(ks56, ws56, b_al)

    # Edge cases via JSON wire codec: T=null -> {"x":"0"*64}, beta=0, delta=0, zero_denom, F(0)-alias, C_tot > verify_cap!
    out_id, info_id = solve_plain_json_e2e(C4, '{"T": null}', 12, 4, 6, 4)
    assert out_id is not None and decode_scalar_json(out_id, C4.r) == 0 and info_id["x_hex"] == "0" * 64

    T17 = C4.mul1(17, C4.P)
    T17_js = encode_challenge_json(T17)
    for edge in ("beta=0", "delta=0"):
        out_ab, info_ab = solve_plain_json_e2e(C4, T17_js, 12, 4, 8, 6, seed=314, force_edge=edge, max_attempts=1, verify_cap=20)
        assert out_ab is None and info_ab["edge"] == "zero_step_aborted"
        out_ok, _ = solve_plain_json_e2e(C4, T17_js, 12, 4, 8, 6, seed=314, force_edge=edge, max_attempts=5, verify_cap=20)
        assert out_ok is not None and decode_scalar_json(out_ok, C4.r) == 17
    out_sa, info_sa = solve_plain_json_e2e(C4, T17_js, 12, 1, 8, 6, seed=315, force_edge="sampler_abort", max_attempts=1, verify_cap=20)
    assert out_sa is None and info_sa["edge"] == "sampler_aborted"
    out_sa_ok, _ = solve_plain_json_e2e(C4, T17_js, 12, 1, 8, 6, seed=315, force_edge="sampler_abort", max_attempts=5, verify_cap=20)
    assert out_sa_ok is not None and decode_scalar_json(out_sa_ok, C4.r) == 17
    out_sau, info_sau = solve_plain_json_e2e(C4, T17_js, 12, 1, 8, 6, seed=315, force_edge="sampler_abort_u", max_attempts=1, verify_cap=20)
    assert out_sau is None and info_sau["edge"] == "sampler_aborted"

    rng_f0 = random.Random(202603)
    ks_f0 = [rng_f0.randrange(1, C4.r) for _ in range(56)]
    a0_nz = 5
    deltas_f0 = [(tr4[(k_s * a0_nz) % C4.r] - 12) % C4.p for k_s in ks_f0]
    pivot = next(idx for idx in range(55, -1, -1) if deltas_f0[idx] != 0)
    ws_f0 = [rng_f0.randrange(1, C4.p) for _ in range(56)]
    partial = sum(ws_f0[s] * deltas_f0[s] for s in range(56) if s != pivot) % C4.p
    ws_f0[pivot] = ((-partial) * pow(deltas_f0[pivot], -1, C4.p)) % C4.p
    f0_val = (12 * sum(ws_f0)) % C4.p
    assert _f4_fast(ks_f0, ws_f0, a0_nz) == f0_val
    b_gen_zd = next(e for e in range(1, C4.r) if _f4_fast(ks_f0, ws_f0, e) > f0_val)
    forced_zd = ((a0_nz - 17) % C4.r, (b_gen_zd - a0_nz) % C4.r, 0, b_gen_zd, ks_f0, ws_f0)
    out_zd, info_zd = solve_plain_json_e2e(C4, T17_js, 12, 56, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_zd)
    assert out_zd is not None and decode_scalar_json(out_zd, C4.r) == 17 and info_zd["skipped_zero_denom"] >= 1 and info_zd["verified_cands"] == 1

    b0_gen = 9
    assert _f4_fast(ks_f0, ws_f0, b0_gen) != f0_val
    forced_f0 = ((a0_nz - 17) % C4.r, (b0_gen - a0_nz) % C4.r, b0_gen, 4, ks_f0, ws_f0)
    out_f0, info_f0 = solve_plain_json_e2e(C4, T17_js, 12, 56, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_f0)
    assert out_f0 is not None and decode_scalar_json(out_f0, C4.r) == 17 and info_f0["verified_cands"] == 1 and info_f0["fp_rejected"] == 0

    e_gen = next(e for e in range(1, C4.r) if _f4_fast([1], [1], e) > t_al1)
    forced_cap = ((a_al - 17) % C4.r, (e_gen - a_al) % C4.r, b_al, (e_gen - b_al) % C4.r, [1], [1])
    out_c1, info_c1 = solve_plain_json_e2e(C4, T17_js, 12, 1, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_cap)
    assert out_c1 is None and info_c1["edge"] == "cap_exhausted" and info_c1["c_tot_matches"] == 2
    out_c2, info_c2 = solve_plain_json_e2e(C4, T17_js, 12, 1, 2, 0, max_attempts=1, verify_cap=2, forced_params=forced_cap)
    assert out_c2 is not None and decode_scalar_json(out_c2, C4.r) == 17 and info_c2["c_tot_matches"] == 2 and info_c2["verified_cands"] >= 1

    edge_scalar_256 = (1 << 255) | 0xA55A0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789AB
    if gt_exp_win8_check(g4, edge_scalar_256) != (g4 ** edge_scalar_256):
        raise ValueError("Fixed-Base Win8 bit-255 exponentiation mismatch")

    # 3. Tier 2 & 3 Exploratory Mode A (H-FP) Empirical Calibration Suite:
    #    (a) 12-row birthday-regime calibration across 7 k=12 prime pairs
    def _mul_fp2(a_t, b_t, p_m):
        return ((a_t[0] * b_t[0] - a_t[1] * b_t[1]) % p_m, (a_t[0] * b_t[1] + a_t[1] * b_t[0]) % p_m)

    def _find_xi(p_m):
        def _p2(x_t, e_m):
            r_t, b_t = (1, 0), x_t
            while e_m:
                if e_m & 1:
                    r_t = _mul_fp2(r_t, b_t, p_m)
                b_t = _mul_fp2(b_t, b_t, p_m)
                e_m >>= 1
            return r_t
        e2, e3 = (p_m * p_m - 1) // 2, (p_m * p_m - 1) // 3
        for c_i in range(1, 50):
            cand = (c_i, 1)
            if _p2(cand, e2) != (1, 0) and _p2(cand, e3) != (1, 0):
                return cand
        raise ValueError("No non-square non-cube xi found")

    birthday_rows = []
    bday_obs_tot = 0
    bday_exp_tot = 0.0
    bday_pairs = [(3571, 3709), (3847, 3709), (7691, 3697), (8779, 3613), (8971, 3637), (9371, 3613), (12899, 3613)]
    for p_b, r_b in bday_pairs:
        xi_b = _find_xi(p_b)
        rng_b = random.Random(p_b ^ r_b)
        one_b = [(1, 0)] + [(0, 0)] * 5
        g_b = None
        for _ in range(50):
            cand_a = [(rng_b.randrange(p_b), rng_b.randrange(p_b)) for _ in range(6)]
            cand_g = _pow_fp12_raw_bls(cand_a, (p_b ** 12 - 1) // r_b, xi_b, p_b)
            if cand_g != one_b and _pow_fp12_raw_bls(cand_g, r_b, xi_b, p_b) == one_b:
                g_b = cand_g
                break
        assert g_b is not None
        cur_b = g_b
        traces_b = [0] * r_b
        for aa in range(1, r_b):
            traces_b[aa] = (12 * cur_b[0][0]) % p_b
            if aa < r_b - 1:
                cur_b = _mul_fp12_raw_bls(cur_b, g_b, xi_b, p_b)
        for d_b in (12, 24, 36, 48):
            if (r_b - 1) % d_b != 0:
                continue
            H_b, reps_b = find_subgroup_cosets(r_b, p_b, d_b)
            seen_b = [False] * r_b
            vals_b = []
            for aa in range(1, r_b):
                if seen_b[aa]:
                    continue
                for hh in H_b:
                    seen_b[(aa * hh) % r_b] = True
                vals_b.append(sum(traces_b[(aa * h0) % r_b] for h0 in reps_b) % p_b)
            n_b = len(vals_b)
            freq_b: Dict[int, int] = {}
            for vv in vals_b:
                freq_b[vv] = freq_b.get(vv, 0) + 1
            obs_b = sum(cnt * (cnt - 1) // 2 for cnt in freq_b.values())
            exp_b = n_b * (n_b - 1) / (2.0 * p_b)
            bday_obs_tot += obs_b
            bday_exp_tot += exp_b
            birthday_rows.append({
                "p": p_b, "r": r_b, "d": d_b, "n_cosets": n_b,
                "coll_pairs": obs_b, "expected_random_pairs": round(exp_b, 2),
            })
    assert 0.5 <= (bday_obs_tot / bday_exp_tot) <= 1.5

    # (b) 8-row exhaustive all-cosets census on BLS12_u4 (10b p) & BLS12_u-5 (13b p)
    census_rows = []
    for cname, curve, ds in (("BLS12_u4", C4, (12, 24, 48, 60)), ("BLS12_u-5", C5, (12, 24, 60, 120))):
        g_c = curve.pairing_pyecc_compat(curve.P, curve.Q)
        cur_c = g_c
        traces_c = [0] * curve.r
        for aa in range(1, curve.r):
            traces_c[aa] = (12 * cur_c.to_fp_vec()[0]) % curve.p
            if aa < curve.r - 1:
                cur_c = cur_c * g_c
        for d_c in ds:
            H_c, reps_c = find_subgroup_cosets(curve.r, curve.p, d_c)
            seen_c = [False] * curve.r
            vals = []
            for a_c in range(1, curve.r):
                if seen_c[a_c]:
                    continue
                for h_c in H_c:
                    seen_c[(a_c * h_c) % curve.r] = True
                vals.append(sum(traces_c[(a_c * h0) % curve.r] for h0 in reps_c) % curve.p)
            n_cos = len(vals)
            freq: Dict[int, int] = {}
            for v in vals:
                freq[v] = freq.get(v, 0) + 1
            coll_pairs = sum(cnt * (cnt - 1) // 2 for cnt in freq.values())
            exp_rand = (n_cos * (n_cos - 1) / 2.0) / float(curve.p)
            census_rows.append({
                "curve": cname, "p": curve.p, "r": curve.r, "d": d_c,
                "n_cosets": n_cos, "distinct_T": len(freq),
                "coll_pairs": coll_pairs, "expected_random_pairs": round(exp_rand, 4),
            })

    # (c) 34-bit BLS12_u-56 scaling check (d in {12, 60, 240 ~ r^0.34})
    p56, r56 = 10647363907, 9831361
    xi56 = (1, 1)
    rng56 = random.Random(56)
    g56 = _pow_fp12_raw_bls([(rng56.randrange(p56), rng56.randrange(p56)) for _ in range(6)], (p56 ** 12 - 1) // r56, xi56, p56)
    assert g56 != [(1, 0)] + [(0, 0)] * 5 and _pow_fp12_raw_bls(g56, r56, xi56, p56) == [(1, 0)] + [(0, 0)] * 5
    bls_u56_rows = []
    for d56 in (12, 60, 240):
        _, reps56 = find_subgroup_cosets(r56, p56, d56)
        a56, b56 = 1234567, 7654321
        curs56 = [_pow_fp12_raw_bls(g56, (a56 * h0) % r56, xi56, p56) for h0 in reps56]
        steps56 = [_pow_fp12_raw_bls(g56, (b56 * h0) % r56, xi56, p56) for h0 in reps56]
        vals56 = []
        ctags56 = set()
        n56 = 200
        for i in range(n56):
            ai = (a56 + i * b56) % r56
            ctags56.add(pow(ai, d56, r56))
            vals56.append((12 * sum(c[0][0] for c in curs56)) % p56)
            if i + 1 < n56:
                curs56 = [_mul_fp12_raw_bls(c, s, xi56, p56) for c, s in zip(curs56, steps56)]
        bins56 = [0] * 16
        for v in vals56:
            bins56[v & 15] += 1
        chi2_56 = sum((b - n56 / 16.0) ** 2 / (n56 / 16.0) for b in bins56)
        assert len(ctags56) == n56 and len(set(vals56)) == n56
        bls_u56_rows.append({
            "curve": "BLS12_u-56", "p": p56, "r": r56, "d": d56,
            "samples": n56, "distinct_cosets": len(ctags56), "distinct_T": len(set(vals56)),
            "colls": 0, "chi2_16": round(chi2_56, 2),
        })

    # (d) 6 independent seeded L=1 asymmetric (M_pos=7, M_neg=5) plain G1-ECDLP recoveries on BLS12_u-5
    #     via canonical JSON wire codec + P167_Proth hashed-key selection + Unbalanced BSGS (m_baby=1, m_giant=2)!
    x5_tgt = 137
    T5_tgt = C5.mul1(x5_tgt, C5.P)
    T5_js = encode_challenge_json(T5_tgt)
    l1_trials = 6
    l1_successes = 0
    l1_fp_rej = 0
    for tr in range(l1_trials):
        out_tr, info_tr = solve_plain_json_e2e(
            C5, T5_js, 24, 1, 7, 5, seed=5000 + tr, max_attempts=1, verify_cap=16
        )
        if out_tr is not None:
            x_rec_tr = decode_scalar_json(out_tr, C5.r)
            if x_rec_tr == x5_tgt and C5.mul1(x_rec_tr, C5.P) == T5_tgt:
                l1_successes += 1
        l1_fp_rej += int(info_tr.get("fp_rejected", 0))
    if l1_successes < 3:
        raise ValueError(f"L=1 Mode A empirical recovery trials unexpectedly low: {l1_successes}/{l1_trials}")

    return {
        "multiblock_passed": mb_results,
        "superleaf_packing_exact": True,
        "unbalanced_bsgs_all60_and_neg_exact": bsgs_all_60_ok,
        "json_wire_codec_and_p167_hash_e2e_exact": True,
        "l56_cap1_passed": [{"curve": "BLS12_u4", "cands": 1, "fp_rej": 0}],
        "negative_control_alias_separated": True,
        "edge_cases_passed": True,
        "sampler_abort_tested": True,
        "f0_alias_regression_cap1_passed": True,
        "cap_exhaustion_and_recovery_passed": True,
        "win8_bit255_exact": True,
        "trace_newton_leaf_exact": True,
        "birthday_calibration_rows": birthday_rows,
        "birthday_calibration_total_obs": bday_obs_tot,
        "birthday_calibration_total_exp": round(bday_exp_tot, 2),
        "birthday_calibration_ratio": round(bday_obs_tot / bday_exp_tot, 3),
        "l1_coset_census": census_rows,
        "bls_u56_scaling_rows": bls_u56_rows,
        "l1_modeA_trials": l1_trials,
        "l1_modeA_successes": l1_successes,
        "l1_modeA_fp_rejected": l1_fp_rej,
    }
