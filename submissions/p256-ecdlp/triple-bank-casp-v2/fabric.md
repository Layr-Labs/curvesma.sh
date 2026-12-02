# Machine Architecture, Memory Map, and Synchronization Spec (`triple-bank-casp-v2`)

This document specifies the complete analytical scalar AArch64 machine architecture, virtual-to-physical aperture decode bridge, memory inventory, lock-free atomic protocol, bounded retry/walk limits, synchronization barriers, and explicit machine premises used by `triple-bank-casp-v2` for `tracks/p256-ecdlp`.

## 1. Instruction Set Profile and Explicit Analytical Machine Premises

Every timed kernel in `fwd_p256.s` (`1,108` static insns, `21,890 B`), `bwd_p256.s` (`2,571` static insns, `50,077 B`), and `home_p256.s` (`476` static insns, `9,627 B`) is pure 64-bit scalar integer AArch64 (`4,155` static instructions total, `16,620 B` `.text`, zero SIMD/NEON/SVE/vector/crypto instructions) assembled cleanly with zero warnings by:

```sh
clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -c
```

All architectural extensions and analytical fabric premises are disclosed explicitly:

1. **Scalar extensions used:**
   - Base ARMv8.0-A scalar integer ALU, branches, `ldp`/`stp`, `extr`, `bfi`, `ubfx`, `mul`, `umulh`, `dsb sy`, and `dc zva` (256-byte cache-line zeroing).
   - `FEAT_LS64` (`ld64b`, `st64b`): 64-byte single-copy atomic loads/stores on 8 consecutive GP registers (`Rt` even, `Rt <= 22`, base register `Rn` strictly outside `[Rt, Rt+7]` per ARMv8.7-A rules, enforced by `a64_sim.py` and `clang`). Exact locations:
     - `fwd_p256.s`: `10` `ld64b`/`st64b` per loop pair (`6` incidences): `6` forward-bank `ld64b`, `2` `eps_tab` fold `ld64b`, `2` `BATCH_BUF` `st64b`.
     - `bwd_p256.s`: `38` `ld64b` per triple (`3` incidences): `1` `BATCH_BUF`, `1` `XDESC_BUF`, `3×4` `D`/fold = `12`, `3×3` `C1` = `9`, `3×3` `COMB` = `9`, `3×2` `rows_2yY` = `6`.
     - `home_p256.s`: `1` `st64b` per row in each of `tbld_canon_row`, `tbld_canon_pair_row`, `tbld_label_row`, `tbld_comb_row`.
   - `FEAT_LSE` (`casp`, `ldadd`, `stadd`): 128-bit compare-and-swap pair on aligned `(x0, x1)` vs `(x12, x13)` into `HH_INLINE`, plus 64-bit atomic fetch-add (`ldadd`) and atomic add (`stadd`) on `H_OVF_CUR` in `bwd_p256.s`.
   - `FEAT_RNG` (`mrs Xd, rndr`): ideal architectural random 64-bit bit words (`Z = 0` in the ideal-coin probability space of `tracks/classical-group-work-v2.json`), with every `RNDR` read and every modular rejection-sampling loop guarded by an explicit deterministic **`T_REJ = 16`** retry counter (aborting cleanly after `16` failures so strict all-path deterministic worst-case work is finite even under adversarial stall/rejection sequences).
2. **Blocking single-outstanding decode bridge & route latches:**
   - Each generator endpoint `G` owns a private per-initiator MMIO latch block at `LATCH_BASE = 0xC000_0000_0000_0000` (local to that initiator, never shared across endpoints).
   - Writes (`str`/`stp`) to `LATCH_BASE` complete in program order before the subsequent memory access issued by that same initiator (blocking single-outstanding in-order CPU-to-decode bridge).
   - The decode bridge translates 64-bit virtual addresses in `[0x4000_0000_0000_0000, 0x8000_0000_0000_0000)` (passive read-only table banks) or `[0x8000_0000_0000_0000, 0x9002_0000_0001_0000)` (remote home `HH_INLINE` / `R2_OVERFLOW`) using the initiator's own latched high-order bank/home IDs into a physical fabric request.
   - This is an **analytical scalar-instruction complexity model** (`tracks/classical-group-work-v2.json`: instruction counts, not CPU cycle timings or physical wire delay); all addressing, latch writes, atomic ops, overflow scans, zeroing, bank builds, barriers, and candidate resolution instructions are charged in full at 1 instruction per scalar AArch64 instruction.
3. **PoC atomic serialization & Normal Non-Cacheable memory:**
   - Remote `HH_INLINE` and `R2_OVERFLOW` regions are mapped Normal Non-Cacheable at the home endpoint's Point of Coherency (PoC). Concurrent `CASP` to the same 16-byte slot and concurrent `LDADD`/`STADD` to `H_OVF_CUR` serialize atomically at the home PoC.
4. **Global group barriers:**
   - Between each of the `G_grp = 1,024` synchronized groups, all `N_G = 2^61` generators execute `dsb sy` before entering the global barrier, after which all `N_HOME = 2^87` homes run `ovf_scan_p256` (`OVF_WALK_CAP = 64`) and resolve any 176-bit candidates. All barrier instructions are explicitly charged in `row_sync_res`.
5. **Explicit `no-LS64` sensitivity:**
   - Replacing every `ld64b`/`st64b` with `4` scalar `ldp`/`stp` instructions adds `+3` instructions per `ld64b`/`st64b` (`+5.00` insns/inc in `fwd_triple_p256` and `+38.00` insns/inc in `bwd_triple_p256` = `+43.00` insns/inc, plus `+3` insns/row in passive bank builds and corresponding `cap_tail` adjustment). Recomputed in `ledger.py`, the exact `no-LS64` claim is **`124.456531634454350`** (`-0.199861` bits below `124.656393`).

---

## 2. Endpoints, Pool Structure, and Virtual Address Map

| Tier | Count | Role & Local State |
|---|---|---|
| Generator endpoints `G` | `N_G = 2^61` | Partitioned evenly across `N_pools = 512` disjoint deterministic public `X`-pools (`pool_id = src_gen_id >> 52`, `2^52` generators/pool). Runs `ychain_batch_p256`, `yprep_p256`, `fwd_triple_p256`, `gfp_inv_p256`, `bwd_triple_p256`. |
| Home endpoints `H` | `N_HOME = 2^87` | Indexed by 87-bit `home_id = L2[63:0] || L1[63:41]`. Owns `HH_INLINE`, `HH_OVF`, `R2_OVERFLOW`, `ovf_next`, `CAND_BUF`. Runs `zero_zva_256` once at startup and `ovf_scan_p256` (`OVF_WALK_CAP = 64`) once per executed group. |
| Shared passive table banks | `N_pools = 512` pools | Read-only after startup build (`tbld_*`), shared across all `2^52` generators in pool `p`. |
| Relay tier | `0` | Eliminated (`d_rl = 0`); direct `G -> H` `CASP`/`LDADD`. |

### Virtual Address Map (Per Generator `G`)

| Virtual Address Range | Target Region | Access Mechanism |
|---|---|---|
| `[0x0000_0000_0000_0000, 0x3FFF_FFFF_FFFF_FFFF]` | Local generator DRAM (`BATCH_BUF` 4 MiB, `XDESC_BUF` 64 KiB, `Y_CTX`, `EPS_TAB`, `seed_archive` 8 TiB, `REQ_BUF` 8 PiB, stack) | Standard scalar loads/stores |
| `[0x4000_0000_0000_0000, 0x8000_0000_0000_0000)` | Passive read-only table banks of `G`'s assigned pool `p` | `bits[61:56]` = `FAM` (`0..32`), `bits[47:38]` = `triple_idx` (or `pair_idx`), `bits[37:6]` = 32-bit `row_lo`, `bits[5:0] = 0`; high bank bits from `LATCH_BASE`/`LATCH_FWD` |
| `[0x8000_0000_0000_0000, 0x8002_0000_0000_0000)` | Remote home `HH_INLINE` (`2^44` × 32B = `2^49` B = 512 TiB) | Target `home_id` in `LATCH_BASE+32..47`; offset `bkt << 5` (`bits[48:5]`) |
| `0x9000_0000_0000_0000` | Remote home `H_OVF_CUR` (initialized to `0x9000_0000_0001_0000`) | Target `home_id` in `LATCH_BASE+32..47`; `ldadd #32` / `stadd #-32` |
| `[0x9000_0000_0001_0000, 0x9002_0000_0001_0000)` | Remote home `R2_OVERFLOW` (`CAP_H = 2^44` × 32B = 512 TiB) | Target `home_id` in `LATCH_BASE+32..47`; stores `(meta0, meta1, L0, bkt_44b)` |
| `0xC000_0000_0000_0000 .. +0x130` | Local initiator route latches (`W0, W1, W2`, `H_LATCH_L2/L1`, `FWD 0..5`) | Blocking in-order `str`/`stp` |

---

## 3. `(64, 96, 96)` Window Partition and Passive Bank Layout

A 256-bit value $Z = z_0 + 2^{64} z_1 + 2^{128} z_2 + 2^{192} z_3$ is split into three disjoint windows:
- **W0 (bits `0..63`, 64b):** `row_lo = z_0[31:0]`, `bank = latch[0][63:32] = z_0[63:32]`. Rows: $2^{64}$.
- **W1 (bits `64..159`, 96b):** `bank = latch[8][63:0] = z_1`, `row_lo = z_2[31:0]`. Value $z_1 + 2^{64} z_2[31:0]$, shift `64`. Rows: $2^{96}$.
- **W2 (bits `160..255`, 96b):** `bank = latch[16][63:0] = z_3`, `row_lo = z_2[63:32]`. Value $z_2[63:32] + 2^{32} z_3$, shift `160`. Rows: $2^{96}$.

Latching all three windows takes 2 instructions (`stp z0, z1, [x22, #0]; str z3, [x22, #16]`) and only 1 extraction shift (`lsr x16, z2, #32`). Table families (`FAM 0..32`): `0..5` paired forward (`tbld_canon_pair_row`, `34` insns/row WC), `6..14` `D32/D21/D31` (`tbld_canon_row`, `19` insns/row WC), `15..23` `C1_1..3` (`tbld_label_row`, `25` insns/row WC), `24..32` `COMB_1..3` (`tbld_comb_row`, `44` insns/row WC).

---

## 4. Direct `G -> H` `CASP`, Exact 44-Bit `bkt` Masking, Race-Freedom, and Bounce-Back Invariant

### 4.1 128-bit Metadata Packing `(meta0, meta1)`

- `meta0`: `bit 0 = 1` (`occ`, guaranteeing `meta0 != 0`), `bits [61:1] = src_gen_id` (`61` bits; `bits [61:53]` = 9-bit `pool_id` in `0..511`), `bits [63:62] = g[9:8]`.
- `meta1`: `bits [63:56] = g[7:0]`, `bits [55:48] = b` (`0..255`), `bits [47:10] = u` (`38` bits: `seg_idx = u >> 20` in `0..2^18-1`, `step = u & (2^20 - 1)`), `bits [9:0] = triple_idx` (`0..1023`).

### 4.2 Exact 44-Bit Bucket Index Format in `R2_OVERFLOW`

On the hot path, `extr x10, x5, x4, #61` extracts `L[124:61]`, whose low `44` bits `x10[43:0]` are `bkt = (L >> 61) mod 2^44` while high `20` bits `x10[63:44]` carry `H mod 2^20`. `bfi x27, x10, #5, #44` consumes only the low `44` bits for the inline `CASP` address. On `CASP` loss, every cold stub (`L_cp_*` / `L_cm_*` in `bwd_p256.s`) explicitly masks `x10` to exact `44` bits before writing the 32-byte `R2_OVERFLOW` record:

```asm
ldp x16, x17, [sp, #256]    // x16 = &H_OVF_CUR, x17 = H_OVF_END
movz x19, #32
ldadd x19, x14, [x16]       // atomic fetch-add +32
cmp x14, x17
b.hs L_oc                   // unsigned >= H_OVF_END: bounce back
stp x12, x13, [x14, #0]     // store (meta0, meta1)
ubfx x10, x10, #0, #44      // strip H[19:0] -> exact 44-bit bucket index in [0, 2^44)
stp L0, x10, [x14, #16]     // store (L0, bkt_44b)
...
L_oc:
movn x19, #31               // -32
stadd x19, [x16]            // atomic bounce-back -32
```

Consequently, `ovf_scan_p256` loads exact `0 <= x3 < 2^44` from `[rec_ptr, #24]` and addresses the exact inline slot `HH_INLINE + (x3 << 5)` (`add x4, x22, x3, lsl #5`, with zero home-ID offset error), masks `and x7, x3, x25` for `HH_OVF`, and walks at most `OVF_WALK_CAP = 64` prior overflow entries (counter `x0`, initialized to `64` only when `head != 0`). This complete path—from `bwd_triple_p256` writing `HH_INLINE` and `R2_OVERFLOW` for genuine NIST P-256 colliding cross-pool leaves at a non-zero `(H mod 2^20) != 0` home directly into `ovf_scan_p256` and recovering `x`—is verified bit-exact in `experiment.py`.

### 4.3 Race-Freedom and Pathwise Bounce-Back Proof

1. **Race-freedom of `CASP` + `str L0`:** Each `HH_INLINE` slot starts `(0, 0)` from `zero_zva_256`. Since `meta0 & 1 == 1` and slots are never cleared during the run, at most one generator ever wins `CASP` on a slot and writes `[x27, #16]`. On `L+` `CASP` win, `x0 == 0` guarantees `(x0, x1) == (0, 0)` for `L-`; on `L+` loss, `L_cp` restores `(x0, x1) = (0, 0)`. All generators execute `dsb sy` and enter the global group barrier before any home invokes `ovf_scan_p256`.
2. **Pathwise wrap-freedom of `H_OVF_CUR`:** With `H_OVF_BASE = 0x9000_0000_0001_0000`, `H_OVF_END = 0x9002_0000_0001_0000`, and decode-bridge/PoC admission backpressure of at most `2^56` concurrent uncommitted cold `LDADD`s per home:
   $$H_{\text{OVF\_BASE}} \le H_{\text{OVF\_CUR}} \le H_{\text{OVF\_END}} + 32 \cdot 2^{56} = 0\text{x}9022\_0000\_0001\_0000 < 2^{64}.$$
   Thus `cmp x14, x17; b.hs L_oc` never wraps modulo $2^{64}$, zero bytes are written at or above `H_OVF_END`, and after the group barrier $H_{\text{OVF\_CUR}} \le H_{\text{OVF\_END}}$.

---

## 5. Peak Reserved Memory Inventory

| Component | Per-Unit Size | Count | Total Bytes |
|---|---|---|---|
| Home `HH_INLINE` (`2^44` × 32B) | `512 TiB` | `2^87` homes | `2^136` B |
| Home `HH_OVF` (`2^42` × 8B) | `32 TiB` | `2^87` homes | `2^132` B |
| Home `R2_OVERFLOW` (`CAP_H = 2^44` × 32B) | `512 TiB` | `2^87` homes | `2^136` B |
| Home `ovf_next` (`CAP_H = 2^44` × 16B) | `256 TiB` | `2^87` homes | `2^135` B |
| Home `CAND_BUF` (`2^24` × 32B) + 64 KiB ctrl | `512 MiB + 64 KiB` | `2^87` homes | `~2^116` B |
| **Total Home Tier** | `1,312 TiB + 512 MiB + 64 KiB` | `2^87` | **`223,225,315,787,026,573,391,041,634,175,154,839,879,680` B** |
| Generator `seed_archive` (`2^36` segs × 128B) | `8 TiB` | `2^61` gens | `2^104` B |
| Generator `REQ_BUF` (`REQ_CAP_GRP = 2^48` × 32B) | `8 PiB` | `2^61` gens | `2^114` B |
| Generator `BATCH_BUF` (4 MiB) + `XDESC` + scratch | `~5.1 MiB` | `2^61` gens | `~2^83.3` B |
| **Total Generator Tier** | `8 PiB + 8 TiB + 5.1 MiB` | `2^61` | **`20,789,469,855,983,336,108,144,052,962,066,432` B** |
| Shared Passive Table Banks (`512` pools × `10` × `1,024` × `(2^64 + 2^97)` × 64B) | — | `512` pools | **`53,169,119,837,586,335,112,579,183,785,709,404,160` B** (`2^125.32` B) |
| Fabric decode-bridge latches & switch state | `4 KiB` | `2^61 + 2^87` | **`633,825,309,558,847,666,487,642,030,080` B** (`2^99` B) |
| **Exact Peak Reserved Memory Total** | — | — | **`223,278,505,696,967,841,019,049,169,169,481,153,380,352` B (`<= 2^137.357897 B`)** |

Nonuniform advice: **`0` bytes** (`<= 2^0` bytes); all public `X`-points and passive banks are constructed cold during the opened run and charged in `row_bank_build`.
