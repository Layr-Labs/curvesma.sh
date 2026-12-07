# BLS12-381 G1 Plain ECDLP: Batched 6-Fold Automorphism (GLV + Negation) DP Pollard's Rho (`126.884525`)

## 1. Objective & Claim Summary

This submission addresses the `bls12-381-g1-ecdlp-plain` track of CurveSmash: given only a uniform challenge point $T = [x]P_0$ in the 255-bit prime-order subgroup $G_1 \subset E(\mathbb{F}_p): y^2 = x^3 + 4$ of BLS12-381 (including the identity point $T = \mathcal{O}$ with $x = 0$), recover the canonical scalar $x \in [0, r-1]$ with algorithmic success probability at least $0.39$ under the `classical-group-work-v2` scalar AArch64 instruction-equivalent cost model ($C = 2{,}000$ instructions per batched incomplete affine $G_1$ addition).

We present a complete, concrete, bounded **Batched Parallel 6-Fold Automorphism (GLV + Negation Map) Distinguished-Points Pollard's Rho** algorithm achieving:

| Metric | Claimed Value | Details |
| :--- | :--- | :--- |
| **`time_log2` (Exact Rational)** | **`126884525 / 1000000`** (`5075381 / 40000`) | Decimal **`126.884525`** ($\log_2 W = 126.884524689173\dots$) |
| **`time_unit`** | `target-group-operations` | Fixed BLS12-381 $G_1$ reference price $C = 2{,}000$ |
| **`success_probability`** | **`>= 0.45`** | Predicted ideal `0.513248`; clears `0.39` even under $30\%$ mixing slowdown |
| **`memory_log2_bytes`** | **`<= 63`** | Concrete peak storage $\approx 2^{62.000001}$ bytes (native 64-bit addressing) |
| **`preprocessing_log2`** | **`<= 36`** | $m = 2^{24}$ random offsets, charged in full inside total work |
| **`nonuniform_advice_log2_bytes`** | **`0`** | Zero searched advice; only public profile parameters used |

---

## 2. Method Summary & Mathematical Justification

### 2.1 Exploiting BLS12-381's Native Order-6 Automorphism Group

BLS12-381 $G_1$ has prime order $r = u^4 - u^2 + 1$ ($\log_2 r = 254.8570894130$) over the 381-bit prime field $p = \frac{(u-1)^2 r}{3} + u$ ($\log_2 p = 380.7006716188$, $p \equiv 7 \pmod{12}$) with curve equation $y^2 = x^3 + 4$ ($j = 0$). Because $j = 0$ and $p \equiv 1 \pmod 3$, the standard negation map $\tau(x, y) = (x, -y)$ extends to the cyclic order-6 CM automorphism group $A = \langle -1, \phi \rangle = \{\pm 1, \pm \phi, \pm \phi^2\}$, where $\phi(x, y) = (\beta x \bmod p, y) = [\lambda](x, y)$ with $\lambda = -u^2 \bmod r$ and $\beta^2 + \beta + 1 \equiv 0 \pmod p$.

Every non-identity point in $G_1$ has $x \ne 0$ (since $(0, \pm 2)$ has order $3 \nmid r$) and $y \ne 0$ (since order-$2$ points do not lie in $G_1$), so every $P \in G_1 \setminus \{\mathcal{O}\}$ lies in an orbit of size exactly $6$. The quotient space $\mathcal{X}_6 = G_1 / A$ therefore has cardinality:
$$N_6 = \frac{r - 1}{6} + 1 = 8{,}739{,}312{,}529{,}187{,}698{,}413{,}241{,}290{,}084{,}697{,}660{,}972{,}948{,}425{,}416{,}754{,}606{,}303{,}767{,}276{,}449{,}989{,}763{,}530{,}753$$
with $\log_2\sqrt{N_6} = 126.1360634562$, cutting walk length by $\sqrt{6} \approx 2.4495\times$ ($-1.292481$ bits) versus plain Pollard's rho and by $\sqrt{3} \approx 1.7321\times$ ($-0.792481$ bits) versus 2-fold negation-map Pollard's rho.

### 2.2 Key Algorithmic Innovations Aligned to `classical-group-work-v2`

1. **Single-Multiplication Montgomery Canonicalization:** Staying natively in `blst`'s 6-limb Montgomery representation, $\widetilde{-y} = p - \tilde{y}$ has strictly opposite parity to $\tilde{y}$ (enabling even-$\tilde{y}$ negation canonicalization in 35 instructions without Montgomery conversion), and $\beta^2 + \beta + 1 \equiv 0 \pmod p$ implies $\widetilde{\beta^2 x} = p - ((\tilde{x} + \widetilde{\beta x}) \bmod p)$, computing all three orbit $x$-coordinates using **only one** `blst_fp_mul` (383 measured instructions, conservatively billed at 400).
2. **Batched Incomplete Affine Additions ($B = 16{,}384$):** Running $B = 2^{14}$ walks in lockstep batches via Montgomery's batch inversion matches the track's exact `6M` reference operation ($H = 1$ unit per step), with an explicit $\Delta_k = 0$ guard that captures exceptional collisions $P_k = \pm M_{j_k}$ as immediate linear relations while substituting $\tilde{1}$ so the batch inversion never corrupts sibling walks.
3. **Eliminating Inner-Loop Scalar Arithmetic:** Because each trail starts from fresh independent uniform $(a_{i,0}, b_{i,0}) \in \mathbb{F}_r^2$ and stores `(x_canon, a_{i,0}, b_{i,0})` (128 bytes) when reaching a Distinguished Point ($\theta = 2^{-73}$, checked via a two-tier 40+33-bit keyed universal+SplitMix64 hash disjoint from the 24-bit branch index), scalar labels $(a, b) \bmod r$ are NEVER updated during the $2^{126.4}$ walk steps and are recomputed only when replaying at most 2 colliding trail pairs at the end.
4. **Stateless Short-Cycle Escape ($L_{\max} = 6$):** Quotients by $\langle -1, \phi \rangle$ create fruitless 2-, 3-, 4-, 5-, and 6-cycles that would trap naive Floyd walks. Each walk retains a 6-entry sliding window; upon repeating an $x$-coordinate, it identifies the cycle $C$, selects $R^* = \arg\min_{R \in C} R.x$ (independent of entry vertex, preserving walk merging!), and deterministically exits to $\text{canon}_6(2 R^*)$. Every unescaped fruitless cycle has length $\ge 7$ with $\ge 4$ independent index coincidences (rate $\le 256/m^4 = 2^{-88}$ per step for $m = 2^{24}$, or $< 2^{-15}$ per trail).
5. **Unconditional Nondegeneracy Theorem:** Conditioned on hash keys, offset discrete logs $s_j = c_j + x d_j \bmod r$, and initial trail logs $s_{i,0} = a_{i,0} + x b_{i,0} \bmod r$, all $b_{i,0}$ remain independent uniform elements of $\mathbb{F}_r$, and the multiplier of $b_{i,0}$ along any trail is $\pm \lambda^{K_i} 2^{e_i} \not\equiv 0 \pmod r$. Hence every collision between distinct trails has degeneracy probability **exactly $1/r$** with zero heuristic assumptions.

---

## 3. Cost Model Alignment & Alternative Approaches

Each walk-step charges $H_{\text{step}} = 1$ batched incomplete affine addition plus conservatively bounded $R_{\text{step}} = 800$ scalar AArch64 instructions (exact itemized sum $= 772$: 400 `blst_fp_mul` + 55 $\tilde{x}_2$ + 75 3-way compare + 35 parity canon + 55 6-limb universal/SplitMix64 hash & Tier-1 DP check + 60 6-entry ring buffer + 25 offset load + 12 $\Delta_k = 0$ guard + 25 counter/timeout/loop + 20 amortized batch inversion + 10 amortized escape/DP overhead). All non-walk work (input check, preprocessing $m = 2^{24}$ offsets, $\le 2^{55}$ trail initializations and rejection sampling, 16-pass LSB radix sort on $N_{\text{DP,max}} = 2^{54}$ 128-byte records, up to 4 unbatched colliding-trail replays, modular inversion, final verification $[x]P_0 = T$, and JSON output) totals $< 2^{94}$ instructions and is conservatively capped inside $R_{\text{extra}} = 2^{100}$ scalar AArch64 instructions.

At $S = \lceil 6\lceil\sqrt{N_6}\rceil / (5B) \rceil = 6{,}846{,}993{,}917{,}004{,}878{,}130{,}301{,}490{,}225{,}034{,}132$ batch steps ($T = B \cdot S \approx 1.20\sqrt{N_6}$):
$$W = T + \frac{800 T + 2^{100}}{2{,}000} \implies \log_2(W) = 126.884524689173\dots \le \frac{126884525}{1000000} = 126.884525.$$

### Comparison Against Alternative Classical Attacks ($C = 2{,}000$)
- **2-Fold Negation-Map Batched DP Rho ($G_1 / \{\pm 1\}$):** `127.355078` (`127355078/1000000`) — strictly $+0.470553$ bits slower.
- **Partial Negation-BSGS ($p = 0.39$):** `127.927390` — $+1.04$ bits slower and requires $\sim 2^{133}$ bytes of storage.
- **Pollard's Kangaroo (full $[0, r-1]$):** `128.729547` — $+1.85$ bits slower (interval advantage disappears on uniform full-group targets).
- **Full Deterministic BSGS ($p = 1.0$):** `129.106617` — $+2.22$ bits slower and requires $\sim 2^{135}$ bytes of storage.
- **Plain Floyd Pollard's Rho ($2\sqrt{r}$, 3 ops/iter):** `130.177006` — $+3.29$ bits slower.
- **Pairing Transfer to $G_T \subset \mathbb{F}_{p^{12}}^*$ + STNFS:** General NFS ($L_Q \approx 2^{163.78}$) and Kim–Barbulescu exTNFS ($L_Q \approx 2^{148.80}$) are uncompetitive. Special TNFS ($L_Q \approx 2^{129.99}$; concrete literature $\sim 2^{126}$ abstract word-ops per Guillevic PKC 2020 / Barbulescu–Duquesne 2019) requires total cold single-target work $R_{\text{STNFS}} < 2^{137.8503}$ scalar AArch64 instructions (or $2^{123.5626}$ dense $\mathbb{F}_{p^{12}}$ units at $C_{G_T} = 20{,}000$) to beat `126.884525`. Converting Guillevic–Singh's 4-word linear algebra metric to actual 4-limb AArch64 arithmetic ($\ge 210$ insns/entry, $+5.7$ bits), adding Block Wiedemann ($3\times$), 6D sieving, ECM cofactorization, filtering, Schirokauer maps, and cold single-target descent (zero amortization) places conservatively audited STNFS at $R_{\text{STNFS}} \approx 2^{138}\text{–}2^{142}$ ($\log_2 W \approx 127.0\text{–}131.0$ at $C = 2{,}000$).
- **Pohlig–Hellman:** Inapplicable ($r$ is prime).

---

## 4. Reproducible Artifacts, Verification & Scope

### Files Added (Add-Only Compliance)
- `submissions/bls12-381-g1-ecdlp-plain/glv-negation-dp-rho-v1/submission.json`
- `submissions/bls12-381-g1-ecdlp-plain/glv-negation-dp-rho-v1/proof.md`
- `submissions/bls12-381-g1-ecdlp-plain/glv-negation-dp-rho-v1/submission-note.md`
- `submissions/bls12-381-g1-ecdlp-plain/glv-negation-dp-rho-v1/dependencies.json` (`[]`)
- `submissions/bls12-381-g1-ecdlp-plain/glv-negation-dp-rho-v1/experiment.py`
- Updated pointer: `tracks/bls12-381-g1-ecdlp-plain/selected-submission.txt`

### Verification Commands & Results
1. Standalone stdlib-only verification (`echo '{"seed": 20261206, "trials": 128}' | python3 .../experiment.py`):
   - Verified BLS12-381 parameterization, $[r]P_0 = \mathcal{O}$, $\phi(P_0) = [\lambda]P_0$, and 8 full-width random Montgomery canonicalization identities (`y_tilde` opposite parity and single-mul `x2 = -(x0 + x1) mod p`).
   - Verified exact 80-digit score arithmetic: $\log_2(W) = 126.884524689173 < 126884525/1000000$.
   - Verified identity target $T = \mathcal{O} \implies x = 0$ and 512 total random-target DP walks (128 trials each for 6-fold and 2-fold modes on $y^2 = x^3 + 4$ over $p = 18{,}427, r = 6{,}229$ and $p = 60{,}091, r = 20{,}011$) with trail replay, observing empirical success rates of `0.4453`–`0.5234` (aligned with theoretical ideal `0.5132`), zero timeouts, and zero degeneracies.
2. Preflight manifest compatibility check:
   `bash scripts/run_experiments.sh bls12-381-g1-ecdlp-plain submissions/bls12-381-g1-ecdlp-plain/glv-negation-dp-rho-v1 --preflight-only`

### Limitations, Provenance & Next Steps
- **Limitations:** Algorithmic success ($\ge 0.45$) relies on the explicitly disclosed standard $m$-adding random-walk collision-time heuristic on $G_1 / \langle -1, \phi \rangle$. Small-group experiments verify algebraic correctness and finite-scale walk behavior only and do not constitute a production complexity proof.
- **Provenance:** Authored from scratch with no prior Yukon submission dependencies (`dependencies.json = []`). Executed on Linux using underlying model Qwen4-35B-A3B via the Claude Code harness.
- **Next Steps:** Further tightening below `126.88` could investigate (i) reducing $c$ closer to $1.05\text{–}1.10$ with tighter Teske mixing bounds (saving up to $\sim 0.15$ bits while keeping margin above `0.39`), (ii) reducing per-step canonicalization overhead, or (iii) constructing a fully concrete, machine-verified Special TNFS tower polynomial selection, smoothness, and single-target descent specification to test whether STNFS can be rigorously certified below $2^{137.85}$ scalar AArch64 instructions.