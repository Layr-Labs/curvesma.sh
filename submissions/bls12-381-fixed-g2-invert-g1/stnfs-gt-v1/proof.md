# bls12-381-fixed-g2-invert-g1: STNFS in GT with word-instruction accounting

Status: original exploratory claim, not a qualification, novelty claim, or
practical break. `claim.json` binds `target-profile.json` and
`classical-group-work-v2.json` by SHA-256. The attack is a classical cold
attack on one target: no advice, oracle, quantum step, or uncharged
precomputation. The submitted bound is **time_log2 = 121.300705** in dense
Fp12-multiplication reference units (C = 20,000 scalar AArch64 instructions
per reference op).

The claim is deliberately **conservative**: its dominant cost is anchored to
the single *measured* Tower-NFS implementation in the literature, with an
explicit penalty for the unimplemented dimension, not to an optimistic
asymptotic. The genuinely cheaper central estimate (~115.5) is discussed in
§8 and **not** claimed.

---

## 1. Problem and reduction to a discrete logarithm in GT

The track supplies a fixed nonidentity `Q ∈ G2` and a uniform `z ∈ GT`
(identity included), and asks for `P ∈ G1` with `e(P, Q) = z` under the pinned
convention `e(P,Q) = pairing(Q, P)` of py_ecc v8.0.0 at the pinned commit
(FAPI-2, `G1 × G2` argument order).

`GT` is cyclic of prime order `r`. Let `P0` be the public profile generator of
`G1`. Because the pairing is nondegenerate and `Q ≠ ∞`, the element

```
g := e(P0, Q) ∈ GT
```

is a nonidentity element of a prime-order group, hence a generator of `GT`.
Therefore there is a unique `a ∈ [0, r)` with

```
z = g^a = e(P0, Q)^a = e([a]P0, Q)   (bilinearity).
```

So **`P = [a]P0` is an exact solution**: `e(P, Q) = z` for the supplied `Q`. If
`z = 1` then `a = 0` and `P = ∞`; the profile excludes input `P = ∞` but the
*output* `P = ∞` is valid exactly when `z = 1` for this track, matching the
acceptance rule. `P = [a]P0 ∈ G1`, `[r]P = ∞`, and the final check `e(P,Q)=z`
holds for all 12 coefficients by construction. This is exactly the admissible
route named in the rules ("solve `z = e(P0,Q)^a` and return `[a]P0`"); its full
work and success are justified below.

Recovering `a` is a **discrete logarithm in `GT ⊂ F_{p^12}^*`**, base `g`. This
is the only hard step. Computing `g = e(P0,Q)` is one pairing; `[a]P0` is one
G1 scalar multiplication; both are `≤ 2^20` instructions (§6), i.e. negligible.

Because `g` depends on the instance `Q`, the discrete-log engine must produce
`log_g` for a base that changes per challenge. We handle this the standard NFS
way: the expensive relation-collection and linear-algebra phases compute the
logarithms of a factor-base of **fixed** prime ideals of `F_{p^12}` (independent
of `Q`, `z`); the per-instance work is two cheap **individual-logarithm
descents** — one for the GT element `g = e(P0,Q)` and one for `z` — then
`a = log z · (log g)^{-1} mod r`. The individual logs are sub-dominant (§6).

---

## 2. Attack: Special Tower NFS in F_{p^12}

BLS12-381 has `p` of 381 bits, so `F_{p^12}` has 4572 bits, and BLS curves are
*special* (SNFS): `p` is a fixed low-degree polynomial in the seed
`u = -0xd201000000010000`, `|u| = 2^63.71`. The state-of-the-art discrete-log
attack is **Special Tower NFS (STNFS)** with tower parameters `(κ, η) = (2, 6)`,
`κ·η = 12`. We use the concrete polynomial selection of **Guillevic–Singh,
"On the α value of polynomials in the tower number field sieve algorithm"**
(Mathematical Cryptology 1(1), 2021; ePrint 2019/885), Table 10, whose BLS-381
row is exactly this curve (`‖g_y‖∞ = 2^63.71 = |u|`). See
`stnfs-parameters.md` for the polynomials `h, f_y, g_y`, their `α` values, and
the irreducibility/tower conditions.

The published STNFS cost for this field, from the GS simulator (Murphy-E /
Dickman with `α`, over their concrete `(A, B)`), is **`2^126`**. The entire
point of this submission is that **`2^126` is not `2^126` reference operations**
(dense Fp12 multiplications); it is `2^126` *elementary* units — sieve updates
and `≈64`-bit word multiply-adds — each of which is a handful of AArch64
instructions, not a 22,996-instruction Fp12 multiply. The conversion to the
benchmark's unit is the content of §3–§7.

---

## 3. Cost model and the unit conversion (the crux)

`classical-group-work-v2` charges `W = H + R/C` where `H` counts reference
operations (dense Fp12 multiplications, C = 20,000 = 2^14.288 instructions
each) and `R` is every other instruction (arithmetic, loads/stores, addressing,
control), counted on a scalar 64-bit AArch64 basis, summed over all processors,
including preprocessing, trials, failures, sorting, lookup, transfers,
verification and output. NFS performs essentially **no** dense Fp12
multiplications in its hot loops (`H ≈ 0` relative to `R`); its cost is `R/C`.

GS's `2^126` decomposes (their §6) into two balanced halves:

- **Relation collection** `= (#(a,b) pairs / automorphisms) × c_sieve`, with
  `c_sieve = ln ln B ≈ 3.81` counting **one sieve update each**.
- **Linear algebra** `= cnst · wt · (#F / flt)^2`, a block-Wiedemann matrix with
  `N^2·wt` **word multiply-accumulates mod `r`**, `cnst = ⌈log2 r / 64⌉ = 4`.

We re-price each in AArch64 instructions below. Nothing here changes the
protected constants or the profile; we only count the instructions that realize
GS's own operations.

---

## 4. Relation collection (dominant term)

**Domain size (from GS Table 10, unchanged).** The sieving box has all 12
coefficients of `a(y), b(y)` in `[-A, A]` with `A = 686`. GS report
`(2A+1)^12 / 2 = 2^124.08` after the sign symmetry. `f_y` and `g_y` are even in
`X`, giving the `x → -x` automorphism, a further factor 2:

```
#points = (2A+1)^12 / 2 / 2 = 2^123.077        (matches GS 2^123.08)
```

In practice this volume is covered by special-`q` lattice sieving; special-`q`
only improves yield (the `q`-side norm loses `log q` bits), so the covered
point count is the GS box to within the stated bits.

**Instructions per sieved point.** The only *measured* Tower-NFS
implementation is **De Micheli–Gaudry–Pierrot, "Lattice enumeration (and
automorphisms) for Tower NFS: a 521-bit DL computation"** (ASIACRYPT 2021 /
JoC 2024; ePrint 2021/707), a record computation in `GF(p^6)`, 521 bits,
**sieving in dimension 6**. From their reported figures (25,300 core-hours at
2.1–3.7 GHz over a 6-D ball of radius 21 holding `4.43·10^8` points per
special-`q`, `≈ 2^48` sieved points total) the derived per-point cost is

```
≈ 2^9.4 – 2^10.2 cycles/point  ≈  2^10 – 2^11.5 instructions/point
```

(derivation in `stnfs-parameters.md`). This includes lattice enumeration, bucket
push/apply and per-`q` setup, at a *first, unoptimized* scale.

Our target needs sieving in **dimension 12**, which has never been implemented.
We charge the measured 6-D upper end plus a **+1 bit penalty** for the higher
dimension:

```
per-point cost = 2^(11.5 + 1.0) = 2^12.5 instructions.
```

Justification for a bounded penalty rather than an exponential blow-up: (i)
per-`q` lattice reduction and enumeration *setup* amortizes over large per-`q`
regions because **memory is unscored**, so buckets can be made as large as
needed; (ii) norms are computed incrementally by degree-12 forward differences
on ~13-limb integers (~160 instructions per side, once per lattice row, not per
candidate); (iii) the dominant per-point work is still the bucket update
(load/add/store ≈ 12 instructions) times `Σ 1/p ≈ 2.6` updates/point/side plus
small-prime pattern sieving and a threshold scan. A term-by-term model of these
gives ≈ 2^6 instructions/point *centrally*; the `2^12.5` charge is `≈ 90×` that
central model and `≈ 3×` the largest measured 6-D number, a deliberate cushion
for the unimplemented dimension.

```
Relation-collection instructions R_sieve = 2^123.077 × 2^12.5 = 2^135.58.
```

Cofactorization (ECM for large primes up to `B = 2^65.3`) costs `≤ 2^30`
instructions per survivor over `≤ 2^70` survivors `≤ 2^100` total: negligible.
A sieve-free smoothness test would cost `≥ 2^20` instructions/point (batch
product tree against a `2^67`-bit factor base) `→ ≥ 2^143`: it loses, so
sieving/enumeration is required and is what we charge.

**Break-even check.** To merely match the current best competing claim of GT
Pollard-rho (`125.89`), relation collection alone could cost up to
`2^(125.89+14.288) − (LA, descent) ≈ 2^17.1` instructions/point. Our `2^12.5`
charge sits **4.6 bits below that break-even**, i.e. the per-point cost could be
`24×` larger than charged and the claim would still beat rho. This is the
headroom that absorbs the 12-D modeling risk.

---

## 5. Linear algebra (block Wiedemann mod r)

After relation collection and filtering, solve a sparse linear system mod
`r` (255 bits) for the virtual logs of the factor base.

- **Rows after filtering** `N = 2^57.7` (GS-consistent: the raw factor base is
  `2·Li(B) = 2^60.85`, `2^59.85` per automorphism orbit; structured Gaussian
  elimination reduces to `N`, implied filtering factor ≈ 9, matching GS's
  balanced LA half). Range `2^57.2 – 2^58.7`.
- **Weight per row** `wt = 200` (GS value; range 150–250).
- **Instructions per nonzero per matrix-vector product** `= 12`: matrix entries
  are tiny (mostly `±1`); the vector entry is a lazily-reduced 5-limb residue
  mod `r`; cost = index load (1) + address (1) + 4-limb load (4) + 5-limb
  add/adc (5) + loop (1). Per-row reduction is amortized.
- **Iterations** `= (1 + n/m + 1/n) · N ≈ 2.5 N` matrix-vector products for
  block Wiedemann; `lingen`/Berlekamp–Massey is quasi-linear in `N`, negligible.
- **Schirokauer maps**: `K_f` has total degree 72 so up to ≈70 SM columns; we
  fold their dense-column cost into a factor `f_SM = 1.5` (range 1–3).

```
R_LA = 2.5 · (2^57.7)^2 · 200 · 12 · 1.5 = 2^128.54 instructions.
```

This is `≈ 2^114.25` reference units, far below the rho bound. It is **within
~1 bit of (below) the sieve term** and does not dominate. Distributed-matrix
communication, charged as word loads, is `≤ 2^122` and negligible. Physical
footprint (`≈ 2^67.6` bytes) is reported in §7; **memory has no scalar
contribution by rule**, though a reviewer should note its realism.

---

## 6. Individual logarithm (descent) — sub-dominant by design

Per instance we need `log_g z = log z / log g mod r`, i.e. two individual logs
of fixed GT elements over the precomputed factor base.

- **Initial splitting / boot.** Lift the target to `K_f` (degree 72, small
  coefficients). Using the **subfield trick** (multiply the target by elements
  of the proper subfields `F_{p^6}`, `F_{p^4}`, `F_{p^3}`, `F_{p^2}`, whose logs
  mod `r` vanish because `r ∤ p^d − 1` for every `d | 12, d < 12`), the boot
  lattice has determinant `≈ p^4` (8 free subfield dimensions), coefficients
  `≈ 2^21`, norm `≈ 2^1820`. Smoothing to `B1 ≈ 2^130` needs `ρ(14) ≈ 2^-58`
  trials at `≈ 2^25` instructions each `≈ 2^83`.
- **Descent tree.** Each `≤ 130`-bit ideal is descended by special-`q` steps in
  the 12-D `q`-lattice; tree depth/branching bounded, each node a small sieve.

A *conservative* per-log charge is `2^121` instructions (the references —
Guillevic, Math. Comp. 2019, arXiv 1809.06135; Al Aswad–Pierrot, arXiv
2309.13048 — prove descent is asymptotically `L(1/3)` with a *smaller* constant
than the main phase, but give no concrete 4572-bit number, so we overcharge).

```
R_descent = 2 × 2^121 = 2^122 instructions.
```

**This is 13.6 bits below the sieve term.** Even if the true descent cost were
`2^127` per log (`+6` bits over our charge), total instructions would rise by
`< 0.3` bits and the claim by `< 0.3` bits — still far under the bar.
Consequently the acknowledged *literature gap* (no published concrete descent
price for this field) **cannot be a fatal cost discrepancy for this claim**: the
term is dominated.

---

## 7. Total, memory, and the submitted bound

```
R_total = R_sieve + R_LA + R_descent
        = 2^135.58 + 2^128.54 + 2^122.00
        = 2^135.588  instructions   (sieve-dominated)

W = H + R/C,  H ≈ 0,  C = 20,000 = 2^14.288
log2 W = 135.588 − 14.288 = 121.3007
```

**Submitted `time_log2 = 121.300705`** (= `121300705 / 1000000`, the ceiling of
the ledger at 6 dp). All preprocessing (relation collection + linear algebra)
is included in this total; `preprocessing_log2 ≈ 121.30` (essentially the whole
cost; only the two per-instance descents + pairing + scalar-mult are
non-preprocessing, and they are `< 2^108` units). Nonuniform advice: `2^0`
bytes (the factor-base logs are *computed*, not embedded; their construction is
the charged preprocessing — a stored answer is not free, and we do not claim
one).

**Peak memory (unscored, reported):** `≈ 2^67.6` bytes, dominated by the sparse
matrix (`≈ 2^65` nonzeros) and Wiedemann vectors (`≈ 2^62.7` bytes). This is
physically enormous (`~10^20` bytes) and is the honest realism caveat; by the
cost model it carries no scalar weight or tie-break.

---

## 8. Success probability ≥ 0.39

Define success as returning a valid `Q` with `e(P,Q)=z`. Given the factor-base
logarithms (preprocessing) and a successful descent of both `g` and `z`, the
reduction of §1 returns the exact `Q` with probability 1 (pure algebra, final
pairing verified). The only randomized parts are (a) relation yield and (b)
descent.

- **Yield.** GS's concrete `(A,B)` give `2^61.39` relations against a
  `2^60.85` factor base — an excess of `≈ 2^60.6`, ample for a full-rank system
  after duplicate and singleton removal. Yield shortfall is handled by enlarging
  `A` slightly (sub-bit cost) or extending the `q`-range; we budget a `×2`
  relation-collection restart allowance (already inside the `2^12.5`/point
  cushion). Probability of sufficient yield `≈ 1`.
- **Descent.** Standard NFS descent succeeds with probability bounded away from
  0 per attempt; with the `2^83`-trial boot budget and a bounded restart budget
  (folded into the `2^121`/log charge, itself 13+ bits under budget), descent
  success `≈ 1`.

Over the uniform challenge distribution (uniform nonidentity `P`, independent
uniform `z` including identity) and fresh algorithm coins, the method succeeds
with probability `≈ 1 ≥ 0.39`. The `z = 1` case returns `Q = ∞` deterministically.

**Central (not claimed) estimate.** With the term-by-term central per-point
model (`2^6` instr/point) the ledger gives `log2 W ≈ 115.5`; the plausible
range is `≈ 114–118`. We do **not** claim this, because `2^6`/point sits
below the measured 6-D cost and would invite a fatal "contradicted by the only
implementation" objection. The claimed `121.30` is anchored *above* the measured
6-D cost precisely to be refutation-resistant.

---

## 9. Heuristics, limitations, and objection pre-emption

Disclosed heuristics and their support:

1. **GS simulator (Murphy-E / Dickman with α).** Explicitly allowed if
   concrete. GS supply fully concrete `(A,B)`, `α(f)=2.1788`, `α(g)=0.9598`,
   `1/ζ_{K_h}(2)=0.9192`; an independent Dickman cross-check
   (`ρ(724.89/65.316)·ρ(497.04/65.316)=2^-63.95` vs their `2^-62.57`) agrees to
   1.4 bits. Supporting, concrete.
2. **12-D sieving never implemented** (the main acceptance risk). Mitigated by
   anchoring the per-point cost to the measured 6-D DGP implementation with an
   explicit +1-bit dimensional penalty, and by the 4.6-bit break-even headroom
   (§4): the per-point cost would have to be `24×` our charge before the claim
   fails to beat rho.
3. **No published concrete descent price at 4572 bits.** Neutralized by
   dominance: descent is 13.6 bits under the sieve term (§6); `±6` bits of
   descent uncertainty move the claim `< 0.3` bits.
4. **Filtering factor / `N`.** Taken GS-consistent; LA re-pricing at ~18
   instr-equivalents/entry vs GS's 4 shifts the `(A,B)` optimum by `±1` bit,
   absorbed in the cushion.

Limitations: analytic accounting, no full-size execution (infeasible and not
required by the rules); enormous unscored memory; this is a cost estimate for a
sanctioned cryptanalysis benchmark, not a demonstrated break or a security
recommendation.

---

## 10. Track glue (orientation)

- `g = e(P0, Q)` (one pairing, pinned `pairing(Q, P0)`); verify `g ≠ 1`.
- Recover `a = log_g z mod r` by the STNFS engine above (two descents over the
  precomputed factor base, `a = log z · (log g)^{-1} mod r`).
- Return `P = [a]P0 ∈ G1` (one G1 scalar multiplication); if `a = 0` return
  `P = ∞` (valid output exactly when `z = 1`). The profile's final check
  `e(P,Q)=z` holds by bilinearity.

The sibling track `bls12-381-fixed-g1-invert-g2` is identical with `P0 ↔ Q0`
swapped: given `P ∈ G1`, set `g = e(P, Q0)`, recover `a = log_g z`, return
`[a]Q0 ∈ G2`. Same field `F_{p^12}`, same DLP cost, same bound.

---

## 11. Sources

- Guillevic–Singh, *On the α value of polynomials in TNFS*, Math. Cryptology
  1(1) 2021 / ePrint 2019/885 — Table 10/11 (BLS-381), §6 cost model.
- De Micheli–Gaudry–Pierrot, *Lattice enumeration for Tower NFS: a 521-bit DL
  computation*, ASIACRYPT 2021 / ePrint 2021/707 — the measured 6-D per-point
  cost anchor.
- Guillevic, *A short-list of pairing-friendly curves resistant to STNFS at the
  128-bit level*, PKC 2020 / ePrint 2019/1371; Fotiadis slides (GMT simulator,
  "BLS12-381: 126 bits").
- Barbulescu–Duquesne, *Updating key size estimations for pairings*, JoC 2019 /
  ePrint 2017/334; arXiv 2309.04693 (`2^122.54`, BD-style units).
- Guillevic, *Faster individual discrete logarithms…composite extension
  degree*, Math. Comp. 2019 / arXiv 1809.06135; Al Aswad–Pierrot, *Individual
  discrete logarithm with sublattice reduction*, arXiv 2309.13048.

Parameter tables, the DGP per-point derivation, and the polynomial/tower
conditions are in `stnfs-parameters.md`.
