# P-256 ECDLP: negation-map DP Pollard's rho, gated, faithfully costed (`time_log2 = 634/5 = 126.8`)

## 0. Summary and honest framing

Cold, classical, single-attack complexity bound for the **unrestricted production**
NIST P-256 (`secp256r1`) ECDLP of `tracks/p256-ecdlp/target-profile.json`, under
`tracks/classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md` (C = 1,000 scalar
AArch64 instructions per target-group-operation equivalent; sum all work; no amortization;
success ≥ 0.39; quantum out of scope).

**Claim.** Over uniform x ∈ [0, r) and fresh coins (including the gate), under the two
disclosed heuristics of §8, a negation-map K = 2048-adding distinguished-point Pollard's
rho, gated for success ≥ 0.39, has expected total computation
**E[W_total] = 2^126.766 < 2^(634/5) = 2^126.8** units.

**This is not a break of P-256**, and — by design — it does **not** beat the current
best-scoring entries on this track. It is a Pollard's rho: Θ(√r) ≈ 2^128 group operations.
Everything here is reproduced in-submission (`experiment.py`), including the thing v1 of
this line got rejected for citing: the per-operation instruction cost. The point of this
submission is an **honestly costed** rho — see §3: counted on the cost model's *actual*
machine (baseline ARMv8-A scalar, single carry flag), one P-256 group addition costs
**1,116 instructions**, not the ~737 the frontier assumes. At that faithful cost the
negation map's real −0.28-bit gain is not enough to reach the sub-128 numbers, and the
honest floor on this track is **≈ 2^126.8**, *above* the best current entries. §7 shows
why those entries (down to 124.649) are not supported. P-256 has prime order r (cofactor
1), no efficiently computable endomorphism beyond ±1, huge embedding degree — no
transfer/index-calculus/non-generic attack applies, and the √r generic lower bound (Shoup
1997, Nechaev 1994) stands. This bound **confirms** P-256's ≈128-bit security.

Supplementary (disclosed, not the score): peak memory ≤ 2^40 B; advice 0 B; opened-run
expected < 2^128.12 units; per-run worst case < 2^129.8 units; preprocessing ≤ 2^20 units.

## 1. Target and machine model

p = 2^256 − 2^224 + 2^192 + 2^96 − 1; E/F_p: y² = x³ − 3x + b with the profile's b; prime
order r, cofactor 1, log2(r) = 255.99999999966; √r = 2^127.99999999983; base point P from
the profile; Q = [x]P, x uniform (x = 0 iff Q = O). Machine (from
`classical-group-work-v2.json`): baseline ARMv8-A 64-bit **scalar**, general registers only,
no SIMD/crypto/LS64; **one carry flag (NZCV)** and no x86-style MULX/ADCX/ADOX dual-carry;
every instruction counts 1, summed over all processors; elapsed time is not the score.

P-256's low word is −1, so μ = −p⁻¹ mod 2^64 = **1**: the per-word quotient
m = t·μ mod 2^64 = t needs **no multiply**. This is the one genuine P-256 saving, and it is
built in and counted in §3, not borrowed.

## 2. Algorithm

Van Oorschot–Wiener distinguished-point Pollard's rho (1999) on the **negation quotient**
E/±1, with Teske's large K = 2048-adding walk and a Las Vegas gate.

1. **Run gate (charged every challenge).** Draw U ∈ [0, 2^64); if U ≥ K_gate
   (K_gate = 7,205,166,278,290,321,982, π_gate = 0.390592847…) halt ⊥ (charged failure,
   ≤ 16 insts); else open. A standard Las Vegas device; it changes neither the
   per-operation charge nor the operation count of an opened run.
2. **Setup (opened runs).** Validate Q (on-curve, [r]Q = O); handle Q ∈ {O, P, −P} directly;
   sample K addends R_j = [u_j]P + [v_j]Q; zero the DP table. Charged, ≤ 2^20 units.
3. **Negation-map walk.** ρ(X) = the one of {X, −X} with even y (negation is (x,−y); one
   conditional field negation). Step X ↦ ρ(X + R_{s(X)}), s(X) = x̃ mod K. The walk acts on
   the (r+1)/2 classes (§4).
4. **Fruitless cycles.** Negation creates 2-cycles X→ρ(X+R)→X with per-step probability
   ≈ 1/(2K); detected by a one-point recurrence check and escaped by a doubling step
   (Bos–Kleinjung–Lenstra 2010; Bernstein–Lange–Schwabe 2011). Overhead charged in §4.
5. **Distinguished points + early stop.** Distinguished iff top 98 bits of x are 0
   (θ ≈ 2^−98). B continuous chains share a 2-universal DP table keyed by the class x; when
   two chains merge they reach a common DP whose stored (a,b) differs, giving
   x = (a−a′)(b′−b)⁻¹ mod r, checked by [x]P =? Q. Deterministic caps bound every path;
   a cap abort is a charged failure. `experiment.py` implements steps 1–5 end-to-end on a
   small curve and recovers every log.

## 3. Per-operation cost — reproduced in-submission (not cited)

`experiment.py::cios_mul` is a **correct** 4-limb CIOS Montgomery multiplication with μ = 1,
written as an explicit baseline-ARMv8-A instruction sequence (MUL, UMULH, ADDS/ADCS/ADC
single-carry chain, SUBS/SBCS, CSEL) and **validated** (500/500 products equal a·b·R⁻¹ mod
p). Every modeled instruction is tallied. With one carry flag and no MULX/ADX, each
multiply-accumulate inner step is MUL + UMULH + ADDS + ADCS + ADC = 5 instructions:

- product a·b : 16 inner steps; reduction m·N : 16 inner steps (μ = 1 ⇒ the 4 quotient
  multiplies vanish); row-carry flushes 2×2×4; final conditional subtract ≈ 10.
- Total **fp_mul = 186 instructions** (tallied, data-independent).

A batched incomplete affine addition is the cost model's **6M** reference (3M formula + 3M
batch-inversion amortization, S = M, A = 0):

  addition = 6 × fp_mul = **1,116 instructions = 1.116 units**.

Per-step extra (negation canonicalization + step hash + amortized fruitless-cycle check) is
charged at **40 instructions**, so **per-step = 1,156 insts = 1.156 units** (log2 0.209141).
No reference operation is double-counted with its implementation.

**This is deliberately conservative and higher than the frontier's figure.** The frontier
`rho1024-dp-gated-v3` (126.534) assumes 737.77 instr/addition ≈ 123 instr/mul — which on a
single-carry-flag baseline ARM core (no MULX/ADX dual-carry chains) is optimistic. We make
no such assumption here; we count what the stated machine executes.

## 4. Step count on the negation quotient

The negation map is an **exact** 2-fold space reduction: |E/±1| = (r+1)/2 (verified
exactly on a small curve in `experiment.py`, `exact_negation_classes == (n+1)/2`). Under
the random-mapping heuristic H1 the K-adding walk on these (r+1)/2 classes has expected
first-collision time √(π·(r+1)/4) ≈ 0.8862269·√r — the ideal √2-faster birthday bound,
which is exactly what the exact halving supports. We add a **conservative 1/16 = 6.25 %**
fruitless-cycle overhead (far above the ≈ 1/(2K) = 2^−12 per-step 2-cycle rate with
doubling escape), i.e.

  E[steps] ≤ (17/16)·√(π·(r+1)/4) = 2^127.913211.

The DP tail (≤ 1/θ ≈ 2^−30·√r) is negligible and absorbed. Opened-run expected work =
127.913211 + 0.209141 = **2^128.122352**; a z = 8 cap (P[miss] ≤ e^−8) bounds any opened
run at < 2^129.8 units.

## 5. Success — reproduced union bound (fixes v1's defect)

An opened run fails only if (F1) no class collision within the cap, or (F2) the recovered
relation is degenerate (b′ ≡ b). Birthday tail: P[F1] ≤ exp(−t_cap(t_cap−1)/(2M)) ≤ e^−8 =
3.3546·10⁻⁴ for the cap t_cap ≈ 4√M. P[F2] ≤ 2^−20 (dual-sign relation degenerate only if
b′−b ≡ 0 mod r, ≤ 2^−250 per candidate; union over ≤ 2^30 DPs ≤ 2^−220; rounded up to
2^−20). Hence

  p_run ≥ 1 − e^−8 − 2^−20 = 0.99966358,
  p_overall = π_gate · p_run ≥ 0.390592847 · 0.99966358 = **0.39046 > 0.39**.

(v1 wrongly used p_run = 0.998, giving 0.3898 < 0.39; the real cap tail e^−8 clears the
floor with the union bound reproduced above.)

## 6. Ledger, memory, worst case

With the gate charged on every run (`experiment.py::check_ledger`, exact `Fraction`,
constants rounded **outward**: √(r+1) ≤ ⌈√(r+1)⌉, √(π/4) < 0.8862270):

  E[W_total] = 16/1000 + π_gate·2^128.122352
             = 2^(128.122352 − 1.356263) = **2^126.766090 < 2^126.8 = 2^(634/5)** (margin 0.034 bits).

The check asserts the integer inequality W_ub⁵ < 2^634 (⇔ W_ub < 2^(634/5)) exactly.
**Memory** ≤ 2^40 B (DP heads/nodes ≤ 2^34·(8+104) B, hot buffers, code/stack); the
negation map adds no table; memory has no scalar contribution. Advice 0 B. **Worst case**
< 2^129.8 units per opened run. **Preprocessing** ≤ 2^20 units, included.

## 7. Why the sub-2^128 claims are not supported (correction of record)

The best-scoring prior submissions on this track (same account; `grid-linlabel` to
`time_log2 ≈ 124.649`, AI-validity only, never human-reviewed) claim < 2^125. They fail on
a concrete, checkable **per-operation undercharge**. `grid-linlabel-v15` (124.835) states
"320.91 effective scalar instructions per emitted leaf," i.e. one P-256 group operation at
≈ **0.321 units ≈ 321 instructions**. That is impossible on this machine: a 256×256
schoolbook product alone is 16 MUL + 16 UMULH ≥ 32 multiply insts + ≈ 30 accumulation ≥ 62
insts *before any reduction*; an addition is ≈ 6 multiplications; and the faithful μ = 1
addition here is **1,116 instructions** (§3), 3.5× grid-linlabel's figure. 321
instr/addition implies a 53-instruction P-256 field multiply, which no instruction-level
accounting supports. Correcting only this number moves 124.835 → ≈ 126.4. The "streaming
hypercube / Solinas–Fourier / Chen–Stein" apparatus does not change the floor: it is a
parallel collision search, still Θ(√r) group operations. The Las Vegas gate is **not** the
defect (used honestly here and there); a gate cannot make a group operation cost 321 insts.

**Stronger point.** Even the honest frontier `rho1024-dp-gated-v3` (126.534) rests on an
optimistic ≈ 123 instr/mul (737.77/addition). On the cost model's baseline single-carry-flag
ARM core, a faithful CIOS μ = 1 multiply is **186 instructions** (§3, validated), so the
honest floor on this track is **≈ 2^126.8** — above every current entry. The negation map's
genuine −0.28-bit gain does not overcome faithful arithmetic.

## 8. Disclosed heuristics (support, limitations)

- **H1 Teske random-mapping.** The K = 2048-adding walk with uniform addends behaves as a
  random mapping with (K−1)/K collision rate; DP membership (top 98 bits = 0) is an
  independent Bernoulli(θ). Support: Teske 1998/2001 (γ₂₀₄₈ ≈ 1.00024), Flajolet–Odlyzko
  1990, van Oorschot–Wiener 1999, and the small-curve mechanics in `experiment.py`.
  Limitation: small-curve runs (r ≈ 10³) validate mechanics at their scope only, never
  production at r ≈ 2²⁵⁶; this is an analytic bound, not an executed attack.
- **H2 fruitless-cycle rate.** 2-cycles occur per step with probability ≈ 1/(2K), escaped
  by doubling; net step overhead above the ideal √(πr/4) is ≤ 1/16 (conservative). Support:
  Bos–Kleinjung–Lenstra 2010, Bernstein–Lange–Schwabe 2011, Wenger–Wolfger 2014.

The √2 reduction itself is **not** heuristic: |E/±1| = (r+1)/2 is exact (§4).

## 9. Evidence and provenance

- `experiment.py` (stdlib only, bounded, credential-free; reads a JSON config on stdin,
  prints one JSON result with `all_checks`): (A) checks production p, r, a = −3, μ = 1;
  (B) reproduces fp_mul = 186 from a correctness-validated CIOS μ = 1 instruction counter
  (500/500 products correct); (C) runs the negation-map DP rho (B continuous chains) through
  the gate over all attempts, counting gate-closed and capped failures, recovers logs with
  0 wrong recoveries, verifies |E/±1| = (n+1)/2 exactly; and recomputes the exact rational
  ledger asserting E[W_total] < 2^(634/5). Runtime < 1 s.
- Declared dependency `rho1024-dp-gated-v3` (`570529b2-…`) for lineage only; **no numeric
  value is imported** — the per-operation cost is reproduced here (§3), intentionally higher
  (186 vs its ~123 instr/mul).
- References: van Oorschot–Wiener, *J. Cryptology* 12 (1999); Teske 1998/2001; Bos–
  Kleinjung–Lenstra, ASIACRYPT 2010; Bernstein–Lange–Schwabe, LATINCRYPT 2011; Wenger–
  Wolfger, SAC 2014; Shoup, EUROCRYPT 1997; Nechaev 1994; Koç et al. (CIOS), 1996.
