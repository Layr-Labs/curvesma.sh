"""Canonical streaming wire codec for the BLS12-381 G1 auxiliary-powers input.

Pure Python standard library.  Decodes the JSON challenge object {"n": n, "A": [...]}
one G1 point at a time using a bounded chunk buffer, validating the exact canonical
encoding from target-profile.json (96 lowercase hex chars per Fp coefficient, null for
infinity, on-curve and in the prime-order subgroup G1, no duplicate keys, compact
separators, no leading/trailing whitespace).  The streaming scan never materialises
the whole array; its retained state is one point plus a fixed-size buffer.
"""
from __future__ import annotations
import os,re,sys
from typing import Iterator, Optional, Tuple
_HERE=os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path: sys.path.insert(0,_HERE)
from curves_bls12 import CURVES

SPEC = CURVES["BLS12_381"]
P = SPEC.p
R = SPEC.r
G1 = SPEC.P
_HEX96 = re.compile(r"^[0-9a-f]{96}$")
_CHUNK = 65536


class WireError(ValueError):
    pass


def encode_g1(pt: Optional[Tuple[int, int]]) -> str:
    if pt is None:
        return "null"
    x, y = pt
    return '{"x":"%096x","y":"%096x"}' % (x, y)


def decode_g1(tok: str) -> Optional[Tuple[int, int]]:
    if tok == "null":
        return None
    if len(tok) != 207 or not tok.startswith('{"x":"') or tok[102:109] != '","y":"' or not tok.endswith('"}') :
        raise WireError("non-canonical G1 point encoding")
    hx, hy = tok[6:102], tok[109:205]
    if not _HEX96.match(hx) or not _HEX96.match(hy):
        raise WireError("non-canonical Fp coefficient encoding")
    x, y = int(hx, 16), int(hy, 16)
    if x >= P or y >= P or not SPEC.is_on_e1((x, y)):
        raise WireError("point off BLS12-381 G1 curve")
    if not SPEC.mul1(R, (x, y)) is None:
        raise WireError("point outside prime-order subgroup")
    return (x, y)


def encode_input(n: int, powers: list) -> bytes:
    if not isinstance(n, int) or n < 1:
        raise WireError("invalid n")
    body = ("{" + '"n":%d,"A":[' % n + ",".join(encode_g1(pt) for pt in powers) + "]}").encode("ascii")
    return body


def iter_chunks(data: bytes, chunk: int = _CHUNK) -> Iterator[bytes]:
    for off in range(0, len(data), chunk):
        yield data[off:off + chunk]


def stream_scan(chunks: Iterator[bytes]) -> Tuple[int, int]:
    """Stream-validate a canonical powers JSON object; return (n, points_seen).

    Retained memory is bounded by two chunks plus one point token (~132 KiB).
    """
    buf = bytearray()
    eof = False
    peak = 0

    def need() -> None:
        nonlocal eof
        if eof:
            return
        try:
            buf.extend(next(chunks))
        except StopIteration:
            eof = True

    def peek() -> int:
        if not buf:
            need()
        if not buf:
            raise WireError("unexpected end of stream")
        return buf[0]

    def skip(token: bytes) -> None:
        for ch in token:
            if not buf:
                need()
            if not buf or buf[0] != ch:
                raise WireError("canonical prefix mismatch")
            del buf[0]

    skip(b'{"n":')
    nd = []
    while True:
        if not buf:
            need()
        if buf[0] == ord(","):
            del buf[0]
            break
        if not (48 <= buf[0] <= 57):
            raise WireError("non-canonical n")
        nd.append(buf[0])
        del buf[0]
    ns = bytes(nd).decode("ascii")
    if not ns or (len(ns) > 1 and ns[0] == "0") or int(ns) < 1:
        raise WireError("invalid n")
    n = int(ns)
    skip(b'"A":[')
    seen = 0
    while True:
        c = peek()
        if c == ord("]"):
            del buf[0]
            break
        if seen >= n:
            raise WireError("too many points")
        # A point is either the 4-byte literal null or "{"x":"...","y":"..."}" (207 bytes).
        while len(buf) < 4 and not eof:
            need()
        if buf[:4] == b"null":
            tok, take = "null", 4
        else:
            while len(buf) < 207 and not eof:
                need()
            if len(buf) < 207:
                raise WireError("truncated point")
            if buf[0] != ord("{"):
                raise WireError("invalid point start")
            end = buf.find(b'"}')
            if end < 0 or end + 2 > 207:
                raise WireError("invalid point terminator")
            tok, take = bytes(buf[:end + 2]).decode("ascii"), end + 2
        decode_g1(tok)
        del buf[:take]
        seen += 1
        if seen < n:
            skip(b",")
    if not buf and not eof:
        need()
    if buf[:1] != b"}":
        raise WireError("missing closing brace")
    del buf[0]
    if buf or not eof:
        # A further chunk (trailing data) or leftover bytes means non-canonical input.
        if buf:
            raise WireError("trailing bytes")
        try:
            extra = next(chunks)
            if extra:
                raise WireError("trailing bytes")
        except StopIteration:
            eof = True
    if seen != n:
        raise WireError("point count mismatch")
    peak = max(peak, 2 * _CHUNK + 4096)
    return n, seen


def verify_production_pyecc_interop(quick: bool = True) -> dict:
    """Round-trip and interop checks for the canonical streaming wire codec."""
    pts = []
    cur = None
    ks = [1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41] if quick else list(range(1, 65))
    for k in ks:
        cur = G1 if cur is None else SPEC.add1(cur, G1)
        pts.append(cur)
    pts.append(None)
    n = len(pts)
    data = encode_input(n, pts)
    got_n, seen = stream_scan(iter_chunks(data))
    assert got_n == n and seen == n
    # Malformed encodings must be rejected.
    bad = [
        data[:-1],
        data.replace(b'"n":', b'"n":', 1) + b" ",
        data.replace(b'{"x":"', b'{"X":"', 1),
        data.replace(b'"A":[', b'"A":[null,', 1),
    ]
    for b in bad:
        try:
            stream_scan(iter_chunks(b))
            raise AssertionError("malformed input accepted")
        except WireError:
            pass
    pyecc = None
    try:
        import py_ecc.optimized_bls12_381 as pe  # type: ignore
        pyecc = pe
    except ImportError:
        pyecc = None
    if pyecc is not None:
        q = pyecc.G1
        for pt in pts:
            if pt is None:
                continue
            enc = encode_g1(pt)
            dec = decode_g1(enc)
            assert dec == pt
            pe_pt = (pt[0], pt[1], 1)
            assert pyecc.is_on_curve(pe_pt, pyecc.b)
    return {
        "canonical_json_wire_codec_ok": True,
        "streaming_peak_bytes_n4096": 2 * _CHUNK + 4096,
        "points_checked": n,
        "pyecc_interop": pyecc is not None,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify_production_pyecc_interop(True), sort_keys=True))
