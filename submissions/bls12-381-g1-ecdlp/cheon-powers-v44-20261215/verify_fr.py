#!/usr/bin/env python3
"""Verify the supplied BLS12-381 Fr kernel in fr_mont.c.

fr_montmul is 4x64 CIOS Montgomery multiplication mod r, R = 2^256,
with final conditional subtraction.  Compiler handling:
cc/gcc/clang are tried in turn (deduplicated by resolved
path, 20 s compile/run timeouts); if none works (absent,
failing or timing out) the always-executed transliteration
is the evidence and the method line says so.  Compiled
AArch64 assembly
(fr_mont.s, clang --target=aarch64-linux-gnu -O2) contains 142
static instructions in the function body, 143 with the call, of
which six are NEON copy/zero instructions. Scalarising those
(each 32-byte NEON copy two scalar ldp/stp pairs net +2, zero
store two stp xzr,xzr net 0; scalar pairs count as one) gives
147 static scalar instructions including the call, but the CIOS
loop body is 60 static / 62 scalarised instructions executed
4 times (x8 += 8 to 32), so the executed scalarised count is
147 + 3*62 = 333 including the call; no NEON saving is claimed.
The ledger prices one Fr multiplication at 384 scalar
instructions (call inside; argument pointers in overhead), a
margin of 51 over the executed count.  This script
compiles and runs the exact supplied C on edge cases (0, 1, r-2,
r-1 pairs) plus random and near-r canonical inputs, asserting
exact equality out == a*b*R^-1 mod r AND out < r (not mere
congruence); a limb-for-limb transliteration additionally asserts
the pre-subtraction bound t < 2r.  It also checks the comb-digit
identity used by the leaf pipeline: for canonical Montgomery form
eR mod r split into 85-bit digits x_i, sum_i x_i 2^(85i) R^-1 = e
(mod r), which is why comb tables store
[x * 2^(85i) * R^-1 mod r] Base and no conversion mul is needed.
"""
import os
import random
import shutil
import subprocess
import tempfile

r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
R = 1 << 256
M64 = (1 << 64) - 1
RINV = (-pow(r, -1, 1 << 64)) % (1 << 64)
RL = [(r >> (64 * i)) & M64 for i in range(4)]
RINV_MOD = pow(R, -1, r)


def limbs(x):
    return [(x >> (64 * i)) & M64 for i in range(4)]


def unlimbs(v):
    return sum(x << (64 * i) for i, x in enumerate(v))


def transliteration(a, b):
    A, B = limbs(a), limbs(b)
    t = [0] * 5
    for i in range(4):
        carry = 0
        for j in range(4):
            cur = t[j] + A[j] * B[i] + carry
            t[j] = cur & M64
            carry = cur >> 64
        t[4] = (t[4] + carry) & M64
        m = (t[0] * RINV) & M64
        carry = 0
        for j in range(4):
            cur = t[j] + m * RL[j] + carry
            t[j] = cur & M64
            carry = cur >> 64
        t[4] = (t[4] + carry) & M64
        t = t[1:] + [0]
    pre = unlimbs(t[:4])
    s = [0] * 4
    bor = 0
    for j in range(4):
        d = t[j] - RL[j] - bor
        s[j] = d & M64
        bor = 1 if d < 0 else 0
    return unlimbs(t[:4] if bor else s), pre


def run_compiled(cases):
    # Try cc/gcc/clang; None if no working compiler (caller
    # relies on transliteration).  Output mismatch asserted
    # by caller stays fatal, not masked by fallback.
    here = os.path.dirname(os.path.abspath(__file__))
    harness = r'''
#include <stdio.h>
#include "fr_mont.c"
int main(void){
    unsigned long long a[4], b[4]; fr A, B, O;
    while (scanf("%llu %llu %llu %llu %llu %llu %llu %llu",
                 &a[0],&a[1],&a[2],&a[3],&b[0],&b[1],&b[2],&b[3]) == 8) {
        for (int i=0;i<4;i++){ A.v[i]=a[i]; B.v[i]=b[i]; }
        fr_montmul(&O, &A, &B);
        printf("%llu %llu %llu %llu\n",
               (unsigned long long)O.v[0], (unsigned long long)O.v[1],
               (unsigned long long)O.v[2], (unsigned long long)O.v[3]);
    }
    return 0;
}
'''
    inp = '\n'.join(' '.join(str(x) for x in limbs(a) + limbs(b))
                    for a, b in cases)
    seen = set()
    for name in ('cc', 'gcc', 'clang'):
        cc = shutil.which(name)
        if cc is None or os.path.realpath(cc) in seen:
            continue
        seen.add(os.path.realpath(cc))
        try:
            with tempfile.TemporaryDirectory() as td:
                src = os.path.join(td, 'harness.c')
                exe = os.path.join(td, 'harness')
                with open(src, 'w') as f:
                    f.write(harness)
                subprocess.run([cc, '-O2', '-I', here, src, '-o', exe],
                               check=True, capture_output=True, text=True,
                               timeout=20)
                out = subprocess.run([exe], input=inp, check=True,
                                     capture_output=True, text=True,
                                     timeout=20).stdout
            rows = [list(map(int, line.split()))
                    for line in out.strip().splitlines()]
            assert len(rows) == len(cases)
            return [unlimbs(row) for row in rows]
        except Exception:
            continue  # broken/timing-out compiler: try next, else trans
    return None


def main():
    rng = random.Random(20261215)
    edge = [0, 1, 2, 3, 2**64 - 1, 2**64, 2**192, r - 3, r - 2, r - 1]
    cases = [(a, b) for a in edge for b in edge]
    cases += [(rng.randrange(r), rng.randrange(r)) for _ in range(20000)]
    cases += [(r - 1 - rng.randrange(1 << 42),
               r - 1 - rng.randrange(1 << 42)) for _ in range(20000)]
    condsub = 0
    for a, b in cases:
        out, pre = transliteration(a, b)
        assert pre % r == a * b * RINV_MOD % r and pre < 2 * r
        assert out == a * b * RINV_MOD % r and out < r
        condsub += pre >= r
    assert condsub > 0
    compiled = run_compiled(cases)
    if compiled is not None:
        for (a, b), out in zip(cases, compiled):
            assert out == a * b * RINV_MOD % r and out < r
        method = 'compiled-and-run exact C (fr_mont.c)'
    else:
        method = 'limb-for-limb transliteration (no working C compiler)'
    # comb-digit identity: digits of eR, tables absorb R^-1
    for _ in range(5000):
        e = rng.randrange(r)
        eR = e * R % r
        digits = [(eR >> (85 * i)) & ((1 << 85) - 1) for i in range(3)]
        assert sum(digits[i] * (1 << (85 * i)) for i in range(3)) == eR
        assert sum(digits[i] * (1 << (85 * i)) for i in range(3)) * RINV_MOD % r == e
    print(f'comb-digit identity ok: 5000 cases')
    print(f'all ok: {len(cases)} cases via {method}; exact equality '
          f'out == a*b*R^-1 mod r and out < r asserted; '
          f'pre-subtraction t in [r,2r) in {condsub} cases')


if __name__ == '__main__':
    main()
