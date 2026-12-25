# BLS12-381 G1 plain ECDLP: geometric-shift tiled cyclic-convolution candidate (L1 `lowmem_n1b2`)

Self-contained candidate note for the live track `bls12-381-g1-ecdlp-plain`.
All equations, parameter values, exact Fractions and bounded checks needed to
evaluate the claim are in `proof.md`, readable `ledger.json` manifest + seven
`ledger_*.json` parts, `l1_experiment.py` + shipped readable sibling helpers
`l1_part1.py` and `l1_part2.py`, `submission.json`, `README.md`, `note_body.md`,
`reviewer_objections.md`, `SHA256SUMS.txt` (no unshipped workspace
paths or external pin chain). Every file is readable UTF-8 text <=65,536
bytes (`max_file_bytes=65536`). Labels: exact integer/Fraction identities,
operation counts, compiled-kernel scalar AArch64 budgets, exact geometric
two-tile moments and bounded toy `um56` checks are proven outside Lean (not
kernel-checked); shell schedule, kernel extrapolation, IMSH/IO and verifier
models are model-relative; production kernels are unbuilt; the P1 alias and
hash premises are disclosed conditional premises. No BLS12-381 break,
security, practical-production, cloud-rental or `<=2^60` claim is made.

## Claim

Given only `T=[x]P0` in BLS12-381 G1 with uniform `x in [0,r-1]` (identity
returns `x=0`), transfer the DLP to `GT` via the public pairing `z=e(T,Q0)`,
run the geometric-shift tiled cyclic-convolution/Gaussian-period shell attack
on `H <= F_r^*` of order `d_L1 = 33473749824754599258488832 = 12*n1a*n1b*n2`,
recover `x` by exact algebra and verify `g^x=z` and `[x]P0=T`.

**Submitted score (V0d deterministic forced two-tile):**
`log2(W_det_cap) = 94.12251071880881`, outward exact rational
`94122511/1000000 = 94.122511`, where `W_det_cap = 2.1562494099093865e28`
target-group-operation equivalents under the live normalization `C=2000`
scalar AArch64 instruction-equivalents per G1 reference operation. Work is
`W = H + R/C` summed over eight active buckets; all work is charged once.
Forced solver compute is `R_solver_forced = 4.300123384613352e31 Ir`,
`R_total_forced = 4.312498677975896e31 Ir`, and charging worst-case
`V_cap+1` verifier/failure calls adds `1.4184287743240006e24 Ir` (including
per-hit `3*m_BSGS` target-target BSGS), giving
`R_total_det_cap = 4.312498819818773e31 Ir` and
`W_det_cap = 2.1562494099093865e28` (exact ratio `0.945320189990 W_base`).
The baseline expected-work number `W_base = 2.2809725559047785e28`
(`log2 = 94.20363574545225`, outward `23550909/250000`, solver
`R_solver = 4.547586283301029e31 Ir`) is retained only for reconciliation
with sim257; it is not the submitted score. No success-margin reserve is
included: the legacy `39/61` and `100/61` Markov reserves are invalid as
joint success guarantees and permanently excluded. Both prior accounting
cells are resolved and all cells are resolved.

## Target and algorithm (single canonical algorithm)

- Parameters: `u=-0xd201000000010000`, `r=u^4-u^2+1` (255-bit),
  `p=((u-1)^2/3)r+u` (381-bit, `p=3 mod 4`), curve `y^2=x^3+4`, generator
  `P0` of order `r`, `ord_r(p)=12`; `p,r` are Miller-Rabin probable primes.
  `n=d_L1/12=2789479152062883271540736`, `n1a=151209086550016`, `n1b=2`,
  `n2=9223913773`, planA prime `pA=52437899`, `m=2883584=2^18*11`, Rader
  length `N_red=2^27`, inner padded transform `P=2^31*3^2=19327352832`,
  `M0=8` frozen tiles, ten deterministic 86-bit CRT primes `q_j=k_jL+1`
  with `L=11148343533159579648`, and shell constants
  `eF=3.7869109054173484`, `eM=2.3782630978707258`.
- Gaussian periods: `T(a)=sum_{h in H} g^{ah} in F_p`; because `ord_r(p)=12`
  and `12|d|(r-1)`, `<p>` is the unique order-12 subgroup of `H`, so
  `T(a) in F_p` and `T(a)=T(b)` whenever `aH=bH`. A collision with distinct
  cosets is a global alias governed by P1 below.
- Geometric-shift list model: frozen entry `j` has exponent
  `c_F[j]=alpha_F+beta_F*omega^j`; target entry `j` has
  `c_T[j]=alpha_T+x*beta_T*omega^j`. The algorithm is the geometric-shift
  tiled cyclic-convolution/Kummer-folded shell attack, not an
  arithmetic-progression two-list/Newton scheme; the rejected AP narrative is
  absent from the proof, ledger and experiment except as a negative control.
- Per-tile pipeline: sparse-`xi` W4/Kummer leaf chain gives 12 normal
  coordinates (Frobenius is a cyclic shift; `mul12` 54 sparse / 75 generic
  Fp muls); plan12 DFT plus planA `n1a=pA*m` (Rader `N_red=2^27` and smooth
  `m=2^18*11` sub-transforms); phase2 `n1b=2` direct2/Bluestein-4 and inner
  folded cyclic convolution modulo `x^{n2}-betaroot` padded to `P`, with two
  forward and one inverse length-`P` NTT; phase34 inverse planA/plan12,
  10-prime Garner CRT, fold/twist, pack/hash and sorted scan/filter.
- Shell schedule: diagonal-first edges of `K_{R,R}` with `fNew=2` on
  diagonals and `0` on row/col edges; survival `S_m=exp(-D_eff/pairsNeed)`,
  `pairsNeed=r/d^3=1.3980265621808878`, stopping at `S_m<1e-14`, giving 12
  edged steps (stopping inside shell 3: shells 0-2 complete = 9 edges;
  edges 10-12 are 3 of 7 edges of shell 3; shell s adds 2s+1 edges), `tail=5.13075479629167e-15`, and per-tile witness expectation
  `lambda=d^3/r=0.7152939915819746`. These shell constants are
  work-averaging model quantities, not the success proof.

## Recovery, BSGS quotient, verification and edge cases

- Frozen-target recovery under the single canonical orientation
  `c_T[jT] = h*c_F[jF] mod r`: `eT = h*c_F[jF] mod r`, then
  `x_cand = (eT - alpha_T) * inv(beta_T*omega^{jT}) mod r`. The flipped
  convention `c_F = h'*c_T` has `h'=h^{-1}` and must never be mixed with `h`.
  Target-target recovery:
  `x_cand = (h*alpha2-alpha1) * inv(beta1*omega^{j1}-h*beta2*omega^{j2}) mod r`.
  Skip zero exponents and zero denominators.
- Quotient BSGS: since `ord_r(p)=12`, `p mod r=omega^{n*c}` with
  `gcd(c,12)=1`, and `H` is the disjoint union of `p^k*<omega>_{0..n-1}`
  for `k=0..11`. With `m_BSGS=ceil(sqrt(d/12))=1670173389821`, write the
  quotient index `j=t*m_BSGS+s` (`0<=t,s<m_BSGS`, `j<n`), so `h=p^k*omega^j`
  for a unique `k in {0..11}`. For candidate bases `B1=B2^h`, giant steps are
  `U_t=B1^{omega^{-t*m_BSGS}}` (exponentiation by public scalar, ~13 mul12
  each) and baby entries are `B2^{omega^s}`. Each giant step tests the 12
  inverse-Frobenius probes `U_t^{p^{-k}}` (`k=0..11`) against the baby table;
  a match at `(t,s,k)` yields the full `h=p^k*omega^{t*m_BSGS+s}` (not merely
  a coset). Post-hit lift testing after one lookup of `U_t` is insufficient:
  exact toy evidence recovers 49/588 elements (all `k=0`) and misses 539
  nonzero-lift elements, while 12-probe recovers 588/588. Under canonical
  `c_T=h*c_F`, `U_T=g^{c_T}=U_F^h`, so BSGS returns `h` directly (no
  inversion) and `eT=h*c_F mod r`; target-target `c1=h*c2` gives `U1=U2^h`
  and returns the same `h` directly. Because the baby-table base `U2` is
  candidate-specific, the table and both comb builds are rebuilt per candidate
  pair; the forced verifier bucket charges `3*m_BSGS` per hit (`m_BSGS` baby
  table + `2*m_BSGS` giant steps, reusing the 26.7 TB table buffer) plus
  per-candidate 12-probe accounting under `V_cap`: `bsgs_sort
  14*m_BSGS*128=2,992,950,714,559,232 Ir` + `comb_build=97,251,728,000 Ir` +
  `extra_probe 12*m_BSGS*128=2,565,386,326,765,056 Ir` =
  `5,558,434,293,052,288 Ir` per candidate, total extra
  `5.828446278382323e21 Ir` (log2 +1.95e-10 bit, outward score unchanged;
  memory unchanged). Baseline expected bucket retains `2*m_BSGS` context; a
  fixed-base transform remains an unbuilt residual. This resolves the rejected
  package's `sqrt(d)` vs `sqrt(d/12)` inconsistency; naive
  `ceil(sqrt d)=5785650337236` costs ~1.6 extra bits of RAM for no score gain.
- Final check and edge cases: accept only if `g^{x_cand}=z` and
  `[x_cand]P0=T`; reject wrong lifts and false hits and continue. `T=infinity`
  returns `x=0`; `z=1` returns `x=0`; `x=0` and `x=r-1` are explicit
  edge cases; zero `beta`/zero denominator candidates are skipped; wrong
  `h`/wrong scalar and false hash hits are rejected by exact
  `g^{x_cand}=z` and `[x_cand]P0=T`; no-match shell scans terminate without
  overflow; output is the canonical 32-byte big-endian scalar in `[0,r-1]`.
  Target-target two-tile recovery
  `x=(h*alpha2-alpha1)*inv(beta1*omega^{j1}-h*beta2*omega^{j2}) mod r` is
  exercised explicitly in the bounded toy tests. Setup/pairing transfer and final verification/encoding are
  charged in the preprocessing and output buckets.

## Success bound and reserve accounting

For two independent disjoint geometric-shift tiles, each evaluating
`T(alpha+x*beta*omega^j)` for `j=0..d-1`, exact finite-`r` first and
second moments give `E[W]=d^3(r-2)^2/(r-1)^3=0.7152939915819746`,
`E[W(W-1)] <= d^3(d^3-1)/(r-1)^2=0.511645494393274`, and Bonferroni
`p_bonf >= E[W]-E[W(W-1)]/2 = 0.45947124438533765`. Subtracting the
disclosed losses (zero entries `<=1.277e-51`, sampler abort `<=9.413e-66`,
global alias cap `C_global<=2^150` `<=1.303436e-6`, and keyed/full 176-bit
fingerprint false matches `<=0.011698481568`) yields the conservative
no-cap bound `p_cons >= 0.4477714593815478 > 0.39` (or
`p_vcap >= 0.4594712332275532 > 0.39` with bounded verifier cap
`V_cap=2^20`), conditional on P1, the hash premise, sampler/no-zero
handling, unbuilt production kernels and the work model.
The submitted deterministic schedule forces the disjoint two-tile
subroutine `(0,0),(1,1)` with `eF=4,eM=2`; every phase scales by at most
`4/3.7869109054173484=1.056269899109 <= 1.05627` (eM phases scale by
`2/2.3782630978707258=0.840949852`, twist by `6/(eF+eM)=0.973208542`).
Exact linear accounting gives `W_forced=2.1562493389879478e28`, ratio
`0.945320158897 W_base`; including worst-case `V_cap+1` verification gives
the submitted deterministic hard cap `W_det_cap=2.1562494099093865e28`,
score `94.122511` (outward `94122511/1000000`). The canonical-shell
expectation `eF/eM/M0=8` and its Poisson survival `p_s` remain UNPROVED and
are not used as the success proof. Hard-cap/two-trial alternatives (V1
`98.317135`/`98.051076`; two-trial `97.331657`/`97.259700`) are disclosed
for completeness and are not submitted.

## Inline ledger, memory and I/O

- Budgets (scalar AArch64 Ir): `I_MUL86=61`, `I_FP381_MUL=383`,
  `I_ADD86=I_SUB86=20`, `I_MEM128=2`, `I_LOOP_BFLY=8`, `I_FP381_ADD=24`,
  `I_LIMB_MUL=383/78`, `I_CRT_REC=5200`, `I_PACK=2800`, `I_SCAN=184`,
  `I_HASH_SIPHASH=432`, `I_IO_BYTE=1`, `I_VERIFY_COMB12=54*383=20682`.
- Sixteen solver phases (exact Fractions in the readable ledger parts linked by `ledger.json`): leaf
  `eF*n*I_leaf` (`I_leaf=285,578 Ir`), plan12, planA smooth-radix and Rader
  forward; phase2 inner-P (`I_innerP=121,269,475,344,378 Ir`) and outer
  direct2/Bluestein; inverse Rader/smooth/plan12, CRT, fold/modfold/twist,
  pack and scan. Rader call `I_Rader=671,376,545,970 Ir`; smooth-m forward
  `5,705,563,611 Ir`, inverse `5,916,065,243 Ir`; plan12 forward `2,798 Ir`,
  inverse `3,674 Ir`; direct2 forward `64 Ir`, inverse `186 Ir`. No global
  core-hour conversion and no unshipped workspace file is used.
- Eight active baseline buckets sum to `W_base` (the submitted forced
  schedule scales these to `W_det_cap`): `ntt_bluestein_rader`
  `2.084726105081e28`, `leaf_period_evaluation` `1.508352889654e27`,
  `crt_postprocess` `2.635402751757e26`, `codecs_hash_sort_io_transfers`
  `1.905713434043e26`, `preprocessing_setup_advice`
  `2.0819205156055867e13` (`R=4.1638410312111736e16 Ir`, includes sim257
  comb `2*2,114,168*23,000=97,251,728,000 Ir`, cold BSGS table/sort and
  `2^44 Ir` setup/pairing reserve),
  `verifier_bsgs_comb_online` `6.246789084427e12` (`R=1.249357816885e16`
  baseline context; forced target-target bucket uses `3*m_BSGS`, `R=1.874036725328e16`, plus per-candidate 12-probe extra `5.828446278382323e21 Ir`),
  `failures_amplification` `6.047419948238e6` (`R=1.209483989648e10`), and
  `output_verification` `1024.128` (`H=1024`, `R=256`). Campaign expected
  hash hits are `0.0139110335066994`; all-phase aligned I/O is
  `1.091970312164257e29 B` at `1 Ir/B`.
- Memory/advice (canonical sim238/sim257/sim278): aligned h176 total
  `70235774756060072681570515276/5 B = 1.4047154951212015e28 B`
  (`log2 93.504265`), aligned campaign
  `70235774756059614948658296256/5 B = 1.4047154951211923e28 B`, packed
  h176 M8 total `69398931010441207700108294476/5 B = 1.3879786202088242e28 B`,
  h160 M8 packed `1.3344206204892167e28 B`, h176 M7 packed
  `1.3055298922060456e28 B`; canonical storage formula
  `campaign_peak_B = M0*combined_tile_B + (work_B+trans_B)*d + 192` and
  `total_peak_B = campaign_peak_B + 91,546,582,443,804 B`; lowmem slot
  `202,926,103,006 B`, workspace `840,728,746,462 B`; verifier sort peak
  `53,446,782,826,208 B` and 10-worker aggregate RAM
  `64,823,808,206,668 B`; preprocessing `W=2.0819205156055867e13`
  (`R=41,638,410,312,111,736 Ir`, `log2 raw 44.2429802234`, rounded6
  `44.242980`, ceil6 `44.242981`; sim257 comb `97,251,728,000 Ir`) is
  charged once. Advice is **0 B** (`log2 0.0`); the arb14 comb table
  `1,217,574,720 B` (`2,113,845 x 576 B`, cold-built public-constant
  verifier table, not nonuniform advice) is included in peak memory and its
  construction is charged once.

## Evidence and reproduction

`l1_experiment.py` is a deterministic stdlib-only bounded experiment declared
in `submission.json`, split into a readable main plus shipped readable helper
modules `l1_part1.py` and `l1_part2.py` imported normally from the package
directory. It checks BLS12-381 parameters/curve/order, canonical
geometric-shift/shell equations and AP negative controls, all 10 Pocklington
certificates/root orders, the 16-phase inline Fraction ledger and 8-bucket
`W_base`/`W_det_cap`/outward rationals, sim257 comb term, forced
`eF=4/eM=2` phase scaling `4/eF<=1.05627`, exact geometric two-tile
Bonferroni moments/losses and `p_cons`/`p_vcap` above `0.39` with exact
lead-value digests, L1 thresholds and L56 diagnostic branches, exact
sensitivity rows, target-target/edge-case controls (identity, `x=0`,
`x=r-1`, zero beta/denominator, wrong `h`/scalar, false hash hit, no-match,
canonical 32-byte encoding), invalid-reserve exclusion, canonical memory
identities (aligned/packed totals, advice=0 B, cold-built comb table bytes,
preprocessing log2), and an end-to-end toy `um56` pipeline
(Fp2/Fp6/Fp12 sparse-`xi` tower, Kummer normal/dual, Gaussian periods,
geometric lists, mixed-radix NTT/Bluestein, >128-bit two-modulus CRT, codec
tamper/truncation rejection, sorted filter vs brute force, exact geometric
recovery with wrong-scalar and perturbed-false-hit rejection). It passes
**102/102 checks**, exit 0, ~1.3 s wall, 27,648 KiB peak RSS, 0 swaps.
The package verifies against `SHA256SUMS.txt`; an offline validator dry-run
on a fresh staged clone returns `ok=true` with 0 errors.

Reproduce from the candidate directory:

```sh
sha256sum -c SHA256SUMS.txt
printf '{"seed":20261234,"trials":64}' | nice -n 10 timeout 20 python3 l1_experiment.py
```

## Limits, heuristics and disclosed conditional premises

- **P1 alias premise:** `p381` does not divide `Ind(r381,d_L1)` is unproved;
  the claim uses the weaker explicit cap `C_global<=2^150` with expected false
  cross pairs `<=1.3034e-6`. Sensitivity: the conservative `>=0.39` bound
  survives caps up to `C_global<=2^165.4358` (`<=2^185.7018` with
  `V_cap=2^20`); beyond those thresholds the L1 `>=0.39` argument is lost,
  though exact final verification still rejects false candidates. No
  full-curve alias injectivity, production alias census or security claim is
  made.
- **Hash/codec premise:** a fresh-keyed 2-universal 176-bit fingerprint (or
  full-`T` storage) is assumed; expected hits are charged and verifier work
  is bounded by `V_cap=2^20` with final exact verification. The `>=0.39`
  bound tolerates `h>=173.430` bits conservatively (`h>=153.430` with
  `V_cap=2^20`). Deterministic unkeyed truncation without this premise is
  not claimed sufficient.
- **Unbuilt kernels and model-relative items:** full-`P` inner NTT, full
  Rader, outer `n1b=2` direct2/Bluestein-4 at production call counts,
  mixed `m=2^18*11` full-scale calls, production 10-prime leaf/DFT12/CRT
  chain, IMSH/SHD1 streaming codec/keyed fingerprint, full `1.67e12`-entry
  verifier table/comb and full-slot 9-pass streaming I/O engine are unbuilt;
  their budgets are analytic/compiled-kernel extrapolations. `p,r` are
  Miller-Rabin probable; the 10 CRT primes have Pocklington/root checks.
- **Heuristics:** canonical-shell `eF/eM`, `S_m`, `tail` and `M0=8`
  expected-work quantities are model-relative with bounded toy support only
  and their Poisson survival `p_s` is UNPROVED; they are not used as the
  success theorem (the conditional forced two-tile Bonferroni bound is).
  Toy/model checks validate only their declared bounded scope, not production
  cost or production success. The L56 weighted-period fallback is withdrawn
  and not claimed.
- This note claims no acceptance, no proof of production performance, no
  BLS12-381 break or security failure and no `<=2^60` algorithm claim.
