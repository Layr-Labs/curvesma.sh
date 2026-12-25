# BLS12-381 G1 plain ECDLP: geometric-shift forced two-tile candidate (L1 `lowmem_n1b2`, V0d)

Self-contained candidate note for the live track `bls12-381-g1-ecdlp-plain`.
All equations, parameter values, exact Fractions and bounded checks needed to
evaluate the claim are in `proof.md`, `ledger.json`, `l1_experiment.py`,
`submission.json`, `README.md`, `note_body.md`, `reviewer_objections.md` and
`SHA256SUMS.txt` (no unshipped workspace path or external pin chain). Labels:
exact integer/Fraction identities, operation counts, compiled-kernel scalar
AArch64 budgets, exact geometric two-tile moments, exact memory/preprocessing/
advice identities and bounded toy `um56` checks are proven outside Lean (not
kernel-checked); forced two-tile linear phase scaling, kernel extrapolation,
IMSH/IO and verifier models are model-relative; production kernels are
unbuilt; the P1 alias and hash premises are disclosed conditional premises.
No BLS12-381 break, security, practical-production, cloud-rental or `<=2^60`
claim is made.

## Claim

Given only `T=[x]P0` in BLS12-381 G1 with uniform `x in [0,r-1]` (identity
returns `x=0`), transfer the DLP to `GT` via the public pairing `z=e(T,Q0)`,
run the geometric-shift tiled cyclic-convolution/Gaussian-period attack on
`H <= F_r^*` of order `d_L1 = 33473749824754599258488832 = 12*n1a*n1b*n2`,
recover `x` by exact algebra and verify `g^x=z` and `[x]P0=T`.

**Submitted score (V0d deterministic forced two-tile):**
`log2(W_det_cap) = 94.12251071880881`, outward exact rational
`94122511/1000000 = 94.122511` (reduced), where
`W_det_cap = 2.1562494099093865e28` target-group-operation equivalents under
the live normalization `C=2000` scalar AArch64 instruction-equivalents per G1
reference operation. The forced schedule uses disjoint edges `(0,0),(1,1)` on
two independent geometric-shift tiles (`eF=4` fresh vertices, `eM=2` edges),
with exact deterministic phase work and worst-case `V_cap=2^20`
verifier/failure work charged. There is no success-margin reserve, no gate and
no expected-work dependence in the forced schedule. The legacy `39/61` and
`100/61` Markov reserve is invalid as a joint success guarantee and is
permanently excluded; the old `(100/61)W_base` total is withdrawn.

The base shell-model inline ledger (for scaling and reference only) has
`R_solver = 4.547586283301029e31 Ir` and
`W_base = 2.2809725559047785e28` (score `94.20363574545225`, outward
`23550909/250000=94.203636`), with sim257 comb term
`2*2,114,168*23,000=97,251,728,000 Ir`. Exact forced substitution gives
`R_solver_forced = 4.300123384613352e31 Ir`,
`R_total_forced = 4.312498677975896e31 Ir`,
`W_forced = 2.1562493389879478e28` (`0.945320158897 W_base`); charging
worst-case `V_cap+1` verifier/failure calls adds `1.4184287743240006e24 Ir`
(including per-hit `3*m_BSGS` target-target BSGS and the 12-probe
per-candidate delta `5.828446278382323e21 Ir` for baby-table sort, two comb
rebuilds and 12 inverse-Frobenius hash probes per giant step), giving
`R_total_det_cap = 4.3124988198187729e31 Ir` and
`W_det_cap = 2.1562494099093865e28` (`0.945320189990 W_base`).

## Target and algorithm

- Parameters: `u=-0xd201000000010000`, `r=u^4-u^2+1` (255-bit),
  `p=((u-1)^2/3)r+u` (381-bit, `p=3 mod 4`), curve `y^2=x^3+4`, generator
  `P0` of order `r`, `ord_r(p)=12`; `p,r` are Miller-Rabin probable primes.
  `n=d_L1/12=2789479152062883271540736`, `n1a=151209086550016`, `n1b=2`,
  `n2=9223913773`, planA prime `pA=52437899`, `m=2883584=2^18*11`, Rader
  length `N_red=2^27=134217728`, inner padded transform
  `P=2^31*3^2=19327352832`, `M0=8` frozen tiles, ten deterministic 86-bit
  CRT primes `q_j=k_jL+1` with `L=11148343533159579648`.
- Gaussian periods: `T(a)=sum_{h in H} g^{ah} in F_p`; because `ord_r(p)=12`
  and `12|d|(r-1)`, `<p>` is the unique order-12 subgroup of `H`, so
  `T(a) in F_p` and `T(a)=T(b)` whenever `aH=bH`. A collision with distinct
  cosets is a global alias governed by P1 below.
- Geometric-shift lists: frozen entry `j` has exponent
  `c_F[j]=alpha_F+beta_F*omega^j`; target entry `j` has
  `c_T[j]=alpha_T+x*beta_T*omega^j`. The algorithm is the geometric-shift
  tiled cyclic-convolution/Kummer-folded attack, not an arithmetic-progression
  two-list/Newton scheme; the rejected AP narrative is absent except as a
  negative control.
- Per-tile pipeline: sparse-`xi` W4/Kummer leaf chain gives 12 normal
  coordinates (`mul12` 54 sparse / 75 generic Fp muls); plan12 DFT plus planA
  `n1a=pA*m` (Rader `N_red=2^27` and smooth `m=2^18*11` sub-transforms);
  phase2 `n1b=2` direct2/Bluestein-4 and inner folded cyclic convolution
  modulo `x^{n2}-betaroot` padded to `P`, with two forward and one inverse
  length-`P` NTT; phase34 inverse planA/plan12, 10-prime Garner CRT,
  fold/twist, pack/hash and sorted scan/filter.
- Shell schedule (CONDITIONAL/model-relative, canonical shell `p_s` UNPROVED):
  diagonal-first edges of `K_{R,R}` give
  `pairsNeed=r/d^3=1.3980265621808878`, base shell
  `eF=3.7869109054173484`, `eM=2.3782630978707258`, 12 edged steps (inside KRR shell 3: shells 0..2 complete = 9 edges, edges 10..12 are 3 of 7 edges of shell 3; shell s adds 2s+1 edges) and
  `tail=5.13075479629167e-15`, with `lambda=d^3/r=0.7152939915819746` and
  `M0*lambda=5.722351932655797`. V0d does not rely on shell survival for
  success; it forces two disjoint tiles so the exact finite-`r` two-tile bound
  applies directly. The forced `eF=4` is `4/eF=1.056269899109 <= 1.05627` and
  forced `eM=2` is `2/eM=0.840949852` of the base shell; twist ratio is
  `6/(eF+eM)=0.973208542`.

## Recovery and BSGS

Single orientation convention `c_T[jT]=h*c_F[jF]`, i.e.
`alpha_T+x*beta_T*omega^{jT}=h*(alpha_F+beta_F*omega^{jF}) mod r`. On a
collision set `eT = h*c_F[jF] mod r` (NOT `c_F*h^{-1}`); if `eT=0` or
denominator `beta_T*omega^{jT}=0 mod r`, skip; otherwise
`x_cand = (eT-alpha_T)*inverse(beta_T*omega^{jT}) mod r`. For target-target
collisions `alpha1+x*beta1*omega^{j1}=h*(alpha2+x*beta2*omega^{j2}) mod r`
(same `c1=h*c2` orientation),
`x_cand=(h*alpha2-alpha1)*inverse(beta1*omega^{j1}-h*beta2*omega^{j2}) mod r`,
skipping zero denominator. Accept only if `g^x=z` AND `[x]P0=T` AND
`0<=x<r`; `h^{-1}` is never fed into the main formula. Since `H` is cyclic
of order `d=12n` and `p mod r` generates its unique order-12 subgroup,
`H = disjoint_union_{k=0..11} p^k*<omega>_{0..n-1}`. Write `j=t*m_BSGS+s`
with `m_BSGS=ceil(sqrt(d/12))=1670173389821`, so `h=p^k*omega^j` uniquely.
For `B1=B2^h`, each giant step `U_t=B1^{omega^{-t*m_BSGS}}` tests the 12
inverse-Frobenius probes `U_t^{p^{-k}}` (`k=0..11`) against the baby table
`{B2^{omega^s}}`; a match `(t,s,k)` yields the full
`h=p^k*omega^{t*m_BSGS+s}`. Testing the 12 lifts only after a single
unfrobenius lookup misses all 11 nonzero `k` lifts; the bounded toy check
recovers all 336 elements with 12 probes versus 28/336 with one lookup. This
is not the naive `ceil(sqrt d)=5785650337236` (which adds ~1.6 bits RAM for
no meaningful score gain). For the frozen-target route with `c_T=h*c_F`, set
`V=g^{alpha_T}*z^{beta_T*omega^{jT}}=g^{c_T}` and
`W=V^{c_F^{-1}}=g^{h}`; fixed-base quotient BSGS on `W` recovers `h` directly
in `H` (no inversion), then `eT=h*c_F` and
`x_cand=(eT-alpha_T)*(beta_T*omega^{jT})^{-1} mod r`. Target-target collisions
satisfy `U1=g^{c1}=U2^h`, `U2=g^{c2}`; quotient BSGS with candidate base `U2`
returns `h` directly in `H` (no inversion, no `h=hh^{-1}`) and feeds the
two-tile formula in the same orientation. Because `U2` varies per candidate,
the forced target-target verifier bucket charges a per-candidate baby table
`m_BSGS` plus `2*m_BSGS` giant steps = `3*m_BSGS*13 mul12*54 Fp*383 Ir` per
hit (`9.370183626640e12 W`), while the baseline expected bucket keeps the
frozen-target `2*m_BSGS` formula; deterministic cap headroom additionally
charges per-candidate baby-table sort `14*m_BSGS*128`, two comb rebuilds and
`12*m_BSGS*128` probe hash bandwidth, exact delta `5.828446278382323e21 Ir`
(`+1.949836e-10` bit, outward score unchanged). False hits, wrong lifts, wrong `h` and wrong
signs are rejected by exact final verification; `T=infinity` and `z=1` return
`x=0`; `x=0` and `x=r-1` are explicit edge cases; zero beta/zero denominator
candidates are skipped; `V_cap=2^20` overflow aborts explicitly; no-match
terminates without overflow; shell context overflow if `S_m>=1e-14` at
`max_shell` is explicit failure (`max_shell=3` overflows, `max_shell=4`
reaches the 12 edged steps inside shell 3); output is the canonical 32-byte
big-endian scalar in `[0,r-1]`.

## Success proof (conditional exact arithmetic)

For two independent disjoint geometric-shift tiles over uniform nonzero
`alpha,beta,gamma,delta in F_r`, fixed `x!=0`, zero records skipped:
`E[W]=d^3(r-2)^2/(r-1)^3=0.7152939915819746` and
`E[W(W-1)]<=d^3(d^3-1)/(r-1)^2=0.511645494393274`, so Bonferroni gives
`p_bonf >= 0.45947124438533765`. Losses: zero entries `<=1.277e-51`,
sampler abort `<=9.413e-66`, alias pairs at `K=2^150` `<=1.303436e-6`,
176-bit hash false matches `<=0.011698481568`.
Conservative no-cap bound: `p_cons=0.4477714593815478 > 0.39`. With
deterministic verifier cap `V_cap=2^20`, the false-hit budget gives
`p_vcap=0.4594712332275532 > 0.39`. These are conditional on P1 alias cap
`C_global<=2^150`, fresh-keyed 2-universal 176-bit hash (or full-`T` storage),
sampler/no-zero handling, unbuilt kernels and the linear work model.
Sensitivity: conservative bound holds for `K_alias<=2^165.4358` (exact
`K_max_cons` log2=`165.4357819372`) and `K_alias<=2^185.7018` with
`V_cap=2^20` (`K_max_vcap` log2=`185.7018081558`); minimum hash widths at
`K_alias=2^150` are `h>=174` bits conservative and `h>=154` bits with
`V_cap=2^20`. Exact Fraction rows
`K=0`, `K=2^150`, `K=2^160` and hash full `T`/`192`/`176`/`160`/`128` are
shipped in `ledger.json.sensitivity_and_fallback`. If P1 fails beyond the cap
or hash width falls below threshold the L1 `>=0.39` guarantee is lost
(correctness remains via exact verification). The L56 arithmetic-progression
diagnostic (`M56=128089814694647711727204020`, `p_bonf_AP=0.459529875`) is
withdrawn from this candidate and retained only as a negative/sensitivity
check (`h=176` no-cap `0.278361688` FAIL; `h=176+V_cap=2^20` `0.449658594`
PASS; `h=178` no-cap `0.406834497` PASS).

## Inline ledger, memory, preprocessing, advice and I/O

All work derives from explicit operation counts times scalar AArch64 budgets
(`I_MUL86=61`, `I_FP381_MUL=383`, `I_ADD86=20`, `I_SUB86=20`,
`I_FP381_ADD=24`, `I_MEM128=2`, `I_LOOP_BFLY=8`, `I_CRT_REC=5200`,
`I_PACK=2800`, `I_SCAN=184`, `I_HASH_SIPHASH=432`, `I_IO_BYTE=1`,
`I_VERIFY_COMB12=54*383=20682`). The 16 phases and 8 base buckets are exact
Fractions in `ledger.json` and independently recomputed by `l1_experiment.py`.
Eight active baseline buckets sum to `W_base = 2.2809725559047785e28`; forced
`eF=4,eM=2` scaling, worst-case `V_cap` headroom and the 12-probe
per-candidate cost delta `5.828446278382323e21 Ir` give
`W_det_cap = 2.1562494099093865e28`, `log2(W_det_cap)=94.12251071880881`.
The baseline verifier bucket keeps the frozen-target fixed-base `2*m_BSGS`
charge; the forced target-target verifier bucket charges a per-candidate baby
table `m_BSGS` plus `2*m_BSGS` giant steps = `3*m_BSGS` per hit
(`9.370183626640e12 W`, `1.874036725328e16 Ir`).

- **Preprocessing/advice:** cold-start preprocessing
  `W=2.0819205156055867e13` (`4.1638410312111736e16 Ir` = exact
  `41,638,410,312,111,736 Ir / 2000`; `log2 raw=44.2429802234`, rounded6
  `44.242980`, ceil6 `44.242981`) is included once in both `W_base` and the
  forced schedule; cold-start/preprocessing is charged, not amortized.
  Nonuniform advice is `0 B` (`log2=0.0`): no target/secret/search-derived
  advice, embedded answer or period table is used. The arb14 13-mul
  column-comb table `1,217,574,720 B` (`2,113,845` entries x `576 B`;
  `log2 raw=30.181363`, `ceil6=30.181364`) is a cold-built public-constant
  verifier table included in peak memory, and its construction
  `2*2,114,168*23,000=97,251,728,000 Ir` (sim257) is charged once in
  preprocessing. Preprocessing also includes `2^44 Ir` parameter/q/root/plan
  and pairing/setup reserve, cold BSGS table build and 14-pass sort.
- **Peak memory (canonical ledger-accounting model):** aligned h176 total
  `70235774756060072681570515276/5 B = 1.4047154951212015e28 B`
  (`log2 raw=93.5042646198`, `ceil6=93.504265`), comprising aligned campaign
  `70235774756059614948658296256/5 B = 1.4047154951211923e28 B` plus fixed
  overhead `91,546,582,443,804 B = 26,724,008,589,072 + 10*1,137,702,538,046
  + 53,445,548,474,272`; packed h176 M8 total
  `69398931010441207700108294476/5 B = 1.3879786202088242e28 B`
  (ceil6 `93.486973`); h160 M8 packed
  `66721031024460839759429187916/5 B = 1.3344206204892167e28 B`
  (ceil6 `93.430201`); h176 M7 packed campaign
  `65276494610302281720451047296/5 B = 1.3055298922060456e28 B`; M0=0
  working floor `7.283887961866601e27 B`. Canonical formulas:
  `campaign_peak_B = M0*combined_tile_B + (work_B + trans_B)*d + 192` and
  `total_peak_B = campaign_peak_B + overhead_B`, with `M0=8`, h176
  `combined_tile_B = 824,487,280,027,693,649,349,005,632 B` (`IMSH tile
  824,487,280,027,693,649,349,005,440 B + 4-limb SHD1 sidecar 192 B`),
  aligned `work+trans = 1113/5 B/d`, packed `work+trans = 1088/5 B/d`,
  `trans_B = (13/5) B/d`; h176/s64/j85 IMSH record `197 bits = 24.625 B`.
- **Slot, workspace, verifier and aggregate RAM:** slot
  `202,926,103,006 B`; u128 slot `295,165,240,736 B`; workspace
  `840,728,746,462 B`; verifier sorted table `26,722,774,237,136 B`; sort
  double buffer `53,445,548,474,272 B`; per-node verifier sort peak
  `53,446,782,826,208 B` (`log2=45.603169`); ten dense-u128 prime workers
  `1,137,702,538,046 B` each; ten-worker aggregate RAM
  `64,823,808,206,668 B` (`log2=45.881590`); worker packed RAM
  `847,792,245,566 B`.
- **I/O:** all-phase IMSH-aware M8 aligned campaign I/O
  `1.091970312164257e29 B` (`109,197,031,216.4257 EB`) charged at `1 Ir/B`.

The bounded experiment passes **100/100 checks** deterministic at
`seed=20261234, trials=64`, exit 0, ~1.3 s wall, 27,648 KiB peak RSS, 0 swaps
(parameter/curve/Pocklington checks, inline ledger, V0d forced cap, exact
Fraction two-tile success bounds, canonical memory/preprocessing/advice
identities, canonical `c_T=h*c_F` BSGS direct-`h` orientation, exhaustive
12-probe toy BSGS recovery (all 336 lifts vs 28/336 single lookup),
target-target `3*m_BSGS`/edge-case controls and toy `um56` pipeline with
AP-formula and real truncated-hash false-positive negative controls). Reproduce from the package
directory with `sha256sum -c SHA256SUMS.txt` and
`printf '{"seed":20261234,"trials":64}' | nice -n 10 timeout 20 python3 l1_experiment.py`.

## Limits

Unbuilt production full-P inner NTT, full Rader, outer `n1b=2`, mixed
`m=2^18*11`, production leaf/CRT/codec/streaming I/O, full verifier
BSGS/comb engines and the 12 inverse-Frobenius probe/table-rebuild engine; analytic instruction/IO budgets; `p,r` Miller-Rabin
probable primes; forced scaling assumes linear phase formulas and unchanged
memory schedule; canonical shell `p_s`, `S_m` and `tail` are unproved
model-relative context; P1 and keyed-hash premises conditional; no production
solve, cloud-rental, BLS12-381 break/security, practical-production or
`<=2^60` claim.
