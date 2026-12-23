"""End-to-end FAPI-2 (bls12-381-fixed-g2-invert-g1) solver, strict canonical JSON wire codec, non-generator Q & K_coll invariance verification, super-leaf packing check, Per-Candidate Node-0 BSGS, exact H-SC secant calibration, and 3-tier H-FP calibration suite."""
from __future__ import annotations

import bisect
import json
import math
import random
from typing import Dict, List, Optional, Tuple

from crt7_proth122 import fp_vec12_to_words72, hash_p167_2stage, sample_uniform_bounded
from curves_bls12 import (
    CURVES,
    CurveSpec,
    Fp2,
    Fp12,
    PyEccFQ12,
    PINNED_PYECC_V8_G0_COEFFS,
    PINNED_PYECC_V8_G7_11_COEFFS,
    pairing_pyecc_v8_reference,
    poly_coeffs_to_tower,
    pyecc_fq12_to_tower,
    tower_to_poly_coeffs,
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


def _encode_g1_pt(P: Optional[Tuple[int, int]], fp_hex_len: int = 96):
    if P is None:
        return None
    return {"x": f"{P[0]:0{fp_hex_len}x}", "y": f"{P[1]:0{fp_hex_len}x}"}


def _decode_g1_pt(val: object, C: CurveSpec, fp_hex_len: int = 96, allow_null: bool = True) -> Optional[Tuple[int, int]]:
    if val is None:
        if not allow_null:
            raise ValueError("G1 point infinity (null) is forbidden here")
        return None
    if not isinstance(val, dict) or set(val.keys()) != {"x", "y"}:
        raise ValueError("Non-null G1 point must have exact keys {'x', 'y'}")
    x_int = _parse_canonical_hex(val["x"], fp_hex_len, C.p, "Fp x")
    y_int = _parse_canonical_hex(val["y"], fp_hex_len, C.p, "Fp y")
    pt = (x_int, y_int)
    if not C.is_on_e1(pt):
        raise ValueError("Point is not on curve E1")
    if C.mul1(C.r, pt) is not None:
        raise ValueError("Point is not in prime-order subgroup G1 ([r]P != infinity)")
    return pt


def _encode_g2_pt(Q: Optional[Tuple[Fp2, Fp2]], fp_hex_len: int = 96):
    if Q is None:
        return None
    return {
        "x": [f"{Q[0].c0:0{fp_hex_len}x}", f"{Q[0].c1:0{fp_hex_len}x}"],
        "y": [f"{Q[1].c0:0{fp_hex_len}x}", f"{Q[1].c1:0{fp_hex_len}x}"],
    }


def _decode_g2_pt(val: object, C: CurveSpec, fp_hex_len: int = 96, allow_null: bool = True) -> Optional[Tuple[Fp2, Fp2]]:
    if val is None:
        if not allow_null:
            raise ValueError("G2 point infinity (null) is forbidden here")
        return None
    if not isinstance(val, dict) or set(val.keys()) != {"x", "y"}:
        raise ValueError("Non-null G2 point must have exact keys {'x', 'y'}")
    coords = []
    for k in ("x", "y"):
        arr = val[k]
        if not isinstance(arr, list) or len(arr) != 2:
            raise ValueError(f"G2 coordinate {k} must be a 2-element Fp2 list")
        c0 = _parse_canonical_hex(arr[0], fp_hex_len, C.p, f"G2 {k}[0]")
        c1 = _parse_canonical_hex(arr[1], fp_hex_len, C.p, f"G2 {k}[1]")
        coords.append(Fp2(c0, c1, C.p, C.beta))
    pt = (coords[0], coords[1])
    if not C.is_on_e2(pt):
        raise ValueError("Point is not on curve E2")
    if C.mul2(C.r, pt) is not None:
        raise ValueError("Point is not in prime-order subgroup G2 ([r]Q != infinity)")
    return pt


def _encode_gt_poly(coeffs: List[int], fp_hex_len: int = 96) -> List[str]:
    if len(coeffs) != 12:
        raise ValueError("GT polynomial encoding requires exactly 12 Fp coefficients")
    return [f"{c:0{fp_hex_len}x}" for c in coeffs]


def _decode_gt_poly(val: object, C: CurveSpec, fp_hex_len: int = 96) -> Tuple[List[int], Fp12]:
    if not isinstance(val, list) or len(val) != 12:
        raise ValueError("GT value must be a 12-element Fp coefficient list")
    coeffs = [_parse_canonical_hex(v, fp_hex_len, C.p, f"GT z[{i}]") for i, v in enumerate(val)]
    if all(c == 0 for c in coeffs):
        raise ValueError("Zero is not in GT")
    z_tower = poly_coeffs_to_tower(coeffs, C.xi)
    if z_tower.pow_fast(C.r) != Fp12.one(C.xi):
        raise ValueError("Fp12 element is outside GT (z^r != 1)")
    return coeffs, z_tower

def encode_challenge_json(Q: Optional[Tuple[Fp2, Fp2]], z_poly: List[int], fp_hex_len: int = 96) -> str:
    return json.dumps(
        {"Q": _encode_g2_pt(Q, fp_hex_len=fp_hex_len), "z": _encode_gt_poly(z_poly, fp_hex_len=fp_hex_len)},
        separators=(",", ":"),
    )


def decode_challenge_json(raw_json: str, C: CurveSpec, fp_hex_len: int = 96) -> Tuple[Tuple[Fp2, Fp2], List[int], Fp12]:
    """Strict canonical UTF-8 JSON challenge decoder for bls12-381-fixed-g2-invert-g1 (FAPI-2).
    Requires exact keys {'Q', 'z'}, Q nonidentity in G2 (Q != null, on E2, [r]Q == inf),
    and z in GT polynomial basis (12 canonical Fp hex, z != 0, z^r == 1)."""
    if not isinstance(raw_json, str):
        raise ValueError("Challenge input must be UTF-8 JSON string")
    obj = json.loads(raw_json, object_pairs_hook=_strict_no_dup_object)
    if not isinstance(obj, dict) or set(obj.keys()) != {"Q", "z"}:
        raise ValueError("Challenge JSON must have exact keys {'Q', 'z'}")
    Q_pt = _decode_g2_pt(obj["Q"], C, fp_hex_len=fp_hex_len, allow_null=False)
    assert Q_pt is not None
    z_poly, z_tower = _decode_gt_poly(obj["z"], C, fp_hex_len=fp_hex_len)
    return Q_pt, z_poly, z_tower


def encode_g1_output_json(P: Optional[Tuple[int, int]], fp_hex_len: int = 96) -> str:
    return json.dumps({"P": _encode_g1_pt(P, fp_hex_len=fp_hex_len)}, separators=(",", ":"))


def decode_g1_output_json(raw_json: str, C: CurveSpec, fp_hex_len: int = 96) -> Optional[Tuple[int, int]]:
    obj = json.loads(raw_json, object_pairs_hook=_strict_no_dup_object)
    if not isinstance(obj, dict) or set(obj.keys()) != {"P"}:
        raise ValueError("Output JSON must have exact key {'P'}")
    return _decode_g1_pt(obj["P"], C, fp_hex_len=fp_hex_len, allow_null=True)


def _sqrt_fp2_p3mod4(alpha: Fp2) -> Optional[Fp2]:
    p = alpha.p
    a, b = alpha.c0, alpha.c1
    if b == 0:
        r0 = pow(a, (p + 1) >> 2, p)
        if (r0 * r0) % p == a:
            return Fp2(r0, 0, p, alpha.beta)
        r1 = pow((-a) % p, (p + 1) >> 2, p)
        return Fp2(0, r1, p, alpha.beta)
    norm = (a * a + b * b) % p
    sn = pow(norm, (p + 1) >> 2, p)
    if (sn * sn) % p != norm:
        return None
    inv2 = (p + 1) >> 1
    for cand_sn in (sn, (-sn) % p):
        delta = ((a + cand_sn) * inv2) % p
        x0 = pow(delta, (p + 1) >> 2, p)
        if (x0 * x0) % p == delta and x0 != 0:
            x1 = (b * pow((2 * x0) % p, -1, p)) % p
            res = Fp2(x0, x1, p, alpha.beta)
            if res.sq() == alpha:
                return res
    return None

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
# 1. Production BLS12-381 FAPI-2 (Fixed-G2 -> Invert-G1) py_ecc v8.0.0 Interop
# =============================================================================
def verify_production_pyecc_interop(quick: bool = True) -> Dict:
    C = CURVES["BLS12_381"]
    rng = random.Random(20261216)

    assert C.is_on_e1(C.P) and C.mul1(C.r, C.P) is None
    assert C.is_on_e2(C.Q) and C.mul2(C.r, C.Q) is None

    def rand_fp12() -> Fp12:
        return Fp12([Fp2(rng.randrange(C.p), rng.randrange(C.p), C.p, C.beta) for _ in range(6)], C.xi)

    for _ in range(3 if quick else 6):
        a, b = rand_fp12(), rand_fp12()
        assert a.pow_fast(17) == (a ** 17)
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

    # Non-generator supplied challenge Q = [b]Q0 (b = 7 != 1) and target z = e(P0, Q)^a!
    b_secret = 7
    a_secret = 12345678901234567890123456789012345 % C.r
    Q_chal_raw = C.mul2(b_secret, C.Q)
    assert Q_chal_raw != C.Q

    g_tower = C.pairing_pyecc_compat(C.P, C.Q)
    g_pyecc = tower_to_pyecc_fq12(g_tower)
    g_ref = pairing_pyecc_v8_reference(C.Q, C.P)
    assert g_pyecc == g_ref
    assert list(g_pyecc.c) == PINNED_PYECC_V8_G0_COEFFS
    g7_11_py = tower_to_pyecc_fq12(C.pairing_pyecc_compat(C.mul1(7, C.P), C.mul2(11, C.Q)))
    assert list(g7_11_py.c) == PINNED_PYECC_V8_G7_11_COEFFS

    g_chal_tower = C.pairing_pyecc_compat(C.P, Q_chal_raw)
    assert g_chal_tower == g_tower.pow_fast(b_secret)
    z_tower_raw = g_chal_tower.pow_fast(a_secret)
    z_poly_raw = list(tower_to_pyecc_fq12(z_tower_raw).c)

    # Canonical JSON roundtrip on non-generator Q and 12-coeff polynomial-basis z
    chal_json = encode_challenge_json(Q_chal_raw, z_poly_raw, fp_hex_len=96)
    Q_dec, z_poly_dec, z_tower_dec = decode_challenge_json(chal_json, C, fp_hex_len=96)
    assert Q_dec == Q_chal_raw and z_poly_dec == z_poly_raw and z_tower_dec == z_tower_raw

    # Identity target z = [1, 0, ..., 0] with non-generator Q -> {"P": null}
    id_poly = [1] + [0] * 11
    Q_id, z_id_p, z_id_t = decode_challenge_json(encode_challenge_json(Q_chal_raw, id_poly, 96), C, 96)
    assert Q_id == Q_chal_raw and z_id_p == id_poly and z_id_t == Fp12.one(C.xi)
    assert decode_g1_output_json(encode_g1_output_json(None, 96), C, 96) is None

    # Exact 12-coeff pairing verification of solution P = [a]P0 against supplied Q (and != e(P, Q0))
    P_sol = C.mul1(a_secret, C.P)
    P_out_js = encode_g1_output_json(P_sol, fp_hex_len=96)
    assert decode_g1_output_json(P_out_js, C, fp_hex_len=96) == P_sol
    z_ver_tower = C.pairing_pyecc_compat(P_sol, Q_dec)
    assert list(tower_to_pyecc_fq12(z_ver_tower).c) == z_poly_dec
    assert z_ver_tower != g_tower.pow_fast(a_secret)  # Q != Q0 specificity

    # Exact K_coll(g) == K_coll(g0) challenge-invariance check on production BLS12-381 (d = 12):
    # T_{g_chal}(a) = sum_{h in H} g_chal^{ah} = sum_{h in H} g0^{(b*a)h} = T_{g0}(b*a)
    xi_bls = (C.xi.c0, C.xi.c1)
    g_raw = [(c.c0, c.c1) for c in g_tower.c]
    g_chal_raw = [(c.c0, c.c1) for c in g_chal_tower.c]
    for a_chk in (1, 13, 99991):
        t_gchal = (12 * _pow_fp12_raw_bls(g_chal_raw, a_chk, xi_bls, C.p)[0][0]) % C.p
        t_g0_ba = (12 * _pow_fp12_raw_bls(g_raw, (b_secret * a_chk) % C.r, xi_bls, C.p)[0][0]) % C.p
        assert t_gchal == t_g0_ba

    # Construct genuine BLS12-381 G2 cofactor point on E2(Fp2) \ G2 ([r]Q_cof != inf)
    cofactor_q = None
    for c0 in range(1, 50):
        xc = Fp2(c0, 1, C.p, C.beta)
        yc = _sqrt_fp2_p3mod4(xc * xc * xc + C.b2)
        if yc is not None:
            pt_q = (xc, yc)
            if C.is_on_e2(pt_q) and C.mul2(C.r, pt_q) is not None:
                cofactor_q = pt_q
                break
    assert cofactor_q is not None

    q_enc = json.dumps(_encode_g2_pt(Q_chal_raw, 96), separators=(",", ":"))
    z_enc = json.dumps(_encode_gt_poly(z_poly_raw, 96), separators=(",", ":"))
    qx0, qx1 = Q_chal_raw[0].c0, Q_chal_raw[0].c1
    qy0, qy1 = Q_chal_raw[1].c0, Q_chal_raw[1].c1
    bad_payloads = [
        f'{{"Q":{q_enc},"Q":{q_enc},"z":{z_enc}}}',  # dup root key
        f'{{"Q":{{"x":["{qx0:096x}","{qx1:096x}"],"x":["{qx0:096x}","{qx1:096x}"],"y":["{qy0:096x}","{qy1:096x}"]}},"z":{z_enc}}}',  # dup coord
        f'{{"Q":{q_enc},"z":{z_enc},"extra":1}}',  # extra key
        f'{{"Q":{q_enc}}}',  # missing z
        f'{{"Q":null,"z":{z_enc}}}',  # Q = null forbidden
        f'{{"Q":{{"x":["{qx0:096x}"],"y":["{qy0:096x}","{qy1:096x}"]}},"z":{z_enc}}}',  # Q.x len != 2
        f'{{"Q":{{"x":["{qx0:096X}","{qx1:096x}"],"y":["{qy0:096x}","{qy1:096x}"]}},"z":{z_enc}}}',  # uppercase hex
        f'{{"Q":{q_enc},"z":{json.dumps(["0x" + f"{z_poly_raw[0]:094x}"] + _encode_gt_poly(z_poly_raw, 96)[1:])}}}',  # 0x prefix
        f'{{"Q":{{"x":["{f"{qx0:096x}"[1:]}","{qx1:096x}"],"y":["{qy0:096x}","{qy1:096x}"]}},"z":{z_enc}}}',  # wrong length
        f'{{"Q":{{"x":["{C.p:096x}","{qx1:096x}"],"y":["{qy0:096x}","{qy1:096x}"]}},"z":{z_enc}}}',  # coord >= p
        encode_challenge_json((Q_chal_raw[0], Q_chal_raw[1] + 1), z_poly_raw, 96),  # off-curve Q
        encode_challenge_json(cofactor_q, z_poly_raw, 96),  # G2 cofactor Q
        f'{{"Q":{q_enc},"z":{json.dumps(_encode_gt_poly(z_poly_raw, 96)[:11])}}}',  # z len != 12
        encode_challenge_json(Q_chal_raw, [0] * 12, 96),  # z = 0 forbidden
        encode_challenge_json(Q_chal_raw, [2] + [0] * 11, 96),  # non-GT element (z^r != 1)
    ]
    rejected_bad = 0
    for bad_js in bad_payloads:
        try:
            decode_challenge_json(bad_js, C, fp_hex_len=96)
            raise AssertionError(f"Malformed FAPI-2 challenge unexpectedly accepted: {bad_js[:80]}")
        except ValueError:
            rejected_bad += 1
    assert rejected_bad == len(bad_payloads)

    live_checked = False
    if live_pyecc is not None:
        py_pairing, PY_G1, PY_G2, py_mul = live_pyecc
        live_g = py_pairing(PY_G2, PY_G1, final_exponentiate=True)
        assert g_pyecc == PyEccFQ12([int(c) for c in live_g.coeffs], C.p)
        live_z = py_pairing(py_mul(PY_G2, b_secret), py_mul(PY_G1, a_secret), final_exponentiate=True)
        assert z_poly_dec == [int(c) for c in live_z.coeffs]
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
        "fapi2_non_generator_reduction_exact": True,
        "kcoll_challenge_invariance_exact": True,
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




def orbit_leaf_torus12_fp(U: Fp12, V: Fp12, weight: int, p: int) -> Tuple[List[int], List[int]]:
    """Exact Tower-Torus12 deg-12 orbit leaf for U, V in G_T (cyclotomic norm 1: V^{p^6}=V^-1).
    Computes exact (N_fp, D_fp) using 156 F_p multiplications (zero F_p12 muls; <= 80,000 Ir!)."""
    xi_c = V.xi
    xi = (xi_c.c0 % p, xi_c.c1 % p)
    beta = xi_c.beta % p

    def fp2_add(x, y): return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)
    def fp2_sub(x, y): return ((x[0] - y[0]) % p, (x[1] - y[1]) % p)
    def fp2_neg(x): return ((-x[0]) % p, (-x[1]) % p)
    def fp2_mul(x, y):
        m0 = (x[0] * y[0]) % p
        m1 = (x[1] * y[1]) % p
        if beta == p - 1:
            m2 = ((x[0] + x[1]) * (y[0] + y[1])) % p
            return ((m0 - m1) % p, (m2 - m0 - m1) % p)
        return ((m0 + beta * m1) % p, (x[0] * y[1] + x[1] * y[0]) % p)
    def fp2_sqr(x):
        if beta == p - 1:
            return (((x[0] + x[1]) * (x[0] - x[1])) % p, (2 * x[0] * x[1]) % p)
        return fp2_mul(x, x)
    def fp2_mul_xi(x):
        if xi == (1, 1) and beta == p - 1:
            return ((x[0] - x[1]) % p, (x[0] + x[1]) % p)
        return fp2_mul(x, xi)

    def fp6_t(z, idx):
        return tuple((z.c[i].c0 % p, z.c[i].c1 % p) for i in idx)
    a = fp6_t(V, (0, 2, 4)); b = fp6_t(V, (1, 3, 5))
    c = fp6_t(U, (0, 2, 4)); d = fp6_t(U, (1, 3, 5))

    def fp6_mul(x, y):
        t0 = fp2_mul(x[0], y[0]); t1 = fp2_mul(x[1], y[1]); t2 = fp2_mul(x[2], y[2])
        t01 = fp2_mul(fp2_add(x[0], x[1]), fp2_add(y[0], y[1]))
        t12 = fp2_mul(fp2_add(x[1], x[2]), fp2_add(y[1], y[2]))
        t02 = fp2_mul(fp2_add(x[0], x[2]), fp2_add(y[0], y[2]))
        r0 = fp2_add(t0, fp2_mul_xi(fp2_sub(fp2_sub(t12, t1), t2)))
        r1 = fp2_add(fp2_sub(fp2_sub(t01, t0), t1), fp2_mul_xi(t2))
        r2 = fp2_add(fp2_sub(fp2_sub(t02, t0), t2), t1)
        return (r0, r1, r2)

    ac = fp6_mul(a, c); bd = fp6_mul(b, d)
    vbd = (fp2_mul_xi(bd[2]), bd[0], bd[1])
    p0 = tuple(fp2_add(x, x) for x in c)
    p1 = tuple(fp2_neg(fp2_add(fp2_sub(ac[i], vbd[i]), fp2_sub(ac[i], vbd[i]))) for i in range(3))
    s = tuple(fp2_add(x, x) for x in a)
    s0, s1, s2 = s
    s0_sq = fp2_sqr(s0); s1_sq = fp2_sqr(s1); s2_sq = fp2_sqr(s2)
    s1s2 = fp2_mul(s1, s2); s0s1 = fp2_mul(s0, s1); s0s2 = fp2_mul(s0, s2)
    s2_0 = fp2_add(s0_sq, fp2_mul_xi(fp2_add(s1s2, s1s2)))
    s2_1 = fp2_add(fp2_add(s0s1, s0s1), fp2_mul_xi(s2_sq))
    s2_2 = fp2_add(fp2_add(s0s2, s0s2), s1_sq)
    e1 = ((3 * s0[0]) % p, (3 * s0[1]) % p)
    xis1s2 = fp2_mul_xi(s1s2)
    t_e2 = fp2_sub(s0_sq, xis1s2)
    e2 = ((3 * t_e2[0]) % p, (3 * t_e2[1]) % p)
    s0_t = fp2_mul(s0, fp2_sub(s0_sq, ((3 * xis1s2[0]) % p, (3 * xis1s2[1]) % p)))
    e3 = fp2_add(fp2_add(s0_t, fp2_mul_xi(fp2_mul(s1, s1_sq))), fp2_mul_xi(fp2_mul_xi(fp2_mul(s2, s2_sq))))
    q0 = (1, 0); q1 = fp2_neg(e1); q2 = ((e2[0] + 3) % p, e2[1])
    q3 = fp2_neg(fp2_add(e3, fp2_add(e1, e1)))
    Q6 = [q0, q1, q2, q3, q2, q1, q0]
    c1 = (fp2_sub(s0, e1), s1, s2)
    c2 = (
        fp2_add(((e2[0] + 2) % p, e2[1]), fp2_sub(s2_0, ((3 * s0_sq[0]) % p, (3 * s0_sq[1]) % p))),
        fp2_sub(s2_1, ((3 * s0s1[0]) % p, (3 * s0s1[1]) % p)),
        fp2_sub(s2_2, ((3 * s0s2[0]) % p, (3 * s0s2[1]) % p)),
    )
    def tr62_mul(x, y):
        t = fp2_add(fp2_mul(x[0], y[0]), fp2_mul_xi(fp2_add(fp2_mul(x[1], y[2]), fp2_mul(x[2], y[1]))))
        return ((3 * t[0]) % p, (3 * t[1]) % p)
    t0_0 = ((3 * p0[0][0]) % p, (3 * p0[0][1]) % p); t0_1 = tr62_mul(p0, c1); t0_2 = tr62_mul(p0, c2)
    t1_0 = ((3 * p1[0][0]) % p, (3 * p1[0][1]) % p); t1_1 = tr62_mul(p1, c1); t1_2 = tr62_mul(p1, c2)
    P6 = [t0_0, fp2_add(t0_1, t1_0), fp2_add(t0_2, t1_1), fp2_add(t0_1, t1_2), fp2_add(t0_0, t1_1), t1_0]
    A = [z[0] for z in Q6]; B = [z[1] for z in Q6]
    neg_b = (-beta) % p
    a11 = (A[1]*A[1])%p; a22 = (A[2]*A[2])%p; a33 = (A[3]*A[3])%p
    a12 = (A[1]*A[2])%p; a13 = (A[1]*A[3])%p; a23 = (A[2]*A[3])%p
    b11 = (neg_b*B[1]*B[1])%p; b22 = (neg_b*B[2]*B[2])%p; b33 = (neg_b*B[3]*B[3])%p
    b12 = (neg_b*B[1]*B[2])%p; b13 = (neg_b*B[1]*B[3])%p; b23 = (neg_b*B[2]*B[3])%p
    D = [0] * 13
    D[0] = 1; D[1] = (2*A[1])%p; D[2] = (2*A[2]+a11+b11)%p
    D[3] = (2*(A[3]+a12+b12))%p; D[4] = (2*(A[2]+a13+b13)+a22+b22)%p
    D[5] = (2*(A[1]+a12+b12+a23+b23))%p; D[6] = (2+2*(a11+b11+a22+b22)+a33+b33)%p
    for k in range(6): D[12 - k] = D[k]
    PA = [z[0] for z in P6]; PB = [z[1] for z in P6]
    pa1 = [(x*A[1])%p for x in PA]; pa2 = [(x*A[2])%p for x in PA]; pa3 = [(x*A[3])%p for x in PA]
    pb1 = [(neg_b*x*B[1])%p for x in PB]; pb2 = [(neg_b*x*B[2])%p for x in PB]; pb3 = [(neg_b*x*B[3])%p for x in PB]
    N = [0] * 12; w2 = (2 * weight) % p
    for m in range(12):
        acc = 0
        for i in range(max(0, m - 6), min(6, m + 1)):
            j = m - i
            if j == 0 or j == 6: acc += PA[i]
            elif j == 1 or j == 5: acc += pa1[i] + pb1[i]
            elif j == 2 or j == 4: acc += pa2[i] + pb2[i]
            else: acc += pa3[i] + pb3[i]
        N[m] = (w2 * (acc % p)) % p
    return N, D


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
    N_t12, D_t12 = orbit_leaf_torus12_fp(U, V, weight, p)
    if N_tn != N_fp or D_tn != D_fp or N_t12 != N_fp or D_t12 != D_fp:
        raise ValueError("Tower-Torus12 / Trace-Newton deg-12 orbit leaf mismatch vs naive leaf")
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
# 3. Complete Wire-Codec FAPI-2 Solver: JSON {"Q","z"} -> JSON {"P": ...}
# =============================================================================
# 3. Single-List Self-Collision GT-DLP Core (ONE Tree, ONE Newton, ONE Stream)
# =============================================================================
def _solve_gt_dlp_core(
    C: CurveSpec,
    g: Fp12,
    z: Fp12,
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
    forced_params: Optional[Tuple[int, int, List[int], List[int]]] = None,
    m_baby_override: Optional[int] = None,
) -> Tuple[Optional[int], Dict]:
    """Single-List Self-Collision solver in GT solving g^x = z (1 <= x < r), exercising
    ONE subproduct tree, ONE Newton inversion, ONE signed palindromic stream [-M_neg, M_pos - 1],
    exact production 2-stage 6-wise P167_Proth hashing, exact C_tot > verify_cap abort predicate,
    direct U==1 / V==1 / U*V==1 (h=-1) checks, and per-candidate Node-0 Frobenius-Canonicalized
    BSGS recovery solving U = V^h."""
    r, p = C.r, C.p
    one_gt = Fp12.one(C.xi)
    assert g != one_gt and (g ** r) == one_gt
    assert z != one_gt and (z ** r) == one_gt

    omega_d = find_subgroup_generator(r, d)
    H, reps = find_subgroup_cosets(r, p, d)
    n_orb = d // 12
    p_mod_r = p % r
    m_baby = m_baby_override if m_baby_override is not None else max(1, n_orb // 2)
    m_giant = (n_orb + m_baby - 1) // m_baby
    inv2_r = pow(2, -1, r)

    rng = random.Random(seed)
    r_bits, p_bits = r.bit_length(), p.bit_length()
    if forced_params is not None:
        _, _, ks, ws = forced_params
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
            alpha, beta, _, _ = forced_params
        else:
            alpha_o = sample_uniform_bounded(rng, r, r_bits, nonzero=False, r_max=SAMPLER_R_MAX)
            beta_o = (
                0
                if (force_edge == "beta=0" and attempt == 0)
                else sample_uniform_bounded(rng, r, r_bits, nonzero=True, r_max=SAMPLER_R_MAX)
            )
            if alpha_o is None or beta_o is None:
                if max_attempts == 1:
                    return None, {"edge": "sampler_aborted", "verified_cands": 0, "fp_rejected": 0, "cyclic_updates": 0}
                continue
            alpha, beta = alpha_o, beta_o
        if beta == 0:
            if max_attempts == 1:
                return None, {"edge": "zero_step_aborted", "verified_cands": 0, "fp_rejected": 0, "cyclic_updates": 0}
            continue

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

        leaves_A = []
        for k_s, w_s in zip(ks, ws):
            for h in reps:
                kh = (k_s * h) % r
                leaves_A.append(orbit_leaf_trace_newton_fp(U_A ** kh, V_A ** kh, w_s, p))

        if super_k > 1:
            N_A, D_A = subproduct_tree_superleaf_fp(leaves_A, super_k, p)
        else:
            N_A, D_A = subproduct_tree_monic_split_fp(leaves_A, p)
        if check_monic_split_vs_std:
            N_A_std, D_A_std = subproduct_tree_std_fp(leaves_A, p)
            assert N_A == N_A_std and D_A == D_A_std

        D_eff = L * d
        assert len(D_A) == D_eff + 1
        for k in range(D_eff // 2):
            assert D_A[k] == D_A[D_eff - k]

        B = 1 << D_eff.bit_length()
        D_A_inv = poly_inv_mod_xk(D_A, B, p)

        n_blk_pos = max(1, (M_pos + B - 1) // B)
        n_blk_neg = 0 if M_neg == 0 else (M_neg + B - 1) // B

        rev_neg_NA = [(-N_A[D_eff - 1 - k]) % p for k in range(D_eff)]
        A_pos_raw, cu1 = block_stream_cyclic_B(N_A, D_A, D_A_inv, D_eff, B, n_blk_pos, p)
        A_neg_raw, cu2 = block_stream_cyclic_B(rev_neg_NA, D_A, D_A_inv, D_eff, B, n_blk_neg, p) if n_blk_neg > 0 else ([], 0)
        total_cyclic_updates = cu1 + cu2

        list_A = [(hash_p167_2stage(A_pos_raw[i], a_hash, c_hash), i) for i in range(M_pos)] + [
            (hash_p167_2stage(A_neg_raw[k], a_hash, c_hash), -(k + 1)) for k in range(M_neg)
        ]

        list_A.sort()
        candidates: List[Tuple[int, int]] = []
        c_tot = 0
        ia = 0
        while ia < len(list_A):
            va = list_A[ia][0]
            ia2 = ia + 1
            while ia2 < len(list_A) and list_A[ia2][0] == va:
                ia2 += 1
            run_len = ia2 - ia
            if run_len >= 2:
                c_tot += run_len * (run_len - 1) // 2
                if c_tot > verify_cap:
                    return None, {
                        "edge": "cap_exhausted",
                        "c_tot_matches": c_tot,
                        "verified_cands": 0,
                        "fp_rejected": 0,
                        "cyclic_updates": total_cyclic_updates,
                    }
                idxs = sorted(list_A[p_i][1] for p_i in range(ia, ia2))
                for p1 in range(run_len):
                    for p2 in range(p1 + 1, run_len):
                        candidates.append((idxs[p2], idxs[p1]))
            ia = ia2

        verified_cands = 0
        fp_rejected = 0
        for idx_i, idx_j in candidates:
            verified_cands += 1
            ci = (alpha + idx_i * beta) % r
            cj = (alpha + idx_j * beta) % r
            U = z * (g ** ci)
            V = z * (g ** cj)
            x_cand: Optional[int] = None
            match_mode = "bsgs"
            if U == one_gt:
                x_cand = (-ci) % r
                match_mode = "zero_point"
            elif V == one_gt:
                x_cand = (-cj) % r
                match_mode = "zero_point"
            elif (U * V) == one_gt:
                x_cand = (-(ci + cj) * inv2_r) % r
                match_mode = "mirror_neg1"
            else:
                keys_tbl, hcanon_tbl = build_bsgs_baby_table(V, omega_d, m_baby, p_mod_r, r)
                h_exact = bsgs_recover_h(U, omega_d, m_baby, m_giant, keys_tbl, hcanon_tbl, p_mod_r, r)
                if h_exact is not None and h_exact != 1 and (V ** h_exact) == U:
                    x_cand = ((h_exact * cj - ci) * pow((1 - h_exact) % r, -1, r)) % r
            if x_cand is not None and 1 <= x_cand < r and (g ** x_cand) == z:
                return x_cand, {
                    "attempt": attempt + 1,
                    "match_mode": match_mode,
                    "c_tot_matches": c_tot,
                    "verified_cands": verified_cands,
                    "fp_rejected": fp_rejected,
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

def solve_fapi2_json_e2e(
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
    forced_params: Optional[Tuple[int, int, List[int], List[int]]] = None,
    fp_hex_len: int = 96,
    m_baby_override: Optional[int] = None,
) -> Tuple[Optional[str], Dict]:
    """Consumes canonical UTF-8 JSON {"Q","z"} (nonidentity Q in G2, z in GT polynomial basis),
    returns {"P": null} iff z == 1, otherwise solves g^a = z for g = e(P0, Q), computes P = [a]P0,
    verifies all 12 polynomial-basis coefficients of e(P, Q) == z, and emits {"P": ...}."""
    Q_fixed, z_poly, z_tower = decode_challenge_json(challenge_json, C, fp_hex_len=fp_hex_len)
    if z_tower == Fp12.one(C.xi):
        out_js = encode_g1_output_json(None, fp_hex_len=fp_hex_len)
        return out_js, {
            "edge": "z=1",
            "P_is_null": True,
            "verified_cands": 0,
            "fp_rejected": 0,
            "cyclic_updates": 0,
            "c_tot_matches": 0,
        }

    g = C.pairing_pyecc_compat(C.P, Q_fixed)
    a_rec, info = _solve_gt_dlp_core(
        C, g, z_tower, d, L, M_pos, M_neg,
        seed=seed, force_edge=force_edge, max_attempts=max_attempts,
        verify_cap=verify_cap, check_monic_split_vs_std=check_monic_split_vs_std,
        super_k=super_k, forced_params=forced_params, m_baby_override=m_baby_override,
    )
    if a_rec is None:
        return None, info
    P_sol = C.mul1(a_rec, C.P)
    if P_sol is None or not C.is_on_e1(P_sol) or C.mul1(C.r, P_sol) is not None:
        raise ValueError("Constructed G1 point P failed subgroup check")
    if tower_to_poly_coeffs(C.pairing_pyecc_compat(P_sol, Q_fixed)) != z_poly:
        raise ValueError("Final 12-coefficient pairing verification e(P, Q) == z failed")
    info["a_recovered"] = a_rec
    return encode_g1_output_json(P_sol, fp_hex_len=fp_hex_len), info


def _make_fapi2_payload(C: CurveSpec, b_q: int, a_exp: int, fp_hex_len: int = 96) -> Tuple[str, Tuple[Fp2, Fp2], List[int]]:
    Q_fixed = C.mul2(b_q, C.Q)
    assert Q_fixed is not None
    g_q = C.pairing_pyecc_compat(C.P, Q_fixed)
    z_t = Fp12.one(C.xi) if a_exp == 0 else g_q.pow_fast(a_exp)
    z_poly = tower_to_poly_coeffs(z_t)
    return encode_challenge_json(Q_fixed, z_poly, fp_hex_len=fp_hex_len), Q_fixed, z_poly


def verify_e2e_suite(quick: bool = True) -> Dict:
    rng = random.Random(777)

    C4 = CURVES["BLS12_u4"]
    a_true = rng.randrange(1, C4.r)
    chal4_js, Q4_chal, z4_poly = _make_fapi2_payload(C4, b_q=5, a_exp=a_true, fp_hex_len=96)
    out_js, info = solve_fapi2_json_e2e(
        C4, chal4_js, 12, 1, 64, 64, seed=212, max_attempts=1, verify_cap=5000, check_monic_split_vs_std=True
    )
    assert out_js is not None
    P_rec = decode_g1_output_json(out_js, C4, fp_hex_len=96)
    assert P_rec == C4.mul1(a_true, C4.P) and tower_to_poly_coeffs(C4.pairing_pyecc_compat(P_rec, Q4_chal)) == z4_poly
    assert info["cyclic_updates"] >= 6
    mb_results = [{"curve": "BLS12_u4", "b_q": 5, "cyclic_updates": info["cyclic_updates"], "match_mode": info["match_mode"]}]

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

    w60 = find_subgroup_generator(C5.r, 60)
    V_test = g5 ** 19
    k_tbl5, h_tbl5 = build_bsgs_baby_table(V_test, w60, 2, C5.p % C5.r, C5.r)
    bsgs_all_60_ok = True
    for exp_k in range(60):
        h_want = pow(w60, exp_k, C5.r)
        h_got = bsgs_recover_h(V_test ** h_want, w60, 2, 3, k_tbl5, h_tbl5, C5.p % C5.r, C5.r)
        if h_got != h_want:
            bsgs_all_60_ok = False
            raise ValueError(f"Per-candidate BSGS mismatch at exp_k={exp_k}")
    H60_set = {pow(w60, k, C5.r) for k in range(60)}
    non_h = next(a for a in range(1, C5.r) if a not in H60_set)
    if bsgs_recover_h(V_test ** non_h, w60, 2, 3, k_tbl5, h_tbl5, C5.p % C5.r, C5.r) is not None:
        raise ValueError("Per-candidate BSGS falsely matched non-H element")

    chal_id_js, Q_id, _ = _make_fapi2_payload(C4, b_q=7, a_exp=0)
    out_id, info_id = solve_fapi2_json_e2e(C4, chal_id_js, 12, 1, 6, 6)
    assert out_id == '{"P":null}' and decode_g1_output_json(out_id, C4) is None and info_id["edge"] == "z=1"
    assert C4.pairing_pyecc_compat(None, Q_id) == Fp12.one(C4.xi)

    Q17_js, Q17, z17_p = _make_fapi2_payload(C4, b_q=7, a_exp=17)
    g4_q7 = C4.pairing_pyecc_compat(C4.P, Q17)
    H4, _ = find_subgroup_cosets(C4.r, C4.p, 12)
    g4_raw = [(c.c0, c.c1) for c in g4_q7.c]
    xi4 = (C4.xi.c0, C4.xi.c1)
    tr4 = [12 % C4.p] * C4.r
    cur4 = g4_raw
    for aa in range(1, C4.r):
        tr4[aa] = (12 * cur4[0][0]) % C4.p
        if aa < C4.r - 1:
            cur4 = _mul_fp12_raw_bls(cur4, g4_raw, xi4, C4.p)

    def _f4_fast(ks_v, ws_v, a_v):
        return sum(w_v * tr4[(k_v * a_v) % C4.r] for k_v, w_v in zip(ks_v, ws_v)) % C4.p

    inv7 = pow(7, -1, C4.r)
    a_al, b_al = (23 * inv7) % C4.r, (27 * inv7) % C4.r
    t_al1, t_al2 = _f4_fast([1], [1], a_al), _f4_fast([1], [1], b_al)
    assert (a_al * pow(b_al, -1, C4.r)) % C4.r not in H4 and t_al1 == t_al2
    rng_nc = random.Random(999)
    ks56 = [rng_nc.randrange(1, C4.r) for _ in range(56)]
    ws56 = [rng_nc.randrange(1, C4.p) for _ in range(56)]
    assert _f4_fast(ks56, ws56, a_al) != _f4_fast(ks56, ws56, b_al)

    P17_exp = C4.mul1(17, C4.P)
    out_ab, info_ab = solve_fapi2_json_e2e(C4, Q17_js, 12, 1, 16, 16, seed=314, force_edge="beta=0", max_attempts=1, verify_cap=200)
    assert out_ab is None and info_ab["edge"] == "zero_step_aborted"
    out_ok, _ = solve_fapi2_json_e2e(C4, Q17_js, 12, 1, 16, 16, seed=314, force_edge="beta=0", max_attempts=5, verify_cap=200)
    assert out_ok is not None and decode_g1_output_json(out_ok, C4) == P17_exp

    out_sa, info_sa = solve_fapi2_json_e2e(C4, Q17_js, 12, 1, 16, 16, seed=315, force_edge="sampler_abort", max_attempts=1, verify_cap=200)
    assert out_sa is None and info_sa["edge"] == "sampler_aborted"
    out_sa_ok, _ = solve_fapi2_json_e2e(C4, Q17_js, 12, 1, 16, 16, seed=315, force_edge="sampler_abort", max_attempts=5, verify_cap=200)
    assert out_sa_ok is not None and decode_g1_output_json(out_sa_ok, C4) == P17_exp
    out_sau, info_sau = solve_fapi2_json_e2e(C4, Q17_js, 12, 1, 16, 16, seed=315, force_edge="sampler_abort_u", max_attempts=1, verify_cap=200)
    assert out_sau is None and info_sau["edge"] == "sampler_aborted"

    forced_m1 = ((5 - 17) % C4.r, (-10) % C4.r, [1], [1])
    out_m1, info_m1 = solve_fapi2_json_e2e(C4, Q17_js, 12, 1, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_m1)
    assert out_m1 is not None and decode_g1_output_json(out_m1, C4) == P17_exp and info_m1["match_mode"] == "mirror_neg1"

    step_al = (b_al - a_al) % C4.r
    m_cap = 2
    while True:
        vals_cap = [tr4[(a_al + k * step_al) % C4.r] for k in range(m_cap)]
        pairs_cap = [(i, j) for j in range(m_cap) for i in range(j + 1, m_cap) if vals_cap[i] == vals_cap[j]]
        true_cap = [(i, j) for (i, j) in pairs_cap if ((a_al + i * step_al) * pow((a_al + j * step_al) % C4.r, -1, C4.r)) % C4.r in H4]
        if len(pairs_cap) >= 2 and len(true_cap) >= 1:
            break
        m_cap += 1
    forced_cap = ((a_al - 17) % C4.r, step_al, [1], [1])
    c_need = len(pairs_cap)
    out_c1, info_c1 = solve_fapi2_json_e2e(C4, Q17_js, 12, 1, m_cap, 0, max_attempts=1, verify_cap=c_need - 1, forced_params=forced_cap)
    assert out_c1 is None and info_c1["edge"] == "cap_exhausted" and info_c1["c_tot_matches"] == c_need
    out_c2, info_c2 = solve_fapi2_json_e2e(C4, Q17_js, 12, 1, m_cap, 0, max_attempts=1, verify_cap=c_need, forced_params=forced_cap)
    assert out_c2 is not None and decode_g1_output_json(out_c2, C4) == P17_exp and info_c2["c_tot_matches"] == c_need and info_c2["verified_cands"] >= 1

    edge_scalar_256 = (1 << 255) | 0xA55A0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789AB
    if gt_exp_win8_check(g4, edge_scalar_256) != (g4 ** edge_scalar_256):
        raise ValueError("Fixed-Base Win8 bit-255 exponentiation mismatch")

    # 3. Exploratory Calibration Suite (H-FP + Exact BLS12 H-SC Secant Coverage):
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

    secant_cov_rows = []
    for cname, uu, r_sc, d_sc, M_list in (
        ("BLS12_u4", 4, 241, 24, (4, 8)),
        ("BLS12_u-5", -5, 601, 24, (6, 12)),
        ("BLS12_u-38", -38, 2083693, 156, (120, 200, 260, 320, 346)),
    ):
        w_sc = find_subgroup_generator(r_sc, d_sc)
        u_mod = uu % r_sc
        u_inv = pow(u_mod, -1, r_sc)
        excl = {1, r_sc - 1, u_mod, (-u_mod) % r_sc, u_inv, (-u_inv) % r_sc}
        H_sc = [pow(w_sc, k, r_sc) for k in range(d_sc) if pow(w_sc, k, r_sc) not in excl]
        inv_1mh = [pow((1 - h) % r_sc, -1, r_sc) for h in H_sc]
        U_sc = bytearray(r_sc)
        prev_m = 0
        for M_sc in M_list:
            for i_i in range(prev_m, M_sc):
                for j_i in range(i_i):
                    for h_v, inv1 in zip(H_sc, inv_1mh):
                        U_sc[((h_v * j_i - i_i) * inv1) % r_sc] = 1
            prev_m = M_sc
            lam_sc = (M_sc * (M_sc - 1) * len(H_sc)) / (2.0 * r_sc)
            cov_sc = sum(U_sc) / float(r_sc)
            pois_sc = 1.0 - math.exp(-lam_sc)
            secant_cov_rows.append({
                "curve": cname, "u": uu, "r": r_sc, "d": d_sc, "M": M_sc,
                "lam": round(lam_sc, 5), "exact_cov": round(cov_sc, 5),
                "poisson_ref": round(pois_sc, 5), "ratio_vs_poisson": round(cov_sc / pois_sc, 5),
            })
    if not all(0.99 <= row["ratio_vs_poisson"] <= 1.15 for row in secant_cov_rows):
        raise ValueError(f"Secant coverage calibration out of expected range: {secant_cov_rows}")

    # Progressive early-exit + block-interleaved mod-wrap lifting + FIX-U 64b gate verification
    s1_t, k_t, m_wrap = 3, 3, 7
    seen_signed = set()
    for idx_u in range(2 * k_t * s1_t):
        blk, rem = divmod(idx_u, s1_t)
        t_b = blk // 2
        i_s = (t_b * s1_t + rem) if (blk % 2 == 0) else -(t_b * s1_t + rem) - 1
        seen_signed.add(i_s)
    assert seen_signed == set(range(-k_t * s1_t, k_t * s1_t)), "Block-interleaved bijection failed"
    lifts_a = [2 + a * m_wrap for a in range(3) if 2 + a * m_wrap < 18]
    assert 2 in lifts_a and 9 in lifts_a and 16 in lifts_a
    # Toy progressive early-exit + FIX-U gate on BLS12_u-5 (r=601, d=24, checkpoints M=6,10,14)
    w24_5 = find_subgroup_generator(C5.r, 24)
    H24_5 = [pow(w24_5, j, C5.r) for j in range(24)]
    H24_set = set(H24_5) - {1, C5.r - 1}
    rng_pg = random.Random(20261223)
    prog_hits, prog_chunks_sum, gate_opened, gate_aborted = 0, 0, 0, 0
    k_gate_toy = (3901 * (1 << 64)) // 9400
    for tr_i in range(24):
        u_coin = rng_pg.getrandbits(64)
        if u_coin >= k_gate_toy:
            gate_aborted += 1
            continue
        gate_opened += 1
        al_p = rng_pg.randrange(C5.r)
        be_p = rng_pg.randrange(1, C5.r)
        s_tgt = (137 + al_p) * pow(be_p, -1, C5.r) % C5.r
        hit_ck = 3
        found_p = False
        for ck_i, mk_h in enumerate((3, 5, 7), 1):
            # Test symmetric window [-mk_h, mk_h - 1]
            vals_k = {}
            for ii in range(-mk_h, mk_h):
                ai = (s_tgt + ii) % C5.r
                if ai == 0:
                    continue
                ctag = pow(ai, 24, C5.r)
                if ctag in vals_k:
                    jj = vals_k[ctag]
                    ratio_h = (ai * pow((s_tgt + jj) % C5.r, -1, C5.r)) % C5.r
                    if ratio_h in H24_set:
                        found_p = True
                        hit_ck = ck_i
                        break
                vals_k[ctag] = ii
            if found_p:
                break
        prog_chunks_sum += hit_ck
        if found_p:
            prog_hits += 1
    assert gate_opened >= 5 and gate_aborted >= 5 and prog_hits >= max(3, gate_opened // 2)
    assert prog_chunks_sum < 3 * gate_opened, "Progressive early-exit failed to save chunks"
    prog_fixu_ok = True

    a5_tgt = 137
    Q5_js, Q5_fix, z5_poly = _make_fapi2_payload(C5, b_q=11, a_exp=a5_tgt)
    l1_trials = 10
    l1_successes = 0
    l1_fp_rej = 0
    for tr in range(l1_trials):
        out_tr, info_tr = solve_fapi2_json_e2e(
            C5, Q5_js, 24, 1, 5, 5, seed=5000 + tr, max_attempts=1, verify_cap=16
        )
        if out_tr is not None:
            P_rec_tr = decode_g1_output_json(out_tr, C5)
            if P_rec_tr == C5.mul1(a5_tgt, C5.P) and tower_to_poly_coeffs(C5.pairing_pyecc_compat(P_rec_tr, Q5_fix)) == z5_poly:
                l1_successes += 1
        l1_fp_rej += int(info_tr.get("fp_rejected", 0))
    if l1_successes < 4:
        raise ValueError(f"Single-List L=1 FAPI-2 empirical recovery trials unexpectedly low: {l1_successes}/{l1_trials}")

    return {
        "multiblock_passed": mb_results,
        "superleaf_packing_exact": True,
        "unbalanced_bsgs_all60_and_neg_exact": bsgs_all_60_ok,
        "json_wire_codec_and_p167_hash_e2e_exact": True,
        "negative_control_alias_separated": True,
        "edge_cases_passed": True,
        "sampler_abort_tested": True,
        "mirror_neg1_recovery_passed": True,
        "cap_exhaustion_and_recovery_passed": True,
        "win8_bit255_exact": True,
        "trace_newton_leaf_exact": True,
        "birthday_calibration_rows": birthday_rows,
        "birthday_calibration_total_obs": bday_obs_tot,
        "birthday_calibration_total_exp": round(bday_exp_tot, 2),
        "birthday_calibration_ratio": round(bday_obs_tot / bday_exp_tot, 3),
        "l1_coset_census": census_rows,
        "bls_u56_scaling_rows": bls_u56_rows,
        "secant_coverage_calibration": secant_cov_rows,
        "progressive_fixu_and_mod_lift_exact": prog_fixu_ok,
        "l1_modeA_trials": l1_trials,
        "l1_modeA_successes": l1_successes,
        "l1_modeA_fp_rejected": l1_fp_rej,
    }
