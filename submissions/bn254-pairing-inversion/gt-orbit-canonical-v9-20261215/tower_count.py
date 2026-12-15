#!/usr/bin/env python3
"""Multiplication budget derivation (evidence for proof.md ledger).

Base field: fp_mont.c is a correct CIOS Montgomery multiplication
for BN254 Fp (4x64-bit limbs, canonical inputs and canonical
output in [0, p), final conditional subtraction always performed).
Compiled with
  clang -target aarch64-linux-gnu -nostdinc -O3 -S fp_mont.c
it is fp_mont_aarch64.s: 259 scalar AArch64 instructions, fully
unrolled (no loop), including prologue/epilogue, constant
materialisation, loads/stores, spills and the final conditional
subtraction.  The ledger prices one Fp multiplication at
300 instructions = 259 compiled + 41 allowance for call/loop
integration in tower code.  experiment.py verifies a line-by-line
Python model of fp_mont.c against a*b*R^{-1} mod p with canonical
output (the runner cannot compile C); the instruction count is
read off the supplied assembly.

Tower composition (Karatsuba), Fp2 overhead applied consistently
in the dense product and in Frobenius generation:
  Fp2  = 3*Fp + 60        = 960   at Fp = 300
  Fp6  = 6*Fp2 + 500      = 6260
  Fp12 = 3*Fp6 + 400      = 19180
Additive constants cover Karatsuba additions/subtractions,
nonresidue (xi) multiplications and reductions.
Frobenius step = 7*Fp2 + 200 = 6920; 11 steps = 76120.
Key extraction = 10080 + 76120 + 2112 + 24960 + 32 + 37 = 113341.
Per leaf = 19180 + 113341 + 1060 + 22 + 64 = 133667.

Sensitivity over ALL Fp uses per leaf: the dense Fp12 product
contains 54 Fp multiplications and Frobenius generation
11*7*3 = 231, total 285, so per_leaf(F) = 285*F + 48167 with
the Fp2 overhead and all other lines fixed.  Scores (expected
leaves 2^124.037, C = 20000): F=259 (compiled count itself)
per-leaf 121982, score 126.645; F=300 (ledgered) 133667,
126.777; F=330 142217, 126.867, below the 126.90 claim;
F=360 150767, 126.951, above the claim (disclosed).  The claim
covers an Fp price up to about 341.
"""
import json, math

def per_leaf(F):
    fp2 = 3 * F + 60
    fp6 = 6 * fp2 + 500
    fp12 = 3 * fp6 + 400
    key = 10080 + 11 * (7 * fp2 + 200) + 2112 + 24960 + 32 + 37
    return fp12 + key + 1060 + 22 + 64

def score(F):
    el = 125.005864 + math.log2(0.3902 * math.sqrt(6 * math.pi / 11))
    return el + math.log2(per_leaf(F) / 20000)

if __name__ == "__main__":
    out = {"fp_compiled_instructions": 259, "fp_ledgered_price": 300,
           "fp2": 3 * 300 + 60, "fp6": 6 * 960 + 500,
           "fp12": 3 * 6260 + 400, "frobenius_step": 7 * 960 + 200,
           "key_extraction": 113341, "per_leaf": per_leaf(300),
           "fp_uses_per_leaf": 285,
           "sensitivity_all_uses": {
               str(F): {"per_leaf": per_leaf(F),
                        "score": round(score(F), 3)}
               for F in (259, 300, 330, 360)},
           "claimed_score": 126.90}
    assert per_leaf(300) == 133667
    assert all(per_leaf(F) == 285 * F + 48167
               for F in (259, 300, 330, 360))
    print(json.dumps(out, indent=2))
