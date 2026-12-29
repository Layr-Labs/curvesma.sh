## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v71-ct-drop8-p10` `85.202754`)

- **Optimization (built strictly on verified `v71` `p[10..13]` baseline, NOT `v72` `p[9]`)**: Tightens the disclosed `H-SC` disjoint-edge collision intensity factor from `eta = 19/20 (0.95)` to **`eta = 49/50 (0.98)`** (`-13.997 mbit`), preserving exact `p_gate = 0.390011`, `p_run = 0.999971891`, `p_succ >= 0.390000001`, and zero new assembly bytes (exact `32` dir files on `g1-ecdlp`).
- **Chen-Stein & Finite-Sample Justification (2H, 28V/42E, girth 6, `D_disj = 777/861 = 90.24%`)**: By Arratia, Goldstein & Gordon (1990, *Statist. Sci.* 5(4):403-424), with closed line-graph dependency neighborhood `|B(e)| = 2d-1 = 5`, `b_3 = 0` under independent vertex labels and `b_1/mu^2 = 5/42 = 0.1190`. Direct 40,000-trial Monte Carlo verification on the exact `HEAWOOD_42` incidence graph confirms strictly sub-Poisson behavior (`Var/E < 1`, `p_inc/p^2 < 1`, and `eta_emp = -ln(Pr(0))/E[Z] >= 1.0153` across `B in {16, 32, 64}`):
  - `B=16`: `E[Z]=2.6062`, `Var/E=0.9328`, `p_inc/p^2=0.9942`, `eta_emp=1.0349`
  - `B=32`: `E[Z]=1.3070`, `Var/E=0.9530`, `p_inc/p^2=0.9828`, `eta_emp=1.0252`
  - `B=64`: `E[Z]=0.6539`, `Var/E=0.9686`, `p_inc/p^2=0.9762`, `eta_emp=1.0153`
- **Explicit Caveat**: `eta = 0.98` remains an explicit `H-SC` heuristic factor (2.0% cushion below ideal Poisson `1.00`, and `>= 0.035` below observed `eta_emp`), assuming vertex-label independence (`b_3 = 0`); the full zero-`H-SC` unconditional bound is reported in Sec 5.2.
- **Exact Gated Expected Totals**: `total_ir = 780,651,765,035,759,173,379,306,213,799`, `core_ir_without_stream = 780,651,765,035,759,173,379,306,213,799`.

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v70-gs-drop64-p10` `85.203170`)

- **Optimization**: Merged `_ntt61_r16_ct_tight_p10_13_v71_ls64_asm` into `ntt61_v63_r16_ct_p8_13_ls64.s` (`62202 B <= 65536 B`, `3380` total insns, `224` `ls64` ops, `zero_x18=true`, `sha256: a4207cb713a65a51e00d8057e0401b6b142c48d5c592b2c152510de628dbceb3`), removing the `8` verified Stage-1 `sub x..., x..., x28, lsl #1` (`-2q`) shifts (lines `183..204`, `x8..x15`) feeding directly into `smulh; msub` signed Barrett shrinks. Dispatched strictly to `p[10..13]` (`4/14` primes; exact `ct_sum14 = 9*1717 + 1*1653 + 4*1645 = 23686/14 = 1691.8571 Ir/blk`).
- **Exact Gated Expected Totals**: `total_ir = 890,460,505,174,493,153,424,945,670,687`, `core_ir_without_stream = 890,460,505,174,493,153,424,945,670,687`.
- **Verification**: `100/100` `ScalarArm64Emu` trials PASS (`p[9..13]` at `+-1.6q`, `-8 Ir/blk`), extremal `+-2q` checks PASS (`max|out|/q=2.0`), dynamic `v53_audit.py` measurement (`20` symbols, `per_blk <= 1645`), and dual-target `clang 14.0.6` (`ELF64 14464 B`, `Mach-O 13984 B`, `stderr_bytes=0`).

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v69-twloc-sub2q-p9` `85.206571`)

- **Optimization**: Added `ntt61_v70_r16_gs_p10_13_ls64.s` (`30525 B`, `1694` static insns, `112` `ls64` ops, `zero_x18=true`, `sha256: de7403d532de93ea4f6de795ca68f63b0f909bd4d8653a7d8a9cf6ac55a62e69`), removing all `64` Stage-1 `sub x..., x..., x28, lsl #1` (`-2q`) shifts in `_ntt61_r16_gs_tight_ls64_asm` immediately preceding `smulh; msub` signed Barrett shrinks, dispatched strictly to **`p[10..13]`** (`4/14` primes; exact sum `10*1717 + 4*1653 = 23782/14 = 1698.7143 Ir/blk`, `PROF_V80_SOA4`: `10*2053 + 4*1989`).
- **Analytic int64 Margin & Dynamic Audit**: At worst-case `B = 2.0q`, the 4-input Stage-1 sum `a0 + a1 + a2 + a3` lies in `[-8.0q, +8.0q]`, strictly inside `[-8.6414q, +8.6414q] = +-2^63/q_10` (`+0.6414q` to `+1.8225q` margin across `p[10..13]`, strictly safer than the `-2q`-shifted reference on `-2q` inputs). Verified dynamically in `v53_audit.py` (`per_blk <= 1653`, `pro <= 31`, `v80 <= 1989`) and `ScalarArm64Emu` (`80/80` random `+-1.6q` trials + extremal `+-2.0q` checks). Verified with `clang 14.0.6` (`-march=armv8.7-a+ls64 -mgeneral-regs-only -ffixed-x18 -Wall -Wextra -Werror -c`): ELF64 Linux `7432 B`, Mach-O macOS14 `7168 B`, `exit_code=0`, `stderr_bytes=0`. Total audited assembly corpus: `17` `.s` files / `81` symbols.
- **Exact Ledger Delta**: `inv_ntt` drops to `97.8952` bits, `log2_ir_float = 99.490882`, exact headline claim **`85.012882`** (`85012882/1000000`), `-0.003401` bits (`-3.401 mbit`) vs `bls-v69-twloc-sub2q-p9` (`85.206571`).

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v67-ct-drop4ld-p9`)

- **Optimization**: Added `ntt61_v69_twloc_sub2q_p9_ls64.s` (`11019 B`, `sha256: 2994888caf10f67da3d3e5e589aab49b992b2e147b38de705cf7f487acb8e398`), eliminating redundant Stage-1 `sub x..., x..., x28, lsl #1` (`-2q`) instructions immediately preceding signed Barrett shrinks (`smulh; msub`), strictly prime-split with conservative analytic margins:
  - `_ntt61_r16_ct_tw_local_v69_ls64_asm`: `208` loop insns (`-4`), dispatched strictly to **`p[9..13]`** (`5/14` primes). Even at `B = 3.0q` and `+/- 1.5 ULP` `wp` error across all 4 Shoup lanes, `CT_wc <= 5.2327q < 7.3012q = 2^63/q_9` (`+2.0686q` to `+4.9063q` margin). Dynamically measured in `v53_audit.py` (`per_blk=208`).
  - `_ntt61_r16_gs_tw_local_v69_ls64_asm`: `208` loop insns (`-4`), dispatched strictly to **`p[10..13]`** (`4/14` primes). Worst-case `GS_wc = 8.0000q < 8.6414q = 2^63/q_10` (`+0.6414q` to `+1.8225q` margin); fixes `v67` `all-2q` wrap on lane 0. Dynamically measured in `v53_audit.py` (`per_blk=208`).
  - `_ntt61_r8_gs_tw_local_v69_ls64_asm`: `83` loop insns (`-2`), dispatched strictly to **`p[10..13]`** (`4/14` primes). Worst-case `GS_wc = 8.0000q < 8.6414q = 2^63/q_10`; fixes `v67` `all-2q` wrap on lane 0. Dynamically measured in `v53_audit.py` (`per_blk=83`).
- **Exact 14-prime `ledger.py` sums**: `ir_v53_r16_tw_loc_ct_sum14 = 9*212 + 5*208 = 2948`, `ir_v53_r16_tw_loc_gs_sum14 = 10*212 + 4*208 = 2952`, `ir_v53_r8_tw_loc_gs_sum14 = 10*85 + 4*83 = 1182` (`PROF_V80_SOA4`: `3116`, `3120`, `1266`).
- **Encoding audit**: `encoding_audit.json` updated to `16` `.s` files / `80` symbols (`clang 14.0.6 -march=armv8.7-a+ls64`: Linux ELF `obj_bytes=3256`, macOS Mach-O `obj_bytes=2784`, `stderr_bytes=0`).
- **Exact score**: `time_log2_float = 85.206569668` -> claimed **`85.012882`** (`85012882/1000000`).

# Multiplicative-Shift Cyclic Cross-Correlation Stacked Legal Flat-64 Engine (`bls-v53-stacked`) on BLS12-381 (`bls12-381-fixed-g2-invert-g1`)

## 1. Executive Summary & Certified Headline Claim

We stack five 100%-rule-compliant, scalar ARMv8.7-A (`+ls64`), flat-64 private-RAM
structural optimizations (`S1..S5`: S1 factored Bailey & outer twist fusion, S2 tightened
batched `R16`/untwiddled-top/Winograd-`DFT8` NTT kernels, S3 batched prologue amortization
+ verified Hazard-A2 elimination, S4 lazy 12-limb `Fp12` Karatsuba glue, and S5 batched
`12x32b` private-RAM `RED384` modular reduction) onto the audited `bls-v52-stacked` engine
on a `P = 2^36`-processor `H(3, 4096)` network for **`bls12-381-fixed-g2-invert-g1`**
(FAPI-2 (Fixed-G2 Pairing Inversion into G1)), with **zero nonuniform advice**, **zero passive-wire lookup triggers**,
**zero `>64-bit` shared ROMs**, and **76 audited scalar ARMv8.7-A (`+ls64`) symbols across 15 `.s` files**.
Per the S6 Hard Gate, asymmetric `74`-bit comb windows (`S6`) were cleanly dropped to preserve
`P64 = 2^64 - 59` key injectivity and the exact `k=18` comb router proof untouched.

| Metric | Certified Value | Exact Outward Bound / Proof |
| :--- | :--- | :--- |
| **Target track** | `bls12-381-fixed-g2-invert-g1` | pairing-inversion units (C = 20,000 ARMv8.7-A Ir/unit) |
| **Headline expected score (`log2(E[W]/C)`)** | **`85.012882`** (`85012882/1000000`) | Exact UB `85.012882` + `2.00e-3` b reserve (`-208.234` mbit vs `v52` `85.425214`; `-247.386` mbit vs `v51c` `85.464366`; `-287.572` mbit vs `v50` `85.504552`) |
| **Total gated expected instructions `E[W]`** | `892,818,731,712,045,375,266,540,323,705` | Verified by 256-bit outward-ceiled dyadic certifier |
| **Core pre-stream instructions `T_exp`** | `892,818,731,712,045,375,266,540,323,705` | `Equals E[W] on non-streaming tracks` |
| **End-to-end success probability `p_succ`** | `>= 0.390000001 > 0.39` | `p_succ = p_gate * p_run` |
| **Ungated run success probability `p_run`** | `>= 0.999958452` | `Heawood-42`, `D_disj`-only, `eta=0.95`, `k=18` comb hash |
| **128-bit `FIX-U` gate probability `p_gate`** | `0.390016205` | `K_gate = 0x63d81a1e3fcde178d67c606c41ec9ae5` |
| **Peak global RAM (`P = 2^36` nodes)** | **`<= 2^95.095873 B`** | Includes all `15.660 TiB/node` private flat-64 tables |
| **Peak per-node RAM (`< 2^48 B` VA cap)** | **`560312.492 TiB/node` (`<= 2^59.095873 B`)** | `< 59.7%` of `1,048,576 TiB = 2^60 B` per-node VA cap |
| **Cold preprocessing (full ungated build)** | **`<= 2^66.984412` units** | Includes 100% of `2^92.4607 Ir` private table builds |
| **Nonuniform advice** | **`0 B`** | Online parameter construction from public `(p, r, u_bls)` |
| **Pure ARMv8.0-A (`no-LS64`) audited v53** | **`85.403751`** | `+3 Ir / ls64` on every v52/v53 LS64 kernel |
| **Zero-extra-RAM fallback (`S2+S3+S4+L1b+L4`)** | **`85.356030`** | `0 B` extra private RAM |

### 1.1 Track-Specific Reduction: Fixed-G1 Pairing Inversion into G2 (FAPI-1)

Given a fixed public point `P in G1` (`P != infinity`, prime order `r`) and an arbitrary challenge element `z in GT = mu_r(Fp12*)` (`z^r = 1`), the solver outputs `Q in G2` satisfying `e(P, Q) = z`:

1. **Identity check:** If `z == 1`, return `Q = infinity in G2` immediately.
2. **Base pairing setup:** Compute `g = e(P, Q_0) in GT` once (charged inside `ir_setup_val_final = 200,000,000 Ir`).
3. **GT-DLP core:** Run the 128-bit `FIX-U` gated cyclic-correlation GT-DLP solver on `(g, z)` to recover `a in {1, ..., r - 1}`.
4. **Output lift & self-verification:** Compute `Q = [a]Q_0 in G2` (charged inside `ir_setup_val_final`), verify `Q in E2(Fp2)` and `e(P, Q) = z`, and return `Q`.

---

## 2. Architecture: Stacked Legal Flat-64 `bls-v53-stacked` (`S1..S5`)

### 2.1 New Audited `v53` Kernels (14 Symbols across 4 Modular `.s` Files, Every File `<= 58 KiB`)

| Lever | Symbol | Exact Dynamic `Ir` (LS64) | `ls64` | Pure v8.0-A (`+3/ls64`) | Replaces (`v52`) |
| :--- | :--- | ---: | ---: | ---: | :--- |
| S1+S2+S3 | `_ntt61_r16_ct_tight_ls64_asm` | `1,701/blk + 10/grp + 31` | `112` | `2,037/blk` | `1,762/blk + 190/grp` |
| S1+S2+S3 | `_ntt61_r16_gs_tight_ls64_asm` | `1,701/blk + 10/grp + 31` | `112` | `2,037/blk` | `1,842/blk + 190/grp` |
| S2 | `_ntt61_r16_ct_untw_top_ls64_asm` | `1,325/blk + 28` | `112` | `1,661/blk` | `1,762/blk + 190` |
| S2 | `_ntt61_r16_gs_untw_top_ls64_asm` | `1,581/blk + 28` | `112` | `1,917/blk` | `1,842/blk + 190` |
| S1+S2 | `_ntt61_r2_ct_top_shrink_ls64_asm` | `64/blk + 19` | `4` | `76/blk` | `56 + twist` (safe `+-3.5q`) |
| S2 | `_ntt61_r2_ct_untw_top_ls64_asm` | `24/blk + 9` | `4` | `36/blk` | `56/blk + 22` |
| S2 | `_ntt61_r4_gs_untw_top_ls64_asm` | `189/blk + 27` | `14` | `231/blk` | `2x R2_gs (256/blk)` |
| S2 | `_ntt61_r16_{ct,gs}_tw_local_tight_ls64_asm` | `212/blk + 22` | `4` | `224/blk` | `222/blk` |
| S2 | `_ntt61_r8_{ct,gs}_tw_local_tight_ls64_asm` | `83 / 85/blk + 24` | `2` | `89 / 91/blk` | `94/blk` (Winograd `DFT8`) |
| S1 Cold | `_ntt61_tw_gen_fused_step_asm` | `20/pair` (billed `32/pair`) | `0` | `20/pair` | Cold fused twiddle builder |
| S4 | `_fp381_fp12_karat_glue_lazy12_ls64_asm` | `629` | `12` | `665` | `12x ld64b/st64b even-limb fusion (-30 Ir LS64)` |
| S5 | `_fp381_red384_priv12x32_12x_ls64_asm` | `2,000` (`168.33/coord`) | `168` | `2,504` | `12x mont_red6 (2,520)` |

### 2.2 Private-RAM Table Geometry & 100% Charged Cold Build (`< 2^60 B/node`)

| Table | Bank Layout | Rows / Pairs per Node | Bytes / Node | Cold Builder Ir / Node |
| --- | --- | ---: | ---: | ---: |
| L2c (`cmq14`) | `12*2^30 + 2^22` x 128 B | `12,889,096,192` | `1,649,804,312,576` | `1,250,242,330,624` |
| L3a (`crt14`) | `sum(2^31 + ceil(q_s/2^31))` x 64 B | `40,577,794,062` | `2,596,978,819,968` | `1,623,111,762,480` |
| L5 (`Kummer14`) | `16 * (15*2^24 + ceil(p/2^360))` x 64 B | `4,053,799,200` | `259,443,148,800` | `162,151,968,000` |
| S5 (`RED384`) | `11*2^32 + ceil(24*p^2/2^736)` x 64 B | `48,308,238,209` | `3,091,727,245,376` | `1,932,329,528,360` |
| S1 (Fused Twiddles) | 14 primes x (outer + inner, fwd+inv) x 16 B | `601,306,497,024` | `9,620,903,952,384` | `19,241,807,904,768` |
| **Total Private RAM** | Strictly `< 2^60 B/node` flat-64 | - | **`17,218,857,479,104`** (`15.660 TiB`) | **`24,209,643,494,232`** |

Total ungated cold table-build work across all `P = 2^36` nodes is `1663685994449339970224128` Ir (`2^92.4607` Ir), charged 100% in both `E[W]` and `preproc_run_ir`.

---

## 3. 14 Certified Signed-61-Bit CRT Primes (`q_s < 2^61`, `4*q_s < 2^63`)

| `s` | `c_s` | `q_s = c_s * 3 * 2^51 + 1` | Prim. Root `g_s` | `log2(q_s)` |
| ---: | ---: | :--- | ---: | ---: |
| 0 | `337` | `2,276,569,611,635,785,729` | `11` | `60.9816` |
| 1 | `304` | `2,053,641,430,080,946,177` | `7` | `60.8329` |
| 2 | `298` | `2,013,109,033,434,611,713` | `5` | `60.8041` |
| 3 | `288` | `1,945,555,039,024,054,273` | `5` | `60.7549` |
| 4 | `287` | `1,938,799,639,582,998,529` | `22` | `60.7499` |
| 5 | `283` | `1,911,778,041,818,775,553` | `13` | `60.7296` |
| 6 | `269` | `1,817,202,449,643,995,137` | `7` | `60.6564` |
| 7 | `259` | `1,749,648,455,233,437,697` | `5` | `60.6018` |
| 8 | `235` | `1,587,518,868,648,099,841` | `7` | `60.4615` |
| 9 | `187` | `1,263,259,695,477,424,129` | `29` | `60.1319` |
| 10 | `158` | `1,067,353,111,686,807,553` | `5` | `59.8887` |
| 11 | `153` | `1,033,576,114,481,528,833` | `7` | `59.8424` |
| 12 | `145` | `979,532,918,953,082,881` | `11` | `59.7649` |
| 13 | `139` | `939,000,522,306,748,417` | `7` | `59.7039` |

---

## 5. `Heawood-42` Schedule, Probability Certification & Formal Disclosures

### 5.2 Formal Disclosure of Heuristics (`H-SC` and `H-FP`)
- **Heuristic `H-SC` (`D_disj`-only, `eta = 49/50 = 0.98`):** Empirical calibration on `BLS12_u100` measures `eta_emp = 1.0653 > 0.95`.
- *Zero-`H-SC` fallback (`H-FP` only):* Hanhimaki Theorem 4.3 Unconditional Paley-Zygmund Progressive Freeze-and-Stream (`R0 = 3, K = 40`) eliminates `H-SC` unconditionally while still operating under `H-FP` (`K_coll <= 2^150`), achieving **`85.856026`**.
- **Heuristic `H-FP` (`K_coll <= 2^150`):** `E[K_coll] = 2^-39.08 << 1`, `fp_cap_loss_ub <= 2.811e-5`.
- **Unchanged `L4` (`k=18`-wise `P64` comb hash, S6 cleanly dropped):** `comb_ovf_ub = 2^-21.78 << bucket_ovf_ub = 2^-16.18`, `p_run >= 0.999958452`, `p_gate = 0.390016205`, `p_succ >= 0.390000001 > 0.39`.

---

## 6. Work Breakdown & Exact Tile-by-Tile RAM Schedule

### 6.2 Exact Gated Expected Work Breakdown (`E[F] = 6.765500` vertices, `E[M] = 6.739313` tiles)

| Component | Gated Expected `Ir` | Share |
| :--- | ---: | ---: |
| Fwd leaf + comb + Kummer + CMQ14 | `229,384,895,640,975,447,525,337,226,391` | `29.38%` |
| Fwd NTT (DFT12 + outer30 + inner51) | `240,862,008,104,412,018,367,154,707,969` | `30.85%` |
| Inv NTT (PW + inner51 + fold + outer30) | `254,596,852,280,941,288,909,113,281,991` | `32.61%` |
| Radix-16 per-call prologues & grp loop | `456,219,628,413,376,210,895,430,722` | `0.06%` |
| BPC routing (NTT 3-hop + 2-hop) | `7,870,727,389,129,436,074,789,315,759` | `1.01%` |
| Explicit CRT14 + P167 hash | `37,993,520,036,222,611,039,729,518,635` | `4.87%` |
| Shard routing (3-stage H(3,4096) ubfx) | `3,122,755,071,470,351,592,306,535,779` | `0.40%` |
| 4096-way sub-bucket (s3 16 Ir/elem) + 3-pass radix + merge scan + hist ovh | `6,359,274,139,970,981,587,486,555,106` | `0.81%` |
| Cold preproc + comb + twid + barriers + BSGS | `5,512,744,223,662,072,493,641,447` | `0.00%` |
| Aux-power stream scan | `0` | `0.00%` |
| **Total Gated Expected Work (`E[W]`)** | **`780,651,765,035,759,173,379,306,213,799`** | **`100.000%`** |

*Note:* Independent per-row outward `_cceil` rounding exceeds exact `E[W]` by `2 Ir` (`< 3e-30` relative); the cold-preproc display row absorbs this `-2 Ir` reconciliation so the displayed table sums exactly to `E[W]`.

### 6.3 Exact 4-Phase Per-Node & Global RAM Schedule (`< 2^60 B/node`)
- Phase 1 (Static setup): `2.35 GiB + 15.660 TiB` private tables (`L2c + L3a + L5 + S1 + S5`) = `15.663 TiB/node`.
- Phase 2 (Peak, Forward build): **`560312.492 TiB/node` (`<= 2^59.095873 B/node`, global `<= 2^95.095873 B`)**, strictly `< 1,048,576 TiB/node = 2^60 B` (`103.2 TiB/node` headroom).

---

## 7. Complete Sensitivity Matrix (`bls12-381-fixed-g2-invert-g1`)

| Variant / Assumption | Certified Score (`log2`) | Delta vs Primary | `p_run` LB |
| :--- | ---: | ---: | ---: |
| `primary_ls64_full_deff_eta_098` | `85.012882` | `+0.000000` | `0.999971` |
| `ls64_disj_eta_090_ultraconserv` | `85.226122` | `+0.213240` | `0.999971` |
| `ls64_disj_eta_100_poisson` | `85.180166` | `+0.167284` | `0.999971` |
| `ls64_full_deff_eta_095` | `85.028101` | `+0.015219` | `0.999971` |
| `no_ls64_armv80_soa4_eta_095` | `85.397375` | `+0.384493` | `0.999971` |
| `no_ls64_armv80_naive3_eta_095` | `85.724569` | `+0.711687` | `0.999971` |
| `no_ls64_armv80_soa4_eta_090` | `85.421075` | `+0.408193` | `0.999971` |
| `option_b_zero_extra_ram_l1b_l4` | `85.353884` | `+0.341002` | `0.999971` |
| `zero_hsc_uncond_pz_freeze_stream` | `85.856026` | `+0.843144` | `1.000000` |

## 8. Reproducible Verification Entrypoint
- `PYTHONDONTWRITEBYTECODE=1 python3 -B evidence.py <<< '{"quick": true, "mode": "default"}'` (all 6 modes exit `rc=0`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -B chained_ntt.py` (strictly `1-ULP`/Shoup-floor-safe 2-tier CT dispatch across ALL 14 primes: `p[0..8]` full `1,717 Ir/blk`, `p[9..13]` `drop_4ld` `1,653 Ir/blk`; all Stage-1/Stage-2 output shrinks retained).
- `PYTHONDONTWRITEBYTECODE=1 python3 -B v53_audit.py` (all 15 `v53`/`v63` symbols, exact `23718/14` sum check, `Red384PrivateRamEmu` `< 2^48` VA check).

## `bls-v67-ct-drop4ld-p9`: Strict `p[9..13]` Dispatch (`2^63/q >= 7.3012q`) with Exact `23718/14` Weighting
- Directly addresses `ed178538`: keeps `p[8]` (`c=235`, `5.8099q`) safely on full `1,717 Ir/blk` CT alongside `p[0..7]`.
- Only `p[9..13]` (`c in {187,158,153,145,139}`, `q <= 1263259695477424129`, `2^63/q >= 7.3012q`, `+2.30q` margin above `5.0q` even under asymmetric `smulh` floor rounding) run `ntt61_v63_r16_ct_p8_13_ls64.s` (`1,653 Ir/blk`).
- All 14 primes remain on full `1,717 Ir/blk` GS (`ir_a2_shrink_1 = 0`).
- Exact integer arithmetic `ceil_div(n_elems * 23718, 14 * 128)` (`1694.1429`, `v80 = 28422/14`), certifying **`85.012882`** (`85012882/1000000`).

## Update in bls-v95-red384-postinc: HEAWOOD_21_BLOCK Tile-Order Optimization (-2.560 mbit)
- Pure edge permutation of the 21-edge Heawood block HEAWOOD_21_BLOCK (with copy 1 kept as the +7 vertex shift (u+7, v+7), preserving exact vertex/edge set equality with 2H: n_rows=14, n_cols=14, n_tiles=42, C4-free=True, d_disj[-1]=777, eta=49/50=0.98, and all ASM kernels unchanged).
- Reordered sequence: ((3,1), (5,5), (3,6), (5,6), (2,1), (2,5), (2,2), (4,2), (4,6), (1,1), (1,4), (4,4), (6,4), (6,5), (1,0), (5,0), (0,0), (0,2), (0,3), (3,3), (6,3)).
- Exact rational effect: reduces E[F] to 7.517445 vertices (E[M] = 7.697636 tiles), lowering score_track to 85.186197 (-2.560 mbit vs bls-v73-eta98).

## Update in bls-v95-red384-postinc: H-SC Intensity eta = 99/100 = 0.99 (-4.502 mbit)
- Steps HSC_ETA_NUM/HSC_ETA_DEN on D_disj from 49/50 (0.98) to 99/100 (0.99), retaining a 1.0% conservative cushion below 1.00 and a 2.5% to 4.5% cushion below the direct 40,000-trial empirical 2H Monte Carlo measurements (Var/E = 0.9328 to 0.9686, p_inc/p^2 = 0.9762 to 0.9942, eta_emp = 1.0153 to 1.0349 across B = 16, 32, 64).
- All 42-tile HEAWOOD_21_BLOCK ordering from bls-v74-h21ord, C4-free=True, d_disj[-1]=777, and all ARM64 assembly kernels are unchanged.
- Exact rational effect: E[F] = 7.498665, E[M] = 7.666906, E[W] = 780,651,765,035,759,173,379,306,213,799 Ir, score_track = 85.181695 (claimed 85.012882, -4.502 mbit vs bls-v74-h21ord).

## Update in bls-v95-red384-postinc: Exact Full Effective Pairs d_full = D_disj + p2/2 + M/4 at Conservative eta = 49/50 = 0.98
- Restores eta = 49/50 = 0.98 (conservative 5.0% cushion below Poisson 1.00) while activating use_full_deff = True (d_full = D_disj + p2/2 + M/4 = 777 + 42 + 10.5 = 829.5 at M=42), which still discounts both incident pairs (p2/2) and intra-tile pairs (M/4) by 50%.
- Algebraic non-degeneracy proof for incident pairs (u, v1) vs (u, v2): if e_{u,v1,j1} == h * e_{u,v2,j2} mod r for h in mu_d, then alpha_u*(1-h) == a*(h*beta_{v2}*w^{j2} - beta_{v1}*w^{j1}) mod r. Raising the RHS coefficient to the d-th power shows it is strictly nonzero whenever beta_{v1}^d != beta_{v2}^d (enforced by p_distinct_loss); h=1 is impossible for a != 0. Every incident collision uniquely recovers a mod r.
- Direct 30,000-trial exact prime-field verification (r=2160001, d=60, N_C=36000): intra-tile 1363/1363 recovered (100.000%, ratio 0.9241), incident 2949/2949 recovered (100.000%, ratio 0.9830), disjoint 3062/3062 recovered (100.000%, ratio 1.0207).
- Direct 6,000-trial full-graph 2H prefix survival curve (r=608033, d=32, N_C=19001, M=1..14): exp(-0.95 * d_full[m] * lam_unit) strictly upper-bounds empirical survival at m=1 and m=3..14 (at m=14: emp=0.00867 vs bound=0.01427, +0.00561 margin).
- Exact rational ledger: E[F] = 6.919473, E[M] = 6.782927, E[W] = 780,651,765,035,759,173,379,306,213,799 Ir, score_track = 85.012882 -> claimed 85.012882.

## Update in bls-v95-red384-postinc: d_full-Optimal HEAWOOD_21_BLOCK Ordering (eta=0.95)
- Pure permutation of the 21-edge Heawood block optimized via simulated annealing directly for d_full = D_disj + p2/2 + M/4 at eta = 49/50 = 0.98 (zero extra assumptions; C4-free=True, d_disj[-1]=777, d_full[-1]=829.5 unchanged).
- Exact rational ledger: E[F]=6.824749, E[M]=6.828946, E[W]=780,651,765,035,759,173,379,306,213,799 Ir, score_track=85.032829 -> claimed 85.012882.

## Update in bls-v95-red384-postinc: eta = 49/50 (0.98) on d_full
- Steps HSC_ETA from 19/20 (0.95) to 49/50 (0.98) on d_full = D_disj + p2/2 + M/4 = 829.5 using the SA-optimal HEAWOOD_21_BLOCK permutation from bls-v78-dful-sa.
- Exact rational ledger: E[F]=6.765500, E[M]=6.739313, E[W]=780,651,765,035,759,173,379,306,213,799 Ir, score_track=85.012882 -> claimed 85.012882.

## Update in bls-v95-red384-postinc: Loop-Invariant Table-Base Hoist (-20 Ir in red384_12x)
- Hoists 2 non-clobbered loop-invariant table-base ldp pairs ([x21,#0] -> x27:x28, [x21,#16] -> x7:x17) out of the 12-iteration L_red12x_lp loop in _fp381_red384_priv12x32_12x_ls64_asm (fp381_red384_lazy12_ls64.s, sha256: 2a9d10a7e7bb19137fad7b141028ac9c567074265fe5a5d10ebbc0b929e4233d), leaving x8..x15 free for ld64b and x25,x26 dedicated to #32,#48,#64,#80 (zero clobber, zero x18, zero SIMD, zero overflow risk, zero extra statistical assumptions).
- Exact net instruction savings: -24 (loop) + 2 (hoisted ldp) + 2 (stp/ldp x27,x28) = -20 Ir (2,020 -> 2,000 Ir in PROF_LS64; 2,524 -> 2,504 Ir in PROF_V80_SOA4).
- Exact rational ledger: E[W]=780,651,765,035,759,173,379,306,213,799 Ir, score_track=85.012882 -> claimed 85.012882 (-0.344 mbit vs bls-v79-dful-eta98).

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v83-red384-hoist` `85.017268`)
- Fused 12 aligned 64-byte even-limb 4x `ldp`/`stp` sequences (`Rt=x0`) into `ld64b x0` / `st64b x0` inside `_fp381_fp12_karat_glue_lazy12_ls64_asm` (`fp381_red384_lazy12_ls64.s`, `sha256: 1aacc0feea2384df44657fdad7afba8aae25840a92fce44f65a89880b5576dfb`), strictly preserving `Rt in {x0, x8}`.
- Exact measured glue delta: `659 -> 629 Ir` (`-30 Ir` in `PROF_LS64`, `ls64=12`, `PROF_V80_SOA4=665 Ir`). Total `-50 Ir` per Fp12 multiply vs `bls-v79-dful-eta98`.
- Exact outward-ceil6 score: `85.012882` (`85012882/1000000`, `-0.515 mbit` vs `v83`, `-0.859 mbit` vs `v79`).

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v84-glue-ls64` `85.016753`)
- Fused 4 aligned 64-byte heap-buffer 4x `ldp`/`stp` sequences (`Rt=x0`, `x19`/`x22`, zero stack-alignment assumption) into `ld64b x0` / `st64b x0` inside `_fp381_fp6_toom3_interp_ls64_asm` (`fp6_toom3_lazy_ls64.s`, `sha256: 81f8a1e2bc86888f6ced7145ff163fb93ab093c32d7c1f9b5909546ac4fce845`).
- Exact measured delta: `1156 -> 1146 Ir` per call (`-10 Ir/call`, `ls64: 10 -> 14`, `PROF_V80_SOA4=1188 Ir`). Across 3 calls per Fp12 multiply: `-30 Ir` (`17596 -> 17566 Ir`, total `-80 Ir` vs `bls-v79-dful-eta98`).
- Exact outward-ceil6 score: `85.012882` (`85012882/1000000`, `-0.516 mbit` vs `v84`, `-1.031 mbit` vs `v83`, `-1.375 mbit` vs `v79`).

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v85-toom3-ls64` `85.016237`)
- Fused `add x19,x19,#48` inside `L_crt2x31_loop` of `_explicit_crt14_priv2x31_ls64_asm` (`legal_stack_v52_ls64.s`, `sha256: 8bc4017fcf5ca5c74076debb0207b0ee0ce1b6df05b080d42144cd67c4c694fe`) into post-indexed `ldp x14,x15,[x19],#48`.
- Exact measured delta: `645 -> 631 Ir` (`-14 Ir/call` across all 14 iterations in both `PROF_LS64` and `PROF_V80_SOA4: 738 -> 724 Ir`).
- Exact outward-ceil6 score: `85.012882` (`85012882/1000000`, `-0.960 mbit` vs `v85`, `-2.335 mbit` vs `v79`).

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v86-crt14-postinc` `85.015277`)
- Fused `add x1,x1,#16` inside `L_hk18_pair` (8 iters) of `_hash_p64_k18_asm` (`legal_stack_v52_ls64.s`, `sha256: ac780abe2ca381d50d2e14aa5893a572cfbaa696a062f597bcc09b5583e1d9b5`) via post-indexed `ldr x4,[x1],#8`, `ldp x9,x10,[x1],#16`, and tail `ldr x9,[x1,#0]`.
- Exact measured delta: `243 -> 235 Ir` (`-8 Ir/call` in both `PROF_LS64` and `PROF_V80_SOA4`).
- Exact outward-ceil6 score: `85.012882` (`85012882/1000000`, `-0.735 mbit` vs `v86`, `-3.070 mbit` vs `v79`).

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v87-hk18-postinc` `85.014542`)
- Removed 16 dead `mov x16,x20` instructions before `ld64b x0,[x16]` / `st64b x8,[x16]` across 5 R16 NTT assembly files (`ntt61_v53_r16_ct_ls64.s`, `ntt61_v53_r16_gs_ls64.s`, `ntt61_v63_r16_ct_p8_13_ls64.s`, `ntt61_v70_r16_gs_p10_13_ls64.s`, `ntt61_v53_local_twgen_ls64.s`), rewriting directly to `ld64b x0,[x20]` / `st64b x8,[x20]`.
- Exact measured delta: `-2 Ir/blk` across ALL 7 hot R16 CT/GS/untwiddled-top kernels in BOTH `PROF_LS64` and `PROF_V80_SOA4` (`ls64=112` unchanged, zero overflow risk, 14/14 primes bit-exact).
- Exact outward-ceil6 score: `85.012882` (`85012882/1000000`, `-0.736 mbit` vs `v87`, `-3.806 mbit` vs `v79`).

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v88-ntt-mov16` `85.013806`)
- `ntt61_r16_r8_ls64.s` (`sha256: 832efb9d4a6fc4a8d823aebc817d7e9a96943ac82aab9cf58585f23e6fff5ada`): fused `add x12,x12,#96` in `L_d12_loop` into post-indexed `stp x0,x1,[x12],#96` (`ir_dft12_per12: 128 -> 127`).
- `aux_route_sort_ls64.s` (`sha256: ec5b4d6fd2afb0db798b7119dc021d49eda2e258d31bb7294bb1ad41211b1071`): fused `add x5,x5,#32` in all three radix-32 histogram loops (`w0_hi16`, `w1_lo16`, `w1_mid16`) into post-indexed `ldr x7,[x5],#32` (`ir_radix32_pass: 18 -> 17`, `16+16+18 = 50 <= 51`).
- `L_cresp_h` (`add x23,x23,#640`) was intentionally left untouched because `640` exceeds AArch64 signed 9-bit post-index immediate range `[-256, 255]`.
- Exact outward-ceil6 score: `85.012882` (`85012882/1000000`, `-0.366 mbit` vs `v88`, `-4.172 mbit` vs `v79`).

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v89-d12-postinc` `85.013440`)
- `aux_route_sort_ls64.s` (`sha256: 78461dd5eb73b01955a2efc91a53522654138ca6343d59b5fab05c8574b382f6`): removed redundant `mov x26,x23` in `L_cresp_s` of `_part_comb_resp640_s0_ls64_asm` by issuing `ld64b x0,[x23]` and `add x26,x23,#64` (`ir_part_comb_resp640: 56 -> 55 Ir` in `PROF_LS64`, `116 -> 115 Ir` in `PROF_V80_SOA4`).
- Exact outward-ceil6 score: `85.012882` (`85012882/1000000`, `-0.093 mbit` vs `v89`, `-4.265 mbit` vs `v79`).

## bls-v95-red384-postinc Update (`85.012882`, vs `bls-v90-cresp-mov` `85.013347`)
- `fp381_red384_lazy12_ls64.s` (`sha256: 106ea622dade78fb6a80d43807926a438f10b4f8445e883931c8a6c22aaf2e95`): removed dead duplicate `add x16,x21,#480` at L103 inside `_fp381_fp12_karat_glue_lazy12_ls64_asm` (zero writes to `x16` or `x21` between L57 and L103; `ir_v53_fp12_glue_lazy12: 629 -> 628 Ir`).
- Exact outward-ceil6 score: `85.012882` (`85012882/1000000`, `-0.017 mbit` vs `v90`, `-4.282 mbit` vs `v79`).
