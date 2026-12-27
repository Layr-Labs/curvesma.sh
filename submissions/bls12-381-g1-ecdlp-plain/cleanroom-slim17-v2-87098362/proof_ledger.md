# Cost ledger, kernel correctness, table geometry, and evidence derivation

**Scope and labels.** This included companion is a self-contained derivation of every cost bucket, rate pin, table geometry, guard term, and evidence check used by the slim17 clean-room resubmission package v2 (pending final independent audit). It is included together with `proof.md`, `proof_algo.md`, `kernel_audit.json`, `audit_derivations.py`, the JSON data, ledger code, verifier/evidence harness and payload; no external report or raw log is required as evidence. It addresses rejection defect 3 (unexplained buckets/pins/rates/tables/ABI) without making a submission or public-acceptance claim.

Labels: exact integer/Fraction/Decimal identities verified by included `audit_derivations.py` and the package verifier are **PROVEN outside Lean at the tested/model scope**; static and emulated instruction counts are **MEASURED** (instruction-faithful scalar AArch64 + LS64 emulation for w48/w43, not silicon timing); public profile assumptions, H-SC `eta=497/500`, NTT17 tag substitution, refined preproc pin, and acceptance are **CONDITIONAL/model-relative**; no Lean theorem, full-curve, BLS/security, or `<=2^60` claim is made.

Reproduce the local checks from the included package directory with:

```bash
cd package
nice -n 10 timeout 30 env PYTHONDONTWRITEBYTECODE=1 python3 -I -B verify_package.py
nice -n 10 timeout 30 env PYTHONDONTWRITEBYTECODE=1 python3 -I -B audit_derivations.py
printf '%s\n' '{"quick":false,"mode":"default"}' | nice -n 10 timeout 30 env PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```

Every identity below is replayed by included `audit_derivations.py`; file sizes/hashes are in `files.txt`/`encoding_audit.json`.

---

## 1. Geometry and parameter meanings

The BLS12-381 field/scalar parameters are `p_hex` and `r_hex` in `data_core.json:constants`, with `p=0x1a0111ea...aaab` (381 bits) and `r=0x73eda753...00000001`. The attack geometry is fixed by `K=12`, `N1=2^30`, `N2=856104967040627`, `P_len=3*2^49=1688849860263936`, and `P_proc=2^32`. `Geometry.__init__` (`ledger.py:51-66`) forms:

- `d = K*N1*N2 = 11,030,828,506,147,952,605,003,776`.
- `N = K*N1*P_len = 21,760,664,753,063,325,144,711,168`.
- `nk4 = N2 - 3*2^48 = 11,680,036,908,659`; `nk3 = 2^48 - nk4 = 269,794,939,801,997`. The 3-input/4-input product split is `d3 = K*N1*3*nk3 = 10,428,843,987,682,792,474,411,008`, `d4 = K*N1*4*nk4 = 601,984,518,465,160,130,592,768` (`d3+d4=d`), and `N3=K*N1*6*nk3 = 20,857,687,975,365,584,948,822,016`, `N4=902,976,777,697,740,195,889,152` (`N3+N4=N`). These counts enter the fwd12/dft6_3in/dft6_4in terms.
- `surv_cols = 2*P_len - 3*N2 + 2 = 809,384,819,405,993`; `D_SURV = d*surv_cols // N2 = 10,428,843,987,682,818,244,214,784`; `D_INS = D_SURV*17 // 16 = 11,080,646,736,912,994,384,478,208`. `D_INS` is the surviving-pair count after the 17/16 Chebyshev insertion/guard factor.
- `n_orb = d/12 = 919,235,708,845,662,717,083,648`; splits `d_u=d/4`, `d_t=3d/4`, `d3_u/d3_t`, `d4_u/d4_t`, and `N_half=N/2` are in `Geometry.sizes()`.

`M_g1=42` is the primary edge count, `n_fb=2` fallback blocks contribute `7` stages each, so `M_max=56`; `G1_EDGES=42`, `TAIL_END=56`. `C_ref=2000` is the denominator of the score `log2(T/C_ref)`. `ir_gate=16`, `setup_ir=200,000,000`, `emit2_best=25`, `emit2_v80=27` are pinned model constants; `chain_bucket_target_v80=689,843,056,948,169,267,727,305,652` is the v80 primary-chain bucket used to calibrate the scan term (Section 4). `constants.scan76` (`num/den = 959224469595794380480541118874306279801964802333 / 604462909807314587353088` ~ `1.586903768672e24` Ir) is a retained v80 provenance value that the package does **not** read on its primary path; the active scan rate is calibrated as in Section 4. `constants.rates.kcm_1v_ir=4606` is likewise the legacy v80 Kummer per-orbit provenance pin, retained for provenance; the candidate ledger uses the measured KCM step value `4516` instead.

The DAG/schedule data are:
- `schedule_opt2`: ten prime rows of NTT tag tuples (keys `bo1_u, bo2_u, bo1_t, bo2_t, bp1_u, bp2a_u, bp2b_u, bp2b_u_bot, bp1_t, bp2a_t, bp2b_t, bp2b_t_bot, ip2a_ct, ip1_ct, ip1_ct_bot, io2, io1, io1_bot`), and `sched_opt9_diff`: nine lane-3 `ct_bar -> ct_nb_p/m` substitutions (`modA/opt9`). `ledger.py:78-89` builds both the base and opt9 schedule and asserts each diff lane matches before substitution.
- `v65_edges_labels`: 42 ordered primary edges over labels 0..15. `candidate_v2` contains 16 coordinate nodes `[id,[exponents],op,parents]` and `active_node_map` (label -> node id) for the "full42 V65 / pool2 cheap coordinates" realization. Edge order determines first-use survival and checkpoint lifetimes; node parentage determines leaf sqr/mul weights.

---

## 2. Kernels: algorithm, correctness, range checks, and measured instruction owners

All kernels are scalar AArch64 (no FP/SIMD; x18 forbidden), using canonical `<p` inputs and little-endian 6x64-bit limbs. Static counts are `objdump` counts of the production symbols; dynamic counts are instruction-faithful emulator trace counts with virtual 64-B-row tables (the host has no FEAT_LS64 hardware for w48/w43).

### 2.1 Field multiplication (`field_mul_mont=394`)

Included static-count summary (`kernel_audit.json`) records `fp_mont_mul=394`: 144 mul-class (72 `mul` + 72 `umulh`), 219 add-class (120 `adds`+71 `adc`+71 `adcs`+5 `sbcs`+1 `subs`+1 `cmp`), 28 load/store (`ldp15`,`ldr1`,`stp12`), 1 `adr`, 1 `b.cc`, 1 `ret`; `fp_mont_mul_ct=396` adds 6 `csel` and uses 3 fewer stores. The 6x64 CIOS column scan uses `n0'=0x89f3fffcfffcfffd` with six 64-bit `p` limbs; `p*n0' = -1 mod 2^64`. The included range/static summary and replay checks `R=2^384=2^(6*64)`, `3p<R`, `9p<R`, the lazy-input upper bound `9p^2+(R-1)p < 2pR` (so `Q<2p` for inputs `<=3p`) and canonical bound `p^2+(R-1)p<2pR`; one final conditional subtract yields canonical `<p`. Package `ledger.py` uses `field=394` in the refined preproc scaling (replacing the 399 reference), and `data_core.candidate_rates` uses `field394` as the clean-room pin. Native/emulated correctness tests are summarized in `kernel_audit.json`; the kernel is not a formal scalar lower bound.

### 2.2 Tower and leaf kernel (`leaf16_eval5_red384_w48`)

The tower is `Fp2=Fp[i]/(i^2+1)`, `Fp6=Fp2[v]/(v^3-(1+i))`, `Fp12=Fp6[w]/(w^2-v)`; the leaf uses the zero-shift eval5 multiplication at points `{0,1,-1,i,inf}`: three `Fp6` products (five `Fp2` muls each), Karatsuba/linear glue, 45 signed centered `Fp` products and 12 RED384 table reductions. Correctness evidence:
- Included range proof (`kernel_audit.json`): the extracted 12x12x12 bilinear tensor equals the clean-room reference `4*Fp12` product on all 144 basis pairs; product count 45, reduction count 12; all block contributions and exact 4096-corner bound are `<=18P^2`, with `2^765 < 18*P^2 < 2^766` (bit length 766; the conservative 2^767 ceiling also holds), and raw operand magnitude `<4P<2^383`.
- Included range/static summary (`kernel_audit.json`; PASS, 0 bad) records tests: `12x` 20,000; centered-add 100,081; CMQ bucket 12,851; fast compare 20,039; q-estimate 303,080 (max q_est 511); sign-extended term 20,010; signed RED 20,000; `18*P^2 < 2^766` verified.
- Emulated/static summary (`kernel_audit.json`): native w8 17/17 and 321 w48 emulated vectors all match the canonical reference and native w8; range checks pass on all 321; adv67 exact 67/67 (max 14,483, min 14,150). Output is canonical 12 Fp coordinates (`0<=x<p`).

Worst observed leaf rate is **14,486 Ir** at global vector index 278, name `v257` (included `kernel_audit.json` emulation/static summary). Owner and class decomposition from that trace (sum = 14,486):
`leaf16_eval5_red384_w48 = 14,486` (single production symbol; helpers are inlined). Classes: mul-class 3,240 (`mul`1620 + `umulh`1620), add-class 8,384, logic/select/move 762, load/store 1,719, branch 233, adr 3, other 144, ret 1. Top mnemonics: `adcs`3104, `adds`1822, `mul`1620, `umulh`1620, `sbcs`1431, `adc`1125, `ldp`603, `ld64b`494, `stp`452, `add`452, `cset`405, `extr`243, `sub`213, `subs`189, `st64b`162, `ubfx`144, `tbz`102. The leaf16/leaf17 shave removed 45 call/ret pairs and inlined the 12 RED calls, so the remaining cost is body + linear glue + inlined RED; the standalone RED helper is not called in this path. `leaf17` raw suite: 321-vec avg 14,271.5333 (pinned avg 14,272), adv67 max 14,483, std6 max 14,384, min 13,721.

### 2.3 Cyclotomic squaring (`cyclo16_sqr_w48`, 7,178 observed max)

`cyclo16_sqr_w48` evaluates the Granger-Scott cyclotomic square in the `Phi12` domain with 18 Fp multiplications (helpers `lz_l6_mul12_c17{,_ls64,_sa,_sa_ls64}`) and 12 split-RED folds; it is the split-RED variant (128 PiB table geometry below) with rare-p/qreduce branch retained. Exact tests: native w8 44/44 PASS; w48 8/8 vectors (`unity,GT,GT_sq,GT_cube,GT_frob1,GT_frob2,phi12_a,phi12_b`) bit-exact vs `f12_mul` and native w8, all canonical `<p`; outside-Phi12 domain is host-predicate only and retains the disclosed 2/3 mismatch residual. Standard five-vector max is **7,148** (`GT`), extra `GT_frob2` max is **7,178** (conservative package max); avg 7,097.0.

Owner/class decomposition of the 7,178 max (included `kernel_audit.json` summary, cyclo `GT_frob2`):
`cyclo16_sqr_w48` 3,725 + `lz_l6_mul12_c17` 543 + `_ls64` 1,080 + `_sa` 618 + `_sa_ls64` 1,212 = 7,178.
Classes: add-class 3,728; mul-class 1,320; load/store 1,317; logic/select/move 606; branch 102; other 72; adr 14; ret 19 (sum 7,178). The standard `GT` 7,148 breakdown is body 3,707, plain helper 543, `_ls64` 1,080, `_sa` 606, `_sa_ls64` 1,212; the extra 30 Ir at `GT_frob2` are body/address/branch forms (3,725 vs 3,707) and `_sa` 618 vs 606.

### 2.4 WSD6, CMQ10-48b and fused KCM (`kcm16_wsd6_cmq_w48`)

`wsd16_kummer_w48` implements the Kummer-L5 trace/linear map with six scalar linear forms decomposed over three big constants `B[0..2]` and small coefficients; each scalar multiplication is an add-only 3-table WSD6 lookup with 43-bit chunks over the 384-bit domain: eight full 43-bit chunks plus one 40-bit top chunk. The emitted rows are 64 B (`6` limbs + 2 zero pads), `ld64b` aligned; geometry `3*(8*2^43+2^40)` rows. `kcm16_wsd6_cmq_w48` fuses WSD6 output formation with CMQ10-48b: canonical `y<p` is split into 7 full 48-bit chunks plus a 45-bit top chunk (381 bits), rows are 128 B containing ten 64-bit residues modulo the ten CRT primes `q_s=c_s*3*2^49+1` (from the included `data_core.json` prime list `prime_c`), and `qreduce`/rare-p canonicalization emits centered CRT residues. The WSD/KCM kernels are x18-free; `wsd` outputs canonical `<p`, while KCM outputs centered `int64` residues modulo the ten `q_s` (the `w48z` zero-canon variant outputs raw nonnegative sums `0<=v<8q`).

Correctness/range evidence (included `kernel_audit.json`, PASS):
- WSD form absolute coefficient sum 34, row absolute bound term sum 42; `bad_bounds=false`, `bounds_ok=true`;
- KCM `max_9q = 4,529,495,325,227,876,361 < 2^63`; q-estimate checks 123,584 with max 511 and max error 1, 0 bad; rare-p compare checks 120,013, 0 bad; CMQ bucket checks 62,160, 0 bad;
- exact native w8 44/44 PASS; w48 emulation exact vs `kummer_map_fp12`/`cmq_canon_ref` on all sampled vectors, matches native w8; `geom_w8_rows=12,064`; w48 geometry `rows=2,005,509,209,063,424`, bytes `256,705,178,760,118,272`.

**KCM worst-case bound is UNPROVEN (explicit disclosure).** The package conservatively pins **4516 Ir** as the observed max over **157 y-vectors** (29 adversarial + 64 + 64 broader sweep vectors): base-5 KCM17 max 4,434; task-designated `y=(P-1,0,...)` 4,440; adversarial29 max 4,501 (`y_all_Pm1`, avg 4,412.5172); broader sweeps max **4,516** at `sw11` (and 4,514 at `sw1`). The 4,516 owner is solely `kcm16_wsd6_cmq_w48`; classes: add 2,767, load/store 725, logic/select/move 669, branch 158, other 132, mul-class 36, adr 28, ret 1 (sum 4,516); top mnemonics `add`1425, `adcs`540, `sbcs`363, `extr`292, `ldp`291, `ld64b`275. Because the rare-p/qreduce branch depends on input top limbs, no exhaustive branch-count upper bound is proved; true worst case may exceed 4,516. Under the primary ledger the margin to the public top exact UB `87.100177332802` is `-1.816182 mbit`; the derivative of `total_ir` per KCM unit is `p_gate*n_orb*eF ~ 2.426331568244e24` Ir, so the margin crosses zero near **KCM 4,688.01 Ir** (integer 4,689 erases it). This residual is disclosed in `proof.md`, `kernels.json`, `NOTICE`, and `submission.json`; `4516` is a measured pin, not a proved bound.

### 2.5 NTT17 and 64-byte ABI

`ntt_e6.s` contains four production symbols `radix8_e6_fwd`, `radix8_e6_inv`, `radix8_e6_untw_fwd`, `radix8_e6_untw_inv`, compacted with exactly four `.rept` macros and byte-identical expansion to the pinned NTT17 source. The ABI is explicit: the in-place buffer pointer in `x0` and the twiddle-table block pointer in `x3` must be **64-byte aligned**, because `ld64b` reads 64-byte blocks. This is stated in `ntt_e6.s` comments, `kernels.json:ntt_abi`, and `proof.md`. NTT17 exact tag-aware rates replace the public/e6 tag rates: generic (`ct_bar`, `ct_nb_p`, `ct_nb_m`, `gs`) `6058/3` Ir per 256 elements and untwisted `2625/2` Ir per 256 elements (per-element `6058/768 = 7.8880208333`, untwisted `2625/512 = 5.126953125 Ir/e`). The e6 alternative (`2020` generic, `2627/2` untwisted per 256e) is retained as a data row but is **not** used by the primary `ntt17` rows; NTT17 tag-aware substitution is replayed exactly in included `ledger.py` and `audit_derivations.py`.

---

## 3. Cost buckets and transform/prologue derivation

### 3.1 Block-rate model (`_BASE_RATE_256`, tag rates)

`ledger.py:92-95` charges a radix-8 block with `ne` elements, tag tuple `tags`, and bottom kernel `base_name` as

```
block_cost(ne,tags,base) = ne * ( BASE256[base] + sum(TAG256[t] for t in tags) ) / 256 .
```

`BASE256` is the per-256-element bottom-stage rate derived from the 64-element measured rate x4: `ct_tr8_nobar = 562*4 = 2248` (prologue `bot_p=32`), `bo2_3in = 578*4 = 2312` (`bot_p=32`), `bo2_4in = 636*4 = 2544` (`bot_p=32`), `bp2b = 546*4 = 2184` (`bot_p=26`), `bp2b_nobar = 530*4 = 2120` (`bot_p=26`), `pw_mont = 922*4 = 3688` (`bot_p=34`). A tag rate is per 256 elements: public `ct_bar=2195`, `ct_nb_p=ct_nb_m=2127`, `ct_untw=1422` (per 128e `711x2`), `gs=2191`; e6 `ct_bar=ct_nb_p=ct_nb_m=gs=2020`, `ct_untw=2627/2`; NTT17 `ct_bar=ct_nb_p=ct_nb_m=gs=6058/3`, `ct_untw=2625/2`. The tag schedules are platform data from `schedule_opt2`/`sched_opt9_diff`, not fitted per run.

`ledger.py:108-145` sums, for each of the ten prime schedules:
- forward: `bo1_u/bo1_t` on `d_u/d_t` (bottom `ct_tr8_nobar`); `bo2_u/bo2_t` on `d3_u,d4_u` (forced `bo2_3in` / `bo2_4in`); `bp1_u/t`, `bp2a_u/t`, `bp2b_u/t` on `N_half` (bot from schedule, `bp2b` or `bp2b_nobar`);
- inverse: the leading `10 * block(N,(gs,gs,gs,ct_untw),pw_mont)` term (`ip2b`), then per prime `ip2a_ct` and `ip1_ct` on `N`, and `io2`, `io1` on `D_SURV` (bottom from schedule where applicable);
- fixed arithmetic terms per ten primes: `fwd12 = ceil(d*637/96)`, `dft6_f = ceil(N3*634/144)+ceil(N4*358/48)` (modA `dft6=634`), `inv12 = ceil(D_SURV*1015/96)` (modA `inv12=1015`), `idft6 = ceil(N*327/48)`, `fold = ceil(D_SURV*61/16)`, and twiddle regeneration `tw_regen = 28*P_proc*tw_body` with `tw_body = 32768*(4681+37449+4681)*7 + 3*2^30 + 2*2^32 = 22,548,480,000` (`ledger.py:140-144`); the `28` is the twiddle-pair generation rate, `32768=2^15` scales the three stage-table groups (4681,37449,4681 each repeated 7), and `3*2^30`, `2*2^32` are the special-refresh terms. `fwd_ir` gets `10*(fwd12+dft6_f)`, `inv_ir` gets `10*(inv12+idft6+fold)+10*tw_regen`.

For the primary candidate (`ntt17`, modA/opt9) this gives `fwd_ir = 38,256,613,024,365,300,587,023,040,512` and `inv_ir = 39,678,735,013,391,309,605,340,971,008`; for the public-rate anchor (`ntt_mode=public`, field399, same DAG/modA/opt9/emit25) `fwd_ir = 40,115,817,512,689,630,463,846,776,832` and `inv_ir = 41,581,783,028,828,119,592,637,300,736`. The buckets are simply `fwd_ntt = eF*fwd_ir`, `inv_ntt = eM*inv_ir`.

### 3.2 Prologue pins (`fwd_pro`, `inv_pro`)

Prologues are pinned in `data_core.rates` because the package ledger charges them as constants; `audit_derivations.py` independently derives both from the same schedules. For a block with `l` tag stages, block size `ne`, and bottom p-constant `bot_p`, the v80 prologue rule is

```
n_tr = ceil(ne / 2^(3*(l+1)))
prologue = n_tr * (l*48 + bot_p)
```

with `bot_p={ct_tr8_nobar:32, bo2_3in:32, bo2_4in:32, bp2b:26, bp2b_nobar:26, pw_mont:34}`. Summing the 10 prime rows' forward blocks (`bo1_u/t`, `bo2_u/t` on d3/d4 with bo2_3in/bo2_4in, `bp1_u/t`, `bp2a_u/t`, `bp2b_u/t`) plus fixed `(27+33+34)*P_proc` per prime gives **fwd_pro = 4,669,155,149,299,821,429,391,360**. Summing inverse blocks (`ip2b` `(gs,gs,gs,ct_untw)` on N with `pw_mont`, `ip2a_ct` on N, `ip1_ct` on N with scheduled bot, `io2`/`io1` on D_SURV) plus fixed `(29+26+29)*P_proc` per prime gives **inv_pro = 4,615,902,796,779,015,957,381,120**. These exact values satisfy `prologues = eF*fwd_pro + eM*inv_pro`.

### 3.3 Route/conjugation, shard, CRT10/Tab5, chain, aux

Let `hop(n)=ceil(273*n/256)` (the measured 273/256 per-word hop model), `h_dim=2`, `t_cnt=10`. Then `fwd_route = t_cnt*h_dim*hop(d) = 235,266,889,232,686,801,653,596,160 = d*1365/64` (since `d` is divisible by 256, `20*273/256=1365/64`), `inv_route = 20*hop(D_SURV) = 222,427,688,174,797,607,864,893,440 = D_SURV*1365/64`, and `conj_1v = 20*hop(N) = 464,114,177,936,428,731,602,042,880 = N*1365/64`. The `bpc_route` bucket is exactly `eF*fwd_route + eM*inv_route + eConj*conj_1v`.

`shard_route` follows the direct-H2 partition formula (`ir_part32_1pass_8e=50`, `h_dim-1=1`, `hop(4)=ceil(4*273/256)=5`): per `D_INS` record, `ceil(50/8)=6.25` partition Ir plus `h_dim*hop(4)=10` hop Ir = `65/4=16.25 Ir`; hence `shard_route = eM*(65/4)*D_INS`.

`crt10_tab5` charges the surviving-pair table work at `(622/4 + 25/16) = 157.0625 Ir` per `D_SURV` element: `622/4=155.5` is the Tab3 b157 base rate (four-row/eight-byte layout live-emulated), and `25/16=1.5625` is the measured `ir_tab3_emit2_extra=25` per 16 elements (the v80 27 value is retained as `emit2_v80` only). Thus `crt10_tab5 = eM*D_SURV*(622/4+25/16)`. The separate b164 balanced Tab5 memory variant is not used by this bucket.

`chain_hash = eM*(25/2)*D_INS + ePrior*scan_rate`, where `25/2 = 50/4` comes from `ir_ch_base_4e=50`: four records cost 50 Ir, i.e. `12.5 Ir` per `D_INS` record; the package uses the exact linear `25/2` form. The residual scan rate is calibrated once to the pinned v80 conditional bucket:

```
target_cond = chain_bucket_target_v80 / p_gate
base_chain  = eM*(25/2)*D_INS
scan_rate   = (target_cond - base_chain) / ePrior
```

Numerically `base_chain ~ 1.412797394774e27`, `target_cond ~ 1.767888228629e27`, `scan_rate ~ 5.554163190353e24` Ir; after gate scaling `ceil(p_gate*chain_hash)` equals the pinned target exactly `689,843,056,948,169,267,727,305,652` (checked in `audit_derivations.py`). `aux_stream=0`: `SCORING_N=0`, so no auxiliary stream scan is charged; it is an explicit zero, not omitted work.

### 3.4 Leaf bucket and step-offset derivation (`+1841`, `+94`)

`ledger.py:240-249` defines the four per-orbit step rates:

```
root = 3*leaf + 1841
sqr  = cyclo + 94
mul  = leaf + 94
kcm  = kcm
```

and `leaf_cond = n_orb * ((2+2*tail_sum)*root + sqr_weight*sqr + mul_weight*mul + eF*kcm)`. The `+94` is `ir_ckpt_io=94` (checkpoint read/write overhead per step). The `+1841` is not arbitrary: the root step performs two root windows per orbit. Its joint 2-root expression is `51 + 3*953 + 127 + 2*(4*57 + 3*leaf + 94)`, where 51 is exponent recode, 3x953 is the joint lookup/recode net (`joint_lookup_net=953` from `1*219 + (h_dim+1)*(48+10) + ceil(h_dim*38/8) + h_dim*ceil(2*273/256) + 64 + h_dim*78 + h_dim*ceil(144*273/256) + 16 = 219+3*58+10+6+64+156+308+16`), 127 is local comb lookup, 4x57 is conjugation, 3*leaf is the three leaf multiplications, and 94 is the checkpoint I/O. Taking half of the two-root step gives `ceil((6*leaf + 3681)/2) = 3*leaf + ceil(3681/2) = 3*leaf + 1841`; for the primary `leaf=14486`, `root=45,299`, `sqr=7,272`, `mul=14,580`, `kcm=4,516`.

---

## 4. Hazard weights, probability/gate scaling, and pins

`data_survival.json` holds the 56-stage V65 arrays `lam_v65` and `uncond_v65` (plus the separately pinned `eta994_summary` and schema/source). `Hazard` (`ledger.py:148-214`) computes, for the primary `eta=497/500` row, `tail_sum = sum(svals[42:56]) ~ 3.05055034751e-7`, `eF = sum_{lb in first_use} svals[first_use(lb)] + 2*tail_sum ~ 6.76437644395`, `eM = sum_{0..55} svals ~ 10.2001078335`, `eConj = sum_{p in (2,7,16,22,25,31,41)} svals[p] ~ 1.78440756193`, and `ePrior = sum_{0..55} (m+1/2)*svals[m] ~ 63.9323731919`. `node_w` assigns each candidate node the survival weight of the earliest first-use label among its active ancestor labels; `sqr_weight` and `mul_weight` are the sums over `sqr` and `mul` nodes (`~3.261194185` and `~1.91452329445`); `root_weight = 2+2*tail_sum ~ 2.00000061011`. `eta=990/985` recompute `min(uncond, exp(-eta*lam)+p_bad)` with a deterministic rational upper bound (`exp_neg_upper`); `uncond=True` uses `uncond_v65`. The exact rational values are in `data_survival.json` and are replayed exactly by included `audit_derivations.py` (not reproduced as huge fractions here).

`ProbabilityModel` (`ledger_prob.py`) loads `p_run_lb` as an exact rational (`p_run_floor9=0.999468508`; the full p_run closure from geometry, Dawson-Sankoff uncond, bad-event, bucket-overflow, FP-cap and sampler terms is derived in self-contained `proof_algo.md` sec.4 and recomputed exactly by `audit_derivations.py`; H-SC and the rate model are the CONDITIONAL inputs), and independently reconstructs `p_bad = 861/n_cosets + (56*d+42)/r = p_bad_tot` (formula check passes), with `n_cosets=(r-1)/d`; `861=C(42,2)` is the candidate distinct-pair loss term and `56*d+42` is the zero-orbit/fallback term. It computes `n_tot=56*D_INS`, `exp_lsh=C(n_tot,2)/2^157`, `exp_period=C(n_tot,2)*2^150/(n_cosets*(n_cosets-1))`, `fp_cap=(exp_lsh+exp_period)/2^31` (`~0.000490723766645`), and uses pinned `sampler_loss=2^-64`. With target `390000001/10^9` (`0.390000001`), `required = target*2^128/p_run`; `K_gate = ceil(required) = 132,780,695,306,964,024,383,746,564,087,678,473,673 = 0x63e4a1b7ee7f6dc23dfc3ab4b1bf95c9`; `p_gate = K_gate/2^128 ~ 0.390207393079`; `p_succ = p_gate*p_run ~ 0.390000001... >= target`, and `K_gate-1` fails (minimal). Residual closure mass `1-p_run-p_bad-fp_cap-sampler_loss` is positive (`~4.0768e-5`).

**Gate scaling (exact):** every work bucket is multiplied by `p_gate`, then ceiling is applied:
- for non-preproc buckets, component `= ceil(p_gate * b_i)`;
- for `preproc`, component `= ceil(p_gate * (preproc_total_ir + setup_ir)) + 16`;
- the row total is `total_ir = ceil(p_gate * sum b_i + setup_ir + 16) + extra_root_ir`.

Thus the primary total is not the sum of rounded components; for the primary row the component sum is `331,321,237,737,741,197,154,645,523,494`, total is `331,321,237,737,741,197,154,767,482,120`, a difference of `121,958,626` from independent per-bucket ceilings plus the unweighted part of setup (`(1-p_gate)*200,000,000 ~121,958,521.38`) and the charged guard; both the exact row formula and the component list are verified. `extra_root_ir` is the API-level guard: `108` typical (`+326` boundary), charged once per job; all internal kernel calls have zero guard charge.

---

## 5. Preprocessing, memory, table geometry, and 64-byte/LS64 ABI

### 5.1 Table geometries and entry layout

Leaf and cyclo share the same `8*2^48` RED base rows (leaf adds `7427` top rows), so the memory pin counts one 128 PiB RED base table. All table sizes below are per node; `P_proc=2^32` nodes make the global memory `P_proc*peak_node`. Rows are 64 B for RED/WSD (six 64-bit limbs plus 16 B pad) and 128 B for CMQ (ten 64-bit CRT residues plus 48 B pad). 64 B alignment is required by `ld64b` (and the emulator rejects unaligned blocks); CMQ uses `ld64b` for lanes 0..7 and `ldp` for lanes 8..9.

| Table | Rows per node | Row bytes | Exact bytes | Display |
|---|---:|---:|---:|---:|
| leaf RED384-8x48 (`8*2^48+7427`, `T_top=7427`) | 2,251,799,813,692,675 | 64 | 144,115,188,076,331,200 | 128.000000000422 PiB |
| cyclo split RED384 (`8*2^48`) | 2,251,799,813,685,248 | 64 | 144,115,188,075,855,872 | 128.0 PiB |
| WSD6 w43 3-table (`3*(8*2^43+2^40)`) | 214,404,767,416,320 | 64 | 13,721,905,114,644,480 | 12.1875 PiB |
| CMQ10-48b leaf8, 380-bit (`7*2^48+2^44`) | 1,987,917,023,019,008 | 128 | 254,453,378,946,433,024 | 226.0 PiB |
| KCM17 production, 381-bit (`7*2^48+2^45`) | 2,005,509,209,063,424 | 128 | 256,705,178,760,118,272 | 228.0 PiB |
| v80 L2C model, 382-bit (`7*2^48+2^46`) | 2,040,693,581,152,256 | 128 | 261,208,778,387,488,768 | 232.0 PiB |
| Tab3 b157 (v80 ledger `tab5_bytes_node`) | 2^48+2^48+2^45+2^16 entries | 8 | 4,785,074,604,605,440 | 4.250000000466 PiB |
| Cleanroom Tab5 b157 5-char layout | 5*2^25+2*2^16 entries | 8 | 1,343,225,856 | 1.2509765625 GiB |
| Cleanroom Tab5 b164 balanced `{27,27,26,26,26}` | 2*2^27+3*2^26+2*2^16 entries | 8 | 3,759,144,960 | 3.5009765625 GiB |
| CombLoc (`2^38`, 1152 B) | 2^38 | 1152 | 316,659,348,799,488 | 0.28125 PiB |
| Chain head (`2^57` entries x8 B) | 2^57 | 8 | 1,152,921,504,606,846,976 | 1.0 EiB |

The distinction between the 226/228/232 PiB rows is material and is not hidden: 226 PiB was the leaf8 380-bit CMQ10-48b geometry; the included `kernel_audit.json` and `data_core.json` geometry use 381 bits (`7*2^48+2^45`), i.e. **228 PiB**, and fused with WSD6 gives **240.1875 PiB** (`270,427,083,874,762,752 B`). The package's `preproc_pin`/`memory_pin` are pinned v80-model values that use the v80 L2C 382-bit table (232 PiB) and Tab3 b157 4.25 PiB; they are conservative relative to the production 228 PiB CMQ and are not silently redefined. The Tab5 1.25 GiB/3.5009765625 GiB rows are the cleanroom 5-character bijective layout; the v80 memory/preproc pin uses the separate `TAB3_B157` table counted above, so both sets are documented rather than conflated.

### 5.2 Preprocessing pin derivation

`ledger_prob.ResourceModel.preproc` reads `preproc_pin` (`run_ir=1,080,782,787,191,423,767,612,693,188`, `bsgs_step=99,940`, `barriers=5,153,960,755,200,000`, `setup_ir=200,000,000`, `total_ir=1,552,736,093,494,570,070,824,671,428`). Included `audit_derivations.py` reproduces every term from explicit counts (`P=2^32`, `h_dim=2`, `t_cnt=10`, `field=399`, `leaf=11877` baseline):

- `top=ceil(r/2^184)=2,138,500,316,022,899,034,164`; `comb_entries=2^72+top=6,860,866,798,892,544,247,860`.
- `jln=219+4*(48+10)+ceil(2*38/8)+2*ceil(2*273/256)+64+2*78+2*ceil(144*273/256)+16=953`; scatter `=219+2*78+2*154+64=747`.
- distributed comb build `(2*comb_entries+2*3*256*P)*11877 + comb_entries*747 = 168,098,097,518,019,624,235,391,172`;
- local comb `P*(2*2^38)*11877 = 28,043,773,358,521,388,101,533,696`;
- twiddle build `P*10*3*2^18*28 = 945,755,921,747,804,160`;
- Tab3 build `P*(ceil(2^48*14/8)+(2^48+2^45+2*2^16)*8) = 12,995,952,565,360,863,255,461,888` (the `2*2^16` in the build count accounts for both P1 table copies; node residency counts one);
- L2C build `P*(7*2^48+2^46)*53 = 464,529,746,186,921,260,380,848,128`;
- L5 build `P*(3*(8*2^43+2^40))*22 = 20,258,952,211,510,777,966,755,840`;
- RED384 build `P*(8*2^48+7427)*22 = 212,770,944,252,876,506,634,649,600`;
- fused-twiddle build `P*17,694,720*28 = 2,127,950,823,932,559,360`;
- chain-head zeroing `P*ceil((2^57/8)*18/8) = 174,085,318,024,506,601,157,689,344`;
- barriers `60000*2*10*P = 5,153,960,755,200,000`;
- `bsgs_step=7*11877+8*953+23*399=99,940`, so `bsgs_wc = 2^31*2*2^40*99,940 = 99,940*2^72 = 471,953,306,297,992,342,656,778,240`;
- builds sum `=1,080,782,787,191,423,767,412,693,188`; `run = builds + setup = 1,080,782,787,191,423,767,612,693,188`; `total = builds + bsgs_wc + barriers = 1,552,736,093,494,570,070,824,671,428`.

`preproc_refined(leaf_raw,field)` in `ledger.py`/`ledger_prob.py` scales the pin linearly:
`run = base_run + 16,082,916,845,816,980,869,224*(leaf_raw-11877)`,
`bsgs_step = 99,940 + 7*(leaf_raw-11877) + 23*(field-399)`,
`total = run + bsgs_step*2^72 + barriers - setup`.
The coefficient is not fitted: it is the exact derivative of the comb build terms with respect to the Fp12-mul rate, `2*(2^72+top)+2*3*256*P+2*P*2^38`. At the primary `(leaf=14486, field=394)` this gives `run=1,122,743,117,242,160,270,700,498,604`, `bsgs_step=118,088`, `total=1,680,397,930,476,424,895,250,631,852`. The baseline pin identities are checked by included `audit_derivations.py`; the coefficient expression equals the included linear pin exactly.

### 5.3 Memory pin derivation

The package charges RAM as a pinned output of the v80 memory model applied to the candidate_v2 DAG. Included `audit_derivations.py` reproduces it exactly from explicit components (`P=2^32`, `R_max=2^16`, `store=(m+1)*(tile_shard+ch_pool)`):

- node private/static: `priv = L2C(232PiB)+L5(12.1875PiB)+RED(128PiB)+Tab3(4.250000000466PiB)+CombLoc(0.28125PiB)+twid_priv(325,058,400)+Kummer_ptab(384)+CRT_const(320) = 424,147,605,856,928,480 B`; `comb_bytes = ceil(125*ceil(comb_entries/P)/100)*1152 + 2^24 = 2,300,284,864,024,192 B`; `ch_head=2^57*8=1,152,921,504,606,846,976 B`; `edge_ring=2*2^16*2*65536=17,179,869,184 B`; `twid_delta=167,772,000 B`; `static = 1,579,369,412,675,440,832 B`.
- leaves `ceil(n_orb/P)=214,026,241,760,157`; checkpoint unit `768*leaves=164,372,153,671,800,576 B`; `raw_vtx=240*N2=205,465,192,089,750,480 B`; `one_p=24*P_len=40,532,396,646,334,464 B`; comb batch caps `[816,445,320; 1,224,667,980; 1,837,001,970]` (batch count `2^18`, 150% growth); `cap_comb_edge=121,596`; `comb_batch_buf=4,467,726,492,704 B`; `leaf_buf=259,699,736,215,384,880 B`; `m_pad=ceil(D_INS/P)=2,579,914,111,856,603`; `cap_nb=ceil(1.05*m_pad)=2,708,909,817,449,434`; `cap_eb=max(100,663,296, ceil(500*m_pad/(100*R_max)))=196,831,826,161`; `direct_h2=412,786,257,898,242,048 B`; `inv_scratch=699,316,243,280,661,456 B`; `route_scratch=499,471,372,056,623,936 B`; `tile_shard=86,685,114,158,381,888 B`; `ch_pool=43,342,557,079,190,944 B`.
- At `m=29`, `u_dur=12` active uses, `stored=30*(tile_shard+ch_pool)=3,900,830,137,127,184,960 B`, `vtx_term=12*240*P_len=4,863,887,597,560,135,680 B`, and live checkpoints `ec=2,136,837,997,733,407,488 B`. The three-way peak is `static+stored+vtx_term+ec+max(leaf_buf,inv_scratch,route_scratch)`; at the peak, `inv_scratch` wins: **13,180,241,388,376,830,416 B** (`peak_node_step=29`, `peak_node_log2_ceil6=63.515011`), and global `P*peak=56,608,705,716,464,121,160,858,075,136 B` (`2^95.515011`, below `2^100`; node below `2^64`). The `memory_pin.v80` row (`13,214,585,870,811,058,160 B`, step 28) is the corresponding v80 reference; the package's primary rows use `best` (step 29). `static` is roughly 12% of the peak; stored/checkpoint/active terms dominate as listed.

### 5.4 x18 and LS64 safety

AArch64 `x18` is the platform register and is forbidden. `evidence.py` strips comments/directives, scans every payload line for `\bx18\b` (reports 0), and checks every `ld64b`/`st64b` register block `x0..x7` (8-register block) against x18 (`0` bad blocks; 1,378 LS64 instructions scanned in the payload). The production emitters reserve `x19..x30` and use LS64 blocks `x10..x17`/`x0..x7` only; the earlier KCM16-final x18 defect (7,619 x18 instructions) was fixed by the x18-free KCM17/WSD17 allocator, and cyclo17 uses x18-free `c17` helpers. `st64b` stores four registers (32 B); `ld64b` loads eight (64 B); alignment is enforced by the emulator and required by the table/twiddle ABI. No SIMD/FP instructions are used (compiled `-mgeneral-regs-only -ffixed-x18`).

---

## 6. Canonical `<p` guard contract and cost

Reference `canon_guard.py` defines the contract: each Fp coordinate is six little-endian u64 limbs (48 B) in `[0,P)`. `canon_check_limbs(coords,ncoords)` performs an exact six-limb borrow chain against `P`; it returns 0 iff all coordinates are `<P`, else 1; a mixed last-coordinate `P` rejects. `guarded_call_*` leaves the output sentinel untouched and does not call the inner kernel on rejection. Native wrappers return status in `x0` (0 accepted, 1 rejected) and preserve the unguarded calling convention. Wrappers in `canon_guard_wrap.s` (sha256 `a67ecbae...d56546`) are `leaf16_eval5_red384_w48_g` (24 coords: two 12-coord blocks), `cyclo16_sqr_w48_g`, `wsd16_kummer_w48_g`, `kcm16_wsd6_cmq_w48_g` (12 coords each), plus `canon_check_w8`; guarded leaf checks inputs only (output canonicality is the kernel's verified invariant), and KCM output is centered CRT residue as stated above.

Costs:
- accepted wrapper formula `4 + (ncoords/12)*122 + 7` gives **255 Ir** for 24 coords and **133 Ir** for 12 coords; standalone `13*n+9` gives **165 Ir** at 12 and **321 Ir** at 24; first-coordinate rejection **18 Ir** (wrapper) and last-coordinate rejection charges each preceding limb block.
- API-root guard summary (included `kernel_audit.json`, emulated instruction-faithful; no LS64 needed): leaf 24-coord typical fast path **108 Ir**, boundary `eqP5` fallback **326 Ir**, reject 10 Ir; 12-coord kernels typical **60 Ir**, `eqP5` **169 Ir**, reject 10 Ir; two-op chain typical **68 Ir**, reject 10 Ir. The package primary charges `+108` once per API job (`extra_root_ir`), with the boundary row `+326`; per-call wrapper costs 255/133 are disclosed separately and not double-charged.
- boundary vectors `0,1,HALF_P,p-1,p,p+1,2p-1,7p,max_384` pass/reject as specified; native w8 guard tests 20/20 PASS, noncanonical rejected entries leave sentinels untouched; unguarded leaf on noncanonical vectors fails, documenting why the guard is required. Guard enforces `<p` only; `cyclo16_sqr_w48` retains the host-only `Phi12` domain precondition and outside-domain behavior is explicitly residual.

---

## 7. Measurement, verification, and included-file provenance

Rates were measured at three levels and are not conflated:
1. **Static** `objdump` counts of production symbols (e.g. field `fp_mont_mul=394`; KCM w48 static 5,208; cyclo w48 static 4,164; WSD w48 2,539; w8 paths 21,793/6,285/2,437). Static counts bound code size and x18/LS64 scanning; they are not the runtime bill.
2. **Native w8** execution of the clean-room w8 kernels on the host for correctness: leaf 17/17, KCM/cyclo/WSD native 44/44 (including boundary/Phi12/GT), NTT module 66/66, guard 20/20. Native runs establish output equality and canonical/range behavior on the tested vectors; they do not measure production w48 latency.
3. **Instruction-faithful emulation/static summary** (included `kernel_audit.json`; raw trial logs are not packaged) of w48/w43 production assembly with virtual on-demand tables (64 B alignment enforced): leaf 321-vector suite (exact 321/321; max 14,486; avg 14,271.5333), leaf adv67 (67/67, max 14,483), cyclo 8 vectors (exact 8/8, max 7,178), KCM/KCMz 157-vector sweep (5 base + 29 adversarial + 64 + 64 broader vectors; max 4,516), plus range checks. All w48 counts are Ir counts from executed instructions; they are not silicon timing, and the host lacks FEAT_LS64.

Included package files/hashes are listed in `files.txt` and `encoding_audit.json`: `proof.md`, `proof_algo.md`, `proof_ledger.md`, `audit_derivations.py`, `kernel_audit.json`, `ledger.py`, `ledger_prob.py`, `data_core.json`, `data_survival.json`, `kernels.json`, `canon_guard.py`, `canon_guard_wrap.s`, `rodata_gen.py`, `ntt_e6.s`, `leaf_payload_01..06.s`, `kcm_payload_01..03.s`, `cyclo_payload_01..02.s`, `evidence.py`, `verify_package.py`, `submission.json`, `LICENSE`, `NOTICE`. Payloads were verified machine-byte-identical to pinned clean-room sources: leaf symbol 1/1, KCM/WSD 2/2, cyclo+helpers 5/5, NTT four symbols plus 15 rodata labels; `evidence.py` checks schema/limits/ASCII/hygiene, manifests/encoding hashes, all required production symbols (17 symbols/20 families), NTT `.rept` count=4, x18=0 and LS64 x18-safety, guard self-test/cost, ledger/public-anchor/avg-pin/eta ladder, preproc/probability/RAM pins, and audit_derivations checks. `verify_package.py` adds negative mutation checks. `audit_derivations.py` independently replays every route/prologue/preproc/memory/table/probability/ledger/guard identity.

Rate pins are own clean-room emulation/static numeric summaries recorded in `data_core.json`, `kernels.json` and `kernel_audit.json`; raw trial logs/reports are not included and are not required as evidence. The package itself includes the generated assembly, rodata generator, ledger, guard, verifier, self-contained kernel/table/range summary, and derivation replay script; no external model or log is a hidden runtime dependency.

---

## 8. Exact primary example and residuals

For the primary maximum row (`candidate_max_api_guard_eta994`: leaf 14,486, cyclo 7,178, KCM 4,516, field394, ntt17, extra_root_ir 108): steps `{root:45299, sqr:7272, mul:14580, kcm:4516}`; hazard weights as in Section 4; `fwd_ir=38,256,613,024,365,300,587,023,040,512`, `inv_ir=39,678,735,013,391,309,605,340,971,008`; bucket raw expressions as in Sections 3-4; `p_gate=132,780,695,306,964,024,383,746,564,087,678,473,673 / 2^128`. Exact rounded components (after `p_gate`, with preproc including setup and `+16`):

| bucket | component (Ir) |
|---|---:|
| inv_ntt | 157,927,614,232,368,831,959,590,996,428 |
| fwd_ntt | 100,978,701,090,347,214,876,579,968,472 |
| fwd_leaf | 61,973,146,515,992,405,182,181,884,809 |
| crt10_tab5 | 6,519,419,589,448,011,592,402,545,361 |
| shard_route | 716,669,184,872,667,410,426,264,687 |
| bpc_route | 1,829,444,071,604,166,614,015,094,321 |
| chain_hash | 689,843,056,948,169,267,727,305,652 |
| preproc | 655,703,695,786,517,294,738,418,917 |
| prologues | 30,696,300,373,212,956,983,044,847 |
| aux_stream | 0 |

`total_ir = 331,321,237,737,741,197,154,767,482,120`; `log2(total_ir/2000) = 87.098361150408541361250...`; claim `87098362` (`43549181/500000`), certified by exact Decimal ceiling (`c6-1` fails). The avg row (leaf 14,272, cyclo 7,097, KCM 4,368) gives `total_ir=330,255,765,637,901,878,836,468,861,792`, exact UB `87.093714215476451902886...`, claim `87093715`; boundary guard `+326` adds 218 Ir to total, same claim. The public-rate anchor (leaf11,877/cyclo5,369/KCM3,065; public NTT; field399; extra_root0) gives `total_ir=330,709,886,756,219,094,292,969,048,097`, UB `87.095696643416768406116...`, claim `87095697`, bit-exact. Sensitivities: eta=.990 claim 87100258, eta=.985 claim 87102640, zero-HSC claim 88915017.

**Residuals/limits (not hidden).** KCM worst-case branch bound is unproven (Section 2.4; observed 4,516, crossover ~4,688 Ir); H-SC `eta=497/500` and the kernel/rate model are CONDITIONAL inputs; the p_run closure is derived in `proof_algo.md` sec.4 and replayed by `audit_derivations.py`; NTT17 tag substitution and refined preproc linear pin are model-relative; LS64/w48 are emulated/static (no hardware timing); cyclo `Phi12` precondition is host-only; guard enforces `<p` only; `preproc_pin`/`memory_pin` use the v80 382-bit L2C/4.25 PiB Tab3 geometry rather than the production 381-bit CMQ 228 PiB geometry (conservative, disclosed in Section 5); no Lean kernel proof, no BLS/security/full-curve/`<=2^60` claim, and no public acceptance claim.
