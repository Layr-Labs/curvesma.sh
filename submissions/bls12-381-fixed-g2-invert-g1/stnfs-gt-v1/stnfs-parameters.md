# STNFS parameters and the measured per-point anchor (appendix to proof.md)

This appendix supplies the concrete STNFS polynomial selection, the yield
parameters, and the derivation of the measured per-sieved-point instruction
cost used in `proof.md` §4. It introduces no new claim; it supports the cost
ledger.

## A. Polynomials and tower (Guillevic–Singh 2019/885, Table 10, BLS-381)

BLS12-381 seed `u = -0xd201000000010000`, `|u| = 2^63.71`. The BLS-381 row of
GS Table 10 is this exact curve (`‖g_y‖∞ = 2^63.71 = |u|`).

| item | value |
|---|---|
| variant | STNFS (special, tower), `κ = 2`, `η = 6`, `κη = 12` |
| `h` | `Y^6 − Y^2 + 1` (deg 6, irreducible mod `p`), `1/ζ_{K_h}(2) = 0.9192` |
| `f_y` | `X^12 − 2yX^10 + 2y^3X^6 + y^5X^2 + y^2 − 1` (deg 12, `‖·‖∞ = 2`) |
| `g_y` | `X^2 − u·y = X^2 + 15132376222941642752·y` |
| `α(f), α(g)` | `2.1788`, `0.9598` (`B0 = 10^3`) |
| box half-width `A` (all 12 coeffs of `a(y),b(y)` in `[−A,A]`) | `686` |
| smoothness bound `B` (both sides) | `2^65.316` |
| avg `log2 N_f`, `log2 N_g` | `724.89`, `497.04` (sum `1221.93`) |
| avg `B`-smooth probability | `2^−62.566` |
| relation-collection space `(2A+1)^12 / 2` | `2^124.08` |
| factor base `2·Li(B)` | `2^60.848` |
| relations obtained | `2^61.39` |
| **GS total cost (their units)** | **`2^126`** |

`f_y` and `g_y` share an irreducible degree-2 factor mod `(p, h)` defining
`F_{p^12}` (the STNFS tower construction of GS §3), and both are **even in `X`**,
giving the `x → −x` automorphism used for the extra factor 2 in the sieving
domain (`2^124.08 → 2^123.08`). GS verify the automorphism saving on their
BN-382 worked example (`V0 = 2^121.08 → time 2^122.00 = V0/2 · ln ln B`).

Independent Dickman cross-check of the smoothness probability (no `α`, no
Murphy-E): `ρ(724.89/65.316) · ρ(497.04/65.316) = 2^−40.95 · 2^−23.00 =
2^−63.95`, consistent with GS's `α`-corrected `2^−62.57` to 1.4 bits.

GS's own cost decomposition (their §6), in **GS units**:

- Relation collection `= ((2A+1)^12 / 2 / autos) · c_sieve`, `c_sieve = ln ln B
  ≈ 3.81 = 2^1.93`, counting **one sieve update per unit**. `→ 2^123.08 · 2^1.93
  = 2^125.0` sieve-update units.
- Linear algebra `= cnst · wt · (#F/flt)^2`, `wt = 200`, `flt = 20`,
  `cnst = ⌈log2 r / 64⌉ = 4`; block-Wiedemann `N^2·wt` word multiply-adds mod
  `r`. Balanced against collection, implied `N ≈ 2^57.7`, effective filtering
  factor ≈ 9. (GS flag `wt=200, flt=20` as arbitrary, their Remark 5.)
- Individual log: "very small in comparison", no number given.

The `2^126` is therefore `≈ 2^125` **sieve updates** plus `≈ 2^125` **word
multiply-adds** — elementary units, each a few AArch64 instructions, **not**
dense Fp12 multiplications. This is the unit mismatch that `proof.md` prices.

## B. Measured per-point cost anchor (De Micheli–Gaudry–Pierrot, 2021/707)

The only implemented Tower-NFS sieving in the literature. Field `GF(p^6)`,
521 bits, **dimension-6** lattice sieving (enumeration with automorphisms).

Reported:

- `1.28 M` special-`q`; 6-D enumeration ball of radius 21 holding
  `4.43·10^8` points each (`≈ 2.2·10^8` up to sign).
- `18.7 M` relations in **25,300 core-hours** on Xeon Gold 6130 (2.1 GHz base,
  3.7 GHz turbo).
- Matrix `1.51 M` rows after structured Gaussian elimination, 150
  coeffs/row, 5+2 Schirokauer maps; linear algebra `1,400` core-hours.

Per-point derivation (used in `proof.md` §4):

```
total sieved points ≈ 1.28e6 special-q × 2.2e8 points/q ≈ 2.8e14 ≈ 2^48.0
core-seconds        ≈ 25,300 h × 3600 = 9.1e7 s
cycles (at 2.1–3.7 GHz) ≈ 1.9e17 – 3.4e17 ≈ 2^57.4 – 2^58.2
cycles / point      ≈ 2^(57.4..58.2 − 48.0) = 2^9.4 – 2^10.2
instructions / point ≈ 2^10 – 2^11.5   (IPC and enumeration/bucket overhead)
```

This is a first, unoptimized implementation with heavy per-`q` and per-ideal
overhead. `proof.md` charges `2^(11.5 + 1.0) = 2^12.5` instructions/point: the
measured 6-D upper end plus a +1-bit penalty for the (unimplemented)
dimension 12. For reference, a term-by-term central model of the 12-D inner loop
(≈2.6 bucket updates/point/side × ~12 instr + small-prime pattern sieve + scan +
amortized per-`q` setup) gives ≈ `2^6` instructions/point; the claimed `2^12.5`
is `≈ 90×` that central model.

Supporting context (not used as the anchor): a 4-D exTNFS record in `F_{p^4}`
(arXiv 2212.04999) used ≈ 52,663 core-hours for 58.8 M raw relations, with box
sieving beating sphere sieving in 4-D. No 12-D sieving has been implemented;
that is the honest frontier and the reason for the dimensional penalty and the
4.6-bit break-even cushion documented in `proof.md` §4.

## C. Linear-algebra instruction model (proof.md §5)

Block Wiedemann mod `r` (255 bits), `N = 2^57.7`, `wt = 200`:

- per nonzero per mat-vec: index load 1 + address 1 + 4-limb load 4 + 5-limb
  add/adc 5 + loop 1 = **12 instructions** (matrix entries ±1; lazy 5-limb
  vector residue mod `r`).
- iterations `≈ 2.5 N`; Schirokauer-map dense columns folded as `f_SM = 1.5`
  (`K_f` total degree 72, ≤70 SM columns).
- `R_LA = 2.5 · (2^57.7)^2 · 200 · 12 · 1.5 = 2^128.54` instructions
  (`≈ 2^114.25` reference units).

## D. py_ecc pinned convention

The profile pins `e(P,Q) = py_ecc.optimized_bls12_381.pairing(Q, P,
final_exponentiate=True)` at commit `04151f0…`, i.e. the library takes `G2`
first. All glue in `proof.md` §10 calls the pairing as `pairing(Q0, P)` /
`pairing(Q, P0)` accordingly. Acceptance compares all 12 GT coefficients after
the final exponentiation; raw Miller equality is not required.
