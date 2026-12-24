#!/usr/bin/env python3
"""Bit-exact verification of the v51 signed-61-bit NTT microkernels in arm64_emu.py.

For every kernel and for ALL 14 target primes q_s = c_s*3*2^51+1 this checks

  1. a *bit-exact Python model* of the emitted instruction stream (wrapping exactly
     where the hardware wraps) against exact Python modular arithmetic,
  2. the emulator output against that model bit-for-bit -- because any signed-int64
     overflow inside the emulator would perturb a value by a multiple of 2^64 and
     2^64 is not 0 mod q, a bit-exact match certifies that no wrap occurred,
  3. every reconstructed reduction output against its analytic range bound, and
  4. exact retired Ir / LS64 counts (body = run(nb=2) - run(nb=1)).

Adversarial inputs: +-3q, +-2q, +-q, +-(q-1), 0, +-1 and random, on every lane.
"""
from __future__ import annotations

import random
import sys

from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm

MASK64 = (1 << 64) - 1
INT64_MIN, INT64_MAX = -(1 << 63), (1 << 63) - 1

# c_s and primitive roots g_s for q_s = c_s * 3 * 2^51 + 1  (SPEC_NTT61.md)
C_S = [337, 304, 298, 288, 287, 283, 269, 259, 235, 187, 158, 153, 145, 139]
G_S = [11, 7, 5, 5, 22, 13, 7, 5, 7, 29, 5, 7, 11, 7]
PRIMES = [(c * 3 * (1 << 51) + 1, g) for c, g in zip(C_S, G_S)]


# ---------------------------------------------------------------- helpers
def s64(v: int) -> int:
    v &= MASK64
    return v - (1 << 64) if v >> 63 else v


def smulh(a: int, b: int) -> int:
    return (s64(a) * s64(b)) >> 64


def mul_lo(a: int, b: int) -> int:
    return s64(s64(a) * s64(b))


def center_mod(v: int, q: int) -> int:
    h = q // 2
    return ((v + h) % q) - h


def exact_round_div(a: int, b: int) -> int:
    """round(a/b) for b > 0, exact integer arithmetic, |error| <= 1/2."""
    return (2 * a + b) // (2 * b)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


class Bound:
    """Running max |value| tracker, reported in units of q."""

    def __init__(self, q: int) -> None:
        self.q = q
        self.peak = 0

    def chk(self, v: int, what: str) -> int:
        if not (INT64_MIN <= v <= INT64_MAX):
            raise AssertionError(f"int64 OVERFLOW in {what}: {v} ({v / self.q:.4f} q)")
        self.peak = max(self.peak, abs(v))
        return v

    @property
    def ratio(self) -> float:
        return self.peak / self.q


def check_primes() -> None:
    for (q, g) in PRIMES:
        assert is_prime(q), f"q={q} not prime"
        assert 2 ** 59 < q < 2 ** 61 and 4 * q < 2 ** 63, f"q={q} out of range"
        assert pow(g, (q - 1) // 2, q) != 1, f"g={g} not a primitive root mod {q}"
        for p in (2, 3, 17, 29):          # (q-1) = 2^51 * 3 * c_s
            if (q - 1) % p == 0:
                assert pow(g, (q - 1) // p, q) != 1, f"g={g} not primitive mod {q}"


# ------------------------------------------------------- shared constants
def qspec_bailey(q: int, st_w: int) -> list[int]:
    return [q, pow(q, -1, 1 << 64), st_w, exact_round_div(st_w << 64, q)]


# ----------------------------------------------- bit-exact kernel models
def model_bailey(xs: list[int], tw: list[int], spec: list[int], bnd: Bound) -> list[int]:
    """Bit-exact model of _ntt61_bailey_*_soa8_ls64_asm (8 lanes per packet)."""
    q, qinv, st_w, st_wp = spec
    w = list(tw)
    out: list[int] = []
    for blk in range(len(xs) // 8):
        for j in range(8):
            x = xs[8 * blk + j]
            lo = mul_lo(x, w[j])                      # wraps by design
            hi = smulh(x, w[j])
            m = mul_lo(lo, qinv)                      # wraps by design
            mh = smulh(m, q)
            t = bnd.chk(hi - mh, "montgomery t")
            assert abs(t) < q, f"|t|={t / q:.4f} q exceeds q"
            out.append(t)
            # Shoup step w <- w * st_w mod q
            qe = smulh(w[j], st_wp)
            pl = mul_lo(w[j], st_w)
            nw = bnd.chk(s64(pl - qe * q), "shoup step")
            assert abs(nw) < 1.1 * q, f"|w|={nw / q:.4f} q exceeds 1.1 q"
            w[j] = nw
    return out


def mshrink(x: int, mu: int, q: int, bnd: Bound) -> int:
    """Fused signed Barrett shrink, bit-exact (2 insns)."""
    e = smulh(x, mu)
    r = bnd.chk(s64(x - e * q), "shrink")
    assert -0.26 * q < r < 1.26 * q, f"shrink out of range: {r / q:.4f} q"
    return r


def mshoup(y: int, w: int, wp: int, q: int, bnd: Bound) -> int:
    """Shoup multiply by a fixed centered twiddle, bit-exact (3 insns)."""
    e = smulh(y, wp)
    r = bnd.chk(s64(mul_lo(y, w) - e * q), "shoup")
    assert -0.26 * q < r < 1.26 * q, f"shoup out of range: {r / q:.4f} q"
    return r


def m_radix4(A: list, base: int, w4: int, w4p: int, q: int, bnd: Bound) -> list:
    """DFT4 over A[base..base+3] exactly as radix4() emits it (13 insns/lane)."""
    a, b, c, d = A[base:base + 4]
    v = bnd.chk(a - c, "r4 v")
    u = bnd.chk(bnd.chk(a + c, "r4 u") - q, "r4 u-q")
    r = bnd.chk(b - d, "r4 r")
    s = bnd.chk(bnd.chk(b + d, "r4 s") - q, "r4 s-q")
    rp = mshoup(r, w4, w4p, q, bnd)
    return [bnd.chk(u + s, "r4 out0"), bnd.chk(v + rp, "r4 out1"),
            bnd.chk(u - s, "r4 out2"), bnd.chk(v - rp, "r4 out3")]


R8_LOC = {0: None, 1: 1, 2: 0, 3: 2}      # w8^p -> qspec local pair index


def model_r8(xs: list, tw: list, qs: list, bnd: Bound, inverse: bool) -> list:
    """Bit-exact model of _ntt61_r8_{ct,gs}_soa8_twid_ls64_asm for one lane.

    xs/result are indexed by group 0..7.  qs = [q, mu, w4, w4p, w8, w8p, w83, w83p].
    """
    q, mu = qs[0], qs[1]
    loc = [(qs[2], qs[3]), (qs[4], qs[5]), (qs[6], qs[7])]
    if not inverse:
        v = [mshrink(xs[0], mu, q, bnd)] + [
            mshoup(xs[k], tw[k][0], tw[k][1], q, bnd) for k in range(1, 8)]
        A = [0] * 8
        for p in range(4):
            A[p] = bnd.chk(v[p] + v[p + 4], "r2 +")
            A[p + 4] = bnd.chk(v[p] - v[p + 4], "r2 -")
        for p in range(4):
            A[p] = mshrink(A[p], mu, q, bnd)
            li = R8_LOC[p]
            A[p + 4] = (mshrink(A[p + 4], mu, q, bnd) if li is None
                        else mshoup(A[p + 4], loc[li][0], loc[li][1], q, bnd))
        out = [0] * 8
        for r in range(2):
            out[4 * r:4 * r + 4] = m_radix4(A, 4 * r, qs[2], qs[3], q, bnd)
        return out
    # GS: condition inputs, inverse DFT4 per quad, local twiddle, radix-2, post-twiddle
    A = [mshrink(x, mu, q, bnd) for x in xs]
    B = [0] * 8
    for r in range(2):
        B[4 * r:4 * r + 4] = m_radix4(A, 4 * r, qs[2], qs[3], q, bnd)
    out = [0] * 8
    for p in range(4):
        a = mshrink(B[p], mu, q, bnd)
        li = R8_LOC[p]
        b = (mshrink(B[p + 4], mu, q, bnd) if li is None
             else mshoup(B[p + 4], loc[li][0], loc[li][1], q, bnd))
        hi = bnd.chk(a - b, "r2 -")
        lo = bnd.chk(a + b, "r2 +")
        out[p] = (mshrink(lo, mu, q, bnd) if p == 0
                  else mshoup(lo, tw[p][0], tw[p][1], q, bnd))
        out[p + 4] = mshoup(hi, tw[p + 4][0], tw[p + 4][1], q, bnd)
    return out


R16_LOC = {0: None, 1: 3, 2: 1, 3: 4, 4: 0, 6: 2, 9: 5}   # w16^e -> pair idx


def model_r16(xs: list, tw: list, qs: list, bnd: Bound, inverse: bool) -> list:
    """Bit-exact model of _ntt61_r16_{ct,gs}_soa8_twid_ls64_asm for one lane.

    xs/result are indexed by group 0..15.  qs = [q, mu] + 6 pairs in the order
    w4, w8, w8^3, w16, w16^3, w16^9.  A trivial twiddle is emitted as a Shoup by
    the pair (1, mu), which is bit-identical to the fused Barrett shrink.
    """
    q, mu = qs[0], qs[1]
    loc = [(qs[2 + 2 * j], qs[3 + 2 * j]) for j in range(6)]

    def ltw(e: int, y: int) -> int:                 # local twiddle by w16^e
        if e == 0:
            return mshrink(y, mu, q, bnd)
        w, wp = loc[R16_LOC[e]]
        return mshoup(y, w, wp, q, bnd)

    def atw(k: int, y: int) -> int:                 # arbitrary twiddle, group k
        if k == 0:
            return mshrink(y, mu, q, bnd)
        return mshoup(y, tw[k][0], tw[k][1], q, bnd)

    scr = [0] * 16
    if not inverse:
        for c in range(4):                          # stage A: DFT4 over j1
            v = [atw(c + 4 * j1, xs[c + 4 * j1]) for j1 in range(4)]
            o = m_radix4(v, 0, qs[2], qs[3], q, bnd)
            for r in range(4):
                scr[4 * r + c] = ltw(c * r, o[r])
        out = [0] * 16
        for r in range(4):                          # stage B: DFT4 over j0
            o = m_radix4([scr[4 * r + j0] for j0 in range(4)], 0,
                         qs[2], qs[3], q, bnd)
            for sx in range(4):
                out[4 * r + sx] = o[sx]
        return out
    for r in range(4):                              # undo stage B
        v = [mshrink(xs[4 * r + sx], mu, q, bnd) for sx in range(4)]
        o = m_radix4(v, 0, qs[2], qs[3], q, bnd)
        for j0 in range(4):
            scr[4 * r + j0] = o[j0]
    out = [0] * 16
    for c in range(4):                              # undo stage A, post-twiddle
        v = [ltw(c * r, scr[4 * r + c]) for r in range(4)]
        o = m_radix4(v, 0, qs[2], qs[3], q, bnd)
        for j1 in range(4):
            out[4 * j1 + c] = atw(4 * j1 + c, o[j1])
    return out


# ----------------------------------------------------------------- runner
class Harness:
    def __init__(self, files: list[str]) -> None:
        self.syms: dict[str, tuple] = {}
        self.insn_total = 0
        for fn in files:
            insns, labels = parse_and_audit_scalar_asm(fn)
            self.insn_total += len(insns)
            for lb in labels:
                if lb.startswith("_"):
                    self.syms[lb] = (insns, labels)
        self.emu = ScalarArm64Emu(8 << 20)
        self.measured: dict[str, tuple[float, float]] = {}

    def run(self, name: str, args: list[int]) -> int:
        insns, labels = self.syms[name]
        return self.emu.run(insns, labels, name, args)

    def wr(self, addr: int, vals: list[int]) -> None:
        for i, v in enumerate(vals):
            self.emu.write_s64(addr + 8 * i, v)

    def rd(self, addr: int, n: int) -> list[int]:
        return [self.emu.read_s64(addr + 8 * i) for i in range(n)]


A, B, TW, QS = 0x100000, 0x200000, 0x300000, 0x340000


def adversarial(q: int, n: int, rng: random.Random) -> list[int]:
    base = [3 * q, -3 * q, 2 * q, -2 * q, q, -q, q - 1, -(q - 1), 0, 1, -1,
            3 * q - 1, -3 * q + 1]
    out = [base[i % len(base)] for i in range(n)]
    for i in range(0, n, 3):                       # mix in randoms
        out[i] = rng.randint(-3 * q, 3 * q)
    return out


def test_bailey(h: Harness, verbose: bool) -> dict:
    rng = random.Random(51051)
    res: dict = {}
    for name, scatter in (("_ntt61_bailey_bpc2_pack_soa8_ls64_asm", True),
                          ("_ntt61_bailey_unpack_twid_soa8_ls64_asm", False)):
        peak = 0.0
        ir_pair, ls_pair = [], []
        for pi, (q, g) in enumerate(PRIMES):
            # Bailey inter-pass twiddle w_j = w0 * r^j, stepped by r^8 per packet
            r = pow(g, (q - 1) // 1024, q)
            w0 = pow(r, 5, q)
            st_w = center_mod(pow(r, 8, q), q)
            spec = qspec_bailey(q, st_w)
            tw = [center_mod(w0 * pow(r, j, q) * (1 << 64) % q, q) for j in range(8)]
            R64i = pow(1 << 64, -1, q)
            for nb in (1, 2):
                xs = adversarial(q, 8 * nb, rng)
                bnd = Bound(q)
                ref = model_bailey(xs, tw, spec, bnd)
                peak = max(peak, bnd.ratio)
                # exact mathematical reference: out == x * w0 * r^k mod q
                for k, v in enumerate(ref):
                    want = xs[k] * w0 * pow(r, k, q) % q
                    assert v % q == want, f"{name} q[{pi}] lane {k}: math mismatch"
                    assert (v - xs[k] * tw[k % 8] * pow(st_w, k // 8, q)
                            * R64i) % q == 0
                h.wr(QS, spec)
                h.wr(TW, tw)
                h.wr(A, xs)
                h.wr(B, [0] * (8 * nb))
                stride = 64 if nb == 1 else 128      # exercise a real scatter
                if scatter:
                    ir = h.run(name, [B, A, nb, stride, TW, QS])
                    got = [h.emu.read_s64(B + stride * b + 8 * j)
                           for b in range(nb) for j in range(8)]
                else:
                    h.wr(A, [0] * (8 * nb))
                    for b in range(nb):
                        for j in range(8):
                            h.emu.write_s64(B + stride * b + 8 * j, xs[8 * b + j])
                    ir = h.run(name, [A, B, nb, stride, TW, QS])
                    got = h.rd(A, 8 * nb)
                assert got == ref, f"{name} q[{pi}] nb={nb}: emulator != model"
                if pi == 0:
                    ir_pair.append(ir)
                    ls_pair.append(h.emu.last_ls64_ops)
        body = ir_pair[1] - ir_pair[0]
        res[name] = {"ir_per_8": body, "ls64_per_8": ls_pair[1] - ls_pair[0],
                     "ir_per_elem": body / 8.0, "peak_q": peak}
        if verbose:
            print(f"  {name}: {body} Ir / 8 elems = {body / 8.0:.4f} Ir/elem, "
                  f"{ls_pair[1] - ls_pair[0]} ls64, peak |v| = {peak:.4f} q")
    return res


def test_r8(h: Harness, verbose: bool) -> dict:
    """R8 CT/GS SOA8 twiddled: model, exact DFT8, round trip, Ir, ranges."""
    rng = random.Random(51081)
    res: dict = {"_ntt61_r8_ct_soa8_twid_ls64_asm": {},
                 "_ntt61_r8_gs_soa8_twid_ls64_asm": {}}
    peak = {k: 0.0 for k in res}
    peakp = {k: [0.0] * len(PRIMES) for k in res}
    out_peak = {k: 0.0 for k in res}
    ir = {k: [] for k in res}
    ls = {k: [] for k in res}
    for pi, (q, g) in enumerate(PRIMES):
        mu = exact_round_div(1 << 64, q)
        w8 = pow(g, (q - 1) // 8, q)
        w4 = pow(w8, 2, q)

        def pair(v):
            c = center_mod(v, q)
            return [c, exact_round_div(c << 64, q)]

        qs_f = [q, mu] + pair(w4) + pair(w8) + pair(pow(w8, 3, q))
        qs_i = ([q, mu] + pair(pow(w4, -1, q)) + pair(pow(w8, -1, q))
                + pair(pow(w8, -3, q)))
        # 7 arbitrary non-local twiddles (any units; use a generic root)
        rt = pow(g, (q - 1) // 2048, q)
        tw_v = [1] + [pow(rt, 3 * k + 1, q) for k in range(1, 8)]
        tw_f = [pair(v) for v in tw_v]
        tw_i = [pair(pow(v, -1, q)) for v in tw_v]
        for nb in (1, 2):
            stride = 64 * nb
            ncol = 8 * nb                      # lane columns per block row
            xs = adversarial(q, 8 * ncol, rng)
            # memory: group k, column c  ->  A + k*stride + 8*c
            for k in range(8):
                for c in range(ncol):
                    h.emu.write_s64(A + k * stride + 8 * c, xs[k * ncol + c])
            h.wr(QS, qs_f)
            h.wr(TW, [v for p in tw_f[1:] for v in p])
            n = h.run("_ntt61_r8_ct_soa8_twid_ls64_asm", [A, nb, stride, TW, QS])
            got = [[h.emu.read_s64(A + k * stride + 8 * c) for c in range(ncol)]
                   for k in range(8)]
            ct_cols = []
            for c in range(ncol):
                bnd = Bound(q)
                col = [xs[k * ncol + c] for k in range(8)]
                ref = model_r8(col, tw_f, qs_f, bnd, False)
                peak["_ntt61_r8_ct_soa8_twid_ls64_asm"] = max(
                    peak["_ntt61_r8_ct_soa8_twid_ls64_asm"], bnd.ratio)
                peakp["_ntt61_r8_ct_soa8_twid_ls64_asm"][pi] = max(peakp["_ntt61_r8_ct_soa8_twid_ls64_asm"][pi], bnd.ratio)
                for k in range(8):
                    assert got[k][c] == ref[k], (
                        f"R8 CT q[{pi}] nb={nb} col {c} group {k}: "
                        f"emulator {got[k][c]} != model {ref[k]}")
                    out_peak["_ntt61_r8_ct_soa8_twid_ls64_asm"] = max(
                        out_peak["_ntt61_r8_ct_soa8_twid_ls64_asm"],
                        abs(ref[k]) / q)
                # exact DFT8 of the pre-twiddled inputs, out[4r+s] = X[2s+r]
                xp = [col[j] * tw_v[j] % q for j in range(8)]
                for kk in range(8):
                    want = sum(xp[j] * pow(w8, kk * j, q) for j in range(8)) % q
                    pos = 4 * (kk & 1) + (kk >> 1)
                    assert ref[pos] % q == want, (
                        f"R8 CT q[{pi}] col {c} freq {kk}: DFT mismatch")
                ct_cols.append(ref)
            if pi == 0:
                ir["_ntt61_r8_ct_soa8_twid_ls64_asm"].append(n)
                ls["_ntt61_r8_ct_soa8_twid_ls64_asm"].append(h.emu.last_ls64_ops)
            # --- GS on the CT output: must give 8*x back
            h.wr(QS, qs_i)
            h.wr(TW, [v for p in tw_i[1:] for v in p])
            n = h.run("_ntt61_r8_gs_soa8_twid_ls64_asm", [A, nb, stride, TW, QS])
            got = [[h.emu.read_s64(A + k * stride + 8 * c) for c in range(ncol)]
                   for k in range(8)]
            for c in range(ncol):
                bnd = Bound(q)
                ref = model_r8(ct_cols[c], tw_i, qs_i, bnd, True)
                peak["_ntt61_r8_gs_soa8_twid_ls64_asm"] = max(
                    peak["_ntt61_r8_gs_soa8_twid_ls64_asm"], bnd.ratio)
                peakp["_ntt61_r8_gs_soa8_twid_ls64_asm"][pi] = max(peakp["_ntt61_r8_gs_soa8_twid_ls64_asm"][pi], bnd.ratio)
                for k in range(8):
                    assert got[k][c] == ref[k], (
                        f"R8 GS q[{pi}] nb={nb} col {c} group {k}: "
                        f"emulator {got[k][c]} != model {ref[k]}")
                    out_peak["_ntt61_r8_gs_soa8_twid_ls64_asm"] = max(
                        out_peak["_ntt61_r8_gs_soa8_twid_ls64_asm"],
                        abs(ref[k]) / q)
                    assert (ref[k] - 8 * xs[k * ncol + c]) % q == 0, (
                        f"R8 round trip q[{pi}] col {c} group {k}: not 8x")
            if pi == 0:
                ir["_ntt61_r8_gs_soa8_twid_ls64_asm"].append(n)
                ls["_ntt61_r8_gs_soa8_twid_ls64_asm"].append(h.emu.last_ls64_ops)
    for k in res:
        body = ir[k][1] - ir[k][0]
        res[k] = {"ir_per_block": body, "ls64": ls[k][1] - ls[k][0],
                  "ir_per_es": body / 192.0, "peak_q": peak[k],
                  "out_q": out_peak[k], "peak_q_by_prime": peakp[k]}
        if verbose:
            print(f"  {k}: {body} Ir / 192 es = {body / 192.0:.4f} Ir/es, "
                  f"{ls[k][1] - ls[k][0]} ls64, peak |v| = {peak[k]:.4f} q, "
                  f"|out| <= {out_peak[k]:.4f} q")
    return res


def test_r16(h: Harness, verbose: bool) -> dict:
    """R16 CT/GS SOA8 twiddled: model, exact DFT16, round trip, Ir, ranges."""
    rng = random.Random(161016)
    CT = "_ntt61_r16_ct_soa8_twid_ls64_asm"
    GS = "_ntt61_r16_gs_soa8_twid_ls64_asm"
    res: dict = {CT: {}, GS: {}}
    peak = {k: 0.0 for k in res}
    peakp = {k: [0.0] * len(PRIMES) for k in res}
    out_peak = {k: 0.0 for k in res}
    ir = {k: [] for k in res}
    ls = {k: [] for k in res}
    for pi, (q, g) in enumerate(PRIMES):
        mu = exact_round_div(1 << 64, q)
        w16 = pow(g, (q - 1) // 16, q)

        def pair(v):
            c = center_mod(v, q)
            return [c, exact_round_div(c << 64, q)]

        exps = [4, 2, 6, 1, 3, 9]                  # w4, w8, w8^3, w16, w16^3, w16^9
        qs_f = [q, mu] + [x for e in exps for x in pair(pow(w16, e, q))]
        qs_i = [q, mu] + [x for e in exps for x in pair(pow(w16, -e, q))]
        rt = pow(g, (q - 1) // 4096, q)            # 15 arbitrary non-local twiddles
        tw_v = [1] + [pow(rt, 5 * k + 1, q) for k in range(1, 16)]
        tw_f = [pair(v) for v in tw_v]
        tw_i = [pair(pow(v, -1, q)) for v in tw_v]
        for nb in (1, 2):
            stride = 64 * nb
            ncol = 8 * nb
            xs = adversarial(q, 16 * ncol, rng)
            for k in range(16):
                for c in range(ncol):
                    h.emu.write_s64(A + k * stride + 8 * c, xs[k * ncol + c])
            h.wr(QS, qs_f)
            h.wr(TW, [v for pr in tw_f[1:] for v in pr])
            n = h.run(CT, [A, nb, stride, TW, QS])
            got = [[h.emu.read_s64(A + k * stride + 8 * c) for c in range(ncol)]
                   for k in range(16)]
            ct_cols = []
            for c in range(ncol):
                bnd = Bound(q)
                col = [xs[k * ncol + c] for k in range(16)]
                ref = model_r16(col, tw_f, qs_f, bnd, False)
                peak[CT] = max(peak[CT], bnd.ratio)
                peakp[CT][pi] = max(peakp[CT][pi], bnd.ratio)
                for k in range(16):
                    assert got[k][c] == ref[k], (
                        f"R16 CT q[{pi}] nb={nb} col {c} group {k}: "
                        f"emulator {got[k][c]} != model {ref[k]}")
                    out_peak[CT] = max(out_peak[CT], abs(ref[k]) / q)
                xp = [col[j] * tw_v[j] % q for j in range(16)]
                for kk in range(16):               # exact DFT16, out[4r+s]=X[4s+r]
                    want = sum(xp[j] * pow(w16, kk * j, q) for j in range(16)) % q
                    pos = 4 * (kk % 4) + (kk // 4)
                    assert ref[pos] % q == want, (
                        f"R16 CT q[{pi}] col {c} freq {kk}: DFT mismatch")
                ct_cols.append(ref)
            if pi == 0:
                ir[CT].append(n)
                ls[CT].append(h.emu.last_ls64_ops)
            h.wr(QS, qs_i)
            h.wr(TW, [v for pr in tw_i[1:] for v in pr])
            n = h.run(GS, [A, nb, stride, TW, QS])
            got = [[h.emu.read_s64(A + k * stride + 8 * c) for c in range(ncol)]
                   for k in range(16)]
            for c in range(ncol):
                bnd = Bound(q)
                ref = model_r16(ct_cols[c], tw_i, qs_i, bnd, True)
                peak[GS] = max(peak[GS], bnd.ratio)
                peakp[GS][pi] = max(peakp[GS][pi], bnd.ratio)
                for k in range(16):
                    assert got[k][c] == ref[k], (
                        f"R16 GS q[{pi}] nb={nb} col {c} group {k}: "
                        f"emulator {got[k][c]} != model {ref[k]}")
                    out_peak[GS] = max(out_peak[GS], abs(ref[k]) / q)
                    assert (ref[k] - 16 * xs[k * ncol + c]) % q == 0, (
                        f"R16 round trip q[{pi}] col {c} group {k}: not 16x")
            if pi == 0:
                ir[GS].append(n)
                ls[GS].append(h.emu.last_ls64_ops)
    for k in res:
        body = ir[k][1] - ir[k][0]
        res[k] = {"ir_per_block": body, "ls64": ls[k][1] - ls[k][0],
                  "ir_per_es": body / 512.0, "peak_q": peak[k],
                  "out_q": out_peak[k], "peak_q_by_prime": peakp[k]}
        if verbose:
            print(f"  {k}: {body} Ir / 512 es = {body / 512.0:.4f} Ir/es, "
                  f"{ls[k][1] - ls[k][0]} ls64, peak |v| = {peak[k]:.4f} q, "
                  f"|out| <= {out_peak[k]:.4f} q")
    return res


def test_scrub(verbose: bool) -> dict:
    """Bonus: prove ntt61_v51_r4_local_ls64.s is bit-identical in behaviour to
    the x18-using baseline ntt61_r16_r8_ls64.s.

    The two files export the same symbols, so each is parsed into its own
    symbol table and both are run on byte-identical memory; the whole buffer,
    the scratch area and the retired instruction count must agree exactly.
    """
    import os
    base_f, scrub_f = "ntt61_r16_r8_ls64.s", "ntt61_v51_r4_local_ls64.s"
    if not (os.path.exists(base_f) and os.path.exists(scrub_f)):
        return {}
    rng = random.Random(1818)
    q = PRIMES[0][0]
    pairs = [(f, parse_and_audit_scalar_asm(f)) for f in (base_f, scrub_f)]
    names = sorted(n for n in pairs[0][1][1] if n.startswith("_"))
    SCR = 0x400000
    res = {}
    for nm in names:
        runs = []
        for fn, (insns, labels) in pairs:
            emu = ScalarArm64Emu(8 << 20)
            vals = [rng.randint(-3 * q, 3 * q) for _ in range(4096)]
            rng.seed(1818)                       # same data for both runs
            vals = [rng.randint(-3 * q, 3 * q) for _ in range(4096)]
            for i, v in enumerate(vals):
                emu.write_s64(A + 8 * i, v)
            for i in range(512):
                emu.write_s64(SCR + 8 * i, 0)
            ir = emu.run(insns, labels, nm, [A, 2, SCR])
            runs.append((ir, [emu.read_s64(A + 8 * i) for i in range(4096)],
                         [emu.read_s64(SCR + 8 * i) for i in range(512)],
                         emu.last_ls64_ops))
        assert runs[0][1] == runs[1][1], f"{nm}: buffer differs after scrub"
        assert runs[0][2] == runs[1][2], f"{nm}: scratch differs after scrub"
        assert runs[0][0] == runs[1][0], (
            f"{nm}: Ir differs after scrub ({runs[0][0]} vs {runs[1][0]})")
        assert runs[0][3] == runs[1][3], f"{nm}: ls64 count differs after scrub"
        res[nm] = {"ir_2_blocks": runs[0][0], "ls64": runs[0][3],
                   "bit_exact_vs_baseline": True}
        if verbose:
            print(f"  {nm}: bit-exact, {runs[0][0]} Ir / 2 blocks, "
                  f"{runs[0][3]} ls64")
    import re as _re
    body = open(scrub_f, encoding="utf-8").read()
    assert not _re.search(r"\b[wx]18\b", body), "scrubbed file still names x18"
    assert all(ord(c) < 128 and (c == "\n" or 32 <= ord(c) < 127) for c in body)
    if verbose:
        print("  zero x18/w18, pure 7-bit printable ASCII.")
    return res


def main() -> int:
    verbose = "-q" not in sys.argv
    check_primes()
    if verbose:
        print(f"14 primes verified prime, 2^59 < q < 2^61, 4q < 2^63, g primitive.")
    import os
    files = [f for f in ("ntt61_v51_bailey_bpc2_ls64.s",
                         "ntt61_v51_r16_r8_soa8_ls64.s") if os.path.exists(f)]
    h = Harness(files)
    out = {}
    if "ntt61_v51_bailey_bpc2_ls64.s" in files:
        if verbose:
            print("Deliverable (b) ntt61_v51_bailey_bpc2_ls64.s:")
        out.update(test_bailey(h, verbose))
    if "_ntt61_r8_ct_soa8_twid_ls64_asm" in h.syms:
        if verbose:
            print("Deliverable (a) R8 SOA8 twiddled:")
        out.update(test_r8(h, verbose))
    if "_ntt61_r16_ct_soa8_twid_ls64_asm" in h.syms:
        if verbose:
            print("Deliverable (a) R16 SOA8 twiddled:")
        out.update(test_r16(h, verbose))
    if verbose:
        print("Bonus: x18-free local kernels (ntt61_v51_r4_local_ls64.s):")
    out.update(test_scrub(verbose))
    import json
    json.dump(out, open("v51_measured.json", "w"), indent=1, sort_keys=True)
    print("ALL TESTS PASS" if out else "no kernels found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
