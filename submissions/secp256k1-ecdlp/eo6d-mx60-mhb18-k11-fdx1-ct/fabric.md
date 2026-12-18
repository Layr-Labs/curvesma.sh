# Memory Fabric and Explicit Scalar Services (Direct Lock-Free `G -> H` Flat 64-Bit Analytical Machine)

This document specifies the memory-fabric construction and explicit scalar service
bindings used by this Even/Odd 6D coordinate ring (`MX = 60`, `H = 10` sextic/quartic polynomial batch inversion `Q_0..Q_9` + `R_0..R_29`
with lazy `K6_PREP_HI_LATCH_60` + `BWD_R2_PREFIX` + `K6_PREP_TAIL` `[sp-128]` `ld64b` pointer cache + word-7 `R_PAIR` packing + borrow-free `C1BSPLIT_BDAY` + `C1B_FS_NB_PRE` + `C1BSPLIT_BDAY_TAIL_{HI,LO}` + `K6_LO_PREFIX`/`K6_HI_PREFIX_G` (own-call `FDX_UB` on `inv(Q_h)` w/ schedule-independent 2-branch envelope `M_env` + `10` checked `FDX_B` on `inv_acc` in `PAIR7C`/`PAIR7C_I` w/ 64-B `ld64b` at `[x29,#192..239]`, zero-spill register-reconstructed `SPLIT3_BODY` w/ `20` `SHX_FIX_S3_BLK` + shared `SPLIT3_SLOW_SHARED`), `511.5`-mean-base-insn (2-torus `argmax`) zero-`b` `cbz`-exit fused `EO_INC_BODY`/`EO_INC_B0_NEW` + `EM_D_TO` + `NETK_Z`/`NETK_B0_Z` + `COLD_Z_CORE` (`b0` loop-tail-inlined `NETK_B0_Z` + `COLD_B0_B`, 3-block even-aligned `x20/x10/x22` ping-pong, `(x12, x13)` `-Y` retention, live `(x1, x30)` `(bE0 + bO0)` + `MUL_F128_O2_IP`, `[x29,#0..63]` `st64b x8/x16,[x29]` scratch-line reuse, passive-wire `(bank, row)` window-base `Z_TRIG`/`Z_ACT` `ST64B` 5-bank routing + packed `Z_ACT` Slice-1/Slice-2 pointer lines at `[x29,#3712..#3839]`, single-line `EM_NL` at `[x29,#448]` w/ `x19 = sp - 64`, uniform `Rt = {x2, x6, x22}` `NETS_POS`/`NETS_NEG`, packed 48-B `F_fast` + split 22-insn `MUL_F128` and `k_madd = 5`), quarter-zeroed 173-bit `HH_INLINE` (`HB = 44` at `0x7100...`, `512 TiB` VA / `128 TiB` `[0, 2048)` zeroed for 8-B `CAS` `w2` + unzeroed `[4096, 8192)` for 16-B `STP` `(w3, q)` in every 8-KiB block on `H`, accessed from `G` via compact passive-wire `12-KiB` `H_ACT_0/1/2` `ST64B`/`CAS`/`STP` + local `[x15,#8]` `s_1`-readback, `EMIT = 4`) + 7-insn `SWP` top-bit `and`-masked `HH_OVF` (`HB_OVF = 39` at `0x7000...`, `G = 32`, `16 TiB` VA / `8 TiB` `[0, 4096)` zeroed in every 8-KiB block, mask `0x7000_0fff_ffff_eff0`, `1792x+56` 7-insn `SWP` `ovf_scan`, `OVF_CHAIN_VISIT = 6`, `OVF_VER_FALSE = 8`, `OVF_LS1 = 13`), asymmetric 5-bank joint `ZZ2_W2` (`W_Z = (103, 103, 50)`, `W_Z2 = (102, 102, 52)`, `FAM 0..299`, with zero `BT`/`P1`/`E`/`G`/`F`/`F_W0_PRIV`/`EIS`/`KSEL`/`keys` passes), global zero-multiply `w1[51]`-split middle-`m` `(115, 26, 115)` `31`-insn `SQ_TBL` (w/ 64-PiB `SQ_0..2`/`SQ_M0`/`SQ_M2` & 128-TiB `SQ_M1`, `N_T_SQ2 = 2^67`, accessed via 256-B `SQ_T0` + 64-B `SQ_T1`/`SQ_T2`, also accelerating strictly branchless single-path zero-defect `fe_sqr_r`/`fe_sqr_f`/`SQR_TBL_NC_BODY_H` in `secp_fe.s`), and global 3-window `(86, 85, 85)` 448-bit direct-torus `BETA_TBL` (`21`-insn `ld64b` `BETA_TBL_LOOKUP` via `64-B` window-base `BETA_T0..T2` for `yround` `F_fast` slot synthesis).
It provides compact global read-only squaring windows (`SQ_T0` at
`[0x7400..., +256)` holding `SQ_M2` `LD64B` at `+0`, `16-B` `SQ_M0`/`SQ_M1` `LDP` at `+64`/`+80`, and `SQ_0` `LD64B` at `+192`; `SQ_T1` at `[0x7600..., +64)`; and `SQ_T2` at `[0x7800..., +64)`,
with a `372-bit` (`47 B`) `(z, s_raw)` latch updated atomically via one `ST64B` at `SQ_T0_BASE`), three compact `64-B` global read-only 448-bit `beta`-torus windows (`BETA_T0` at `[0x7a00..., +64)`, `BETA_T1` at `[0x7a20..., +64)`, and `BETA_T2` at `[0x7a40..., +64)`, with dedicated `(bank, row)` window-base latches updated atomically via one `ST64B` at `BETA_T0_BASE`), compact `15-KiB` `Z_TRIG` (`60 x 256 B` at `[0x0900..., 0x0900...3c00)`) + `1,280-B` `Z_ACT` (`5 x 256 B` at `[0x0900...4000, 0x0900...4500)`) window-base apertures targeting all `300` per-pool `Z_0/1`, `Z2_0/1`, and joint `ZZ2_W2` families (`FAM 0..299`), the relay-free `G -> H`
atomic architecture (`N_REL = 0`, compact `12-KiB` passive-wire `H_ACT_0/1/2` `ST64B` + `16-B` Phase-0 `H_LATCH` `STP` + 128-byte `K6` `T_LATCH` `STP`/`ST64B`,
64-bit `CAS` into quarter-zeroed `HH_INLINE` `512 TiB` VA / `128 TiB` zeroed + `HH_OVF` `16 TiB` VA / `8 TiB` zeroed per `H`, 64-bit `LDADD #32` into
`H_OVF_CUR`), `271 B` total active local route/window-base latch state on `G` (`96 B` `K6` `T_LATCH` for `FAM 300..311` at `0x0c00...09c0`, `65 B` active 5-bank `Z_ACT` `(j, bank[0..4], row[0..4])`, `47 B` `SQ` `(z, s_raw)` latch, `32 B` `BETA_0..2`, `17 B` `H_ACT`/`H_LATCH` `(h_d1, h_d2, h_bkt)`, `12 B` `B_LATCH`, `2 B` `POOLREG`), and 12 x 64-PiB joint-packed `K = 6` banks
(`FAM 300..311`: 7-bank `K6_32` `FAM 300..306` 2,048-B 40-col rows at `R = 45`, 5-bank `K6_8` `FAM 307..311` 512-B 10-col rows at `R = 47`).

Every payload transfer, route-register update, atomic memory operation, software dispatch,
command, acknowledgement, and wait is executed by a counted scalar AArch64 instruction.
No memory write waits for software `RET`; bus responses acknowledge only the underlying
memory, atomic, or register transaction.

## 1. Local 64-Bit Flat Address Spaces and 90-Bit Shared Fabric Routing

Each processor accesses a uniform 64-bit flat analytical local address space `[0, 2^64)`
(disclosed as an analytical machine convention in `proof.md` Section 2, with only
explicitly backed regions counted in `PEAK_BYTES <= 2^140.466084 B < 2^142 B`). A CPU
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
- `N_T = 2,834,360,675,993,913,896,468,480` (`<= 2^81.2293`) shared table banks (Section 2.3):
  `N_T_Z128 = 120 * 2^73` (`<= 2^79.9069`) 128-TiB `Z_0` & `Z_1` banks,
  `N_T_Z64 = 180 * 2^73` (`<= 2^80.4919`) 64-TiB `Z2_0`, `Z2_1`, & joint `ZZ2_W2` banks,
  `N_T_64P = 645,636,042,579,834,306,560` (`<= 2^69.1293`) 64-PiB joint-packed `K6_32`/`K6_8` banks,
  `N_T_SQ0 = 2^65` 64-PiB global `SQ_0` banks,
  `N_T_SQ1 = 2^65` 64-PiB global `SQ_1` banks,
  `N_T_SQ2 = 2^67` 64-PiB global `w1[51]`-split `SQ_2` banks,
  `N_T_SQM0 = 2^46` 64-PiB global `SQ_M0` banks,
  `N_T_SQM1 = 2^51` 128-TiB global `SQ_M1` banks,
  `N_T_SQM2 = 2^66` 64-PiB global `SQ_M2` banks, and
  `N_T_BETA = 2^41 = 2,199,023,255,552` 4-PiB global 448-bit `BETA_0`/`BETA_1`/`BETA_2` banks (`N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`).

All `B` and `T` endpoints occupy pairwise-disjoint slices of the 88-bit index space under
role code `B = 3` (`< 2^88`, verified by `certificate.py: c_t_bank_field`):
- Archive banks `B`: `[0, 2^68)` via `(owner_sub63 << 5) | bank5`, where `owner_sub63 = (y_tag54 << 9) | (c & 0x1ff)` (`y_tag54 = (s_hi44 << 10) | sub10`).
- Global `SQ_0`, `SQ_1`, and `w1[51]`-split `SQ_2` 64-PiB squaring banks (pool-independent, `bank < 2^65, 2^65, 2^67`):
  `[2^70, 2^70 + 4 * 2^66)` via `(1 << 70) | (0 << 66) | bank` (`SQ_0`), `(1 << 70) | (1 << 66) | bank` (`SQ_1`), and `(1 << 70) | (2 << 66) | bank` (`SQ_2`, occupying `[2^70 + 2*2^66, 2^70 + 4*2^66)`).
- Global `BETA_0`, `BETA_1`, and `BETA_2` 448-bit `beta`-torus banks (pool-independent, `win in {0, 1, 2}`, `bank < 2^40` for `win = 0`, `bank < 2^39` for `win in {1, 2}`):
  `[2^70 + 4 * 2^66, 2^70 + 5 * 2^66)` via `(1 << 70) | (4 << 66) | (win << 40) | bank` (`< 2^71`).
- Global `SQ_M0` (`bank < 2^46`), `SQ_M1` (`bank < 2^51`), and `SQ_M2` (`bank < 2^66`) middle-`m` banks (pool-independent):
  `[2^70 + 5 * 2^66, 2^70 + 8 * 2^66)` via `(1 << 70) | ((5 + j) << 66) | bank` for `j in {0, 1, 2}` (`< 2^71`).
- Per-pool 12-FAM joint-packed `K = 6` tables `K6_32` (`FAM 300..306`, `bank < 2^57`) and `K6_8` (`FAM 307..311`, `bank < 2^56`; 12 sub-families `sf = fam - 300 in 0..11`, `pool < 2^9`, `bank < 2^57`):
  `[2^71, 2^71 + 12 * 2^66)` via `(1 << 71) | (sf << 66) | (pool << 57) | bank` (`< 2^73 < 2^74`).
- Per-pool 5-bank `Z_0/1`, `Z2_0/1`, and joint `ZZ2_W2` (`300` sub-families: `idx = 1 + fam in 1..300`, `FAM 0..299`;
  `pool < 2^9`, `L < 2^64`): `[2^74, 301 * 2^74)` via `(idx << 74) | (pool << 64) | L` (`< 2^83 < 2^88`).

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
per-switch state is at most `22 KiB < 64 KiB`. For `E = ALLN + N_BANK + N_T + 1 = 2^88 + 2^58 + 2^68 + N_T + 1 ≈ 1.0092 * 2^88`
physical endpoints, a full padded 90-bit tree (22 16-ary levels + 4-port root) has
`2*(1 + 4*(16^22 - 1)/15) ≈ 0.5333 * 2^88 < 4*E` internal switches (`> 7.5x` headroom);
reserving 4 switches of `64 KiB` plus `1 MiB` of bridge/control state per endpoint is
strictly conservative and totals `FABRIC_BYTES <= 2^108.3351 B`, included inside
`PEAK_BYTES <= 2^140.466084 B < 2^142 B`.

## 2. Endpoint Decode, Direct Lock-Free `G -> H` Atomics, and Table Aperture

### 2.1 Direct Lock-Free `G -> H` Leaf Delivery (`12-KiB` `H_ACT_0/1/2` `ST64B` + `CAS` + `16-B` `H_LATCH` + `LDADD`)

Each generator `G` has local MMIO latch blocks and remote decode apertures mapped
into its flat 64-bit space (`certificate.py: SERVICE_ALIASES`, 20 aliases checked disjoint from all
7 backed `G` RAM regions, 27 disjoint intervals on `G`):

| `G` aperture | Address interval (half-open) | Width | Semantics |
|---|---|---|---|
| `K6_AP_A` | `[0x0100_0000_0000_0000, 0x0800_0000_0000_0000)` | 448 PiB | 7 contiguous 64-PiB sub-apertures for `K6_32` (`FAM 302..306`) and `K6_8` (`FAM 307, 311`) |
| `Z_TRIG_APERTURE` | `[0x0900_0000_0000_0000, 0x0900_0000_0000_3c00)` | 15 KiB | `60 x 256 B` trigger window (`Z_TRIG(j) = 0x0900... + 256*j`, `j in 0..59`); `ST64B` at `Z_TRIG(j)` passively wires all 512 bits of `(w0..w7)` into the active 5-bank `(j, bank[0..4], row[0..4])` window-base latch (`65 B`) for `(Z_0, Z_1, ZZ2_W2, Z2_0, Z2_1)` (`FAM 2*j, 2*j+1, 240+j, 120+2*j, 120+2*j+1`); `LD64B` at `Z_TRIG(j)` asserts active `j` and reads `k = 0` (`Z_0(j)`) slice `0` at destination-local address `Z_AP_LO + (2*j << 47) + (row[0] << 8)` by pure wire concatenation (same base-window primitive as `B_LATCH -> YVIEW`) |
| `Z_ACT_APERTURE` | `[0x0900_0000_0000_4000, 0x0900_0000_0000_4500)` | 1,280 B | `5 x 256 B` active read window (`Z_ACT + 256*k + 64*s`, `k in 0..4`, `s in 0..2`); `LD64B` reads active bank `k` of latched `j` at destination-local address `sub_base(fam_k) + (row[k] << 8) + 64*s` (pure wire concatenation, zero ALU; `s = 3` and writes fault) |
| `H_LATCH` | `[0x0c00_0000_0000_0000, 0x0c00_0000_0000_0010)` | 16 B | Two 8-B MMIO register aliases (used by Phase-0 `xemit_ovf`): `+0` sets `h_d1 = w >> 20`; `+8` sets `h_d2 = w >> 20` |
| `T_LATCH` | `[0x0c00_0000_0000_09c0, 0x0c00_0000_0000_0a40)` | 128 B | 12 8-B MMIO direct-write aliases for `K6` (`FAM 300..311` at `+0..+95`, 64-B aligned) plus 4 zero-padded tail words (`+96..+127`, asserted `0` on `ST64B`) |
| `B_LATCH` | `[0x0c00_0000_0000_0a40, 0x0c00_0000_0000_0a50)` | 16 B | Two 8-B MMIO local archive route registers: `+0` `owner_sub = (y_tag << 9) | (c & 0x1ff)` (`63b`), `+8` `bank_slot = (bank << 26) | slot` (`32b`), decoding uniquely to 68-bit role-`B` bank `(owner_sub << 5) | bank in [0, 2^68)` and slot `slot in [0, 2^26)` targeting `B_DATA[slot]` at `YVIEW` (`38 TiB`) and `B_META[slot]` at `B_META_AP` |
| `B_META_AP` | `[0x0c00_0000_0000_0a80, 0x0c00_0000_0000_0a90)` | 16 B | Forwards AXI5 `LDADD #1` (`+0` `B_META[slot].cur`) and `LDP` (`+0..+15` `(cur, tag)`) to latched archive bank `b_bank_route` |
| `K6_AP_C` | `[0x0d00_0000_0000_0000, 0x1000_0000_0000_0000)` | 192 PiB | 3 contiguous 64-PiB sub-apertures for `K6_8` (`FAM 308..310`) |
| `H_ACT_APERTURE` | `[0x7100_0000_0000_0000, 0x7100_0000_0000_3000)` | 12 KiB | Compact passive-wire home/bucket window (`H_ACT_0/1/2` at `+0/+0x1000/+0x2000`): `ST64B` at `H_ACT_0/1/2` passively wires `(h_d1, h_d2, h_bkt)` (`132b` = `17 B`, zero ALU) from `(w0..w5)`; `CAS` at `H_ACT_0` forwards to home `(h_d1, h_d2)` at wire-concatenated `s_0 = 0x7100... \| (h_bkt[43:8] << 13) \| (h_bkt[7:0] << 3)` in zeroed `[0, 2048)`; `STP` at `H_ACT_0 + 16` (`+16`=`w3`, `+24`=`q`) forwards `(w3, q)` to `s_1 = 0x7100... \| (h_bkt[43:8] << 13) \| 0x1000 \| (h_bkt[7:0] << 4)` in unzeroed `[4096, 8192)`; local `LDR` at `H_ACT_0 + 8` reads back `s_1` with zero fabric traffic |
| `H_OVF_CUR_APERTURE` | `[0x7200_0000_0000_0000, 0x7200_0000_0000_1000)` | 4 KiB | Forwards `LDADD #32` / `STADD #-32` to home `(h_d1, h_d2)` at `H_OVF_CUR` (`0x7200_0000_0000_0000`) |
| `H_OVF_BUF_APERTURE` | `[0xfff8_0000_0000_0000, 2^64)` | 2 PiB | Forwards `STP` at offset `off` to home `(h_d1, h_d2)` at `R2_OVERFLOW + off` (`CAP_H = 2^46 - 1` usable + 32-B sink slot at `0xffff_ffff_ffff_ffe0`) |
| `SQ_T0_APERTURE` | `[0x7400_0000_0000_0000, 0x7400_0000_0000_0100)` | 256 B | Global `SQ_M2` (`+0..+63`, w0 = `SQ_T0_BASE+192`), `SQ_M0` (`+64..+79` 16-B `LDP`), `SQ_M1` (`+80..+95` 16-B `LDP`), and `SQ_0` (`+192..+255`, w4 = `SQ_T1_BASE`, w7 = `SQ_T2_BASE`) single-row windows: `ST64B` at `SQ_T0_BASE` passively latches `(w0..w5) = (z, s_raw)` (`372b` = `47 B`, with `w1[51]` selecting the `SQ_2` half) into the 6 `(bank, row)` pairs for `SQ_0..2` and `SQ_M0..M2` |
| `SQ_T1_APERTURE` | `[0x7600_0000_0000_0000, 0x7600_0000_0000_0040)` | 64 B | Global `SQ_1` single-row window (`LD64B` reads `SQ_1` row `row_sq1` at destination-local address `SQ_T1_BASE + (row_sq1 << 6)`) |
| `SQ_T2_APERTURE` | `[0x7800_0000_0000_0000, 0x7800_0000_0000_0040)` | 64 B | Global `w1[51]`-split `SQ_2` single-row window (`LD64B` reads `SQ_2` row `row_sq2` from bank `{w1[51], w5[51:0], w4[63:50]}` at destination-local address `SQ_T2_BASE + (row_sq2 << 6)`, words 6..7 `G34_SCRATCH_K6+384/+3712`) |
| `BETA_T0_APERTURE` | `[0x7a00_0000_0000_0000, 0x7a00_0000_0000_0040)` | 64 B | Global `BETA_0` single-row 448-bit window (`ST64B` at `BETA_T0_BASE` passively wires 256-bit `v = (w0..w3)` into `(bank_beta0..2, row_beta0..2)` for `(86, 85, 85)` windows; `LD64B` reads 7-limb `T_0[v[85:0]]` at destination-local address `BETA_T0_BASE + (row_beta0 << 6)`) |
| `BETA_T1_APERTURE` | `[0x7a20_0000_0000_0000, 0x7a20_0000_0000_0040)` | 64 B | Global `BETA_1` single-row 448-bit window (`LD64B` reads 7-limb `T_1[v[170:86]]` at destination-local address `BETA_T1_BASE + (row_beta1 << 6)`) |
| `BETA_T2_APERTURE` | `[0x7a40_0000_0000_0000, 0x7a40_0000_0000_0040)` | 64 B | Global `BETA_2` single-row 448-bit window (`LD64B` reads 7-limb `T_2[v[255:171]]` at destination-local address `BETA_T2_BASE + (row_beta2 << 6)`) |
| `T_FWD_APERTURE` | `[0xf800_0000_0000_0000, 0xfa00_0000_0000_0000)` | 128 PiB | 2 contiguous 64-PiB sub-apertures for `K6_32` W0/W1 (`FAM 300..301`) |

**Per-initiator latch registers (explicit analytical machine premise).** `G`'s decode endpoint
holds one private 132-bit home/bucket route latch `(h_d1[43:0], h_d2[43:0], h_bkt[43:0])` (17 bytes, counted in
`FABRIC_BYTES`), updated locally with zero fabric traffic either via `ST64B` to the compact `12-KiB`
passive-wire `H_ACT_APERTURE` (`H_ACT_0/1/2` at `0x7100...0000/+0x1000/+0x2000` in `EM_J`/`LJ0C`/`SLH`/`SLV`,
wiring `(h_d1, h_d2, p)` from `(w2>>20, w4>>20, w5)` on `H_ACT_0`, `(w4>>20, (~w1)>>20, w0)` on `H_ACT_1`,
and `((~w1)>>20, w2>>20, w3)` on `H_ACT_2`, with `h_bkt = ~p[61:18]` — zero ALU, pure wire slicing and bitwise inversion)
or via 16-byte `H_LATCH` `STP` (`stp x15, x14, [x20]` at `0x0c00...0000` in Phase-0 `xemit_ovf`, setting `h_d1 = w0 >> 20`, `h_d2 = w1 >> 20`). Under the blocking in-order bridge premise above, each `ST64B` or `STP` updates the local latch before the next instruction issues — working identically even when `STP` retires as
two sequential 64-bit local stores — and
every subsequent remote `CAS`/`STP`/`LDADD`/`STADD` captures its route and bucket wire concatenations `s_0 = 0x7100_0000_0000_0000 | (h_bkt[43:8] << 13) | (h_bkt[7:0] << 3)` (`CAS` at `H_ACT_0`) and `s_1 = 0x7100_0000_0000_0000 | (h_bkt[43:8] << 13) | 0x1000 | (h_bkt[7:0] << 4)` (`STP` at `H_ACT_0 + 16`) on issue and completes
at the destination home's PoC before `dsb sy` and the group-end `BARRIER`. In fused `bwd` (`EO_INC` + `NETK_Z`/`NETK_B0_Z`),
a single `ld64b x14, [x11]` (`EM_NL` at `x29 + 448`, `x11` from `Y_VIEW[632]`) loads `[H_ACT_1, H_ACT_0, w2|1, w3, 0, sp-64, H_ACT_2, x29+320]` directly into `x14..x21` (`x14 = H_ACT_1`, `x15 = H_ACT_0`, `x16 = w2|1`, `x17 = w3`, `x18 = 0`, `x19 = sp-64`, `x20 = H_ACT_2`, `x21 = x29+320`; `x19` is never clobbered by 64-bit `CAS` or `HH_H`), `(x1, x30)` holds live `(bE0 + bO0)` across Slice 2, and `[H_OVF_CUR, #32]` sits at
`[x29, #240..#255]` for `EM_J`'s cold path `hh*`, freeing `(x12, x13)` to retain `-Y`'s `E_E - E_O` across the `+Y` half of `NETK_Z`/`NETK_B0_Z`.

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
   — bit 0 is unused in j-free ordinary records, so `x16 != 0` even at `g = 0, k = 1`,
   while **bit 61 = bit 44 of `k - 1` (`w2[61:17]`, bits `[63:62] = 0`) is 100% preserved** so `k = 1` and `k = 2^44 + 1`
   stay distinct!). The bridge translates `CAS` at `H_ACT_0` to an AXI5 `AtomicCompare`
   (`AWATOP = 6'b110001`, 8-byte compare + 8-byte swap payload on `W`, 8-byte old value
   returned on `R`) routed via tag `(role=H=2, idx=(h_d1<<44)|h_d2)` to `H`'s local SRAM
   controller at wire-concatenated address `s_0 = 0x7100_0000_0000_0000 | (h_bkt[43:8] << 13) | (h_bkt[7:0] << 3)`, which executes the compare-and-swap atomically at `H`'s Point of Coherence
   (PoC) and returns the previous `o0` into `x18` (leaving `x19 = sp - 64` untouched).
3. `cbnz x18, hh\@` (1 instruction):
   - **Empty bucket (`o0 == 0`, CAS winner, `> 99.9%` of leaves):** every ordinary writer sets bit 0 of `w2` to `1`, so `o0 != 0` iff the slot was claimed. `G` executes `stp x17, \q, [x15, #16]` (1 instruction; or deferred at `\tgt` in `EM_D_TO`; even when retired as two 64-bit stores `+16` and `+24`, the bridge routes `+16` to `s_1` and `+24` to `s_1 + 8`) to store `(w3, q)` into the paired unzeroed `[4096, 8192)` half `[s_1, s_1 + 8]` strictly write-before-read across all `2^44` buckets (zero danger zone!).
   - **Occupied bucket (`o0 != 0`, CAS loser, cold path `hh*` via `HH_H`/`HH_HL`: `+5/+6/+7` normal across `2,160` handlers — `202` at `+5`, `1,838` at `+6`, `120` `hhrp0_*` at `+7` — plus `+1` sat):**
     `G` loads `ldp x28, \t2, [x29, #240]` (`x28 = 0x7200_0000_0000_0000` `H_OVF_CUR` and `\t2 = #32` 32-byte slot
     stride, seeded once by `xframe_init`), executes `ldadd \t2, x18, [x28]` (AXI5 `AtomicLoad`, `AWATOP = 6'b100000`,
     `ADD`), atomically returning the previous cursor in `x18` and advancing `H_OVF_CUR` by 32
     at `H`'s PoC, tests bit 63 in 1 instruction via `tbz x18, #63, hdrop\@`, and reads back the exact 64-bit wire-concatenated payload address `s_1` locally via `ldr \t2, [x15, #8]` (zero fabric traffic, pure local latch wire readback):
     if bit 63 is `1` (`x18 in [0xfff8_0000_0000_0000, 0xffff_ffff_ffff_ffe0]`), `G` writes `stp x16, x17, [x18]` and
     `stp \q, \t2, [x18, #16]` (storing the exact 16-B-aligned `HH_INLINE` payload VA `s_1` in word 3) into its exclusively allocated 32-byte slot (the final slot `0xffff_ffff_ffff_ffe0` is the mapped 32-byte sink slot whose `ldadd #32` wraps `H_OVF_CUR` to `0`);
     if bit 63 is `0` (saturated, wrapped past `2^64` into `[0, 2^63)`), `G` writes **nothing** to `R2_OVERFLOW` and
     executes `str xzr, [x28]; dsb sy` (clamping `H_OVF_CUR` back to `0` globally before `G` can issue another `LDADD`) before branching to `he_*`. Across `COLD_A1` (before `bwd` in `.text`), `COLD_MID` (between `E60_HOT_A` and `E60_HOT_B`), and `COLD_B2` (directly in `.text` after `bwd_done`, unifying `COLD_Z_CORE` and `COLD_PAIR_*` so every `cbz`/`cbnz`/`b.cond` stays within `+-1 MiB` across the full linked binary), each of the `120` incidences in `2x E60` (`e0a..e59a`, `e0b..e59b`) defines 18 named handlers (`HH_H` `7` insns restoring `x18` via `mov x18, #0`, zero memory load; `HH_HL` `6` insns on Leaf 6 omitting dead zero-restore; `2,160` handlers total, zero uncovered fallback `b hd*` sites) that fall directly into isomorphic cold continuations of the remaining leaves (all `18/18` across all `120` incidences, plus `21` inline `9`-insn `BWD_LOOP_TAIL_EXIT` epilogues alongside `1` shared `bwd_done` = `22` `9`-insn epilogues total), merging into `.text` at long-range `b`/`b.hs`/`b.lo`/`b.ne` (giving exact iterative 3-color DFS 2-pass DAG-proved pure-1D `PJ_BASE = 4/3` and purely-1D-safe cross-group max `H_HIT_DELTA_CROSS = 6479/1080` + `H_HIT_CROSS_BND <= 2^111.2641`, with worst-case `H_HIT_DELTA = 7` on same-group pairs and `W_DET_MAX`). Phase 0 `xemit_ovf` uses the 16-byte `H_LATCH`
     `STP`, `tbz x18, #63, 3f`, and `str xzr, [x19]; dsb sy` saturation clamp while still writing 171-bit `(q, p)` for `ovf_scan_p0`.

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
`16,384` bytes via `add #0x4000`, holding all `60 * 256 = 15,360` bytes per `MX = 60` request and preserving the raw tagged `w2`, including bit 0
and bit 61 = bit 44 of `k - 1` (`w2[61:17]`), which `G`'s request server masks with `~1` on decode; `REQPUT_P0`
likewise packs raw `(w2, w3)` with bit 63 masked on decode and advances `reply_va` by `1,536` bytes),
and extracts the 58-bit `G_id` directly via `ubfx` (ordinary: `32*c + m`; mining: `w2[57:0]`).
On `G`, `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into the 64-byte `REQ_64B` slot, and
`sendh_from_req` (falling through into `sendh`) loads `H_lo, H_hi, reply_va` directly from that
queued `REQ_64B` slot `[x10]` in AArch64 assembly to send the 480 reply messages (`15,360` B,
ordinary `MX = 60`, inside the `16,384`-B reply slot) or 1 canonical `A(X)` message (mining) back to `H` using the 90-bit role-`H`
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

The `Y` staging and archive layer uses `M_G = 32`, `N_CLUST = 2^53` (44 owner-slice bits + 9 low cluster
bits), `SUB_BITS = 10` (`N_SUB = 1,024` sub-banks per cluster, `K_S = 54`, `N_BANK = 2^68`), `G_GROUPS = 155,000`, `G_EXP = 24` (`m_g = floor(Q1GD * (g/155000)^(24/32))`, `Q1GD = 13,312,000,000,000`, `q_g in [64,412,956, 1,704,097,876]`,
giving `LO_RUN >= 0.999996291997`), and `32` archive banks
per sub-cluster owner (`bank = r >> 26`, `slot = r & (2^26 - 1)`, `<= 26` active banks of `32`). Each archive bank `B`
backs `8 EiB` of `4,096-B` `Y` records (`B_DATA = [0, 2^63)`) plus its four metadata/control regions (`B_META`, `B_INBOX`, `B_CTRL`, `B_CODE_GENERIC` at `2^63 + ...`,
`9,223,372,039,059,931,136 B/bank`).

Updates for `MX = 60`, `K = 6` (`H = 10`) batching, the Even/Odd 6D ring, and fused `bwd+EM_J`:
- **90-bit role-`B` command routes (`ystage.s`):** specialized archive commands set
  `role B = 3` at bit 24 of `dest_hi` (`orr x2, ..., #0x3000000`, matching `generic.s`'s
  `lsr x4, x3, #26`), with `yboot_bank` validating 68-bit bank IDs `[0, 2^68)` and `ybank_sweep` sweeping all `2^63` sub-cluster owners.
- **Direct lock-free `G -> B` (`yalloc_b`) + sub-banked single-`fe_inv` direct `B -> YVIEW` (`yowner_round`/`yaccept_scalar`/`yconsume`/`ychunk`) over 4-page `16-KiB` ERG-isolated control blocks (`ystage.s`, `ytransport.s`, `archive_check.py`):**
  Every generator `G` maps `B_LATCH` (`[0x0c00...0a40, 0x0c00...0a50)`, 16 B) and `B_META_AP` (`[0x0c00...0a80, 0x0c00...0a90)`, 16 B) alongside `YVIEW` (`38 TiB`, `2^37 B`). In `ybank_begin` (`4*n + 11` insns), bank `B` initializes `B_META[slot].cur = 2^63 - 2^25 = 0x7fff_ffff_fe00_0000` and `B_META[slot].tag = valid | k`. During `WORDS`, after computing `A = y_Y^2` and `b^3 = A - 7`, `G` executes inlined `YALLOC_B_BODY` (`23` insns, preserving `x4, x10..x13, x19..x30, sp`): `YALLOC_B_BODY` runs `dsb sy`, writes `(owner_sub = (y_tag << 9) | (c & 0x1ff), bank_slot = (bank << 26) | slot)` to `B_LATCH` (`y_tag = b^3[255:202]`), executes AXI5 `LDADD #1` on `B_META_AP` (`B_META[slot].cur`), branchlessly clamps bit-63 saturation (`cur >= 2^63`) to `G_YDROP` (`G34 + 0x7210000`, `4,096 B`), stamps `w3` at `[x8, #1568]`, and increments `u`. **Unconditional wrap-free proof:** at most `2^44` clusters share `c' & 0x1ff`, so total `LDADD #1` increments into any slot are `<= 2^44 * 524,271 = 9.22307e18 < 2^63 = 9.22337e18`; `cur` can never wrap `2^64`, so bit 63 remains `1` on every post-cap increment. `WORDS` writes all 38 live `Y_VIEW` lines directly into `[x8]` (incl. `C7` `[0..63]` `sp`-pointer line, `A(Y)`+`x29+256` at `[64..127]`, `sp+448`/`x29+448` self-pointers at `[512]`/`[632]`, `5x` `A^6`, and inline `EXPAND_K6_INPLACE`), with zero local `YR`/`YQ_YVIEW` staging RAM and zero per-`Y` copies. **Strict write-before-read invariant (`B_DATA` unzeroed):** `ybank_begin` leaves `B_DATA` payload unzeroed because `WORDS` writes every live word read by `fwd` and `bwd` (`[0..63]` `sp`-pointer line, `[64..127]` `A(Y)`+zero+`x29+256`+zero, `[128..639]` `F_fast`+`sp+448`/`x29+448`+zero pads, `[768..1407]`/`[1408..2559]` `5x A^6`/`K6_32`/`K6_8`+pad/`A^4`/`id_word`/15-block `R_PAIR` K6 pointers & tags); all unreferenced offsets (`[640..767]`, `[2560..4095]`) are never read by any production kernel (no `yboot_yzero` pass exists; only the 3 unused tail words `[1576..1599]` of the 64-B `[1536..1599]` `ld64b` line are loaded and discarded without effect), verified end-to-end by executing `t_words -> fwd -> fe_inv -> bwd` on two distinct poison patterns (`0xDEADBEEFCAFEBABE` and `0x5A5A5A5A5A5A5A5A`) with a strict write-before-read memory trap (`bank_checks.py`, bit-identical `720/720` exact EC leaves). After `yproduce_group` runs `dsb sy` and passes the group barrier, `yowner_round` and `yaccept_scalar` forward `(owner_sub_base, bank_slot, k)` over 4-page `16-KiB` per-flag 2-KiB ERG-isolated control blocks (`member_offer`, `command_source`, `archive_control`: Page 0 `ERG 0` outbound/`ACK +16` & `ERG 1` `READY +2048`/`return_route +2080`; Page 1 `ERG 2` `CMDCTRL +4096`/`CMD_READY +4120` & `ERG 3` `DRIVER_FLAG +6144`; Page 2 Normal `2,048-B` staging buffer; Page 3 Device-nGnRnE doorbells `+12288..+12304`) to `yconsume`/`ychunk`, where a 5-insn `yconsume` entry filter skips slices with `s_hi < 2^33` (`NODES_ACT = (2047/2048)*NODES`, `EPS_SLICE_HI <= 2^-11 + 2^-114`), and active clusters sweep all `1,024` sub-banks directly through sealed read-only `YVIEW` (`38 TiB`), verifies `B_META_AP` `tag == valid | k`, caps total round arrivals at `B_CAP = 2^25 - 1`, closes chunks before overflowing `CH = 2^21` (`#chunks <= 1 + 2*floor(T/(CH+1)) <= 31`, `E[#chunks] <= 1.499984 < 2 = CHK`), stores per-sub-slice `Q_ACC[sub]` downward from odd `2-GiB` anchor `42 TiB + (2*sub + 1)*2 GiB` inside its disjoint `4-GiB` slot `[42 TiB + 4*sub GiB, 42 TiB + 4*(sub + 1) GiB)` of `4-TiB` `EB = [42 TiB, 46 TiB)` (`<= 640 * 2^21 = 1,342,177,280 B = 1.25 GiB < 2 GiB`, keeping bit 31 = `0` on `[anchor - 640*take, anchor)` and `1` at `anchor` for exact `tbnz x3,#31` exit, `0.75 GiB` below + `2 GiB` above guard slack), reads `sub_fwd_const` (`G34 + 0x8000000`, `2 MiB`, `1,024 x 2,048 B` holding `+0..+319` 10 sextic `Q_0..Q_9` + `+320..+1279` 30 quartic `R_0..R_29` constants per sub-slice) and `sub_meta` (`G34 + 0x8200000`, `16 KiB`), runs ONE `fe_inv` per chunk, reloads each populated sub-slice's 30 quartic `R_q` constants (`960 B`) into `G34_SCRATCH_K6 + 2432` via 15 `ld64b`/`st64b` pairs before calling `bwd`, and unwinds `bwd` in LIFO order (`card54_y = 64 * cd(q, M_G)`, `Y_TRANSPORT = 0`, `SUB_OVERHEAD = FB_FIX + 197 = 257`, `CHUNK_FIXED = 14,333`, verified end-to-end across two populated sub-slices in `bank_checks.py`, `archive_check.py`, and `experiment.py`).
- **Fused zero-`b` `cbz`-exit `bwd` and `xframe_init` (`pointer_init.s`, `ytransport.s`, `leaf.s`):** `EO_INC_BODY`
  fuses `NETK_Z`/`NETK_B0_Z` + `EM_J`/`EM_D_TO` (`H_ACT_0/1/2` `ST64B`/`CAS` + `cbz x18, \tgt; b \zlbl` + deferred `stp x17, \q, [x15, #16]` at `rep0_*`/`rem0_*`/`rem1_*`) + `40` `c1b_fix_*` + `20` `SHX_FIX_S3_BLK` (`FIX_EXTRA[SHX] = 18`) + shared `SPLIT3_SLOW_SHARED` + `0` `fs_bor_*` (`P_FS_BORROW = 0`) with symmetric `+-1 MiB` 3-zone `.text` handlers (`COLD_Z_CORE`, `22` `9`-insn `bwd_done` epilogues: `21` inline + `1` shared) directly inside `2x`-unrolled `bwd` (`E120` = `2x E60` + `37`-insn `BWD_R2_PREFIX` w/ `k6prep_r2_fix`, `x0 = C0`), reusing `[x29, #0..63]`, loading all 7 `sp`-pointers once per `Y` via `sub x4, sp, #128; ld64b x6, [x4]` in `K6_PREP_TAIL` into `[x29, #384..#447]` + Slice-1 (`[x29, #3712]`) & Slice-2 (`[x29, #3776]`) lines + `EM_NL[5] = sp - 64` at `[x29, #488]` for 3-block even-aligned `x20/x10/x22` ping-pong (`1` `ld64b x20,[x18]` using `SQ_2` w6/w7 `x18=x29+384`, `x19=x29+3712` in `EO_INC_BODY_CORE_POST`), running borrow-free `C1BSPLIT_BDAY` + `C1B_FS_NB_PRE` + `C1BSPLIT_BDAY_TAIL_{HI,LO}` (packing 3 unused words via `st64b x12,[x25]`, `ld64b x20,[x19]`/`[x14]` with persistent `x21=x29+320` across ODD `EO_INC`) and `R_PAIR` word-7 (`ld64b x8,[x27]`), merging all 20 `PAIR7C`/`PAIR7C_I` calls (using own-call `FDX_UB` on `inv(Q_h)` with schedule-independent 2-branch envelope `M_env` + `10` checked `FDX_B` on `inv_acc` under 8-regime Lemma V) with 64-B-aligned `ld64b` `K6_PREP_HI_LATCH_60` at `[x29, #192..239]`, executing zero-spill register-reconstructed `SPLIT3_BODY` (`230` insns fast, preserving `x1` without stack spills), retaining `-Y`'s `(E_E - E_O)` in `(x12, x13)` and keeping `(bE0 + bO0)` live in `(x1, x30)` across Slice 2 via in-place `MUL_F128_O2_IP` with zero per-leaf `EB` writes. One-time `pointer_init.s:xframe_init` (`731` dynamic insns once per `G` node, `85` static insns) seeds `[H_OVF_CUR, #32]` at `[x29, #240]`, single-line `EM_NL` (`[x29,#448]`, `[H_ACT_1, H_ACT_0, w2|1, w3, 0, sp-64, H_ACT_2, x29+320]`), the 30 `C1BSPLIT` descriptor lines `[+512 + 64*q + 0/8/56]`, the 60 x 64-B per-`X_j` clean aperture lines (`[SQ_T0_BASE, SQ_T2_BASE, Z_TRIG(j), Z_ACT+256..1024, SQ_T1_BASE]`), and the two shared 64-B `Z_ACT` Slice-1/Slice-2 pointer lines at `G34_SCRATCH_K6 + 3712` and `+ 3776` (with `w7 = x29` self-reload in Slice 2), while `sub_fwd_const` sits at `G34 + 0x8000000` (`1,024 x 2,048 B = 2 MiB`, `FWD_CONST_INIT = 2,097,152`). Exhaustive iterative 3-color DFS `2 x 4^720`-path miss + `2,160`-handler cold single-leaf hit DAG induction proves `BWD_BASE_2Y = 78,829`, `BWD_BASE_1Y = 39,416` (`BWD_INC_BASE = BWD_INC = 78829/120`, `BWD_FIX = 32`, `FB_FIX = 60`, pure 1D `PJ_BASE = 4/3` across all `720/720` leaves, purely-1D-safe `H_HIT_DELTA_CROSS = 6479/1080`, `H_HIT_DELTA = 7`), paired with `128x`-unrolled `fwd` (`FWD_INC = 104641/3840`, `FWD60_ONE = 1,635`, `FWD_FIX = 28`, `fwd(0) = 19`).
- **Generic bases:** `G` at `34 TiB + 0x7800000`, `H` at `2^55 - 32 MiB`, `B` at
  `2^63 + 2^34`, and `T` at `192 TiB + 20 MiB`. Generic messages remain charged at
  `MSG = 256` instructions each; callbacks keep `GEN_MUL = 912,688`, 60
  `RESOLVE_RESERVE = 2^21` per resolve (`60` `X_j` per candidate), and 60 `REQ_RESERVE = 4,096` per request.
- **Single-pool direct-home Phase 0 (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`):**
  In Phase 0, `G` executes `A(X) < 2^245`-filtered (`K_MINE_FILT = 11`, `tst x12, #0xffe0000000000000`) 171-bit contiguous `xemit_ovf` (`XEMIT_SKIP = 7` insns/pt
  on skipped points `A[255:245] != 0`, plus `+10` hot / `+11` saturated = `XEMIT_EMIT_EXTRA = 11` insns on
  surviving points, plus `NBATCH_MINE * 16` fixed call/prologue overhead, with `NBATCH_MINE = 8 * 48,127,408 * 256 = 98,564,931,584`), latching
  `(d1, d2) = (A[117:74], A[161:118])` via 16-byte `H_LATCH` `STP` (`0x0c00...`) and appending
  `[w2, w3, q = A[244:192] << 11, p = A[206:143]]` (`q[63:23] = A[244:204]`, `p[63:19] = A[206:162]`) directly to `R2_OVERFLOW` via `LDADD #32` at `H_OVF_CUR` —
  **never touching `HH_INLINE`**. After the Phase-0 barrier, `H` runs `ovf_scan_p0` chaining directly in
  zeroed `[0, 4096)` halves of 8-KiB blocks of `HH_OVF` (`HB_OVF = 39`, `x4 = 0x7000_0fff_ffff_eff0`, `bic x8, x4, x7, lsr #15`, leaving `HH_INLINE` untouched), resolves candidates via
  `reqh0`/`pfilt`/`ptick` (preserving full 88-bit home IDs in `ptick -> dlvq` to the single global collector `psel_global`,
  `TKT_CAP = 2^23`, `K_NEED_MINE = 30 * 512 = 15,360`), runs
  `hh_ovf_clr` to zero only the `<= S_MINE_TOT` touched `[x8]` words in `HH_OVF` (`bic x8, x16, x7, lsr #15`), and runs
  `yhome_reset` to reset `H_OVF_CUR = 0xfff8...`, `ovf_frontier`, `cand_cur`, and `nx_cur = 0xfff3_ffff_ffff_fff8` (`NX_OVF_BASE - 8`). Thus
  `ZERO_INIT` (`128 TiB` `[0, 2048)` quarters of `HH_INLINE` + `8 TiB` `[0, 4096)` halves of `HH_OVF` per `H`) runs **only once** at startup.

### 2.3 Table Banks (Role `T`), Passive-Wire `(bank, row)` Window-Base Latches (`Z_TRIG`/`Z_ACT`, `SQ_T0..T2`, `BETA_T0..T2`), and `K6` `T_LATCH`

**Banks.** Table families on Role `T` are partitioned identically across 312 `FAM` IDs `0..311`, 6 global squaring/middle-`m` families (`SQ_0..2`, `SQ_M0..M2`), and 3 global 448-bit `beta`-torus families (`certificate.py: T_SPEC`, `T_FAMIDS`, `FAM_BASE_64P`):
- Asymmetric 5-bank `Z_0`/`Z_1` (`FAM 0..119`, `128 TiB`, `R = 39`), `Z2_0`/`Z2_1` (`FAM 120..239`, `64 TiB`, `R = 38`), and joint `ZZ2_W2` (`FAM 240..299`, `64 TiB`, `R = 38`): each `T` bank maps its local RAM at `Z_AP_LO + (fam << 47)`.
- Joint-packed `K = 6` `K6_32` & `K6_8` (`FAM 300..311`: 7-bank `K6_32` `FAM 300..306` at `0xf800..0xfa00` and `0x0100..0x0600`, packing all 714 bits of `(b^3 mod 2^202, A^2, A^3)` into uniform widths `(102,102,102,102,102,102,102)`; 5-bank `K6_8` `FAM 307..311` at `0x0600..0x0800` and `0x0d00..0x1000`, packing all 512 bits of `(A^4, A^5)` into widths `(103,103,102,102,102)`):
  12 disjoint 64-PiB sub-apertures (`T_FWD_APERTURE` + `K6_AP_A` + `K6_AP_C`).
- Three global read-only squaring families (`T` bank local RAM, `64 PiB` each): `SQ_0` at `[0x7400_0000_0000_0000, 0x7500_0000_0000_0000)`,
  `SQ_1` at `[0x7600_0000_0000_0000, 0x7700_0000_0000_0000)`, and `SQ_2` at `[0x7800_0000_0000_0000, 0x7900_0000_0000_0000)`.
- Three global read-only middle-`m` families (`T` bank local RAM): `SQ_M0` (`2^46` banks, `64 PiB`, `[0x7c00..., 0x7d00...)`), `SQ_M1` (`2^51` banks, `128 TiB`, `[0x7d00..., +2^47)`), and `SQ_M2` (`2^66` banks, `64 PiB`, `[0x7e00..., 0x7f00...)`).
- Three global read-only 448-bit `beta`-torus families (`T` bank local RAM): `BETA_0` at `[0x7a00_0000_0000_0000, 0x7a10_0000_0000_0000)`,
  `BETA_1` at `[0x7a20_0000_0000_0000, 0x7a30_0000_0000_0000)`, and `BETA_2` at `[0x7a40_0000_0000_0000, 0x7a50_0000_0000_0000)` (`4 PiB` each).

Every bank also backs `16 MiB` `T_CTRL_CODE` (`[0x10000, 0x1010000)`) and `2 MiB` `T_GENERIC`
(`192 TiB + 20 MiB`). There are ten bank classes (`certificate.py: T_SPEC`):
- **128-TiB `Z_0` & `Z_1` banks (`N_T_Z128 = 120 * 2^73 <= 2^79.9069`, `FAM 0..119`):**
  `B_size = 2^47 B` (`R = 39` 1D rows x 256 B: `z[38:0]` for `Z_0`, `z[102:64]` for `Z_1`),
  `T_BYTES = 2^47 + 25 MiB = 140,737,514,569,728 B`, built by `2x 4096x tbld_p1_dir_pp/pm` (normalized 32-bit `UDIV` exact-run-length, `K_Z39 = 5,734`, `2007394680593199/197018739802112`) + unified `4096x` (`32x128`) 6-insn 2-limb 2D-Dirichlet `st64b tbld_fe1` (`B = 128`, `K_FE1 = 2,710`, `TBLDFE1_FIX = 74`, `<= 394 + (5209408826490257/197018739802112)*n`, 100% deterministic, `E_Z_CARRY = 0`).
- **64-TiB `Z2_0`, `Z2_1`, & joint `ZZ2_W2` banks (`N_T_Z64 = 180 * 2^73 <= 2^80.4919`, `FAM 120..299`):**
  `B_size = 2^46 B` (`R = 38` 1D rows x 256 B: `z^2[101:64]` for `Z2_0`, `z^2[165:128]` for `Z2_1`, `z[165:128]` with `o2_d = 0` for `ZZ2_W2`),
  `T_64T_BYTES = 2^46 + 25 MiB = 70,368,770,392,064 B`, built by `2x 4096x tbld_p1_dir_pp/pm` (`K_Z38 = 4,551`, `2134531313976633/208494892417024`) + `2048x` (`16x128`) `mul/umulh` resync 2-limb 3D-Dirichlet `tbld_o2_fe1_dir` (`B_ab = 32`, `K_O2 = 2,185`, `K_O2AB = 173`, `<= 500 + (703888836967544709/22778066996559872)*n`) on `Z2_0`/`Z2_1` and unified `4096x` `tbld_fe1` (`K_FE1 = 2,710`, `<= 394 + (2768263136827667/104247446208512)*n`, loading constant `o2_0` from `desc + 192` into `x8..x11`) on `ZZ2_W2` (100% deterministic, `E_Z_CARRY = 0`).
- **Compact 64-PiB joint-packed `K6_32`/`K6_8` banks (`N_T_64P = 645,636,042,579,834,306,560`, `FAM 300..311`):**
  `B_size = 2^56 B`, `T_64P_BYTES = 2^56 + 25 MiB = 72,057,594,064,142,336 B`. Hold per-pool slice-independent 7-bank `K6_32` (`FAM 300..306`, `R = 45`, **2,048-B 40-col rows** padded to 64 slots, built by `20x 4096x tbld_p1_dir_pp/pm` `K_K6_32 = 22,934` at exact deterministic `<= 3,200 + (2533617603770901555/12608099835707392)*n` insns/bank, `XTBLD_PRIV = 0`), and per-pool 5-bank `K6_8` (`FAM 307..311`, `R = 47`, **512-B 10-col rows** padded to 16 slots, built by `5x 4096x tbld_p1_dir_pp/pm` `K_K6_8 = 36,406` at exact deterministic `<= 800 + (16059808693937057955/320230562566504448)*n` insns/bank).
- **Global 64-PiB `SQ_0` banks (`N_T_SQ0 = 2^65`, local `[0x7400..., 0x7500...)`):**
  `B_size = 2^56 B` (`2^50` 64-B rows `(T_0[a], SQ_T1_BASE, 0, 0, SQ_T2_BASE)` with w4 = `SQ_T1_BASE`, w7 = `SQ_T2_BASE`, non-canonical exact `% p` in `[0, 2^256)`), `T_SQ0_BYTES = 72,057,594,064,142,336 B`,
  built by 1D-Dirichlet vertex-split dynamic-`U` (`M_cap = 8,192`) `1024x` (`16x64`) negative-`step2` `tbld_sq_dir` (`B = 1`, `K = 32,768`, `K_eff = 32,767`, deterministic `TBLDSQ0_ROW = 22019089235967/2198956146688 <= 10.0135` insns/row).
- **Global 64-PiB `SQ_1` banks (`N_T_SQ1 = 2^65`, local `[0x7600..., 0x7700...)`):**
  `B_size = 2^56 B` (`2^50` 64-B rows `(T_1[b], 0, 0, 0, 0)`, non-canonical exact `% p` in `[0, 2^256)`), `T_SQ1_BYTES = 72,057,594,064,142,336 B`,
  built by 1D-Dirichlet vertex-split dynamic-`U` `1024x` (`16x64`) `tbld_sq_dir` (`TBLDSQ1_ROW = 22019089235967/2198956146688 <= 10.0135` insns/row).
- **Global 64-PiB `w1[51]`-split `SQ_2` banks (`N_T_SQ2 = 2^67`, local `[0x7800..., 0x7900...)`):**
  `B_size = 2^56 B` (`2^50` 64-B rows `(T_2[s_raw ^ (w1[51] << 115)], 0, 0, G34_SCRATCH_K6+384, G34_SCRATCH_K6+3712)` with words 6..7 = fixed global `G34_SCRATCH_K6+384/+3712` constants, non-canonical exact `% p` in `[0, 2^256)`), `T_SQ2_BYTES = 72,057,594,064,142,336 B`,
  built by 1D-Dirichlet vertex-split dynamic-`U` `1024x` (`16x64`) `tbld_sq2_dir` (`B = 1`, `K = 32,768`, `K_eff = 32,767`, deterministic `TBLDSQ2_ROW = 17623861256191/2198956146688 <= 8.0147` insns/row).
- **Global 64-PiB `SQ_M0` (`N_T_SQM0 = 2^46`, local `[0x7c00..., 0x7d00...)`), 128-TiB `SQ_M1` (`N_T_SQM1 = 2^51`, local `[0x7d00..., +2^47)`), & 64-PiB `SQ_M2` (`N_T_SQM2 = 2^66`, local `[0x7e00..., 0x7f00...)`) middle-`m` banks:**
  `SQ_M0` (`2^52` 16-B rows `m*P_0 < 2^98`, `T_SQM0_BYTES = 72,057,594,064,142,336 B`) and `SQ_M1` (`2^43` 16-B rows `2^8*m*P_1 - 2^50*m^2 in [0, 2^128)`, `T_SQM1_BYTES = 140,737,514,569,728 B`) are built by `16x` linear `tbld_sq_m0` (`<= 3.125`, charged `4` insns/row); `SQ_M2` (`2^50` 64-B rows `(SQ_T0_BASE+192, H*C0, L_2[191:128], L_2[255:192], 0, 0, 0, 0)`, `T_SQM2_BYTES = 72,057,594,064,142,336 B`) is built by `256x` `clz` exact-run-length `tbld_sq_m2` (charged `513/128` insns/row + `8,192`/bank).
- **Global 4-PiB 448-bit `BETA_0`, `BETA_1`, & `BETA_2` banks (`N_T_BETA = 2^41 = 2,199,023,255,552`: `2^40` `BETA_0` + `2^39` `BETA_1` + `2^39` `BETA_2`, apertures `[0x7a00..., 0x7a10...)`, `[0x7a20..., 0x7a30...)`, `[0x7a40..., 0x7a50...)`):**
  `B_size = 2^52 B` (`2^46` 64-B rows of 7-limb 448-bit torus words `(w0..w6, 0)` for `W_BETA = (86, 85, 85)`), `T_BETA0_BYTES = T_BETA1_BYTES = T_BETA2_BYTES = 2^52 + 25 MiB = 4,503,599,653,584,896 B`,
  built by deterministic 16x-unrolled 7-limb `st64b` adder `tbld_beta448` (`<= 15 + (73/8)*n` insns/bank, total `T_BUILD_BETA <= 2^90.1899` insns, `< 2^-43` of `E_run`).

Total `T` memory across all `N_T = 2,834,360,675,993,913,896,468,480` banks is `<= 2^128.0280 B`
(`~0.0180%` of `PEAK_BYTES`). Table construction runs in two causally ordered stages (both charged in Row 8):
(Stage A, pre-Phase-0) global `X`-independent `SQ_0..2`, `SQ_M0..M2`, and `BETA_0..2` banks build on `builder_stack` (`tbld_sq_dir`, `tbld_sq2_dir`, `tbld_sq_m0`, `tbld_sq_m2`, `tbld_beta448`), execute `DSB SY`, and synchronize via `T_SQ_BARRIER <= 2^79.9173` before Phase-0 mining invokes `fe_sqr_f`/`fe_sqr_r`;
(Stage B, post-Phase-0) per-pool `X`-dependent `FAM 0..311` banks build on `builder_stack` (`tbld_p1_dir_pp/pm`, `tbld_fe1`, `tbld_o2_fe1_dir`), execute `DSB SY`, and pass the 7-level completion barrier (`T_BUILD_BARRIER <= 2^93.1452`) before Phase 1 leaf kernels run.
Afterwards banks serve reads purely from local RAM.

**Compact window-base apertures of a reader (`H_ACT_0/1/2`, `Z_TRIG`, `Z_ACT`, `SQ_T0..T2`, `BETA_T0..T2`, `T_FWD_APERTURE`, `K6_AP_A/C`).**
`G`'s decode endpoint holds `POOLREG` (`9b` = `2 B` at `20 TiB`, written once at boot), `12` `K6` 64-bit route latches `latch[300..311]` (`96 B` inside `128-B` `T_LATCH` `[0x0c00...09c0, 0x0c00...0a40)` + 4 zero-padded tail words), one active 5-bank `(j, bank[0..4], row[0..4])` window-base latch `Z_ACT` (`6 + 5*64 + 39+39+38+38+38 = 518 bits` = `65 B`), one `372-bit` (`47 B`) `(z, s_raw)` squaring latch (passively wired into all 6 `(bank, row)` windows `SQ_0..2` & `SQ_M0..M2`, with `w1[51]` selecting the `SQ_2` half), three `(bank, row)` `beta`-torus window-base latches (`40+39+39 + 3*46 = 256 bits` = `32 B`), `H_ACT`/`H_LATCH` `(h_d1, h_d2, h_bkt)` (`132b` = `17 B`), and `B_LATCH` (`12 B`) — **`271 B` total active local latch state per `G` node** (all initialized to `0` and counted inside `FABRIC_BYTES`).

*Architectural and `COST_MODEL.md` basis for `FEAT_LS64` `ST64B` passive-wire address decoding:*
1. Every memory and descriptor operation (`ST64B`, `LD64B`, `LDP`, `CAS`, `STP`, `LDADD`, `STADD`) is a standard scalar AArch64 instruction (all 69 expanded units assembled by Apple LLVM `clang -cc1as` with `-neon,-fp-armv8,-sve,-sve2,-sme,+lse,+rand,+ls64,+rcpc-immo,+cmpbr`) and is charged 1-for-1 in the scalar instruction count `R`.
2. Under the ARMv8.7-A `FEAT_LS64` specification, `ST64B` is architecturally defined as a single scalar 64-byte atomic store targeting a Device-nGnRnE MMIO descriptor/controller port, transferring 512 bits from eight consecutive general-purpose registers (`Xt..X(t+7)`) into the fixed `271 B` local MMIO register bank in one CPU instruction.
3. Wiring compile-time-fixed bit-slices of those latched descriptor registers into destination-local addresses `{base_row, local_offset}` and 90-bit routing tags involves **zero arithmetic, zero adders, zero variable shifters, zero comparators, and zero ALU logic**: it is strictly static physical wire fanout and concatenation — identical in hardware primitive to standard AArch64 DRAM/SRAM memory-controller address decoding (splitting a physical address into `(channel, rank, bank-group, bank, row, column)` bit-slices on the memory bus) and `B_LATCH -> YVIEW` base-window mapping. Under `tracks/docs/COST_MODEL.md`, `R` counts scalar CPU instructions executed across all processors (including all arithmetic, loads/stores, addressing, atomics, control, and full table construction `T_BUILD_ALL`), while memory-controller/interconnect address-decode wiring and switch/latch state are accounted in `FABRIC_BYTES <= 2^108.3351 B` inside `PEAK_BYTES` (never as free ALU computation).
4. Every arithmetic, field, carry/borrow, comparison, and conditional-select operation (`adds`/`adcs`/`subs`/`sbcs`/`mul`/`umulh`/`madd`/`cmp`/`csel`) executes exclusively in counted scalar AArch64 instructions on `G`, `H`, `B`, and `T`; zero computation is offloaded to any MMIO aperture.

All window-base accesses form destination-local addresses by pure wire concatenation `{base_row, local_offset}` with zero ALU, zero adders, and zero auto-increment — the exact same base-window concatenation primitive already used by `B_LATCH -> YVIEW`. Serving `PE0` in program order (`MaxTrans = 1`):
1. **`K6` `T_LATCH` writes (`FAM 300..311`):** Scalar `STR` to `T_FWD_APERTURE`/`K6_AP_A/C` or 8-B-aligned `T_LATCH + 8*sl` (`sl in 0..11`) sets `latch[300 + sl] = v`; `ST64B` at `T_LATCH + 0` (`0x0c00...09c0`) sets `latch[300..307]` and `ST64B` at `T_LATCH + 64` (`0x0c00...0a00`) sets `latch[308..311]` (asserting tail words `4..7 == 0`).
2. **`FEAT_LS64` `ST64B` passive-wire `(bank, row)` / home-bucket window-base updates (64-byte aligned, Device-nGnRnE local decode, no fabric packet):**
   - `ST64B Xt, [H_ACT_0/1/2]` (`a in {0x7100...0000, 0x7100...1000, 0x7100...2000}`, `EM_J` issues `st64b Rt, [x15/x14/x20]` with `Rt in {x2, x6, x22}`):
     passively wires `(h_d1, h_d2, h_bkt)` from `(w0..w5)` (`H_ACT_0`: `w2>>20, w4>>20, p=w5`; `H_ACT_1`: `w4>>20, (~w1)>>20, p=w0`; `H_ACT_2`: `(~w1)>>20, w2>>20, p=w3`; `h_bkt = ~p[61:18]`). Any `ST64B` to other offsets in `H_ACT_APERTURE`, scalar write other than `STP` at `H_ACT_0 + 16` (`+16` and `+24`), `CAS` at any address other than `H_ACT_0`, or read other than `LDR` at `H_ACT_0 + 8` faults (`fabric_delta_checks.py`).
   - `ST64B Xt, [SQ_T0_BASE]` (`a == 0x7400_0000_0000_0000`, `SQ_TBL` issues `st64b x8, [x20]`, `SQR_TBL_*` issues `st64b x10, [\sq0]`):
     latches `(w0..w5) = (z, s_raw)` (`a = z[114:0]`, `m = z[140:115]`, `b = z[255:141]`, `P_0 = z[71:0]`, `P_1 = z[165:72]`, `P_2 = z[255:166]`, `s_raw = {w5[51:0], w4}`, `f2 = w1[51]`) and passively wires all 6 `(bank, row)` pairs:
     `SQ_0`: `(a[64:0], a[114:65])`; `SQ_1`: `(b[64:0], b[114:65])`; `SQ_2`: `({w1[51], s_raw[115:50]}, s_raw[49:0])`;
     `SQ_M0`: `({m, P_0[71:52]}, P_0[51:0])`; `SQ_M1`: `(P_1[93:43], P_1[42:0])`; `SQ_M2`: `({m, P_2[89:50]}, P_2[49:0])`.
   - `ST64B Xt, [BETA_T0_BASE]` (`a == 0x7a00_0000_0000_0000`, `BETA_TBL_LOOKUP` issues `st64b x10, [x1]`):
     passively wires all 256 bits of `v = (w0..w3)` into `((bank_beta0, row_beta0), (bank_beta1, row_beta1), (bank_beta2, row_beta2)) = (({w1[21:0], w0[63:46]}, w0[45:0]), (w2[42:4], {w2[3:0], w1[63:22]}), (w3[63:25], {w3[24:0], w2[63:43]}))`.
   - `ST64B Xt, [Z_TRIG(j)]` (`a == 0x0900_0000_0000_0000 + 256*j`, `j in 0..59`, `EO_INC` issues `st64b x8, [x22]`):
     passively wires all 512 bits of `(w0..w7) = (z, z^2_1, z^2_2, z^2_3, z^2_0)` into active `z_act_j = j` and the 5 `(bank, row)` pairs:
     `k=0` (`Z_0(j)`, `FAM 2*j`): `(w3, w0[38:0])`;
     `k=1` (`Z_1(j)`, `FAM 2*j+1`): `({w2[51:38], w1[63:39], w0[63:39]}, w1[38:0])`;
     `k=2` (`ZZ2_W2(j)`, `FAM 240+j`): `({w5[63:38], w4[63:38], w2[63:52]}, w2[37:0])`;
     `k=3` (`Z2_0(j)`, `FAM 120+2*j`): `(w6, w4[37:0])`;
     `k=4` (`Z2_1(j)`, `FAM 120+2*j+1`): `(w7, w5[37:0])`.
   - Any scalar write to `Z_TRIG`/`Z_ACT`/`SQ`/`BETA`, any `ST64B` to `Z_TRIG(j) + nonzero`, `Z_ACT`, `SQ_T0 + nonzero`, `SQ_T1`/`SQ_T2`, `BETA_T1`/`BETA_T2`, `T_FWD_APERTURE`/`K6_AP`, or unaligned/out-of-range `T_LATCH` faults (tested by `st64b_illegal_multilatch_rejected`, `t_latch_oob_and_sq_rejected`, and `fabric_delta_checks.py`).
3. **`LD64B` / `LDP` reads:**
   - `LD64B` at `Z_TRIG(j)` (`off == 0`) asserts `z_act_j == j` and reads active `k = 0` (`Z_0(j)`) slice `0` from role-`B` bank `(2*j, POOLREG, bank[0])` at destination-local address `Z_AP_LO + (2*j << 47) + (row[0] << 8)`.
   - `LD64B` at `Z_ACT + 256*k + 64*s` (`k in 0..4`, `s in 0..2`) reads active bank `k` slice `s` of `z_act_j` from role-`B` bank `(fam_k, POOLREG, bank[k])` at destination-local address `Z_AP_LO + (fam_k << 47) + (row[k] << 8) + 64*s` (wrong `j` on `Z_TRIG`, `s = 3`, or read-before-latch fault).
   - `LD64B` at `SQ_T0_BASE + 0` (`SQ_M2`), `SQ_T0_BASE + 192` (`SQ_0`), `SQ_T1_BASE` (`SQ_1`), and `SQ_T2_BASE` (`SQ_2`) reads global role-`B` bank `(1 << 70) | (slot << 66) | bank` (`slot = 0, 1, 2, 7` for `SQ_0, SQ_1, SQ_2, SQ_M2`, with `SQ_2` using 67-bit `bank = {w1[51], s_raw[115:50]}`) at destination-local address `DATA_LO + (row << 6)`.
   - `LDP` at `SQ_T0_BASE + 64` (`SQ_M0`) and `SQ_T0_BASE + 80` (`SQ_M1`) reads immutable 16-B rows from global role-`B` bank `(1 << 70) | ({5, 6} << 66) | bank` at `DATA_LO + (row << 4) + {0, 8}` (charged in `T_LOADS_INC = 95/4`).
   - `LD64B` at `BETA_T{k}_BASE` (`k in 0..2`, `off == 0`) reads global role-`B` bank `(1 << 70) | (4 << 66) | (k << 40) | bank_beta{k}` at destination-local address `BETA_T{k}_BASE + (row_beta{k} << 6)`.
   - `LD64B` from `T_FWD_APERTURE` or `K6_AP_A/C` routes to role-`B` bank `(FAM, POOLREG, latch[FAM])` carrying unmodified address `a`.

Across all table apertures (2 `Y` values = 120 incidences):
- `FWD60_ONE`, `K6_PREP_HI`, `SQ_TBL`, `Z_0/1`, `Z2_0/1`, and `ZZ2_W2` execute `246` `ST64B` multi-latch store instructions
  (`120` `Z_TRIG` 5-bank `ST64B` + `120` `SQ_T0` `ST64B` + `6` `K = 6` `T_LATCH` `ST64B`)
  and `2,850` aperture loads (`2,610` `LD64B` + `240` `SQ_M0`/`SQ_M1` `LDP`) over 120 incidences (`41/20 = 2.05` store instructions and `T_LOADS_INC = 95/4 = 23.75` loads/inc = `21.75` `LD64B` + `2` `LDP`).
- `FWD60_ONE` issues `2` `T_LATCH` `ST64B`s per `Y` (`FAM 300..307` at `0x0c00...09c0`, `FAM 308..311` + 4 zero-padded tail words at `0x0c00...0a00`; `4` over 2 `Y`s) and reads `K6_32`/`K6_8` (`60` shared `LD64B`/Y), while `K6_PREP_HI_LATCH_60` issues `1` `T_LATCH` `ST64B` per `Y` (`FAM 300..307`; `2` over 2 `Y`s, retained across all 10 hexads) and `K6_PREP_HI_LATCH_60`/`K6_LO_PREFIX`/`K6_HI_PREFIX_G` read `K6_32` (`105` shared `LD64B`/Y; `165 * 2 = 330` `K = 6` `LD64B` over 2 `Y`s).
- `EO_INC` first loads the per-`X_j` 64-B aperture line `[SQ_T0_BASE, SQ_T2_BASE, Z_TRIG(j), Z_ACT+256, Z_ACT+512, Z_ACT+768, Z_ACT+1024, SQ_T1_BASE]` directly via `ld64b x20, [x19]` (odd `j`) or `ld64b x8, [x21]; ld64b x20, [x14]` (even `j`, using persistent `x21 = x29 + 320` + `C1BSPLIT` 3-unused-word packed pointers) into `x20..x27` **before** `SQ_TBL`.
- `SQ_TBL` (`31` insns/inc, zero multiplies, outputting `2^-116*z^2 mod p` into `(x15, x12, x13, x14)` and `SQ_2` words 6..7 `x18 = x29+384`, `x19 = x29+3712` while preserving `x8..x11 = z`, `x22..x27`, and `x29 = G34_SCRATCH_K6`) uses `(SQ_T0_BASE, SQ_T2_BASE, SQ_T1_BASE)` already resident in `(x20, x21, x27)`, computes `s_raw = a_lo + b` (2 insns `adds`/`adc`, omitting bit-51 masking because `SQ_T0` passively wires `w1[51]` as bit 66 of the `SQ_2` bank), latches `(z, s_raw)` via one `st64b x8, [x20]` at `SQ_T0_BASE`, issues `ld64b x12, [x20]` (`SQ_M2`, loading `x12 = SQ_T0_BASE+192`), `ldp x1, x18, [x20, #64]` (`SQ_M0`), `ldp x19, x28, [x20, #80]` (`SQ_M1`), and 3 `ld64b` reads (`[x12]` `SQ_0`, `[x27]` `SQ_1`, `[x21]` `SQ_2`, zero `FEAT_LS64` register overlap).
- Immediately after `SQ_TBL`, `EO_INC` latches all five per-`X_j` `(bank, row)` pairs via a single `st64b x8, [x22]` at `Z_TRIG(j)` (zero `bfi`s), issues 5 Slice-0 `ld64b` reads (`[x22]..[x26]`), loads `[sp+64, sp+128, ..., sp+192]` via single `ld64b x20, [x18]` (`x18 = x29+384`), loads all 5 Slice-1 `Z_ACT` pointers + `(sp+256, sp+320)` + `x17 = x29 + 3776` via `ld64b x10, [x19]` (`x19 = x29+3712`), loads all 5 Slice-2 `Z_ACT` pointers + `sp+384` + `w7 -> x29` self-reload via even-aligned `ld64b x22, [x17]`, folds all 5 4-limb coordinates with unchecked `madd` (`k_madd = 5`), computes the 6D even/odd torus labels via packed 48-B `F_fast` + split 22-insn `MUL_F128` + in-place `MUL_F128_O2_IP` (keeping `(bE0+bO0)` live in `(x1, x30)` and `-Y`'s `(E_E - E_O)` in `(x12, x13)`), loads the single 64-B `EM_NL` (`[x29,#448]`, `ld64b x14, [x11]` with `x11` from `Y_VIEW[632]`) line `[H_ACT_1, H_ACT_0, w2|1, w3, 0, sp-64, H_ACT_2, x29+320]` into `x14..x21`, and emits all 6 leaves directly to `H` via inline `NETK_Z`/`NETK_B0_Z` + `EM_J` (`H_ACT_0/1/2` `ST64B`/`CAS`/`STP`, `HH_H`/`HH_HL` cold handlers with local `[x15,#8]` `s_1`-readback and `mov x18,#0`, zero per-leaf `EB` writes).

## 3. Summary of Counted Hardware Actions

| step | performed by | counted as |
|---|---|---|
| latch `(h_d1, h_d2, h_bkt)` into 12-KiB `H_ACT_0/1/2` (`ST64B`) and issue `CAS` + `STP` (`+16`) | `G` (`st64b/cas/cbnz/stp`) | 4 scalar instructions/leaf (`EMIT = 4`) |
| atomic 64-bit compare-and-swap at `H` PoC (`HH_INLINE` `s_0`) or `LDADD #32`/`STADD #-32` at `H_OVF_CUR` | `H` SRAM controller over 22-level 16-ary + 4-port root `axi_mux`/`axi_demux` (`AtopSupport = 1`) | the `cas` / `ldadd` / `stadd` instruction; switches in `FABRIC_BYTES` |
| publish all inline and overflow stores before group-end scan | `G` `dsb sy` (`leaf.s:bwd` epilogue) + 7-level `BARRIER` | counted in `BWD_FIX` and Row 24 |
| set `Z_TRIG` 5-bank / `K6` `T_LATCH` / `SQ_T0` / `BETA_T0` window-base latch and issue `LD64B`/`LDP` | `G` (`st64b`, `ld64b`, `ldp`) | 1 instruction each (`246` `ST64B` / `2,610` `LD64B` + `240` `SQ_M0`/`SQ_M1` `LDP` = `2,850` loads per 120 inc, `T_LOADS_INC = 95/4`; `5` `BETA_T0` `ST64B` / `15` `LD64B` per `Y` + `SQ_T0` `ST64B`/`LD64B`/`LDP` in `yround`/`fe_inv`) |
| decode `(fam, POOLREG, bank, row)`, `SQ`/`BETA` `(bank, row)`, `B_LATCH`, or `H_ACT`/`H_LATCH` `(h_d1, h_d2, h_bkt)` via passive wire concatenation and route packet | `G` blocking single-outstanding decode bridge + 90-bit AXI tree | no instruction; `271 B` total active local latch state (`96 B` `K6` `T_LATCH` + `65 B` `Z_ACT` + `47 B` `SQ` `(z, s_raw)` + `32 B` `BETA` + `17 B` `H_ACT`/`H_LATCH` + `12 B` `B_LATCH` + `2 B` `POOLREG`) + 4 switches/endpoint in `FABRIC_BYTES` |
| build all `N_T` shared banks (Stage-A pre-Phase-0 global `SQ_0..2`, `SQ_M0..M2`, & `BETA_0..2` + `T_SQ_BARRIER`; Stage-B post-Phase-0 `FAM 0..311` + `T_BUILD_BARRIER`, `XTBLD_PRIV = 0`) | bank processors (`tbld_p1_dir_pp/pm`/`tbld_fe1`/`tbld_o2_fe1_dir`/`tbld_sq_dir`/`tbld_sq2_dir`/`tbld_sq_m0`/`tbld_sq_m2`/`tbld_beta448`) + two-stage barrier trees | counted instructions (Row 8); `2-MiB` per-`G` `sub_fwd_const` (`1,024 x 2,048 B`) at `G34 + 0x8000000` seeded once in Row 7 (`FWD_CONST_INIT = 2,097,152`) |
