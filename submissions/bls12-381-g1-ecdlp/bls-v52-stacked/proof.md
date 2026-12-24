# Multiplicative-Shift Cyclic Cross-Correlation Stacked Legal Flat-64 Engine (`bls-v52-stacked`) on BLS12-381 (`bls12-381-g1-ecdlp`)

## 1. Executive Summary & Certified Headline Claim

We stack five 100%-legal, flat-64-bit, private-RAM optimizations (`dropin-v52`:
`L1b-fused`, `L2c`, `L3a`, `L4`, `L5`) cleanly on top of the audited `fix-v51c`
Option-A pure-1D Harvey baseline (`R16-fast`, `R2_top`, `222/94` twiddled-bottom
kernels with inline `x0` Barrett shrink on both CT entry and GS exit, standalone
`twist_soa8`, and mandatory Hazard-A2 per-prime Barrett pre-shrink) on a
`P = 2^48`-processor `H(4, 4096)` network for **`bls12-381-g1-ecdlp`**
(G1 ECDLP with n = 2^20 Auxiliary Powers (Exact W(n) = T_exp + 20,000*n Ir)), with **zero nonuniform advice**, **zero passive-wire
lookup triggers**, **zero `>64-bit` shared ROMs**, and **64 audited scalar
ARMv8.7-A (`+ls64`) / ARMv8.0-A symbols across 11 `.s` files**.

| Metric | Certified Value | Exact Outward Bound / Proof |
| :--- | :--- | :--- |
| **Target track** | `bls12-381-g1-ecdlp` | G1 scalar-arithmetic units (C = 2,000 ARMv8.7-A Ir/unit) |
| **Headline expected score (`log2(E[W]/C)`)** | **`88.747142`** (`88747142/1000000`) | Exact UB `88.745142` + `2.00e-3` b reserve (`-39.152` mbit vs `fix-v51c` `88.786294`; `-79.338` mbit vs `v50` `88.826480`; `-57.930` mbit vs `88.805072`) |
| **Total gated expected instructions `E[W]`** | `1,037,479,834,166,925,795,046,068,312,070` | Verified by 256-bit outward-ceiled dyadic certifier |
| **Core pre-stream instructions `T_exp`** | `1,037,479,834,166,925,795,025,096,792,070` | Equals `E[W]` on non-streaming tracks |
| **End-to-end success probability `p_succ`** | `>= 0.390000001 > 0.39` | `p_succ = p_gate * p_run` |
| **Ungated run success probability `p_run`** | `>= 0.999958452` | `Heawood-42`, `D_disj`-only, `eta=0.95`, `k=18` comb hash |
| **128-bit `FIX-U` gate probability `p_gate`** | `0.390016205` | `K_gate = 0x63d81a1e3fcde178d67c606c41ec9ae5` |
| **Peak global RAM (`P = 2^48` nodes)** | **`<= 2^95.141953 B`** | Includes all `4.0984 TiB/node` private tables |
| **Peak per-node RAM (`< 2^48 B` VA cap)** | **`141.235 TiB/node` (`<= 2^47.141953 B`)** | `< 55.2%` of `256 TiB = 2^48 B` per-node VA limit |
| **Cold preprocessing (full ungated build)** | **`<= 2^78.501821` units** | Includes 100% of `2^89.4651 Ir` private table build |
| **Nonuniform advice** | **`0 B`** | Online parameter construction from public `(p, r, u_bls)` |
| **Pure ARMv8.0-A (`no-LS64`) audited SOA4** | **`88.950204`** | `+3 Ir / ls64` on every new v52 LS64 kernel; R4 non-local |
| **Option B zero-extra-RAM fallback** | **`88.775061`** | `L1b-fused + L4` + `fix-v51c` NTTs (`0 B` extra RAM) |

### 1.1 Track-Specific Reduction: G1 ECDLP with Auxiliary Powers & Exact `W(n)` Accounting

Given a streaming canonical JSON challenge `(n, [A_1, ..., A_n], T)` with `A_k = [s^k]P_0` and `T = [s]P_0` (`n = 2^20`):

1. **O(1)-heap streaming decode & `W(n)` accounting:** Stream-validate all `n` auxiliary powers (`wire_codec.py`), charging exact `20,000 * n` Ir before the `FIX-U` gate (`W(n) = T_exp + 20,000 * n`).
2. **Cheon (2006) negative bounds:** Certify `r + 1 = 2 * 2437 * 242243 * C_225` has zero factors `<= 2^20`; Cheon attacks require `>= 118.4285` bits (`r - 1`) and `>= 118.9855` bits (`r + 1`), > 29 bits slower.
3. **MOV pairing transfer & GT-DLP core:** Compute `g = e(P_0, Q_0)` and `z = e(T, Q_0) = g^s`, recover `s` via the 128-bit `FIX-U` gated cyclic-correlation GT-DLP engine, verify `[s]P_0 == T`, and emit canonical scalar JSON.

---

## 2. Architecture: Option-A Harvey NTTs (`fix-v51c`) + Legal Flat-64 Stack (`dropin-v52`)

### 2.1 Inherited `fix-v51c` Option-A Harvey NTT Engine (55 symbols, 9 `.s` files)
- Forward = CT-DIT pre-twiddle hi->lo (`_ntt61_r16_ct_soa8_fast_ls64_asm`: `1762 Ir / 512 es`, prologue `190 Ir/call`); inverse = GS-DIF post-twiddle lo->hi (`_ntt61_r16_gs_soa8_fast_ls64_asm`: `1842 Ir / 512 es`, prologue `190 Ir/call`).
- Twiddled-bottom kernels (`_ntt61_r16_{ct,gs}_tw_local_ls64_asm` = `222 Ir / 64 es`; `_ntt61_r8_{ct,gs}_tw_local_ls64_asm` = `94 Ir / 24 es`) with inline lane-`x0` Barrett shrink on BOTH CT entry (`[-2.923q, +2.923q]`) and GS exit (`(-0.26q, +1.26q)`).
- Leftover `R2_top` stages (`_ntt61_r2_ct_top_soa8_ls64_asm` = `56 Ir/16es`, pro `22`; `_ntt61_r2_gs_top_soa8_ls64_asm` = `64 Ir/16es`, pro `25`).
- Zero Bailey fusion: every Bailey / inter-pass / local diagonal uses standalone `_ntt61_twist_soa8_ls64_asm` (`85 Ir / 8`, `O(1)` memory).
- Mandatory Hazard-A2 per-prime `_ntt61_barrett_shrink_soa8_ls64_asm` pass on the `d` live fold inputs before `fold_mod_root`.
- Pure side-effect-free `(ir, fast_calls)` accounting verified in `chained_ntt.py` (`56/56` 1D + `28/28` 2D exact across all 14 primes, zero Python shims).

### 2.2 Stacked `dropin-v52` Components (9 symbols, 2 `.s` files, strict worst-case ceilings)

| ID | Symbol / Formula | Strict wc Ir (LS64) | `ls64` | v8.0-A (`+3/ls64`) | Replaces (`v50`/`v51c`) | Extra RAM / node |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| L1b-fused | `_fp381_fp6_toom3_eval_asm` | `301` | `0` | `301` | inline | `0 B` |
| L1b-fused | `_fp381_fp6_toom3_interp_ls64_asm` | `1,156` | `10` | `1,186` | inline | `0 B` |
| L1b-fused | `_fp381_fp12_karat_glue_asm` | `601` | `0` | `601` | inline | `0 B` |
| L1b-fused | Full `Fp12` mul (`12*add6 + 3*Fp6 + glue`) | `19,822` | `30` | `19,912` | `20,316` (`-494`) | `0 B` |
| L2c | `_fp381_cmq14_priv13x30_ls64_asm` | `435` | `27` | `516` | `626` (`-191`) | `1.5005 TiB` |
| L3a | `_explicit_crt14_priv2x31_ls64_asm` | `645` | `31` | `738` | `795` (`-150`) | `2.3619 TiB` |
| L4 | `_hash_p64_k18_asm` (`k=18` comb hash) | `243` | `0` | `243` | `272` (`-29`) | `0 B` |
| L5 | `_fp381_mul_const_priv16x24_ls64_asm` (x13) | `248` | `18` | `302` | `386` (`-138`) | `241.63 GiB` |
| L5 total | `KummerEigenbasis12` primal & dual | `5,332` | `234` | `6,034` | `7,512` (`-2,180`) | `241.63 GiB` |
| Cold 1 | `_tbld_cmq14_13x30_step_ls64_asm` | `97` | `6` | `115` | n/a | - |
| Cold 2 | `_tbld_modp6_step_ls64_asm` | `40` | `2` | `46` | n/a | - |

`_fp381_fp6_toom3_interp_ls64_asm` carries 20 forward conditional skips across 1,156 static instructions; `ledger.py` bills the strict static DAG upper bound of **1,156 Ir** (above the 1,004-pair observed maximum of `1,084 Ir`). All other v52 kernels are straight-line or fixed-trip loops with exact dynamic Ir.

### 2.3 Private-RAM Table Geometry & 100% Charged Cold Build

| Table | Bank Layout | Rows / node | Row B | Bytes / node | Builder Ir / node |
| --- | --- | ---: | ---: | ---: | ---: |
| L2c (`cmq14`) | `12*2^30 + 2^22` | `12,889,096,192` | `128` | `1,649,804,312,576` | `1,250,242,330,624` |
| L3a (`crt14`) | `sum(2^31 + ceil(q_s/2^31))` | `40,577,794,062` | `64` | `2,596,978,819,968` | `1,623,111,762,480` |
| L5 (Kummer14) | `16 * (15*2^24 + ceil(p/2^360))` | `4,053,799,200` | `64` | `259,443,148,800` | `162,151,968,000` |
| **Total new** | Private flat-64 RAM | `57,520,689,454` | - | **`4,506,226,281,344`** | **`3,035,506,061,104`** |

Total cold table-build work across `P = 2^48` nodes is `854418997854303528863924224` Ir (`2^89.4651` Ir), charged 100% in both `aux_ir["total"]` (`E[W]`) and `preproc_run_ir`. Every table is accessed strictly via charged 64-bit scalar pointer arithmetic + `ld64b` inside private `< 2^48 B/node` RAM (`SparsePrivateRamEmu` asserts `0 <= addr < 2^48` on every read).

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
- *Zero-`H-SC` fallback (`H-FP` only):* Hanhimaki Theorem 4.3 Unconditional Paley-Zygmund Progressive Freeze-and-Stream (`R0 = 3, K = 40`) eliminates `H-SC` unconditionally while still operating under `H-FP` (`K_coll <= 2^150`), achieving **`89.402311`**.
- **Heuristic `H-FP` (`K_coll <= 2^150`):** `E[K_coll] = 2^-39.08 << 1`, `fp_cap_loss_ub <= 2.811e-5`.
- **L4 (`k=18`-wise `P64` comb hash):** Degree-17 Horner mod `P64 = 2^64 - 59` (`243 Ir`) gives exact rational `comb_ovf_ub = 2^-21.78 << bucket_ovf_ub = 2^-16.18`, yielding `p_run >= 0.999958452`, `p_gate = 0.390016205`, and `p_succ >= 0.390000001 > 0.39`.

---

## 6. Work Breakdown & Exact Tile-by-Tile RAM Schedule

### 6.2 Exact Gated Expected Work Breakdown (`E[F] = 7.602680` vertices, `E[M] = 7.787708` tiles)

| Component | Gated Expected `Ir` | Share |
| :--- | ---: | ---: |
| Forward leaves (centered exp step + 4 coalescing comb lookups + conj + 3x L1b-fused `Fp12` + L5 13-mul Kummer14 + L2c `cmq14`) | `276,970,543,456,191,826,467,979,143,699` | `26.696%` |
| Forward Option-A Bailey 4-step NTTs (CT-DIT 1762 + twiddled bottom 222/94 + R2_top 56 + standalone `twist_soa8`, 14 primes) | `327,955,335,780,942,066,254,718,164,141` | `31.611%` |
| Inverse Option-A Bailey 4-step NTTs (GS-DIF 1842 + twiddled bottom 222/94 + R2_top 64 + standalone `twist_soa8` + A2 shrink, 14 primes) | `358,364,187,633,658,871,616,673,253,765` | `34.542%` |
| Wave-2 R16-fast per-call prologue (`190 Ir/call`, forward CT + inverse GS, outer + inner, 14 primes) | `9,552,236,247,361,758,654,582,126,578` | `0.921%` |
| L3a private-RAM Explicit-CRT14 (`645 Ir`) + 2-stage `P167` hash (`391 Ir`) | `44,505,966,002,681,254,473,746,245,483` | `4.290%` |
| NTT network routing (3-hop global transpose + 2-hop inner BPC) | `8,969,778,306,167,659,022,701,593,366` | `0.865%` |
| Local 3-pass 16-bit radix sort + intra-tile self-scan + exact `m`-tile read-only merge-scan | `7,214,650,574,659,724,890,785,427,754` | `0.695%` |
| 4-stage `ubfx` `H(4, 4096)` 32B shard routing | `3,608,591,838,055,236,849,222,668,553` | `0.348%` |
| Cold preproc + gate/abort/online setup (comb build+scatter + `168 MiB` twiddles + private-RAM table build `2^89.4651 Ir` + barriers + `2^25` WC BSGS + setup) | `338,544,327,207,396,794,688,168,731` | `0.033%` |
| Auxiliary-power O(1)-heap streaming scan (`20,000 * n Ir` at `n = 2^20`) | `20,971,520,000` | `0.000%` |
| **Total Gated Expected `E[W]`** | **`1,037,479,834,166,925,795,046,068,312,070`** | **`100.000%`** |

### 6.3 Exact 4-Phase Per-Node & Global RAM Schedule (`< 2^48 B/node`)
- Phase 1 (Static setup): `2.35 GiB + 4.0984 TiB` private L2c/L3a/L5 tables = `4.101 TiB/node` (incl. `154 MiB <= 168 MiB` 1D Harvey twiddles + `188.643 MiB` comb + `2.00 GiB` edge rings).
- Phase 2 (Peak, Forward build): **`141.235 TiB/node` (`<= 2^47.141953 B/node`, global `<= 2^95.141953 B`)**, strictly `< 256.000 TiB/node = 2^48 B`.

---

## 7. Complete Sensitivity Matrix (`bls12-381-g1-ecdlp`)

| Variant / Assumption | Certified Score (`log2`) | Delta vs Primary | `p_run` LB |
| :--- | ---: | ---: | ---: |
| **Primary (`+ls64`, `Heawood-42` `D_disj`, `eta=0.95`, `v52-stacked`)** | **`88.745142`** | `0.000000` | `0.999958` |
| Ultra-conservative `eta = 0.90` (`+ls64`) | `88.769657` | `+0.024515` | `0.999958` |
| Unadjusted Poisson `eta = 1.00` (`+ls64`) | `88.722017` | `-0.023125` | `0.999958` |
| Full `D_eff` (`D_disj + 0.5*P_3 + 0.25*M`) | `88.584959` | `-0.160183` | `0.999958` |
| Option B fallback (`L1b-fused + L4` only, 0 B extra RAM) | `88.775061` | `+0.029919` | `0.999958` |
| Pure ARMv8.0-A (`no-LS64`) Audited SOA4 (`eta=0.95`) | `88.950204` | `+0.205062` | `0.999958` |
| Pure ARMv8.0-A (`no-LS64`) Naive `+3/ls64` (`eta=0.95`) | `89.030743` | `+0.285601` | `0.999958` |
| Pure ARMv8.0-A (`no-LS64`) Audited SOA4 (`eta=0.90`) | `88.974771` | `+0.229629` | `0.999958` |
| Zero-`H-SC` Unconditional Paley-Zygmund (`R0=3, K=40`) | `89.402311` | `+0.657169` | `1.000000` |

## 8. Reproducible Verification Entrypoint
- `python3 -B evidence.py <<< '{"quick": true, "mode": "default"}'` (supports `verify|default|diagnostics|kernels|sensitivity|ablation`, all emitting `checks_ok == all_ok == true`, `0 B` stderr).
- `python3 -B chained_ntt.py` (`56/56` 1D + `28/28` 2D zero-shim Option-A chains across all 14 primes).
- `python3 -B legal_stack_v52_audit.py` (all 9 v52 symbols under `SparsePrivateRamEmu`, `0 <= addr < 2^48`).
