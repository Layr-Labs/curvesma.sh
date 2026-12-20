# Per-operation instruction schedule (self-contained)

This submission charges arithmetic at the **same analytic AArch64
instruction-equivalent bounds** used by the in-repo organizer baseline
(`submissions/bn254-gt-dlp/rho-baseline-v2-20261110/machine.md`), reproduced
here so the package stands alone. No price is lowered relative to that baseline;
the score improvement is purely the collision method (Floyd -> distinguished
points) and the one-trial honest success cap. All counts are deliberately loose
caps that include loads, stores, address formation, carry propagation, loop
control and calls. One processor; 64-bit scalar registers; `B = 2^64`, residues
stored as four little-endian words (both `p` and `r` are odd and `< 2^254`). A
64x64 product is `MUL` + `UMULH`; 128-bit sums use `ADDS`/`ADC`; subtraction and
compare use `SUBS`/`SBC`/`CSET`. No 128-bit unit-cost arithmetic is assumed.

## Modular multiplication (Montgomery CIOS/REDC), `Fp` or `Zr`

| Work | Count | Max instr each | Bound |
|---|---:|---:|---:|
| Schoolbook product cell | 16 | 48 | 768 |
| REDC product cell | 16 | 48 | 768 |
| Carry-propagation cell (fixed bounds) | 28 | 16 | 448 |
| `q = t[i]*n0`, outer-pass setup (8 passes) | 8 | 32 | 256 |
| Init 9 words, subtract modulus, select 4-word result | 1 | 512 | 512 |
| Calls, spills, remaining loop control | 1 | 512 | 512 |
| **Total** | | | **3264 < 4096** |

So one modular multiplication is charged at `<= 4096` instructions. The full
product `a*b < R^2` occupies 9 words; REDC cancels one low word per pass, and
`U = (a*b + q*m)/R < 2m < 2^255`, so the ninth word is zero and one conditional
subtraction canonicalizes.

## Modular add / subtract / negate / compare, 4-word

Each costs `<= 256` instructions: at most four carry/borrow cells, a 4-word
conditional correction/selection, fixed loads/stores. A nonzero inverse mod `p`
or `r` is `x^{m-2}` with `<= 508` modular multiplications plus `< 2^16` overhead,
`< 2^22` instructions (used only once, in recovery).

## BN254 Fp12 multiplication, `G = 2^20`

Protected polynomial basis `Fp[w]/(w^12 - 18 w^6 + 82)`, canonical Montgomery
coefficients. Form the degree-22 convolution with **144 modular multiplications**
and 144 modular additions; reduce `k = 22..12` using `w^12 = 18 w^6 - 82`.
Multiplication by 18 is `<= 7` modular additions (five doubles, two adds); by 82
is `<= 10` (seven doubles, three adds); two accumulator adds and one negation per
high coefficient. Thus `<= 400` modular add/sub/neg cover convolution and
reduction:

```
144 * 4096  +  400 * 256  =  692224.
```

Scratch zeroing/copying of the 23-coefficient buffer and 12-coefficient output,
all indexing, calls and spills (144 convolution cells + 11 reduction cells +
< 200 word-copy/zero cells, `<= 128` instr per cell) fit in a further `< 2^16`,
so the whole Fp12 multiplication is `< G = 2^20`. Squaring may reuse this.
No normalization price is double-counted. This is a schoolbook convolution;
a Karatsuba tower (54 `Fp` multiplications) would be strictly cheaper, but this
submission does **not** rely on that and charges the schoolbook `2^20`.

## Hash / encode / index / distinguished-point predicate, `H = 2^16`

`enc(Y)` is the injective 384-byte concatenation of the twelve canonical
Montgomery residues (fixed 32-byte big-endian each) — an internal encoding,
distinct from the external standard-coefficient input encoding, needing no
conversion out of Montgomery form per step. `SHA-256(salt || enc(Y))` over the
416-byte message uses seven 64-byte blocks; `<= 100` scalar instructions per
expanded-word/round pair over `7*64` pairs is `44800`, plus `16384` for
serialization/padding/setup/extraction: `H = 2^16` covers hashing and encoding.
The low 5 bits of digest byte zero give the 32-adding index; the low 70 bits of
the digest give the distinguished-point predicate — both from the single digest,
so the predicate adds nothing beyond `H`.

## Step bookkeeping, `A = 4096`

Read one of 32 records (index * record size + base pointer, `<= 112` words
copied), two modular additions of the 4-word exponents `a, b` modulo `r`, state
update, function control and spills: `A = 4096` beyond `G + H`.

## Per step and totals

```
PER_STEP = G + H + A = 1048576 + 65536 + 4096 = 1118208 = 2^20.092757
M        = 1.2115850569 * sqrt(r),  log2(M) = 127.0752413674   (success >= 0.50)
R_main   = M * PER_STEP,            log2(R_main) = 147.1679985083
R_dp     <= 2^(57.075 + 12) = 2^69.08   (hash-table work, negligible)
F_setup  <= 2^40                        (setup/precompute/recovery/output, negligible)
R_total  :  log2(R_total) = 147.1679985083
W = R_total / 20000 :  log2(W) = 132.8802861288
score (ceil 1e-6)   = 132.880287
```

## Output (scalar only)

This track asks for the scalar `x` (`0 <= x < r`), serialized as 64 lowercase
hex characters. Output is a single canonical reduction and serialization of the
recovered `x`, `< 2^14` instructions, inside `F_setup`. No pairing is evaluated
and no source-group point is produced by the attack: the challenge is the GT
discrete logarithm itself, and the recovered scalar is the complete answer, with
`x = 0` output exactly when `z = 1`. The one-time recovery inverse mod `r`
(`<= 2^22` instructions) and the final `g^x = z` verification (one GT
exponentiation, `<= 508` Fp12 multiplications, `< 2^30` instructions) are also
inside `F_setup`.
