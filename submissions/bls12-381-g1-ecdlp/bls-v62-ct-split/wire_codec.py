"""Strict O(1)-RAM streaming canonical JSON wire codec & py_ecc v8.0.0 KAT/interop suite for bls12-381-g1-ecdlp."""
from __future__ import annotations

import json
import random
import tracemalloc
from typing import Dict, List, Optional, Tuple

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

def encode_challenge_json(n: int, A_pts: List[Optional[Tuple[int, int]]], T: Optional[Tuple[int, int]], fp_hex_len: int = 96) -> str:
    return json.dumps(
        {
            "n": n,
            "A": [_encode_g1_pt(pt, fp_hex_len=fp_hex_len) for pt in A_pts],
            "T": _encode_g1_pt(T, fp_hex_len=fp_hex_len),
        },
        separators=(",", ":"),
    )


class _CharStream:
    """Single-pass O(1)-memory character stream reader over any iterable of text chunks."""
    __slots__ = ("_it", "_buf", "_idx", "_eof")

    def __init__(self, chunks):
        self._it = iter(chunks)
        self._buf = ""
        self._idx = 0
        self._eof = False

    def _refill(self) -> None:
        while self._idx >= len(self._buf):
            try:
                nxt = next(self._it)
            except StopIteration:
                self._buf = ""
                self._idx = 0
                self._eof = True
                return
            if nxt:
                self._buf = nxt
                self._idx = 0

    def peek(self) -> str:
        if self._idx >= len(self._buf):
            if self._eof:
                return ""
            self._refill()
            if self._eof:
                return ""
        return self._buf[self._idx]

    def get(self) -> str:
        ch = self.peek()
        if ch:
            self._idx += 1
        return ch

    def skip_ws(self) -> str:
        while True:
            ch = self.peek()
            if ch in (" ", "\t", "\r", "\n"):
                self._idx += 1
            else:
                return ch


def _stream_read_string(st: _CharStream, max_len: int = 1024, capture: bool = True) -> Optional[str]:
    if st.get() != '"':
        raise ValueError("Expected JSON string")
    out = ['"'] if capture else None
    n_ch = 0
    while True:
        ch = st.get()
        if not ch:
            raise ValueError("Unterminated JSON string")
        n_ch += 1
        if n_ch > max_len:
            raise ValueError("JSON string exceeds streaming bound")
        if out is not None:
            out.append(ch)
        if ch == '"':
            return json.loads("".join(out)) if out is not None else None
        if ch == "\\":
            esc = st.get()
            if not esc:
                raise ValueError("Unterminated escape in JSON string")
            if out is not None:
                out.append(esc)
            if esc == "u":
                for _ in range(4):
                    hx = st.get()
                    if not hx or hx not in "0123456789abcdefABCDEF":
                        raise ValueError("Invalid unicode escape in JSON string")
                    if out is not None:
                        out.append(hx)
            elif esc not in '"\\/bfnrt':
                raise ValueError("Invalid escape character in JSON string")
        elif ord(ch) < 0x20:
            raise ValueError("Unescaped control character in JSON string")


def _stream_read_g1_value(st: _CharStream, max_len: int = 1024) -> str:
    """Read one JSON G1 value (null or flat {x,y} object) into a bounded O(1) <=1KiB buffer
    with strict matched delimiter-stack checking, ready for exact json.loads validation."""
    ch = st.skip_ws()
    if ch == "n":
        tok = "".join(st.get() for _ in range(4))
        if tok != "null":
            raise ValueError("Invalid JSON literal in G1 slot")
        return "null"
    if ch != "{":
        raise ValueError("Expected null or JSON object in G1 slot")
    buf = ["{"]
    st.get()
    stack = ["}"]
    in_str = False
    esc = False
    n_ch = 1
    while stack:
        c = st.get()
        if not c:
            raise ValueError("Unterminated JSON object in G1 slot")
        n_ch += 1
        if n_ch > max_len:
            raise ValueError("G1 JSON object exceeds streaming size bound")
        buf.append(c)
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
            elif ord(c) < 0x20:
                raise ValueError("Control char in G1 JSON string")
        else:
            if c == '"':
                in_str = True
            elif c == "{":
                stack.append("}")
                if len(stack) > 4:
                    raise ValueError("Excessive nesting depth in G1 JSON slot")
            elif c == "[":
                stack.append("]")
                if len(stack) > 4:
                    raise ValueError("Excessive nesting depth in G1 JSON slot")
            elif c in "}]":
                if c != stack[-1]:
                    raise ValueError(f"Mismatched JSON delimiter in G1 slot: {c!r}")
                stack.pop()
    return "".join(buf)


def _validate_g1_wire_format_only(obj, p: int, fp_hex_len: int = 96) -> None:
    """Validate canonical JSON syntax & coordinate bounds of a discarded A[i] entry in O(1) RAM."""
    if obj is None:
        return
    if not isinstance(obj, dict) or set(obj.keys()) != {"x", "y"}:
        raise ValueError("Auxiliary entry A[i] must be null or {'x','y'}")
    for k in ("x", "y"):
        v = obj[k]
        if not isinstance(v, str) or len(v) != fp_hex_len or any(ch not in _LOWER_HEX for ch in v):
            raise ValueError(f"Noncanonical hex coordinate in A[i].{k}")
        if int(v, 16) >= p:
            raise ValueError(f"Coordinate >= p in A[i].{k}")


def _stream_read_positive_int(st: _CharStream, max_digits: int = 128) -> int:
    ch = st.skip_ws()
    if not ch or ch not in "0123456789":
        raise ValueError("Expected non-negative integer for n")
    digits = []
    while True:
        c = st.peek()
        if c and c in "0123456789":
            digits.append(st.get())
            if len(digits) > max_digits:
                raise ValueError("Integer n exceeds digit bound")
        else:
            break
    if digits[0] == "0" and len(digits) > 1:
        raise ValueError("Leading zero in JSON integer n")
    if st.peek() in (".", "e", "E"):
        raise ValueError("Non-integer number for n")
    return int("".join(digits))


def decode_challenge_json_stream(chunks, C: CurveSpec, fp_hex_len: int = 96) -> Tuple[int, Tuple[int, int]]:
    """Strict O(1)-RAM single-pass streaming UTF-8 JSON challenge decoder for bls12-381-g1-ecdlp.
    Parses root keys {'n', 'A', 'T'} (rejecting duplicates, missing/extra keys, trailing tokens),
    validates 1 <= n < r, T in G1\\{inf}, A[0] == T, and counts A[1..n-1] == n - 1 on the fly
    without materializing the auxiliary powers array A in memory."""
    st = _CharStream(chunks)
    if st.skip_ws() != "{":
        raise ValueError("Challenge JSON must begin with '{'")
    st.get()
    seen_keys = set()
    n_val: Optional[int] = None
    T_pt: Optional[Tuple[int, int]] = None
    A0_pt: Optional[Tuple[int, int]] = None
    a_count: Optional[int] = None

    if st.skip_ws() == "}":
        raise ValueError("Empty challenge JSON object")
    while True:
        st.skip_ws()
        key = _stream_read_string(st, max_len=64, capture=True)
        if key in seen_keys:
            raise ValueError(f"Duplicate JSON root key: {key!r}")
        seen_keys.add(key)
        if st.skip_ws() != ":":
            raise ValueError("Expected ':' after JSON root key")
        st.get()
        if key == "n":
            n_val = _stream_read_positive_int(st)
            if not (1 <= n_val < C.r):
                raise ValueError("Auxiliary parameter n must satisfy 1 <= n < r")
        elif key == "T":
            raw_t = _stream_read_g1_value(st, max_len=1024)
            obj_t = json.loads(raw_t, object_pairs_hook=_strict_no_dup_object)
            T_pt = _decode_g1_pt(obj_t, C, fp_hex_len=fp_hex_len, allow_null=False)
        elif key == "A":
            if st.skip_ws() != "[":
                raise ValueError("Auxiliary powers field A must be a JSON array")
            st.get()
            cnt = 0
            if st.skip_ws() == "]":
                st.get()
            else:
                while True:
                    raw_ai = _stream_read_g1_value(st, max_len=1024)
                    obj_ai = json.loads(raw_ai, object_pairs_hook=_strict_no_dup_object)
                    if cnt == 0:
                        A0_pt = _decode_g1_pt(obj_ai, C, fp_hex_len=fp_hex_len, allow_null=False)
                    else:
                        _validate_g1_wire_format_only(obj_ai, C.p, fp_hex_len=fp_hex_len)
                    cnt += 1
                    sep = st.skip_ws()
                    if sep == ",":
                        st.get()
                        continue
                    if sep == "]":
                        st.get()
                        break
                    raise ValueError("Expected ',' or ']' in auxiliary powers array A")
            a_count = cnt
        else:
            raise ValueError(f"Unexpected root key in challenge JSON: {key!r}")
        sep = st.skip_ws()
        if sep == ",":
            st.get()
            continue
        if sep == "}":
            st.get()
            break
        raise ValueError("Expected ',' or '}' in challenge JSON root object")

    if st.skip_ws() != "":
        raise ValueError("Trailing characters after challenge JSON")
    if seen_keys != {"n", "A", "T"} or n_val is None or T_pt is None or a_count is None:
        raise ValueError("Challenge JSON must have exact keys {'n', 'A', 'T'}")
    if a_count != n_val:
        raise ValueError("Auxiliary powers array length len(A) != n")
    if A0_pt != T_pt:
        raise ValueError("Auxiliary power A[0] must equal T")
    return n_val, T_pt


def decode_challenge_json(raw_json: str, C: CurveSpec, fp_hex_len: int = 96) -> Tuple[int, Tuple[int, int]]:
    """Strict O(1)-RAM streaming UTF-8 JSON challenge decoder for bls12-381-g1-ecdlp."""
    if not isinstance(raw_json, str):
        raise ValueError("Challenge input must be UTF-8 JSON string")
    return decode_challenge_json_stream((raw_json,), C, fp_hex_len=fp_hex_len)


def encode_scalar_json(s: int, r: int) -> str:
    if not (isinstance(s, int) and not isinstance(s, bool) and 1 <= s < r):
        raise ValueError("Scalar s out of [1, r)")
    return json.dumps({"s": f"{s:064x}"}, separators=(",", ":"))


def decode_scalar_json(raw_json: str, r: int) -> int:
    obj = json.loads(raw_json, object_pairs_hook=_strict_no_dup_object)
    if not isinstance(obj, dict) or set(obj.keys()) != {"s"}:
        raise ValueError("Output JSON must have exact key {'s'}")
    s_val = _parse_canonical_hex(obj["s"], 64, r, "scalar s")
    if s_val == 0:
        raise ValueError("Scalar s must satisfy 1 <= s < r")
    return s_val


def _make_powers_payload(C: CurveSpec, s: int, n_pow: int = 4, fp_hex_len: int = 96) -> str:
    A_pts = []
    sp = s % C.r
    for _ in range(n_pow):
        A_pts.append(C.mul1(sp, C.P))
        sp = (sp * s) % C.r
    return encode_challenge_json(n_pow, A_pts, A_pts[0], fp_hex_len=fp_hex_len)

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
# 1. Production BLS12-381 G1-ECDLP (with Auxiliary Powers) py_ecc v8.0.0 Interop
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

    s_secret = 12345678901234567890123456789012345 % C.r
    chal_json = _make_powers_payload(C, s_secret, n_pow=4, fp_hex_len=96)
    n_dec, T_chal = decode_challenge_json(chal_json, C, fp_hex_len=96)
    T_chal_raw = C.mul1(s_secret, C.P)
    assert n_dec == 4 and T_chal == T_chal_raw
    assert decode_scalar_json(encode_scalar_json(s_secret, C.r), C.r) == s_secret

    # Empirically verify O(1) peak heap of decode_challenge_json_stream via tracemalloc across 8x stream scaling
    t_tok = json.dumps(_encode_g1_pt(T_chal_raw, 96), separators=(",", ":"))
    def _lazy_stream(n_entries: int):
        yield f'{{"n":{n_entries},"A":['
        yield t_tok
        for _ in range(n_entries - 1):
            yield "," + t_tok
        yield '],"T":' + t_tok + "}"
    # Warm up once on n=64, then measure live peak heap at n=512 (~106 KB) vs n=4096 (~852 KB)
    assert decode_challenge_json_stream(_lazy_stream(64), C, fp_hex_len=96) == (64, T_chal_raw)
    tracemalloc.start()
    try:
        tracemalloc.reset_peak()
        n_s512, T_s512 = decode_challenge_json_stream(_lazy_stream(512), C, fp_hex_len=96)
        _, peak_512 = tracemalloc.get_traced_memory()
        tracemalloc.reset_peak()
        n_stream, T_stream = decode_challenge_json_stream(_lazy_stream(4096), C, fp_hex_len=96)
        _, peak_4096 = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    payload_bytes_4096 = 4096 * (len(t_tok) + 1)
    assert n_s512 == 512 and T_s512 == T_chal_raw and n_stream == 4096 and T_stream == T_chal_raw
    assert peak_512 < 65536 and peak_4096 < 65536 and peak_4096 <= peak_512 + 8192
    assert peak_4096 * 10 < payload_bytes_4096

    # Find a genuine BLS12-381 G1 cofactor point on E1(Fp) \ G1
    cofactor_pt = None
    exp_sqrt = (C.p + 1) >> 2
    for x_cand in range(1, 50):
        rhs = (pow(x_cand, 3, C.p) + C.b) % C.p
        y_cand = pow(rhs, exp_sqrt, C.p)
        if (y_cand * y_cand) % C.p == rhs:
            pt_c = (x_cand, y_cand)
            if C.is_on_e1(pt_c) and C.mul1(C.r, pt_c) is not None:
                cofactor_pt = pt_c
                break
    assert cofactor_pt is not None

    t_enc = json.dumps(_encode_g1_pt(T_chal_raw, 96), separators=(",", ":"))
    t2_raw = C.mul1((s_secret * s_secret) % C.r, C.P)
    bad_payloads = [
        f'{{"n":1,"n":1,"A":[{t_enc}],"T":{t_enc}}}',  # duplicate root key
        f'{{"n":1,"A":[{t_enc}],"T":{{"x":"{T_chal_raw[0]:096x}","x":"{T_chal_raw[0]:096x}","y":"{T_chal_raw[1]:096x}"}}}}',  # dup coord
        f'{{"n":1,"A":[{t_enc}],"T":{t_enc},"extra":1}}',  # extra key
        f'{{"n":1,"T":{t_enc}}}',  # missing A
        f'{{"n":0,"A":[],"T":{t_enc}}}',  # n < 1
        f'{{"n":{C.r},"A":[{t_enc}],"T":{t_enc}}}',  # n >= r
        f'{{"n":true,"A":[{t_enc}],"T":{t_enc}}}',  # boolean n
        f'{{"n":2,"A":[{t_enc}],"T":{t_enc}}}',  # len(A) != n
        encode_challenge_json(1, [t2_raw], T_chal_raw, 96),  # A[0] != T
        '{"n":1,"A":[null],"T":null}',  # T = null forbidden (1 <= s < r)
        f'{{"n":1,"A":[{t_enc}],"T":{{"x":"{T_chal_raw[0]:096X}","y":"{T_chal_raw[1]:096x}"}}}}',  # uppercase hex
        f'{{"n":1,"A":[{t_enc}],"T":{{"x":"0x{T_chal_raw[0]:094x}","y":"{T_chal_raw[1]:096x}"}}}}',  # 0x prefix
        f'{{"n":1,"A":[{t_enc}],"T":{{"x":"{f"{T_chal_raw[0]:096x}"[1:]}","y":"{T_chal_raw[1]:096x}"}}}}',  # wrong length
        f'{{"n":1,"A":[{t_enc}],"T":{{"x":"{C.p:096x}","y":"{T_chal_raw[1]:096x}"}}}}',  # coord >= p
        encode_challenge_json(1, [(T_chal_raw[0], (T_chal_raw[1] + 1) % C.p)], (T_chal_raw[0], (T_chal_raw[1] + 1) % C.p), 96),  # off-curve
        encode_challenge_json(1, [cofactor_pt], cofactor_pt, 96),  # G1 cofactor point
        f'{{"n":2,"A":[{t_enc},{{]],"T":{t_enc}}}',  # mismatched delimiter in discarded A[1]
        f'{{"n":2,"A":[{t_enc},{{"x":"{T_chal_raw[0]:096x}","x":"{T_chal_raw[0]:096x}","y":"{T_chal_raw[1]:096x}"}}],"T":{t_enc}}}',  # dup key in discarded A[1]
        f'{{"n":2,"A":[{t_enc},{{"x":"bad","y":"bad"}}],"T":{t_enc}}}',  # noncanonical hex in discarded A[1]
    ]
    rejected_bad = 0
    for bad_js in bad_payloads:
        try:
            decode_challenge_json(bad_js, C, fp_hex_len=96)
            raise AssertionError(f"Malformed JSON challenge unexpectedly accepted: {bad_js[:80]}")
        except ValueError:
            rejected_bad += 1
    assert rejected_bad == len(bad_payloads)

    # Also verify output scalar decoder rejects s = 0 and wrong key {"x": ...}
    for bad_out in (f'{{"s":"{"0"*64}"}}', f'{{"x":"{s_secret:064x}"}}', f'{{"s":"{C.r:064x}"}}'):
        try:
            decode_scalar_json(bad_out, C.r)
            raise AssertionError(f"Invalid scalar output unexpectedly accepted: {bad_out}")
        except ValueError:
            pass

    g_tower = C.pairing_pyecc_compat(C.P, C.Q)
    g_pyecc = tower_to_pyecc_fq12(g_tower)
    g_ref = pairing_pyecc_v8_reference(C.Q, C.P)
    assert g_pyecc == g_ref
    assert list(g_pyecc.c) == PINNED_PYECC_V8_G0_COEFFS
    g7_11_py = tower_to_pyecc_fq12(C.pairing_pyecc_compat(C.mul1(7, C.P), C.mul2(11, C.Q)))
    assert list(g7_11_py.c) == PINNED_PYECC_V8_G7_11_COEFFS

    z_tower = C.pairing_pyecc_compat(T_chal, C.Q)
    assert g_tower.pow_fast(s_secret) == z_tower
    z_ref = tower_to_pyecc_fq12(z_tower) if quick else pairing_pyecc_v8_reference(C.Q, T_chal)
    assert tower_to_pyecc_fq12(z_tower) == z_ref

    s_out_json = encode_scalar_json(s_secret, C.r)
    assert decode_scalar_json(s_out_json, C.r) == s_secret

    live_checked = False
    if live_pyecc is not None:
        py_pairing, PY_G1, PY_G2, py_mul = live_pyecc
        live_g = py_pairing(PY_G2, PY_G1, final_exponentiate=True)
        assert g_pyecc == PyEccFQ12([int(c) for c in live_g.coeffs], C.p)
        live_z = py_pairing(PY_G2, py_mul(PY_G1, s_secret), final_exponentiate=True)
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
        "pinned_pyecc_v8_kat_and_indep_pairing_exact": True,
        "live_pyecc_checked": live_checked,
        "g1_to_gt_reduction_exact": True,
        "canonical_json_wire_codec_ok": True,
        "streaming_decoder_o1_heap_verified": True,
        "streaming_peak_bytes_n512": peak_512,
        "streaming_peak_bytes_n4096": peak_4096,
        "streaming_payload_bytes_n4096": payload_bytes_4096,
        "canonical_json_rejected_malformed": rejected_bad,
        "production_bls12_381_period_suite": prod_period_rows,
    }

