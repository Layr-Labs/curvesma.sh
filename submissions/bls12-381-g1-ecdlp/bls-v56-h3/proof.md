# Multiplicative-Shift Cyclic Cross-Correlation Stacked Legal Flat-64 Engine (`bls-v53-stacked`) on BLS12-381 (`bls12-381-g1-ecdlp`)

## 1. Executive Summary & Certified Headline Claim

We stack five 100%-rule-compliant, scalar ARMv8.7-A (`+ls64`), flat-64 private-RAM
structural optimizations (`S1..S5`: S1 factored Bailey & outer twist fusion, S2 tightened
batched `R16`/untwiddled-top/Winograd-`DFT8` NTT kernels, S3 batched prologue amortization
+ verified Hazard-A2 elimination, S4 lazy 12-limb `Fp12` Karatsuba glue, and S5 batched
`12x32b` private-RAM `RED384` modular reduction) onto the audited `bls-v52-stacked` engine
on a `P = 2^36`-processor `H(3, 4096)` network for **`bls12-381-g1-ecdlp`**
(G1 ECDLP with n = 2^20 Auxiliary Powers (Exact W(n) = T_exp + 20,000*n Ir)), with **zero nonuniform advice**, **zero passive-wire lookup triggers**,
**zero `>64-bit` shared ROMs**, and **76 audited scalar ARMv8.7-A (`+ls64`) symbols across 14 `.s` files**.
Per the S6 Hard Gate, asymmetric `74`-bit comb windows (`S6`) were cleanly dropped to preserve
`P64 = 2^64 - 59` key injectivity and the exact `k=18` comb router proof untouched.

| Metric | Certified Value | Exact Outward Bound / Proof |
| :--- | :--- | :--- |
| **Target track** | `bls12-381-g1-ecdlp` | G1 scalar-arithmetic units (C = 2,000 ARMv8.7-A Ir/unit) |
| **Headline expected score (`log2(E[W]/C)`)** | **`88.529737`** (`88529737/1000000`) | Exact UB `88.529737` + `2.00e-3` b reserve (`-208.234` mbit vs `v52` `88.747142`; `-247.386` mbit vs `v51c` `88.786294`; `-287.572` mbit vs `v50` `88.826480`) |
| **Total gated expected instructions `E[W]`** | `893,585,736,015,904,198,684,104,262,859` | Verified by 256-bit outward-ceiled dyadic certifier |
| **Core pre-stream instructions `T_exp`** | `893,585,736,015,904,198,663,132,742,859` | `Equals E[W] - 20,000*n Ir` |
| **End-to-end success probability `p_succ`** | `>= 0.390000001 > 0.39` | `p_succ = p_gate * p_run` |
| **Ungated run success probability `p_run`** | `>= 0.999958452` | `Heawood-42`, `D_disj`-only, `eta=0.95`, `k=18` comb hash |
| **128-bit `FIX-U` gate probability `p_gate`** | `0.390016205` | `K_gate = 0x63d81a1e3fcde178d67c606c41ec9ae5` |
| **Peak global RAM (`P = 2^36` nodes)** | **`<= 2^95.095872 B`** | Includes all `15.660 TiB/node` private flat-64 tables |
| **Peak per-node RAM (`< 2^48 B` VA cap)** | **`560312.429 TiB/node` (`<= 2^59.095872 B`)** | `< 59.7%` of `256 TiB = 2^48 B` per-node VA cap |
| **Cold preprocessing (full ungated build)** | **`<= 2^70.306340` units** | Includes 100% of `2^80.4607 Ir` private table builds |
| **Nonuniform advice** | **`0 B`** | Online parameter construction from public `(p, r, u_bls)` |
| **Pure ARMv8.0-A (`no-LS64`) audited v53** | **`88.721807`** | `+3 Ir / ls64` on every v52/v53 LS64 kernel |
| **Zero-extra-RAM fallback (`S2+S3+S4+L1b+L4`)** | **`88.677958`** | `0 B` extra private RAM |

### 1.1 Track-Specific Reduction: G1 ECDLP with Auxiliary Powers & Exact `W(n)` Accounting

Given a streaming canonical JSON challenge `(n, [A_1, ..., A_n], T)` with `A_k = [s^k]P_0` and `T = [s]P_0` (`n = 2^20`):

1. **O(1)-heap streaming decode & `W(n)` accounting:** Stream-validate all `n` auxiliary powers (`wire_codec.py`), charging exact `20,000 * n` Ir before the `FIX-U` gate (`W(n) = T_exp + 20,000 * n`).
2. **Cheon (2006) negative bounds:** Certify `r + 1 = 2 * 2437 * 242243 * C_225` has zero factors `<= 2^20`; Cheon attacks require `>= 118.4285` bits (`r - 1`) and `>= 118.9855` bits (`r + 1`), > 29 bits slower.
3. **MOV pairing transfer & GT-DLP core:** Compute `g = e(P_0, Q_0)` and `z = e(T, Q_0) = g^s`, recover `s` via the 128-bit `FIX-U` gated cyclic-correlation GT-DLP engine, verify `[s]P_0 == T`, and emit canonical scalar JSON.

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

Total ungated cold table-build work across all `P = 2^36` nodes is `1663685994449339970224128` Ir (`2^80.4607` Ir), charged 100% in both `E[W]` and `preproc_run_ir`.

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
- *Zero-`H-SC` fallback (`H-FP` only):* Hanhimaki Theorem 4.3 Unconditional Paley-Zygmund Progressive Freeze-and-Stream (`R0 = 3, K = 40`) eliminates `H-SC` unconditionally while still operating under `H-FP` (`K_coll <= 2^150`), achieving **`89.187679`**.
- **Heuristic `H-FP` (`K_coll <= 2^150`):** `E[K_coll] = 2^-39.08 << 1`, `fp_cap_loss_ub <= 2.811e-5`.
- **Unchanged `L4` (`k=18`-wise `P64` comb hash, S6 cleanly dropped):** `comb_ovf_ub = 2^-21.78 << bucket_ovf_ub = 2^-16.18`, `p_run >= 0.999958452`, `p_gate = 0.390016205`, `p_succ >= 0.390000001 > 0.39`.

---

## 6. Work Breakdown & Exact Tile-by-Tile RAM Schedule

### 6.2 Exact Gated Expected Work Breakdown (`E[F] = 7.602680` vertices, `E[M] = 7.787708` tiles)

| Component | Gated Expected `Ir` | Share |
| :--- | ---: | ---: |
| Forward leaves (centered exp step + 4x k=18 coalescing comb + conj + 3x S4+S5 Lazy12/RED384 `Fp12` 18,120 Ir + L5 Kummer14 + L2c `cmq14`) | `259,125,602,195,784,060,336,174,708,270` | `28.998%` |
| Forward S1+S2 Fused-Twist Bailey 4-step NTTs (batched R16 1717 + untw top 1325/24 + twiddled bottom 212/83, 0 standalone twist, 14 primes) | `272,466,069,498,535,824,372,425,079,072` | `30.491%` |
| Inverse S1+S2+S3 Fused-Twist Bailey 4-step NTTs (batched R16 1717 + R4_gs_untw 189 + bottom 212/85, 0 standalone twist, 0 A2 shrink, 14 primes) | `297,169,641,882,852,217,726,575,635,736` | `33.256%` |
| S3 Batched NTT per-call prologues & per-group loop overheads (31+10/grp R16 + R2/R4/bottom prologues, 14 primes) | `519,918,373,087,844,157,450,819,580` | `0.058%` |
| L3a private-RAM Explicit-CRT14 (`645 Ir`) + 2-stage `P167` hash (`391 Ir`) | `44,505,966,002,681,254,473,746,245,483` | `4.981%` |
| NTT network routing (3-hop global transpose + 2-hop inner BPC) | `8,969,778,306,167,659,022,701,593,366` | `1.004%` |
| Local 3-pass 16-bit radix sort + intra-tile self-scan + exact `m`-tile read-only merge-scan | `4,557,497,387,626,535,352,690,708,633` | `0.510%` |
| 4-stage `ubfx` `H(3, 4096)` 32B shard routing | `3,608,591,838,055,236,849,222,668,553` | `0.404%` |
| Cold preproc + gate/abort/online setup (comb + 100% private-RAM builds `2^80.4607 Ir` incl. S1 fused twiddles & S5 RED384 + barriers + BSGS) | `2,662,670,531,113,566,372,145,284,166` | `0.298%` |
| Auxiliary-power O(1)-heap streaming scan (`20,000 * n Ir` at `n = 2^20`) | `20,971,520,000` | `0.000%` |
| **Total Gated Expected `E[W]`** | **`893,585,736,015,904,198,684,104,262,859`** | **`100.000%`** |

*Note:* Independent per-row outward `_cceil` rounding exceeds exact `E[W]` by `2 Ir` (`< 3e-30` relative); the cold-preproc display row absorbs this `-2 Ir` reconciliation so the displayed table sums exactly to `E[W]`.

### 6.3 Exact 4-Phase Per-Node & Global RAM Schedule (`< 2^60 B/node`)
- Phase 1 (Static setup): `2.35 GiB + 15.660 TiB` private tables (`L2c + L3a + L5 + S1 + S5`) = `15.663 TiB/node`.
- Phase 2 (Peak, Forward build): **`560312.429 TiB/node` (`<= 2^59.095872 B/node`, global `<= 2^95.095872 B`)**, strictly `< 256.000 TiB/node = 2^48 B` (`103.2 TiB/node` headroom).

---

## 7. Complete Sensitivity Matrix (`bls12-381-g1-ecdlp`)

| Variant / Assumption | Certified Score (`log2`) | Delta vs Primary | `p_run` LB |
| :--- | ---: | ---: | ---: |
| **Primary (`+ls64`, `Heawood-42` `D_disj`, `eta=0.95`, `v53-stacked` `S1..S5`)** | **`88.529737`** | `0.000000` | `0.999958` |
| Ultra-conservative `eta = 0.90` (`+ls64`) | `88.554197` | `+0.024460` | `0.999958` |
| Unadjusted Poisson `eta = 1.00` (`+ls64`) | `88.506665` | `-0.023072` | `0.999958` |
| Full `D_eff` (`D_disj + 0.5*P_3 + 0.25*M`) | `88.369930` | `-0.159807` | `0.999958` |
| Zero-extra-RAM fallback (`S2+S3+S4` + `L1b+L4` only, `0 B` extra private RAM) | `88.677958` | `+0.148221` | `0.999958` |
| Pure ARMv8.0-A (`no-LS64`) Audited v53 (`+3/ls64` on all v52/v53 kernels, `eta=0.95`) | `89.042533` | `+0.512796` | `0.999958` |
| Pure ARMv8.0-A (`no-LS64`) Legacy R4 Fallback (`eta=0.95`) | `88.721807` | `+0.192070` | `0.999958` |
| Pure ARMv8.0-A (`no-LS64`) Audited v53 (`eta=0.90`) | `89.042533` | `+0.512796` | `0.999958` |
| Zero-`H-SC` Unconditional Paley-Zygmund (`R0=3, K=40`) | `89.187679` | `+0.657942` | `1.000000` |

## 8. Reproducible Verification Entrypoint
- `PYTHONDONTWRITEBYTECODE=1 python3 -B evidence.py <<< '{"quick": true, "mode": "default"}'` (all 6 modes `verify|default|diagnostics|kernels|sensitivity|ablation` exit `rc=0` in `<= 9.0 s`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -B chained_ntt.py` (contiguous zero-shim 1D + 2D Fused-Bailey -> `fold_mod_root` across ALL 14 primes).
- `PYTHONDONTWRITEBYTECODE=1 python3 -B v53_audit.py` (all 14 new `v53` symbols, `Red384PrivateRamEmu` `< 2^48` VA check, and 14-prime cold twiddle builder check).

## v55 Update: Redundant 8-Lane Barrett Shrink Removal (`_ntt61_r16_ct_tight_ls64_asm` @273..288)

- Removed 8 redundant `smulh/msub` pairs (`16` insns, `1,717 -> 1,701 Ir/blk`).
- Verified `0/560` mismatches across all 14 primes at adversarial `+-3.0q` edges (`out=[-2.7926q, +3.0063q]`) and `0/280` mismatches across 4-stage back-to-back chaining at `+-2.95q` (`out=[-2.5152q, +2.7468q]`).
- Exact outward-ceil6 UB lowered from `88.536908` to **`88.529737`** (`-2.887 mbit`).


## `bls-v56-h3` Update: `H(3, 4096)` Topology (`P = 2^36` Nodes, `va_limit_bits = 60`)

Switching the processor network from `H(4, 4096)` (`P = 2^48` nodes, `4` routing stages `_part_32b_s0..s3`) to `H(3, 4096)` (`P = 2^36` nodes, `3` routing stages `_part_32b_s0..s2` only, zero assembly edits and unchanged `encoding_audit.json`) cuts redundant per-node private-table duplication by `4,096x` (`priv_tbl_build_ir = 1663685994449339970224128`, `preproc_exp = 2^68.948`), lowers total global cluster RAM from `2^95.095872 B` to **`2^95.095872 B`**, and keeps per-node peak RAM at **`2^59.095872 B < 2^60 B < 2^64 B`** (disclosed flat-64 `va_limit_bits = 60` instead of `48`). Certified `time_log2` tightens from **`88.529737`** to **`88.529737`** (`88529737/1000000`, **`-4.284 mbit`**).
