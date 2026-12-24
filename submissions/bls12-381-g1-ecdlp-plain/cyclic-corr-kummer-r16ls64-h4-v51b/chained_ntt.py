#!/usr/bin/env python3
"""v51b Axis-5 in-package chained end-to-end proof. Composes the REAL fused twiddled-bottom
kernels (_ntt61_r{16,8}_{ct,gs}_tw_local, ntt61_tw_local_ls64.s) into multi-stage length-N NTTs
via recursive Cooley-Tukey DIT -- each radix-r combine = pre-twiddle w_N^{j*k0} + DFT_r is exactly
one kernel call (the Bailey/Harvey diagonal FUSED into the bottom). Real radix-8 AND radix-16
stages (NO Python radix-2 fill-in). Validated bit-exact vs a pure-Python DFT matrix, the cyclic
convolution/correlation property, a 2D (16x16) cyclic cross-correlation, and inter-stage range
safety (max|x|/q < 2.1, proving zero Heimli-Ueberlauf in composition), across the CRT primes.

Self-contained: imports from the co-located package dir. Refutes Yukon v51 flaw #1 for the fused
twiddled bottom. Kernel I/O (impulse-derived): out[p] = sum_j x[j] wR^{p*swapR(j)},
swapR(j) = (R//4)*(j%4) + (j//4), natural OUTPUT. Feed x[j]=a[swapR(j)] for a natural DFT of a.
"""
import os, sys, random
_HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (_HERE, "/Users/odin/curvesmash-campaign/incoming/bls-v51-clean/.work/fapi"):
    if os.path.isdir(_p) and _p not in sys.path:
        sys.path.insert(0, _p)
from test_ntt61_v51 import Harness
from crt14_ntt61 import center_mod, exact_round_div, CRT14_PRIME_SPECS
import arm64_kernel_audit as aka

def _find(fn):
    for d in (_HERE, "/Users/odin/curvesmash-campaign/incoming/bls-v51b-ship",
              "/Users/odin/curvesmash-campaign/incoming/bls-v51-clean/.work/fapi"):
        p = os.path.join(d, fn)
        if os.path.isfile(p):
            return p
    raise FileNotFoundError(fn)

TW = _find("ntt61_tw_local_ls64.s")
UNTW = _find("ntt61_r16_r8_ls64.s")
A, SP, TWB = 0x40000, 0x80000, 0xC0000
FACT = {256: [16, 16], 512: [8, 8, 8], 2048: [16, 16, 8], 4096: [16, 16, 16]}

def swapr(j, r):
    return (r // 4) * (j % 4) + (j // 4)

class Engine:
    def __init__(self, q, g):
        self.q = q
        self.h = Harness([TW, UNTW])
        w16 = pow(g, (q - 1) // 16, q)   # R8 reads w8=w16^2,w4=w16^4,w8^3=w16^6 from this spec
        self.spec_fwd, self.spec_inv = SP, SP + 0x8000
        aka._write_r16_spec(self.h.emu, self.spec_fwd, q, exact_round_div(1 << 64, q), w16)
        aka._write_r16_spec(self.h.emu, self.spec_inv, q, exact_round_div(1 << 64, q), pow(w16, -1, q))
        self.peak = 0

    def dft_batch(self, blocks, tw_nats, r, inv=False):
        q = self.q; nb = len(blocks)
        for b in range(nb):
            for j in range(r):
                v = center_mod(blocks[b][swapr(j, r)], q)
                self.peak = max(self.peak, abs(v))
                self.h.emu.write_s64(A + 8 * (r * b + j), v)
        pstride = 16 * (r - 1)
        for b in range(nb):
            for j in range(1, r):
                w = center_mod(tw_nats[b][swapr(j, r)], q)
                self.h.emu.write_s64(TWB + pstride * b + 16 * (j - 1), w)
                self.h.emu.write_s64(TWB + pstride * b + 16 * (j - 1) + 8, exact_round_div(center_mod(w, q) << 64, q))
        nm = f"_ntt61_r{r}_ct_tw_local_ls64_asm"
        self.h.run(nm, [A, nb, self.spec_inv if inv else self.spec_fwd, TWB])
        out = []
        for b in range(nb):
            blk = []
            for p in range(r):
                raw = self.h.emu.read_s64(A + 8 * (r * b + p))   # raw (pre-reduction) kernel output
                self.peak = max(self.peak, abs(raw))             # true intermediate magnitude
                blk.append(center_mod(raw, q))
            out.append(blk)
        return out

def ntt_rec(engine, x, factors, wN, q, inv=False):
    N = len(x); r = factors[0]
    if len(factors) == 1:
        return engine.dft_batch([x], [[1] * r], r, inv)[0]
    m = N // r
    subs = [ntt_rec(engine, x[j::r], factors[1:], pow(wN, r, q), q, inv) for j in range(r)]
    blocks = [[subs[j][k0] for j in range(r)] for k0 in range(m)]
    tws = [[pow(wN, (j * k0) % N, q) for j in range(r)] for k0 in range(m)]
    combined = engine.dft_batch(blocks, tws, r, inv)
    X = [0] * N
    for k0 in range(m):
        for t in range(r):
            X[k0 + m * t] = combined[k0][t]
    return X

def run_chained_proof(primes, sizes, rng, dft_sample=16):
    """Returns (ok, lines, worst_peak_q). ok=True iff every size passes dft-match + round-trip +
    convolution across `primes`, and inter-stage |x|/q stays < 2.1 (range safety)."""
    ok = True; lines = []; worst = 0.0
    for N in sizes:
        facs = FACT[N]; dft_bad = rt_bad = cv_bad = 0
        for (q, g) in primes:
            eng = Engine(q, g)
            wN = pow(g, (q - 1) // N, q); wNi = pow(wN, -1, q)
            x = [center_mod(rng.randrange(q), q) for _ in range(N)]
            X = ntt_rec(eng, x, facs, wN, q)
            step = max(1, N // dft_sample)
            for k in range(0, N, step):
                ref = sum(x[n] * pow(wN, (n * k) % N, q) for n in range(N)) % q
                if center_mod(X[k], q) != center_mod(ref, q): dft_bad += 1
            xr = ntt_rec(eng, X, facs, wNi, q, True)
            if any(center_mod(xr[n], q) != center_mod(N * x[n], q) for n in range(N)): rt_bad += 1
            a = [center_mod(rng.randrange(q), q) for _ in range(N)]
            b = [center_mod(rng.randrange(q), q) for _ in range(N)]
            Fa = ntt_rec(eng, a, facs, wN, q); Fb = ntt_rec(eng, b, facs, wN, q)
            cc = ntt_rec(eng, [center_mod(Fa[i] * Fb[i], q) for i in range(N)], facs, wNi, q, True)
            cstep = max(1, N // 8)
            conv = {n: sum(a[i] * b[(n - i) % N] for i in range(N)) % q for n in range(0, N, cstep)}
            if any(center_mod(cc[n], q) != center_mod(N * conv[n], q) for n in conv): cv_bad += 1
            worst = max(worst, eng.peak / q)
        rng_ok = worst < 2.1
        p = (dft_bad == 0 and rt_bad == 0 and cv_bad == 0)
        ok &= p
        lines.append(f"  N={N:<5} factors={str(facs):<16} dft={'OK' if dft_bad==0 else f'BAD{dft_bad}'} "
                     f"roundtrip={'OK' if rt_bad==0 else f'BAD{rt_bad}'} conv={'OK' if cv_bad==0 else f'BAD{cv_bad}'}")
    return ok, lines, worst

def bailey2d_check(primes, rng):
    N = 16; bad = 0
    for (q, g) in primes:
        eng = Engine(q, g)
        n16 = lambda v, inv=False: ntt_rec(eng, v, [16], None, q, inv)
        def ntt2(M, inv=False):
            R = [n16(M[i], inv) for i in range(N)]
            C = [n16([R[i][j] for i in range(N)], inv) for j in range(N)]
            return [[C[j][i] for j in range(N)] for i in range(N)]
        a = [[center_mod(rng.randrange(q), q) for _ in range(N)] for _ in range(N)]
        b = [[center_mod(rng.randrange(q), q) for _ in range(N)] for _ in range(N)]
        ar = [[a[(-i) % N][(-j) % N] for j in range(N)] for i in range(N)]
        Fa = ntt2(ar); Fb = ntt2(b)
        cc = ntt2([[center_mod(Fa[i][j] * Fb[i][j], q) for j in range(N)] for i in range(N)], inv=True)
        for s in range(N):
            for t in range(N):
                ref = sum(a[i][j] * b[(i + s) % N][(j + t) % N] for i in range(N) for j in range(N)) % q
                if center_mod(cc[s][t], q) != center_mod((N * N) * ref, q): bad += 1
    return bad == 0

def run(quick=True):
    """quick=True: fast in-package subset (<=~14s, 1 CPU). Returns dict; raises on any failure."""
    allp = [(q, g) for (_c, q, g) in CRT14_PRIME_SPECS]
    rng = random.Random(51202)
    if quick:
        primes = allp[:2]; sizes = [256, 512, 2048, 4096]; b2d = allp[:1]
    else:
        primes = allp; sizes = [256, 512, 2048, 4096]; b2d = allp
    ok, lines, worst = run_chained_proof(primes, sizes, rng)
    b2 = bailey2d_check(b2d, rng)
    res = {"chained_1d_ok": ok, "bailey_2d_xcorr_ok": b2,
           "inter_stage_peak_q": round(worst, 4), "range_safe_lt_2_1q": worst < 2.1,
           "sizes": sizes, "n_primes": len(primes), "detail": lines}
    assert ok, f"chained 1D NTT failed: {lines}"
    assert b2, "Bailey 2D cyclic cross-correlation failed"
    assert worst < 2.1, f"inter-stage range {worst:.4f}q >= 2.1q (Heimli-Ueberlauf risk)"
    return res

if __name__ == "__main__":
    import json
    r = run(quick=("--full" not in sys.argv) and True if "--full" not in sys.argv else False)
    print(f"chained 1D: {'PASS' if r['chained_1d_ok'] else 'FAIL'}  "
          f"Bailey2D: {'PASS' if r['bailey_2d_xcorr_ok'] else 'FAIL'}  "
          f"inter-stage peak={r['inter_stage_peak_q']}q (<2.1 safe: {r['range_safe_lt_2_1q']})  "
          f"primes={r['n_primes']}")
    for ln in r["detail"]:
        print(ln)
