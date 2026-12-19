#!/usr/bin/env python3
"""Fp12 multiplication budget derivation (evidence for proof.md ledger).

BLS12-381: ledger the track reference dense Fp12 multiplication count
22,996 instructions. Tower cross-check from the 383-instruction
base-field reference multiply (Karatsuba composition):
  Fp2  = 3*Fp + 90
  Fp6  = 6*Fp2 + 600
  Fp12 = 3*Fp6 + 600
BN254: no reference count; tower estimate pricing the 254-bit
base-field multiply at 150 instructions, deliberately above comparable
supplied budgets (P-256 sparse-CIOS 111, secp256k1 special-reduction
103) because BN254's prime is not especially sparse:
  Fp2  = 3*Fp + 60
  Fp6  = 6*Fp2 + 500
  Fp12 = 3*Fp6 + 400  -> 11,080, ledgered as 11,080.
Additive constants cover tower additions, xi multiplications and
reductions, scaled by limb count (4 vs 6) from the BLS constants
(90/600/600). BN claim 126.25 covers Fp12 up to ~17,500 (key extraction dominates). Sensitivity (v7 ledger): Fp 110 -> Fp12 8,920, score 126.11; Fp 180 -> Fp12 12,700, score 126.17 (below claim).
BLS v8 claim 127.85 covers both the 22,996 reference count (score
127.699) and the 24,702 tower cross-check (score 127.714). Sensitivity of the claimed scores to these budgets is
tabulated in proof.md; key extraction (Frobenius conjugates at full generic
constant-multiplication rates + TurboSHAKE256) now dominates the
non-multiplication ledger; see proof.md.
"""
import json

def tower(fp, a2, a6, a12):
    fp2 = 3 * fp + a2
    fp6 = 6 * fp2 + a6
    fp12 = 3 * fp6 + a12
    return {"Fp": fp, "Fp2": fp2, "Fp6": fp6, "Fp12": fp12}

if __name__ == "__main__":
    print(json.dumps({
        "bls12_381_tower_cross_check": tower(383, 90, 600, 600),
        "bls12_381_ledgered_reference_dense": 22996,
        "bn254_tower_estimate_fp150": tower(150, 60, 500, 400),
        "bn254_tower_sensitivity_fp110": tower(110, 60, 500, 400),
        "bn254_tower_sensitivity_fp180": tower(180, 60, 500, 400),
        "bn254_ledgered": 11080,
    }, indent=2))
