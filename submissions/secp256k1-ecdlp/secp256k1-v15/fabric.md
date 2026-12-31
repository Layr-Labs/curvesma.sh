# Memory Fabric and Explicit Scalar Services (Direct Lock-Free `G -> H` Flat 64-Bit Analytical Machine)

This document specifies the memory-fabric construction and explicit scalar service
bindings used by this Even/Odd 6D coordinate ring (`MX = 64`, `H = 8` Equal-Sum Octads `Q_0..Q_7`, depth-3 binary-tree `K8_PREP_QS` + zero-spill `OCTAD_R4` + 4-reg-preserving 3-sign `QS_MUL_69/70/75_BR` + `L_PAIR_2B_PRES24` + `C1BSPLIT_L2` + 320-FAM `g2`-Routed Carry-Extended `Q_TBL_TOOM3 (96+96+64)` `FAM 0..319` + 17-FAM `K8_01`/`K8_15` `FAM 320..336` + 24 per-pool 3-bank `X3B` tables + quarter-zeroed 173-bit `HH_INLINE` + 7-insn `SWP` `HH_OVF` + global fused 3-sign `SQ_TBL` & `BETA_TBL`).
It provides a single compact global read-only squaring window (`SQ_T0` at `[0x7400..., +192)`, packing `SQ_M0||SQ_M1||SQ_M2` at `+0`, `SQ_2+constants` at `+64`, and `SQ_0||SQ_1` at `+128`; `SQ_T1`/`SQ_T2` apertures deleted), three `64-B` global `BETA_T0..T2` windows, `16-KiB` `Z_TRIG` (`64 x 256 B`) + `1,280-B` `Z_ACT` targeting `FAM 0..319`, `16-KiB` `X3B_TRIG` + `64-KiB` `X3B_ACT` targeting 24 per-pool `X3B` tables, relay-free `G -> H` atomics (`N_REL = 0`, `12-KiB` `H_ACT_0/1/2` + `16-B` `H_LATCH` + `192-B` `K8` `T_LATCH` at `[0x0c00...0980, 0x0c00...0a40)` for `FAM 320..336` + 7 zero-pad words), and 17 x 64-PiB joint-packed `K = 8` banks (`2`-bank `K8_01` `FAM 320..321` 2,048-B 48-col at `R = 45`, `15`-bank `K8_15` `FAM 322..336` 256-B 8-col at `R = 48`).

Every payload transfer, route-register update, atomic memory operation, software dispatch,
command, acknowledgement, and wait is executed by a counted scalar AArch64 instruction.
No memory write waits for software `RET`; bus responses acknowledge only the underlying
memory, atomic, or register transaction.

## 1. Local 64-Bit Flat Address Spaces and 90-Bit Shared Fabric Routing

Each processor accesses a uniform 64-bit flat analytical local address space `[0, 2^64)`
(disclosed as an analytical machine convention in `proof.md` Section 2, with only
explicitly backed regions counted in `PEAK_BYTES <= 2^141.527050 B < 2^142 B`). A CPU
transaction enters one local decode endpoint whose fixed range decode selects either
local RAM/registers or the shared fabric.

A fabric packet carries:
- a 64-bit destination-local address (`ADDR_WIDTH = 64`),
- a fixed port class (plus standard AXI5 `AWATOP[5:0]` atomic opcode on remote-home
  `CAS`/`LDADD` ports), and
- a **90-bit destination tag** `(role[1:0], index[87:0])` with role codes
  `G = 0`, `T = 1` (reserved; table banks sit in disjoint slices of role `B = 3`),
  `H = 2`, `B = 3`, zero-extended for smaller roles (`kernels/generic.s` places
  `role[1:0]` at bits `[25:24]` of the high route word, i.e., `dest_hi = (role << 24) | idx[87:64]`,
  and shifts `lsr x4, x3, #26` for the control bit).

Endpoint populations (`certificate.py`):
- `NODES = 2^58` arithmetic generators `G` (`0 .. 2^58 - 1`), plus 1 control-only `G`
  endpoint numbered `2^58` (carrying a full reserved `G` state allowance and zero chains),
- **`N_REL = 0`** relays (direct `G -> H` architecture, no relay tier),
- **`N_HOME = 2^88`** direct homes `H` (`0 .. 2^88 - 1`, indexed by `(d1[43:0], d2[43:0])`),
- `N_BANK = 2^68` sub-banked archive banks `B` (`2^58 * 1,024`, `SUB_BITS = 10`), and
- `N_T = 766,443,825,956,490,013,835,264` (`<= 2^79.3426`) shared table banks (Section 2.3):
  `N_T_Z128 = 160,560,460,417,567,937,265,664` 128-TiB `Z_0`/`Z_1` banks,
  `N_T_Z64 = 604,462,909,877,683,331,530,752` 64-TiB `Z2_0`/`Z2_1`/`ZZ2_W2` banks,
  `N_T_64P = 608,742,554,432,415,203,328` 64-PiB joint-packed `K8_01`/`K8_15` banks,
  `N_T_X3B = 54,043,195,528,445,952` 4-PiB `X3B` banks,
  `N_T_SQ0 = 2^65`, `N_T_SQ1 = 3*2^65`, `N_T_SQ2 = 3*2^67`, `N_T_SQM0 = 2^46`, `N_T_SQM1 = 2^51`, `N_T_SQM2 = 3*2^66`, and `N_T_BETA = 2^41`.

All `B` and `T` endpoints occupy provably pairwise-disjoint slices of the 88-bit index space under
role code `B = 3` (`< 2^81 << 2^88`, verified by `certificate.py: c_t_bank_field` and `numeric_check.py`):
- Archive banks `B` (`2^68`): `[0, 2^68)` via `(owner_sub63 << 5) | bank5`, where `owner_sub63 = (y_tag53 << 10) | (c & 0x3ff)` (`y_tag53 = (s_hi43 << 10) | sub10`).
- Global `SQ_0` (`2^65`, `bank < 2^65`): `[2^68, 2^68 + 2^65)` via `(1 << 68) | bank`.
- Global 3-sign `SQ_1` (`3*2^65`, `sgn in {0, 1, 2}`, `bank < 2^65`): `[2^68 + 2^66, 2^68 + 2^66 + 3*2^65)` via `(1 << 68) | (1 << 66) | (sgn << 65) | bank` (`< 2^69`).
- Global `BETA_0..2` (`2^41`), `SQ_M0` (`2^46`), `SQ_M1` (`2^51`), and per-pool `X3B` (`3*2^54`) in four disjoint `2^64` sub-slots inside `[2^69, 2^69 + 2^66)`:
  `BETA_0..2` via `(1 << 69) | (0 << 64) | (win << 40) | bank` (`win in {0, 1, 2}`, `bank < 2^40` for `win = 0` and `< 2^39` for `win in {1, 2}`);
  `SQ_M0` via `(1 << 69) | (1 << 64) | bank` (`bank < 2^46`);
  `SQ_M1` via `(1 << 69) | (2 << 64) | bank` (`bank < 2^51`);
  `X3B` (`pool < 2^10`, `q in 0..23`, `win in {0, 1, 2}`, `bank < 2^40` for `win = 0` and `< 2^39` for `win in {1, 2}`) via `(1 << 69) | (3 << 64) | (pool << 47) | (q << 42) | (win << 40) | bank` (`< 2^69 + 4*2^64 = 2^69 + 2^66`).
- Global 3-sign `SQ_M2` (`3*2^66`, `sgn in {0, 1, 2}`, `bank < 2^66`): `[2^69 + 2^66, 2^69 + 4*2^66)` via `(1 << 69) | ((1 + sgn) << 66) | bank` (`< 2^70`).
- Global 3-sign `(w1[50],w3[63])`-split `SQ_2` (`3*2^67`, `sgn in {0, 1, 2}`, `bank < 2^67`): `[2^70, 2^70 + 3*2^67)` via `(1 << 70) | (sgn << 67) | bank` (`< 2^71`).
- Per-pool 17-FAM joint-packed `K = 8` tables `K8_01` (`FAM 320`: `bank < 2^56`; `FAM 321`: `bank < 2^57`) and `K8_15` (`FAM 322..336`, `bank < 2^55`; 17 sub-families `sf = fam - 320 in 0..16`, `pool < 2^10`): `[2^72, 2^72 + 17*2^67)` via `(1 << 72) | (sf << 67) | (pool << 57) | bank` (`< 2^73 < 2^74`).
- Per-pool 320-FAM `Q_TBL_TOOM3` `Z_0/1`, `Z2_0/1`, `ZZ2_W2` (`FAM 0..319`, `pool < 2^10`, `bank < 2^62`): `[2^74, 2^74 + 320*2^72)` via `(1 << 74) + ((fam << 72) | (pool << 62) | bank)` (`< 2^81 << 2^88`).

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
counter array is required at any switch and every remote `LD64B`/`CAS`/`LDADD`/`STP`
deterministically captures the latest preceding route-latch store.

Channel bit budget at each switch: `DATA_WIDTH = 512`, `ADDR_WIDTH = 64`,
`ID_WIDTH <= 94` (4 local initiator bits + 90 routing-prefix bits: 22 x 4 + 2 = 90),
`AWATOP = 6`, `USER_WIDTH <= 200` (two 90-bit tags + two 4-bit PE IDs + 8-bit class = 196
bits). Every buffered channel fits inside 1,024 bits. With 16 ports, 5 channels, 2 slots,
16 one-entry selection FIFOs of 128 bits, and 4,096 bits of arbitration/ATOP tracking state,
per-switch state is at most `22 KiB < 64 KiB`. For `E = ALLN + N_BANK + N_T + 1 = 2^88 + 2^58 + 2^68 + N_T + 1 ~ 1.0092 * 2^88`
physical endpoints, a full padded 90-bit tree (22 16-ary levels + 4-port root) has
`2*(1 + 4*(16^22 - 1)/15) ~ 0.5333 * 2^88 < 4*E` internal switches (`> 7.5x` headroom);
reserving 4 switches of `64 KiB` plus `1 MiB` of bridge/control state per endpoint is
strictly conservative and totals `FABRIC_BYTES <= 2^108.3255 B`, included inside
`PEAK_BYTES <= 2^141.527050 B < 2^142 B`.

## 2. Endpoint Decode, Direct Lock-Free `G -> H` Atomics, and Table Aperture

### 2.1 Direct Lock-Free `G -> H` Leaf Delivery (`12-KiB` `H_ACT_0/1/2` `ST64B` + `CAS` + `16-B` `H_LATCH` + `LDADD`)

Each generator `G` has local MMIO latch blocks and remote decode apertures mapped
into its flat 64-bit space (`certificate.py: SERVICE_ALIASES`, 20 aliases checked disjoint from all
7 backed `G` RAM regions, 27 disjoint intervals on `G`):

| `G` aperture | Address interval (half-open) | Width | Semantics |
|---|---|---|---|
| `K8_AP_A` | `[0x0100_0000_0000_0000, 0x0800_0000_0000_0000)` | 448 PiB | 7 contiguous 64-PiB sub-apertures for `K8_15` (`FAM 322..328`) |
| `Z_TRIG_APERTURE` | `[0x0900_0000_0000_0000, 0x0900_0000_0000_4000)` | 16 KiB | `64 x 256 B` trigger window (`Z_TRIG(j) = 0x0900... + 256*j`, `j in 0..63`); `2 x ST64B` (`+0`, `+64`) wire Toom-3 `(v0..v4)` into the 5-bank `Q_TBL_TOOM3` active latch (`FAM 2*j, 2*j+1, 256+j, 128+2*j, 128+2*j+1`) |
| `Z_ACT_APERTURE` | `[0x0900_0000_0000_4000, 0x0900_0000_0000_4500)` | 1,280 B | `5 x 256 B` active read window (`Z_ACT + 256*k + 64*s`, `k in 0..4`, `s in 0..2`) |
| `H_LATCH` | `[0x0c00_0000_0000_0000, 0x0c00_0000_0000_0010)` | 16 B | Two 8-B MMIO register aliases (Phase-0 `xemit_sum_p0`/`xemit_ovf`) |
| `T_LATCH` | `[0x0c00_0000_0000_0980, 0x0c00_0000_0000_0a40)` | 192 B | 17 8-B MMIO direct-write aliases for `K8` (`FAM 320..336` at `+0..+135`, 64-B aligned) plus 7 zero-padded tail words (`+136..+191`, asserted `0` on `ST64B`) |
| `B_LATCH` | `[0x0c00_0000_0000_0a40, 0x0c00_0000_0000_0a50)` | 16 B | Two 8-B MMIO local archive route registers: `+0` `owner_sub`, `+8` `bank_slot` targeting `B_DATA[slot]` at `YVIEW` (`38 TiB`) and `B_META[slot]` at `B_META_AP` |
| `B_META_AP` | `[0x0c00_0000_0000_0a80, 0x0c00_0000_0000_0a90)` | 16 B | Forwards AXI5 `LDADD #1` (`+0` `B_META[slot].cur`) and `LDP` (`+0..+15` `(cur, tag)`) to latched archive bank `b_bank_route` |
| `K8_AP_C` | `[0x0d00_0000_0000_0000, 0x1500_0000_0000_0000)` | 512 PiB | 8 contiguous 64-PiB sub-apertures for `K8_15` (`FAM 329..336`) |
| `H_ACT_APERTURE` | `[0x7100_0000_0000_0000, 0x7100_0000_0000_3000)` | 12 KiB | Compact passive-wire home/bucket window (`H_ACT_0/1/2` at `+0/+0x1000/+0x2000`): `ST64B` at `H_ACT_0/1/2` passively wires `(h_d1, h_d2, h_bkt)` (`132b` = `17 B`, zero ALU) from `(w0..w5)`; `CAS` at `H_ACT_0` forwards to home `(h_d1, h_d2)` at wire-concatenated `s_0 = 0x7100... \| (h_bkt[43:8] << 13) \| (h_bkt[7:0] << 3)` in zeroed `[0, 2048)`; `STP` at `H_ACT_0 + 16` (`+16`=`w3`, `+24`=`q`) forwards `(w3, q)` to `s_1 = 0x7100... \| (h_bkt[43:8] << 13) \| 0x1000 \| (h_bkt[7:0] << 4)` in unzeroed `[4096, 8192)`; local `LDR` at `H_ACT_0 + 8` reads back `s_1` with zero fabric traffic |
| `H_OVF_CUR_APERTURE` | `[0x7200_0000_0000_0000, 0x7200_0000_0000_1000)` | 4 KiB | Forwards `LDADD #32` / `STADD #-32` to home `(h_d1, h_d2)` at `H_OVF_CUR` (`0x7200_0000_0000_0000`) |
| `H_OVF_BUF_APERTURE` | `[0xfff8_0000_0000_0000, 2^64)` | 2 PiB | Forwards `STP` at offset `off` to home `(h_d1, h_d2)` at `R2_OVERFLOW + off` (`CAP_H = 2^46 - 1` usable + 32-B sink slot at `0xffff_ffff_ffff_ffe0`) |
| `SQ_T0_APERTURE` | `[0x7400_0000_0000_0000, 0x7400_0000_0000_00c0)` | 192 B | Unified global 3-`LD64B` squaring window (`+0..+63` = fused `SQ_M0` 16 B `\|\|` `SQ_M1` 16 B `\|\|` `SQ_M2` 32 B; `+64..+127` = `(w1[50],w3[63])`-split `SQ_2` 32 B + 4 constants `[G34+3904, G34+3712, G34+2880, G34+320]`; `+128..+191` = fused `SQ_0` 32 B `\|\|` `SQ_1` 32 B): `ST64B` at `SQ_T0_BASE` passively latches `(w0..w5, w6 & 3)` (`374b` = `47 B`, with `w1[51]` selecting the `SQ_2` half) into all 6 `(bank, row)` pairs for `SQ_0..2` and `SQ_M0..M2` (`SQ_T1`/`SQ_T2` apertures deleted) |
| `BETA_T0_APERTURE` | `[0x7a00_0000_0000_0000, 0x7a00_0000_0000_0040)` | 64 B | Global `BETA_0` single-row 448-bit window (`ST64B` at `BETA_T0_BASE` passively wires 256-bit `v = (w0..w3)` into `(bank_beta0..2, row_beta0..2)` for `(86, 85, 85)` windows; `LD64B` reads 7-limb `T_0[v[85:0]]` at destination-local address `BETA_T0_BASE + (row_beta0 << 6)`) |
| `BETA_T1_APERTURE` | `[0x7a20_0000_0000_0000, 0x7a20_0000_0000_0040)` | 64 B | Global `BETA_1` single-row 448-bit window (`LD64B` reads 7-limb `T_1[v[170:86]]` at destination-local address `BETA_T1_BASE + (row_beta1 << 6)`) |
| `BETA_T2_APERTURE` | `[0x7a40_0000_0000_0000, 0x7a40_0000_0000_0040)` | 64 B | Global `BETA_2` single-row 448-bit window (`LD64B` reads 7-limb `T_2[v[255:171]]` at destination-local address `BETA_T2_BASE + (row_beta2 << 6)`) |
| `T_FWD_APERTURE` | `[0xf800_0000_0000_0000, 0xfa00_0000_0000_0000)` | 128 PiB | 2 contiguous 64-PiB sub-apertures for `K8_01` W0/W1 (`FAM 320..321`) |

**Per-initiator latch registers (explicit analytical machine premise).** `G`'s decode endpoint
holds one private 132-bit home/bucket route latch `(h_d1[43:0], h_d2[43:0], h_bkt[43:0])` (17 bytes, counted in
`FABRIC_BYTES`), updated locally with zero fabric traffic either via `ST64B` to the compact `12-KiB`
passive-wire `H_ACT_APERTURE` (`H_ACT_0/1/2` at `0x7100...0000/+0x1000/+0x2000` in `EM_J`/`LJ0C`/`SLH`/`SLV`,
wiring `(h_d1, h_d2, p)` from `(w2>>20, w4>>20, w5)` on `H_ACT_0`, `(w4>>20, (~w1)>>20, w0)` on `H_ACT_1`,
and `((~w1)>>20, w2>>20, w3)` on `H_ACT_2`, with `h_bkt = ~p[61:18]` -- zero ALU, pure wire slicing and bitwise inversion)
or via 16-byte `H_LATCH` `STP` (`stp x15, x14, [x20]` at `0x0c00...0000` in Phase-0 `xemit_ovf`, setting `h_d1 = w0 >> 20`, `h_d2 = w1 >> 20`). Under the blocking in-order bridge premise above, each `ST64B` or `STP` updates the local latch before the next instruction issues -- working identically even when `STP` retires as
two sequential 64-bit local stores -- and
every subsequent remote `CAS`/`STP`/`LDADD`/`STADD` captures its route and bucket wire concatenations `s_0 = 0x7100_0000_0000_0000 | (h_bkt[43:8] << 13) | (h_bkt[7:0] << 3)` (`CAS` at `H_ACT_0`) and `s_1 = 0x7100_0000_0000_0000 | (h_bkt[43:8] << 13) | 0x1000 | (h_bkt[7:0] << 4)` (`STP` at `H_ACT_0 + 16`) on issue and completes
at the destination home's PoC before `dsb sy` and the group-end `BARRIER`. In fused `bwd` (`EO_INC` + `NETK_Z`/`NETK_B0_Z`),
a single `ld64b x16, [x7]` (`EM_NL` at `x29 + 3840`, `x7` from `Y_VIEW[632]`) loads `[w2|1, w3, H_ACT_1, H_ACT_0, 0, G34+320, H_ACT_2, G34+3648]` directly into `x16..x23` (`x16 = w2|1`, `x17 = w3`, `x18 = H_ACT_1`, `x19 = H_ACT_0`, `x20 = 0`, `x21 = G34+320` invariant pointer for `EO_INC_BODY_EVEN`, `x22 = H_ACT_2`, `x23 = G34+3648` for writable `C_neg_8`, preserving read-only `Y_VIEW`; `x20` is the single zero CAS operand, restored by `mov x20, #0` at cold handler exits so `x21` stays invariant), and `[H_OVF_CUR, #32]` sits at
`[x29, #208..#223]` for `EM_J`'s cold path `hh*` (packing `[FWD_ACC_ptr, T_LATCH_BASE, H_OVF_CUR, #32, inv_acc]` in `[x29, #192..#255]` for single-`ld64b` `K8_PREP_QS` entry), freeing `(x12, x13)` to retain `-Y`'s `E_E - E_O` across the `+Y` half of `NETK_Z`/`NETK_B0_Z`.

**AXI5 remote atomic semantics (`AtopSupport = 1`).** Each home `H` backs:
- `HH_INLINE`: `[0x7100_0000_0000_0000, 0x7102_0000_0000_0000)` (`512 TiB` VA: `2^36` 8-KiB blocks holding `2^44` buckets = `256` buckets/block; within each 8-KiB block, `[0, 2048)` holds 256 8-byte `CAS` `w2` slots = **`128 TiB` zeroed at startup** by 8-KiB-stride `zero16384`, `[2048, 4096)` is unused, and `[4096, 8192)` holds 256 16-byte `(w3, q)` payload slots = unzeroed, strictly write-before-read by the unique `CAS` winner, addressed by wire-concatenated `s_0 = 0x7100_0000_0000_0000 | (h_bkt[43:8] << 13) | (h_bkt[7:0] << 3)` (`(s_0 & 0x1807) == 0`) and `s_1 = 0x7100_0000_0000_0000 | (h_bkt[43:8] << 13) | 0x1000 | (h_bkt[7:0] << 4)` (`(s_1 & 0x100f) == 0x1000`)).
  Each bucket stores `[s_0] = w2` (8-byte aligned in the zeroed `[0, 2048)` quarter) and `[s_1, s_1 + 8] = (w3, q)` (16-byte aligned in the paired unzeroed `[4096, 8192)` half, strictly write-before-read).
- `HH_OVF`: `[0x7000_0000_0000_0000, 0x7000_1000_0000_0000)` (`16 TiB` VA: `2^31` 8-KiB blocks holding `2^39` 16-byte chain-head slots in `[0, 4096)` = `8 TiB` zeroed at startup by 2 passes of 8-KiB-stride `zero16384` at `+0` and `+2048`; `HB_OVF = 39`, `G = 32` sibling buckets/slot via single-instruction `and x10, x8, x16` with `x16 = 0x7000_0fff_ffff_eff0` and `swp x24, x11, [x10]`).
- `H_OVF_CUR`: `[0x7200_0000_0000_0000, 0x7200_0000_0000_1000)` (single 64-bit cursor
  initialized to `0xfff8_0000_0000_0000`).
- `R2_OVERFLOW`: `[0xfff8_0000_0000_0000, 2^64)` (`CAP_H = 2^46 - 1` usable 32-byte
  slots `[0xfff8_0000_0000_0000, 0xffff_ffff_ffff_ffe0)` plus 1 mapped 32-byte saturation
  sink slot `[0xffff_ffff_ffff_ffe0, 2^64)`, total `2 PiB`).
- `NX_OVF`: `[0xfff4_0000_0000_0000, 0xfff8_0000_0000_0000)` (`2^46` 16-byte chain nodes = `1 PiB`).

On the hot leaf-emission path (`kernels/leaf.s: EM_J`, 4 instructions/leaf):
1. `G` executes a single `ST64B` into `H_ACT_0` (`[x15]`, `LJ0C`), `H_ACT_1` (`[x14]`, `SLH`), or `H_ACT_2` (`[x20]`, `SLV`) from the leaf's uniform even-aligned 8-register block `Rt in {x2, x6, x22}` to passively latch `(h_d1, h_d2, h_bkt)` locally (1 instruction, zero fabric traffic, zero ALU).
2. `G` issues `cas x18, x16, [x15]` (`FEAT_LSE` 64-bit atomic compare-and-swap at `H_ACT_0`, with
   `x18 = 0` and **bit 0** of `w2` (`x16`) forced to `1` by `bwd` prologue `orr x3, x3, #1; str x3, [x29, #464]`
   -- bit 0 is unused in j-free ordinary records, so `x16 != 0` even at `g = 0, k = 1`,
   while **bit 61 = bit 43 of `k - 1` (`w2[61:18]`, bits `[63:62] = 0`) is 100% preserved** so `k = 1` and `k = 2^43 + 1`
   stay distinct!). The bridge translates `CAS` at `H_ACT_0` to an AXI5 `AtomicCompare`
   (`AWATOP = 6'b110001`, 8-byte compare + 8-byte swap payload on `W`, 8-byte old value
   returned on `R`) routed via tag `(role=H=2, idx=(h_d1<<44)|h_d2)` to `H`'s local SRAM
   controller at wire-concatenated address `s_0 = 0x7100_0000_0000_0000 | (h_bkt[43:8] << 13) | (h_bkt[7:0] << 3)`, which executes the compare-and-swap atomically at `H`'s Point of Coherence
   (PoC) and returns the previous `o0` into `x18` (leaving `x19 = sp - 64` untouched).
3. `cbnz x18, hh\@` (1 instruction):
   - **Empty bucket (`o0 == 0`, CAS winner, `> 99.9%` of leaves):** every ordinary writer sets bit 0 of `w2` to `1`, so `o0 != 0` iff the slot was claimed. `G` executes `stp x17, \q, [x15, #16]` (1 instruction; or deferred at `\tgt` in `EM_D_TO`; even when retired as two 64-bit stores `+16` and `+24`, the bridge routes `+16` to `s_1` and `+24` to `s_1 + 8`) to store `(w3, q)` into the paired unzeroed `[4096, 8192)` half `[s_1, s_1 + 8]` strictly write-before-read across all `2^44` buckets (zero danger zone!).
   - **Occupied bucket (`o0 != 0`, CAS loser, cold path `hh*` via `HH_H`/`HH_H2`/`HH_HL` with `x20` restore at `\elbl:` keeping `x21 = G34+320` invariant; `H_HIT_DELTA = 8`, `H_HIT_DELTA_CROSS = 16301/2304`):**
     `G` loads `ldp x28, \t2, [x29, #208]` (`x28 = 0x7200_0000_0000_0000` `H_OVF_CUR` and `\t2 = #32` 32-byte slot
     stride, seeded once by `xframe_init`), executes `ldadd \t2, x18, [x28]` (AXI5 `AtomicLoad`, `AWATOP = 6'b100000`,
     `ADD`), atomically returning the previous cursor in `x18` and advancing `H_OVF_CUR` by 32
     at `H`'s PoC, tests bit 63 in 1 instruction via `tbz x18, #63, hdrop\@`, and reads back the exact 64-bit wire-concatenated payload address `s_1` locally via `ldr \t2, [x15, #8]` (zero fabric traffic, pure local latch wire readback):
     if bit 63 is `1` (`x18 in [0xfff8_0000_0000_0000, 0xffff_ffff_ffff_ffe0]`), `G` writes `stp x16, x17, [x18]` and
     `stp \q, \t2, [x18, #16]` (storing the exact 16-B-aligned `HH_INLINE` payload VA `s_1` in word 3) into its exclusively allocated 32-byte slot (the final slot `0xffff_ffff_ffff_ffe0` is the mapped 32-byte sink slot whose `ldadd #32` wraps `H_OVF_CUR` to `0`);
     if bit 63 is `0` (saturated, wrapped past `2^64` into `[0, 2^63)`), `G` writes **nothing** to `R2_OVERFLOW` and
     executes `str xzr, [x28]; dsb sy` (clamping `H_OVF_CUR` back to `0` globally before `G` can issue another `LDADD`) before branching to `he_*`. Across `COLD_A1` (before `bwd` in `.text`), `COLD_MID` (between `E64_HOT_A` and `E64_HOT_B`), and `COLD_B2` (directly in `.text` after `bwd_done`, unifying `COLD_Z_CORE` and `COLD_PAIR_*` so every `cbz`/`cbnz`/`b.cond` stays within `+-1 MiB` across the full linked binary), each of the `128` incidences in `2x E64` (`e0a..e63a`, `e0b..e63b`) defines 18 named handlers (single merged `EM_NL` line `[x29+3840]` (`x20=0, x21=G34+320`): `HH_H` `7` insns restoring `mov x20, #0` at `\elbl:`, `HH_H2` `7` insns restoring `mov x20, #0` at `\elbl:` on both `\zlbl2` and `\zlbl` entries, `HH_HL` `6` insns on Leaf 6; `2,304` handlers total, zero uncovered fallback `b hd*` sites) that fall directly into isomorphic cold continuations of the remaining leaves (`COLD_Z_CORE`/`COLD_B0_B` using `cas x20`, all `18/18` across all `128` incidences, plus `21` inline `9`-insn `BWD_LOOP_TAIL_EXIT` epilogues alongside `1` shared `bwd_done` = `22` `9`-insn epilogues total), merging into `.text` at long-range `b`/`b.hs`/`b.lo`/`b.ne` (giving exact iterative 3-color DFS 2-pass DAG-proved pure-1D `PJ_BASE = 4/3` and purely-1D-safe cross-group max `H_HIT_DELTA_CROSS = 16301/2304` + `H_HIT_CROSS_BND <= 2^111.1517`, with worst-case `H_HIT_DELTA = 8` on same-group pairs and `W_DET_MAX`). Phase 0 `xemit_sum_p0` uses the 16-byte `H_LATCH`
     `STP`, `tbz x18, #63, 3f`, and `str xzr, [x19]; dsb sy` saturation clamp while writing unfiltered 2-stage Equal-Sum Octad pairs `(w2, w3, sum_lo, sum_hi)` for `ovf_scan_p0_s1` / `ovf_scan_p0_s2`.

**Exact pathwise mod-`2^64` saturation-safety proof for `H_OVF_CUR`:** Let
`c_0 = 0xfff8_0000_0000_0000`, `E = 0xffff_ffff_ffff_ffe0` (`c_0 + 32*CAP_H = E`,
`CAP_H = 2^46 - 1`, with mapped 32-B sink slot `[E, 2^64)`). Before saturation, each `LDADD #32` returns a unique slot in `[c_0, E - 32]` (bit 63 = `1`); the `(CAP_H + 1)`-th `LDADD #32` receives `E` (bit 63 = `1`), writes harmlessly into the mapped 32-B sink slot `[E, 2^64)`, and wraps `H_OVF_CUR` to `0` (bit 63 = `0`). Thereafter, every generator whose `LDADD #32` returns bit 63 = `0` branches to `hdrop\@` (`3:` in `xemit_ovf`), writes nothing to `R2_OVERFLOW`, and executes `str xzr, [x28]; dsb sy` (`[x19]` in `xemit_ovf`) before it can issue any subsequent `LDADD #32`. Because only `NODES = 2^58` single-threaded generators issue `LDADD #32` and each generator can execute at most one `LDADD #32` without an intervening globally visible `str xzr, [x28]; dsb sy`, at most `NODES = 2^58` increments of `32` can accumulate since the most recent `H_OVF_CUR = 0`, so every post-wrap `LDADD #32` returns `<= (2^58 - 1) * 32 = 0x7fff_ffff_ffff_ffe0 < 2^63` (bit 63 = `0` strictly, 100% wrap-proof). After the group barrier, `ovf_scan` / `ovf_scan_p0` tests `tbz x1, #63, 0f; cmp x1, x2; b.lo 1f` (`x2 = E = 0xffff_ffff_ffff_ffe0`), clamping `[H_OVF_CUR] = 0` and scanning strictly up to `E` (`x24 <= 0xffff_ffff_ffff_fff0 < 2^64`, zero pointer wrap).

**Memory-ordering and publication proof (Normal Non-Cacheable PoC + `DSB SY` + Group Barrier):**
1. *Attribute & PoC serialization:* `HH_INLINE`, `H_OVF_CUR`, and `R2_OVERFLOW` are mapped
   **Normal Non-Cacheable, Outer Shareable** at `H`'s single SRAM controller (PoC).
   Every `AtomicCompare` (`CAS`) on `[s_0]` and every `AtomicLoad`/`AtomicStore`
   (`LDADD #32` / `STADD #-32`) on `H_OVF_CUR` is serialized atomically by `H`'s controller;
   non-atomic `STP` writes reach `H`'s PoC without caching at `G`.
2. *No inter-generator read/write race during a group:* Each `HH_INLINE` slot `[s_0]`
   transitions from `0` to a nonzero `w2` at most **once** per run (unique CAS
   winner); `[s_1, s_1 + 8]` is written **only** by that unique CAS winner and is **never read
   by any `G`** during the group (a CAS loser inspects only `x18` from the atomic return
   and branches directly to `H_OVF_CUR` without reading `[s_1, s_1 + 8]`). Likewise, each
   32-byte slot `[slot+0..31]` of `R2_OVERFLOW` below `H_OVF_BUF_END` is returned by
   `LDADD #32` to at most one `G`, written only by that `G`, and never read by any `G`.
3. *Group-end publication:* Every `G` executes `dsb sy` at the end of fused `bwd` (`leaf.s`, charged in `BWD_FIX`)
   and `xemit_ovf` (`route.s`), guaranteeing that every preceding `CAS`, `LDADD`, `STADD`,
   and non-atomic `STP` to `HH_INLINE` and `R2_OVERFLOW` has completed at `H`'s PoC before
   `G` signals the explicit 7-level group-end reduction-tree barrier (`BARRIER`). Only
   **after** that barrier completes does home `H` read `H_OVF_CUR`, `HH_INLINE`, and
   `R2_OVERFLOW` in `ovf_scan` (or `ovf_scan_p0` in Phase 0). Therefore `ovf_scan` observes
   a complete, race-free snapshot of every winning inline `(w2, w3, q)` and every overflow
   record with zero per-leaf fences.

**Direct `H <-> G` request/reply (`reqh`/`reqh0`/`dlvq`/`sendh_from_req`/`sendh`) and pure-AArch64 `INBOX_LOCK` + `LDAXR` wakeups.**
Because `N_REL = 0`, home `H` issues Phase-0 and Phase-4 reconstruction requests directly to
generator `G`: `reqh` (`kernels/route.s`) tests `tbz x14/x15, #63` to distinguish inline `HH_INLINE` `s_1` pointers (bit 63 = `0`: `ldr x3, [s_1]`, `s_0 = (s_1 & ~0x1ff0) + ((s_1 & 0xff0) >> 1)`, `ldr x2, [s_0]`) from `R2_OVERFLOW` records (bit 63 = `1`: `ldp x2, x3, [rec]`),
packs `[1, H_lo, H_hi, w2, w3, reply_va]` verbatim via `REQPUT_P4` (advancing `reply_va` by
`16,384` bytes via `add #0x4000`, holding all `64 * 256 = 16,384` bytes per `MX = 64` request and preserving the raw tagged `w2`, including bit 0
and bit 61 = bit 43 of `k - 1` (`w2[61:18]`), which `G`'s request server masks with `~1` on decode; `REQPUT_P0`
likewise packs raw `(w2, w3)` with bit 63 masked on decode and advances `reply_va` by `1,536` bytes),
and extracts the 58-bit `G_id` directly via `ubfx` (ordinary: `32*c + m`; mining: `w2[57:0]`).
On `G`, `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into the 64-byte `REQ_64B` slot, and
`sendh_from_req` (falling through into `sendh`) loads `H_lo, H_hi, reply_va` directly from that
queued `REQ_64B` slot `[x10]` in AArch64 assembly to send the 512 reply messages (`16,384` B,
ordinary `MX = 64`, inside the `16,384`-B reply slot) or 1 canonical `A(X)` message (mining) back to `H` using the 90-bit role-`H`
tag `(H_lo, (2 << 24) | H_hi)`.

**Strict 18-ERG 2-KiB-spaced pure-AArch64 `INBOX_LOCK`, `LDAXR`+`WFE` monitored waits, and contention-free serialized generic waves (`generic.s`).**
Inside each endpoint's existing `64-KiB` `generic_control` (`32` ARMv8 2-KiB ERGs), every PE and independently monitored flag occupies its own dedicated **2-KiB ERG** (zero cross-PE or lock-vs-`READY` false-sharing):
- **ERGs `0..15` (`GENERIC_BASE + 2048 * p`, `p = 0..15`):** PE `p`'s outbound route (`+0..+15`) and **`ACK` (`+16`)**, the sole monitored flag in ERG `p`.
- **ERG `16` (`GENERIC_BASE + 32768 = CTRL_PE15 + 2048`, remote `REMOTE + 2048`):** atomic **`INBOX_LOCK`** (`SWP` / `LDAXR` / `STLR`), zeroed in `generic_control_init`.
- **ERG `17` (`GENERIC_BASE + 34816 = CTRL_PE15 + 4096`, remote `REMOTE + 4096`):** receiver **`READY`** (`LDAXR` / `WFE`), zeroed in `generic_control_init`.
All three `wfe` wait loops arm an ARMv8 exclusive monitor via `ldaxr` on their own isolated 2-KiB ERG so peer writes to the monitored granule clear ONLY the target PE's monitor and wake `wfe`:
- In `generic_send`, the sender acquires `INBOX_LOCK` at `REMOTE + 2048` (ERG 16) via `swp x3, x4, [x5]` (`x3 = 1`; on contention `x4 != 0`, `ldaxr x4, [x5]; cbz x4, generic_send_lock; wfe; b generic_send_lock`, followed by `dsb sy` on acquisition), writes the 10-word inbox, publishes `READY = 1` at `REMOTE + 4096` (ERG 17, clearing PE15's `READY` monitor), and waits on its own `ACK` granule (`GENERIC_BASE + 2048*pe + 16`, ERG `pe`) via `add x4, x1, #16; ldaxr x3, [x4]; cbnz; wfe`.
- In `generic_receive`, PE15 waits on `READY` in ERG 17 (`add x14, x15, #4096; ldaxr x16, [x14]; cbnz; wfe`), clears `READY = 0` (`str xzr, [x14]; dsb sy`), snapshots the sender identity onto the stack, executes the command handler (`blr x16; dsb sy`), releases `INBOX_LOCK` in ERG 16 via `add x1, x15, #2048; stlr xzr, [x1]; dsb sy`, and writes `ACK = 1` into the sender's ERG `pe` (`str x1, [x0]; dsb sy`).
This eliminates all cross-PE and lock-vs-`READY` monitor invalidations even when PE 0 sends concurrently while PE 15 sleeps on `READY` and a remote sender contends for `INBOX_LOCK` (verified by `encoding_checks.py`'s concurrent-PE 18-ERG isolation test + old-64B-collision negative control and interleaved 2-sender race). Moreover, every many-to-one generic wave is scheduled by explicit serialized `GO`/`DONE` control tokens (`2 * ALLN * MSG` in `EXCH_ROW`; `GENERIC_WAVE_MINE` in `ROUTE_MINE`).

### 2.2 Direct Lock-Free `G -> B` Archive (`B_LATCH` + `LDADD #1`) & Direct `B -> YVIEW`, Fused `bwd+EM_J`, and Generic Scalar Service (`MSG = 256`)

The `Y` staging and archive layer uses `M_G = 32`, `N_CLUST = 2^53` (43 owner-slice bits + 10 low cluster
bits), `SUB_BITS = 10` (`N_SUB = 1,024` sub-banks per cluster, `K_S = 53`, `N_BANK = 2^68`), `G_GROUPS = 140,000`, `G_EXP = 24` (`m_g = floor(Q1GD * (g/140000)^(24/32))`, `Q1GD = 256 * 23,294,000,000 = 5,963,264,000,000`, `q_g in [31,946,086, 823,925,624]`,
giving `LO_RUN >= 0.999989827009`), and `32` archive banks
per sub-cluster owner (`bank = r >> 25`, `slot = r & (2^25 - 1)`, `<= 25` active banks of `32`). Each archive bank `B`
backs `8 EiB` of `4,096-B` `Y` records (`B_DATA = [0, 2^63)`) plus its four metadata/control regions (`B_META`, `B_INBOX`, `B_CTRL`, `B_CODE_GENERIC` at `2^63 + ...`,
`9,223,372,039,059,931,136 B/bank`).

Updates for `MX = 64`, `K = 8` (`H = 8` Equal-Sum Octads) batching, the Even/Odd 6D ring with `Q_TBL_TOOM3`, and fused `bwd+EM_J`:
- **90-bit role-`B` command routes (`ystage.s`):** specialized archive commands set
  `role B = 3` at bit 24 of `dest_hi` (`orr x2, ..., #0x3000000`, matching `generic.s`'s
  `lsr x4, x3, #26`), with `yboot_bank` validating 68-bit bank IDs `[0, 2^68)` and `ybank_sweep` sweeping all `2^63` sub-cluster owners.
- **Direct lock-free `G -> B` (`yalloc_b`) + sub-banked single-`fe_inv` direct `B -> YVIEW` (`yowner_round`/`yaccept_scalar`/`yconsume`/`ychunk`) over 4-page `16-KiB` ERG-isolated control blocks (`ystage.s`, `ytransport.s`, `archive_check.py`):**
  Every generator `G` maps `B_LATCH` (`[0x0c00...0a40, 0x0c00...0a50)`, 16 B) and `B_META_AP` (`[0x0c00...0a80, 0x0c00...0a90)`, 16 B) alongside `YVIEW` (`38 TiB`, `2^38 B`). In `ybank_begin` (`4*n + 11` insns), bank `B` initializes `B_META[slot].cur = 2^63 - 2^26 = 0x7fff_ffff_fc00_0000` and `B_META[slot].tag = valid | k`. During `WORDS` (`1,298` insns), after computing `B = y_Y^2` and `b^3 = B - 7`, `G` executes inlined `YALLOC_B_BODY` (`23` insns, preserving `x4, x10..x13, x19..x30, sp`): `YALLOC_B_BODY` runs `dsb sy`, writes `(owner_sub = (y_tag << 10) | (c & 0x3ff), bank_slot = (bank << 26) | slot)` to `B_LATCH` (`y_tag = b^3[255:203]`), executes AXI5 `LDADD #1` on `B_META_AP` (`B_META[slot].cur`), branchlessly clamps bit-63 saturation (`cur >= 2^63`) to `G_YDROP` (`G34 + 0x7210000`, `4,096 B`), stamps `w3` at `[x8, #1568]`, and increments `u`. **Unconditional wrap-free proof:** at most `2^43` clusters share `c' & 0x3ff`, so total `LDADD #1` increments into any slot are `<= 2^43 * 1,048,575 = 7.46113e18 < 2^63 = 9.22337e18` (`INIT_CUR + 2^43 * 1,048,575 = 1.66833e19 < 2^64`); `cur` can never wrap `2^64`, so bit 63 remains `1` on every post-cap increment. `WORDS` writes all live `Y_VIEW` lines directly into `[x8]` (incl. `C7` `[0..63]` `sp`-pointer line, `B(Y)`+`x29+256` at `[64..127]`, `F_fast`+`x29+3840` self-pointer at `[128..639]`, `B^2..B^8` powers, and inline 17-bank `OFFS_K8` + `EXPAND_K8_INPLACE` `K8_01`/`K8_15` pointers & tags), with zero local `YR`/`YQ_YVIEW` staging RAM and zero per-`Y` copies. **Strict write-before-read invariant (`B_DATA` unzeroed):** `ybank_begin` leaves `B_DATA` payload unzeroed because `WORDS` writes every live word read by `fwd` and `bwd`, verified end-to-end by executing `t_words -> fwd -> fe_inv -> bwd` on two distinct poison patterns (`0xDEADBEEFCAFEBABE` and `0x5A5A5A5A5A5A5A5A`) with a strict write-before-read memory trap (`bank_checks.py`, bit-identical `768/768` exact EC leaves). After `yproduce_group` runs `dsb sy` and passes the group barrier, `yowner_round` and `yaccept_scalar` forward `(owner_sub_base, bank_slot, k)` over 4-page `16-KiB` per-flag 2-KiB ERG-isolated control blocks (`member_offer`, `command_source`, `archive_control`) to `yconsume`/`ychunk`, which runs **unfiltered** (`K_MINE_FILT = 0`, `NODES_ACT = NODES`, `EPS_SLICE_HI = 0`, `SLICE_SURV_HI = 1`), sweeps all `1,024` sub-banks directly through sealed read-only `YVIEW` (`38 TiB`), verifies `B_META_AP` `tag == valid | k`, caps total round arrivals at `B_CAP = 2^26 - 1`, closes chunks before overflowing `CH = 2^21` (`#chunks <= 63`, `E[#chunks] < 2 = CHK`), stores per-sub-slice `Q_ACC[sub]` (`Q_ACC_REC = 512` B/Y) downward from odd `2-GiB` anchor `42 TiB + (2*sub + 1)*2 GiB` inside its disjoint `4-GiB` slot `[42 TiB + 4*sub GiB, 42 TiB + 4*(sub + 1) GiB)` of `4-TiB` `EB = [42 TiB, 46 TiB)` (`<= 512 * 2^21 = 1.0 GiB < 2 GiB`, keeping bit 31 = `0` on `[anchor - 512*take, anchor)` and `1` at `anchor` for exact `tbnz x3,#31` exit), reads `sub_fwd_const` (`G34 + 0x8000000`, `2 MiB`, `1,024 x 2,048 B` holding `+0..+255` 8 octic `Q_0..Q_7` constants + `+256..+1535` `20 x 64 B` pair-`L` / `U_PAIR` constants per sub-slice) and `sub_meta` (`G34 + 0x8200000`, `16 KiB`), runs ONE `fe_inv` per chunk, reloads each populated sub-slice's `20 x 64 B` (`1,280 B`) constants into `G34_SCRATCH_K6 + 4096` via 20 `ld64b`/`st64b` pairs before calling `bwd`, and unwinds `bwd` in LIFO order (`card54_y = 64 * cd(q, M_G)`, `Y_TRANSPORT = 0`, `SUB_OVERHEAD = FB_FIX + 300 = 363`, `CHUNK_FIXED = 13,673`, verified end-to-end across two populated sub-slices in `bank_checks.py`, `archive_check.py`, and `experiment.py`).
- **Fused zero-`b` `cbz`-exit `2x E64` `bwd` (`Q_TBL_TOOM3` + zero-spill `OCTAD_R4` + `L_PAIR_2B_PRES24` + `C1BSPLIT_L2`) and `xframe_init` (`pointer_init.s`, `ytransport.s`, `leaf.s`):** `EO_INC_BODY`
  fuses `15`-insn `-v3 = z0 - 2*(v1 + z2)` `Q_TBL_TOOM3` (`5` `Z_TRIG`/`Z_ACT` `LD64B` banks, `0` `SQ_TBL` reads inside `EO_INC`!) + `NETK_Z`/`NETK_Z_FS`/`NETK_Z_E0A`/`NETK_B0_Z` + `EM_J`/`EM_D_TO` (`H_ACT_0/1/2` `ST64B`/`CAS` + `cbnz x20, \zlbl` + deferred `stp x17, \q, [x19, #16]` at `rep0_*`/`rem0_*`/`rem1_*`) with `0` `c1b_fix_*`, `0` `fs_bor_*`, `0` `shx_fix_s3` (`P_FS_BORROW = 0`) and symmetric `+-1 MiB` 3-zone `.text` handlers (`COLD_Z_CORE`, `22` `9`-insn `bwd_done` epilogues: `21` inline + `1` shared) directly inside `2x`-unrolled `bwd` (`E128` = `2x E64` + depth-first depth-3 binary-tree `K8_PREP_QS` w/ 8 `QSF` cold fold-fixup sites, `x0 = C0`). Inside `K8_PREP_QS`, `add x8, x29, #192; ld64b x20, [x8]` loads `[FWD_ACC_ptr, T_LATCH_BASE, H_OVF_CUR, #32, inv_acc]` in 2 insns, `1x` exact `QS_MUL_75_BR` unwinds cross-`Y` `inv_acc_prev`, `3x` checked-fold `QS_MUL_73_BR` (`cbhs x7/x11, x18, 9f` with `x18 = G34+3904 < 2^46` from `SQ_2`, `0` `SQ_FOLD_BAD`) unwind `inv_QALL`/`inv_P03`/`inv_P47`, `4x QS_MUL_70` unwind `inv_P01..inv_P67`, and `8x QS_MUL_70` recover `J_4[h] = Q_h(B)^-1` via `x23 = G34+320` (`K_SQ` telescopes identically, `4` live intermediates `inv_QALL`/`inv_P47`/`inv_P67`/`inv_P23` in `x24..x27`, `st64b [x23]` for `inv_P03`, `st64b`/`ld64b [x29]` for `inv_P45`/`inv_P01`). Inside each of the `8` equal-sum octads (`h = 0..7`), `U_PAIR_2B` reads `P_{h,3}(B) + B^2` from `K8_01[0..1]` (`[P_{HI,3}, P_{LO,3}]` packed at `[x29,#2880]`), `OCTAD_R4` holds `x30 = x29 + j4blk` across all `3x` `70`-insn 4-reg-preserving `QS_MUL_70` (backed by fused 3-`LD64B` 3-sign global `SQ_T0`) and scaled `(2,2,2,0)` 3-table `X3B` (`86/85/85`, `24` tables/pool, triggering `X3B_TRIG` directly on `_om in {0, 1, 2}` with zero `P_3`/`U_2`/`U_1`/`Ip_3_s` spills and storing `U_0` via `st64b x2, [x23]`), `L_PAIR_2B_PRES24` preserves `x24..x27` and reads `L_q(B) = (B - A_{2q+1}) / (K_SQ * d_q)` from `K8_01[0..1]`, and `C1BSPLIT_L2` runs `1x` `67`-insn `QS_MUL_69` per pair (writing via `st64b x2, [x23]` with `x23 = G34_SCRATCH_K6 + 320` from `SQ_2`, plus 7-insn zero-reload `C1BSPLIT_L2_POST`) leaving signed carry `c_even in [-4,+3]` unfolded (`c_odd in [-4,+4]`), producing `z_even = (K_SQ^3 / d_q)/(B - A_{2q})` and `z_odd = z_even + K_SQ*Ip_q = (K_SQ^3 / d_q)/(B - A_{2q+1})` whose constant factor `K_SQ^3 / d_q` is absorbed into `g2`-routed Carry-Extended `Q_TBL_TOOM3` rows (`d_q * K_SQ^-3` scaling, `Z2_0` signed `-v3` decode `+ (g2 << 96)` with cutoff `2^95`). One-time `pointer_init.s:xframe_init` (`797` dynamic insns once per `G` node, `94` static insns) seeds `[H_OVF_CUR, #32]` at `[x29, #208]`, `(G34_SCRATCH_K6 + 64, SQ_T0_BASE)` at `[x29, #128..143]`, the `[x29, #400..431]` pointer quad `(G34_SCRATCH_K6 + 128, SQ_T0_BASE, G34_SCRATCH_K6 + 256, G34_SCRATCH_K6 + 3712)`, single merged `EM_NL` line at `[x29,#3840]` (`[tag0, tag1, H_ACT_1, H_ACT_0, 0, G34+320, H_ACT_2, G34+3648]`), the `64 x 64-B` per-`X_j` `Z_TRIG`/`Z_ACT` aperture lines, and the `X3B_TRIG`/`X3B_ACT` and shared Slice-1/Slice-2 pointer lines, while `sub_fwd_const` sits at `G34 + 0x8000000` (`1,024 x 2,048 B = 2 MiB`, `FWD_CONST_INIT = 2,097,152`). Exhaustive iterative 3-color DFS `2 x 4^768`-path miss + `2,304`-handler cold single-leaf hit DAG induction proves `BWD_BASE_2Y = 77,880`, `BWD_BASE_1Y = 38,941` (`BWD_INC_BASE = BWD_INC = 9735/16`, `BWD_FIX = 32`, `FB_FIX = 63`, pure 1D `PJ_BASE = 4/3` across all `768/768` leaves, purely-1D-safe `H_HIT_DELTA_CROSS = 16301/2304`, `H_HIT_DELTA = 8`), paired with `128x`-unrolled `fwd` (`FWD_INC = 90753/4096`, `FWD64_ONE = 1,418`, `FWD_FIX = 31`, `fwd(0) = 22`).
- **Generic bases:** `G` at `34 TiB + 0x7800000`, `H` at `2^55 - 32 MiB`, `B` at
  `2^63 + 2^34`, and `T` at `192 TiB + 20 MiB`. Generic messages remain charged at
  `MSG = 256` instructions each; callbacks keep `GEN_MUL = 912,688`, `64`
  `RESOLVE_RESERVE = 2^21` per resolve (`64` `X_j` per candidate), and `64` `REQ_RESERVE = 4,096` per request.
- **Unfiltered 2-stage Equal-Sum Octad Wagner Phase 0 (`xemit_sum_p0`, `ovf_scan_p0_s1`, `ovf_scan_p0_s2`, `hh_ovf_clr`, `yhome_reset`):**
  In Phase 0, `G` executes unfiltered (`K_MINE_FILT = 0`, `XEMIT_SKIP = 0`, `XEMIT_EMIT_EXTRA = 25`, `NBATCH_MINE = 1,561,958,491 * 256 = 399,861,373,696`, `b_1 = 112`) `xemit_sum_p0`, pairing adjacent chain points into `257`-bit equal-sum candidates `s = A(U) + A(V) in [0, 2p - 2]` with `s mod 2^112 == 0` and appending directly to `R2_OVERFLOW` via `LDADD #32` at `H_OVF_CUR` -- **never touching `HH_INLINE`**. After the Phase-0 barrier, `H` runs Stage-1 `ovf_scan_p0_s1` (exact 257-bit carry-preserving `S = A(U) + A(V) >= 2^256` bucket chaining in zeroed `[0, 4096)` halves of `HH_OVF`, `HB_OVF = 39`, leaving `HH_INLINE` untouched) and Stage-2 `ovf_scan_p0_s2` (4-way Equal-Sum Octad grouping into 160-B tickets), resolves candidates via `reqh0`/`pfilt`/`ptick` to the single global collector `psel_global` (`TKT_CAP = 2^23`, `K_NEED_MINE = 8 * 1,024 = 8,192` octads, `MU_POOL_LO >= 8,754.822425`), runs `hh_ovf_clr` to zero touched `HH_OVF` words, and runs `yhome_reset`. Thus `ZERO_INIT` (`128 TiB` `[0, 2048)` quarters of `HH_INLINE` + `8 TiB` `[0, 4096)` halves of `HH_OVF` per `H`) runs **only once** at startup.

### 2.3 Table Banks (Role `T`), Passive-Wire `(bank, row)` Window-Base Latches (`Z_TRIG`/`Z_ACT`, `X3B_TRIG`/`X3B_ACT`, `SQ_T0`, `BETA_T0..T2`), and `K8` `T_LATCH`

**Banks.** Table families on Role `T` are partitioned across `337` `FAM` IDs `0..336`, `24` per-pool 3-bank `X3B` families, `6` global squaring/middle-`m` families (`SQ_0..2`, `SQ_M0..M2`), and `3` global 448-bit `beta`-torus families (`certificate.py: T_SPEC`, `T_FAMIDS`):
- `320`-FAM `g2`-Routed Carry-Extended `Q_TBL_TOOM3` (`FAM 0..319`, `W_QT = (96, 100, s100, 100, s68)`, scaled by `d_q * K_SQ^-3` so `EO_INC` reads `0` `SQ_TBL` rows!): `Z_0` (`FAM 2*j`, `128 TiB`, `96b`), `Z_1` (`FAM 2*j+1`, `128 TiB`, `100b`), `Z2_0` (`FAM 128+2*j`, `64 TiB`, `100b`), `Z2_1` (`FAM 128+2*j+1`, `64 TiB`, `s68b`), and `ZZ2_W2` (`FAM 256+j`, `64 TiB`, `100b`), `j in 0..63`.
- Sub-banked `17`-FAM `K = 8` tables (`FAM 320..336`): 2-bank `K8_01` (`FAM 320..321`, `WK8_01 = (101, 102)`, `R = 45`, **2,048-B 48-col rows** holding `U_PAIR`/`L_PAIR`/`b^3 mod 2^203`) and 15-bank `K8_15` (`FAM 322..336`, `WK8_15 = (102,102,102,103,103)*3`, `R = 48`, **256-B 8-col rows** holding `B^2..B^7` powers) behind `192-B` `T_LATCH` (`[0x0c00...0980, 0x0c00...0a40)`).
- Per-pool 3-bank `X3B` (`24` tables/pool, `W_X3B = (86, 85, 85)`, `4 PiB` each, `X3B_TRIG = 0x0a00...`, `X3B_ACT = 0x0a00_0001_...`) used by `OCTAD_R4`.
- Three global read-only squaring families (`64 PiB` each): `SQ_0` (1 copy), `SQ_1` (3 sign variants `sgn in {-1, 0, +1}`), `SQ_2` (`(w1[50],w3[63])`-split, 3 sign variants), plus three global read-only middle-`m` families (`SQ_M0` `64 PiB`, `SQ_M1` `128 TiB`, `SQ_M2` `64 PiB` x 3 sign variants) unified behind the 192-B 3-`LD64B` `SQ_T0` aperture and used by `QS_MUL_69/70/75_BR` in `FWD64_ONE`, `K8_PREP_QS`, `OCTAD_R4`, and `C1BSPLIT_L2`, and in `secp_fe.s` (`SQR_TBL_CORE_H`/`QS_SQR_NC_RAW_H`, `sgn = 0`).
- Three global read-only 448-bit `beta`-torus families (`BETA_0..2`, `4 PiB` each).

Every bank also backs `16 MiB` `T_CTRL_CODE` (`[0x10000, 0x1010000)`) and `2 MiB` `T_GENERIC` (`192 TiB + 20 MiB`). Exact bank counts (`certificate.py: T_SPEC`):
- **128-TiB `Q_TBL_TOOM3` `Z_0`/`Z_1` (`N_T_Z128 = 160,560,460,417,567,937,265,664 <= 2^77.0875`, `FAM 0..127`):** `T_BYTES = 2^47 + 25 MiB = 140,737,514,569,728 B`, built by AAPCS64 `x18`-free `2x tbld_qt_lag_pair` (`<= 96 + 34.03125 * n`), `tbld_qt_lag_single` (`<= 44 + 18.03125 * n`), and chunked 192-bit `tbld_qt_fe1_192` (`<= 56 + 14.03125 * n`), charged `801/8 = 100.125` insns/row + `292`/bank with exact wire-only dead-quadrant skip (`E_Z_CARRY = 0`): for `z = a + b*2^96 + c_full*2^192` with `a, b in [0, 2^96 - 1]` and signed carry `c_ext in [-4, +4]` (`c_full in [-4*2^64, 5*2^64 - 1]`), each 2-bit shift tag `g2 in {0..3}` maps `v_1 = a+b+c_full` (`Z_1`, `R=39`), `v_2 = a-b+c_full` (`ZZ2_W2`, `R=38`), and `-v_3 = -a-2b-4c_full` (`Z2_0`, `R=38`) to a contiguous interval of length `< 2^98` mod `2^98`, intersecting at most `2^60 + 9*2^27` (`QT_DQ_Z1`), `2^61 + 9*2^28` (`QT_DQ_ZZ2`), and `3*2^60 + 36*2^28 + 4` (`QT_DQ_Z20`) live banks across the 4 `g2` quadrants (verified independently in `numeric_check.py` and `math_checks.py`; `W_QT = (96,100,100,100,68)` is untouched and only dead-quadrant banks are omitted from build work).
- **64-TiB `g2`-Routed Carry-Extended `Q_TBL_TOOM3` `Z2_0`/`Z2_1`/`ZZ2_W2` (`N_T_Z64 = 604,462,909,877,683,331,530,752 <= 2^79.0001`, `FAM 128..319`):** `T_64T_BYTES = 2^46 + 25 MiB = 70,368,770,392,064 B`, built by signed 2's-complement `tbld_qt_lag_pair`/`tbld_qt_lag_single`/`tbld_qt_fe1_192`, charged `801/8 = 100.125` insns/row + `292`/bank (`E_Z_CARRY = 0`).
- **64-PiB `K8_01`/`K8_15` (`N_T_64P = 608,742,554,432,415,203,328 <= 2^69.0444`, `FAM 320..336`):** `T_64P_BYTES = 2^56 + 25 MiB = 72,057,594,064,142,336 B`. Built by `24x` (`K8_01`, `R = 45`, `K = 17,447`, `<= 3,840 + (9221042061291608397/38366358739615744)*n`) and `4x` (`K8_15`, `R = 48`, `K = 34,894`, `<= 640 + (6143139254855288943/153465434958462976)*n`) `4096x` Duff `tbld_p1_dir_pp/pm` (`XTBLD_PRIV = 0`).
- **Per-pool 4-PiB `X3B` (`N_T_X3B = 3*2^54 = 54,043,195,528,445,952`):** `T_X3B_BYTES = 2^52 + 25 MiB = 4,503,599,653,584,896 B`, built by `tbld_p1_dir_pp/pm` (`<= 160 + (3073680687097202799/306930869916925952)*n`).
- **Global 64-PiB `SQ_0` (`2^65`), 3-sign `SQ_1` (`3*2^65`), 3-sign `(w1[50],w3[63])`-split `SQ_2` (`3*2^67`), `SQ_M0` (`2^46`), 128-TiB `SQ_M1` (`2^51`), 3-sign 64-PiB `SQ_M2` (`3*2^66`), and 4-PiB `BETA_0..2` (`2^41`):** built identically by `tbld_sq_dir` (`<= 10.0086`/row), `tbld_sq2_dir` (`<= 8.0104`/row), `tbld_sq_m0` (`4`/row), `256x` `clz` `tbld_sq_m2` (`513/128`/row + `8,192`), and `16x` `tbld_beta448` (`<= 15 + (73/8)*n`).

Total `T` memory across all `N_T = 766,443,825,956,490,013,835,264` (`<= 2^79.3426`) banks is `<= 2^126.9773 B`
(`~0.0087%` of `PEAK_BYTES`). Table construction runs in two causally ordered stages (both charged in Row 8, `T_BUILD_ALL <= 2^124.3950`):
(Stage A, pre-Phase-0) global `X`-independent 3-sign `SQ_0..2`, `SQ_M0..M2`, and `BETA_0..2` banks build on `builder_stack`, execute `DSB SY`, and synchronize via `T_SQ_BARRIER <= 2^81.3759` before Phase-0 mining invokes `fe_sqr_f`/`fe_sqr_r`;
(Stage B, post-Phase-0) per-pool `X`-dependent `FAM 0..336` + `X3B` banks build on `builder_stack` (`tbld_qt_lag_pair`, `tbld_qt_lag_single`, `tbld_qt_fe1_192`, `tbld_p1_dir_pp/pm`), execute `DSB SY`, and pass the 7-level completion barrier (`T_BUILD_BARRIER <= 2^91.2585`) before Phase 1 leaf kernels run.
Afterwards banks serve reads purely from local RAM.

**Compact window-base apertures of a reader (`H_ACT_0/1/2`, `Z_TRIG`, `Z_ACT`, `X3B_TRIG`, `X3B_ACT`, `SQ_T0`, `BETA_T0..T2`, `T_FWD_APERTURE`, `K8_AP_A/C`).**
`G`'s decode endpoint holds `POOLREG` (`10b` = `2 B` at `20 TiB`, written once at boot), `17` `K8` 64-bit route latches `latch[320..336]` (`136 B` inside `192-B` `T_LATCH` `[0x0c00...0980, 0x0c00...0a40)` + 7 zero-padded tail words), one active 5-bank `Q_TBL_TOOM3` `(j, bank[0..4], row[0..4])` window-base latch `Z_ACT` (`6 + 5*64 + 39+39+38+38+38 = 518 bits` = `65 B`), one active 3-bank `X3B` `(q, bank[0..2], row[0..2])` latch (`33 B`), one `374-bit` (`47 B`) `(z, s_raw, sgn)` squaring latch (passively wired into all 6 `(bank, row)` windows `SQ_0..2` & `SQ_M0..M2`), three `(bank, row)` `beta`-torus latches (`32 B`), `H_ACT`/`H_LATCH` `(h_d1, h_d2, h_bkt)` (`17 B`), and `B_LATCH` (`12 B`) -- **`344 B` total active local latch state per `G` node** (all initialized to `0` and counted inside `FABRIC_BYTES`). All window-base accesses form destination-local addresses by pure wire concatenation `{base_row, local_offset}` with zero ALU, zero adders, and zero auto-increment. Serving `PE0` in program order (`MaxTrans = 1`):
1. **`K8` `T_LATCH` writes (`FAM 320..336`):** Scalar `STR` or 64-B-aligned `ST64B` at `T_LATCH + {0, 64, 128}` (`0x0c00...0980`, `0x0c00...09c0`, `0x0c00...0a00`) sets `latch[320..336]` (asserting tail words `== 0`).
2. **`FEAT_LS64` `ST64B` passive-wire `(bank, row)` / home-bucket window-base updates (64-byte aligned, Device-nGnRnE local decode, no fabric packet):**
   - `ST64B Xt, [H_ACT_0/1/2]` (`a in {0x7100...0000, 0x7100...1000, 0x7100...2000}`): passively wires `(h_d1, h_d2, h_bkt)` from `(w0..w5)` (`h_bkt = ~p[61:18]`). Illegal offsets or access widths fault (`fabric_delta_checks.py`).
   - `ST64B Xt, [SQ_T0_BASE]` (`a == 0x7400_0000_0000_0000`): latches `(z, s_raw, sgn = w6 & 3 in {0, 1, 3})` and passively wires all 6 `(bank, row)` pairs (3-sign `SQ_1`/`SQ_2`/`SQ_M2` + `SQ_0`/`SQ_M0`/`SQ_M1`, used by `QS_MUL_69/70/75_BR` and `secp_fe.s`, while `SQ_2` layout packs `[SQ_T0+128, v2[0], G34+3904, G34+3712, v2[1..3], G34+320]` (with `G34+3904 < 2^46` as the `QSF` guard)).
   - `ST64B Xt, [BETA_T0_BASE]` (`a == 0x7a00_0000_0000_0000`): passively wires 256-bit `v` into `BETA_0..2`.
   - `ST64B Xt, [X3B_TRIG(q)]` (`a == 0x0a00_0000_0000_0000 + 256*q`, `q in 0..23`): passively wires 256-bit `v` into `(86, 85, 85)` `X3B` banks `0..2`.
   - `ST64B Xt, [Z_TRIG(j)]` (`a == 0x0900_0000_0000_0000 + 256*j`, `j in 0..63`, `EO_INC` issues `st64b x8, [x20]` at `+0` and `st64b x2, [x19]` at `+64`):
     passively wires `g2`-routed Carry-Extended Toom-3 `(q0, q1, q2, q_p1, q_m1)` into active `z_act_j = j` and the 5 `Q_TBL_TOOM3` `(bank, row)` pairs (`W_QT = (96, 100, s100, 100, s68)`, `FAM 2*j`, `2*j+1`, `128+2*j`, `128+2*j+1`, `256+j`).
   - Any scalar write to `Z_TRIG`/`Z_ACT`/`X3B_TRIG`/`X3B_ACT`/`SQ`/`BETA` or out-of-range `T_LATCH` faults (`fabric_delta_checks.py`).
3. **`LD64B` / `LDP` reads:**
   - `LD64B` at `Z_TRIG(j)` (`off == 0`) and `Z_ACT + 256*k + 64*s` (`k in 0..4`, `s in 0..2`) reads active `Q_TBL_TOOM3` bank `k` slice `s` of `z_act_j`.
   - `LD64B` at `X3B_ACT + 64*k` (`k in 0..2`) reads the 3 `X3B` banks for active `q`.
   - `LD64B` at `SQ_T0` (`+0` = fused `SQ_M0||SQ_M1||SQ_M2`, `+64` = `SQ_2` + constants, `+128` = fused `SQ_0||SQ_1`) serves `QS_MUL_69/70/75_BR` in `FWD64_ONE`, `K8_PREP_QS`, `OCTAD_R4`, and `C1BSPLIT_L2` (0 `SQ_TBL` reads in `EO_INC`!), plus `secp_fe.s:SQR_TBL_CORE_H`/`QS_SQR_NC_RAW_H` (3 `LD64B`s per lookup instead of 5).
   - `LD64B` at `BETA_T{k}_BASE` (`k in 0..2`) serves `BETA_TBL_LOOKUP`; `LD64B` from `T_FWD_APERTURE` or `K8_AP_A/C` routes to `K8_01`/`K8_15` `(FAM, POOLREG, latch[FAM])`.

Across all table apertures (2 `Y` values = 128 incidences, live-verified in `bank_checks.py` and `experiment.py`):
- `FWD64_ONE`, `K8_PREP_QS`, `OCTAD_R4`, `QS_MUL_69/70/75_BR`, `L_PAIR_2B_PRES24`, `C1BSPLIT_L2`, and `g2`-Routed Carry-Extended `Q_TBL_TOOM3` execute **`632` route store instructions** (`256` `Z_TRIG` + `320` `SQ_T0` + `48` `X3B` + `8` `K8` `T_LATCH`/`K8_15`) and **`4,200` logical aperture reads** (`768` `Z`, `768` `Z2`, `384` `ZZ2`, `1,920` `SQ` served in `960` physical `LD64B`s via fused 3-`LD64B` `SQ_T0`, `144` `X3B`, `96` `K8_01`, `120` `K8_15`) over 128 incidences (**`T_LOADS_INC = 525/16 = 32.8125`** logical reads/inc).
- Inside `EO_INC`, `Q_TBL_TOOM3` runs **zero `SQ_TBL` reads**: it prepares Toom-3 `(q0, q1, q2, q_p1, q_m1)` directly from `z_even`/`z_odd`, latches all five per-`X_j` `(bank, row)` pairs via one `st64b` at `Z_TRIG(j)`, reads 5 Slice-0 + 5 Slice-1 + 5 Slice-2 `Q_TBL_TOOM3` lines via `Z_TRIG`/`Z_ACT` (3-block even-aligned `x20/x10/x22` ping-pong), folds all 5 4-limb coordinates with unchecked `madd` (`k_madd = 5`), computes the 6D even/odd torus labels via packed 48-B `F_fast` + split `MUL_F128_*` inside 5.0-op `EO_INC_V7_CORE` (`C_neg_8` at writable `G34+3648`, read-only `Y_VIEW`), and emits all 6 leaves directly to `H` via inline `NETK_Z`/`NETK_B0_Z` + `EM_J` (`H_ACT_0/1/2` `ST64B`/`CAS`/`STP`, zero per-leaf `EB` writes).

## 3. Summary of Counted Hardware Actions

| step | performed by | counted as |
|---|---|---|
| latch `(h_d1, h_d2, h_bkt)` into 12-KiB `H_ACT_0/1/2` (`ST64B`) and issue `CAS` + `STP` (`+16`) | `G` (`st64b/cas/cbnz/stp`) | 4 scalar instructions/leaf (`EMIT = 4`) |
| atomic 64-bit compare-and-swap at `H` PoC (`HH_INLINE` `s_0`) or `LDADD #32`/`STADD #-32` at `H_OVF_CUR` | `H` SRAM controller over 22-level 16-ary + 4-port root `axi_mux`/`axi_demux` (`AtopSupport = 1`) | the `cas` / `ldadd` / `stadd` instruction; switches in `FABRIC_BYTES` |
| publish all inline and overflow stores before group-end scan | `G` `dsb sy` (`leaf.s:bwd` epilogue) + 7-level `BARRIER` | counted in `BWD_FIX` and Row 24 |
| set `Z_TRIG` 5-bank `Q_TBL_TOOM3` / `X3B_TRIG` / `K8` `T_LATCH` / `SQ_T0` / `BETA_T0` window-base latch and issue `LD64B`/`LDP` | `G` (`st64b`, `ld64b`, `ldp`) | 1 instruction each (`632` route stores / `4,200` logical bank reads in `3,240` physical `LD64B`s per 128 inc, `T_LOADS_INC = 525/16 = 32.8125`; `5` `BETA_T0` `ST64B` / `15` `LD64B` per `Y` + 3-`LD64B` `SQ_T0` in `yround`/`fe_inv`) |
| decode `(fam, POOLREG, bank, row)`, `X3B`/`SQ`/`BETA` `(bank, row)`, `B_LATCH`, or `H_ACT`/`H_LATCH` `(h_d1, h_d2, h_bkt)` via passive wire concatenation and route packet | `G` blocking single-outstanding decode bridge + 90-bit AXI tree | no instruction; `344 B` total active local latch state (`136 B` `K8` `T_LATCH` + `65 B` `Z_ACT` + `33 B` `X3B` + `47 B` `SQ` + `32 B` `BETA` + `17 B` `H_ACT`/`H_LATCH` + `12 B` `B_LATCH` + `2 B` `POOLREG`) + 4 switches/endpoint in `FABRIC_BYTES` |
| build all `N_T` shared banks (Stage-A pre-Phase-0 global `SQ_0..2`, `SQ_M0..M2`, & `BETA_0..2` + `T_SQ_BARRIER`; Stage-B post-Phase-0 `FAM 0..336` + `X3B` + `T_BUILD_BARRIER`, `XTBLD_PRIV = 0`) | bank processors (`tbld_qt_lag_pair`/`tbld_qt_lag_single`/`tbld_qt_fe1_192`/`tbld_p1_dir_pp/pm`/`tbld_sq_dir`/`tbld_sq2_dir`/`tbld_sq_m0`/`tbld_sq_m2`/`tbld_beta448`) + two-stage barrier trees | counted instructions (Row 8, `T_BUILD_ALL <= 2^124.3950`); `2-MiB` per-`G` `sub_fwd_const` (`1,024 x 2,048 B`) at `G34 + 0x8000000` seeded once in Row 7 (`FWD_CONST_INIT = 2,097,152`) |
