"""End-to-end G1-ECDLP (bls12-381-g1-ecdlp, with auxiliary powers) solver, strict canonical JSON wire codec, super-leaf packing check, Unbalanced BSGS, and 3-tier Exploratory Mode A (H-FP) calibration suite."""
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

    # Verify strict O(1)-RAM streaming decode on a lazy 4,096-entry generator (never materializing A in RAM)
    t_tok = json.dumps(_encode_g1_pt(T_chal_raw, 96), separators=(",", ":"))
    def _lazy_stream_n4096():
        yield '{"n":4096,"A":['
        yield t_tok
        for _ in range(4095):
            yield "," + t_tok
        yield '],"T":' + t_tok + "}"
    n_stream, T_stream = decode_challenge_json_stream(_lazy_stream_n4096(), C, fp_hex_len=96)
    assert n_stream == 4096 and T_stream == T_chal_raw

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
# 3. Complete Wire-Codec G1-ECDLP Solver: JSON {"n","A","T"} -> JSON {"s": ...}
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
    forced_params: Optional[Tuple[int, int, int, int, List[int], List[int]]] = None,
    m_baby_override: Optional[int] = None,
) -> Tuple[Optional[int], Dict]:
    """Core GT-DLP solver using super-leaf packed constant-1 split tree, two-sided palindromic
    reversal, cyclic block streaming, 2-stage 8-wise P167_Proth hash, exact C_tot > verify_cap
    abort predicate, and Unbalanced Frobenius-Canonicalized BSGS lookup."""
    r, p = C.r, C.p
    assert g != Fp12.one(C.xi) and g.pow_fast(r) == Fp12.one(C.xi)
    assert z != Fp12.one(C.xi) and z.pow_fast(r) == Fp12.one(C.xi)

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
                    if 1 <= x_rec < r and (g ** x_rec) == z:
                        return x_rec, {
                            "attempt": attempt + 1,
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


def solve_ecdlp_json_e2e(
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
    """Consumes canonical UTF-8 JSON {"n","A","T"} (reading only n, T, and A[0] in O(1))
    and returns canonical UTF-8 JSON {"s": "<64-hex>"} satisfying 1 <= s < r and [s]P0 == T."""
    n_val, T_target = decode_challenge_json(challenge_json, C, fp_hex_len=fp_hex_len)
    g = C.pairing_pyecc_compat(C.P, C.Q)
    z = C.pairing_pyecc_compat(T_target, C.Q)
    s_rec, info = _solve_gt_dlp_core(
        C, g, z, d, L, M_pos, M_neg,
        seed=seed, force_edge=force_edge, max_attempts=max_attempts,
        verify_cap=verify_cap, check_monic_split_vs_std=check_monic_split_vs_std,
        super_k=super_k, forced_params=forced_params, m_baby_override=m_baby_override,
    )
    if s_rec is None:
        return None, info
    if not (1 <= s_rec < C.r and C.mul1(s_rec, C.P) == T_target):
        raise ValueError("Recovered scalar failed final G1 verification [s]P0 == T")
    info["n_in"] = n_val
    info["s_hex"] = f"{s_rec:064x}"
    return encode_scalar_json(s_rec, C.r), info


def verify_e2e_suite(quick: bool = True) -> Dict:
    rng = random.Random(777)

    # 1. Multi-block E2E via canonical JSON wire codec {"n","A","T"} -> {"s"} + P167 hash + BSGS + Super-Leaf!
    C4 = CURVES["BLS12_u4"]
    s_true = rng.randrange(1, C4.r)
    chal4_js = _make_powers_payload(C4, s_true, n_pow=4, fp_hex_len=96)
    out_js, info = solve_ecdlp_json_e2e(
        C4, chal4_js, 12, 2, 128, 96, seed=212, max_attempts=1, verify_cap=5000, check_monic_split_vs_std=True
    )
    assert out_js is not None
    s_rec = decode_scalar_json(out_js, C4.r)
    assert s_rec == s_true and C4.mul1(s_rec, C4.P) == C4.mul1(s_true, C4.P) and len(info["s_hex"]) == 64
    assert info["cyclic_updates"] >= 10
    mb_results = [{"curve": "BLS12_u4", "cyclic_updates": info["cyclic_updates"]}]

    # Trace-Newton vs naive leaf + super-leaf packing equivalence on 13 deg-12 leaves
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

    # Unbalanced BSGS across ALL 60 elements of H + non-H negative test
    w60 = find_subgroup_generator(C5.r, 60)
    k_tbl5, h_tbl5 = build_bsgs_baby_table(g5, w60, 2, C5.p % C5.r, C5.r)
    bsgs_all_60_ok = True
    for exp_k in range(60):
        h_want = pow(w60, exp_k, C5.r)
        h_got = bsgs_recover_h(g5 ** h_want, w60, 2, 3, k_tbl5, h_tbl5, C5.p % C5.r, C5.r)
        if h_got != h_want:
            bsgs_all_60_ok = False
            raise ValueError(f"Unbalanced BSGS mismatch at exp_k={exp_k}")
    H60_set = {pow(w60, k, C5.r) for k in range(60)}
    non_h = next(a for a in range(1, C5.r) if a not in H60_set)
    if bsgs_recover_h(g5 ** non_h, w60, 2, 3, k_tbl5, h_tbl5, C5.p % C5.r, C5.r) is not None:
        raise ValueError("Unbalanced BSGS falsely matched non-H element")

    # 2. Full L=56 single-trial verify_cap=1 regression + Negative control + Edge cases!
    s_true56 = rng.randrange(1, C4.r)
    out56, i56 = solve_ecdlp_json_e2e(
        C4, _make_powers_payload(C4, s_true56, n_pow=3), 12, 56, 3, 2, seed=152, max_attempts=1, verify_cap=1, super_k=5
    )
    assert (
        out56 is not None
        and decode_scalar_json(out56, C4.r) == s_true56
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

    T17_js = _make_powers_payload(C4, 17, n_pow=3)
    for edge in ("beta=0", "delta=0"):
        out_ab, info_ab = solve_ecdlp_json_e2e(C4, T17_js, 12, 4, 8, 6, seed=314, force_edge=edge, max_attempts=1, verify_cap=20)
        assert out_ab is None and info_ab["edge"] == "zero_step_aborted"
        out_ok, _ = solve_ecdlp_json_e2e(C4, T17_js, 12, 4, 8, 6, seed=314, force_edge=edge, max_attempts=5, verify_cap=20)
        assert out_ok is not None and decode_scalar_json(out_ok, C4.r) == 17
    out_sa, info_sa = solve_ecdlp_json_e2e(C4, T17_js, 12, 1, 8, 6, seed=315, force_edge="sampler_abort", max_attempts=1, verify_cap=20)
    assert out_sa is None and info_sa["edge"] == "sampler_aborted"
    out_sa_ok, _ = solve_ecdlp_json_e2e(C4, T17_js, 12, 1, 8, 6, seed=315, force_edge="sampler_abort", max_attempts=5, verify_cap=20)
    assert out_sa_ok is not None and decode_scalar_json(out_sa_ok, C4.r) == 17
    out_sau, info_sau = solve_ecdlp_json_e2e(C4, T17_js, 12, 1, 8, 6, seed=315, force_edge="sampler_abort_u", max_attempts=1, verify_cap=20)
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
    out_zd, info_zd = solve_ecdlp_json_e2e(C4, T17_js, 12, 56, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_zd)
    assert out_zd is not None and decode_scalar_json(out_zd, C4.r) == 17 and info_zd["skipped_zero_denom"] >= 1 and info_zd["verified_cands"] == 1

    b0_gen = 9
    assert _f4_fast(ks_f0, ws_f0, b0_gen) != f0_val
    forced_f0 = ((a0_nz - 17) % C4.r, (b0_gen - a0_nz) % C4.r, b0_gen, 4, ks_f0, ws_f0)
    out_f0, info_f0 = solve_ecdlp_json_e2e(C4, T17_js, 12, 56, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_f0)
    assert out_f0 is not None and decode_scalar_json(out_f0, C4.r) == 17 and info_f0["verified_cands"] == 1 and info_f0["fp_rejected"] == 0

    e_gen = next(e for e in range(1, C4.r) if _f4_fast([1], [1], e) > t_al1)
    forced_cap = ((a_al - 17) % C4.r, (e_gen - a_al) % C4.r, b_al, (e_gen - b_al) % C4.r, [1], [1])
    out_c1, info_c1 = solve_ecdlp_json_e2e(C4, T17_js, 12, 1, 2, 0, max_attempts=1, verify_cap=1, forced_params=forced_cap)
    assert out_c1 is None and info_c1["edge"] == "cap_exhausted" and info_c1["c_tot_matches"] == 2
    out_c2, info_c2 = solve_ecdlp_json_e2e(C4, T17_js, 12, 1, 2, 0, max_attempts=1, verify_cap=2, forced_params=forced_cap)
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

    # (d) 6 independent seeded L=1 asymmetric (M_pos=7, M_neg=5) G1-ECDLP recoveries on BLS12_u-5
    s5_tgt = 137
    T5_js = _make_powers_payload(C5, s5_tgt, n_pow=4)
    l1_trials = 6
    l1_successes = 0
    l1_fp_rej = 0
    for tr in range(l1_trials):
        out_tr, info_tr = solve_ecdlp_json_e2e(
            C5, T5_js, 24, 1, 7, 5, seed=5000 + tr, max_attempts=1, verify_cap=16
        )
        if out_tr is not None:
            s_rec_tr = decode_scalar_json(out_tr, C5.r)
            if s_rec_tr == s5_tgt and C5.mul1(s_rec_tr, C5.P) == C5.mul1(s5_tgt, C5.P):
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
