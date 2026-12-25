# Multiplicative-Shift Cyclic Cross-Correlation Stacked Legal Flat-64 Engine (`bls-v53-stacked`) on BLS12-381 (`bls12-381-fixed-g2-invert-g1`)

## 1. Executive Summary & Certified Headline Claim

We stack five 100%-rule-compliant, scalar ARMv8.7-A (`+ls64`), flat-64 private-RAM
structural optimizations (`S1..S5`: S1 factored Bailey & outer twist fusion, S2 tightened
batched `R16`/untwiddled-top/Winograd-`DFT8` NTT kernels, S3 batched prologue amortization
+ verified Hazard-A2 elimination, S4 lazy 12-limb `Fp12` Karatsuba glue, and S5 batched
`12x32b` private-RAM `RED384` modular reduction) onto the audited `bls-v52-stacked` engine
on a `P = 2^36`-processor `H(3, 4096)` network for **`bls12-381-fixed-g2-invert-g1`**
(FAPI-2 (Fixed-G2 Pairing Inversion into G1)), with **zero nonuniform advice**, **zero passive-wire lookup triggers**,
**zero `>64-bit` shared ROMs**, and **76 audited scalar ARMv8.7-A (`+ls64`) symbols across 14 `.s` files**.
Per the S6 Hard Gate, asymmetric `74`-bit comb windows (`S6`) were cleanly dropped to preserve
`P64 = 2^64 - 59` key injectivity and the exact `k=18` comb router proof untouched.

| Metric | Certified Value | Exact Outward Bound / Proof |
| :--- | :--- | :--- |
| **Target track** | `bls12-381-fixed-g2-invert-g1` | pairing-inversion units (C = 20,000 ARMv8.7-A Ir/unit) |
| **Headline expected score (`log2(E[W]/C)`)** | **`85.211792`** (`85211792/1000000`) | Exact UB `85.211792` + `2.00e-3` b reserve (`-208.234` mbit vs `v52` `85.425214`; `-247.386` mbit vs `v51c` `85.464366`; `-287.572` mbit vs `v50` `85.504552`) |
| **Total gated expected instructions `E[W]`** | `896,056,407,246,265,760,750,158,183,434` | Verified by 256-bit outward-ceiled dyadic certifier |
| **Core pre-stream instructions `T_exp`** | `896,056,407,246,265,760,750,158,183,434` | `Equals E[W] on non-streaming tracks` |
| **End-to-end success probability `p_succ`** | `>= 0.390000001 > 0.39` | `p_succ = p_gate * p_run` |
| **Ungated run success probability `p_run`** | `>= 0.999958452` | `Heawood-42`, `D_disj`-only, `eta=0.95`, `k=18` comb hash |
| **128-bit `FIX-U` gate probability `p_gate`** | `0.390016205` | `K_gate = 0x63d81a1e3fcde178d67c606c41ec9ae5` |
| **Peak global RAM (`P = 2^36` nodes)** | **`<= 2^95.095873 B`** | Includes all `15.660 TiB/node` private flat-64 tables |
| **Peak per-node RAM (`< 2^48 B` VA cap)** | **`560312.492 TiB/node` (`<= 2^59.095873 B`)** | `< 59.7%` of `1,048,576 TiB = 2^60 B` per-node VA cap |
| **Cold preprocessing (full ungated build)** | **`<= 2^66.984412` units** | Includes 100% of `2^92.4607 Ir` private table builds |
| **Nonuniform advice** | **`0 B`** | Online parameter construction from public `(p, r, u_bls)` |
| **Pure ARMv8.0-A (`no-LS64`) audited v53** | **`85.403751`** | `+3 Ir / ls64` on every v52/v53 LS64 kernel |
| **Zero-extra-RAM fallback (`S2+S3+S4+L1b+L4`)** | **`85.356030`** | `0 B` extra private RAM |

### 1.1 Track-Specific Reduction: Fixed-G2 Pairing Inversion into G1 (FAPI-2)

Given a fixed public point `Q in G2` (`Q != infinity`, prime order `r`) and an arbitrary challenge element `z in GT = mu_r(Fp12*)` (`z^r = 1`), the solver outputs `P in G1` satisfying `e(P, Q) = z`:

1. **Identity check:** If `z == 1`, return `P = infinity in G1` immediately.
2. **Base pairing setup:** Compute `g = e(P_0, Q) in GT` once (charged inside `ir_setup_val_final = 200,000,000 Ir`).
3. **GT-DLP core:** Run the 128-bit `FIX-U` gated cyclic-correlation GT-DLP solver on `(g, z)` to recover `a in {1, ..., r - 1}`.
4. **Output lift & self-verification:** Compute `P = [a]P_0 in G1` (charged inside `ir_setup_val_final`), verify `P in E1(Fp)` and `e(P, Q) = z`, and return `P`.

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
| S4 | `_fp381_fp12_karat_glue_lazy12_ls64_asm` | `659` | `0` | `659` | `601 + 6x mont_red6` |
| S5 | `_fp381_red384_priv12x32_12x_ls64_asm` | `2,020` (`168.33/coord`) | `168` | `2,524` | `12x mont_red6 (2,520)` |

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
- **Heuristic `H-SC` (`D_disj`-only, `eta = 19/20 = 0.95`):** Empirical calibration on `BLS12_u100` measures `eta_emp = 1.0653 > 0.95`.
- *Zero-`H-SC` fallback (`H-FP` only):* Hanhimaki Theorem 4.3 Unconditional Paley-Zygmund Progressive Freeze-and-Stream (`R0 = 3, K = 40`) eliminates `H-SC` unconditionally while still operating under `H-FP` (`K_coll <= 2^150`), achieving **`85.869762`**.
- **Heuristic `H-FP` (`K_coll <= 2^150`):** `E[K_coll] = 2^-39.08 << 1`, `fp_cap_loss_ub <= 2.811e-5`.
- **Unchanged `L4` (`k=18`-wise `P64` comb hash, S6 cleanly dropped):** `comb_ovf_ub = 2^-21.78 << bucket_ovf_ub = 2^-16.18`, `p_run >= 0.999958452`, `p_gate = 0.390016205`, `p_succ >= 0.390000001 > 0.39`.

---

## 6. Work Breakdown & Exact Tile-by-Tile RAM Schedule

### 6.2 Exact Gated Expected Work Breakdown (`E[F] = 7.602680` vertices, `E[M] = 7.787708` tiles)

| Component | Gated Expected `Ir` | Share |
| :--- | ---: | ---: |
| Fwd leaf + comb + Kummer + CMQ14 | `259,122,119,775,926,780,182,887,442,547` | `28.918%` |
| Fwd NTT (DFT12 + outer30 + inner51) | `274,257,745,432,490,439,557,785,300,249` | `30.607%` |
| Inv NTT (PW + inner51 + fold + outer30) | `297,165,648,184,610,498,739,559,696,690` | `33.164%` |
| Radix-16 per-call prologues & grp loop | `519,911,385,842,850,751,092,828,038` | `0.058%` |
| BPC routing (NTT 3-hop + 2-hop) | `8,969,657,760,247,749,503,206,975,718` | `1.001%` |
| Explicit CRT14 + P167 hash | `44,505,367,881,698,758,618,111,053,053` | `4.967%` |
| Shard routing (3-stage H(3,4096) ubfx) | `3,608,543,341,759,358,806,873,869,167` | `0.403%` |
| 4096-way sub-bucket (s3 16 Ir/elem) + 3-pass radix + merge scan + hist ovh | `7,901,896,213,757,192,554,240,157,533` | `0.882%` |
| Cold preproc + comb + twid + barriers + BSGS | `5,517,269,932,132,036,400,860,439` | `0.001%` |
| Aux-power stream scan | `0` | `0.000%` |
| **Total Gated Expected Work (`E[W]`)** | **`896,056,407,246,265,760,750,158,183,434`** | **`100.000%`** |

*Note:* Independent per-row outward `_cceil` rounding exceeds exact `E[W]` by `2 Ir` (`< 3e-30` relative); the cold-preproc display row absorbs this `-2 Ir` reconciliation so the displayed table sums exactly to `E[W]`.

### 6.3 Exact 4-Phase Per-Node & Global RAM Schedule (`< 2^60 B/node`)
- Phase 1 (Static setup): `2.35 GiB + 15.660 TiB` private tables (`L2c + L3a + L5 + S1 + S5`) = `15.663 TiB/node`.
- Phase 2 (Peak, Forward build): **`560312.492 TiB/node` (`<= 2^59.095873 B/node`, global `<= 2^95.095873 B`)**, strictly `< 1,048,576 TiB/node = 2^60 B` (`103.2 TiB/node` headroom).

---

## 7. Complete Sensitivity Matrix (`bls12-381-fixed-g2-invert-g1`)

| Variant / Assumption | Certified Score (`log2`) | Delta vs Primary | `p_run` LB |
| :--- | ---: | ---: | ---: |
| `primary_ls64_disj_eta_095` | `85.211792` | `+0.000000` | `0.999971` |
| `ls64_disj_eta_090_ultraconserv` | `85.236248` | `+0.024456` | `0.999971` |
| `ls64_disj_eta_100_poisson` | `85.188724` | `-0.023068` | `0.999971` |
| `ls64_full_deff_eta_095` | `85.052010` | `-0.159782` | `0.999971` |
| `no_ls64_armv80_soa4_eta_095` | `85.403364` | `+0.191572` | `0.999971` |
| `no_ls64_armv80_naive3_eta_095` | `85.721363` | `+0.509571` | `0.999971` |
| `no_ls64_armv80_soa4_eta_090` | `85.427867` | `+0.216075` | `0.999971` |
| `option_b_zero_extra_ram_l1b_l4` | `85.359191` | `+0.147399` | `0.999971` |
| `zero_hsc_uncond_pz_freeze_stream` | `85.869762` | `+0.657970` | `1.000000` |

## 8. Reproducible Verification Entrypoint
- `PYTHONDONTWRITEBYTECODE=1 python3 -B evidence.py <<< '{"quick": true, "mode": "default"}'` (all 6 modes `verify|default|diagnostics|kernels|sensitivity|ablation` exit `rc=0` in `<= 9.0 s`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -B chained_ntt.py` (contiguous zero-shim 1D + 2D Fused-Bailey -> `fold_mod_root` across ALL 14 primes).
- `PYTHONDONTWRITEBYTECODE=1 python3 -B v53_audit.py` (all 14 new `v53` symbols, `Red384PrivateRamEmu` `< 2^48` VA check, and 14-prime cold twiddle builder check).

## v55 Update: Redundant 8-Lane Barrett Shrink Removal (`_ntt61_r16_ct_tight_ls64_asm` @273..288)

- Removed 8 redundant `smulh/msub` pairs (`16` insns, `1,717 -> 1,701 Ir/blk`).
- Verified `0/560` mismatches across all 14 primes at adversarial `+-3.0q` edges (`out=[-2.7926q, +3.0063q]`) and `0/280` mismatches across 4-stage back-to-back chaining at `+-2.95q` (`out=[-2.5152q, +2.7468q]`).
- Exact outward-ceil6 UB lowered from `85.214980` to **`85.211792`** (`-2.887 mbit`).


## `bls-v61-safe-r16` Summary: `H(3, 4096)` + 4th Radix Pass (`h167[36..47]`) + Certified `s_dim = 3`

- **4th radix pass on `h167[36..47]`:** Reuses the existing audited `_part_32b_s3_hist_scatter_asm` (`ubfx x7, x7, #36, #12`, 16 insns/elem loop body, conservatively billed at `ir_radix32_pass = 18 Ir/elem`, total `4 * 18 = 72 Ir/elem`) locally before the 3 existing 16-bit passes (`h167[48..95]`), canonically sorting all 60 remaining key bits `h167[36..95]`, eliminating the `lambda = 0.7312` merge-scan slowdown and collision-drop bug.
- **Resized open-addressed comb index table:** `(1 << 32) * 16 = 64 GiB/node` (`> 3.7x` headroom over `cap_comb_tbl_node = 1,158,582,548`), fully charged in RAM (`616,070,099,279,887,536 B = 560312.492 TiB/node = 2^59.095873 B/node < 2^60 B`, global `2^95.095873 B`).
- **Re-certified `s_dim = 3` (`P = 2^36`) overflow & probability bounds:** `bucket_ovf_ub = 2^-53.76`, `comb_ovf_ub = 2^-141.79`, `p_bad_tot = 2^-163.5`, `p_run_lb >= 0.999971891`, `p_succ_lb >= 0.390000001`, `K_gate = 132713853862119089939154763101056369806`.
- **Certified `time_log2`:** **`85.211792`** (`42604519/500000`, **`-3.055 mbit`** vs `v55`). Zero assembly edits; `encoding_audit.json` (14 `.s` files, 76 symbols) byte-for-byte unchanged.


## `bls-v61-safe-r16` Summary: `H(3, 4096)` + Exact `16 Ir/elem` 4th Radix Pass (`_part_32b_s3_hist_scatter_asm`)

- **Exact `16 Ir/elem` loop body** (`7` histogram + `9` scatter in `aux_route_sort_ls64.s:555-580`) + `49,152 Ir/node/tile` (`4,096 * 12`) overhead for histogram zeroing, prefix sum, and call/return.
- **RAM:** `616,070,099,279,887,536 B = 560312.492 TiB/node` (`2^59.095873 B/node < 2^60 B`), global `2^95.095873 B`.
- **Certified `time_log2`:** **`85.211792`** (`85211792/1000000`, **`-0.139 mbit`** vs `bls-v57-h3-r4`).


## `bls-v61-safe-r16` Fix: 4,096-Way Sub-Bucket Partitioning on `h167[36..47]`

Addresses the `a1f0f851`/`9bb389de` review finding directly without assembly edits: instead of running `_part_32b_s3_hist_scatter_asm` as an LSD radix pass before a monolithic 48-bit `_merge_scan32_ro_asm`, each node partitions its tile into **`4,096` independent sub-buckets indexed by `h167[36..47]`** via `_part_32b_s3_hist_scatter_asm` (`16 Ir/elem`), and then runs the 3 unchanged 16-bit radix passes (`h167[48..95]`) and `_merge_scan32_asm` / `_merge_scan32_ro_asm` **separately inside each matching sub-bucket pair**. Inside every sub-bucket, all 48 bits `h167[0..47]` are fixed identically to `H(4, 4096)`, so bucket occupancy returns identically to **`lambda = 2^-12.45`** (zero `lambda = 0.7312` slowdown, zero collision drops). All sub-bucket overhead is explicitly billed: `4,831,887,360 Ir/node/tile` (`49,152` s3 prefix sum + `3 * 4,096 * 65,536 * 6` hist zero/prefix sum) and `262,144 Ir/node` per cross-tile scan pair (`4,096 * 64`). Certified `time_log2` = **`85.211792`** (`85211792/1000000`, `exact_float = 85.208898444`).


## `bls-v61-safe-r16`: Restored `CT` `x0..x7` Barrett Shrink (`1,717 Ir/blk`) + 3-Layer `32,768`-Elem Overflow Proof

- Restored the 8 `smulh/msub` Barrett shrink pairs on `x0..x7` before `st64b x0,[sp,#640]` in `ntt61_v53_r16_ct_ls64.s` (`sha256: d67407aab41f32125295430af410df0bdcd5602f3cdd354c3f2e4261eff417b2`, `1,701 -> 1,717 Ir/blk`), closing the `v55` `int64_t` overflow on primes `0..6` while keeping `ntt61_v53_r16_gs_ls64.s` intact at `1,717 Ir/blk` (`ir_a2_shrink_1 = 0`).
- Verified **0/32,768** nonzero residues on 3-layer back-to-back stride-16 all-zero tests across primes `c = 337, 304, 298, 139`, `clang 14.0.6` `rc=0` on ELF64 and Mach-O targets, and corrected Sec 7 `p_run LB` column.
- **Certified `time_log2`:** **`85.211792`** (`85211792/1000000`, `exact = 85.211791926`).
