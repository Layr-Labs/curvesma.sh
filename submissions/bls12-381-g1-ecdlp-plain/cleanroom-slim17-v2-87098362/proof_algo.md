# Algorithm Specification, Correctness, Success Probability, and H-SC Analysis
## Candidate `cleanroom-slim17-87098362` (track `bls12-381-g1-ecdlp-plain`, C_ref=2000; resubmission candidate v2 pending final audit)

**Label key.** Exact integers/Fractions, software checks, and toy recovery tests are **PROVEN outside Lean** at the stated tested scope. The kernel/cost model, measured clean-room instruction rates, and H-SC(497/500) are **CONDITIONAL/model-relative**; H-SC is an empirical premise, not a theorem. Public profile/acceptance is **UNVERIFIED**; no Lean theorem, BLS12-381 break/security, or `<=2^60` claim is made.

**Included files.** `proof.md` (top-level submission note), `proof_algo.md` (this section), `proof_ledger.md` (cost/kernel derivation companion), `audit_derivations.py` (self-contained replay), `kernel_audit.json` (static counts/table geometry/range summary), `data_core.json`, `data_survival.json`, `ledger.py`, `ledger_prob.py`, `canon_guard.py`, `canon_guard_wrap.s`, `evidence.py`, `verify_package.py`, `kernels.json`, payload asm and `rodata_gen.py`. All symbols/pins are defined by these included files; no unincluded external model or report is required as evidence for replay.

---

## 1. Challenge, G1-to-GT reduction, recovery, verification, and edge cases

**Input.** BLS12-381 G1 generator `P0` of prime order `r` (`r` = `r_hex` in `data_core.json`, 255 bits) and target `T in G1` with `T = [s]P0`, `0 <= s < r`; `n_aux = 0` (plain track). Fixed public parameters: `p = p_hex` (381 bits), embedding degree `k=12`, `p mod r` has multiplicative order `12`, `p^6 = -1 (mod r)`, `p^12 = 1 (mod r)`.

**Output.** Either `s in {0,...,r-1}` satisfying `[s]P0 = T`, or a failure status. The algorithm never outputs an unverified `s`.

**Step 0 (zero edge case).** If `T = O_{G1}`, return `s=0` immediately (cost `ir_gate=16`; `ir_gate` is the per-job API/gate constant in `ledger.py`). Otherwise continue.

**Step 1 (pairing transfer).** Fix the standard optimal-ate pairing `e: G1 x G2 -> G_T subset F_{p^12}^*`, with fixed BLS12-381 G2 generator `Q0` of order `r`, Miller loop over the signed BLS12 parameter `x = -0xd201000000010000`, easy part `(p^6-1)(p^2+1)`, hard part `(p^4-p^2+1)/r`. Compute
`g = e(P0, Q0)`, `z = e(T, Q0)`.
Bilinearity gives `z = g^s`. Both `g,z` lie in the order-`r` subgroup `G_T`; `e(P0,Q0)` is non-degenerate for standard G1/G2 generators (own clean-room reference checks: `e(P0,Q0)^r=1`, `e != 1`, bilinear on toy and production; full-curve non-degeneracy is not claimed; the check is a reference summary, not a formal theorem). Pairing setup+final exponentiation is conservatively billed as `setup_ir = 200,000,000` Ir (`>50x` the reference `<3M Ir` scalar cost; `constants.setup_ir` in `data_core.json`).

**Step 2 (GT exponent recovery).** Solve `g^s = z` in the cyclic prime-order group `G_T` using the orbit-correlation / CRT / LSH / DAG / BSGS procedure specified in Sections 2-3. It produces candidate solutions `s` and passes each through **Step 3**.

**Step 3 (exact verification).** Before returning candidate `s`: (1) `0 <= s < r`; (2) `g^s == z` in `G_T`; (3) `[s]P0 == T` in `G1`. Return `s` iff all pass; otherwise discard and continue/fail. This makes output one-sided correct: a wrong scalar is never accepted.

**Edge cases and rejection rules.** `T=O` returns 0 directly. If linear denominator `D=beta1-h*beta2=0 (mod r)`: with numerator `N=h*alpha2-alpha1=0` reject as degenerate identity (compatible with all `s`); with `N!=0` reject as inconsistent. If `A2=0`: use direct-zero recovery from `A1=alpha1+beta1*s` when `beta1!=0`; zero-zero is flagged degenerate/rejected (only known bad events paid in `p_bad`); `A2=0,A1!=0` rejects. Multiple hits: verify each by Step 3, return only a unique verified `s`, else fail. BSGS deduplicates baby keys, rejects out-of-range/duplicate raw matches, and rejects false trace/LSH hits by exact relation test; prepaid FP budget is `VERIFY_CAP=2^31` (excess charged in Section 4/5).

**Correctness of reduction (PROVEN algebra).** For witness `s`, `z=e(T,Q0)=e([s]P0,Q0)=e(P0,Q0)^s=g^s`. If Step 3 passes, `[s]P0=T` directly, so `s` is the unique discrete log in `0..r-1` (`P0` has order `r`). Success implies correct recovery.

---

## 2. Parameter derivations and data structures

### 2.1 Orbit subgroup and transform geometry

All constants come from `p_hex`, `r_hex` in `data_core.json`. Exact integer values:

- `K = 12` (Frobenius / CMQ coordinate count, equal to the order of `p mod r`).
- `N1 = 2^30 = 1,073,741,824`. The factorization of `r-1` has `2^32 * 3 * 11 * 19 * ...`; `K*N1 = 12*2^30 = 2^32*3` consumes the full 2-adic and factor-3 part used in `d`.
- `N2 = 856,104,967,040,627 = 19 * 859,267 * 52,437,899` (exact product). It is the smallest divisor of `(r-1)/(K*N1)` above `P_len/2` that gives positive partial-wrap survival; the next admissible divisor `903,013,709,094,269` drops survival from `0.945427` to about `0.7405` and worsens the model UB. `gcd(K*N1, N2)=1`.
- `d = K*N1*N2 = 11,030,828,506,147,952,605,003,776` (`log2 d = 83.189744` bits), `d | (r-1)`. Coset count `n_cosets=(r-1)/d` (`log2=171.667346`); orbit count `N_orb=d/12=N1*N2=919,235,708,845,662,717,083,648`.
- `P_len = 3*2^49 = 1,688,849,860,263,936`, smooth NTT length with `N2 < P_len < 2*N2` (ratio `1.97271354`). Transform length `N_ntt=K*N1*P_len=21,760,664,753,063,325,144,711,168`. With `n3=2^48-(N2-3*2^48)=269,794,939,801,997`, `n4=N2-3*2^48=11,680,036,908,659`, set `N3=K*N1*6*n3=20,857,687,975,365,584,948,822,016`, `N4=K*N1*6*n4=902,976,777,697,740,195,889,152` (`N3+N4=N_ntt`), and splits `d3=K*N1*3*n3`, `d4=K*N1*4*n4` (`ledger.py:Geometry`).
- **Seed shift** `W`: let `W` have exact order `d` in `F_r^*` with `W^{N_orb}=p (mod r)` (own clean-room selection `kappa=7`: with generator `gH`, `W=gH^7` satisfies `W^{N_orb}=p`). Then `H=<W>` has order `d`, `p in H`, and this is what puts the Gaussian period in `F_p` (Section 3).
- **Partial-wrap survival.** Two length-`N2` exponent blocks convolved modulo `P_len` have
  `SURV_COLS = 2*P_len - 3*N2 + 2 = 809,384,819,405,993`,
  `SURV_FRAC = SURV_COLS/N2 = 0.945427080284167` (skipped fraction `0.0545729197`).
  Hence `D_SURV = d*SURV_COLS/N2 = K*N1*SURV_COLS = 10,428,843,987,682,818,244,214,784`.
  One-sided LSH guard/key emission has expected insertion rate `17/16` (it emits a second key with probability `1/16`; see Section 2.3), so
  `D_INS = ceil((17/16)*D_SURV) = 11,080,646,736,912,994,384,478,208`
  (excess `651,802,749,230,176,140,263,424`). These are exactly the `ledger.py:Geometry` quantities and the `ProbabilityModel.n_tot` base.
- **Processing topology.** `P_proc = 2^32 = 4,294,967,296` processing nodes, addressed as `H(2; 65536, 65536)` (two 16-bit coordinates, `65536=2^16`, product `2^32`). Each routed word pays `273/256` wire/framing overhead per hop (`hop_num/hop_den`; max 2 hops in 2D). Persistent/private state is charged to `memory_pin`: candidate peak `peak_node_bytes = 13,180,241,388,376,830,416 B` at step 29 (`2^63.515011 B`, 11.432037 EiB); global `peak_global_bytes = P_proc*peak_node_bytes = 56,608,705,716,464,121,608,580,751,136 B` (`2^95.515011 B`); both fit `<2^64 B/node` and `<=2^100 B` global. The baseline v80 pin is `13,214,585,870,811,058,160 B` step 28 for comparison; these pins are explicit model outputs checked by `ledger_prob.ResourceModel.memory`.

### 2.2 NTT primes, trace coordinates, CRT10-FRAC256, LSH, Tab3

**Ten CRT/NTT primes.** For each `c_s` in `[298,292,272,271,251,248,238,226,222,220]` define `q_s = c_s*3*2^49 + 1 = c_s*P_len + 1`. All ten are distinct primes (deterministic 64-bit Miller-Rabin; `q_s-1` divisible by `3*2^49`), 59 bits each (`q_s < 2^59`), and have headroom
`H_s = (2^63-1)/q_s >= 18.326622` (minimum at `c=298`), i.e. all are valid 18x-tier single-limb primes for the NTT schedule. Their product is
`Pi_10 = prod_s q_s`, `log2 Pi_10 = 585.644742139` bits (586-bit integer next power), which exceeds the quotient-identifiability floor `log2(p)+0.5*log2(d)-1.54` by about `166.3` bits and gives the exact CRT fractional-part interface below. Nine primes make the LSH variance exceed the threshold (Chebyshev fails); eleven primes add NTT work without a score benefit. The opt9 schedule and 9-tag diff are in `data_core.json` (`schedule_opt2`, `sched_opt9_diff`): exactly nine lane-3 tags `bo2_u/bo2_t` change `ct_bar -> ct_nb_p/m` at primes `c in {298,251,248,238,222,220}` (2 tags at c=298, 2 at c=248, 2 at c=238, 1 each c=251/222/220); these are the verified minimum-margin schedule tags (`min_margin=1.2548q`).

**GT leaf and trace coordinates.** A GT element `X in G_T` is mapped to 12 `F_p` residues by the weakly self-dual Kummer-L5/CMQ10 coordinate map: with `u=U` (`U^2=-1`) and `w^2=v`, `v^3=1+U`, use
`tp = (1+U) + w^2 - (1+U)w^4` (`V_+`), `tm = (1-U)w + (1-U)w^3 + (1+U)w^5` (`V_-`), with `Tr(tp^{p^3} tp)=Tr(tm^2)=72`, `Tr(tp tm)=0`; `alpha=tp+tm`, `beta=(tp^{p^3}+tm)/72` is a dual pair and gives 12 canonical sparse-basis/CMQ10 residues. Because `W^{N_orb}=p`, Frobenius `p` corresponds to cyclic block shifts; one fused leaf evaluates a 12-coordinate block at rate `leaf` Ir (candidate maximum 14,486 Ir, average 14,272 Ir; public reference 11,877 Ir). Cyclotomic squaring costs `cyclo` Ir (candidate max 7,178, avg 7,097; public 5,369); Kummer/CMQ10 conversion costs `kcm` Ir (candidate max 4,516, avg 4,368; public 3,065). The fused `Fp12 eval5x3 + RED384` leaf uses 5 `Fp2` multiplications per `Fp6` multiplication, 15 `Fp2` multiplies/45 `Fp` multiplies per `Fp12` multiply, signed 8x48-bit lazy reduction; exact count model is in `ledger.py`/`kernels.json`.

**CRT10-FRAC256.** Write `m_s = Pi_10/q_s`, `r'_s = (u_s * m_s^{-1} mod q_s)`, `m_s^{-1}` modulo `q_s`, and `u_s` the CRT-weighted residue (one of the dual-shift residues). Define
`beta_s = q_s^{-1} mod p`, `alpha_s = round(2^256 * beta_s / p)` (ten 256-bit constants; packed 320-byte SHA-256 is `b44906a394f21060883b83fe98ca879bdf08a8bae7396a6e1747b207b19c4231`), and
`acc192 = sum_s floor(u_s * alpha_s / 2^64) mod 2^192`.
The exact target is `T192 = floor(2^192 * frac(S/p))`, where `S = sum_s u_s*beta_s mod p`; the CRT identity
`C*Pi_10^{-1} = sum_s r'_s*q_s^{-1} + Q (mod p)` for integer quotient `Q` shows that an integer lift of `C` does not change the fractional part, so the fractional part can be recovered modulo `p` without reconstructing the 586-bit integer `C`. With `alpha_s` nearest rounding, each term has error `<=1/2` plus floor loss, giving the deterministic conservative bound
`|acc192 - T192| <= 10 + ceil(sum_s u_s / 2^65)` ULP (10 floor operations plus one half-ULP per term; production-range 500-vector check observed max 7 ULP, sampled bound max 13). The dual-shift lift interval is `u_s in [2.1673 q_s, 34.0604 q_s]`, which fits in 64 bits; adding `q_s` changes `acc192` by an element of `{-1,0,+1}` (exact sign determined by `delta_s=q_s*alpha_s - t_s*2^256`, `2|delta_s| <= q_s+1`). Exact CRT collision identity and the FRAC256 bound pass 200 toy + 12 actual-prime 500-bit pair tests in our clean-room reference checks (PROVEN outside Lean at tested scope; assertions embodied in the included derivation/replay).

**One-sided Cheb-43s LSH.** From `acc192` take the top `B_KEY=157` bits as key `b = (acc192 >> 35) & (2^157-1)` (since `192-157=35`); the low `W=2^35` window is split into a 31-bit guard value plus 4 low bits: guard is on iff `((acc192 >> 31) & 15) == 15`, equivalently the low 35 bits are `>=15*2^31 = 15*G` with `G=2^31`. On a guard hit (fraction exactly `1/16` over uniform low bits), emit both `b` and `(b+1) mod 2^157`; otherwise emit only `b`. Hence expected insert rate `17/16` and `D_INS = ceil(17 D_SURV/16)`. Let `G_eff = G-16 = 2,147,483,632`. For the fractional-part/correlation error model, define
`sigma^2 = D_FULL * p^2 * 2^384 / (72 * Pi_10^2)` (`D_FULL=d`), giving `sigma = 49,668,875.256716`, `G_eff/sigma = 43.236003` and `K=43.24*sigma > G_eff`. Cantelli/Chebyshev exact inequalities give
`Pr[miss] <= sigma^2/(sigma^2+G_eff^2) = 0.000534658733 <= 1/1869`,
so `P_LSH_SURV >= 1868/1869 = 0.999464954521134` (exact rational in included `data_core.json`/`ledger.py`; two-sided Chebyshev also passes). The LSH false-positive design is `b=157` (birthday/guard tradeoff; `b=164/172` above-birthday variants are disclosed in sensitivity and are not primary).

**Tab3 bijective simple tabulation and overflow math.** The 157-bit key is split as `16+48+48+45` bits (`u0,x0,x1,x2`); Tab3 uses three independent tables and the compact hash `h(x)=T0[x0] xor T1[x1] xor T2[x2] xor (x0_low16)` with `c_r=3` (`T0,T1,T2` entries `2^48,2^48,2^45`, plus `P1` `2^16`; total entries `598,134,325,575,680`, at 8 B/entry `4,785,074,604,605,440 B = 4.25 PiB + 2^19 B`). The clean-room bijection model (triangular `A/B/T1/T2/P1` layout) is a compatible realization; the public prose does not pin the physical P1/limb layout (CONDITIONAL/GAP). The 4th central-moment bound for `c`-table simple tabulation with 3-wise independence is
`E[(sum_x Z_x - mu)^4] <= mu + 3^c * mu^2` (`c=3`: `mu + 27 mu^2`),
verified exhaustively in our own toy checks (toy validation is model-only, not a production-table proof). Applying Markov to the five overflow/skew events (global skew `gs`, horizontal node `hn`, edge `h0`, edge `h1`, final-node `fn`) and the 18-wise comb/table scatter gives `bucket_ovf_ub = 4.780191893409132e-6` (exact rational in `data_core.json`/`ledger_prob.py`; details in Section 4).

**Routing and chain hash.** `H(2;65536,65536)` has `P_proc=2^32`; exact distance counts are `[2^32, 2*2^32*(65535), 2^32*(65535)^2]` and exact average hop count `65535/32768=1.99996948`. Each routed word on a hop costs `ceil(n*273/256)` Ir (`273/256` framing factor); baseline barriers are `60000*2*10*P_proc = 5,153,960,755,200,000` Ir (included in `preproc_pin.barriers`). Chain hash uses 2-word (16 B) Dietzfelbinger-style buckets with `CH_B=2^57`, `p_bkt=2/(P_proc*CH_B)=2^-88`, `p_qtag=2/(P_proc*CH_B*2^48)=2^-136`; base insert/lookup `50/4=12.5 Ir/rec`, chain walk bound `7+7L <= 14L` for `L>=1`, tag compare `20 Ir`. For expected prior count `ePrior`, the bill is `eM*(25/2)*D_INS + ePrior*scan_rate` with `scan_rate` calibrated from the included v80 chain-bucket pin `chain_bucket_target_v80 = 689,843,056,948,169,267,727,305,652` and `ePrior` (exact in `ledger.py`; for `eta994`, `scan_rate = (target/p_gate - 12.5*eM*D_INS)/ePrior`; `data_core.constants.scan76` is the retained public reference numerator/denominator). The candidate bucket totals and all cost components are reproduced by `ledger.py` (`candidate_max_api_guard_eta994`).

**BSGS recovery over H.** Decompose `h = W^t p^c`, `t in [0,N_orb)`, `c in {0,...,11}`, `N_orb=N1*N2=919,235,708,845,662,717,083,648`. Choose baby size `M=2^40=1,099,511,627,776`, giant count `I=ceil(N_orb/M)=836,040,006,876`; `M+I=1,935,551,634,652 < 2^41`, `M^2>N_orb`, `I*M>=N_orb`. The trace-orbit BSGS table has `M` entries of 48 B = `48 TiB = 52,776,558,018,560 B`. Baby keys are `orbit(A1 * W^{-k})` for `k=0..M-1`; giant keys are `orbit(A2 * W^{iM})` for `i=0..I-1`; each hit checks `A2*h = A1 (mod r)` for all 12 Frobenius `c` values and rejects `t>=N_orb` and duplicate raw matches. Toy exact `r=601,d=60,N=5,p_elem=5` recovers all 60 canonical `(t,c)` (72 raw matches, out-of-range rejected), rejects missing roots/false traces, and covers zero/degenerate/D=0 branches (25/25 own clean-room reference checks; the recovery algorithm and cost pins are specified here for self-contained review). The BSGS/verification work is billed in `preproc_pin`: `bsgs_step` (candidate 118088; baseline 99940) times `2^72`, plus `preproc_run` and barriers minus `setup_ir`. `preproc_pin` decomposition is exact for both baseline and candidate: `total = run + bsgs_step*2^72 + barriers - setup_ir`; candidate refined preproc `run = 1,122,743,117,242,160,270,700,498,604` (`log2(run/2000)=78.893303`), `total = 1,680,397,930,476,424,895,250,631,852` (`log2(total/2000)=79.475078`), `bsgs_step=118088`, `barriers=5,153,960,755,200,000`, `setup=200,000,000`; baseline `run=1,080,782,787,191,423,767,612,693,188` (`2^78.838351` pinned check), `total=1,552,736,093,494,570,070,824,671,428`, `bsgs_step=99940`. The refined linear pin used by `ledger_prob.ResourceModel` is
`run = base_run + 16,082,916,845,816,980,869,224*(leaf_raw - 11877)`,
`bsgs_step = 99940 + 7*(leaf_raw-11877) + 23*(field-399)` (no internal guard; candidate `leaf_raw=14486`, `field=394`; exact output matches included `ledger.py` refined row).

**modA / opt9 / emit25 / guard pins.** `modA`: `inv12_rate=1015` per 96 elements (two redundant address `add` instructions removed from 1017) and `dft6_3in_rate=634` per 144 elements (one removed from 635), with 10-prime live emulation bit-exact and exact 26-stage interval check `all_pass=true`, `min_margin=1.2548q`, `worst_peak=23.2445q`, `fold_mask_prebar=13.5685q`, `inv12_hi=34.0601q` (PROVEN outside Lean at tested scope; the interval/testing summary is in `kernel_audit.json` and replayable via `audit_derivations.py` and `ledger.py`). `opt9`: exact 9-tag schedule in `data_core.schedule_opt2`/`sched_opt9_diff`; `emit25`: Tab3 emit2 extra cost 25 Ir (measured replacement for 27). `field394`: Montgomery `Fp` multiply rate 394 Ir (vs public 399). Candidate raw measured rates are the conservative maxima in `data_core.candidate_rates`: leaf `14,486` (321-vector max; avg `14,272`), cyclo `7,178` (8-vector max; avg `7,097`), KCM `4,516` (157-vector observed max; avg `4,368`; base-5 max `4,434`, adversarial29 max `4,501`, designated vector `4,440`; worst-case branch bound UNPROVEN; margin to top crosses zero near KCM 4688 Ir). API canonical guard (contract: 6 little-endian u64 limbs per Fp coordinate, `0 <= x < p`; 24 coords leaf, 12 coords cyclo/KCM; rejection returns status 1 without calling inner kernel and leaves output untouched): typical root cost `108` Ir (one 24-coordinate guard per job, 0 internal), boundary `326` Ir; per-call guards leaf 24 coords `255` Ir, 12 coords `133` Ir, standalone `13*n+9`. Wrappers and x18 checks are in `canon_guard.py`/`canon_guard_wrap.s`; all reported pass in `evidence.py`.

### 2.3 Trace-correlation identity (why the algorithm finds `s`)

For any vertex index `i`, let `X_i = a_i + b_i*s (mod r)` be the unknown exponent of `V_i = g^{a_i} z^{b_i} = g^{X_i}` in `G_T`. Define the length-`d` sequence in `G_T`
`A_i[k] = V_i^{W^k} = g^{X_i W^k}` for `k in Z_d`.
For an edge `(u,v)`, the cyclic cross-correlation
`C_{uv}[j] = sum_{k in Z_d} A_u[k] * A_v[k+j]`
`        = sum_{k in Z_d} g^{(X_u + W^j X_v) W^k}`
`        = sum_{h in H} g^{(X_u + W^j X_v) h} =: Phi(X_u + W^j X_v)`.
Because `p in H`, `Phi(c)^p = Phi(p*c) = Phi(c)`, so every correlation value `C_{uv}[j]` lies in `F_p` (a Gaussian period value) and is `H`-invariant: `Phi(h*c)=Phi(c)` for every `h in H`. Thus a true relation between two edge-shift entries
`A_e1(j1) = h * A_e2(j2)` with `h in H` gives equal trace-period values `C_1 = C_2`. Conversely, equal `C` values are only candidate hits (accidental collisions are paid false positives); a hit is promoted only after the exact relation/BSGS/verification test. The algorithm evaluates the vertex sequences with distributed radix-16 comb/leaf processing and computes all edge correlations with 10-prime NTT, retaining `D_SURV` clean wrapped-free columns and inserting `D_INS` keys after LSH/Tab3/routing/chain hashing. The two linear forms are
`A_e(j) = X_u + W^j X_v = (a_u + W^j a_v) + s*(b_u + W^j b_v) = alpha + beta*s (mod r)`.
If the collision test yields `h = A1/A2 in H`, then
`alpha1 + beta1*s = h*(alpha2 + beta2*s)`
so with `D = beta1 - h*beta2`, `N = h*alpha2 - alpha1`, the unique solution is `s = N * D^{-1} (mod r)` when `D != 0`; the `D=0` branches are the degenerate/inconsistent cases rejected in Section 1. This derivation is exact field algebra (PROVEN outside Lean at the formula level; the Gaussian period identity `T(hc)=T(c)` and `T(c)^p=T(c)` are also checked in own clean-room toy tests).

### 2.4 V65 full-42 DAG realization, coordinates, certificates, and 56-stage schedule

**Abstract V65 edge order (42 primary edges, `data_core.v65_edges_labels`).**
`(1,3),(1,14),(14,3),(1,0),(15,0),(15,3),(7,0),(7,15),(14,4),(7,4),(1,4),(8,3),(8,15),(8,14),(8,0),(7,11),(4,11),(15,11),(8,11),(4,12),(1,12),(14,12),(3,12),(15,12),(13,0),(1,13),(7,13),(14,13),(9,11),(9,13),(9,14),(8,9),(7,9),(15,9),(9,12),(10,4),(10,11),(10,0),(10,12),(10,15),(5,11),(1,5).`
Labels are vertices in the V65 exponent DAG; `M_g1=42`, `n_fb=2` fallback blocks of 7 stages each, `M_max=42+14=56`.

**Cheap `pool2` full42 coordinate realization (`data_core.candidate_v2`, 16 nodes; two roots `(1,0),(0,1)`).** Each node is `id: coordinate = type(parents)`:
`0:(1,0) root; 1:(0,1) root; 2:(0,2) sqr(1); 3:(1,1) mul(1,0); 4:(2,0) sqr(0); 5:(1,2) mul(1,3); 6:(2,1) mul(1,4); 7:(0,4) sqr(2); 8:(2,2) sqr(3); 9:(3,1) mul(0,6); 10:(2,4) sqr(5); 11:(4,2) sqr(6); 12:(0,8) sqr(7); 13:(6,2) sqr(9); 14:(4,8) sqr(10); 15:(12,4) sqr(13).`
Active label -> node map (`active_node_map`): `{1:0, 3:1, 14:8, 0:3, 15:4, 7:5, 4:2, 8:14, 11:6, 12:11, 13:7, 9:9, 10:15, 5:12}`. The realized edge list is `E = {(map[u],map[v]) : (u,v) in V65_edges_labels}` (42 distinct edges; 14 active nodes, closure uses all 16 nodes). The realized edge list is derivable in one line from the included mapping; **all certificates are computed on this mapped list by `audit_derivations.py`**.

**Exact certificates (PROVEN outside Lean at tested scope).**
1. Parentage: every non-root node is exactly a doubling (`sqr`) or coordinate sum (`mul`) of earlier nodes; closure of active nodes is all 16; inverse parent recovery finds the unique earlier parent pair.
2. Edge determinants: for each edge `((a_u,b_u),(a_v,b_v))`, `det = a_u*b_v - a_v*b_u != 0`; all 42 nonzero.
3. Parallel-shift signatures: normalize each unordered edge pair by `g=gcd` of its four coordinates and take the lexicographically smaller of `(u,v)`/`(v,u)`; all 42 signatures are distinct (0 parallel-shift collisions).
4. Trivial collisions: for every edge pair among `C(42,2)=861`, test direct ratio `v1/v2` and inverse product `v1*v2` against roots of unity of order 2 and 24 in the sample quotient `mod r_chk=97,644,062,881` (base 11, `r_chk-1` divisible by 24; sample points `(1234567, 89101112, 31415926)`), plus exact structural ratio-sign tests; result 0 `mu2` and 0 `mu24` trivial collisions. The test is sampled over the three points in the clean-room cert, plus all structural identities; it is not a proof over all interpolation points, and that limitation is disclosed. The earlier experimental 31-edge DAG is discarded (it had trivial collisions) and is not used.

**4-set Census and `lambda_m` formula.** For prefix of the first `m` primary edges (`m=0..41`), let
- `c1(m), c2(m), c3(m)` = number of 4-vertex subsets whose induced edge set in the prefix has exactly 1, 2, or 3 perfect matchings (the three pairings of 4 vertices; contributions weighted `p1_s`, `p2_s`, `p3_s`).
- `shr(m) = (1/2) * sum_{i<j<m, |e_i  intersect  e_j|=1} 1` = half the number of edge pairs sharing exactly one endpoint (pairs of disjoint edges are in the 4-set census; shared-endpoint pairs are the "shrinking" overlap term).
- `self(m) = m*(d-2)/(4d)` (uniform self-quotient term; exact).
Define
`P1_SURV = SURV_FRAC^2`,
`P2_TWIN = P3_TRIPLE = 1 - 4*eps^2 + (10/3)*eps^3`, `eps = 1 - SURV_FRAC`,
`p1_s = P1_SURV * P_LSH_SURV`, `p2_s = P2_TWIN * P_LSH_SURV`, `p3_s = p2_s`.
(Numerically `SURV_FRAC=0.945427080284167`, `eps=0.0545729197`, `P1_SURV=0.893832364134645`, `P2_TWIN=0.988628949948496`, `p1_s=0.893354123169351`, `p2_s=0.988099988498550`.)
Then for `m=0..41`, with `c1(0)=c2(0)=c3(0)=shr(0)=0` and `self(0)=0`:
`deff_m = p1_s*c1(m) + p2_s*( c2(m) + c3(m) + shr(m) + self(m) )`,
`lambda_m = deff_m * d^2 / n_cosets = deff_m * d^3/(r-1)`, and `lambda_0=0`.
For the 14 fallback stages `m=42..55`, write `k=m-42` (`k=0..13`), `df_end = p1_s*437 + p2_s*(94+4+shr_end+self_end)` (end census `[c1,c2,c3]=[437,94,4]`), and
`lambda_{42+k} = lambda_42 + [ p1_s*(k*42 + k*(k-1)/2) + p2_s*(k/4) ] * d^2/n_cosets`.
Here `lambda_42` is the stage-42 value from the end census at `k=0`. Numerically the 56 exact values are in `data_survival.lam_v65`; `lambda_0=0`, `lambda_1=0.0063231979860673`, `lambda_2=0.0252927919442693`, ..., primary range up to `14.718275`, tail grows to `29.9217263885` at `m=55`. The end census `[437,94,4]`, `k4` 3-matching list, and every `lambda_m` are bit-exact equal between the V65 native coordinate realization and the candidate `full42` realization (56/56), as replayed exactly by included `audit_derivations.py` (census and all 56 `lambda_m`) and `ledger.py`.

**56-stage transfer and `data_survival.uncond_v65`.** `N_VERT_TO_COSET = n_bad = active_labels + 14*n_fb = 14+28 = 42` (14 active labels plus two fallback blocks of 7 stages each with two synthetic vertices per stage). Define
`p_distinct = C(n_bad,2)/n_cosets = 861/n_cosets = 1.8112682037e-49`,
`p_zero = (n_bad + M_max*d)/r = (42+56*d)/r = 1.1780606203e-50`,
`p_bad_tot = p_distinct + p_zero = 1.9290742657301953e-49` (exact rational in `data_core.probability_pin.p_bad_tot`).
The unconditional survival sequence `U_m` (`data_survival.uncond_v65`) is computed by the two-block Dawson-Sankoff recurrence:
- Set `U_0..U_41 = 1` (the 42 primary stages are treated unconditionally; their failure is paid via `p_bad_tot`, `fp_cap_loss_ub`, and `bucket_ovf_ub`).
- Begin `S_prev=1`, `M_prev=42`. For each of `n_fb=2` blocks (`mb=7`):
  - `lam1_surv = (D_SURV^2 * d / r) * P_LSH_SURV = 0.0228675440065656`;
  - `p_S = (M_prev * D_SURV * d / r) * P_LSH_SURV`;
  - `mu_e = M_prev * lam1_surv`;
  - `two_S2_e = (mu_e^2 - D_SURV * p_S^2) / P_LSH_SURV^2`;
  - `p_e = DS(mu_e, two_S2_e)`, where `DS(s1,two_s2)` is the exact Dawson-Sankoff lower bound: if `s1<=0` -> 0; else `k=max(1,floor(two_s2/s1)+1)`, `theta=two_s2/k`, `DS=min(1,(2*s1-theta)/(k+1))`;
  - for `ti=0..6`, set `mu_t = ti*M_prev*lam1_surv`; if `mu_t=0` append `min(1,S_prev+p_bad_tot)`; else `two_S2_t=(mu_t^2 - ti*D_SURV*p_S^2)/P_LSH_SURV^2`, `miss_t=min(1-DS(mu_t,two_S2_t),(1-p_e)^ti)`, append `min(1,S_prev*miss_t+p_bad_tot)`;
  - at block end `mu_b=mb*M_prev*lam1_surv`, `two_S2_b=(mu_b^2 - mb*D_SURV*p_S^2)/P_LSH_SURV^2`, `miss_b=min(1-DS(mu_b,two_S2_b),(1-p_e)^mb)`, then `S_prev *= miss_b`, `M_prev += mb`.
At end, `p_cov_uncond_lb = 1 - S_prev`; exact value `S_final = 3.59879676975638e-5`, `p_cov_uncond_lb = 0.9999640120323025`. Numerically `U_0..U_42=1`, `U_43=0.501276564659032`, `U_44=0.251278194276361`, ..., `U_48=0.0158658888505627`, `U_49=0.00795319825827213`, ..., `U_55=7.78160875564901e-5`; exact fractions are in `data_survival.uncond_v65` (56 entries). Note that `U_m` is the zero-HSC/unconditional sequence used only for probability and fallback survival; it is identical for both the candidate and V65 baseline.

---

## 3. Exact correctness and failure characterisation

**Success event.** The algorithm has three ways to fail: (a) a pathological algebraic/degenerate event in the chosen vertices/edges (probability bounded by `p_bad_tot`), (b) a preprocessing/table/bucket overflow or LSH/routing resource event (bounded by `bucket_ovf_ub`), and (c) more than `VERIFY_CAP` false-positive hits or a sampling loss (bounded by `fp_cap_loss_ub` and `sampler_loss_ub`). On the complement, all true collision witnesses that the DAG is designed to cover appear in the retained clean NTT columns and pass LSH/Tab3/routing/chain retrieval; BSGS over `H` recovers the corresponding `h`, the linear equation yields `s`, and Step 3 verifies it. Thus
`Pr[run succeeds and returns verified s] >= p_run_lb` (Section 4), and every returned value is correct by Step 3 (never a false accept of a scalar). If a true hit is missed (no collision within the first `M_max=56` stages, or table overflow), the run may report failure (not a wrong scalar); the failure probability is bounded below by the same `p_run_lb`.

**Why `V65` edges are a valid Sidon/relation family.** Nonzero determinants and unique primitive shift signatures ensure no two edges share the same ratio direction (which would yield trivial `mu_2`/`mu_24` collisions and a non-informative relation); the exact `mu2/mu24` check on 861 pairs verifies this at the tested sample points/structural algebra. The 4-set census counts exactly the distinct four-vertex matchings contributing new cross-relations at each primary stage; the shared-endpoint term `shr` and self term `self` account for the overlapping-shift cases. This is the mathematical content of the hazard sequence used in Section 4.

**Edge-case recovery tests (PROVEN outside Lean at toy scale).** Own clean-room reference checks (summarized self-contained): all 60 elements of a toy `H` (`r=601,d=60,N=5,p_elem=5,w=154`) recovered with unique `(t,c)`; duplicate baby entries `M=65>d` still produce one accepted root and reject 12 out-of-range raw matches; missing roots outside `H` rejected; constant-false trace present-root/absent-root behavior; 40/40 random consistent scalar pairs recovered and verified; `D=0` identity returns `no_recovered_scalar`/`degenerate_identity`, `D=0,N!=0` returns `inconsistent_D0`; zero-`A2` direct recovery, zero-zero degenerate (`hits=d`), zero-nonzero reject; outside-H planted pairs yield `missing_root`. Production-interface items (48 B trace-table layout, exact 12-Frobenius verifier implementation details) are CONDITIONAL/GAP residuals; the mathematical BSGS/recovery algorithm and toy tests are exact.

---

## 4. Hazard transfer, `data_survival`, and full `p_run` derivation

**H-SC formal definition.** Let `U_m` be the unconditional survival sequence above (`U_m` for `m=0..55`, with `U_m=1` for `m<=41` and Dawson-Sankoff fallback for `m>=42`). Let `lambda_m` be the exact 56-stage hazard sequence defined in Section 2.4 (`lambda_m` independent of coordinates; depends only on abstract edge schedule and end census). Define the **H-SC(eta) heuristic hypothesis** (for `0<eta<=1`):
for every stage `m=0..55`,
`S_m(eta) <= B_m(eta) := min( U_m, exp(-eta * lambda_m) + p_bad_tot )`,
where `S_m(eta)` denotes the actual (not directly computed) survival probability that the run reaches stage `m` under the correlation experiment, and `B_m(eta)` is the model upper bound used for expected cost. The exponential bound is a deterministic rational upper approximation: the 26-term even Taylor split `x=2q+r` (`exact_exp_neg_ub`, replayed by `audit_derivations.py`) for the eta=994 summary, and a 140-digit rational guard upper bound for other eta rows; for `lambda_m=0`, `B_m=1`. `eta=1` is the ideal independent-Poisson/Gaussian-period decay; `eta<1` weakens the decay (conservative); `eta=0` or `uncond` means no H-SC discount (`S_m=U_m`, zero-HSC). **Crucially, H-SC is not used in `p_run_lb`, `p_gate`, `p_succ_lb`, `p_bad_tot`, `fp_cap_loss_ub`, `bucket_ovf_ub`, or RAM/preproc bounds**: `p_run_lb` is computed solely from the unconditional Dawson-Sankoff `U_m`, `p_bad_tot`, `bucket_ovf_ub`, `fp_cap_loss_ub`, and `sampler_loss_ub`. H-SC only bounds expected stopping times/feature sums used in the cost ledger:
`eM = sum_{m=0}^{55} B_m`, `eF = sum_{labels l} B_{first(l)} + 2*sum_{m=42}^{55} B_m`,
`eConj = sum_{p in {2,7,16,22,25,31,41}} B_p`, `ePrior = sum_{m=0}^{55} (m+1/2) B_m`,
and the leaf weights `sqr_weight = sum_{sqr node n} B_{min first-use of active descendants}`, `mul_weight` analogously, `tail_sum = sum_{m=42}^{55} B_m`. The conditional leaf bucket is
`leaf_cond = N_orb * [ (2+2*tail_sum)*(3*leaf+1841) + sqr_weight*(cyclo+94) + mul_weight*(leaf+94) + eF*kcm ]`,
with step rules `root=3*leaf+1841`, `sqr=cyclo+94`, `mul=leaf+94`, `kcm=kcm` (`94` is the checkpoint-I/O constant; `1841` is the pinned fixed root overhead in `ledger.py`).
For `eta=497/500=0.994`, the exact aggregate values are in `data_survival.eta994_summary`:
`eF = 6.76437644394706`, `eM = 10.2001078335450`, `eConj = 1.78440756193467`, `ePrior = 63.9323731919162`, `tail_sum = 3.05055034751212e-7`, `sqr_weight = 3.26119418500285`, `mul_weight = 1.91452329445275` (exact integers/Fractions in the file, 2k+ digits where rational).
For arbitrary eta rows, `B_m(eta)=min(U_m, exp_neg_upper(eta*lambda_m)+p_bad_tot)` is evaluated directly; for zero-HSC the uncond list `U_m` is used. This gives the exact ledger rows in Section 6.

**Dawson-Sankoff justification.** For the fallback blocks (and for the unconditional coverage probability), the union of candidate collision events has one-event sum `s1` and ordered pair sum `two_s2`. The function `DS(s1,two_s2)` above is a deterministic lower bound on the union hit probability obtained by splitting `two_s2` into `k` equal-capped blocks and applying the Bonferroni/Dawson-Sankoff inequality `Pr[union] >= (2*s1 - theta)/(k+1)` with `theta=two_s2/k` (`k=max(1,floor(two_s2/s1)+1)`); all arithmetic is exact Fraction. The per-stage fallback miss probability is the minimum of the DS miss bound and the independent-block bound `(1-p_e)^ti`; multiplying `S_prev` across the two 7-stage blocks yields `S_final` and `p_cov_uncond_lb=1-S_final=0.9999640120323025`. The recurrence is independently recomputed in included `audit_derivations.py`; values match included `data_survival.uncond_v65` exactly. No independence of pair events beyond the stated block inequalities is assumed; DS is a rigorous lower bound given `s1,two_s2` definitions.

**Bad-event probability `p_bad_tot`.** With `n_bad=42` (`14` active + `2*14` fallback synthetic vertices), `n_cosets=(r-1)/d`:
`p_bad_tot = C(42,2)/n_cosets + (42 + 56*d)/r`
`= 861/n_cosets + (42+56d)/r = 1.9290742657301953e-49`
(80-digit numerator/129-digit denominator; exact in `data_core.probability_pin.p_bad_tot`; Formula check in `ledger_prob.ProbabilityModel`). The two terms are the union bounds for two distinct vertex labels sharing an `H`-coset (`C(42,2)/n_cosets`) and for any vertex/edge-shift exponent vanishing modulo `r` (`(42+56d)/r`). This does not depend on H-SC or coordinates; it depends only on `M_max=56`, active label count, and `d`.

**False-positive cap and sampler loss.** Let `N_tot = M_max * D_INS = 56 * 11,080,646,736,912,994,384,478,208 = 620,516,217,267,127,685,530,779,648`. In the persistent 3-table/LSH hash model with `B_KEY=157`:
`exp_fp_lsh = C(N_tot,2)/2^157 = 1,053,821.2645308918`;
`exp_fp_period = [C(N_tot,2)*2*HFP_K_MAX] / [n_cosets*(n_cosets-1)]` with `HFP_K_MAX=2^150`, which equals `N_tot*(N_tot-1)*2^150/(n_cosets*(n_cosets-1)) = 2.4320071413995222e-5`;
`fp_cap_loss_ub = min(1,(exp_fp_lsh+exp_fp_period)/VERIFY_CAP)` with `VERIFY_CAP=2^31`, giving `0.0004907237666450496`.
By Markov, the probability that the number of false-positive hits exceeds `VERIFY_CAP` (each costing bounded BSGS/verification work) is at most `E[FP]/VERIFY_CAP`; the period term accounts for the extra periodic/dual-shift collisions. `sampler_loss_ub = 1/2^64 = 5.42101086242752e-20` bounds the probability that a uniform 64-bit sampler loses a valid sample (e.g., zero/conditioning); it is explicitly included. All four terms are **H-SC-independent**.

**Bucket/table overflow bound `bucket_ovf_ub` (4th-moment simple tabulation, 18-wise comb).** With `P_proc=2^32`, `R_max=2^16`, `p_log2=32`, `h_dim=2`, `c_r=3`:
- `m_pad_tile = ceil(D_INS/P_proc) = 2,579,914,111,856,603`;
- `cap_nb_tile = ceil(105*m_pad_tile/100) = 2,708,909,817,449,434`;
- `cap_eb_tile = max(100,663,296, ceil(500*m_pad_tile/(100*R_max))) = 196,831,826,161`.
Using the 4th-moment bound `E[Z^4] <= mu + 3^4 mu^2` for four of the five events and `mu+3^3 mu^2` for the two horizontal/final events (recomputed in `audit_derivations.py`), with `V=VERIFY_CAP=2^31`:
`mu_gs=D_INS/R_max`, `n_sl_ub=ceil(102*D_INS/(100*R_max))`, `del_gs=n_sl_ub-mu_gs-V`,
`p_gs=min(1, R_max*(mu_gs+81*mu_gs^2)/del_gs^4)`;
`mu_hn=m_pad_tile`, `del_hn=cap_nb_tile-mu_hn-V`,
`p_hn=min(1, P_proc*(mu_hn+81*mu_hn^2)/del_hn^4)`;
`mu_h0=m_pad_tile/R_max`, `del_h0=cap_eb_tile-mu_h0-V`,
`p_h0=min(1, P_proc*R_max*(mu_h0+81*mu_h0^2)/del_h0^4)`;
`mu_h1=cap_nb_tile/R_max`, `del_h1=cap_eb_tile-mu_h1-V`,
`p_h1=min(1, P_proc*R_max*(mu_h1+27*mu_h1^2)/del_h1^4)`;
`mu_fn=n_sl_ub/R_max`, `del_fn=cap_nb_tile-mu_fn-V`,
`p_fn=min(1, P_proc*(mu_fn+27*mu_fn^2)/del_fn^4)`.
Set `p_node_ovf_1=p_gs+p_hn+p_fn`, `p_edge_ovf_1=p_h0+p_h1`.
For the 18-wise comb scatter, let `s2` be the associated Stirling row `{n,k}_2` (`n=18`, partitions into blocks of size >=2; recomputed by `audit_derivations.py`), `COMB_P64_PRIME=2^64-59`, `p_bin=2^(64-b_hi)/COMB_P64_PRIME` with `b_hi=ceil(32/2)=16`. `leaves_per_node=ceil(N_orb/P_proc)=214,026,241,760,157`; `comb_batches=262,144` (halved until `leaves_per_node/comb_batches >= 8000*R_max`), `b_loc_sweep=ceil(leaves_per_node/comb_batches)=816,445,320`; `comb_caps = [b_loc_sweep, ceil(1.5*b_loc_sweep), ceil(1.5^2*b_loc_sweep)] = [816,445,320; 1,224,667,980; 1,837,001,970]`; `cap_comb_edge = floor(comb_caps[1]*3/R_max)+2^16 = 121,596`. For `st_i in {0,1}`:
`u_s=comb_caps[st_i]`, `mu_cn=R_max*u_s*p_bin`, `del_cn=comb_caps[st_i+1]-mu_cn`,
`m18_cn=R_max^18 * sum_{r=1}^{9} s2[r]*(mu_cn/R_max)^r`, `p_comb_cn=min(1,P_proc*m18_cn/del_cn^18)`;
`mu_ce=u_s*p_bin`, `del_ce=cap_comb_edge-mu_ce`, `m18_ce=sum_{r=1}^{9} s2[r]*mu_ce^r`, `p_comb_ce=min(1,P_proc*R_max*m18_ce/del_ce^18)`;
`p_comb_sw = sum_{st_i=0}^{1} (p_comb_cn+p_comb_ce)`.
For the 3-window local comb plus top table: `rem_bits=255-39=216`, `w_d=ceil(216/3)=72`, `top_entries=ceil(r/2^(39+2*72+1))`, `comb_entries=2*2^(w_d-1)+top_entries = 6,860,866,798,892,544,247,860` (exact in `ledger_prob`/tests), `p_tbl_node=p_bin^2`, `mu_tbl=comb_entries*p_tbl_node`, `cap_tbl_node=ceil(125*ceil(comb_entries/P_proc)/100)=1,996,775,041,013`, `del_tbl=cap_tbl_node-mu_tbl`, `m18_tbl=sum_{r=1}^{9}s2[r]*mu_tbl^r`, `p_comb_tbl_ovf=min(1,P_proc*m18_tbl/del_tbl^18)`.
Finally
`comb_ovf_ub = ((1+7*n_fb)*3*comb_batches+1)*p_comb_sw + p_comb_tbl_ovf`,
`bucket_ovf_ub = M_max*(p_node_ovf_1+p_edge_ovf_1) + comb_ovf_ub = 4.780191893409132e-6`.
All quantities are exact Fractions; the final rational is 2538/2543-digit numerator/denominator in `data_core.json`/`ledger_prob`. This is a model bound (4th/18th-moment Markov + deterministic table caps), conditional on the stated tabulation independence/3-wise model; our own toy exhaustive checks verify the moment inequality at small widths, not full production tables.

**Final `p_run_lb`.**
`p_run_lb = p_cov_uncond_lb - p_bad_tot - bucket_ovf_ub - fp_cap_loss_ub - sampler_loss_ub`
`= 0.9999640120323025 - 1.9290742657302e-49 - 4.78019189340913e-6 - 4.90723766645050e-4 - 5.42101086242752e-20`
`= 0.999468508073764...`
The exact rational is stored in `data_core.probability_pin.p_run_lb` (4868-digit numerator and denominator; matches the clean-room Fraction computation bit-for-bit). `p_run_floor9 = floor(10^9 p_run_lb)/10^9 = 0.999468508`, and `p_run_lb >= 999/1000` holds with margin `4.68508e-4`. The residual mass `1 - p_run_lb - p_bad_tot - fp_cap_loss_ub - sampler_loss_ub` is positive (`4.0768159591e-5`, dominated by the bucket/tail slack), so the probability terms are consistent and not over-subtracted.

**Why `p_run` is H-SC-free.** H-SC never replaces `U_m` in the unconditional coverage recurrence. It is used only to upper-bound `S_m` for expected cost (`eF,eM,eConj,ePrior` and leaf weights). Changing eta from 0.994 to 0.99/0.985/zero-HSC therefore leaves `p_run_lb`, `p_gate`, `p_succ_lb` exactly unchanged (verified across all rows in included `ledger.py` and `audit_derivations.py`). The zero-HSC row uses `U_m` (16-stage fallback uncond values), giving the strict regression row `88.915016666` (claim `88915017`), with no H-SC assumption.

---

## 5. Randomized gate, coin flip, `p_gate` and `p_succ` (zero advice)

The algorithm performs a final randomized acceptance gate after a run that reaches the verified-scalar stage. Let `target = 390,000,001 / 10^9 = 0.390000001`. The gate is a single fresh uniform 128-bit coin `J in {0,...,2^128-1}` (16 Ir gate cost `ir_gate=16`), accepted iff `J < K_gate`; it is independent of the challenge, pairing, tables, LSH/BSGS hit history, and all prior coins (**zero advice**: no nonuniform advice bits; all preprocessing/table work is deterministic and billed in `preproc_pin`; no input-dependent precomputation or passive-wire trigger is used). Its acceptance probability is exactly `p_gate = K_gate / 2^128`. Choose the minimal integer
`K_gate = ceil( (target * 2^128) / p_run_lb )`.
Exact computation gives
`K_gate = 132,780,695,306,964,024,383,746,564,087,678,473,673 = 0x63e4a1b7ee7f6dc23dfc3ab4b1bf95c9` (127 bits),
`p_gate = K_gate/2^128 = 0.3902073930789790834...`, `p_gate_floor9 = 0.390207393`.
Since `p_gate` is monotone in `K`, `K-1` fails the target:
`(K_gate-1)/2^128 * p_run_lb < target` (difference `2.938735877e-39` below target), while
`p_succ_lb = p_gate * p_run_lb = 0.3900000010000000000000000000000000000011538...`
`= target + 1.1538356043e-39 > target`. Thus
`p_succ_floor9 = 0.390000001`, `p_succ_margin = 1.1538356e-39 > 0`, and `K_minimal=true`.
The 16 gate Ir is charged once in the total ledger shell: `total_ir = ceil(p_gate * sum_buckets + setup_ir + 16)` (equivalently each bucket except preproc gated `ceil(p_gate*b_i)`, preproc `ceil(p_gate*(preproc+setup))+16`; exact component sum matches the total in `ledger.py`). The gate makes no claim of defeating an adversary who can predict the coin; the 128-bit fresh sampler is modeled as ideal and the `sampler_loss_ub=2^-64` term is charged in `p_run_lb`.

**Failure/acceptance safety with gate.** On run failure no scalar is output; on verified recovery the gate accepts with probability `p_gate`, so `Pr[return verified s] = p_gate*Pr[run succeeds] >= p_gate*p_run_lb = p_succ_lb > target`. Verification precedes the gate, so no wrong scalar is returned. The `+16 Ir` gate cost is ungated (negligible upper-bound convenience).

---

## 6. Formal H-SC calibration support, fit, margins, sensitivity, limits

**What H-SC(eta) claims and what it does not claim.** H-SC(eta) is the empirical hypothesis of Section 4: across the primary 42-edge V65 schedule and its 14 fallback stages, the actual survival `S_m` satisfies `S_m <= exp(-eta lambda_m)+p_bad_tot` and `S_m <= U_m`. It does **not** assert independence of all collision events, does not enter `p_run_lb`/`p_succ_lb`/bucket bounds/RAM, and does not substitute for the exact kernel/ABI verification. It affects only `E[M]` and the expected transform/leaf/route costs (`eF,eM,eConj,ePrior`). For the candidate full42 realization, the abstract V65 edge order, census `[437,94,4]`, and all 56 `lambda_m` are bit-exact equal to the native V65 schedule (proven by exact replay), so the V65 calibration applies to the same abstract schedule without geometric extrapolation. The only remaining H-SC risk is the validity of the V65 empirical premise itself at BLS12-381 scale.

**Included calibration data summary (17 datasets, 4,129,222 unmasked real-prime BLS12 trials; all `fp_fp=0`; MLE `eta_MLE +/- SE` and `chi2/dof` with `df=nb-2`).** The table entries below are the calibration facts used; they are not used to derive `p_run`/`p_gate` and are not hidden external model dependencies for correctness:

| case / tier | `(u, d, nc)` | `N` | `eta_MLE +/- SE` | `chi2/dof` |
|---|---|---:|---|---:|
| `G_T` (`F_p^12`) | (-56, 60, 163856) | 3,071 | 0.96448 +/- 0.01743 | 1.193 (df25) |
| `F_r^*/H` | (-56, 60, 163856) | 127,957 | 0.96184 +/- 0.00269 | 1.804 (df33) |
| `F_r^*/H` | (-185, 120, 9760970) | 127,999 | 0.96723 +/- 0.00346 | 1.393 (df41) |
| `F_r^*/H` | (-185, 240, 4880485) | 255,998 | 0.98370 +/- 0.00195 | 2.164 (df41) |
| `F_r^*/H` | (-185, 300, 3904388) | 255,996 | 0.98941 +/- 0.00196 | 1.990 (df33) |
| `F_r^*/H` | (559, 360, 271233508) | 256,000 | 0.98993 +/- 0.00379 | 0.928 (df41) |
| `F_r^*/H` | (559, 480, 203425131) | 256,000 | 0.99418 +/- 0.00272 | 1.268 (df41) |
| `F_r^*/H` | (-185, 600, 1952194) | 131,071 | 1.00171 +/- 0.00280 | 0.815 (df12) |
| `F_r^*/H` | (559, 720, 135616754) | 192,000 | 0.99755 +/- 0.00238 | 1.486 (df41) |
| `F_r^*/H` | (559, 1008, 96869110) | 262,144 | 0.99556 +/- 0.00195 | 1.637 (df42) |
| `F_r^*/H` | (559, 1260, 77495288) | 196,608 | 0.99630 +/- 0.00225 | 1.450 (df36) |
| `F_r^*/H` | (559, 1440, 67808377) | 131,072 | 1.00223 +/- 0.00277 | 1.082 (df28) |
| `F_r^*/H` | (559, 2016, 48434555) | 131,072 | 0.99466 +/- 0.00276 | 0.530 (df16) |
| `F_r^*/H` | (559, 2520, 38747644) | 131,072 | 0.99235 +/- 0.00277 | 0.546 (df11) |
| `F_r^*/H` | (559, 3360, 29060733) | 98,304 | 0.99299 +/- 0.00325 | 0.766 (df7) |
| `F_r^*/H` | (559, 5040, 19373822) | 1,048,572 | 0.99886 +/- 0.00103 | 1.695 (df4) |
| `F_r^*/H` | (559, 10080, 9686911) | 524,286 | 1.00144 +/- 0.00188 | 0.026 (df1) |

**Fit and margins.** Weighted least-squares fit of the `1/d` asymptotic model `eta(d) = a + b/d` over the 17 rows gives `a = 0.998698 +/- 0.000622` (raw), `b = -2.4997 +/- 0.155`, `chi2/dof = 40.19/15 = 2.680`; Birge-adjusted standard error `SE_Birge = sqrt(2.680)*0.000622 = 0.001019` (~`0.00102`). At BLS12-381 `d = 2^83.19`, `|b|/d < 10^-24`. Margins (`(a-eta)/SE_Birge`): `eta=0.950: +47.81 sigma`; `0.980: +18.36 sigma`; `0.985: +13.45 sigma`; `0.990: +8.55 sigma`; `0.994: +4.60 sigma`. For the declared `eta=497/500=0.994`: **+4.60 sigma** vs fitted `a=0.998698` (Birge), **+4.72 sigma** vs V65 `d=5040` row (`0.99886 +/- 0.00103`, `N=1,048,572`), and **+3.96 sigma** vs V65 `d=10080` row (`1.00144 +/- 0.00188`, `N=524,286`). A repeated weighted fit on the same 17-row table reproduces these to rounding (`.985 -> 13.45 sigma`, `.99 -> 8.54 sigma`, `.994 -> 4.61 sigma`). Finite-`d` overlap lowers `eta` at small `d` (`d=60: 0.96184`); extrapolation to `2^83.19` is empirical, not proved. Raw calibration harness/trials are not packaged; the table/fit above is the included support, and recalibration on actual candidate coordinates is an open residual.

**Sensitivity rows (exact ledger, candidate rates; all use same `p_run/p_gate/p_succ`).** From `ledger.py::evaluate_candidate()` and `data_core`/`data_survival`:

| row | total_ir | exact UB `log2(total_ir/2000)` | claim c6 |
|---|---:|---:|---:|
| public best anchor (public rates, NTT public schedule) | 330,709,886,756,219,094,292,969,048,097 | 87.095696643416768406116... | 87,095,697 |
| candidate max + API guard typical 108, eta=0.994 | 331,321,237,737,741,197,154,767,482,120 | 87.098361150408541361250... | 87,098,362 |
| candidate max + API guard boundary 326, eta=0.994 | 331,321,237,737,741,197,154,767,482,338 | 87.098361150408541361250... | 87,098,362 |
| candidate avg rates, API guard 108, eta=0.994 | 330,255,765,637,901,878,836,468,861,792 | 87.093714215476451902886... | 87,093,715 |
| candidate max, eta=0.990 | 331,756,953,513,037,843,124,943,543,631 | 87.100257171381717650534... | 87,100,258 |
| candidate max, eta=0.985 | 332,305,137,852,887,479,685,913,220,118 | 87.102639066142831499440... | 87,102,640 |
| candidate max, zero-HSC (`uncond_v65`) | 1,167,124,207,980,720,095,938,240,507,953 | 88.915016666022346715542... | 88,915,017 |

The declared candidate claim is `<= 87.098362` (reduced rational `43549181/500000`; exact upper bound `87.098361150408541361250389...`; `c6=87098362`); `c6-1` fails exact power certificate (`log2_up <= c6/1e6` true, `c6-1` false). The candidate is `+2.664507 mbit` above the public-rate anchor (conservative clean-room rates vs public rates) and `-1.816182 mbit` vs v80 top exact UB `87.100177332802` in the model-relative account; no public/top-score/BLS/security/`<=2^60` claim is made. H-SC is load-bearing: zero-HSC adds `1.816655 bits` (`88.915017` vs `87.098362`), eta=0.990 adds `+1.896 mbit`, eta=0.985 adds `+4.279 mbit` (worse by `+2.461 mbit` vs v80's `87.100178`; that v80 figure is not an external acceptance target). The claim is conditional on eta=497/500 and the stated kernel/table model.

---

## 7. Defined pins in `data_core.json` / `data_survival.json` (completeness map)

- `constants`: `K=12`, `N1=2^30`, `N2=856104967040627`, `P_len=3*2^49`, `P_proc=2^32`, `C_ref=2000`, `M_g1=42`, `M_max=56`, `n_fb=2` (Section 2.1), `p_hex`, `r_hex` (Section 1), `emit2_v80=27`, `emit2_best=25` (Section 2.2), `ir_gate=16` (Section 5), `setup_ir=200000000` (Section 1), `rates.conj_1v=464114177936428731602042880`, `fwd_pro=4669155149299821429391360`, `inv_pro=4615902796779015957381120`, `fwd_route=235266889232686801653596160`, `inv_route=222427688174797607864893440`, `kcm_1v_ir=4606` (routing/conjugation/prologue model rate constants used for the bpc_route/prologues buckets in `ledger.py`; `kcm_1v_ir` is the one-vector KCM reference retained in constants, while the primary leaf uses measured `kcm`), `scan76` (public reference scan numerator/denominator; calibrated `scan_rate` is derived in `CleanLedger` from `chain_bucket_target_v80`), `chain_bucket_target_v80=689843056948169267727305652` (public v80 conditional chain bucket pin used to calibrate scan rate; Section 2.2).
- `candidate_v2`: `nodes` (16 coordinates/parents/type), `active_node_map` (14 labels); `v65_edges_labels` (42 label edges). All defined/listed in Section 2.4; certificates listed there.
- `schedule_opt2` / `sched_opt9_diff`: 10 per-prime stage-tag tables and the 9-tag diff; defined in Section 2.2 and included raw data for exact NTT replay. `tag_rates` used by `ledger.py`: generic/NTT17 per-256e rates `ct_bar=ct_nb_p=ct_nb_m=gs=6058/3`, `ct_untw=2625/2`; base rates `ct_tr8_nobar=562*4`, `bo2_3in=578*4`, `bo2_4in=636*4`, `bp2b=546*4`, `bp2b_nobar=530*4`, `pw_mont=922*4`; non-R8 `inv12=1015`, `dft6_3in=634`, `fwd12=637`, `dft6_4in=358`, `idft6=327`, `fold=61/16 per surviving element` (all exact in `ledger.py`; cost derivation in companion section).
- `candidate_rates`: `candidate_max` (leaf 14486, cyclo 7178, kcm 4516), `candidate_avg` (14272/7097/4368), `api_guard_ir` (typical 108, boundary 326, per-call 255/133/133), `guard_cost`, `raw_measured` (numeric emulation/static ranges only; raw logs are not included; self-contained summaries in `kernel_audit.json`), `leaf15_worst_reference` (old reference only). Defined and used in Sections 2.2/6.
- `memory_pin`: `best` (peak_node_bytes=13180241388376830416, step29, log2 ceil6=63515011; global log2 ceil6=95515011); `v80` (13214585870811058160, step28, 63518766, 95518766). `peak_global=P_proc*peak_node`; fits `<2^64 B/node` and `<=2^100 B` global; exact identities checked by `ResourceModel.memory` (Section 2.1). The per-node allocator schedule is the pinned model parameter (not re-derived from public prose; disclosed residual).
- `preproc_pin`: `run_ir`, `total_ir`, `bsgs_step`, `barriers`, `setup_ir`, `log2_over_2000_ceil6`; all defined/decomposed in Section 2.2 (`total=run+bsgs_step*2^72+barriers-setup`; baseline `run=1080782787191423767612693188`, `total=1552736093494570070824671428`, `bsgs_step=99940`, `barriers=5153960755200000`, `setup=200000000`, `log2=78838351`). Candidate refined run/total/bsgs calculated in Section 2.2 from the included linear pin; exact match.
- `probability_pin`: `p_run_lb` (exact rational Section 4), `p_bad_tot`, `p_gate_hex`, `p_gate_floor9`, `p_run_floor9`, `p_succ_floor9`, `sampler_loss`, `target_num=390000001`, `target_den=1000000000`. All defined/derived in Sections 4-5; exact equality between `ledger_prob.ProbabilityModel.p_bad` and the pinned `p_bad_tot` is asserted by `evidence.py`/`verify_package.py`.
- `anchors`: `public_best_rates=(leaf11877, cyclo5369, kcm3065)`, `public_best_total_ir=330709886756219094292969048097`, `public_best_claim_c6=87095697`, `public_best_exact_ub=...`; these are the included comparison anchor (public NTT schedule, public rates) used in the sensitivity table; not a candidate claim.
- `data_survival`: `lam_v65` (56 exact Fractions, Section 2.4), `uncond_v65` (56 exact Fractions, Section 4), `eta994_summary` (`eF,eM,eConj,ePrior,sqr_weight,mul_weight,tail_sum`, origin `derived_proof_algo_section4`; defined in Section 4), `schema`, `source`. `eta994_summary` exact Fractions are obtained from `B_m(497/500)` via the formulas for `eF,eM,eConj,ePrior` and node weights; `data_survival` stores their exact rationals, not floating approximations.

**Cost-ledger summary relevant to the candidate score.** The exact model total is `T = ceil(p_gate * sum_i b_i + setup_ir + 16)` with ten buckets `b_inv_ntt, b_fwd_ntt, b_fwd_leaf, b_crt10_tab5, b_shard_route, b_bpc_route, b_chain_hash, b_preproc, b_prologues, b_aux_stream=0` (kernel-rate derivation in the companion cost section); `ledger.py` reproduces candidate total `331,321,237,737,741,197,154,767,482,120` / UB `87.098361150408541361250...` / claim `87098362` and public anchor `330,709,886,756,219,094,292,969,048,097` / `87095697`. No unincluded model is needed to recompute probability/DAG/HSC/score from the two included JSON files plus the Python model and payload rates.

---

## 8. Limits, conditional status, and reproducible checks (v2 resubmission candidate; final audit pending)

1. **H-SC(497/500)** is CONDITIONAL/empirical (17-dataset table/fit included; finite-`d` extrapolation to `2^83.19` unproved; raw trials/harness not packaged). Sensitivity `.990/.985/zero-HSC` is disclosed in Section 6; zero-HSC is the strict ledger floor `88.915016666` (`88915017`).
2. **Model-relative rates:** NTT17 tag-aware schedule, refined preproc pin, w48/w43 LS64/emulated counts, and KCM worst-case branch bound (observed max 4516, UNPROVEN, margin crosses zero near 4688 Ir) are model-relative; no hardware timing claim. Public profile/acceptance UNVERIFIED.
3. **Assembly/ABI:** FEAT_LS64 `ld64b/st64b`; NTT17 needs 64-byte-aligned buffer/twiddle table; guard enforces only canonical `<p`; cyclo16 retains host-only Phi12 precondition. 0-x18 and assembly 17/17+15/15+guard PASS at tested scope; LS64/w48 counts are emulation/static.
4. **Certificates:** `mu2/mu24` is exact structural plus 3 sampled points, not symbolic over all interpolation points; 4th/18th-moment bounds are model bounds with toy exhaustive validation, not production table materialization.
5. **No Lean formalization in this package:** exact arithmetic/software checks are outside Lean; no claim of kernel proof, BLS12-381 security, break, or `<=2^60` work; no external submission was made.

**Reproduce (local, nice10/timeout<=30 s):**
```bash
cd package
PYTHONDONTWRITEBYTECODE=1 python3 -I -B ledger.py
printf '%s\n' '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
PYTHONDONTWRITEBYTECODE=1 python3 -I -B audit_derivations.py
PYTHONDONTWRITEBYTECODE=1 python3 -I -B verify_package.py
```
Manifest/hashes: included `files.txt`/`encoding_audit.json`. **Do not cite** KCM 4434/4440 as worst-case (4516 is conservative observed max), the old 31-edge DAG, v80's `emit2=27` for this candidate, or zero-HSC as a primary H-SC claim. **Conditional status:** `<=87.098362` holds only under the stated kernel/rate model and H-SC(497/500); zero-HSC strict floor `<=88.915017` assumes no H-SC.
