#!/usr/bin/env python3
"""Verification of ntt61_v51_r16_r8_fast_soa8_ls64.s in arm64_emu.py.

For all 14 primes q = c*3*2^51+1, with adversarial inputs at the edge of each
kernel's stated contract:

  * the emulator reproduces a bit-exact model of the fast kernel;
  * the fast CT output equals the Wave-1 CT output modulo q at every group (the
    tightening is an instruction change, not an algebra change);
  * exact DFT16 / DFT8 at every frequency in the documented permutation;
  * every intermediate stays inside int64 and every reduction lands in
    (-0.26q, 1.26q);
  * GS(CT(x)) = R*x (mod q).

Contracts.  The fast CT kernels take |input| <= 3q and return |output| <= 3q,
closed, as Wave 1 does, but with a thinner proven overflow margin because R16
stage A keeps only one `sub q` per radix-4.  The fast GS kernels take inputs in
the asymmetric interval (-0.26q, +1.26q) -- what every fused shrink or Shoup in
this family produces, and what the previous GS layer or the pointwise stage of
an inverse NTT hands them -- because they drop the leading Barrett shrink layer
whose only job is to accept +-3q.  The interval is genuinely asymmetric: a
symmetric |input| <= 1.26q contract would overflow, since a + c - q then reaches
3.52q and the stage-1 sum reaches 7.04q.  The round-trip test therefore applies
one shrink to the forward output before calling GS, which is exactly the
reduction the pointwise-multiply stage performs in the real pipeline.
"""
from __future__ import annotations

import json
import random
import sys

from test_ntt61_v51 import (A, Bound, Harness, PRIMES, QS, R16_LOC, R8_LOC, TW,
                            adversarial, center_mod, exact_round_div, model_r16,
                            model_r8, mshoup, mshrink)


def reduced_inputs(q: int, n: int, rng: random.Random) -> list[int]:
    """Adversarial draw from the reduction range (-0.26q, +1.26q), endpoints
    included, which is the fast GS input contract."""
    lo, hi = -(26 * q) // 100, (126 * q) // 100
    base = [lo, hi, 0, 1, -1, q, q - 1, q + 1, lo + 1, hi - 1, -q // 4, hi // 2]
    out = [base[i % len(base)] for i in range(n)]
    for i in range(0, n, 3):
        out[i] = rng.randint(lo, hi)
    return out


def m_radix4_fast(A4: list, base: int, w4: int, w4p: int, q: int, bnd: Bound,
                  subq: int = 2) -> list:
    """DFT4 exactly as radix4_fast() emits it.  Identical values to the Wave-1
    m_radix4 when subq == 2 -- the two-park schedule only moves registers --
    and with subq == 1 the recentering on s is dropped."""
    a, b, c, d = A4[base:base + 4]
    v = bnd.chk(a - c, "r4 v")
    u = bnd.chk(bnd.chk(a + c, "r4 u") - q, "r4 u-q")
    r = bnd.chk(b - d, "r4 r")
    s = bnd.chk(b + d, "r4 s")
    if subq > 1:
        s = bnd.chk(s - q, "r4 s-q")
    rp = mshoup(r, w4, w4p, q, bnd)
    return [bnd.chk(u + s, "r4 out0"), bnd.chk(v + rp, "r4 out1"),
            bnd.chk(u - s, "r4 out2"), bnd.chk(v - rp, "r4 out3")]


def model_r16_fast(xs: list, tw: list, qs: list, bnd: Bound,
                   inverse: bool) -> list:
    q, mu = qs[0], qs[1]
    loc = [(qs[2 + 2 * j], qs[3 + 2 * j]) for j in range(6)]

    def ltw(e: int, y: int) -> int:
        if e == 0:
            return mshrink(y, mu, q, bnd)
        w, wp = loc[R16_LOC[e]]
        return mshoup(y, w, wp, q, bnd)

    def atw(k: int, y: int) -> int:
        if k == 0:
            return mshrink(y, mu, q, bnd)
        return mshoup(y, tw[k][0], tw[k][1], q, bnd)

    scr = [0] * 16
    if not inverse:
        for c in range(4):                       # stage A: one sub q
            v = [atw(c + 4 * j1, xs[c + 4 * j1]) for j1 in range(4)]
            o = m_radix4_fast(v, 0, qs[2], qs[3], q, bnd, subq=1)
            for r in range(4):
                scr[4 * r + c] = ltw(c * r, o[r])
        out = [0] * 16
        for r in range(4):                       # stage B: both sub q
            o = m_radix4_fast([scr[4 * r + j0] for j0 in range(4)], 0,
                              qs[2], qs[3], q, bnd, subq=2)
            for sx in range(4):
                out[4 * r + sx] = o[sx]
        return out
    for r in range(4):                           # phase 1: no input shrink
        o = m_radix4_fast([xs[4 * r + sx] for sx in range(4)], 0,
                          qs[2], qs[3], q, bnd, subq=2)
        for j0 in range(4):
            scr[4 * r + j0] = o[j0]
    out = [0] * 16
    for c in range(4):
        v = [ltw(c * r, scr[4 * r + c]) for r in range(4)]
        o = m_radix4_fast(v, 0, qs[2], qs[3], q, bnd, subq=2)
        for j1 in range(4):
            out[4 * j1 + c] = atw(4 * j1 + c, o[j1])
    return out


def model_r8_fast(xs: list, tw: list, qs: list, bnd: Bound,
                  inverse: bool) -> list:
    q, mu = qs[0], qs[1]
    loc = [(qs[2], qs[3]), (qs[4], qs[5]), (qs[6], qs[7])]
    if not inverse:
        return model_r8(xs, tw, qs, bnd, False)   # same values, new schedule
    B8 = [0] * 8
    for r in range(2):                            # no leading shrink layer
        B8[4 * r:4 * r + 4] = m_radix4_fast(xs, 4 * r, qs[2], qs[3], q, bnd)
    out = [0] * 8
    for p in range(4):
        a = mshrink(B8[p], mu, q, bnd)
        li = R8_LOC[p]
        b = (mshrink(B8[p + 4], mu, q, bnd) if li is None
             else mshoup(B8[p + 4], loc[li][0], loc[li][1], q, bnd))
        hi = bnd.chk(a - b, "r2 -")
        lo = bnd.chk(a + b, "r2 +")
        out[p] = (mshrink(lo, mu, q, bnd) if p == 0
                  else mshoup(lo, tw[p][0], tw[p][1], q, bnd))
        out[p + 4] = mshoup(hi, tw[p + 4][0], tw[p + 4][1], q, bnd)
    return out


def run_fast(h: Harness, R: int, verbose: bool) -> dict:
    rng = random.Random(0xFA57 + R)
    CT = f"_ntt61_r{R}_ct_soa8_fast_ls64_asm"
    GS = f"_ntt61_r{R}_gs_soa8_fast_ls64_asm"
    SLOW_CT = f"_ntt61_r{R}_ct_soa8_twid_ls64_asm"
    model = model_r16_fast if R == 16 else model_r8_fast
    slow = model_r16 if R == 16 else model_r8
    es = 512.0 if R == 16 else 192.0
    peak = {CT: 0.0, GS: 0.0}
    peakp = {CT: [0.0] * len(PRIMES), GS: [0.0] * len(PRIMES)}
    outp = {CT: 0.0, GS: 0.0}
    ir = {CT: [], GS: []}
    ls = {CT: [], GS: []}
    for pi, (q, g) in enumerate(PRIMES):
        mu = exact_round_div(1 << 64, q)
        wR = pow(g, (q - 1) // R, q)

        def pr(v):
            c = center_mod(v, q)
            return [c, exact_round_div(c << 64, q)]

        exps = [4, 2, 6, 1, 3, 9] if R == 16 else [2, 1, 3]
        qs_f = [q, mu] + [x for e in exps for x in pr(pow(wR, e, q))]
        qs_i = [q, mu] + [x for e in exps for x in pr(pow(wR, -e, q))]
        rt = pow(g, (q - 1) // 4096, q)
        tw_v = [1] + [pow(rt, 5 * k + 1, q) for k in range(1, R)]
        tw_f = [pr(v) for v in tw_v]
        tw_i = [pr(pow(v, -1, q)) for v in tw_v]
        for nb in (1, 2):
            stride, ncol = 64 * nb, 8 * nb
            xs = adversarial(q, R * ncol, rng)
            for k in range(R):
                for c in range(ncol):
                    h.emu.write_s64(A + k * stride + 8 * c, xs[k * ncol + c])
            h.wr(QS, qs_f)
            h.wr(TW, [v for p in tw_f[1:] for v in p])
            n = h.run(CT, [A, nb, stride, TW, QS])
            got = [[h.emu.read_s64(A + k * stride + 8 * c) for c in range(ncol)]
                   for k in range(R)]
            red = []
            for c in range(ncol):
                bnd = Bound(q)
                col = [xs[k * ncol + c] for k in range(R)]
                ref = model(col, tw_f, qs_f, bnd, False)
                peak[CT] = max(peak[CT], bnd.ratio)
                peakp[CT][pi] = max(peakp[CT][pi], bnd.ratio)
                slow_ref = slow(col, tw_f, qs_f, Bound(q), False)
                for k in range(R):
                    assert got[k][c] == ref[k], (
                        f"R{R} fast CT q[{pi}] nb={nb} col {c} group {k}: "
                        f"emulator {got[k][c]} != model {ref[k]}")
                    assert (ref[k] - slow_ref[k]) % q == 0, (
                        f"R{R} fast CT q[{pi}] col {c} group {k}: differs from "
                        f"the Wave-1 kernel modulo q")
                    outp[CT] = max(outp[CT], abs(ref[k]) / q)
                    assert abs(ref[k]) < 3 * q, "fast CT output not +-3q closed"
                xp = [col[j] * tw_v[j] % q for j in range(R)]
                for kk in range(R):
                    want = sum(xp[j] * pow(wR, kk * j, q) for j in range(R)) % q
                    pos = (4 * (kk % 4) + kk // 4) if R == 16 else (
                        4 * (kk & 1) + (kk >> 1))
                    assert ref[pos] % q == want, (
                        f"R{R} fast CT q[{pi}] col {c} freq {kk}: DFT mismatch")
                # one shrink, as the pointwise stage performs, to meet the
                # fast GS input contract
                red.append([mshrink(v, mu, q, Bound(q)) for v in ref])
            if pi == 0:
                ir[CT].append(n)
                ls[CT].append(h.emu.last_ls64_ops)
            for k in range(R):
                for c in range(ncol):
                    h.emu.write_s64(A + k * stride + 8 * c, red[c][k])
            h.wr(QS, qs_i)
            h.wr(TW, [v for p in tw_i[1:] for v in p])
            n = h.run(GS, [A, nb, stride, TW, QS])
            got = [[h.emu.read_s64(A + k * stride + 8 * c) for c in range(ncol)]
                   for k in range(R)]
            for c in range(ncol):
                bnd = Bound(q)
                ref = model(red[c], tw_i, qs_i, bnd, True)
                peak[GS] = max(peak[GS], bnd.ratio)
                peakp[GS][pi] = max(peakp[GS][pi], bnd.ratio)
                for k in range(R):
                    assert got[k][c] == ref[k], (
                        f"R{R} fast GS q[{pi}] nb={nb} col {c} group {k}: "
                        f"emulator {got[k][c]} != model {ref[k]}")
                    outp[GS] = max(outp[GS], abs(ref[k]) / q)
                    assert (ref[k] - R * xs[k * ncol + c]) % q == 0, (
                        f"R{R} fast round trip q[{pi}] col {c} group {k}")
            if pi == 0:
                ir[GS].append(n)
                ls[GS].append(h.emu.last_ls64_ops)
            # the GS contract itself: feed the edge of (-0.26q, +1.26q)
            edge = reduced_inputs(q, R * ncol, rng)
            for k in range(R):
                for c in range(ncol):
                    h.emu.write_s64(A + k * stride + 8 * c, edge[k * ncol + c])
            h.run(GS, [A, nb, stride, TW, QS])
            for c in range(ncol):
                bnd = Bound(q)
                ref = model([edge[k * ncol + c] for k in range(R)],
                            tw_i, qs_i, bnd, True)
                peak[GS] = max(peak[GS], bnd.ratio)
                peakp[GS][pi] = max(peakp[GS][pi], bnd.ratio)
                for k in range(R):
                    assert h.emu.read_s64(A + k * stride + 8 * c) == ref[k], (
                        f"R{R} fast GS contract edge q[{pi}] col {c} group {k}")
                    outp[GS] = max(outp[GS], abs(ref[k]) / q)
                    assert -(26 * q) // 100 < ref[k] <= (126 * q) // 100, (
                        "fast GS output leaves the (-0.26q, +1.26q) reduction range")
    res = {}
    for k in (CT, GS):
        body = ir[k][1] - ir[k][0]
        res[k] = {"ir_per_block": body, "ls64": ls[k][1] - ls[k][0],
                  "ir_per_es": body / es, "peak_q": peak[k],
                  "out_q": outp[k], "peak_q_by_prime": peakp[k],
                  "in_contract": "3q" if k == CT else "(-0.26q, 1.26q)"}
        if verbose:
            print(f"  {k}: {body} Ir / {es:.0f} es = {body / es:.4f} Ir/es, "
                  f"{ls[k][1] - ls[k][0]} ls64, peak |v| = {peak[k]:.4f} q, "
                  f"|out| <= {outp[k]:.4f} q")
    return res


def merge_measured(res: dict) -> None:
    """Fold this run's rows into the shared v51_measured.json, keeping the
    Wave-1 rows written by test_ntt61_v51.py."""
    import os
    all_res = {}
    if os.path.exists("v51_measured.json"):
        with open("v51_measured.json", encoding="utf-8") as fh:
            all_res = json.load(fh)
    all_res.update(res)
    with open("v51_measured.json", "w", encoding="utf-8") as fh:
        json.dump(all_res, fh, indent=1, sort_keys=True)


def main() -> int:
    verbose = "-q" not in sys.argv
    h = Harness(["ntt61_v51_r16_r8_fast_soa8_ls64.s",
                 "ntt61_v51_r16_r8_soa8_ls64.s"])
    out = {}
    if verbose:
        print("Wave-2 tightened R16 (fast):")
    out.update(run_fast(h, 16, verbose))
    if verbose:
        print("Wave-2 tightened R8 (fast):")
    out.update(run_fast(h, 8, verbose))
    q0 = PRIMES[0][0]
    ceil_q = (1 << 63) / q0
    if verbose:
        print(f"binding prime c=337: int64 ceiling = {ceil_q:.4f} q")
        for k, v in sorted(out.items()):
            print(f"  {k}: peak {v['peak_q']:.4f} q = "
                  f"{100 * v['peak_q'] / ceil_q:.1f}% of int64 "
                  f"({100 * (1 - v['peak_q'] / ceil_q):.1f}% margin)")
    with open("v51_fast_measured.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    merge_measured(out)
    print("ALL TESTS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
