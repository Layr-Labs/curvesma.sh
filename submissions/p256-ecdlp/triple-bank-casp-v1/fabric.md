# Machine Architecture, Memory Map, and Synchronization Spec (`triple-bank-casp-v1`)

This document specifies the complete analytical scalar AArch64 machine architecture, virtual-to-physical aperture decode bridge, memory inventory, lock-free atomic protocol, synchronization barriers, and explicit machine premises used by `triple-bank-casp-v1` for `tracks/p256-ecdlp`.

## 1. Instruction Set Profile and Explicit Analytical Machine Premises

Every timed kernel in `fwd_p256.s` (1,108 static insns, `21,890 B`), `bwd_p256.s` (2,559 static insns, `49,789 B`), and `home_p256.s` (463 static insns, `9,424 B`) is pure 64-bit scalar integer AArch64 (`4,130` static instructions total, `16,520 B` `.text`, zero SIMD/NEON/SVE/vector/crypto instructions) assembled cleanly with zero warnings by:

```sh
clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse+rng -Wall -Wextra -c
```

All architectural extensions and analytical fabric premises are disclosed explicitly:

1. **Scalar extensions used:**
   - Base ARMv8.0-A scalar integer ALU, branches, `ldp`/`stp`, `extr`, `bfi`, `ubfx`, `mul`, `umulh`, `dsb sy`, and `dc zva` (256-byte cache-line zeroing, conservative and matching existing P-256 submissions).
   - `FEAT_LS64` (`ld64b`, `st64b`): 64-byte single-copy atomic loads/stores on 8 consecutive GP registers (`Rt` even, `Rt <= 22`, base register `Rn` strictly outside `[Rt, Rt+7]` per ARMv8.7-A rules, enforced by `a64_sim.py` and `clang`). Exact locations:
     - `fwd_p256.s`: `10` `ld64b`/`st64b` per loop pair (6 incidences): 6 forward-bank `ld64b`, 2 `eps_tab` fold `ld64b`, 2 `BATCH_BUF` `st64b`.
     - `bwd_p256.s`: `38` `ld64b` per triple (3 incidences): 1 `BATCH_BUF`, 1 `XDESC_BUF`, 3×3 `D`-table + 3 fold `eps_tab` = 12, 3×3 `C1` = 9, 3×3 `COMB` = 9, 3×2 `rows_2yY` = 6.
     - `home_p256.s`: `1` `st64b` per row in each of `tbld_canon_row`, `tbld_canon_pair_row`, `tbld_label_row`, `tbld_comb_row`.
   - `FEAT_LSE` (`casp`, `ldadd`, `stadd`): 128-bit compare-and-swap pair on aligned `(x0, x1)` vs `(x12, x13)` into `HH_INLINE`, plus 64-bit atomic fetch-add (`ldadd x19, x14, [x16]`) and atomic add (`stadd x19, [x16]`) on `H_OVF_CUR` in `bwd_p256.s`.
   - `FEAT_RNG` (`mrs Xd, rndr`): ideal architectural random bit words used for the 128-bit run gate (`gate_p256`), fresh per-segment seeds `(r_c, c_c, s_c)`, and fresh per-batch blinding `(r_1, eps_2)`.
2. **Blocking single-outstanding decode bridge & route latches:**
   - Each generator endpoint `G` owns a private per-initiator MMIO latch block at `LATCH_BASE = 0xC000_0000_0000_0000` (local to that initiator, never shared across endpoints).
   - Writes (`str`/`stp`) to `LATCH_BASE` complete in program order before the subsequent memory access issued by that same initiator (blocking single-outstanding in-order CPU-to-decode bridge).
   - The decode bridge translates a 64-bit virtual address in the aperture `[0x4000_0000_0000_0000, 0x8000_0000_0000_0000)` (passive read-only table banks) or `[0x8000_0000_0000_0000, 0x9000_0000_0010_0000)` (remote home `HH_INLINE` / `R2_OVERFLOW`) using the initiator's own latched high-order bank/home IDs into a physical fabric request routed to the addressed bank or home endpoint.
   - This is an **analytical scalar-instruction complexity model** (`tracks/classical-group-work-v2.json`: instruction counts, not wall-clock latency or silicon wire delay); all addressing, latch writes, atomic ops, overflow scans, zeroing, bank construction, barriers, and candidate resolution instructions are charged in full at 1 instruction per scalar AArch64 instruction.
3. **PoC atomic serialization & Normal Non-Cacheable memory:**
   - Remote `HH_INLINE` and `R2_OVERFLOW` regions are mapped Normal Non-Cacheable at the home endpoint's Point of Coherency (PoC). Concurrent `CASP` to the same 16-byte slot and concurrent `LDADD`/`STADD` to `H_OVF_CUR` serialize atomically at the home PoC.
4. **Global group barriers:**
   - Between each of the `G_grp = 1,024` synchronized groups, all `N_G = 2^61` generators execute `dsb sy` (draining all in-flight remote `CASP`, `str L0`, `LDADD`, and `STADD` transactions to PoC completion) before entering the global barrier, after which the `N_HOME = 2^87` homes run `ovf_scan_p256` and resolve any 176-bit candidates. All barrier instructions are explicitly charged in `row_sync_res`.
5. **Explicit `no-LS64` sensitivity (baseline ARMv8.2+LSE+RNG without `FEAT_LS64`):**
   - Replacing every `ld64b`/`st64b` with 4 scalar `ldp`/`stp` instructions adds exactly `+3` instructions per `ld64b`/`st64b`: `+3 * 10 / 6 = +5.00` insns/inc in `fwd_triple_p256` and `+3 * 38 / 3 = +38.00` insns/inc in `bwd_triple_p256` (`+43.00` insns/inc total), plus `+3` insns/row in passive bank builders. Recomputed in `ledger.py`, the exact `no-LS64` claim is **`124.454830268729560`** (still `-0.201563` bits below `124.656393`).

---

## 2. Endpoints, Pool Structure, and Virtual Address Map

| Tier | Count | Role & Local State |
|---|---|---|
| Generator endpoints `G` | `N_G = 2^61` | Partitioned evenly across `N_pools = 512` disjoint deterministic public `X`-pools (`pool_id = src_gen_id >> 52`, `2^52` generators/pool). Runs `ychain_batch_p256`, `yprep_p256`, `fwd_triple_p256`, `gfp_inv_p256`, `bwd_triple_p256`. |
| Home endpoints `H` | `N_HOME = 2^87` | Indexed by 87-bit `home_id = L2[63:0] || L1[63:41]`. Owns `HH_INLINE`, `HH_OVF`, `R2_OVERFLOW`, `ovf_next`, `CAND_BUF`. Runs `zero_zva_256` (once at startup) and `ovf_scan_p256` (once per executed group). |
| Shared passive table banks | `N_pools = 512` pools | Read-only after one-time startup build (`tbld_*`). Shared by all `2^52` generators assigned to pool `p` (zero replication across generators in the same pool). |
| Relay tier | `0` | Eliminated (`d_rl = 0`); generators write directly to homes via `CASP`/`LDADD`. |

### Virtual Address Map (Per Generator `G`)

| Virtual Address Range | Target Region | Access Mechanism |
|---|---|---|
| `[0x0000_0000_0000_0000, 0x3FFF_FFFF_FFFF_FFFF]` | Local generator DRAM (`BATCH_BUF` 4 MiB, `XDESC_BUF` 64 KiB, `Y_CTX`, `EPS_TAB`, `seed_archive` 8 TiB, `REQ_BUF` 2 PiB, stack) | Standard `ldr`/`str`/`ldp`/`stp`/`ld64b`/`st64b` |
| `[0x4000_0000_0000_0000, 0x8000_0000_0000_0000)` | Passive read-only table banks of `G`'s assigned pool `p` | `bits[61:56]` = `FAM` (`0..32`), `bits[47:38]` = `triple_idx` (or `pair_idx`, `0..1023`), `bits[37:6]` = 32-bit `row_lo`, `bits[5:0] = 0`; upper bank bits read from `LATCH_BASE` / `LATCH_FWD` |
| `[0x8000_0000_0000_0000, 0x8002_0000_0000_0000)` | Remote home `HH_INLINE` (`2^44` 32B slots = `2^49` B = 512 TiB) | Target `home_id` latched in `LATCH_BASE+32` (`L2`) and `LATCH_BASE+40` (`L1`, decoder takes `L1[63:41]`); offset `bkt << 5` (`bits[48:5]`) |
| `0x9000_0000_0000_0000` | Remote home `H_OVF_CUR` (8B atomic cursor, initialized to `0x9000_0000_0001_0000`) | Target `home_id` latched in `LATCH_BASE+32..47`; `ldadd #32` / `stadd #-32` |
| `[0x9000_0000_0001_0000, 0x9002_0000_0001_0000)` | Remote home `R2_OVERFLOW` (`CAP_H = 2^44` × 32B = `2^49` B = 512 TiB) | Target `home_id` latched in `LATCH_BASE+32..47`; `stp meta0, meta1` and `stp L0, bkt` |
| `0xC000_0000_0000_0000 .. +0x130` | Local initiator route latches: `+0, +8, +16` (`W0, W1, W2` backward latches), `+32, +40` (`H_LATCH_L2, H_LATCH_L1`), `+0x100..+0x128` (`FWD` latches 0..5) | Blocking in-order `str`/`stp` |

---

## 3. `(64, 96, 96)` Window Partition and Route-Latch Decoding

A 256-bit value $Z = z_0 + 2^{64} z_1 + 2^{128} z_2 + 2^{192} z_3$ is partitioned into three disjoint bit windows:

- **W0 (bits `0..63`, 64 bits):** `row_lo = z_0[31:0]` (via `bfi x24, z0, #6, #32`), `bank = latch[0][63:32] = z_0[63:32]`. Represents $v_0 = z_0$, shift `0`. Bank count $2^{32}$, rows/bank $2^{32}$, total rows $2^{64}$.
- **W1 (bits `64..159`, 96 bits):** `bank = latch[8][63:0] = z_1[63:0]`, `row_lo = z_2[31:0]` (via `bfi x24, z2, #6, #32`). Represents $v_1 = z_1 + 2^{64} z_2[31:0]$, shift `64`. Bank count $2^{64}$, rows/bank $2^{32}$, total rows $2^{96}$.
- **W2 (bits `160..255`, 96 bits):** `bank = latch[16][63:0] = z_3[63:0]`, `row_lo = z_2[63:32]` (via `lsr x16, z2, #32; bfi x24, x16, #6, #32`). Represents $v_2 = z_2[63:32] + 2^{32} z_3$, shift `160`. Bank count $2^{64}$, rows/bank $2^{32}$, total rows $2^{96}$.

**Key architectural property:** Latching all three windows requires only **two instructions** (`stp z0, z1, [x22, #0]; str z3, [x22, #16]`) and only **one extraction shift** (`lsr x16, z2, #32`) across all three windows. For any fixed `bank`, incrementing `row_lo` by `1` advances the represented value linearly (by $+1$ in W0, $+2^{128}$ in W1, $+2^{160}$ in W2), so `tbld_canon_row`, `tbld_canon_pair_row`, `tbld_label_row`, and `tbld_comb_row` construct every bank sequentially with exact zero-drift Euclidean `(q, rem)` arithmetic.

### Passive Table Family Map (`FAM 0..32`)

| `FAM` IDs | Family | Line Format (64B `LD64B`) | Builder Kernel |
|---|---|---|---|
| `0..2`, `3..5` | `FWD_T1`, `FWD_T2` (`T_X/2 = 512` pairs) | Words `0..3`: triple `2j` term; Words `4..7`: triple `2j+1` term (canonical `< p`) | `tbld_canon_pair_row` (`34` insns/row WC) |
| `6..8`, `9..11`, `12..14` | `D32`, `D21`, `D31` (`T_X = 1,024` triples) | Words `0..3`: $(x_b - x_a) \cdot Z_w \bmod p$ (canonical `< p`); Words `4..7`: `0` | `tbld_canon_row` (`19` insns/row WC) |
| `15..23` | `C1_1..3` (`3 * T_X` triples) | Words `0..2`: $\lfloor 2^{192} (c_1 R^{-1} Z_w \bmod p) / p \rfloor$; Words `3..7`: `0` | `tbld_label_row` (`25` insns/row WC) |
| `24..32` | `COMB_1..3` (`3 * T_X` triples) | Words `0..3`: $y_X R^{-1} Z_w \bmod p$ (canonical `< p`); Words `4..6`: $\lfloor 2^{192} ((c_2 R^{-1} Z_w + x_X \mathbf{1}_{w=0}) \bmod p) / p \rfloor$; Word `7`: `0` | `tbld_comb_row` (`44` insns/row WC) |

---

## 4. Direct Lock-Free `G -> H` `CASP` Protocol, Race-Freedom, and Bounce-Back Invariant

### 4.1 128-bit Metadata Packing `(meta0, meta1)`

Every triple across the entire full-horizon run (`S_max = 3 * 2^128` leaves = `2^127` triples × `6` leaves/triple) is uniquely identified by 127 bits plus a permanent non-zero occupancy bit:

- `meta0` (64 bits): `bit 0 = 1` (`occ`, guaranteeing `meta0 != 0` for every written record), `bits [61:1] = src_gen_id` (61 bits; `bits [61:53]` = 9-bit `pool_id` in `0..511`), `bits [63:62] = g[9:8]` (top 2 bits of group index `g in 0..1023`).
- `meta1` (64 bits): `bits [63:56] = g[7:0]` (8 bits), `bits [55:48] = b` (8 bits, lane `0..255`), `bits [47:10] = u` (38 bits: `seg_idx = u >> 20` in `0..2^18-1`, `step = u & (2^20 - 1)`), `bits [9:0] = triple_idx` (10 bits, `0..1023`).

Sum of widths: `1 + 61 + 2 + 8 + 8 + 38 + 10 = 128` bits. The 3-way point index `m in {0, 1, 2}` and sign `+-` (`6` combinations) are omitted from the 128-bit tag and disambiguated during rare 176-bit candidate resolution (`<= 3,000,000` insns/candidate, charged in full).

### 4.2 Race-Freedom of `CASP` + `str L0`

Each 32-byte `HH_INLINE[bkt]` slot starts zeroed (`[0, 0, 0, 0]`) by `zero_zva_256` before Group `0`. During group `g`:

1. A generator issues `casp x0, x1, x12, x13, [x27]` with expected `(x0, x1) = (0, 0)` and new `(x12, x13) = (meta0, meta1)` where `meta0 & 1 == 1`.
2. Because `CASP` transitions `(0, 0) -> (meta0, meta1)` atomically at the home PoC and `meta0` is never reset to `0`, **at most one generator ever wins `CASP`** on a given `(home_id, bkt)` slot across the entire run.
3. Only the unique winner executes `str L0, [x27, #16]` (zero concurrent writers to `[x27, #16]`). Furthermore, when the `L+` `CASP` wins (`cbnz x0` not taken), `x0 == 0` implies `(x0, x1) == (0, 0)` (since `meta0` has bit 0 set on all occupied slots), allowing the subsequent `L-` `CASP` to reuse `(x0, x1) = (0, 0)` directly; on `L+` `CASP` loss, the cold stub `L_cp` explicitly reloads `mov x0, xzr; mov x1, xzr` before returning to `L_em`.
4. **No home reads `HH_INLINE` or `R2_OVERFLOW` during generation:** every generator executes `dsb sy` and enters the global group barrier before any home invokes `ovf_scan_p256`. Hence every winning `str L0, [x27, #16]` and every losing overflow `stp` is globally visible before `ovf_scan_p256` executes a single load.

### 4.3 Pathwise `STADD #-32` Bounce-Back Invariant on `R2_OVERFLOW`

On `CASP` loss (`o0 != 0`), the cold stub (`L_cp`/`L_cm` in `bwd_p256.s`) executes:

```asm
ldp x16, x17, [sp, #256]    // x16 = &H_OVF_CUR, x17 = H_OVF_END (= H_OVF_BASE + 32*CAP_H)
movz x19, #32
ldadd x19, x14, [x16]       // atomic fetch-add +32
cmp x14, x17
b.hs L_oc                   // unsigned >= H_OVF_END: out of capacity!
stp x12, x13, [x14, #0]     // store (meta0, meta1)
stp L0, x10, [x14, #16]     // store (L0, bkt)
...
L_oc:
movn x19, #31               // x19 = -32 (0xFFFFFFFFFFFFFFE0)
stadd x19, [x16]            // atomic bounce-back -32!
```

**Pathwise safety proof:** Set `H_OVF_BASE = 0x9000_0000_0001_0000` and `H_OVF_END = H_OVF_BASE + 32 * CAP_H = 0x9002_0000_0001_0000`. The decode bridge and home PoC enforce an in-flight admission bound of at most $2^{56}$ concurrent uncommitted cold `LDADD` transactions targeting any single home endpoint (each generator has at most one outstanding memory transaction under the blocking bridge). Hence at every PoC serialization instant:

$$H_{\text{OVF\_BASE}} \le H_{\text{OVF\_CUR}} \le H_{\text{OVF\_END}} + 32 \cdot 2^{56} = 0\text{x}9022\_0000\_0001\_0000 < 2^{64}.$$

Because $H_{\text{OVF\_CUR}}$ cannot wrap modulo $2^{64}$, the unsigned check `cmp x14, x17; b.hs L_oc` is exact on every execution path: zero bytes are ever written at or above `H_OVF_END`, every rejected allocator immediately reverses its `+32` increment via `stadd #-32`, and after `dsb sy` and the group barrier, $H_{\text{OVF\_CUR}} \le H_{\text{OVF\_END}}$ holds identically. (Verified in `experiment.py` by filling `R2_OVERFLOW` to exact capacity `2` records and running `24` overflow leaves: `H_OVF_CUR` bounces back to exact `H_OVF_END` with zero writes at or above `H_OVF_END`.)

---

## 5. Peak Reserved Memory Inventory

All memory across all endpoints, shared passive banks, and fabric decode-bridge state is accounted in `ledger.py`:

| Component | Per-Unit Size | Count | Total Bytes |
|---|---|---|---|
| Home `HH_INLINE` (`2^44` × 32B) | `512 TiB` | `2^87` homes | `2^136` B |
| Home `HH_OVF` (`2^42` × 8B) | `32 TiB` | `2^87` homes | `2^132` B |
| Home `R2_OVERFLOW` (`CAP_H = 2^44` × 32B) | `512 TiB` | `2^87` homes | `2^136` B |
| Home `ovf_next` (`CAP_H = 2^44` × 16B) | `256 TiB` | `2^87` homes | `2^135` B |
| Home `CAND_BUF` (`2^24` × 32B) + 64 KiB ctrl | `512 MiB + 64 KiB` | `2^87` homes | `~2^116` B |
| **Total Home Tier** | `1,312 TiB + 512 MiB + 64 KiB` | `2^87` | **`223,225,315,787,026,573,391,041,634,175,154,839,879,680` B** |
| Generator `seed_archive` (`2^36` segs × 128B) | `8 TiB` | `2^61` gens | `2^104` B |
| Generator `REQ_BUF` (`REQ_CAP_GRP = 2^46` × 32B) | `2 PiB` | `2^61` gens | `2^112` B |
| Generator `BATCH_BUF` (4 MiB) + `XDESC` + scratch | `~5.1 MiB` | `2^61` gens | `~2^83.3` B |
| **Total Generator Tier** | `2 PiB + 8 TiB + 5.1 MiB` | `2^61` | **`5,212,579,280,378,853,222,552,563,974,406,144` B** |
| Shared Passive Table Banks (`512` pools × `10` × `1,024` × `(2^64 + 2^97)` × 64B) | — | `512` pools | **`53,169,119,837,586,335,112,579,183,785,709,404,160` B** (`2^125.32` B) |
| Fabric decode-bridge latches & switch state | `4 KiB` | `2^61 + 2^87` | **`633,825,309,558,847,666,487,642,030,080` B** (`2^99` B) |
| **Exact Peak Reserved Memory Total** | — | — | **`223,278,490,120,077,265,414,566,283,577,992,165,720,064` B (`<= 2^137.357897 B`)** |

Nonuniform advice: **`0` bytes** (`<= 2^0` bytes); all public `X`-points and passive table banks are constructed cold from the public target profile `P` during the opened run and charged in `row_bank_build`.
