# Machine Model & Memory Architecture — `p256-stb-v6-octad-cas`

## 1. Scalar ARMv8.7-A Execution Model & Cost Accounting

- **ISA:** Scalar ARMv8.7-A with `FEAT_LS64`, `FEAT_LSE`, and `FEAT_RNG` (`clang -target aarch64-unknown-linux-gnu -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -Wall -Wextra -Werror`). Zero SIMD/NEON/SVE/FP registers or instructions. Zero `LD64B` `Xt, [Xn]` register overlap violations (`t <= n <= t+7` forbidden per ARMv8.7-A ARM C6.2.155).
- **Cost Unit:** `C = 1,000` scalar ARMv8.7-A instructions per target-group-operation equivalent (`classical-group-work-v2`).
- **Stack Alignment:** Every static `sp` adjustment across all 6 units is strictly `0 mod 64` (`cs_asm_audit.py --sp-align 64`: `0` findings).
- **Randomness & Zeroing:** Idealized uniform 64-bit `mrs Xd, rndr` (`Z = 0`); architectural 2,048-B `dc zva` (`zero_zva_2048`, `514` insns / `512` KiB) with exact 256-B `DC ZVA` sensitivity (`123.682063250037398`) disclosed.

## 2. Explicit AXI5 Remote-Atomic & Shared T-Bank Declaration (`classical-group-work-v2` / `exploratory-single-review-v1`)

This submission **explicitly declares** two architectural hardware primitives on top of scalar ARMv8.7-A (`+ls64+lse+rng`, `-mgeneral-regs-only`), priced directly under `classical-group-work-v2` (`C = 1,000`) and justified under `exploratory-single-review-v1`:

1. **Direct-Home AXI5 Remote Atomics (`ST64B` / `CAS` / `LDADD`):**
   - Each generator node (`N_G = 2^57 < 2^58`) maps two 64-byte hardware aperture windows `H_ACT_0` (`0xFFC9_0000_0000_0000`) and `H_ACT_1` (`0xFFC9_0000_0000_1000`) into Normal Non-Cacheable, Point-of-Coherency (PoC) space.
   - `st64b x0, [H_ACT_k]` latches raw torus words `(L0, L1, L2)` in a blocking `MaxTrans = 1` bridge, extracting `h_id = (L2[63:14] (50b), L1[19:14] (6b), L0[63:31] (33b))` (`N_H = 2^89`) and `bkt = L1[63:20]` (`HB = 44`).
   - `cas x15, x13, [H_ACT_k]` writes `w2 | 1` (forced by `orr x8, x8, #1`). On CAS success, `stp x14, x0, [H_ACT_k, #8]` writes `(w3, L0)` with **ZERO `bfi`**. On CAS miss (`<= 0.017707`), `L_v5_hh_common` (`13` insns billed conservatively incl. `5`-insn even-leaf trampoline preserving `x30` at `[sp, #336]`, `11` on odd leaves) targets `[H_ACT_k + #24]` with wrap-free `tbz x18, #63, L_v5_cas_sink` (`R2_OVERFLOW` at `[0xFFFF_0000_0000_0000, 2^64)`, `32 * N_G = 2^62 < 2^63`) and restores `mov x15, #0`. **ZERO remote `SWP` on G**: local `HH_OVF` chaining (`HB_OVF = 41`, `G_SIB = 8`, 11-bit contiguous tag `tst x11, #0x7FF00000`) runs on H-nodes inside `home_ovf_scan_p256` (in `home_a_p256.s`) after `dsb sy` + barrier.
   - **Fabric Switch Census (`FABRIC_BYTES`):** Non-blocking radix-256 switch ports hold `MaxTrans = 1` 64-byte flit (`<= 128 B`/endpoint, `<< 10^-8` of cluster RAM `2^138.732156 B`).

2. **Read-Only Passive Wire-Slicing Shared T-Banks (`STB_SHARD`):**
   - Stores per-X Carry-Extended 5-table Toom-3 `Q_TBL_TOOM3 (96+96+64, c_ext in [-1, 3])` (`13 * 2^96 + 8 * 2^64` billed rows/X — **ZERO** global `SQ_TBL_v3`!), `18`-bank `100`-bit `K_FWD`, `J2/J3/J4` Newton, unified 6-bank Level-2 Lagrange `L_0..L_3`, and global `R256_0..2`, built cold-start by the 3 assembled `tbld_*` kernels in `home_a_p256.s` (`row tbl_build <= 0.5037` insns/inc) in `STB_SHARD` (`266,306,846,784` B/H-node = `248.02 GiB/H-node`).
   - **Zero `LD64B` Register Overlaps:** Every `ld64b Xt, [Xn]` across all 6 units satisfies `not (t <= n <= t + 7)` per ARMv8.7-A ARM C6.2.155 (`mul_red256_v5` puts `L` in `(x16, x17, x29, x30)` across `bwd_k8` & `mul_red256_v5_fn` so `R256_1`/`R256_2` use overlap-free `ld64b x0, [x12]` and `ld64b x0, [x13]` in exact `87` hot body insns; `fwd_k8`'s 2 muls use `L = x4..x7` + `ldp+ldp` in `89` insns).


## 3. Strictly Disjoint `< 2^64` B Flat Virtual Memory Maps

Every region is 64-byte aligned, pairwise disjoint, and strictly inside `[0, 2^64)`:

### Generator Node (`N_G = 2^57` nodes; total `1,153,378,618,542,510,592` B = `2^60.000572` B `< 2^64` B)

| Region | Base VA | Size |
|---|---|---:|
| `REQ_BUF` | `0x0` | `1,152,921,504,606,846,976` B |
| `SEED_ARCHIVE` | `0x2000000000000000` | `457,113,600,000,000` B |
| `YVIEW_WIN` | `0x3000000000000000` | `67,108,864` B |
| `SCRATCH_CODE` | `0xffc0000000000000` | `268,435,456` B |
| `H_ACT_AP` | `0xffc9000000000000` | `8,192` B |
| `PORT_MMIO` | `0xffc9100000000000` | `4,096` B |
| `HW_FIFOS` | `0xffc9100000001000` | `107,008` B |

### Home / T-Bank Node (`N_H = 2^89` nodes; total `934,851,459,007,040` B = `2^49.731731` B `< 2^64` B)

| Region | Base VA | Size |
|---|---|---:|
| `HH_INLINE` | `0x0` | `562,949,953,421,312` B |
| `HH_OVF` | `0x100000000000000` | `17,592,186,044,416` B |
| `NX_OVF` | `0x200000000000000` | `70,368,744,177,664` B |
| `CAND_BUF` | `0x300000000000000` | `2,199,023,255,552` B |
| `STB_SHARD` | `0x400000000000000` | `266,306,846,784` B |
| `H_OVF_CUR` | `0x600000000000000` | `4,096` B |
| `PHASE0_BUF` *(backed only on `N_P0 = 2^73` subset; `0` B on standard H-nodes)* | `0x1000000000000000` | `18,014,398,509,481,984` B |
| `SCRATCH_CODE` | `0xffc0000000000000` | `268,435,456` B |
| `PORT_MMIO` | `0xffc9100000000000` | `4,096` B |
| `HW_FIFOS` | `0xffc9100000001000` | `107,008` B |
| `R2_OVERFLOW` | `0xffff000000000000` | `281,474,976,710,656` B |

- **Total Cluster RAM:** `578,815,333,347,422,085,774,390,718,954,488,234,770,432` B (`<= 2^138.732156` B).
- **Shared Read-Only T-Bank Storage:** `164,835,954,170,020,072,387,943,874,589,485,957,120` B total (`266,306,846,784` B/H-node = `248.02 GiB/H-node` in `STB_SHARD`).

## 4. Assembly Unit Inventory & Native `cs-arm64` ELF / Valgrind Verification

All 6 units assemble cleanly with `clang -Werror` locally and natively on Linux/AArch64 (`cs-arm64`), link into a single native AArch64 ELF binary with zero undefined symbols, and match `encoding_audit.json` bit-for-bit:

| Assembly Unit | Source Bytes | Instructions | `.text` Bytes | `.text` SHA-256 |
|---|---:|---:|---:|---|
| `field_fwd_p256.s` | `37161` B | `2011` | `8044` B | `e8730a84170167eb...` |
| `home_a_p256.s` | `48919` B | `2096` | `8384` B | `c680614557072f79...` |
| `home_b_p256.s` | `49990` B | `2100` | `8400` B | `a4ea678f5e8dcd94...` |
| `p256_stb_v6_octad_cas.s` | `56588` B | `2903` | `11612` B | `06e294b76064fc83...` |
| `relay1_p256.s` | `48784` B | `1960` | `7840` B | `664b68c81998ba09...` |
| `route_p256.s` | `39951` B | `1874` | `7496` B | `600f3d52b5612f19...` |
| **Total (6 units)** | — | **`12944`** | **`51776` B** | `sp_align_bytes = 64` |

Native `cs-arm64` Valgrind Callgrind `Ir` & `a64_sim.py` ground-truth measurements:
- `mul_red256_v5_fn` (`87` hot body insns, `108` total = `12` pro + `87` body + `9` epi, `0` `LD64B` overlaps): `100/100` exact in `a64_sim.py` (`108` exact steps; LS64 unit).
- `q_tbl_toom3_p256_fn` (`57` hot body insns, `72` total = `7` pro incl. `ldr x15, [x0, #32]` + `57` body + `8` epi, `0` `LD64B` overlaps): `208/208` exact across all 5 `c_ext in [-1, 3]` in `a64_sim.py` (`72` exact steps; LS64 unit).
- `yprep_stb_v5_p256`: `2,805` dyn steps in `a64_sim.py` (`<= 2994` static WC billed in `ledger.py`; live `F_carry[0..4]`, `t^1..t^8`, `F448` exact).
- `gfp_inv_p256`: `22,028` exact Ir on native `cs-arm64` Valgrind Callgrind (`== 22,028` in `a64_sim.py` and `ledger.py`).
- `tbld_sq_m_p256` (16B, 12 rows): `77` exact Ir on native `cs-arm64` Valgrind Callgrind (`13` pro + `12 * 5` loop + `4` epi).
- `tbld_qtoom3_p256`: verified double-overflow safe `(u=2^256-1, step=2^256-1)` and exact 2nd-difference quadratic `u` + `E_tor` in `a64_sim.py`.
- `home_ovf_scan_p256` (5-record inline + chain + 11-bit tag `L0[30:20]` negative-control test): `313` steps in `a64_sim.py`.
