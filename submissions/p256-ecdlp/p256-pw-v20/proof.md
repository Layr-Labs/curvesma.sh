# p256-pw-v20: Negation-Only Equal-Sum Octad Passive-Wire Solver for NIST P-256 ECDLP (123.709056415617436)

## Claim and Provenance

For uniform unrestricted NIST P-256 (SEC 2 v2.0 Section 2.4.2) ECDLP challenges `Q = [x]P` (with `Q = O -> x = 0` handled explicitly at startup in at most 16 instructions) and ideal fresh `RNDR` coins, **under the analytical passive-wire scalar AArch64 machine model disclosed in Section 2.1**, this cold classical algorithm recovers `x` with provable success probability at least `0.39` at expected classical work at most **`2^123.709056415617436`** reference units (`C = 1,000` scalar AArch64 instructions per unit), exact reduced rational:

- `time_log2 = 30927264103904359/250000000000000` (`gcd = 1`) = `123.709056415617436`
- Live `#1` comparator `p256-m1-v18` (`389f8d96-e3e0-4f36-9b2d-2d1580d6c8d8`, strict Model M1): `124.187821758199543` (`124187821758199543/1000000000000000`)
- Gain strictly below `389f8d96`: **`0.478765342582107` bits**
- Peak reserved memory across all nodes, archive banks, passive table banks, and fabric switches: `4019538806339355678450635680870066698852448` bytes (`<= 2^141.528010 B < 2^142 B`)
- Nonuniform advice: zero (`0` bits); Dirichlet approximation preprocessing: zero (`DIRICHLET_SEARCH_BOUND = 0`)

**Architectural parity and honesty note (owner ruling 2026-12-31 23:27 CET):**
This submission adapts the accepted analytical passive-wire architecture of `secp256k1-v15` (`747cd6ab-8429-45f5-85f8-2d779944d28f`, `exploratory-v1`, `122.456549805058426`) to NIST P-256 with **honest negation-only `{+-1}` symmetry (`LEAVES = 2`)**. NIST P-256 has `j`-invariant `j != 0, 1728`, prime group order `r`, `a = -3 != 0`, and `b != 0`; it admits **no GLV endomorphism, no `beta` cube root, no `lambda` eigenvalue, and no 6-leaf orbit**. Every `GLV`, `BETA`, and 6-leaf component from `secp256k1-v15` is removed (asserted absent in `experiment.py` and `certificate.py:c_no_glv`). Relative to `secp256k1-v15` (`122.456550`), the `+1.2525` bit gap reflects (i) `LEAVES = 2` vs `6` (`sqrt(3)` birthday penalty, `+0.7925` bits on `E[S]`) and (ii) NIST P-256's `224`-bit `C0 = 2^256 - p` vs secp256k1's `33`-bit `C0`, giving `295.4579` stopped insns/`X` (`147.7290` stopped insns/eLeaf) vs secp256k1's `101.1` insns/eLeaf (`+0.55` bits), slightly offset by P-256's linear `B = x_2`, deleted `H_ACT_1/2`, deleted `BETA_TBL`, and 64-B `Q_TBL_TOOM3` rows (`-0.09` bits).

**Contrast with strict Model M1 `p256-m1-v18` (`389f8d96`):**
`p256-m1-v18` (`124.187821758199543`) operates under strict private flat-64 Model M1 (zero remote shared tables, zero passive-wire decoders, zero `> 2^64 B` global addressing, zero remote atomics). By contrast, `p256-pw-v20` (`123.709056415617436`) uses the analytical passive-wire fabric approved for `p256-ecdlp` on 2026-12-31 23:27 CET matching `secp256k1-v15` (`747cd6ab`). Both entries are explicitly distinguished here so readers never conflate model classes.

**Key `p256-pw-v20` fixes over internal draft `p256-pw-v19` (zero-context audit remediation):**
1. **59-bit `G_id`, `YROUNDS = 31,775`, and `N_BANK = 2^69` aligned everywhere:** `ystage.s:yproduce_group` sets `mov x8,#31775` (was `15887`), `yworker_sweep` stops at `2^59`, `yboot_g` places controller at `2^59` (production `G_id in [0, 2^59)`), `ybank_sweep` uses `adds + b.lo` across all `2^64` `owner_sub` values, `yboot_bank` accepts `2^69` banks (`lsr x8,x1,#5`), `yalloc_b` shifts `u` by `lsl #44` (`w3[63:44]`), and `route.s:reqh`/`reqh0` reconstruct full 59-bit `G_id` (`ubfx x17,x3,#0,#44` / `ubfx x16,x2,#0,#59`).
2. **Phase-0 `xemit_sum_p0` fixed & end-to-end live-tested:** reads `p256_yround(mode=1)`'s actual 64-B/chain layout (`[x1,#0..31]`, stride `#64`) instead of `#376/#392` stride `#512`; added `hh_ovf_clr_p0_s1` (64-B Stage-1 bucket cleanup) and explicit `6 * (S_MINE_EMIT + E_S1_PAIRS)` in `ROUTE_MINE`.
3. **Real `pack_yview` (`506` insns/Y incl. `bl`) + `yalloc_b` (`26` insns/Y incl. `bl`) written, live-verified, and billed in `_YC2`:** matched all `241/241` live `Y_VIEW` words word-for-word.
4. **Dead code removed & benign `C0_FOLD` wraps separated:** removed 6 dead `extr/adds/adc` insns per `QS_MUL_BODY_EXACT_OUT` (`leaf.s` `-18,924 B`, `FWD64_ONE 1,656 -> 1,608`, `BWD_BASE_2Y 34,629 -> 33,765`), deleted dead `xemit_ovf`/`FE1_2L_*`/`SQM2_FAST_*` and stale `BETA_`/`2D-Dirichlet F_E1` comments, separated `WRAP_CNT` (`0x2200_0700_0008`, 4 insns, `11` insns/wrap billed in `E_FIX_WORK`) from defect meter `SD` (`0x2200_0700_0000`, verified `sd_hits == 0`).
5. **Expanded live checks & conservative resync:** live output-value checks across all 5 exact builders (`tbld_sq_p256`, `tbld_sq_m2_p256`, `tbld_sq_m0` at exact `25/8 = 3.125, fix = 4`, `tbld_qt_p256_s`, `tbld_lin_p256`), full **65,536-row** live `tbld_qt_p256_e` drift test (`<= 1` ULP), `S2..S8` checks on `p256_yround(mode=0)`, and chunk-resync raised to `2,700` insns/`2^16` rows (`0.041199 << 0.875` slack).

**Headline efficiency metrics (both stopped and full-horizon reported explicitly):**
- **TRUE stopped `Ir/eLeaf` (`E_RUN / _PS_SG`):** **`147.7290` insns/eLeaf** (`295.4579` insns/`X`-incidence, at `_PS_SG = 2^127.826450` expected leaves and `E_RUN = 2^135.033259` insns)
- Full-horizon amortized (`E_RUN / SG_FULL`, NOT stopped efficiency): `40.1841` insns/leaf at `SG_FULL = 1,109,193,217,389,608,563,509,087,436,800,000,000,000` (`2^129.704706`)
- Gate (`route.s:gate`, `GATE_INSNS = 256`): `K_GATE = 132713405344225866778615148134053790521`, `p_gate = K_GATE / 2^128 <= 0.390009645651315`
- Opened-run success lower bound: `lo_run >= 0.9999752681724099` (`>= 0.999975268172`); exact rational check `p_gate * lo_run >= 39/100` (while `(K_GATE - 1)/2^128 * lo_run < 39/100`)
- Opened-run expected work: `E_run <= 2^135.033259` insns (`<= 2^125.067475` units)
- Total expected work: `E_total = 256 + p_gate * E_run <= 2^133.674841` insns (`<= 2^123.709056415617436` units)
- Total preprocessing (included in `E_run`): `E_PRE / C <= 2^116.3403` units (`T_BUILD_ALL <= 2^125.4122` insns, `E_MINE <= 2^121.327314` insns)

**Hardware sensitivity rows (live-measured from assembly + exact-rational `certificate.py`):**

| Configuration | Claim `log2(W_E)` | Delta vs Baseline | Notes |
|---|---:|---:|---|
| Baseline (`+ls64`, `2048B` `DC ZVA`) | **`123.709056415617436`** | `0.000000` | Analytical passive-wire fabric |
| **`no-LS64`** (4x `LDP`/`STP` per `LD64B`/`ST64B`) | **`124.080166564280948`** | `+0.371110` | Live-counted `3,698` `ld64b+st64b` per `2Y` (`276+52` fwd, `2,436+934` bwd); `+86.671875` insns/`X` assuming 4 `LDP`/`STP` beats commit passive-wire latches |
| **`256B-ZVA`** (256-B `DC ZVA` granule on `H`) | **`123.719260003495509`** | `+0.010204` | `zero_pass` grows `8x` (`+2^127.8949` insns in `ZERO_INIT`) |

## 1. NIST P-256 Curve Parameters and Self-Containment

All parameters follow SEC 2 v2.0 Section 2.4.2 and are checked in `certificate.py:c_p256_curve`, `certificate.py:c_no_glv`, and `experiment.py`:
- Prime field: `p = 2^256 - 2^224 + 2^192 + 2^96 - 1 = 0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff`
- Complement: `C0 = 2^256 - p = 0xfffffffeffffffffffffffffffffffff000000000000000000000001` (`224` bits)
- Prime group order (cofactor `h = 1`): `r = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551`
- Curve equation: `y^2 = x^3 + a*x + b (mod p)` with `a = p - 3 = 0xffffffff00000001000000000000000000000000fffffffffffffffffffffffc` and `b = 0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b`
- Generator `G = (Gx, Gy)`: `Gx = 0x6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296`, `Gy = 0x4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5`
- Hasse check: `|p + 1 - r| <= 2 * ceil(sqrt(p))`, discriminant `4a^3 + 27b^2 != 0 (mod p)`, `r*G = O`
- Negation-only symmetry: `a != 0, b != 0` (`j != 0, 1728`), so only `{P, -P}` exists (`LEAVES = 2`), yielding the classic `sqrt(pi * r / 4)` collision scale with zero GLV factors.
- Point-at-infinity edge case: if `Q = O`, the startup handler outputs `x = 0` directly and halts (at most 16 scalar instructions, covered by `NODES * 64` row 9 and `OUTPUT`).

Every kernel, simulator, exact-rational certificate, decimal cross-check, encoding audit, and proof required to verify the Claim is self-contained inside the 8 package files (`certificate.py`, `encoding-audit.json`, `numeric_check.py`, `proof.md`, `run.py`, `runtime.json`, `runtime2.json`, `submission.json`), with the 7 `.s` kernels, `kernels/a64.py`, and `experiment.py` stored losslessly in `runtime.json` and `runtime2.json`. No external submission or prior score serves as a mathematical premise.

## 2. Analytical Machine Model, Program Sizes, and 64-Bit Flat Memory Maps

### 2.1 Explicit Machine Premises

This is an **analytical machine entry** under `COST_MODEL.md` (scalar AArch64 instruction equivalents; memory has no scalar contribution or tie-break). We do **not** claim physical 56-bit ARMv9.6-A hardware addressing or silicon implementation of passive-wire decoders. Disclosed premises:

1. **Flat 64-bit per-processor address space `[0, 2^64)`:** every scalar load, store, or atomic targeting a backed region or decode aperture in `[0, 2^64)` counts as 1 instruction. No VMSAv9-128 MMU or stage-1 faults are modeled. `bwd` executes single-threaded with no calls/signals/interrupts pushing onto `sp`; it saves caller `sp` into `G34_CTRL_MMIO`, borrows a 4-KiB-aligned read-only `YVIEW` slot base in `sp`, and restores caller `sp` at exit.
2. **Global address space `> 2^64 B`:** the aggregate cluster spans `N_G = 2^59` arithmetic nodes (59-bit `G_id in [0, 2^59)` plus controller at `2^59`), `N_HOME = 2^88` homes, `N_BANK = 2^69` archive banks (`K_S = 54`, `N_CLUST = 2^54`, `M_G = 32`, `N_SUB = 2^10`, `64`-bit `owner_sub` x `32` banks), and `N_T = 192,676,298,232,852,538,982,400` passive read-only table banks (`< 2^88` index space), giving total reserved RAM `4019538806339355678450635680870066698852448` bytes (`<= 2^141.528010 B < 2^142 B`).
3. **AArch64 ISA extensions:** base AArch64 integer instructions plus `FEAT_LSE` (`CAS`, `LDADD`, `STADD`, `SWP`), `FEAT_LRCPC2` (`STLUR`), `FEAT_LS64` (`LD64B`/`ST64B` on 64-B-aligned addresses, even `Rt <= 22`), `FEAT_RNG` (`RNDR`), `FEAT_CMPBR` (`CBHS`/`CBHI`/`CBEQ`), `DC ZVA` (2,048-B zeroing granule on `H`), `DSB SY`, and ARMv8 `LDAXR`/`STLR`/`WFE` wakeups on 2-KiB ERG-isolated flag granules.
4. **Blocking single-outstanding AXI5 remote atomics:** 90-bit routing tags `(role[1:0], index[87:0])` (`G = 0`, `H = 2`, `B = 3`), single-outstanding CPU-to-decode bridge, AXI5 `AtomicCompare` (64-bit `CAS` into `HH_INLINE`), `AtomicLoad`/`AtomicStore` (64-bit `LDADD #32` into `H_OVF_CUR` and `LDADD #1` into `B_META`), and `18`-ERG `SWP` `INBOX_LOCK` in `generic.s`.
5. **Passive-wire local MMIO window-base latches:**
   - Single compact 4-KiB **`H_ACT_0`** aperture at `0x7100_0000_0000_0000` (`H_ACT_1` and `H_ACT_2` deleted; P-256 emits 2 leaves per `X` with zero GLV sibling lanes).
   - Single fused 192-B 3-sign (`sgn in {-1, 0, +1}`) 3-`LD64B` **`SQ_T0`** aperture at `0x7400_0000_0000_0000` packing `SQ_M0||SQ_M1||SQ_M2` at `+0`, `SQ_2+constants` at `+64`, and `SQ_0||SQ_1` at `+128` (`SQ_M0/M1/M2` remain strictly separate additive lookups matching `secp256k1-v15`, zero mod-`p` adder inside `SQ_T0`).
   - Compact `Z_TRIG` (`16 KiB` at `0x0900...0000`, `64 x 256 B`) and `Z_ACT` (`1,280 B` at `0x0900...4000`, `5 x 256 B`) carry-extended `g2`-routed `Q_TBL_TOOM3` latches.
   - `X3B_TRIG` (`16 KiB` at `0x0a00...0000`) and `X3B_ACT` (`64 KiB` at `0x0a00_0001_0000_0000`) for the 24 per-pool 3-bank constant-multiplier tables.
   - `192-B` `K8` `T_LATCH` (`[0x0c00...0980, 0x0c00...0a40)`) for the 17 64-PiB `K = 8` banks (`FAM 320..336`).
   - Zero `BETA_T0/1/2` apertures and zero `BETA_TBL` banks (`N_T_BETA = 0`).
6. **Ideal fresh `RNDR` coins and uniform challenge `Q`:** `RNDR` yields ideal independent uniform 64-bit words (`P_COIN_FAIL < 2^-254` for 2-try `[0, r)`/`[1, r)` rejection sampling).

### 2.2 Program Source Sizes, Byte Counts, and Encoding Audit

All 7 assembly files and 5 expanded templates are verified by `clang -cc1as` (`clang -cc1as (Apple clang version 21.0.0 (clang-2100.4.1.1))`, flags `-neon,-fp-armv8,-sve,-sve2,-sme,+lse,+rand,+ls64,+rcpc-immo,+cmpbr`) across **69 `aarch64-none-elf` assemblies** (`5` templates + `64` generic role/PE bindings: `4` roles x `16` PEs x `201` insns = `804 B` each), plus **10 cross-target assemblies** (`aarch64-unknown-linux-gnu` and `arm64-apple-macos14`, stripping ELF `.pushsection`/`.popsection` directives only for Mach-O). All 79 assemblies exit `0` with `0` errors and `0` warnings (`a64.expand` flattened source, matching `source_sha256` below).

| Source File | Raw Bytes | SHA-256 |
|---|---:|---|
| `kernels/generic.s` | 5,036 | `6f903a1985b2685f01a935fc04cdd536f5036e4cde84c291f91baebfe02dd52c` |
| `kernels/leaf.s` | 33,418 | `b86afed77db8120b973d9b76be7bb9bff0af8d8f062748a978ab65e59f746199` |
| `kernels/p256_fe.s` | 22,067 | `4ef4496bf2fb51100dc96bd828d870f96e562b2794b6f40515dd80aaba4bb48e` |
| `kernels/pointer_init.s` | 7,461 | `2c9c193b22d2b658868699048312fabbdb30822960be5f37352b18646cbe128f` |
| `kernels/route.s` | 33,730 | `8a12bbdb5268e38299b1cf270a30b22b5151ac24c0dac4d3d467910078f892fd` |
| `kernels/ystage.s` | 22,292 | `b66c83ffafda4225489800d8126308d7816d9ddee148c5a8691fdd242a08b09e` |
| `kernels/ytransport.s` | 11,393 | `d628ae11bd2d977261d0bfa5066d109a266a02c70d9ba8ceb13dbe9acd7a6c87` |

(`kernels/a64.py`: 58,499 B; `experiment.py`: 50,828 B; `runtime.json`: 43,703 B; `runtime2.json`: 39,609 B.)

**Assembled executable byte counts per endpoint (programmatically synced to `certificate.py` and `encoding-audit.json`):**

| Template | Instructions | Executable Bytes | Exit | Expanded Source SHA-256 |
|---|---:|---:|---:|---|
| `leaf` | 268,097 | 1,072,388 | `0` | `990b3a3dd3f99e5c736e4e388008df6c9e4e99950e02451f7378aa6611cbd888` |
| `p256_fe` | 8,506 | 34,024 | `0` | `2d7a865ad4357102630a3280ccd9fe8a021cdcadee606252fe348764cff90eff` |
| `pointer_init` | 399 | 1,596 | `0` | `3770b81cf0d4a5d2cdf6fbe29890e489ec2af0a1c5f5cde4aabcb3242c8967fd` |
| `ystage_ytransport` | 1,300 | 5,200 | `0` | `c884126d0d4342d0e974d768e81d859dee896a34a50cfc32a95c5eea4b891cd7` |
| `generic_route` | 126,432 | 505,728 | `0` | `e3baee9458da018ed1c2771d8a0185a63553a63a096abb6e7339d10aa47fd970` |

- 1-PE templates total: `1,618,936` bytes (`404,734` instructions)
- Additional generic role/PE variants (`15 * 201 * 4`): `12060` bytes
- **Total assembled `PROGRAM_SOURCE_BYTES`:** **`1630996`** bytes (`<= 5 MiB = 5242880` reserved; analytic reserve `262144` B; constructive total `1893140` B)

### 2.3 Backed 64-Bit Per-Node Memory Maps

Every interval is half-open `[begin, end)`, checked pairwise disjoint and inside `[0, 2^64)` by `certificate.py:c40_maps`. Each role adds `PROGRAM_BYTES + 2 MiB` beyond its interval sum.

**`B` (archive bank, `N_BANK = 2^69`):** `9,223,372,039,059,931,136` bytes/endpoint.

| Region | Begin | End | Bytes |
|---|---:|---:|---:|
| `B_DATA` | `0x0` | `0x8000000000000000` | 9,223,372,036,854,775,808 |
| `B_META` | `0x8000000000000000` | `0x8000000080000000` | 2,147,483,648 |
| `B_INBOX` | `0x8000000100000000` | `0x8000000101000000` | 16,777,216 |
| `B_CTRL` | `0x8000000200000000` | `0x8000000201000000` | 16,777,216 |
| `B_CODE_GENERIC` | `0x8000000400000000` | `0x8000000401000000` | 16,777,216 |

**`G` (compute node, `N_G = 2^59 + 1`):** `8,405,151,519,447,455,840` bytes/endpoint.

| Region | Begin | End | Bytes |
|---|---:|---:|---:|
| `G34_CTRL_MMIO` | `0x220000000000` | `0x260000000000` | 4,398,046,511,104 |
| `EB` | `0x2a0000000000` | `0x2e0000000000` | 4,398,046,511,104 |
| `CN` | `0x540000000000` | `0x396770c000000` | 917,504,000,000,000 |
| `CNM` | `0x8000000000000` | `0x812ffbd300000` | 20,889,600,000,000 |
| `REQ_CURSOR_MONITOR` | `0x7ffffffffffff800` | `0x8000000000000000` | 2,048 |
| `REQ_64B` | `0x8000000000000000` | `0xf4a0000000000040` | 8,403,716,904,673,345,600 |
| `G_BATCH_META` | `0xf500000000000000` | `0xf501bb4f7e601020` | 487,425,073,745,952 |

**`H` (home node, `N_HOME = 2^88`):** `12,969,839,189,581,824` bytes/endpoint.

| Region | Begin | End | Bytes |
|---|---:|---:|---:|
| `H_CTRL_CODE` | `0x10000` | `0x1010000` | 16,777,216 |
| `H_GENERIC` | `0x7ffffffe000000` | `0x7ffffffe200000` | 2,097,152 |
| `H_SP_HDR` | `0x7ffffffff00000` | `0x80000000000000` | 1,048,576 |
| `HH_OVF` | `0x7000000000000000` | `0x7000100000000000` | 17,592,186,044,416 |
| `HH_INLINE` | `0x7100000000000000` | `0x7102000000000000` | 562,949,953,421,312 |
| `H_OVF_CUR` | `0x7200000000000000` | `0x7200000000001000` | 4,096 |
| `H_HCC_CAND` | `0x4000000000000000` | `0x4020040000105000` | 9,011,597,302,321,152 |
| `NX_OVF` | `0xfff4000000000000` | `0xfff8000000000000` | 1,125,899,906,842,624 |
| `R2_OVERFLOW` | `0xfff8000000000000` | `0x10000000000000000` | 2,251,799,813,685,248 |

**`T` (passive table banks, `N_T = 192,676,298,232,852,538,982,400` total, `< 2^88`):**
- `Z_0/Z_1` 128-TiB banks (`FAM 0..127`, `N_T_Z128 = 40,140,115,104,391,984,316,416`): `140,737,514,569,728` B/bank
- `Z2_0/Z2_1/ZZ2_W2` 64-TiB banks (`FAM 128..319`, `N_T_Z64 = 151,115,727,469,420,832,882,688`): `70,368,770,392,064` B/bank
- `K8_01/K8_15` 64-PiB banks (`FAM 320..336`, `N_T_64P = 608,742,554,432,415,203,328`): `72,057,594,064,142,336` B/bank
- Per-pool `X3B` 4-PiB banks (`24` tables/pool, `N_T_X3B = 54,043,195,528,445,952`): `4,503,599,653,584,896` B/bank
- Global `SQ_0/1/2`, `SQ_M0/M2` 64-PiB banks (`N_T_SQ0 = 2^65`, `SQ1 = 3*2^65`, `SQ2 = 3*2^67`, `SQM0 = 2^46`, `SQM2 = 3*2^66`) and `SQ_M1` 128-TiB bank (`2^51`): `72,057,594,064,142,336` B (64-PiB) and `140,737,514,569,728` B (128-TiB)
- `BETA_TBL`: `0` banks (`0` B)
- Total table data bytes: `<= 2^126.4798 B`
- Total fabric switch state (`FABRIC_BYTES`): `405,901,511,218,756,363,580,655,084,503,040` B
- **Peak reserved memory (`PEAK_BYTES`):** **`4019538806339355678450635680870066698852448`** bytes (**`<= 2^141.528010 B < 2^142 B`**)

Scratch layout inside `G34_CTRL_MMIO` (`G34_SCRATCH_K6 = 0x2200_0701_0000`): `C0_TAB[-4..18]` (`23 x 32 B = 736 B`) occupies `+4096..4831` (`C0_TAB_MID = +4224`), disjoint from `sub_fwd_const` at `+4864..6143` (`1,280 B`, exact end `6144`). `pointer_init.s:xframe_init` executes `1,102` instructions (verified max write offset `+4824 < 4864`).

## 3. End-to-End Algorithm and Exact P-256 Algebra

### 3.1 Equal-Sum Octad Decomposition Without GLV

Each pool holds `MX = 64` pre-mined affine points `X_0..X_63` on NIST P-256 partitioned into `8` Equal-Sum Octads (`4` pairs per octad):
- `x_{2m} + x_{2m+1} = s_h (mod p)` for all `m = 0..3` in octad `h in 0..7`
- `c_{h,m} = x_{2m} * x_{2m+1} mod p`

For a live affine walk point `Y = (x_2, y_2)` (setting **`B = x_2`** linearly, with **no cube root and no `+7` offset**), define `z_j = 1 / (x_2 - x_j) mod p`. On `y^2 = x^3 - 3x + b`:
- `x(X_j + Y) = E_j(z_j) - S_j(z_j) * y_2 (mod p)`
- `x(X_j - Y) = E_j(z_j) + S_j(z_j) * y_2 (mod p)`
where:
- `E_j(z_j) = x_j + (3*x_j^2 - 3)*z_j + 2*y_j^2*z_j^2 (mod p)`
- `S_j(z_j) = 2*y_j*z_j^2 (mod p)`

For a global random affine map `h(x) = (M*x + A) mod p` (`M != 0`), linearity in `E_j` and `S_j` bakes `M` and `A` directly into the 64-byte `Q_TBL_TOOM3` rows `[S0..S3 (32 B), E0..E2 (24 B), pad (8 B)]`:
- `E_0' = (M*x_j + A) mod p`, `E_z' = M*(3*x_j^2 - 3)*sc mod p`, `E_z2' = M*2*y_j^2*sc^2 mod p`, `S_z2' = M*2*y_j*sc^2 mod p`.
Thus `h(x(X_j +- Y)) = E_j'(z_j) -+ S_j'(z_j) * y_2 (mod p)` with **zero** post-leaf affine multiply or add.

The `8` degree-8 octad polynomials `Q_h(B) = prod_{m=0}^3 (B^2 - s_h*B + c_{h,m})` are evaluated via the 17-FAM `K = 8` banks (`K8_01` on `b_lo[0..202]` split `101+102`, `K8_15` on `(S2,S3),(S4,S5),(S6,S7)` split `102+102+102+103+103`). `ytransport.s:pack_yview` (`506` insns/Y incl. `bl`) packs `p256_yround(mode=0)`'s 512-B output into a live 4,096-B `Y_VIEW` slot allocated by `ystage.s:yalloc_b` (`26` insns/Y incl. `bl`, stamping `w3[63:44] = u` and `w3[43:0] = c'[53:10] = G_id[58:15]` at `yv+1568`, matching `leaf.s:U_PAIR_2B_YID` and `route.s:reqh` 59-bit `G_id` reconstruction; `pack_yview` mirrors `w3` at `yv+32` and leaves `yv+1568` untouched). `FWD64_ONE` (`1,608` insns/Y after removing 6 dead `st64b` words 4..5 insns from `QS_MUL_BODY_EXACT_OUT`) multiplies `Q_0..Q_7` up the depth-3 binary tree and chains `rho_new = rho_old * Q_ALL`. `bwd` (`33,765` insns/`2Y`, `16,884` insns/`1Y`) unwinds `rho^-1` with exact `K_SQ = 4 * 2^-116 mod p` telescoping into `z_j` via `3` per-octad `X3B` constant-multiplier tables (`86/85/85` bit split) and `C1BSPLIT_L2`.

### 3.2 `MUL_F192_FAST`, `C0_TAB[-4..18]`, and Exact `t192` Error Envelope

Every leaf computes `t192(h(x(X_j +- Y))) = floor(h(x) * 2^192 / p)` formatted as:
- `d1 = t192[43:0]` (44 bits, home row)
- `d2 = t192[87:44]` (44 bits, home column)
- `bkt = t192[131:88]` (44 bits, `HH_INLINE` bucket; `HB_OVF = 39` gives `32` sibling buckets per overflow slot)
- `q = t192[191:132]` (60 bits, match key)

`p256_fe.s:p256_yround` computes in canonical Montgomery `[0, p-1]` domain (`YR_BLK = 4428`, `YR_FIX = 31572`, `YR_BLK_MINE = 1204`, `INV = 31831`; all `S2..S8` verified live):
- `F(y_2) = floor(y_2 * 2^448 / p)` (`p256_fy2`, `551` insns, error in `[-2, 0]` at `2^-448`, live `max|err| = 1`)
- `C0_F192[k] = floor(((k * C0 * y_2) % p) * 2^192 / p)` for `k = 0..4` (`p256_c0_f192`, `742` insns, error in `[-4, 0]` at `2^-192`, live `max|err| = 3`)

Each leaf sums the 5 `Q_TBL_TOOM3` rows (`W_QT = (96, 100, 100, 100, 68)`) giving `S_j = S_lo + c_S * 2^256` (`c_S in {0..4}`) and `E_j` in `[-3, +3]` ULPs, then evaluates:
- `O_j = MUL_F192_FAST(S_lo, F(y_2)) + c_S * C0_F192[1] (mod 2^192)`
where `MUL_F192_FAST` (48 insns) keeps all partial products `i + j >= 3` (including `umulh` of `i + j = 3`) and drops `i + j <= 2` (`< 3` at `2^-128` -> `< 3` ULPs) and low 64-bit limbs of `i + j = 3` (`< 4` ULPs).

**Analytical worst-case error proof (`certificate.py:c_t192_err_envelope`):**
1. **`E_j` error:** 5 `Q_TBL_TOOM3` rows, each rounded half-up (`+-0.5` ULP) with chunked `tbld_qt_p256_e` drift `E_ROW_DRIFT <= 2^-32.9999` ULP -> `|err(E_j)| <= 5*(0.5 + 2^-32.9999) < 3` ULPs (`ERR_E_ABS = 3`).
2. **`O_j` error:** `F(y_2)` contributes `[-1, 0]`, `MUL_F192_FAST` contributes `[-7, 0]`, and `c_S * C0_F192[1]` (`c_S <= 4`, `C0_F192[1]` = `p256_fy2((C0*y_2)%p) >> 256` has error in `[-1, 0]`; if `frac(A) < 2^-255` then `4*(floor(A)-1) = floor(4*A)-4`, else `C0_F192[1] = floor(A) > A-1` so `4*C0_F192[1] >= floor(4*A)-3`; hence `c_S*C0_F192[1]` contributes `[-4, 0]` for all `c_S in {0..4}`) -> `err(O_j) in [-12, 0]` ULPs (`ERR_O_NEG = 12`).
3. **Combined leaf error:** `x_+ = E - O` has error in `[-3, +15]`; `x_- = E + O` has error in `[-15, +3]`. Max `|err| <= 15` ULPs, max pair difference `<= 30` ULPs.
4. **Match window:** `route.s:ovf_scan` accepts `|q_1 - q_2| <= Q_TOL = 64` (`Q_WIN = 129` values, `184.99` effective match bits), giving **`> 2x` safety margin** over the worst-case difference (`30`) and `> 5x` margin over the conservative `ERR_LEAF_CONSERVATIVE = 20` bound used in `P_BKT_WRAP_1`. Live `experiment.py` matches `256/256` real NIST P-256 leaves with `max_leaf_err_ulps = 6`.

**Exact 1-step checked `C0_TAB[-4..18]` fold (`D_WLT = 0`) & separated `WRAP_CNT`:**
`C0_TAB[-4..18]` stores `((-k)*P) mod 2^256` for `k < 0` and `(k*C0) mod 2^256` for `k >= 0` across all carries `k in [-4, 18]` produced by `QS_MUL` (`[-4, 3]`) and `FWD_BLK_OCTAD_TREE` (`[0, 18]`). On wrap, a cold 11-instruction fixup adds `C0_TAB[co1]` (`co1 in {-1, 0, 1}`), provably restoring the exact residue modulo `p` with zero third carry (verified exhaustively across all `co` and boundary residues), and increments **separate observable benign wrap counter `WRAP_CNT` (`0x2200_0700_0008`, 4 insns)** -- completely isolated from defect meter `SD` (`0x2200_0700_0000`, verified `sd_hits == 0` so benign `C0_FOLD` wraps of expected count `~2^101.5` never trip `DELTA_F = 2^100` or mask defects!). Consequently `SQ_FOLD_BAD = 0`, `SQ_M2_ADD_BAD = 0`, and **`D_WLT = 0`**. Expected cold wrap work is billed in Row 13 (`E_FIX_WORK <= 2^104.9864` insns) and worst-case `C0_WRAP_WORST_PER_Y = 1,536` insns/Y (`136` static folds/Y x `11` = `1,496 <= 1,536`) is billed in `W_DET_MAX`.

### 3.3 Exact Branchless Table Builders and `tbld_qt_p256_e` Chunk Resync (`DIRICHLET_SEARCH_BOUND = 0`)

Unlike `p256-m1-v18` (which requires `K_DIR` Dirichlet preprocessing), **every table builder in `p256-pw-v20` is an exact branchless arithmetic progression modulo `p` (or `2^16`-chunked `frac256`)** with zero Dirichlet search. All 5 exact builders pass live 48-row output-value assertions in `experiment.py`:

| Builder (`route.s`) | Measured Rate (insns/row) | Fixed (insns) | Charged Rate | Exactness |
|---|---:|---:|---:|---|
| `tbld_sq_p256` | `30.1250` (`241/8`) | `31` | `241/8` (`fix 32`) | Exact mod `p` (48/48 live) |
| `tbld_sq_m2_p256` | `17.1250` (`137/8`) | `21` | `137/8` (`fix 24`) | Exact 4-word mod `p` (48/48 live) |
| `tbld_sq_m0` | `3.1250` (`25/8`) | `4` | `25/8` (`fix 4`) | Exact integer (48/48 live) |
| `tbld_qt_p256_s` | `31.1250` (`249/8`) | `25` | `249/8` (`fix 64`) | Exact mod `p` (48/48 live) |
| `tbld_qt_p256_e` | `11.1250` (`89/8`) | `10` | `12.0000` | `2^16`-chunked `frac256`, `<= 1` ULP (65,536 rows live) |
| `tbld_lin_p256` | `17.1250` (`137/8`) | `22` | `137/8` (`fix 24`) | Exact mod `p` per col (48/48 live) |

**Explicit `tbld_qt_p256_e` chunk resync bound:**
`tbld_qt_p256_e` steps the quadratic progression `(a_k, d1_k, d2)` modulo `2^256` in chunks of `Q_TBL_CHUNK = 65,536` (`2^16`) rows, storing the top 192 bits `[x9, x10, x11]`.
- At each chunk start `i = m * 2^16`, computing `(a_0, d1_0, d2)` in `frac256` takes at most `3` `fe_mul_std` (`894` insns), `2` field adds (`<= 80` insns), and `3` `p256_fy2` calls (`1,653` insns, right-shifted by `192` bits to `frac256` with error in `[-1, 0]`, conservatively recomputing even `d2` every chunk) = `2,627 < 2,700` insns.
- Amortized resync cost: `2,700 / 65,536 = 0.041199` insns/row.
- Total `tbld_qt_p256_e` rate: `11.125000 + 0.041199 = 11.166199 < 12.000000` insns/row (`0.833` insns/row slack, **`> 21x` margin**).
- Accumulated rounding drift across `N_CH = 2^16` steps with initial `<= 1` ULP error at `2^-256` per coefficient:
  `E_ROW_DRIFT <= (N_CH^2 + N_CH + 2) / (2 * 2^64) <= 2^-32.9999` ULP (verified live across all **65,536** rows in `a64.a64_run`, all sampled checkpoints in `[-1, 1]` ULP).

Total builder cost across all `N_T = 192,676,298,232,852,538,982,400` banks is `T_BUILD_ALL <= 2^125.4122` insns (`0.1270%` of `E_run`), and **`DIRICHLET_SEARCH_BOUND = 0`**.

### 3.4 Measured Hot Kernel Counts and Single-Aperture `H_ACT_0`

All counts are verified live by `a64.a64_run` inside `experiment.py`:
- `leaf.s:fwd`: `fwd(0) = 24`, `fwd(64) = 1,641`, `fwd(128) = 3,249` -> `FWD64_ONE = 1,608`, `FWD_INC = 201/8 = 25.1250` insns/`X`, `FWD_FIX = 33`.
- `leaf.s:bwd`: `bwd(1Y) = 16,915` (`BWD_BASE_1Y = 16,884`), `bwd(2Y) = 33,797` (`BWD_BASE_2Y = 33,765`), `BWD_INC_BASE = 33765/128 = 263.7891` insns/`X`, `BWD_FIX = 33`, `FB_FIX = 66`.
- Frame packing & allocation: `ytransport.s:pack_yview` = `506` insns/Y (incl. `bl`), `ystage.s:yalloc_b` = `26` insns/Y (incl. `bl`).
- `H_ACT_0` emission: `EMIT = 4` insns/leaf (`EMIT_INC = 8` insns/`X`), exact `PJ_MEAN = 1` (zero GLV/SLH/SLV branches), `CAS`-hit delta `H_HIT_DELTA = 7` insns/leaf (`128/128` forced hits + `128` overflow records), saturated `H_OVF_CUR = 0x7fff_ffff_ffff_ffe0` drop cleared to `0` (`128/128`).
- `route.s:ovf_scan` (`+-64` `q`-match): `OVF_SCAN_REC = 14369/1792 = 8.018415` insns/rec (1792x unrolled), `OVF_SCAN_GRP = 33`, `OVF_CHAIN_VISIT = 6`, `OVF_VER = 8`, `OVF_INL_HIT = 9`, `OVF_LS1 = 13`.
- `route.s:zero16384`: `ZERO_PASS = 32,770` insns per `4 MiB` (`2,048`-B `DC ZVA` granule).
- `p256_fe.s`: `fe_mul_std = 298`, `fe_inv = 31831`, `p256_yround` (`mode=0`: `YR_BLK = 4428`, `YR_FIX = 31572`; `mode=1`: `YR_BLK_MINE = 1204`, `YR_FIX = 31572`).

## 4. Elementary Zero-Heuristic Bounds, Phase-0 Mining, and Success Probability

Every probability bound in `certificate.py` is elementary (bijections, union bounds, Janson/Chernoff inequalities) with **zero Weil-sum, zero Fourier, and zero heuristic assumptions**:

1. **Boundary bucket-wrap defect (`D_LAB_SYM`):** `P_BKT_WRAP_1 = 2 * (2 * 20 * 2^132 * (ceil(p/2^192) + 1)) / (r - 1)`, `D_LAB_SYM = 2 * P_BKT_WRAP_1 <= 2^-52.6780`.
2. **Exact bijection collision bounds (`certificate.py:c_kb_elem`):**
   - `D_WJ = 2 / (r - 1) <= 2^-254.9999`
   - `PAIRM_L2 = 2 * (ceil(p/2^132) + 1) / (r - 1) <= 2.000001 / 2^132`
   - `PAIRM_L3 = PAIRM_L2^2 <= 4.000001 / 2^264`
   - `PAIRM_L4_OVF = 32 * PAIRM_L2^3 <= 256.000001 / 2^396`
   - `KB_185 = 2 * 2 * 129 * (ceil(p/2^192) + 1) / (r - 1) <= 516 / 2^192`
3. **Canonical `p256_yround` (`certificate.py:c_yround_canonical`):** full Montgomery reduction modulo `p` yields `D_PAIR_INVERSE = 0`, `D_WLT = 0`, `EF_Q = 0`; only `dX == 0` or `inv_acc == 0` remains in `D_YGEN = YROUNDS * (YPC + 34) / (r - 1)`.
4. **Phase-0 Equal-Sum Octad mining (`certificate.py:c19b_mine`):** `YB = 256`, `YR_MINE = 4,096`, `PTS_MINE_CHAIN = 135,168`, `B1_MINE = 112`, `NBATCH_MINE = 217,600,000,000` (`850,000,000 * 256`), `K_NEED_MINE = 8,192`. Explicit `6 * (S_MINE_EMIT + E_S1_PAIRS)` cleanup work for `hh_ovf_clr_p0_s1` is billed in `ROUTE_MINE`. Exact Janson/Chernoff bounds give:
   - `MU_POOL_LO >= 17237.83 > 8,192`, `MU_POOL_HI <= 55161.09 <= 100,000`
   - `POIS_LT_K <= 2^-256.0000`, `P_TKT_TAIL <= 2^-256`
   - `CS_TKT <= 2^-25.5855`, `P_FAIL_ALL_POOLS <= 2^-25.5855 < 2^-25`
   - `P_BAD_X < 2^-110`, `P_MINE_CAPS < 2^-40`, `P_SAME_A_ALL < 2^-39`
5. **Group stopping schedule (`certificate.py:c19c_chain_width`, `c19d_pack`, `c19e_archive_cap`):**
   - `NODES = 2^59`, `M_G = 32`, `R_POOL = 32`, `N_POOLS = 1,024`, `MX = 64`, `YPC = 33`, `YROUNDS = 31,775`, `L_CHAIN = 1,048,575 < 2^20`, `N_BANK = 2^69`
   - `Q1GD = 256 * 56,000,000,000 = 14,336,000,000,000 < 2^44`, `G_GROUPS = 380,000`, `max(Q1G) = 936,677,945 <= ARCHIVE_CAP = 1,073,741,824`
   - `BANK_SLOTS = 2^25`, `B_CAP = 2^26 - 1`, `D_DROP <= 2^-29.8137`, `D_BATCH <= 2^-205.9783`
6. **Success probability & minimal 128-bit gate (`certificate.py:c20_c21_gate`):**
   - `LO_RUN >= 0.9999752681724099`
   - `K_GATE = 132713405344225866778615148134053790521`, `p_gate = K_GATE / 2^128 <= 0.390009645651315`
   - `p_gate * LO_RUN >= 39/100` verified exactly in `fractions.Fraction` and independently in 100-digit `Decimal` (`numeric_check.py`).

## 5. Complete 26-Row Expected-Work Ledger

Every row is computed directly by `certificate.py` (`E_RUN = sum(ROWS) <= 2^135.033259` instructions; `E_total = 256 + p_gate * E_RUN <= 2^133.674841` instructions; `W_E = E_total / 1,000 <= 2^123.709056415617436` units):

| Row | Component | Upper Bound (insns) | Share of `E_run` |
|---:|---|---:|---:|
| 1 | Cold init (`COLD_TOTAL`, incl. `COLD_EXPLICIT_BOUND`, `DIRICHLET_SEARCH_BOUND=0`) | `2^114.8828` | `0.0001%` |
| 2 | Phase-0/1 generator muls (`NODES * GEN_MUL`) | `2^78.7998` | `0.0000%` |
| 3 | Group control broadcasts (`(2 + 2 * G_GROUPS) * ALLN * MSG`) | `2^115.5357` | `0.0001%` |
| 4 | Phase-0 Equal-Sum Octad mining (`E_MINE`, incl. `6*(S_MINE_EMIT+E_S1_PAIRS)`) | `2^121.3274` | `0.0075%` |
| 5 | Per-node RNG coins (`NODES * (3*ceil(Q1GD/M_G)+1) * COIN_SCALAR`) | `2^105.2897` | `0.0000%` |
| 6 | Per-pool `X` setup (`NODES * MX * XSETUP`) | `2^82.0000` | `0.0000%` |
| 7 | Per-node `xframe_init` (`1,102`) + `FWD_CONST_INIT` + `HEADER` | `2^80.0009` | `0.0000%` |
| 8 | All table builds (`T_BUILD_ALL`, `XTBLD_PRIV=0`) + table barriers + pool regs | `2^125.4122` | `0.1270%` |
| 9 | Per-node startup overhead (`NODES * 64`) | `2^65.0000` | `0.0000%` |
| 10 | Home zeroing (`ZERO_INIT`, 2,048-B `DC ZVA` granule) | `2^125.0876` | `0.1014%` |
| 11 | Home reset init (`HR_INIT = N_HOME * H_RESET_INIT`) | `2^92.3220` | `0.0000%` |
| 12 | Stopped leaf/`Y`-round/`pack_yview` (`506`)/`yalloc_b` (`26`)/archive main work | `2^134.9609` | `95.1058%` |
| 13 | Expected benign cold `C0_FOLD` wrap fixup (`E_FIX_WORK`, `11` insns/wrap, 0 defects) | `2^104.9864` | `0.0000%` |
| 14 | Stopped incidence base (`_PS_SG * PJ_MEAN`, exact `PJ_MEAN = 1`) | `2^127.8265` | `0.6769%` |
| 15 | Stopped `H_ACT_0` emission (`_PS_WGR`, `4` insns/leaf) | `2^129.8265` | `2.7077%` |
| 16 | Home `ovf_scan` group/rec + `CAS` hit + chain visits | `2^128.7358` | `1.2714%` |
| 17 | Same-`X` verification + exception work (`SXV`) | `2^67.0980` | `0.0000%` |
| 18 | Overflow false-positive verify + inline hit (`_z39*ELIST*8 + 4*ELIST*9`) | `2^84.6105` | `0.0000%` |
| 19 | Overflow candidate load/stage (`ELIST * max(9, 13)`) | `2^80.1211` | `0.0000%` |
| 20 | Defect verification/handling (`DEFV + DEFK2 + DEFL + DEFJ`) | `2^-24.6131` | `0.0000%` |
| 21 | Candidate resolution (`E_CAND_WORK`) | `2^103.9838` | `0.0000%` |
| 22 | Request serving (`E_REQ_WORK`) | `2^98.4316` | `0.0000%` |
| 23 | Stopped row exchanges (`_PS_1 * EXCH_ROW`) | `2^116.2860` | `0.0002%` |
| 24 | Global barriers (`BARRIER`) | `2^119.3151` | `0.0019%` |
| 25 | Phase control (`ALLN * PHASE_CTRL_G`) | `2^115.1705` | `0.0001%` |
| 26 | Output verification (`OUTPUT = 2^20`) | `2^20.0000` | `0.0000%` |

Total `E_RUN`: `2^135.033259` insns (`2^125.067475` units).
Total `W_E = (256 + p_gate * E_RUN) / 1000`: **`2^123.709056415617436`** units (`30927264103904359/250000000000000`).

## 6. Verification Harness and Codec Integrity

`run.py` restores all 9 members (`kernels/a64.py`, 7 `.s` files, `experiment.py`) from bounded `zlib-b85-kernels-v1` archives (`runtime.json`, `runtime2.json`; all raw and encoded files `<= 65,536 B`), runs 8 negative codec controls, verifies every SHA-256 against `encoding-audit.json`, checks all `proof.md` synced byte/claim/sensitivity/sizing tokens, executes `certificate.py` and independent 100-digit `numeric_check.py`, and runs live `a64.a64_run` verification covering: NIST P-256 arithmetic, `Q = O -> x = 0`, `p256_yround` (`mode=0` incl. all `S2..S8`, `mode=1`), `pack_yview` (241/241 words, `506` insns/Y incl. `bl`), `yconsume`/`ychunk` (2 non-empty sub-slices, 54-bit `y_tag` -> bit-63 `owner_sub`, completion `stlr`), `yalloc_b` (`26` insns/Y incl. `bl`) + `reqh` + `reqh0` full 59-bit `G_id` round-trip (`0, 2^58-1, 2^58, 2^58+12345, 2^59-1` with max `u = 2^20-1`), `yboot_g`/`yboot_bank`/`yhome_reset` bounds (`2^59` controller, `2^69` banks), live Phase-0 pipeline (`xemit_sum_p0` 64-B stride -> `ovf_scan_p0_s1` 257-bit carry -> `hh_ovf_clr_p0_s1` -> `ovf_scan_p0_s2` 4-way ticket -> `psel_global` accept/reject), `xframe_init` (`1,102` insns, max offset `4824 < 4864`), `256/256` real P-256 leaves (`max_leaf_err_ulps = 6 <= 20 < Q_TOL = 64`, plus live emitted `w3` with `u` at bit 44 verified in `HomeNode.mem`), `sd_hits == 0` with separated `WRAP_CNT`, forced `CAS` hits + saturated `H_OVF_CUR` drop, live dynamic `LS64` count (`3,698` per `2Y`), `QS_MUL_BR`, all 5 exact table builders (values + rates), full 65,536-row `tbld_qt_p256_e` drift (`<= 1` ULP), `zero16384`, and `ovf_scan` `+-64` accept / `+-65` & sibling reject.
