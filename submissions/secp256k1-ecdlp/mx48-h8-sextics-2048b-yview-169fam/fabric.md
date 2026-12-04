# Memory Fabric and Explicit Scalar Services (Direct Lock-Free `G -> H` Flat 64-Bit Analytical Machine)

This document specifies the memory-fabric construction and explicit scalar service
bindings used by this `MX = 48` (`H = 8` sextic/quartic polynomial batch inversion `Q_0..Q_7` + `R_0..R_23`
with lazy `K6_PREP_HI`/`K6_PREP_LO` and `LD64B`-fused `SPLIT3_BODY`, shared-latch `JK48`), 4-strip L2/Schmidt `HH_INLINE` (`HB = 43`), `W_BT = (96, 96, 64)` 14-insn `BLK3F_FUSED` `ST64B` tri-latch + `BT2`-word-4 exact `umulh(d, C0)` `ROWSG`,
`P1_3WIN (96, 96, 64)` (direct `P1_W0` `ST64B` tri-latch + 48 x 64-B single-row `P1_W2` `FAM 120..167`), and global `W = 113` `SQ_TBL` stored-leaf search.
It provides three global read-only squaring apertures (`SQ_T0` at
`[0x7400..., 0x7480...)`, `SQ_T1` at `[0x7600..., 0x7680...)`, and `SQ_T2` at `[0x7800..., 0x7900...)`,
with dedicated 64-bit route latches `latch_sq0`, `latch_sq1`, `latch_sq2` updated atomically via one
`ST64B` at `SQ_T0_BASE`), 96 per-pool 256-GiB `P1_W0/W1` apertures at
`[0x0900_0000_0000_0000, 0x0900_1800_0000_0000)` (`FAM 0..95`), 48 per-pool 64-B single-row `P1_W2` apertures at
`[0x0900_1800_0000_0000, 0x0900_1800_0000_0c00)` (`FAM 120..167`), the relay-free `G -> H`
atomic architecture (`N_REL = 0`, 48-byte local MMIO `H_LATCH` `STP` + 1,352-byte `T_LATCH` `STP`/`ST64B`,
128-bit `CASP` into 4-strip `HH_INLINE` `256 TiB/H`, 64-bit `LDADD #32` into
`H_OVF_CUR`), 169 per-`FAM` table latches `latch[0..168]` (with `ST64B` multi-latch updates at `T_APERTURE` `FAM in {96, 99, 102}`, `BT0_BASE + 0/+64`, `P1_W0(j)` base for `j in 0..47`, and `T_LATCH + 8*fam` for `fam in {104, 112}`), 64-PiB compact `E/G/F/FWD/A2/A3/A4/A5` banks
(`FAM 96..117`, 2,048-B `E/G/F` rows, 1,024-B 32-col `FWD/A2/A3` rows, 256-B 8-col `A4/A5` rows), and global `BT` at `FAM = (118, 119, 168)`
(256-GiB `BT0` at `[0xfc00..., +256 GiB)`, 256-GiB bit-inverted `BT1` at `[0xffff_ffc0..., 2^64)`, and 64-B single-row `BT2` at `[0xfd00..., +64 B)` with word 4 = exact `umulh(d, C0)`; zero private `BT2`).

Every payload transfer, route-register update, atomic memory operation, software dispatch,
command, acknowledgement, and wait is executed by a counted scalar AArch64 instruction.
No memory write waits for software `RET`; bus responses acknowledge only the underlying
memory, atomic, or register transaction.

## 1. Local 64-Bit Flat Address Spaces and 90-Bit Shared Fabric Routing

Each processor accesses a uniform 64-bit flat analytical local address space `[0, 2^64)`
(disclosed as an analytical machine convention in `proof.md` Section 2, with only
explicitly backed regions counted in `PEAK_BYTES <= 2^140.005823 B < 2^142 B`). A CPU
transaction enters one local decode endpoint whose fixed range decode selects either
local RAM/registers or the shared fabric.

A fabric packet carries:
- a 64-bit destination-local address (`ADDR_WIDTH = 64`),
- a fixed port class (plus standard AXI5 `AWATOP[5:0]` atomic opcode on remote-home
  `CASP`/`LDADD` ports), and
- a **90-bit destination tag** `(role[1:0], index[87:0])` with role codes
  `G = 0`, `T = 1` (reserved; table banks sit in disjoint slices of role `B = 3`),
  `H = 2`, `B = 3`, zero-extended for smaller roles (`kernels/generic.s` places
  `role[1:0]` at bits `[25:24]` of the high route word, i.e., `dest_hi = (role << 24) | idx[87:64]`,
  and shifts `lsr x4, x3, #26` for the control bit).

Endpoint populations (`certificate.py`):
- `NODES = 2^58` arithmetic generators `G` (`0 .. 2^58 - 1`), plus 1 control-only `G`
  endpoint numbered `2^58` (carrying a full reserved `G` state allowance and zero chains),
- **`N_REL = 0`** relays (relay tier eliminated),
- **`N_HOME = 2^88`** direct homes `H` (`0 .. 2^88 - 1`, indexed by `(d1[43:0], d2[43:0])`),
- `N_BANK = 2^58` archive banks `B`, and
- `N_T = 87,042,771,890,474,360,992,956,416` (`2^86.1699`) shared table banks (Section 2.3):
  `N_T_BT = 3 * 2^64` global `BT` banks (`2^65` 256-GiB `BT0`/`BT1` + `2^64` 64-B single-row `BT2`),
  `N_T_64P = 2,197,756,618,156,802,048` (`2^60.9307`) 64-PiB compact `E/G/F/FWD/A2/A3/A4/A5` banks,
  `N_T_W0 = 48 * 2^79` (`2^84.5850`) 256-GiB `P1` W0 banks,
  `N_T_W1 = 48 * 2^79` (`2^84.5850`) 256-GiB `P1` W1 banks,
  `N_T_W2 = 48 * 2^79` (`2^84.5850`) 64-B single-row `P1` W2 banks,
  `N_T_SQ0 = 2^64` 32-PiB global `SQ_0` banks,
  `N_T_SQ1 = 2^64` 32-PiB global `SQ_1` banks, and
  `N_T_SQ2 = 2^64` 64-PiB global `SQ_2` banks.

All `B` and `T` endpoints occupy pairwise-disjoint slices of the 88-bit index space under
role code `B = 3` (`< 2^88`, verified by `certificate.py: c_t_bank_field`):
- Archive banks `B`: `[0, 2^58)` via `(owner48 << 10) | bank10`.
- Per-pool compact tables `E, G, F, FWD, A2, A3, A4, A5` (22 sub-families `sf in 0..21`, `FAM 96..117`,
  `pool < 2^15`, `bank < 2^44`): `[2^64, 2 * 2^64)` via `(1 << 64) | (pool << 49) | (sf << 44) | bank`.
- Global `BT` windows 0, 1, and 2 (`FAM in {118, 119, 168}`, pool-independent, `L < 2^64`):
  `BT0` (`FAM 118`) at `(2 << 64) | L`, `BT1` (`FAM 119`) at `(3 << 64) | L`, and `BT2` (`FAM 168`) at `(7 << 64) | L`.
- Global `SQ_0`, `SQ_1`, and `SQ_2` squaring banks (pool-independent, `L < 2^64`):
  `[2^66, 7 * 2^64)` via `(4 << 64) | L` for `SQ_0` (`[2^66, 5 * 2^64)`), `(5 << 64) | L` for `SQ_1` (`[5 * 2^64, 6 * 2^64)`), and `(6 << 64) | L` for `SQ_2` (`[6 * 2^64, 7 * 2^64)`).
- Per-pool `P1` windows 0, 1, and 2 (`144` sub-families: `idx = 1 + fam in 1..96` for `P1_W0`/`P1_W1` `FAM 0..95`, and `idx = 97 + (fam - 120) in 97..144` for `P1_W2` `FAM 120..167`;
  `pool < 2^15`, `L < 2^64`): `[2^79, 145 * 2^79)` via `(idx << 79) | (pool << 64) | L` (`145 * 2^79 < 2^87 < 2^88`).

Unused indices are decode errors. Sideband route tags are fixed endpoint wires/register
outputs, not arbitrary-width scalar CPU ALUs; variable destination identifiers are written
by counted scalar stores to local route registers before sending.

**Switch fabric and state census.** Routing uses a shared fan-in tree of AXI multiplexers
(`axi_mux`) followed by a fan-out tree of AXI demultiplexers (`axi_demux`, PULP AXI commit
`ee000c0eba9e1c2b6ffdab163a2957419d143461`, instantiated with `AtopSupport = 1`,
`MaxTrans = 1`, `MaxWTrans = 1`) arranged as **22 full 16-ary levels plus a 4-port root**
(`4 * 22 + 2 = 90` routing-prefix bits), fronted at each endpoint by an explicitly premised **blocking
single-outstanding in-order CPU-to-decode bridge** (`MaxTrans = 1`, `MaxWTrans = 1`) that
retires each request (including local latch stores and returning atomics) in program order
across both read and write directions before accepting the next transaction, so no `2^ID`
counter array is required at any switch and every remote `LD64B`/`CASP`/`LDADD`/`STP`
deterministically captures the latest preceding route-latch store.

Channel bit budget at each switch: `DATA_WIDTH = 512`, `ADDR_WIDTH = 64`,
`ID_WIDTH <= 94` (4 local initiator bits + 90 routing-prefix bits: 22 x 4 + 2 = 90),
`AWATOP = 6`, `USER_WIDTH <= 200` (two 90-bit tags + two 4-bit PE IDs + 8-bit class = 196
bits). Every buffered channel fits inside 1,024 bits. With 16 ports, 5 channels, 2 slots,
16 one-entry selection FIFOs of 128 bits, and 4,096 bits of arbitration/ATOP tracking state,
per-switch state is at most `22 KiB < 64 KiB`. For `E = ALLN + N_BANK + N_T + 1 = 2^88 + 2*2^58 + N_T + 1 ≈ 1.2813 * 2^88`
physical endpoints, a full padded 90-bit tree (22 16-ary levels + 4-port root) has
`2*(1 + 4*(16^22 - 1)/15) ≈ 0.5333 * 2^88 < 4*E` internal switches (`> 9.6x` headroom);
reserving 4 switches of `64 KiB` plus `1 MiB` of bridge/control state per endpoint is
strictly conservative and totals `FABRIC_BYTES <= 2^108.6795 B`, included inside
`PEAK_BYTES <= 2^140.005823 B < 2^142 B`.

## 2. Endpoint Decode, Direct Lock-Free `G -> H` Atomics, and Table Aperture

### 2.1 Direct Lock-Free `G -> H` Leaf Delivery (`CASP` + 48-Byte `H_LATCH` `STP` + `LDADD`)

Eliminating the relay tier removes `H1`, `H2U`, `LC1`, `LC2`, `RC2`, `E2P`, `DPW_RCB`, and
every `K1`/`K2B` block-flush handshake (`FLUSH`, `FLUSH2`, `h2s`, `dlvh`, `fin1`, `fin`).
Instead, each generator `G` has local MMIO latch blocks and remote decode apertures mapped
into its flat 64-bit space (`certificate.py: SERVICE_ALIASES`, checked disjoint from all
backed `G` RAM):

| `G` aperture | Address interval (half-open) | Width | Semantics |
|---|---|---|---|
| `K6_AP_A` | `[0x0100_0000_0000_0000, 0x0800_0000_0000_0000)` | 448 PiB | 7 contiguous 64-PiB sub-apertures for `A2` (`FAM 106..108`), `A3` (`FAM 109..111`), and `A5` W0 (`FAM 115`) |
| `P1_W01_APERTURE` | `[0x0900_0000_0000_0000, 0x0900_1800_0000_0000)` | 24 TiB | 96 contiguous 256-GiB sub-apertures for `P1_W0`/`P1_W1` (`FAM 0..95`: `fam = 2*j + k`; `ST64B` at `P1_W0(j)` base atomically sets `(latch[120+j], latch[2*j], latch[2*j+1]) = (w0, w1, w3)`) |
| `K6_AP_B` | `[0x0a00_0000_0000_0000, 0x0c00_0000_0000_0000)` | 128 PiB | 2 contiguous 64-PiB sub-apertures for `A5` W1/W2 (`FAM 116..117`) |
| `H_LATCH` | `[0x0c00_0000_0000_0000, 0x0c00_0000_0000_0030)` | 48 B | Six 8-B MMIO register aliases: `+0`/`+16` set `h_d1 = w >> 20`; `+8`/`+40` set `h_d2 = w >> 20`; `+24` sets `h_d2 = (~w) >> 20`; `+32` sets `h_d1 = (~w) >> 20` |
| `T_LATCH` | `[0x0c00_0000_0000_0040, 0x0c00_0000_0000_0588)` | 1,352 B | 169 8-B MMIO direct-write aliases to `latch[0..168]`: `T_LATCH + 8*fam` sets `latch[fam] = w` (`STP` fuses adjacent pairs; 64-B-aligned `ST64B` at `T_LATCH + 8*fam` writes 8 contiguous latches `latch[fam..fam+7]`, used for `fam in {104, 112}` in `FWD48_ONE`/`K6_PREP_HI`) |
| `K6_AP_C` | `[0x0d00_0000_0000_0000, 0x1000_0000_0000_0000)` | 192 PiB | 3 contiguous 64-PiB sub-apertures for `A4` (`FAM 112..114`) |
| `H_HH_APERTURE` | `[0x7000_0000_0000_0000, 0x7001_0000_0000_0000)` | 256 TiB | Forwards `CASP` / `STP` at offset `off` to home `(h_d1, h_d2)` at `HH_INLINE + off` |
| `H_OVF_CUR_APERTURE` | `[0x7200_0000_0000_0000, 0x7200_0000_0000_1000)` | 4 KiB | Forwards `LDADD #32` / `STADD #-32` to home `(h_d1, h_d2)` at `H_OVF_CUR` (`0x7200_0000_0000_0000`) |
| `H_OVF_BUF_APERTURE` | `[0x7ff8_0000_0000_0000, 0x8000_0000_0000_0000)` | 2 PiB | Forwards `STP` at offset `off` to home `(h_d1, h_d2)` at `R2_OVERFLOW + off` |
| `SQ_T0_APERTURE` | `[0x7400_0000_0000_0000, 0x7480_0000_0000_0000)` | 32 PiB | Global `SQ_0` read-only squaring aperture (`ST64B` at `SQ_T0_BASE` atomically sets `(latch_sq0, latch_sq1, latch_sq2) = (w0, w2, w4)`; 64-B-aligned `STR` sets `latch_sq0`; `LD64B` reads `SQ_0` + word 4 `SQ_T1_BASE`) |
| `SQ_T1_APERTURE` | `[0x7600_0000_0000_0000, 0x7680_0000_0000_0000)` | 32 PiB | Global `SQ_1` read-only squaring aperture (`LD64B` reads `SQ_1`) |
| `SQ_T2_APERTURE` | `[0x7800_0000_0000_0000, 0x7900_0000_0000_0000)` | 64 PiB | Global `SQ_2` read-only squaring aperture (`LD64B` reads `SQ_2` + word 4 `#0x10000000`) |
| `T_APERTURE` | `[0xf000_0000_0000_0000, 0x1_0000_0000_0000_0000)` | 1 EiB | `E/G/F/FWD` (10 x 64 PiB at `0xf000..0xf900`, `FAM 96..105`; `ST64B` at `FAM in {96, 99, 102}` updates multi-latches) + global `BT0` (256 GiB at `[0xfc00..., +256 GiB)`, `FAM 118`; `ST64B` at `+0` / `+64` tri-latches `(118, 119, 168)` from `(w1, w2, w7)` / `(w0, w5, w6)`), global `BT2` (64 B at `[0xfd00..., +64 B)`, `FAM 168`), and global `BT1` (256 GiB at `[0xffff_ffc0..., 2^64)`, `FAM 119`) |
| `P1_W2_AP_0..47` | `[0x0900_1800_0000_0000, 0x0900_1800_0000_0c00)` | 48 x 64 B | 48 contiguous 64-B single-row `P1_W2` apertures (`FAM 120..167`: `fam = 120 + j`, latched by direct `P1_W0(j)` `ST64B` tri-latch) |

**Per-initiator latch registers (explicit analytical machine premise).** `G`'s decode endpoint
holds one private 88-bit home route latch `(h_d1[43:0], h_d2[43:0])` (11 bytes, counted in
`FABRIC_BYTES`), exposed via six 8-byte MMIO write aliases inside `H_LATCH` (`48 bytes` at
`0x0c00_0000_0000_0000`). Under the blocking in-order bridge premise above, each `STP`
(`stp \a,\c,[x20]` in `LJ0C`, `stp \d,x0,[x20,#16]` in `SLH`, `stp x0,\b,[x20,#32]` in `SLV`,
`stp x15,x14,[x20]` in `xemit_ovf`) updates both `h_d1` and `h_d2` locally with zero fabric
traffic before the next instruction issues — working identically even when `STP` retires as
two sequential 64-bit local stores (no 128-bit single-copy atomicity premise is needed) — and
every subsequent remote `CASP`/`LDADD`/`STADD`/`STP` captures its route on issue and completes
at the destination home's PoC before `dsb sy` and the group-end `BARRIER`. Slots `+24`
(`H_D2_INV`) and `+32` (`H_D1_INV`) apply bitwise NOT to the stored 64-bit word before
extracting bits `[63:20]`, matching `SLH`/`SLV` where the third coordinate is held inverted
(`~L_hat`), eliminating `and`/`bic` and freeing `x1` and `x21` in `keys` to hoist `H_OVF_CUR`
and the 32-byte slot increment `#32`.

**AXI5 remote atomic semantics (`AtopSupport = 1`).** Each home `H` backs:
- `HH_INLINE`: `[0x7000_0000_0000_0000, 0x7001_0000_0000_0000)` (`2^43` 32-byte slots = `256 TiB`,
  indexed by `~p[61:19]`, i.e., `bic \s, x4, \p, lsr #14` with `x4 = 0x7000_ffff_ffff_ffe0`).
  Each 32-byte slot stores `[+0..15] = (w2, w3)` (16-byte aligned) and `[+16..31] = (q, p)`.
- `H_OVF_CUR`: `[0x7200_0000_0000_0000, 0x7200_0000_0000_1000)` (single 64-bit cursor
  initialized to `0x7ff8_0000_0000_0000`).
- `R2_OVERFLOW`: `[0x7ff8_0000_0000_0000, 0x8000_0000_0000_0000)` (`CAP_H = 2^46` 32-byte
  slots = `2 PiB`, end `0x8000_0000_0000_0000`).

On the hot leaf-emission path (`kernels/leaf.s: EM_NL`, 5 instructions/leaf):
1. `G` executes a single `STP` into `H_LATCH` (`[x20]`, `[x20,#16]`, or `[x20,#32]`) to set
   `(h_d1, h_d2)` (1 instruction).
2. `G` computes `s = 0x7000_ffff_ffff_ffe0 & ~(p >> 14)` (`bic`, 1 instruction) and issues
   `casp x18, x19, x2, x3, [\s]` (`FEAT_LSE` 128-bit atomic compare-and-swap, with
   `x18 = x19 = 0` and **bit 0** of `x2` forced to `1` by `keys` prologue `orr x2, x2, #1`
   — bit 0 is unused in j-free ordinary records, so `(x2, x3) != (0, 0)` even at `g = 0, k = 1`,
   while **bit 63 = bit 35 of `k - 1` is 100% preserved** so `k = 1` and `k = 2^35 + 1`
   stay distinct!). The bridge translates `CASP` to an AXI5 `AtomicCompare`
   (`AWATOP = 6'b110001`, 16-byte compare + 16-byte swap payload on `W`, 16-byte old value
   returned on `R`) routed via tag `(role=H=2, idx=(h_d1<<44)|h_d2)` to `H`'s local SRAM
   controller, which executes the compare-and-swap atomically at `H`'s Point of Coherence
   (PoC) and returns the previous `(o0, o1)` into `(x18, x19)`.
3. `cbnz x18, hh_cold` (1 instruction):
   - **Empty bucket (`o0 == 0`, CASP winner, `> 99.9%` of leaves):** `o1` is also `0`
     (since every ordinary writer sets bit 0 of `x2` to `1`, so `o0 != 0` iff the slot was
     claimed). `G` executes `stp \q, \p, [\s, #16]` (1 instruction) to store `(q, p)` into
     the exclusively owned upper 16 bytes of the slot.
   - **Occupied bucket (`o0 != 0`, CASP loser, cold path `hh_cold`, `+5` instructions normal = `H_HIT_DELTA`, `+6` saturated):**
     using hoisted `x1 = 0x7200_0000_0000_0000` (`H_OVF_CUR`) and `x21 = #32` (32-byte slot
     stride), `G` executes `ldadd x21, x18, [x1]` (AXI5 `AtomicLoad`, `AWATOP = 6'b100000`,
     `ADD`), atomically returning the previous cursor in `x18` and advancing `H_OVF_CUR` by 32
     at `H`'s PoC. `G` tests bit 63 in 1 instruction via `tbnz x18, #63, hdrop`:
     if bit 63 is `0` (`x18 < E = 0x8000_0000_0000_0000`), `G` writes `stp x2, x3, [x18]` and
     `stp \q, \p, [x18, #16]` into its exclusively allocated 32-byte slot in `R2_OVERFLOW`;
     if bit 63 is `1` (saturated, `x18 >= E`), `G` writes **nothing** to `R2_OVERFLOW` and
     executes `movn x0, #31; stadd x0, [x1]` (AXI5 `AtomicStore`, adding `-32 mod 2^64` back to
     `H_OVF_CUR`) before branching to `hdone`. Both paths reload `(x18, x19) = (0, 0)` via
     `ldp x18, x19, [sp, #48]` (`WORDS` writes `(0, 0)` at `[+2032..+2047]` of every delivered `Y` frame, and
     one-time boot zeroing `yboot_yzero` zeroes `[+2032..+2047]` across all `2^26` 2,048-B slots of owner Buffer A / member `YVIEW`
     so `[sp, #48..63] == (0, 0)` even on slot `count` after the final `KEL` `add sp, sp, #2048`, since `yreceive_owner`
     caps at `count <= 2^26 - 1`) before branching back (`b hd`) to the leaf loop (`6` insns normal vs
     `1` `stp` -> `H_HIT_DELTA = 5`; `7` insns saturated vs `1` `stp` -> `+6`, i.e. `+1` above
     `H_HIT_DELTA` charged in `W_DET_MAX`). Phase 0 `xemit_ovf` uses the same 48-byte `H_LATCH`
     `STP` and `movn x0, #31; stadd x0, [x19]` rollback against `x4 = E = 0x8000_0000_0000_0000`
     via `cbhs x18, x4, 3f` (equivalent to testing bit 63).

**Exact pathwise mod-`2^64` saturation-safety proof for `H_OVF_CUR`:** Let
`c_0 = 0x7ff8_0000_0000_0000`, `E = 0x8000_0000_0000_0000 = 2^63` (`c_0 + 32*CAP_H = E`,
`CAP_H = 2^46`), and track the serialized PoC history of `LDADD #32` and `STADD #-32` operations
on a fixed home's `H_OVF_CUR` between `yhome_reset` (`H_OVF_CUR = c_0`) and the post-group
barrier (before `ovf_scan` or `ovf_scan_p0`). Only the `NODES = 2^58` single-threaded generator
nodes issue `LDADD #32` / `STADD #-32` on `H_OVF_CUR` (the coordinator node never runs `keys` or
`xemit_ovf`). Let `v` (`0 <= v <= CAP_H`) be the number of committed valid allocations (returning
`x18 in [c_0, E - 32]`, bit 63 = `0`), and let `m` (`0 <= m <= NODES = 2^58`) be the number of
generators currently between an overshooting `LDADD #32` (returning `x18 in [E, 2^64 - 32]`, bit
63 = `1`) and its mandatory matching `STADD #-32`. By induction over the serialized PoC order,
after every atomic operation: (i) `H_OVF_CUR == c_0 + 32*(v + m) (mod 2^64)`, (ii) `0 <= v <= CAP_H`
and `0 <= m <= NODES = 2^58`, and (iii) `m > 0 => v = CAP_H`. Base case (`yhome_reset`): `v = 0`,
`m = 0`, `H_OVF_CUR = c_0`. Inductive step on `LDADD #32` by generator `u`: because `u` is
single-threaded and executes its `STADD #-32` rollback before issuing any subsequent `LDADD #32`,
`u` is not currently counted in `m`, so immediately before `u`'s `LDADD #32` we have
`0 <= m <= NODES - 1 = 2^58 - 1`. If `v < CAP_H`, then `m = 0` by (iii), so `u` receives
`x18 = c_0 + 32*v in [c_0, E - 32]` (bit 63 = `0`), writes strictly inside `[c_0, E)`, and
advances `v -> v + 1 <= CAP_H` with `m = 0`. If `v = CAP_H`, then `0 <= m <= 2^58 - 1`, so
`c_0 + 32*(v + m) = E + 32*m` satisfies `2^63 <= E + 32*m <= 2^63 + 32*(2^58 - 1) = 2^64 - 32 = 0xffff_ffff_ffff_ffe0 < 2^64`;
hence `x18 = E + 32*m` unconditionally has bit 63 = `1` (`x18 >= E`), `u` takes `tbnz x18, #63, hdrop`
(or `cbhs x18, x4, 3f` in `xemit_ovf`), writes nothing to `R2_OVERFLOW`, and increments
`m -> m + 1 <= 2^58` with `H_OVF_CUR == E + 32*(m + 1) (mod 2^64)` (even if all `2^58` generators
simultaneously overshoot so `H_OVF_CUR == 0 (mod 2^64)`, no generator remains outside the rollback
state to issue an `LDADD #32` until a `STADD #-32` first decrements `m` back to `<= 2^58 - 1` and
restores `H_OVF_CUR = 2^64 - 32`). Inductive step on `STADD #-32`: the caller is counted in `m`, so
`m >= 1` and `v = CAP_H`, and adding `-32 mod 2^64` in `Z / 2^64 Z` decrements `m -> m - 1 >= 0`
while preserving `H_OVF_CUR == E + 32*m (mod 2^64)`. Consequently, no generator ever writes at or
above `E`, every overshooting `LDADD #32` observes bit 63 = `1`, and after the group barrier
(`m = 0`), `H_OVF_CUR = c_0 + 32*v in [c_0, E]` identically.

**Memory-ordering and publication proof (Normal Non-Cacheable PoC + `DSB SY` + Group Barrier):**
1. *Attribute & PoC serialization:* `HH_INLINE`, `H_OVF_CUR`, and `R2_OVERFLOW` are mapped
   **Normal Non-Cacheable, Outer Shareable** at `H`'s single SRAM controller (PoC).
   Every `AtomicCompare` (`CASP`) on `[s+0..15]` and every `AtomicLoad`/`AtomicStore`
   (`LDADD #32` / `STADD #-32`) on `H_OVF_CUR` is serialized atomically by `H`'s controller;
   non-atomic `STP` writes reach `H`'s PoC without caching at `G`.
2. *No inter-generator read/write race during a group:* Each `HH_INLINE` slot `[s+0..15]`
   transitions from `(0, 0)` to a nonzero `(w2, w3)` at most **once** per run (unique CASP
   winner); `[s+16..31]` is written **only** by that unique CASP winner and is **never read
   by any `G`** during the group (a CASP loser inspects only `x18` from the atomic return
   and branches directly to `H_OVF_CUR` without reading `[s+16..31]`). Likewise, each
   32-byte slot `[slot+0..31]` of `R2_OVERFLOW` below `H_OVF_BUF_END` is returned by
   `LDADD #32` to at most one `G`, written only by that `G`, and never read by any `G`.
3. *Group-end publication:* Every `G` executes `dsb sy` at the end of `keys` (`leaf.s`)
   and `xemit_ovf` (`route.s`), guaranteeing that every preceding `CASP`, `LDADD`, `STADD`,
   and non-atomic `STP` to `HH_INLINE` and `R2_OVERFLOW` has completed at `H`'s PoC before
   `G` signals the explicit 7-level group-end reduction-tree barrier (`BARRIER`). Only
   **after** that barrier completes does home `H` read `H_OVF_CUR`, `HH_INLINE`, and
   `R2_OVERFLOW` in `ovf_scan` (or `ovf_scan_p0` in Phase 0). Therefore `ovf_scan` observes
   a complete, race-free snapshot of every winning inline `(w2, w3, q, p)` and every overflow
   record with zero per-leaf fences. (`experiment.py` tests sequential `G1 -> G2` `CASP`
   winner/loser + `ovf_scan` resolution, missing-payload corruption detection, `H_OVF_CUR`
   saturation + `STADD #-32` bounce-back on both `leaf.s` and `xemit_ovf`, and `g == 0` bit-0
   tag round-trips preserving both `k == 1` and `k == 2^35 + 1`; multi-initiator AXI
   concurrency rests on this Normal Non-Cacheable PoC + barrier contract.)

**Direct `H <-> G` request/reply (`reqh`/`reqh0`/`dlvq`/`sendh_from_req`/`sendh`) and pure-AArch64 `INBOX_LOCK` + `LDAXR` wakeups.**
Because `N_REL = 0`, home `H` issues Phase-0 and Phase-4 reconstruction requests directly to
generator `G`: `reqh` (`kernels/route.s`) reads the uniform 32-byte record `[rec+0] = (w2, w3)`,
packs `[1, H_lo, H_hi, w2, w3, reply_va]` verbatim via `REQPUT_P4` (advancing `reply_va` by
`12,288 = 48 * 256` bytes per `MX = 48` request and preserving the raw tagged `w2`, including bit 0
and bit 63 = bit 35 of `k - 1`, which `G`'s request server masks with `~1` on decode; `REQPUT_P0`
likewise packs raw `(w2, w3)` with bit 63 masked on decode and advances `reply_va` by `1,536` bytes),
and extracts the 58-bit `G_id` directly via `ubfx` (ordinary: `1024*c + m`; mining: `w2[57:0]`).
On `G`, `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into the 64-byte `REQ_64B` slot, and
`sendh_from_req` (falling through into `sendh`) loads `H_lo, H_hi, reply_va` directly from that
queued `REQ_64B` slot `[x10]` in AArch64 assembly to send the 384 reply messages (`12,288` B,
ordinary `MX = 48`) or 1 canonical `A(X)` message (mining) back to `H` using the 90-bit role-`H`
tag `(H_lo, (2 << 24) | H_hi)`.

**Pure-AArch64 whole-message `INBOX_LOCK`, `LDAXR`+`WFE` monitored waits, and contention-free serialized generic waves (`generic.s`).**
Every endpoint exposes an atomic lock word `INBOX_LOCK` at `CTRL_PE15 + 56` (reached by
senders at `REMOTE + 264`, zeroed alongside `READY` in `generic_control_init`). All three
`wfe` wait loops arm an ARMv8 exclusive monitor via `ldaxr` so peer writes to the monitored
granule are architecturally guaranteed to set the waiting PE's Event Register and wake `wfe`:
- In `generic_send`, the sender acquires `INBOX_LOCK` via `swp x3, x4, [x5]` (`x3 = 1`; on
  contention `x4 != 0`, `ldaxr x4, [x5]; cbz x4, generic_send_lock; wfe; b generic_send_lock`
  arms the monitor on `INBOX_LOCK` before sleeping, followed by `dsb sy` on acquisition),
  writes the 10-word inbox, publishes `READY = 1` (`str x3, [x2, #256]; dsb sy`, clearing
  PE15's `READY` monitor), and waits on its own `ACK` granule via `add x4, x1, #16; ldaxr x3, [x4]; cbnz; wfe`.
- In `generic_receive`, PE15 waits on `READY` via `add x14, x15, #48; ldaxr x16, [x14]; cbnz; wfe`,
  clears `READY = 0` (`str xzr, [x15, #48]; dsb sy`), snapshots the sender identity onto the
  stack, executes the command handler (`blr x16; dsb sy`), releases `INBOX_LOCK` via
  `stlr xzr, [x1]; dsb sy` (clearing any contended sender's `INBOX_LOCK` monitor), and writes
  `ACK = 1` (`str x1, [x0]; dsb sy`, clearing the sender's `ACK` monitor).
This provides complete pure-AArch64 mutual exclusion and guaranteed monitored wakeups even under
arbitrary concurrent senders (verified by `encoding_checks.py`'s interleaved 2-sender race +
receiver-sleeps-first monitor-granule test). Moreover, to avoid any uncharged `INBOX_LOCK`
retries in both `E_RUN` and `W_DET_MAX`, every many-to-one generic wave (`reqh` across `N_HOME`
homes and `sendh` across `NODES` generators in each group, plus Phase-0 `reqh0`, `ptick`,
`sendh`, and the `N_POOLS` collector report-request waves) is scheduled by explicit serialized
`GO`/`DONE` control tokens (`2 * ALLN * MSG` added to `EXCH_ROW`;
`GENERIC_WAVE_MINE = 4 * N_HOME * MSG + 2 * NODES * MSG + 2 * N_POOLS * MSG` added to `ROUTE_MINE`),
eliminating cross-sender wave contention on every many-to-one generic wave (with any local
self-directed `GO`/reply overlap on a collector-as-origin `G` covered by the separate control
allowance in `callbacks.md`).

### 2.2 Owner-Shared `Y` Transport, `640`-B `EB` (`48` entries/`Y`), and Generic Scalar Service (`MSG = 256`)

The `Y` staging and archive layer keeps `N_CLUST = 2^48` (33 slice bits, 15 low cluster
bits), `G_GROUPS = 45,000` (`m_g = floor(Q1GD * (g/45000)^(56/32))`, `Q1GD = 3,968,000,000,000`,
giving `LO_RUN >= 0.999983234373`), and `1,024` archive banks
per owner (`bank = r >> 26`, `slot = r & (2^26 - 1)`, max 3 active banks). Each archive bank `B`
backs `8 EiB` of `2,048-B` `Y` records (`B_DATA = [0, 2^63)`) plus its four metadata/control regions (`B_META`, `B_INBOX`, `B_CTRL`, `B_CODE_GENERIC` at `2^63 + ...`,
`9,223,372,039,055,736,832 B/bank`).

Updates for `MX = 48`, `K = 6` (`H = 8`) batching, the 90-bit fabric, and direct-home `keys`:
- **90-bit role-`B` command routes (`ystage.s`):** specialized archive commands set
  `role B = 3` at bit 24 of `dest_hi` (`orr x2, ..., #0x3000000`, matching `generic.s`'s
  `lsr x4, x3, #26`).
- **`640`-byte `EB` entries (`pointer_init.s`, `ytransport.s`, `leaf.s`):** each `EB` entry
  occupies `640` bytes (`10 * 64` B; `48 * 640 = 30,720 = 480 * 64` B per `Y`; `CH * 48 * 640 = 120.00 GiB < 128 GiB`
  inside `EB [42 TiB, 42 TiB + 128 GiB)`), with internal pointers seeded by
  `pointer_init.s:card44_init` (`card44_init_n`, starting at `0x2a02_0000_0000 = EBE - 30720*CH`,
  with the identical `bit 37` termination condition, writing 16 triples per `Y` and `K = 6` `FWD48_ONE`
  jump pointers). Bytes `+512..543` hold `G_-` and bytes
  `+544..575` hold a static copy of `KFC` (`t128(x_X), t128(beta*x_X)`), allowing `KPH` to
  read both in a single `ld64b`; 48-incidence `keys` borrows `sp = Y_VIEW+1984` (fusing `KEL` into 3-insn `ld64b x12, [sp]`), with nominal `2/3`-marginal CFG mean `9415/72 = 130.7639`/inc and upper bound `9415/72 + 6*JPATH*(2*D_WJ + 1/(r - 1))`/inc (`KEY_INC = 6053/48`, `PJ_BASE = 671/864`, pathwise count proved over all `4^288` paths by bottom-up DAG induction in `bank_checks.py`), and pairs with `4x`-unrolled `fwd` (`FWD_INC = 5605/192 = 29.1927`
  via `K = 6` `FWD48_ONE`) and `2x`-unrolled `bwd` (expected `BWD_INC = 660.5885` (`BWD_INC_MAX = 63607/96`) via `W_BT = (96, 96, 64)` 14-insn `BLK3F_FUSED` `ST64B` tri-latch, `640`-B `EB` `BWDLM` `ld64b` fusion, aligned `SPLIT3_BODY`, `JK48` `KEB`/`E-F-G` tour, and `K = 6` prep compaction, `SQ_TBL`+`P1_3WIN` `ld64b` fusion, lazy `K6_PREP_HI`/`K6_PREP_LO` (unchecked `R_PAIR` `madd` + `LD64B` `SPLIT3_BODY` `FDX_U` + direct-offset `C1BSPLIT_BDAY`), 44-insn `SQ_TBL`, `JK48` `ST64B` multi-latch, branch-on-carry
  `P1_3WIN` (`Y <-> -Y`, direct `P1_W0` `ST64B` tri-latch), branch-on-borrow `FS` (`A(X) < 2^250`), shared-latch `JK48`, and `BT2` word-4 exact `umulh(d, C0)` checked `ROWSG`).
- **Generic bases:** `G` at `34 TiB + 0x7800000`, `H` at `2^55 - 32 MiB`, `B` at
  `2^63 + 2^34`, and `T` at `192 TiB + 20 MiB`. Generic messages remain charged at
  `MSG = 256` instructions each; callbacks keep `GEN_MUL = 912,688`, 48
  `RESOLVE_RESERVE = 2^21` per resolve (`48` `X_j` per candidate), and 48 `REQ_RESERVE = 4,096` per request.
- **Single-pool direct-home Phase 0 (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`):**
  In Phase 0, `G` executes `A(X) < 2^250`-filtered 171-bit contiguous `xemit_ovf` (`XEMIT_SKIP = 7` insns/pt
  on skipped points `A[255:250] != 0`, plus `+10` hot / `+11` saturated = `XEMIT_EMIT_EXTRA = 11` insns on
  surviving points, plus `NBATCH_MINE * 16` fixed call/prologue overhead, with `NBATCH_MINE = 475,912,000 * 256`), latching
  `(d1, d2) = (A[122:79], A[166:123])` via 48-byte `H_LATCH` `STP` (`0x0c00...`) and appending
  `[w2, w3, q = A[249:212] << 26, p = A[211:167] << 19]` directly to `R2_OVERFLOW` via `LDADD #32` at `H_OVF_CUR` —
  **never touching `HH_INLINE`**. After the Phase-0 barrier, `H` runs `ovf_scan_p0` using
  `HH_OVF` only (`HB_OVF = 41`, `16 TiB/H`, indexed by `~p[61:21]`), resolves candidates via
  `reqh0`/`pfilt`/`ptick` (preserving full 88-bit home IDs in `ptick -> dlvq` to the single global collector `psel_global`,
  `TKT_CAP = 2^24`, `K_NEED_MINE = 24 * 2^15 = 786,432`), runs
  `hh_ovf_clr` to zero only the `<= S_MINE_TOT` touched `HH_OVF` buckets, and runs
  `yhome_reset` to reset `H_OVF_CUR`, `ovf_frontier`, `cand_cur`, and `nx_cur`. Thus
  `ZERO_INIT` (`256 TiB` `HH_INLINE` + `16 TiB` `HH_OVF` = `272 TiB/H`) runs **only once**
  at startup!

### 2.3 Table Banks (Role `T`), 169 Per-`FAM` Route Latches, Direct `BT0`/`P1_W0` `ST64B` Tri-Latches, and Global `SQ_T0`/`SQ_T1`/`SQ_T2`

**Banks.** Table families are partitioned cleanly across 169 latched `FAM` IDs `0..168` plus 3 global squaring families (`certificate.py: T_SPEC`, `T_FAMIDS`, `FAM_BASE_64P`):
- `P1` W0 & W1 (`FAM 0..95`, `fam = 2*j + k` for `j in 0..47, k in {0, 1}`): 96 contiguous 256-GiB
  sub-apertures inside `P1_W01_APERTURE` `[0x0900_0000_0000_0000, 0x0900_1800_0000_0000)`.
- `P1` W2 (`FAM 120..167`, `fam = 120 + j` for `j in 0..47`): 48 contiguous 64-B single-row
  sub-apertures `P1_W2_AP_0..47` at `[0x0900_1800_0000_0000, 0x0900_1800_0000_0c00)` (`0` row bits; full 64-bit `a` is the bank ID).
- Compact `E`, `G`, `F`, `FWD` (`FAM 96..105`: `E = 96..98`, `G = 99..101`, `F = 102..103`, `FWD = 104..105`):
  10 contiguous 64-PiB sub-apertures at `[0xf000_0000_0000_0000, 0xfa00_0000_0000_0000)`.
- Compact `K = 6` `A2`, `A3`, `A4`, `A5` (`FAM 106..117`: `A2 = 106..108` at `0x0100..0x0400`, `A3 = 109..111` at `0x0400..0x0700`,
  `A4 = 112..114` at `0x0d00..0x1000`, `A5 = 115` at `0x0700..0x0800` and `116..117` at `0x0a00..0x0c00`):
  12 disjoint 64-PiB sub-apertures (`K6_AP_A/B/C`).
- Global `BT0`, `BT1`, & `BT2` (`FAM 118, 119, 168`): `BT0` 256-GiB sub-aperture at `[0xfc00_0000_0000_0000, 0xfc00_0040_0000_0000)`,
  `BT2` 64-B single-row sub-aperture at `[0xfd00_0000_0000_0000, 0xfd00_0000_0000_0040)`, and bit-inverted `BT1` 256-GiB sub-aperture at `[0xffff_ffc0_0000_0000, 0x1_0000_0000_0000_0000)`.
- Three global read-only squaring families: `SQ_0` at `[0x7400_0000_0000_0000, 0x7480_0000_0000_0000)`,
  `SQ_1` at `[0x7600_0000_0000_0000, 0x7680_0000_0000_0000)`, and `SQ_2` at `[0x7800_0000_0000_0000, 0x7900_0000_0000_0000)`.

Every bank also backs `16 MiB` `T_CTRL_CODE` (`[0x10000, 0x1010000)`) and `2 MiB` `T_GENERIC`
(`192 TiB + 20 MiB`). There are eight bank classes (`certificate.py: T_SPEC`):
- **Global 256-GiB `BT0`/`BT1` (`2^65` banks, `FAM 118..119`) and 64-B single-row `BT2` (`2^64` banks, `FAM 168`; `N_T_BT = 3 * 2^64`):**
  `BT0`/`BT1` have `B_size = 2^38 B` (`R = 32` rows x 64 B; `T_BYTES = 2^38 + 21 MiB = 274,899,927,040 B`), holding `BT0` (`FAM = 118`, bank `a`, row `q[31:0]`, word 4 = `BT1_MASKED = 0xffff_ffff_ffff_ffc0`) and bit-inverted `BT1` (`FAM = 119`, bank `c`, physical row `~q[63:32]`, word 4 = `BT2_BASE = 0xfd00_0000_0000_0000`); `BT2` (`FAM = 168`, `R = 0`, `B_size = 64 B`, `T_W2_BYTES = 22,020,160 B`, bank `d`, word 4 = exact `umulh(d, C0)`). All three are built by unified `tbldf_bt1` (`str x3, [x0, #32]` at `10 + 40*n` insns).
- **Compact 64-PiB `E`/`G`/`F`/`FWD`/`A2`/`A3`/`A4`/`A5` banks (`N_T_64P = 2,197,756,618,156,802,048`, `FAM 96..117`):**
  `B_size = 2^56 B`, `T_64P_BYTES = 2^56 + 21 MiB = 72,057,594,059,948,032 B`. Hold per-pool
  `E`/`G`/`F` (`R = 45`, **2,048-B rows** covering all 48 `X_j` in `JK48` traversal order: descending triples `15..0` for `E`, `PERM_F` even-UP/odd-DOWN for `F`, ascending `0..15` for `G`, built by eight `tbldk` calls with stride `#2048`), per-pool `FWD`/`A2`/`A3` (`R = 46`,
  **1,024-B 32-col rows**, built by `tbld(x4=32)` at `92 + 640*n` insns), and per-pool `A4`/`A5` (`R = 48`,
  **256-B 8-col rows**, built by `tbld(x4=8)` at `26 + 160*n` insns).
- **256-GiB `P1` W0 & W1 banks (`N_T_W0 = N_T_W1 = 48 * 2^79 ≈ 2^84.5850` each, `FAM 0..95`):**
  `B_size = 2^38 B` (`R = 32` 1D rows x 64 B: W0 `c[31:0]`, W1 bit-inverted `~c[63:32]`),
  `T_W0_BYTES = T_W1_BYTES = 2^38 + 21 MiB = 274,899,927,040 B`, built by 16x-unrolled signed-stride `tbld_p1` (`<= 24 + (7247/512)*n` + `E_P1_CARRY`).
- **64-B single-row `P1` W2 banks (`N_T_W2 = 48 * 2^79 ≈ 2^84.5850`, `FAM 120..167` at `P1_W2_AP_0..47`):**
  `B_size = 64 B` (`1` single 64-B row per `(pool, X_j, d_2)` bank, `0` row bits),
  `T_W2_BYTES = 64 + 21 MiB = 22,020,160 B`, built by `tbld(x4=2, nrows=1)` (`26 + 40` insns/bank).
- **Global 32-PiB `SQ_0` banks (`N_T_SQ0 = 2^64`, aperture `[0x7400..., 0x7480...)`):**
  `B_size = 2^55 B` (`2^49` 64-B rows `(T_0[a], SQ_T1_BASE, 0, 0, 0)` with word 4 = `0x7600_0000_0000_0000`), `T_SQ0_BYTES = 36,028,797,040,984,064 B`,
  built by unified deterministic branch-on-carry 8x-unrolled 2nd-order finite-difference `tbld_sq` (`<= 36 + (57/4)*n` insns, `x4 = SQ_T1_BASE`).
- **Global 32-PiB `SQ_1` banks (`N_T_SQ1 = 2^64`, aperture `[0x7600..., 0x7680...)`):**
  `B_size = 2^55 B` (`2^49` 64-B rows `(T_1[b], 0, 0, 0, 0)`), `T_SQ1_BYTES = 36,028,797,040,984,064 B`,
  built by unified `tbld_sq` (`<= 36 + (57/4)*n` insns, `x4 = 0`).
- **Global 64-PiB `SQ_2` banks (`N_T_SQ2 = 2^64`, aperture `[0x7800..., 0x7900...)`):**
  `B_size = 2^56 B` (`2^50` 64-B rows `(T_2[s], 2^28, 0, 0, 0)` with word 4 = `#0x10000000`), `T_SQ2_BYTES = 72,057,594,059,948,032 B`,
  built by unified `tbld_sq` (`<= 36 + (57/4)*n` insns, `x4 = #0x10000000`).

Total `T` memory across all `N_T = 87,042,771,890,474,360,992,956,416` banks is `2^123.8196 B`
(`0.0013%` of `PEAK_BYTES`). Before leaf kernels run, each bank's processor builds its rows on
`builder_stack` (`tbldk`, `tbld_p1`, `tbld_sq`, `tbld`, `tbldf_bt1`), ends
with `DSB SY`, and passes the 7-level completion barrier (`T_BUILD_BARRIER = 2^98.0858` insns in Row 8).
Afterwards banks serve reads purely from local RAM.

**Apertures of a reader (`P1_W01_APERTURE`, `P1_W2_AP_0..47`, `T_APERTURE`, `K6_AP_A/B/C`, `SQ_T0_APERTURE`, `SQ_T1_APERTURE`, `SQ_T2_APERTURE`).**
`G`'s decode endpoint holds `POOLREG` (15 bits at `20 TiB`, written once at boot), 169 per-`FAM`
64-bit route latches `latch[0..168]` (`1,352 B/G`), and three dedicated 64-bit squaring route latches
`latch_sq0`, `latch_sq1`, `latch_sq2` (`24 B/G`, all initialized to `0` and counted inside `FABRIC_BYTES`).
Serving `PE0` in program order (`MaxTrans = 1`):
1. **Scalar `STR`/`STP` latch writes:** A 64-bit store of value `v` to `P1_W01_APERTURE` (`[0x0900_0000_0000_0000, +24 TiB)`) updates
   `latch[(a - 0x0900...) >> 38] = v` locally; a 64-bit store to `P1_W2_AP_0..47` (`[0x0900_1800_0000_0000, +3,072 B)`) updates
   `latch[120 + ((a - 0x0900_1800_0000_0000) >> 6)] = v`; a 64-bit store to `T_APERTURE` or `K6_AP_A/B/C` updates
   `latch[FAM] = v` locally (`FAM 96..105` at `0xf0..0xf9 << 56`, `FAM 106..117` via `FAM_BASE_64P`, `FAM 118` at `0xfc00...`, `FAM 168` at `0xfd00...`, `FAM 119` at `0xffff_ffc0...`); a store to local MMIO
   **`T_LATCH + 8*fam`** (`[0x0c00_0000_0000_0040, +1,352)`) identically updates **`latch[fam] = v`**
   locally; and a 64-byte-aligned 64-bit store
   (`(a & 63) == 0`) to `SQ_T0`/`SQ_T1`/`SQ_T2` updates `latch_sq0`/`latch_sq1`/`latch_sq2 = v` locally.
2. **`FEAT_LS64` `ST64B` multi-latch writes (64-byte aligned, Device-nGnRnE local decode, no fabric packet):**
   - `ST64B Xt, [SQ_T0_BASE]` (`a == 0x7400_0000_0000_0000`, `SQ_TBL` issues `st64b x12, [x20]`):
     atomically updates **`(latch_sq0, latch_sq1, latch_sq2) = (words[0], words[2], words[4])`** (`(x12, x14, x16)`).
   - `ST64B Xt, [P1_W0(j)]` (`a == 0x0900_0000_0000_0000 + (2*j << 38)`, `j in 0..47`, `P1_3WIN` issues `st64b x16, [x25]`):
     atomically updates **`(latch[120 + j], latch[2*j], latch[2*j + 1]) = (words[0], words[1], words[3])`** (`(x16, x17, x19) = (a, q, d)` for `P1_W2`, `P1_W0`, `P1_W1`).
   - `ST64B Xt, [BT0_BASE]` (`a == 0xfc00_0000_0000_0000`, `BG` `BLK3F_FUSED` issues `st64b x0, [x24]`):
     atomically updates **`(latch[118], latch[119], latch[168]) = (words[1], words[2], words[7])`** (`(x1, x2, x7) = (a, c, d)` of `w_-`).
   - `ST64B Xt, [BT0_BASE + 64]` (`a == 0xfc00_0000_0000_0040`, `BHR` `BLK3F_FUSED` issues `st64b x0, [x24]`):
     atomically updates **`(latch[118], latch[119], latch[168]) = (words[0], words[5], words[6])`** (`(x0, x5, x6) = (a, c, d)` of `w_+`).
   - `ST64B Xt, [T_LATCH + 8*fam]` (`a in [T_LATCH, T_LATCH + 1352)`, `(a & 63) == 0`, `fam = (a - T_LATCH) // 8`, `fam + 8 <= 169`):
     atomically writes **`latch[fam + k] = words[k]`** for `k = 0..7` (used at `fam = 104` and `fam = 112` in `FWD48_ONE`, and `fam = 104` in `K6_PREP_HI`).
   - `ST64B Xt, [a]` to `T_APERTURE` `FAM in {96, 99, 102}` (`(a & 63) == 0`, `JK48` issues `st64b x22, [x25]` for `E`/`G`
     and `st64b x22, [x26]` for `F`): updates `(latch[96..98])`, `(latch[99..101])`, or `(latch[102..103])`.
     `ST64B` to any other `T_APERTURE` `FAM` or `BT0_BASE` offset (`>= 128`), any `P1_W0(j)` nonzero offset or `P1_W1(j)`, unaligned `T_LATCH`/`SQ`, or out-of-range address is illegal (tested by `st64b_illegal_multilatch_rejected`).
3. **`LD64B` reads:** A `LD64B` from `P1_W01_APERTURE`, `P1_W2_AP_0..47`, `T_APERTURE`, or `K6_AP_A/B/C` routes to role-`B` bank `(FAM, POOLREG, latch[FAM])`
   (or global `BT` bank for `FAM in {118, 119, 168}`); a `LD64B` from `SQ_T0`/`SQ_T1`/`SQ_T2` routes to global role-`B`
   bank `(4/5/6 << 64) | latch_sq{0/1/2}`, carrying unmodified address `a` and returning 64 bytes into the eight
   target registers.

Across all table apertures (2 `Y` values = 96 incidences):
- `JK48`, `FWD48_ONE`, `K6_PREP_HI`, `P1`, `BT`, `SQ_0`, `SQ_1`, and `SQ_2` execute `396` `ST64B` multi-latch store instructions
  (`192` `BT` `ST64B` + `96` `P1` `ST64B` + `96` `SQ` `ST64B` + `6` `JK48` `ST64B` + `6` `K = 6` `T_LATCH` `ST64B`)
  and `1,968` `LD64B` over 96 incidences (`4.125` store instructions and `41/2 = 20.5000` `LD64B` per incidence).
- `JK48` latches `E`/`G`/`F` only once per `Y` (`3` `st64b`s per `Y`, `6` over 2 `Y`s) on chunk 0 (`+0..255`) of each 2,048-byte row,
  then reuses those latched 2,048-byte rows across chunks 1..7 (`+256..2047`) via zero-latch `KLKA3E_NL`/`KLKA3F_NL`/`KLKA3_NL`.
- `FWD48_ONE` issues `2` `T_LATCH` `ST64B`s per `Y` (`FAM 104..111`, `FAM 112..117`; `4` over 2 `Y`s) and reads `FWD`/`A2`/`A3`/`A4`/`A5` (`56` shared `LD64B`/Y), while `K6_PREP_HI` issues `1` `T_LATCH` `ST64B` per `Y` (`FAM 104..111`; `2` over 2 `Y`s, retained across all 8 hexads) and `K6_PREP_HI`/`K6_PREP_LO` read `FWD`/`A2`/`A3` (`96` shared `LD64B`/Y; `152 * 2 = 304` `K = 6` `LD64B` over 2 `Y`s).
- `SQ_TBL` (`44` insns/inc, outputting `z^2` into `(x16, x17, x18, x19)`) loads the entire reordered 64-B `xframe` line (`e+320..376`) via one `ld64b x20, [\q]` (`x29` on odd `j`, `x15` on even `j`), fuses all three latches
  `(latch_sq0 = a_lo, latch_sq1 = b_lo, latch_sq2 = s_lo)` via one `st64b x12, [x20]` at `SQ_T0_BASE`, issues 3 `ld64b` reads (`T_0[a]` with word 4 = `SQ_T1_BASE`, `T_1[b]`, and `T_2[s]` with word 4 = `#0x10000000` consumed by `adc x20, x20, x16`), and preserves `x24..x27` (`BT0_BASE`, `P1_W0`, `P1_W1|mask`, `P1_W2_AP_LO[j]`) directly into `P1_3WIN`.
- `P1_3WIN` `(96, 96, 64)` consumes `(x16..x19)` and `x24..x27` directly from `SQ_TBL` (zero `ld64b` on `xframe`), performs 1 fused `st64b x16, [x25]` directly at `P1_W0(j)` base for all three windows `(W2=x16, W0=x17, W1=x19)`, and keeps `x24 = BT0_BASE` live into `BG` `BLK3F_FUSED` (`14` hot insns). Both `BG` (`x24 = BT0_BASE`, `st64b x0, [x24]` latching `(x1, x2, x7)`) and `BHR` (`ldr x24, [x3, #144]` loading `BT0_BASE + 64`, `st64b x0, [x24]` latching `(x0, x5, x6)`) chain `BT0` (word 4 = `BT1_MASKED`) `-> BT1` (word 4 = `BT2_BASE`) `-> BT2` (word 4 = exact `umulh(d, C0)` in `x16`) straight into checked `ROWSG`.

## 3. Summary of Counted Hardware Actions

| step | performed by | counted as |
|---|---|---|
| latch `(h_d1, h_d2)` into 48-B `H_LATCH`, form bucket `~p[61:19]`, and issue `CASP` + `STP` | `G` (`stp/bic/casp/cbnz/stp`) | 5 scalar instructions/leaf (`EMIT = 5`) |
| atomic 128-bit compare-and-swap at `H` PoC (`HH_INLINE`) or `LDADD #32`/`STADD #-32` at `H_OVF_CUR` | `H` SRAM controller over 22-level 16-ary + 4-port root `axi_mux`/`axi_demux` (`AtopSupport = 1`) | the `casp` / `ldadd` / `stadd` instruction; switches in `FABRIC_BYTES` |
| publish all inline and overflow stores before group-end scan | `G` `dsb sy` + 7-level `BARRIER` | counted in `KEY_FIX` and Row 25 |
| set per-`FAM` (`BT0`/`P1_W0`/`T_LATCH`/`T_AP` `st64b`) or `SQ_T0` (`st64b`) latch and issue `LD64B` | `G` (`st64b`, `ld64b`) | 1 instruction each (`396` `ST64B` store insns, `1,968` `LD64B` per 96 inc) |
| decode `(FAM, POOLREG, latch[FAM])`, `latch_sq0/sq1/sq2`, or `(h_d1, h_d2)` and route packet | `G` blocking single-outstanding decode bridge + 90-bit AXI tree | no instruction; 1,389 B latches (`1,352` `T_LATCH` + `24` `SQ` + `11` `H_LATCH` + `2` `POOLREG`) + 4 switches/endpoint in `FABRIC_BYTES` |
| build all `N_T` shared banks + private tables + `DSB SY` + `T_BUILD_BARRIER` | bank processors (`8*tbldk`/`tbld_p1`/`tbld_sq`/`tbld(x4=32,8,2)`/`tbldf_bt1`) + barrier tree | counted instructions (Rows 8 and 9) |
