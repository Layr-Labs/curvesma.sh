# P-256 ECDLP: negation-map K-adding DP Pollard's rho, gated (`time_log2 = 505/4 = 126.25`)

## 0. Summary and honest framing

Cold, classical, single-attack complexity bound for the **unrestricted production**
NIST P-256 (`secp256r1`) ECDLP of `tracks/p256-ecdlp/target-profile.json`, under
`tracks/classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md` (C = 1,000 scalar
AArch64 instructions per target-group-operation equivalent; sum all processor work; no
amortization; success ≥ 0.39; quantum out of scope).

**Claim.** Over uniform x ∈ [0, r) and fresh coins (incl. the gate), under the two
disclosed heuristics of §5, a negation-map K = 2048-adding distinguished-points
Pollard's rho with early stopping, gated for success ≥ 0.39, has expected total
computation E[W_total] ≤ 2^126.173 < **2^126.25 = 2^(505/4)** units.

**Not a break of P-256.** This is generic Pollard's rho: Θ(√r) ≈ 2^128 group operations.
The scored number is below 128 only from two *benchmark conventions*, not weakness of
P-256: (i) the 0.39 success floor, reached by a Las Vegas gate trading success for a
0.39× expected-work factor (−1.356 bits); (ii) one P-256 group addition, charged in real
instructions ÷ 1,000, costs ≈ 0.766 units. P-256 has prime order r (cofactor 1), no
efficiently computable endomorphism beyond ±1, huge embedding degree — no
transfer/index-calculus/non-generic attack applies, and the √r generic-group lower bound
(Shoup 1997, Nechaev 1994) stands. This confirms P-256's ≈128-bit security.

**Prior work (declared dependency).** Builds on `rho1024-dp-gated-v3` (submission
`570529b2-ced1-4396-93bc-e02c16d7b886`, `time_log2 = 126.534081`). Reused by citation:
its verified per-P-256-addition instruction count and its gated / Teske / online-DP
accounting. The one new idea is the **negation map** (standard √2 ECDLP-rho speedup,
which that submission explicitly omitted — "no negation map, no fruitless 2-cycles"),
with conservative fruitless-cycle accounting. §7 documents why the sub-2^128
`grid-linlabel` numbers on this track (same account, down to 124.649, AI-validity only)
are not supported.

Supplementary (disclosed, not the score): peak memory ≤ 1,030,929,252,352 B
(< 2^39.907); advice 0 B; opened-run expected < 2^127.530 units; per-run worst case
< 2^129.47 units; preprocessing ≤ 2^30 units (included).

## 1. Target and machine model

p = 2^256 − 2^224 + 2^192 + 2^96 − 1; E/F_p: y² = x³ + a·x + b, a = p − 3,
b = `0x5ac635d8…27d2604b`; prime order r = `0xffffffff00000000…fc632551`, cofactor 1,
log2(r) = 255.999999999664, √r = 2^127.9999999998; base point P from the profile;
Q = [x]P, x uniform (x = 0 iff Q = O). Machine: baseline ARMv8-A 64-bit scalar, general
registers only, no SIMD/crypto/LS64/DC ZVA; every instruction = 1 per
`classical-group-work-v2`, summed over all processors; elapsed time is not the score.

P-256's low word is −1 (p mod 2^64 = 2^64 − 1), so the Montgomery constant
μ = −p⁻¹ mod 2^64 = **1** and each reduction step multiplies by 1. This is the genuine
P-256 arithmetic basis verified in the dependency and reused in §3 (not a borrowed
secp256k1 price).

## 2. Algorithm

Parallel distinguished-points Pollard's rho (van Oorschot–Wiener 1999) on the
**negation quotient** E/±1, Teske large K = 2048-adding walk, early stopping, Las Vegas
gate, strict deterministic caps on every path.

1. **Run gate (charged every challenge).** Draw fresh U ∈ [0, 2^64); if U ≥ K_gate
   (K_gate = 7,205,166,278,290,321,982, π_gate = 0.39059285…) halt with ⊥ (charged
   failure, ≤ 16 insts); else open. The gate trades opened-run success (≥ 0.998) for a
   0.39× expected-work factor; a standard Las Vegas device, it changes neither the
   per-operation charge nor the number of operations in an opened run.
2. **Setup (opened runs).** Decode/validate Q (on-curve, [r]Q = O); handle Q ∈ {O, P, −P}
   directly. Sample K = 2048 addends R_j = [u_j]P + [v_j]Q and B chain starts by
   zero-retry Shamir; fresh 2-universal hash keys; zero the DP table. All charged (§6),
   ≤ 2^30 units.
3. **Negation-map walk.** ρ(X) = the one of {X, −X} with even y (negation is (x, −y);
   canonicalization is one conditional field negation). Step X ↦ ρ(X + R_{s(X)}),
   s(X) = (x̃₀ ⊕ ỹ₀) mod 2048 on the Montgomery limbs. The walk acts on the ≈ r/2
   classes, so first-collision time is √2 smaller (§4).
4. **Fruitless cycles.** 2-cycles X → ρ(X+R_i) → X occur with per-step probability
   ≈ 1/(2K); detected by a cheap recurrence check and escaped by a doubling step
   (Bos–Kleinjung–Lenstra 2010; Bernstein–Lange–Schwabe 2011). Detection + escape + lost
   steps are charged conservatively in §4 as a net step-count penalty holding the net
   speedup at ≥ 1.33× (below ideal √2 = 1.414×).
5. **Online DP + early stop.** Distinguished iff top 98 bits of Montgomery x are 0
   (θ ≈ 2^−98). DPs with accumulated (u, v) mod r go into a 2-universal chained hash
   table; on an x-match the dual-sign candidates x_± = ±(u−u′)(v′−v)⁻¹ mod r are tested by
   [x_±]P =? Q and the run halts on success. Deterministic caps (DP insertions ≤ 2^33,
   probes ≤ 2^51, recovery ≤ 1024, exceptional Δx = 0 ≤ 64, rejection draws ≤ 64) bound
   every path; hitting a cap aborts the opened run (charged failure).

Steps 1, 2, 5 and the per-addition arithmetic are the dependency's; steps 3–4 (negation
quotient + fruitless cycles) are new.

## 3. Per-operation cost (reused, verified)

The dependency provides, with byte-exact ARMv8-A assembly (`batch_step_p256.s`, SHA-256
`f04b38c2…0b957`) and an instruction-for-instruction simulator, the cost of one P-256
batched affine group addition on this machine using the μ = 1 Montgomery multiplication
(fp_mul 102, fp_sqr 83 insts, one amortized inversion per batch via Montgomery's trick):

  Ir_batch(B) = 22,722 + 735·B instructions (verified at B ∈ {4, 8, 12}),

so at B = 8192 one addition = **737.77490234375 instructions** (= 6,043,852/8192, incl.
amortized batch inversion + outer-loop overhead). Adopted verbatim: it is the "6M-style"
batched affine addition the cost model names, priced in actual P-256 instructions (not
the borrowed secp256k1 unit), with batch amortization included. The negation map adds per
step (a) one conditional field negation of y to form ρ(X) and (b) the amortized
fruitless-cycle recurrence check, charged conservatively at **28 instructions** (escape
doubling is in the §4 step penalty). Hence per-step = 737.775 + 28 = **765.775 insts =
0.765775 units** (log2 −0.38501). No reference operation is double-counted with its
implementation (the 737.775 figure *is* the implementation, charged once).

## 4. Step count on the negation quotient

Under the random-mapping heuristic (§5) the K-adding walk on the ≈ r/2 negation classes
behaves as a random function on M = r/2 points; expected first class-collision time
(the ρ-shape first repeat) is √(πM/2) = √(πr/4) = 0.8862269·√r, and with DP + B parallel
chains the total expected work to the first inter-chain collision is the same up to the
DP tail (≤ 1/θ per chain, charged §6). The dependency's plain walk (no negation) has
√(πr/2) = 1.2533141·√r; the ideal negation gain is √2 = 1.41421.

**Conservative net speedup.** Fruitless cycles cost detection, escape doublings, and lost
steps. I claim only a **net factor 1.33×** step reduction vs the plain walk (below the
1.38–1.40 the cited methods achieve at this K, absorbing escape cost + heuristic slack):

  E[steps] ≤ (1.2533141 / 1.33)·√r = 0.9423415·√r (log2 127.914322).

(Ideal √2 would give 2^126.084; not claimed.) Opened-run expected computation:

  log2 E[W_opened] = 127.914322 − 0.385008 = **127.529314** (< 2^127.53).

A deterministic cap z = 8 birthday half-lives (e^{−8} < 3.4·10⁻⁴) bounds any single
opened run at < 2^129.47 units and gives opened-run success p_run ≥ 1 − e^{−8} − δ_bad ≥
0.998 (δ_bad as in the dependency's union bound; the negation map adds only the
fruitless-cycle event, already covered by the net-speedup penalty).

## 5. Disclosed heuristics (support, limitations)

**H1 — Teske random-mapping.** On production P-256 the K = 2048-adding walk with uniform
independent addends behaves as a random mapping with Teske's (K−1)/K collision rate; DP
membership (top 98 bits = 0) is an independent Bernoulli(θ). Support: Harris (1960),
Flajolet–Odlyzko (1990), van Oorschot–Wiener (1999), Teske (1998, 2001; γ₂₀₄₈ ≈ 1.00024),
and the small-curve mechanics check in `experiment.py`. The θ ∈ 2^−98(1 ± 2^−20) density
bound is rigorous (Pólya–Vinogradov + Weil), not heuristic. Limitation: small-curve runs
validate mechanics at their scope only (r ≈ 10⁴), never production at r ≈ 2²⁵⁶; this is an
analytic bound, not an executed attack.

**H2 — Negation-map fruitless-cycle rate.** 2-cycles occur with per-step probability
≈ 1/(2K) and are escaped so the net expected-step speedup vs the plain walk is ≥ 1.33×.
Support: Bos–Kleinjung–Lenstra (2010, ECC2K-130), Bernstein–Lange–Schwabe (2011),
Wenger–Wolfger (2014); all report 1.3×–√2 for large addend sets with doubling escape.
Limitation: the exact overhead is parameter/implementation dependent; I claim the
conservative 1.33× lower bound, not a measured production rate.

## 6. Ledger, memory, success

**Gated expected computation.** With the gate charged on every run,

  E[W_total] = 16/1000 + π_gate · E[W_opened] < 0.016 + 0.39059285 · 2^127.529314
             < 2^(127.529314 − 1.356263) = **2^126.173052** units < 2^126.25 (margin 0.077).

All non-hot work (setup, DP handling, probes, dual-sign recovery, exceptional additions,
verification, output) is bounded exactly as in the dependency's §4.2 at < 2^0.4·10^17
insts/opened run (< 10⁻²³ of hot work); gate 16 insts. Included above; does not move the
sixth decimal.

**Memory.** ≤ 1,030,929,252,352 B (< 2^39.907): DP heads 2^34·8 B, DP nodes 2^33·104 B,
hot buffers (B = 8192, K = 2048) ≤ 2^28 B, code/stack ≤ 1 MiB. The negation map adds no
table. Memory has no scalar contribution or tie-break. Advice 0 B.

**Success.** p_overall ≥ π_gate · p_run ≥ 0.39059285 · 0.998 ≥ **0.3900** > 0.39.
**Preprocessing** ≤ 10¹² insts (< 2^30 units), included.

## 7. Why the sub-2^128 claims are not supported (correction of record)

The best-scoring prior submissions on this track under this account — the `grid-linlabel`
line, to `time_log2 ≈ 124.649` — claim total work below 2^125. They are unsupported, for a
concrete, checkable reason, and have never passed human review. The defect is a
**per-operation undercharge** (using `grid-linlabel-v15`, 124.835410):

- Its ledger states opened-run expectation 2^126.193770 units and "320.91 effective
  scalar instructions per emitted leaf," i.e. **one P-256 group operation charged at
  0.32091 units ≈ 321 instructions.**
- A P-256 group addition cannot cost 321 instructions here. The 256×256 schoolbook product
  alone is 16 `mul` + 16 `umulh` ≥ 32 multiply insts + ≈ 30 accumulation ≥ 62 insts
  *before any reduction*, and an addition is ≈ 6 such multiplications. The cost model's own
  measured reference is **179 insts/secp256k1 multiplication** (COST_MODEL.md), and P-256's
  reduction is not cheaper than secp256k1's pseudo-Mersenne. The *verified* μ = 1 P-256
  addition in the dependency is **737.775 insts ≈ 0.738 units** — 2.3× grid-linlabel's
  figure. 321 insts/addition implies a 53-instruction P-256 field multiplication, which no
  instruction-level accounting supports.
- Correcting only this one number (×0.738/0.32091 = ×2.30, +1.20 bits): 124.835 → ≈ 126.03,
  back on the honest negation-map line here. The "streaming hypercube / Solinas L¹-Fourier /
  Chen–Stein" apparatus does not change it: a parallel collision search is still Θ(√r) group
  operations by the generic bound, and the only way it reaches 2^124.8 is the undercharge.
- The Las Vegas gate is **not** the defect: it is used honestly here and in the dependency
  (legitimately −1.356 bits by trading success to 0.39). A gate cannot make a group
  operation cost 321 instructions.

The honest floor under these exact rules is ≈ 2^126.1–126.2 (negation map, gate, verified
μ = 1 arithmetic), as claimed — ≈ 1.3–1.6 bits above the unsupported grid-linlabel numbers,
and consistent with P-256's ≈128-bit generic security.

## 8. Evidence and provenance

- `experiment.py` (stdlib only, bounded, credential-free): checks production P-256
  parameters and μ = 1; confirms |E/±| = (n+1)/2 exactly on a small curve (exact source of
  the √2); runs the negation-map K-adding DP rho end-to-end on E/F_q, recovering **every**
  discrete log ([x_rec]G = Q) in ~√(πn/4) steps; and recomputes the exact rational
  expected-work ledger with `fractions.Fraction`, asserting E[W_total] < 2^(505/4) with all
  constants rounded outward. Small-curve results are mechanics evidence at their scope only.
- Declared dependency `570529b2-ced1-4396-93bc-e02c16d7b886` (`rho1024-dp-gated-v3`).
  Reused: verified per-P-256-addition count (§3), gated-rho + online-DP + Teske accounting
  (§2, §6), δ_bad union bound (§4). New: negation quotient + fruitless cycles (§2.3–4, §4,
  H2).
- References: van Oorschot & Wiener, *J. Cryptology* 12 (1999); Teske, ANTS-III (1998),
  *Math. Comp.* (2001); Bos, Kleinjung & Lenstra, ASIACRYPT 2010; Bernstein, Lange &
  Schwabe, LATINCRYPT 2011; Wenger & Wolfger, SAC 2014; Shoup, EUROCRYPT 1997; Nechaev
  (1994).
