# Instruction ledger

Reference unit: one dense Fp12 multiplication = 1 unit = `C = 20,000`
scalar AArch64 instruction equivalents (protected cost model). Other work
is charged at its instruction count divided by `C`. Measured anchors from
the protected cost model: `blst_fp12_mul = 22,996` instructions,
`blst_fp_mul = 383` instructions. The dense multiplication is charged as
exactly 1 unit and its internal instructions are not double-counted.

## Per-step overhead (both branches): 2,432 instructions

| Work | Bound |
| --- | --- |
| 4 Fp multiplications for the twelve class keys | 1,532 |
| key additions/subtractions/negations (about 12 Fp add/sub) | 360 |
| minimum of 12 keys (11 six-limb compares, early exit) | 200 |
| branch hash mixing, distinguished-point test, table address | 80 |
| exponent updates mod r (two additions or doublings, 4 limbs) | 120 |
| cycle-check comparisons and checkpoint ring | 80 |
| loop control, loads/stores, spills | 60 |
| **total** | **2,432** |

Fp addition/subtraction is charged at 30 instructions (six limbs with
conditional correction and memory traffic), which covers the key
additions above with slack.

## Multiply step

One dense Fp12 multiplication (reference operation, 1 unit) plus the
2,432-instruction overhead:

    1 + 2432/20000 = 1.1216 units.

## Square step

Granger-Scott cyclotomic squaring (proof.md section 4): 3 `fp4_square`
calls, each 3 Fp2 squarings, total 9 Fp2 squarings = 18 Fp-multiplication
equivalents, plus additions, two multiplications by `xi = 1+u`
(additions only) and coefficient permutation.

    kernel <= 18*383 + 2800 = 9,694 instructions
    square step <= (9,694 + 2,432)/20000 = 0.6063 units.

The 2,800-instruction addition/copy allowance covers about 60 Fp
additions/subtractions at 30 instructions each plus loads, stores and
loop control, consistent with the non-multiplication share of the dense
multiplication measurement.

## Mean step and total

Square probability `3/8`, multiply probability `5/8`:

    mean step = 0.625*1.1216 + 0.375*0.6063 = 0.9284 units
    S = 1.10 * sqrt(2 * ((r-1)/12) * ln(1/0.61)), log2 S = 125.765
    W = 1.001 * S * 0.9284,  log2 W = 125.659

Claimed score `125.68` (rational `12568/100`), above the ledger total.

The `1.001` allowance factor is `2^115.6` units of absolute slack and
covers, with orders of magnitude to spare: the two pairings
(`g = e(P0,Q)` and final verification), multiplier table construction
(`4096` records, each two GT exponentiations and 11 Frobenius conjugates,
below `2^23` units), `2^20` walk starts (below `2^30` units),
distinguished-point inserts/lookups (rate `2^-60` per step),
fruitless-cycle escapes (rate about `2^-15.6` per multiply step),
key-tie fallbacks, scalar recovery, `[x]P0`, parsing and output.
Preprocessing alone is below `2^31` units and is included in the total.

## Memory

Distinguished records: `S * 2^-60 = 2^65.7` expected, each at most
112 bytes (48-byte key, two 32-byte exponents, kappa and table overhead),
below `2^72.5` bytes. Multiplier table `4096*12` Fp12 elements is
28 MB; walk states for `2^20` walks are below 1 GB. Peak total storage
is below `2^73` bytes. Nonuniform advice is 0 bytes; all tables are
constructed and charged above for this one target.
