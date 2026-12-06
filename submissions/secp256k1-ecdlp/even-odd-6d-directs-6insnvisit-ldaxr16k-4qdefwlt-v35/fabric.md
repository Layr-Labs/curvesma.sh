# Memory Fabric and Explicit Scalar Services (Direct Lock-Free `G -> H` Flat 64-Bit Analytical Machine)

This document specifies the memory-fabric construction and explicit scalar service
bindings used by this Even/Odd 6D coordinate ring (`MX = 24`, `H = 4` sextic/quartic polynomial batch inversion `Q_0..Q_3` + `R_0..R_11`
with lazy `K6_PREP_HI_LATCH`/`K6_PREP_LO` (4x merged `PAIR7C`/`PAIR7C_I` w/ 64-B `ld64b` at `[x29,#192..239]`, `RA`+`st64b` `SPLIT3_BODY`), `563`/`562`-base-insn fused `EO_INC`/`EO_INC_FS` + `NETK_P`/`NETK_M` (`FS`-tail-inlined `NETK_P_FS`/`NETK_M_FS` + `EM_NL_LAST_FS`, `b0` loop-tail-inlined `NETK_P_B0`/`NETK_M_B0` + `EM_NL_LAST_B0`, `(x3, x27)` `-Y` retention, `(x20, x21)` `(bE_E + bE_O)` hoisting inside the 64-B `EM_NL_consts` `ld64b` line `[x29,#448..511]`, `[x29,#0..63]` `st64b x14,[x29]` scratch-line reuse, `extr #26; bfxil #39,#13` `ZZ2_W2` latch build, packed 48-B `F_fast` + split 22-insn `MUL_F128` and `k_madd = 5`), 4-strip L2/Schmidt `HH_INLINE` (`HB = HB_OVF = 43`, 169-bit direct-`s` zero-danger Zero-`HH_OVF` chaining, `32x`-unrolled 6-insn `ovf_scan` + `NX_OVF_BASE - 8` 6-insn `OVF_CHAIN_VISIT`), 5-bank joint `ZZ2_W2` `(103, 102, 51)` tables (`FAM 0..119`, with zero `BT`/`P1`/`E`/`G`/`F`/`F_W0_PRIV`/`EIS`/`KSEL`/`keys` passes), global `W_SQ = (30, 113, 113)` `43`-insn pre-loaded `SQ_TBL` (also accelerating canonical `fe_sqr_r`/`fe_sqr_f` in `yround`), and global 3-window `(86, 85, 85)` 448-bit direct-torus `BETA_TBL` (`30`-insn `ld64b` `BETA_TBL_LOOKUP` for `yround` `F_fast` slot synthesis).
It provides three global read-only squaring apertures (`SQ_T0` at
`[0x7400..., 0x7480...)`, `SQ_T1` at `[0x7600..., 0x7680...)`, and `SQ_T2` at `[0x7800..., 0x7900...)`,
with dedicated 64-bit route latches `latch_sq0`, `latch_sq1`, `latch_sq2` updated atomically via one
`ST64B` at `SQ_T0_BASE`), three global read-only 448-bit `beta`-torus apertures (`BETA_T0` at `[0x7a00..., 0x7a10...)`, `BETA_T1` at `[0x7a20..., 0x7a30...)`, and `BETA_T2` at `[0x7a40..., 0x7a50...)`, `4 PiB` each, with dedicated 64-bit route latches `latch_beta0`, `latch_beta1`, `latch_beta2` updated atomically via one `ST64B` at `BETA_T0_BASE`), 120 per-pool `Z_0/1`, `Z2_0/1`, and joint `ZZ2_W2` sub-apertures at uniform `128-TiB` slot stride inside `Z_APERTURE`
`[0x0900_0000_0000_0000, 0x093c_0000_0000_0000)` (`FAM 0..119`), the relay-free `G -> H`
atomic architecture (`N_REL = 0`, 48-byte local MMIO `H_LATCH` `STP` + 1,088-byte `T_LATCH` `STP`/`ST64B`,
128-bit `CASP` into 4-strip `HH_INLINE` `256 TiB/H`, 64-bit `LDADD #32` into
`H_OVF_CUR`), 132 per-`FAM` table latches `latch[0..131]` (with `ST64B` multi-latch updates at `Z_0(j)` base for `j in 0..23`, `Z2_0(j)` base for `j in 0..23`, and `T_LATCH + 8*fam` for `fam in {120, 128}` with zero-padded tail words `132..135`), and 12 x 64-PiB joint-packed `K = 6` banks
(`FAM 120..131`: 7-bank `K6_16` `FAM 120..126` 512-B 16-col rows at `R = 47`, 5-bank `K6_4` `FAM 127..131` 128-B 4-col rows at `R = 49`).

Every payload transfer, route-register update, atomic memory operation, software dispatch,
command, acknowledgement, and wait is executed by a counted scalar AArch64 instruction.
No memory write waits for software `RET`; bus responses acknowledge only the underlying
memory, atomic, or register transaction.

## 1. Local 64-Bit Flat Address Spaces and 90-Bit Shared Fabric Routing

Each processor accesses a uniform 64-bit flat analytical local address space `[0, 2^64)`
(disclosed as an analytical machine convention in `proof.md` Section 2, with only
explicitly backed regions counted in `PEAK_BYTES <= 2^140.000661 B < 2^142 B`). A CPU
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
- **`N_REL = 0`** relays (direct `G -> H` architecture, no relay tier),
- **`N_HOME = 2^88`** direct homes `H` (`0 .. 2^88 - 1`, indexed by `(d1[43:0], d2[43:0])`),
- `N_BANK = 2^58` archive banks `B`, and
- `N_T = 2,267,741,259,331,645,896,392,704` (`<= 2^80.9076`) shared table banks (Section 2.3):
  `N_T_Z128 = 48 * 2^74` (`<= 2^79.5850`) 128-TiB `Z_0` & `Z2_0` banks,
  `N_T_Z64 = 72 * 2^74` (`<= 2^80.1700`) 64-TiB `Z_1`, `Z2_1`, & joint `ZZ2_W2` banks,
  `N_T_64P = 950,007,319,796,041,908,224` (`<= 2^69.6866`) 64-PiB joint-packed `K6_16`/`K6_4` banks,
  `N_T_SQ0 = 2^64` 32-PiB global `SQ_0` banks,
  `N_T_SQ1 = 2^64` 32-PiB global `SQ_1` banks,
  `N_T_SQ2 = 2^64` 64-PiB global `SQ_2` banks, and
  `N_T_BETA = 2^41 = 2,199,023,255,552` 4-PiB global 448-bit `BETA_0`/`BETA_1`/`BETA_2` banks (`N_T_BETA0 = 2^40`, `N_T_BETA1 = 2^39`, `N_T_BETA2 = 2^39`).

All `B` and `T` endpoints occupy pairwise-disjoint slices of the 88-bit index space under
role code `B = 3` (`< 2^88`, verified by `certificate.py: c_t_bank_field`):
- Archive banks `B`: `[0, 2^58)` via `(owner52 << 6) | bank6`.
- Global `SQ_0`, `SQ_1`, and `SQ_2` squaring banks (pool-independent, `L < 2^64`):
  `[4 * 2^64, 7 * 2^64)` via `(4 << 64) | L` for `SQ_0` (`[4 * 2^64, 5 * 2^64)`), `(5 << 64) | L` for `SQ_1` (`[5 * 2^64, 6 * 2^64)`), and `(6 << 64) | L` for `SQ_2` (`[6 * 2^64, 7 * 2^64)`).
- Global `BETA_0`, `BETA_1`, and `BETA_2` 448-bit `beta`-torus banks (pool-independent, `win in {0, 1, 2}`, `bank < 2^40` for `win = 0`, `bank < 2^39` for `win in {1, 2}`):
  `[7 * 2^64, 8 * 2^64)` via `(7 << 64) | (win << 40) | bank` (`< 8 * 2^64 = 2^67 < 2^71`).
- Per-pool 12-FAM joint-packed `K = 6` tables `K6_16` (`FAM 120..126`, `bank < 2^57`) and `K6_4` (`FAM 127..131`, `bank < 2^54`; 12 sub-families `sf = fam - 120 in 0..11`, `pool < 2^10`, `bank < 2^57`):
  `[2^71, 2^71 + 12 * 2^67)` via `(1 << 71) | (sf << 67) | (pool << 57) | bank` (`< 2^72 < 2^74`).
- Per-pool 5-bank `Z_0/1`, `Z2_0/1`, and joint `ZZ2_W2` (`120` sub-families: `idx = 1 + fam in 1..120`, `FAM 0..119`;
  `pool < 2^10`, `L < 2^64`): `[2^74, 121 * 2^74)` via `(idx << 74) | (pool << 64) | L` (`121 * 2^74 < 2^81 < 2^88`).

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
per-switch state is at most `22 KiB < 64 KiB`. For `E = ALLN + N_BANK + N_T + 1 = 2^88 + 2*2^58 + N_T + 1 ≈ 1.0073 * 2^88`
physical endpoints, a full padded 90-bit tree (22 16-ary levels + 4-port root) has
`2*(1 + 4*(16^22 - 1)/15) ≈ 0.5333 * 2^88 < 4*E` internal switches (`> 7.9x` headroom);
reserving 4 switches of `64 KiB` plus `1 MiB` of bridge/control state per endpoint is
strictly conservative and totals `FABRIC_BYTES <= 2^108.3325 B`, included inside
`PEAK_BYTES <= 2^140.000661 B < 2^142 B`.

## 2. Endpoint Decode, Direct Lock-Free `G -> H` Atomics, and Table Aperture

### 2.1 Direct Lock-Free `G -> H` Leaf Delivery (`CASP` + 48-Byte `H_LATCH` `STP` + `LDADD`)

Each generator `G` has local MMIO latch blocks and remote decode apertures mapped
into its flat 64-bit space (`certificate.py: SERVICE_ALIASES`, 17 aliases checked disjoint from all
9 backed `G` RAM regions, 26 disjoint intervals on `G`):

| `G` aperture | Address interval (half-open) | Width | Semantics |
|---|---|---|---|
| `K6_AP_A` | `[0x0100_0000_0000_0000, 0x0800_0000_0000_0000)` | 448 PiB | 7 contiguous 64-PiB sub-apertures for `K6_16` (`FAM 122..126`) and `K6_4` (`FAM 127, 131`) |
| `Z_APERTURE` | `[0x0900_0000_0000_0000, 0x093c_0000_0000_0000)` | 15 PiB | 120 contiguous 128-TiB-stride sub-apertures for `Z_0`/`Z_1` (`FAM 0..47`), `Z2_0`/`Z2_1` (`FAM 48..95`), and joint `ZZ2_W2` (`FAM 96..119`): even `FAM`s in `0..95` back `128 TiB` (`R = 39`), odd `FAM`s in `0..95` and `FAM 96..119` back `64 TiB` (`R = 38`, upper 64 TiB unbacked); `ST64B` at `Z_0(j)` base atomically sets `(latch[2*j], latch[2*j+1], latch[96+j]) = (w0, w3, w4)`; `ST64B` at `Z2_0(j)` base atomically sets `(latch[48+2*j], latch[48+2*j+1]) = (w0, w3)` |
| `H_LATCH` | `[0x0c00_0000_0000_0000, 0x0c00_0000_0000_0030)` | 48 B | Six 8-B MMIO register aliases: `+0`/`+16` set `h_d1 = w >> 20`; `+8`/`+40` set `h_d2 = w >> 20`; `+24` sets `h_d2 = (~w) >> 20`; `+32` sets `h_d1 = (~w) >> 20` |
| `T_LATCH` | `[0x0c00_0000_0000_0040, 0x0c00_0000_0000_0480)` | 1,088 B | 132 8-B MMIO direct-write aliases to `latch[0..131]` (plus 4 zero-padded reserved words `132..135` to 64-B alignment): `T_LATCH + 8*fam` sets `latch[fam] = w` (`STP` fuses adjacent pairs; 64-B-aligned `ST64B` at `T_LATCH + 8*fam` writes 8 contiguous words at `fam in {120, 128}` in `FWD24_ONE`/`K6_PREP_HI`, with tail words `132..135` zero-padded) |
| `K6_AP_C` | `[0x0d00_0000_0000_0000, 0x1000_0000_0000_0000)` | 192 PiB | 3 contiguous 64-PiB sub-apertures for `K6_4` (`FAM 128..130`) |
| `H_HH_APERTURE` | `[0x7000_0000_0000_0000, 0x7001_0000_0000_0000)` | 256 TiB | Forwards `CASP` / `STP` at offset `off` to home `(h_d1, h_d2)` at `HH_INLINE + off` |
| `H_OVF_CUR_APERTURE` | `[0x7200_0000_0000_0000, 0x7200_0000_0000_1000)` | 4 KiB | Forwards `LDADD #32` / `STADD #-32` to home `(h_d1, h_d2)` at `H_OVF_CUR` (`0x7200_0000_0000_0000`) |
| `H_OVF_BUF_APERTURE` | `[0xfff8_0000_0000_0000, 2^64)` | 2 PiB | Forwards `STP` at offset `off` to home `(h_d1, h_d2)` at `R2_OVERFLOW + off` (`CAP_H = 2^46 - 1` usable + 32-B sink slot at `0xffff_ffff_ffff_ffe0`) |
| `SQ_T0_APERTURE` | `[0x7400_0000_0000_0000, 0x7480_0000_0000_0000)` | 32 PiB | Global `SQ_0` read-only squaring aperture (`ST64B` at `SQ_T0_BASE` atomically sets `(latch_sq0, latch_sq1, latch_sq2) = (w0, w2, w4)`; 64-B-aligned `STR` sets `latch_sq0`; `LD64B` reads `SQ_0` + word 4 `SQ_T1_BASE`) |
| `SQ_T1_APERTURE` | `[0x7600_0000_0000_0000, 0x7680_0000_0000_0000)` | 32 PiB | Global `SQ_1` read-only squaring aperture (`LD64B` reads `SQ_1`) |
| `SQ_T2_APERTURE` | `[0x7800_0000_0000_0000, 0x7900_0000_0000_0000)` | 64 PiB | Global `SQ_2` read-only squaring aperture (`LD64B` reads `SQ_2` + word 4 `#0x10000000`) |
| `BETA_T0_APERTURE` | `[0x7a00_0000_0000_0000, 0x7a10_0000_0000_0000)` | 4 PiB | Global `BETA_0` read-only 448-bit `beta`-torus aperture (86-bit window `v[85:0]`; `ST64B` at `BETA_T0_BASE` atomically sets `(latch_beta0, latch_beta1, latch_beta2) = (w0, w1, w2)`; 64-B-aligned `STR` sets `latch_beta0`; `LD64B` reads 7-limb 448-bit `T_0[v[85:0]]`) |
| `BETA_T1_APERTURE` | `[0x7a20_0000_0000_0000, 0x7a30_0000_0000_0000)` | 4 PiB | Global `BETA_1` read-only 448-bit `beta`-torus aperture (85-bit window `v[170:86]`; `LD64B` reads 7-limb 448-bit `T_1[v[170:86]]`) |
| `BETA_T2_APERTURE` | `[0x7a40_0000_0000_0000, 0x7a50_0000_0000_0000)` | 4 PiB | Global `BETA_2` read-only 448-bit `beta`-torus aperture (85-bit window `v[255:171]`; `LD64B` reads 7-limb 448-bit `T_2[v[255:171]]`) |
| `T_FWD_APERTURE` | `[0xf800_0000_0000_0000, 0xfa00_0000_0000_0000)` | 128 PiB | 2 contiguous 64-PiB sub-apertures for `K6_16` W0/W1 (`FAM 120..121`) |

**Per-initiator latch registers (explicit analytical machine premise).** `G`'s decode endpoint
holds one private 88-bit home route latch `(h_d1[43:0], h_d2[43:0])` (11 bytes, counted in
`FABRIC_BYTES`), exposed via six 8-byte MMIO write aliases inside `H_LATCH` (`48 bytes` at
`0x0c00_0000_0000_0000`). Under the blocking in-order bridge premise above, each `STP`
(`stp \a,\c,[x18]` in `LJ0C`, `stp \d,x0,[x18,#16]` in `SLH`, `stp x0,\b,[x18,#32]` in `SLV`,
`stp x15,x14,[x20]` in `xemit_ovf`) updates both `h_d1` and `h_d2` locally with zero fabric
traffic before the next instruction issues — working identically even when `STP` retires as
two sequential 64-bit local stores (no 128-bit single-copy atomicity premise is needed) — and
every subsequent remote `CASP`/`LDADD`/`STADD`/`STP` captures its route on issue and completes
at the destination home's PoC before `dsb sy` and the group-end `BARRIER`. Slots `+24`
(`H_D2_INV`) and `+32` (`H_D1_INV`) apply bitwise NOT to the stored 64-bit word before
extracting bits `[63:20]`, matching `SLH`/`SLV` where the third coordinate is held inverted
(`~L_hat`), keeping `x20` and `x21` free in fused `bwd` (`EO_INC` +
`NETK_P`/`NETK_M`) to carry `(bE_E + bE_O)` loaded via
`add x0, x29, #448; ld64b x14, [x0]` from `[x29, #496..#511]` (while `[H_OVF_CUR, #32]` sits at
`[x29, #352..#367]` for `EM_NL`'s cold path `hh`, freeing `x3` alongside `x27` to retain `-Y`'s `E_E - E_O` across `NETK_P`).

**AXI5 remote atomic semantics (`AtopSupport = 1`).** Each home `H` backs:
- `HH_INLINE`: `[0x7000_0000_0000_0000, 0x7001_0000_0000_0000)` (`2^43` 32-byte slots = `256 TiB`,
  indexed by `~p[61:19]`, i.e., `bic \s, x19, \p, lsr #14` with `x19 = 0x7000_ffff_ffff_ffe0`).
  Each 32-byte slot stores `[+0..15] = (w2, w3)` (16-byte aligned), `[+16..23] = q`, and `[+24..31] = 0` on fresh inline insert (overwritten only by `ovf_scan` with the overflow chain head pointer).
- `H_OVF_CUR`: `[0x7200_0000_0000_0000, 0x7200_0000_0000_1000)` (single 64-bit cursor
  initialized to `0xfff8_0000_0000_0000`).
- `R2_OVERFLOW`: `[0xfff8_0000_0000_0000, 2^64)` (`CAP_H = 2^46 - 1` usable 32-byte
  slots `[0xfff8_0000_0000_0000, 0xffff_ffff_ffff_ffe0)` plus 1 mapped 32-byte saturation
  sink slot `[0xffff_ffff_ffff_ffe0, 2^64)`, total `2 PiB`).
- `NX_OVF`: `[0xfff4_0000_0000_0000, 0xfff8_0000_0000_0000)` (`2^46` 16-byte chain nodes = `1 PiB`, Zero-`HH_OVF`).

On the hot leaf-emission path (`kernels/leaf.s: EM_NL`, 5 instructions/leaf):
1. `G` executes a single `STP` into `H_LATCH` (`[x18]`, `[x18,#16]`, or `[x18,#32]`) to set
   `(h_d1, h_d2)` (1 instruction).
2. `G` computes `s = 0x7000_ffff_ffff_ffe0 & ~(p >> 14)` (`bic \s, x19, \p, lsr #14`, 1 instruction) and issues
   `casp x16, x17, x14, x15, [\s]` (`FEAT_LSE` 128-bit atomic compare-and-swap, with
   `x16 = x17 = 0` and **bit 0** of `w2` (`x14`) forced to `1` by `bwd` prologue `orr x3, x3, #1; str x3, [x29, #448]`
   — bit 0 is unused in j-free ordinary records, so `(x14, x15) != (0, 0)` even at `g = 0, k = 1`,
   while **bit 63 = bit 44 of `k - 1` is 100% preserved** so `k = 1` and `k = 2^44 + 1`
   stay distinct!). The bridge translates `CASP` to an AXI5 `AtomicCompare`
   (`AWATOP = 6'b110001`, 16-byte compare + 16-byte swap payload on `W`, 16-byte old value
   returned on `R`) routed via tag `(role=H=2, idx=(h_d1<<44)|h_d2)` to `H`'s local SRAM
   controller, which executes the compare-and-swap atomically at `H`'s Point of Coherence
   (PoC) and returns the previous `(o0, o1)` into `(x16, x17)`.
3. `cbnz x16, hh\@` (1 instruction):
   - **Empty bucket (`o0 == 0`, CASP winner, `> 99.9%` of leaves):** `o1` is also `0`
     (since every ordinary writer sets bit 0 of `w2` to `1`, so `o0 != 0` iff the slot was
     claimed). `G` executes `str \q, [\s, #16]` (1 instruction) to store `q` into `[+16..23]`
     while leaving `[+24..31] == 0` deterministically across all `2^43` buckets (zero danger zone!).
   - **Occupied bucket (`o0 != 0`, CASP loser, cold path `hh\@`/`hhl\@`: `+6` normal / `+7` sat in `EM_NL`, `+5`/`+6` in `EM_NL_B` and `EM_NL_LAST`, `+4`/`+5` in `EM_NL_LAST_B`, plus cold-inlined `FS_TAIL_EXIT`/`BWD_LOOP_TAIL` in `EM_NL_LAST_FS`/`EM_NL_LAST_B0`):**
     `G` loads `ldp x0, x17, [x29, #352]` (`x0 = 0x7200_0000_0000_0000` `H_OVF_CUR` and `x17 = #32` 32-byte slot
     stride, seeded once by `xframe_init`), then executes `ldadd x17, x16, [x0]` (AXI5 `AtomicLoad`, `AWATOP = 6'b100000`,
     `ADD`), atomically returning the previous cursor in `x16` and advancing `H_OVF_CUR` by 32
     at `H`'s PoC. `G` tests bit 63 in 1 instruction via `tbz x16, #63, hdrop\@`:
     if bit 63 is `1` (`x16 in [0xfff8_0000_0000_0000, 0xffff_ffff_ffff_ffe0]`), `G` writes `stp x14, x15, [x16]` and
     `stp \q, \s, [x16, #16]` (storing the exact 32-B-aligned `HH_INLINE` bucket VA `\s` in word 3) into its exclusively allocated 32-byte slot (the final slot `0xffff_ffff_ffff_ffe0` is the mapped 32-byte sink slot whose `ldadd #32` wraps `H_OVF_CUR` to `0`);
     if bit 63 is `0` (saturated, wrapped past `2^64` into `[0, 2^63)`), `G` writes **nothing** to `R2_OVERFLOW` and
     executes `str xzr, [x0]; dsb sy` (clamping `H_OVF_CUR` back to `0` globally before `G` can issue another `LDADD`) before branching to `hdone\@`. On `EM_NL` (`+6` normal), `hdone\@` reloads `(x16, x17) = (0, 0)` via
     `ldp x16, x17, [x29, #464]` and branches to `hd\@`; on `EM_NL_B` (`+5` normal), `hdone\@` reloads `(x16, x17)` and branches directly to `re\k`/`rem\k` skipping the trailing `b`; on `EM_NL_LAST` (`+5` normal) and `EM_NL_LAST_B` (`+4` normal), dead zero-reload is omitted; and on `EM_NL_LAST_FS`/`EM_NL_LAST_B0`, `FS_TAIL_EXIT`/`BWD_LOOP_TAIL` are inlined directly into `.text.cold` (`hhlf\@`/`hhlb0\@`) skipping the trailing branch back to the hot tail (giving exact `3 x 4^144`-path DAG-proved cross-group max `H_HIT_DELTA_CROSS = 305/54` + `H_HIT_CROSS_BND`, with conservative `H_HIT_DELTA = 6` on same-group pairs and `W_DET_MAX`). Phase 0 `xemit_ovf` uses the same 48-byte `H_LATCH`
     `STP`, `tbz x18, #63, 3f`, and `str xzr, [x19]; dsb sy` saturation clamp while still writing 171-bit `(q, p)` for `ovf_scan_p0`.

**Exact pathwise mod-`2^64` saturation-safety proof for `H_OVF_CUR`:** Let
`c_0 = 0xfff8_0000_0000_0000`, `E = 0xffff_ffff_ffff_ffe0` (`c_0 + 32*CAP_H = E`,
`CAP_H = 2^46 - 1`, with mapped 32-B sink slot `[E, 2^64)`). Before saturation, each `LDADD #32` returns a unique slot in `[c_0, E - 32]` (bit 63 = `1`); the `(CAP_H + 1)`-th `LDADD #32` receives `E` (bit 63 = `1`), writes harmlessly into the mapped 32-B sink slot `[E, 2^64)`, and wraps `H_OVF_CUR` to `0` (bit 63 = `0`). Thereafter, every generator whose `LDADD #32` returns bit 63 = `0` branches to `hdrop\@` (`3:` in `xemit_ovf`), writes nothing to `R2_OVERFLOW`, and executes `str xzr, [x0]; dsb sy` before it can issue any subsequent `LDADD #32`. Because only `NODES = 2^58` single-threaded generators issue `LDADD #32` and each generator can execute at most one `LDADD #32` without a intervening globally visible `str xzr, [x0]; dsb sy`, at most `NODES = 2^58` increments of `32` can accumulate since the most recent `H_OVF_CUR = 0`, so every post-wrap `LDADD #32` returns `<= (2^58 - 1) * 32 = 0x7fff_ffff_ffff_ffe0 < 2^63` (bit 63 = `0` strictly, 100% wrap-proof). After the group barrier, `ovf_scan` / `ovf_scan_p0` tests `tbz x1, #63, 0f; cmp x1, x2; b.lo 1f` (`x2 = E = 0xffff_ffff_ffff_ffe0`), clamping `[H_OVF_CUR] = 0` and scanning strictly up to `E` (`x24 <= 0xffff_ffff_ffff_fff0 < 2^64`, zero pointer wrap).

**Memory-ordering and publication proof (Normal Non-Cacheable PoC + `DSB SY` + Group Barrier):**
1. *Attribute & PoC serialization:* `HH_INLINE`, `H_OVF_CUR`, and `R2_OVERFLOW` are mapped
   **Normal Non-Cacheable, Outer Shareable** at `H`'s single SRAM controller (PoC).
   Every `AtomicCompare` (`CASP`) on `[s+0..15]` and every `AtomicLoad`/`AtomicStore`
   (`LDADD #32` / `STADD #-32`) on `H_OVF_CUR` is serialized atomically by `H`'s controller;
   non-atomic `STP` writes reach `H`'s PoC without caching at `G`.
2. *No inter-generator read/write race during a group:* Each `HH_INLINE` slot `[s+0..15]`
   transitions from `(0, 0)` to a nonzero `(w2, w3)` at most **once** per run (unique CASP
   winner); `[s+16..31]` is written **only** by that unique CASP winner and is **never read
   by any `G`** during the group (a CASP loser inspects only `x16` from the atomic return
   and branches directly to `H_OVF_CUR` without reading `[s+16..31]`). Likewise, each
   32-byte slot `[slot+0..31]` of `R2_OVERFLOW` below `H_OVF_BUF_END` is returned by
   `LDADD #32` to at most one `G`, written only by that `G`, and never read by any `G`.
3. *Group-end publication:* Every `G` executes `dsb sy` at the end of fused `bwd` (`leaf.s`, charged in `BWD_FIX`)
   and `xemit_ovf` (`route.s`), guaranteeing that every preceding `CASP`, `LDADD`, `STADD`,
   and non-atomic `STP` to `HH_INLINE` and `R2_OVERFLOW` has completed at `H`'s PoC before
   `G` signals the explicit 7-level group-end reduction-tree barrier (`BARRIER`). Only
   **after** that barrier completes does home `H` read `H_OVF_CUR`, `HH_INLINE`, and
   `R2_OVERFLOW` in `ovf_scan` (or `ovf_scan_p0` in Phase 0). Therefore `ovf_scan` observes
   a complete, race-free snapshot of every winning inline `(w2, w3, q, p)` and every overflow
   record with zero per-leaf fences.

**Direct `H <-> G` request/reply (`reqh`/`reqh0`/`dlvq`/`sendh_from_req`/`sendh`) and pure-AArch64 `INBOX_LOCK` + `LDAXR` wakeups.**
Because `N_REL = 0`, home `H` issues Phase-0 and Phase-4 reconstruction requests directly to
generator `G`: `reqh` (`kernels/route.s`) reads the uniform 32-byte record `[rec+0] = (w2, w3)`,
packs `[1, H_lo, H_hi, w2, w3, reply_va]` verbatim via `REQPUT_P4` (advancing `reply_va` by
`6,144 = 24 * 256` bytes via `add #4096; add #2048` per `MX = 24` request and preserving the raw tagged `w2`, including bit 0
and bit 63 = bit 44 of `k - 1`, which `G`'s request server masks with `~1` on decode; `REQPUT_P0`
likewise packs raw `(w2, w3)` with bit 63 masked on decode and advances `reply_va` by `1,536` bytes),
and extracts the 58-bit `G_id` directly via `ubfx` (ordinary: `64*c + m`; mining: `w2[57:0]`).
On `G`, `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into the 64-byte `REQ_64B` slot, and
`sendh_from_req` (falling through into `sendh`) loads `H_lo, H_hi, reply_va` directly from that
queued `REQ_64B` slot `[x10]` in AArch64 assembly to send the 192 reply messages (`6,144` B,
ordinary `MX = 24`) or 1 canonical `A(X)` message (mining) back to `H` using the 90-bit role-`H`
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

### 2.2 Owner-Shared `Y` Transport, Fused `bwd+EM_NL` (`FWD_ACC` + Controller `EB`), and Generic Scalar Service (`MSG = 256`)

The `Y` staging and archive layer uses `M_G = 64`, `N_CLUST = 2^52` (42 slice bits `K_S = 42`, 10 low cluster
bits), `G_GROUPS = 45,000` (`m_g = floor(Q1GD * (g/45000)^(56/32))`, `Q1GD = 7,936,000,000,000`,
giving `LO_RUN >= 0.999977582406`), and `64` archive banks
per owner (`bank = r >> 26`, `slot = r & (2^26 - 1)`, max 5 active banks). Each archive bank `B`
backs `8 EiB` of `2,048-B` `Y` records (`B_DATA = [0, 2^63)`) plus its four metadata/control regions (`B_META`, `B_INBOX`, `B_CTRL`, `B_CODE_GENERIC` at `2^63 + ...`,
`9,223,372,039,055,736,832 B/bank`).

Updates for `MX = 24`, `K = 6` (`H = 4`) batching, the Even/Odd 6D ring, and fused `bwd+EM_NL`:
- **90-bit role-`B` command routes (`ystage.s`):** specialized archive commands set
  `role B = 3` at bit 24 of `dest_hi` (`orr x2, ..., #0x3000000`, matching `generic.s`'s
  `lsr x4, x3, #26`).
- **4-page `16-KiB` per-flag 2-KiB ERG-isolated Normal-`LDAXR`/Device-doorbell archive control blocks (`ystage.s`, `archive_check.py`):** Every archive transport control block (`archive_source` `G34+0x7200000`, `member_offer` `G34+0x7300000`, `owner_receiver` `G34+0x7500000`, `command_source` `G34+0x7600000`, and `archive_control` `B_HI+2^33`, each `16,384 B` in `SERVICE_SPANS`) is partitioned into four 4-KiB ARMv8 pages giving EVERY independently monitored flag word its own dedicated 2-KiB ARMv8 ERG (zero cross-PE false-sharing):
  - **Page 0 (`[+0..+4095]`): Normal, Outer-Shareable, Write-Back** — **`ERG 0 [+0..+2047]`**: outbound route `+0..+15`, **`ACK +16`** (sole monitored flag in ERG 0), local state `+56..+224`; **`ERG 1 [+2048..+4095]`**: inbound payload **`READY +2048`** (sole monitored flag in ERG 1), inbound `return_route +2080..+2095` (`yreceive`/`yreceive_owner` hold `x24 = BASE + 2048` across `COPY832`/`COPY832_EXPAND` and NEVER write to ERG 0; `yreplay_loop`/`yowner_round` NEVER write to ERG 1).
  - **Page 1 (`[+4096..+8191]`): Normal, Outer-Shareable, Write-Back** — **`ERG 2 [+4096..+6143]` (`CMDCTRL = BASE + 4096`)**: inbound command **`CMD_READY +4120`** (`CMDCTRL + 24`, sole monitored flag in ERG 2), `CMD return_route +4128..+4143`, `CMD args +4184..+4223`, `local c' +4200`; **`ERG 3 [+6144..+8191]` (`CMDCTRL + 2048`)**: **`DRIVER_FLAG +6144`** (sole monitored flag in ERG 3; `yc_token` publishes `STLR x0, [x14]` to `+6144` only after `dsb sy`, and `yworker_once`/`ytoken_call` clear `+6144` without touching ERG 2).
  - **Page 2 (`[+8192..+12287]`): Normal** `2,048-B` outbound payload staging buffer.
  - **Page 3 (`[+12288..+16383]`): Device-nGnRnE** outbound bridge doorbells (`+12288 SEND_TRIGGER`, `+12296 ACK_OUT`, `+12304 = CMDCTRL + 8208 CMD_ACK_OUT`).
  All 11 `WFE` wait loops in `ystage.s` arm the ARMv8 exclusive monitor via `LDAXR` on their dedicated isolated 2-KiB Normal ERG (`add x14/x24, base, #off; ldaxr x8, [x14/x24]`; hoisted once outside `yreplay_next` and `yo_loop`). When the remote bridge writes the destination's Normal `READY` or sender's Normal `ACK` word, the store clears ONLY the target PE's exclusive monitor and sets its Event Register (standard ARMv8-A `LDAXR`/`WFE` semantics, identical to `generic.s`). Under single-sender ACK serialization and zero unrelated spurious wakeups, each wait executes at most 2 `WFE` passes (at most 1 stale `ev0=1` pass + 1 monitor-clear pass); `archive_check.py` verifies interleaved receiver-sleeps-first `yproduce <-> yreceive` and `yreplay_request <-> yreceive_owner` monitor-clear wakeups, explicit concurrent-PE ERG isolation across Bank `B` (`yreceive` ERG 1 vs `yreplay_request` ERG 0) and `G` (`ycmd_gen` ERG 2 vs `yworker_once` ERG 3), plus an `LDR`-without-`LDAXR` negative control.
- **Fused `bwd+EM_NL`, `COPY832`/`COPY832_EXPAND`, and `xframe_init` (`pointer_init.s`, `ystage.s`, `ytransport.s`, `leaf.s`):** `EO_INC` / `EO_INC_FS`
  fuses `NETK_P`/`NETK_M` (`NETK_P_FS`/`NETK_M_FS` with `FS`-tail inlining on the 8 `EO_PAIR_P4/P3`-preceding incidences per `Y` + `EM_NL_LAST_FS`; `NETK_P_B0`/`NETK_M_B0` with `b0` loop-tail inlining on `E24B`'s final incidence `23` + `EM_NL_LAST_B0`) + `EM_NL`/`EM_NL_LAST` directly inside `2x`-unrolled `bwd` (`E24A` + `E24B`), reusing `[x29, #0..63]` for Pass 1–2 temps, merging all 4 `PAIR7C`/`PAIR7C_I` calls with 64-B-aligned `ld64b` `K6_PREP_HI_LATCH` at `[x29, #192..239]`, storing `inv(P_3), inv(P_4)` via `RA` + `st64b x16,[x1]` in `SPLIT3_BODY`, retaining `-Y`'s `(E_E - E_O)` in `(x3, x27)` across `NETK_P` and `(bE_E + bE_O)` in `(x20, x21)` via `[x29, #496..#511]`, with no separate `keys` pass and zero per-leaf `EB` buffer writes. `ystage.s:COPY832` copies the `13` compact archived 64-B lines of each `2,048-B` `Y_VIEW` frame (`50` insns: `+128..+639`, `+768..+895`, `+1088..+1279`) paired with AAPCS64 + `x4`-preserving slim leaf `yproduce` (`97` / `105` w/ 2-cycle `LDAXR`/`WFE`, plus `1` `bl yproduce`), `yreceive` (`95` / `103`), hoisted `yreplay_loop` (`65` / `73` per payload; `ycmd_bank` replay dispatch `[86, 169, 234]` = `106` fixed/chain), and owner-side `yreceive_owner` (`COPY832_EXPAND`, `170` / `178`, slot-0 guard `cbnz x19, yrreject`, reconstructing dup `A^6` at `+896..+927`, `K6_16`/`K6_4` col 1 at `+928..+1023`, and `K6_16` cols `2..7` at `+1280..+1663`, giving `card54_y = 464` per `Y` + `106` per chain). One-time `pointer_init.s:xframe_init` (`313` dynamic insns once per `G` node) seeds `[H_OVF_CUR, #32]` at `G34_SCRATCH_K6[+352..+367]`, `EM_NL_consts[2..5] = [0, 0, H_LATCH, HH_MASK]` at `G34_SCRATCH_K6[+464..+495]`, and the 24 x 64-B per-`X_j` aperture lines at `G34_SCRATCH_K6[+512..+2047]`, while each generator's fixed-slice `512-B` constant array `G_FWD_CONST[0..15]` sits at `G34_SCRATCH_K6[+2816..+3327]` (`FWD_CONST_INIT = 4,096` insns/G in Row 7). Exhaustive bottom-up miss+hit DAG induction across all `3 x 4^144` paths (`E24A`: `17,096` base; `E24B(loop)`: `17,097` base; `E24B(exit)`: `17,098` base) in `bank_checks.py` proves `BWD_BASE_2Y = 34,194` (`BWD_INC_BASE = 5699/8` incl. `EMIT_INC = 30`, expected `BWD_INC <= 712.3803`, `BWD_FIX = 32`, `PJ_BASE = 449/864`, `H_HIT_DELTA_CROSS = 305/54`, total nominal `bwd+6*PJ_BASE = 103031/144 + (4/3)*P_A_SMALL_HI`), paired with `4x`-unrolled `fwd` (`FWD_INC = 2629/96` via `12`-FAM joint `K = 6` dual-`A^6` `FWD24_ONE` with `sp = G_FWD_CONST + 448`, `657` insns/`Y`, `FWD_FIX = 26`, `fwd(0) = 22`).
- **Generic bases:** `G` at `34 TiB + 0x7800000`, `H` at `2^55 - 32 MiB`, `B` at
  `2^63 + 2^34`, and `T` at `192 TiB + 20 MiB`. Generic messages remain charged at
  `MSG = 256` instructions each; callbacks keep `GEN_MUL = 912,688`, 24
  `RESOLVE_RESERVE = 2^21` per resolve (`24` `X_j` per candidate), and 24 `REQ_RESERVE = 4,096` per request.
- **Single-pool direct-home Phase 0 (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`):**
  In Phase 0, `G` executes `A(X) < 2^248`-filtered (`K_MINE_FILT = 8`, `tst x12, #0xff00000000000000`) 171-bit contiguous `xemit_ovf` (`XEMIT_SKIP = 7` insns/pt
  on skipped points `A[255:248] != 0`, plus `+10` hot / `+11` saturated = `XEMIT_EMIT_EXTRA = 11` insns on
  surviving points, plus `NBATCH_MINE * 16` fixed call/prologue overhead, with `NBATCH_MINE = 8 * 17,500,000 * 256 = 35,840,000,000`), latching
  `(d1, d2) = (A[120:77], A[164:121])` via 48-byte `H_LATCH` `STP` (`0x0c00...`) and appending
  `[w2, w3, q = A[247:210] << 26, p = A[209:165] << 19]` directly to `R2_OVERFLOW` via `LDADD #32` at `H_OVF_CUR` —
  **never touching `HH_INLINE`**. After the Phase-0 barrier, `H` runs `ovf_scan_p0` chaining directly in
  zeroed `HH_INLINE[~p[61:19]].p` (`HB = HB_OVF = 43`, Zero-`HH_OVF`), resolves candidates via
  `reqh0`/`pfilt`/`ptick` (preserving full 88-bit home IDs in `ptick -> dlvq` to the single global collector `psel_global`,
  `TKT_CAP = 2^23`, `K_NEED_MINE = 12 * 2^10 = 12,288`), runs
  `hh_ovf_clr` to zero only the `<= S_MINE_TOT` touched `[x8, #24]` words in `HH_INLINE`, and runs
  `yhome_reset` to reset `H_OVF_CUR = 0xfff8...`, `ovf_frontier`, `cand_cur`, and `nx_cur = 0xfff3_ffff_ffff_fff8` (`NX_OVF_BASE - 8`). Thus
  `ZERO_INIT` (`256 TiB/H` `HH_INLINE` only) runs **only once** at startup.

### 2.3 Table Banks (Role `T`), 132 Per-`FAM` Route Latches, Direct `Z_0`/`Z2_0` `ST64B` Multi-Latches, Global `SQ_T0..T2`, and Global `BETA_T0..T2`

**Banks.** Table families are partitioned cleanly across 132 latched `FAM` IDs `0..131`, 3 global squaring families, and 3 global 448-bit `beta`-torus families (`certificate.py: T_SPEC`, `T_FAMIDS`, `FAM_BASE_64P`):
- 5-bank `Z_0`/`Z_1` (`FAM 0..47`, `fam = 2*j + k` for `j in 0..23, k in {0, 1}`), `Z2_0`/`Z2_1` (`FAM 48..95`, `fam = 48 + 2*j + k`), and joint `ZZ2_W2` (`FAM 96..119`, `fam = 96 + j`): 120 contiguous 128-TiB-stride
  sub-apertures inside `Z_APERTURE` `[0x0900_0000_0000_0000, 0x093c_0000_0000_0000)` (`Z_0`/`Z2_0` back `128 TiB`, `Z_1`/`Z2_1`/`ZZ2_W2` back `64 TiB` in the low half).
- Joint-packed `K = 6` `K6_16` & `K6_4` (`FAM 120..131`: 7-bank `K6_16` `FAM 120..126` at `0xf800..0xfa00` and `0x0100..0x0600`, packing all 726 bits of `(b^3 mod 2^214, A^2, A^3)` into widths `(104,104,104,104,104,103,103)`; 5-bank `K6_4` `FAM 127..131` at `0x0600..0x0800` and `0x0d00..0x1000`, packing all 512 bits of `(A^4, A^5)` into widths `(103,103,102,102,102)`):
  12 disjoint 64-PiB sub-apertures (`T_FWD_APERTURE` + `K6_AP_A` + `K6_AP_C`).
- Three global read-only squaring families: `SQ_0` at `[0x7400_0000_0000_0000, 0x7480_0000_0000_0000)`,
  `SQ_1` at `[0x7600_0000_0000_0000, 0x7680_0000_0000_0000)`, and `SQ_2` at `[0x7800_0000_0000_0000, 0x7900_0000_0000_0000)`.
- Three global read-only 448-bit `beta`-torus families: `BETA_0` at `[0x7a00_0000_0000_0000, 0x7a10_0000_0000_0000)`,
  `BETA_1` at `[0x7a20_0000_0000_0000, 0x7a30_0000_0000_0000)`, and `BETA_2` at `[0x7a40_0000_0000_0000, 0x7a50_0000_0000_0000)` (`4 PiB` each).

Every bank also backs `16 MiB` `T_CTRL_CODE` (`[0x10000, 0x1010000)`) and `2 MiB` `T_GENERIC`
(`192 TiB + 20 MiB`). There are seven bank classes (`certificate.py: T_SPEC`):
- **128-TiB `Z_0` & `Z2_0` banks (`N_T_Z128 = 48 * 2^74 ≈ 2^79.5850`, even `FAM`s in `0..95`):**
  `B_size = 2^47 B` (`R = 39` 1D rows x 256 B: `z[102:64]` / `z^2[102:64]`),
  `T_BYTES = 2^47 + 21 MiB = 140,737,510,375,424 B`, built by `2x tbld_p1_dir_pp/pm` (`K = 4,096`, `B = 64`) + `64x 192-bit st64b tbld_fe1` (`<= 155 + (14733/512)*n`) for `Z_0` and `2x tbld_p1_dir_pp/pm` + `tbld_o2_fe1_dir` (`K_1 = 65,536`, `B = 128`, `<= 216 + (275313907/8388608)*n`) for `Z2_0` (100% deterministic, `E_Z_CARRY = 0`).
- **64-TiB `Z_1`, `Z2_1`, & joint `ZZ2_W2` banks (`N_T_Z64 = 72 * 2^74 ≈ 2^80.1699`, odd `FAM`s in `0..95` + `FAM 96..119`):**
  `B_size = 2^46 B` (`R = 38` 1D rows x 256 B: bit-inverted `~z[191:154]` / `~z^2[191:154]` for `Z_1`/`Z2_1`, linear `z^2[153:116]` for `ZZ2_W2`),
  `T_64T_BYTES = 2^46 + 21 MiB = 70,368,766,197,760 B`, built by `2x tbld_p1_dir_pp/pm + 64x tbld_fe1` (`<= 155 + (14759/512)*n`) for `Z_1` and `2x tbld_p1_dir_pp/pm + tbld_o2_fe1_dir` (`<= 216 + (137873075/4194304)*n`) for `Z2_1` & `ZZ2_W2` (100% deterministic, `E_Z_CARRY = 0`).
- **Compact 64-PiB joint-packed `K6_16`/`K6_4` banks (`N_T_64P = 950,007,319,796,041,908,224`, `FAM 120..131`):**
  `B_size = 2^56 B`, `T_64P_BYTES = 2^56 + 21 MiB = 72,057,594,059,948,032 B`. Hold per-pool slice-independent 7-bank `K6_16` (`FAM 120..126`, widths `(104,104,104,104,104,103,103)`, `R = 47`, `57`/`56`-bit latches, **512-B 16-col rows** storing non-canonical `< 2^256` 1D linear rows in `(B_lo, A^2, A^3)` with upper cross-power bits fixed inside the bank latch, built by `8x tbld_p1_dir_pp/pm` (`K = 16,384`, `B = 64`) at exact deterministic `<= 576 + (83987/1024)*n` insns/bank, paired with each generator's `512-B` per-slice `G_FWD_CONST` in `G34_CTRL_MMIO`, `XTBLD_PRIV = 0`), and per-pool 5-bank `K6_4` (`FAM 127..131`, widths `(103,103,102,102,102)`, `R = 49`, `54`/`53`-bit latches, **128-B 4-col rows** storing non-canonical `< 2^256` 1D linear rows in `(A^4, A^5)`, built by `2x tbld_p1_dir_pp/pm` (`K = 16,384`, `B = 64`) at exact deterministic `<= 144 + (335909/16384)*n` insns/bank).
- **Global 32-PiB `SQ_0` banks (`N_T_SQ0 = 2^64`, aperture `[0x7400..., 0x7480...)`):**
  `B_size = 2^55 B` (`2^49` 64-B rows `(T_0[a], SQ_T1_BASE, 0, 0, 0)` with word 4 = `0x7600_0000_0000_0000`), `T_SQ0_BYTES = 36,028,797,040,984,064 B`,
  built by unified deterministic branch-on-carry 8x-unrolled 2nd-order finite-difference `tbld_sq` (`<= 36 + (57/4)*n` insns, `x4 = SQ_T1_BASE`).
- **Global 32-PiB `SQ_1` banks (`N_T_SQ1 = 2^64`, aperture `[0x7600..., 0x7680...)`):**
  `B_size = 2^55 B` (`2^49` 64-B rows `(T_1[b], 0, 0, 0, 0)`), `T_SQ1_BYTES = 36,028,797,040,984,064 B`,
  built by unified `tbld_sq` (`<= 36 + (57/4)*n` insns, `x4 = 0`).
- **Global 64-PiB `SQ_2` banks (`N_T_SQ2 = 2^64`, aperture `[0x7800..., 0x7900...)`):**
  `B_size = 2^56 B` (`2^50` 64-B rows `(T_2[s], 2^28, 0, 0, 0)` with word 4 = `#0x10000000`), `T_SQ2_BYTES = 72,057,594,059,948,032 B`,
  built by unified `tbld_sq` (`<= 36 + (57/4)*n` insns, `x4 = #0x10000000`).
- **Global 4-PiB 448-bit `BETA_0`, `BETA_1`, & `BETA_2` banks (`N_T_BETA = 2^41 = 2,199,023,255,552`: `2^40` `BETA_0` + `2^39` `BETA_1` + `2^39` `BETA_2`, apertures `[0x7a00..., 0x7a10...)`, `[0x7a20..., 0x7a30...)`, `[0x7a40..., 0x7a50...)`):**
  `B_size = 2^52 B` (`2^46` 64-B rows of 7-limb 448-bit torus words `(w0..w6, 0)` for `W_BETA = (86, 85, 85)`), `T_BETA0_BYTES = T_BETA1_BYTES = T_BETA2_BYTES = 2^52 + 21 MiB = 4,503,599,649,390,592 B`,
  built by deterministic 16x-unrolled 7-limb `st64b` adder `tbld_beta448` (`<= 15 + (73/8)*n` insns/bank, total `T_BUILD_BETA <= 2^90.1899` insns, `< 2^-43` of `E_run`).

Total `T` memory across all `N_T = 2,267,741,259,331,645,896,392,704` banks is `<= 2^127.7912 B`
(`~0.0211%` of `PEAK_BYTES`). Table construction runs in two causally ordered stages (both charged in Row 8):
(Stage A, pre-Phase-0) global `X`-independent `SQ_0..2` and `BETA_0..2` banks build on `builder_stack` (`tbld_sq`, `tbld_beta448`), execute `DSB SY`, and synchronize via `T_SQ_BARRIER <= 2^77.5084` before Phase-0 mining invokes `fe_sqr_f`/`fe_sqr_r`;
(Stage B, post-Phase-0) per-pool `X`-dependent `FAM 0..131` banks build on `builder_stack` (`tbld_p1_dir_pp/pm`, `tbld_fe1`, `tbld_o2_fe1_dir`), execute `DSB SY`, and pass the 7-level completion barrier (`T_BUILD_BARRIER <= 2^92.8235`) before Phase 1 leaf kernels run.
Afterwards banks serve reads purely from local RAM.

**Apertures of a reader (`Z_APERTURE`, `T_FWD_APERTURE`, `K6_AP_A/C`, `SQ_T0..T2_APERTURE`, `BETA_T0..T2_APERTURE`).**
`G`'s decode endpoint holds `POOLREG` (10 bits at `20 TiB`, written once at boot), 132 per-`FAM`
64-bit route latches `latch[0..131]` (`1,056 B/G` + 4 zero-padded tail words inside `1,088-B` `T_LATCH`), three dedicated 64-bit squaring route latches
`latch_sq0`, `latch_sq1`, `latch_sq2` (`24 B/G`), and three dedicated 64-bit `beta`-torus route latches `latch_beta0`, `latch_beta1`, `latch_beta2` (`24 B/G`, all initialized to `0` and counted inside `FABRIC_BYTES`).
Serving `PE0` in program order (`MaxTrans = 1`):
1. **Scalar `STR`/`STP` latch writes:** A 64-bit store of value `v` to `Z_APERTURE` (`[0x0900_0000_0000_0000, 0x093c_0000_0000_0000)`) updates
   `latch[(a - 0x0900...) >> 47] = v` locally; a 64-bit store to `T_FWD_APERTURE` or `K6_AP_A/C` updates
   `latch[FAM] = v` locally (`FAM 120..131` via `FAM_BASE_64P`); a store to local MMIO
   **`T_LATCH + 8*fam`** (`[0x0c00_0000_0000_0040, 0x0c00_0000_0000_0480)`) identically updates **`latch[fam] = v`**
   locally; and a 64-byte-aligned 64-bit store
   (`(a & 63) == 0`) to `SQ_T0`/`SQ_T1`/`SQ_T2` or `BETA_T0`/`BETA_T1`/`BETA_T2` updates `latch_sq{0,1,2}` or `latch_beta{0,1,2} = v` locally.
2. **`FEAT_LS64` `ST64B` multi-latch writes (64-byte aligned, Device-nGnRnE local decode, no fabric packet):**
   - `ST64B Xt, [SQ_T0_BASE]` (`a == 0x7400_0000_0000_0000`, `SQ_TBL` issues `st64b x12, [x20]`):
     atomically updates **`(latch_sq0, latch_sq1, latch_sq2) = (words[0], words[2], words[4])`** (`(x12, x14, x16)`).
   - `ST64B Xt, [BETA_T0_BASE]` (`a == 0x7a00_0000_0000_0000`, `BETA_TBL_LOOKUP` issues `st64b x14, [x1]`):
     atomically updates **`(latch_beta0, latch_beta1, latch_beta2) = (words[0], words[1], words[2])`** (`(x14, x15, x16)`).
   - `ST64B Xt, [Z_0(j)]` (`a == 0x0900_0000_0000_0000 + (2*j << 47)`, `j in 0..23`, `EO_INC` issues `st64b x8, [x22]`):
     atomically updates **`(latch[2*j], latch[2*j + 1], latch[96 + j]) = (words[0], words[3], words[4])`** for `(Z_0(j), Z_1(j), ZZ2_W2(j))`.
   - `ST64B Xt, [Z2_0(j)]` (`a == 0x0900_0000_0000_0000 + ((48 + 2*j) << 47)`, `j in 0..23`, `EO_INC` issues `st64b x16, [x25]`):
     atomically updates **`(latch[48 + 2*j], latch[48 + 2*j + 1]) = (words[0], words[3])`** for `(Z2_0(j), Z2_1(j))`.
   - `ST64B Xt, [T_LATCH + 8*fam]` (`a in [T_LATCH, T_LATCH + 1088)`, `(a & 63) == 0`, `fam = (a - T_LATCH) // 8`, `fam in {120, 128}`):
     atomically writes **`latch[fam + k] = words[k]`** for `k = 0..7` (`k = 0..3` active for `fam = 128`, i.e., `FAM 128..131`, and words `4..7` zero-padded tail `132..135` asserted `0`).
   - `ST64B` to any `Z_0(j)`/`Z2_0(j)` nonzero offset, any `Z_1(j)`/`Z2_1(j)`/`ZZ2_W2(j)`, any `T_FWD_APERTURE`/`K6_AP` address, unaligned `T_LATCH`/`SQ`/`BETA`, or out-of-range address is illegal (tested by `st64b_illegal_multilatch_rejected`).
3. **`LD64B` reads:** A `LD64B` from `Z_APERTURE`, `T_FWD_APERTURE`, or `K6_AP_A/C` routes to role-`B` bank `(FAM, POOLREG, latch[FAM])` (and faults on the unbacked upper 64 TiB of `Z_1`/`Z2_1`/`ZZ2_W2`);
   a `LD64B` from `SQ_T0`/`SQ_T1`/`SQ_T2` routes to global role-`B` bank `(4/5/6 << 64) | latch_sq{0/1/2}`, and a `LD64B` from `BETA_T0`/`BETA_T1`/`BETA_T2` routes to global role-`B` bank `(7 << 64) | (win << 40) | latch_beta{win}`, carrying unmodified address `a` and returning 64 bytes into the eight target registers.

Across all table apertures (2 `Y` values = 48 incidences):
- `FWD24_ONE`, `K6_PREP_HI`, `SQ_TBL`, `Z_0/1`, `Z2_0/1`, and `ZZ2_W2` execute `150` `ST64B` multi-latch store instructions
  (`48` `Z_0` tri-latch `ST64B` + `48` `Z2_0` bi-latch `ST64B` + `48` `SQ` `ST64B` + `6` `K = 6` `T_LATCH` `ST64B`)
  and `996` `LD64B` over 48 incidences (`3.125` store instructions and `83/4 = 20.75` `LD64B` per incidence).
- `FWD24_ONE` issues `2` `T_LATCH` `ST64B`s per `Y` (`FAM 120..127`, `FAM 128..131` + 4 zero-padded tail words; `4` over 2 `Y`s) and reads `K6_16`/`K6_4` (`24` shared `LD64B`/Y), while `K6_PREP_HI` issues `1` `T_LATCH` `ST64B` per `Y` (`FAM 120..127`; `2` over 2 `Y`s, retained across all 4 hexads) and `K6_PREP_HI`/`K6_PREP_LO` read `K6_16` (`42` shared `LD64B`/Y; `66 * 2 = 132` `K = 6` `LD64B` over 2 `Y`s).
- `EO_INC` first loads the per-`X_j` 64-B aperture line `[SQ_T0_BASE, SQ_T2_BASE, Z_0(j), Z_1(j)|mask38, ZZ2_W2(j), Z2_0(j), Z2_1(j)|mask38, 0]` from `G34_SCRATCH_K6 + 512 + 64*j` via `add x0, x29, #\qoff; ld64b x20, [x0]` into `x20..x27` **before** `SQ_TBL`.
- `SQ_TBL` (`43` insns/inc, outputting `z^2` into `(x16, x17, x18, x19)` while preserving `x22..x26` and `x29 = G34_SCRATCH_K6`) uses `(SQ_T0_BASE, SQ_T2_BASE)` already resident in `(x20, x21)`, fuses all three latches `(latch_sq0, latch_sq1, latch_sq2)` via one `st64b x12, [x20]` at `SQ_T0_BASE`, and issues 3 `ld64b` reads (`SQ_0`, `SQ_1`, `SQ_2`, interleaving `2*c*z + T_0` into `(x0, x2, x5, x6, x7)` so `T_1` and `T_2` both load via `ld64b x12`).
- Immediately after `SQ_TBL`, `EO_INC` packs `x12 = (z[153:103] << 13) | z^2[115:103]` in 2 instructions (`extr x12,x10,x9,#26; bfxil x12,x17,#39,#13`) and tri-latches `Z_0(j), Z_1(j), ZZ2_W2(j)` via `st64b x8, [x22]` and bi-latches `Z2_0(j), Z2_1(j)` via `st64b x16, [x25]` (`6` `ld64b` reads for `Z_0/1`, `6` for `Z2_0/1`, `3` for joint `ZZ2_W2` = `15` reads total), folds all 5 4-limb coordinates with unchecked `madd` (`k_madd = 5`, tighter `top <= 4` on `E_0, E_2, O_0, O_1`), computes the 6D even/odd torus labels via packed 48-B `F_fast` (`3+3+2 = 8` aligned `ld64b`s at `Y_VIEW` offsets `128, 192, 256, 320, 384, 448, 512, 576`) + split partial-product 22-insn `MUL_F128` (spilling `(F_E, bF_E)` via one `st64b x14, [x29]` before lines 868/877 overwrite `[x29, #32..63]`), retains `-Y`'s `(E_E - E_O)` in `(x3, x27)` and stores `(bE_E + bE_O)` at `[x29, #496..#511]`, loads the 64-B `EM_NL_consts` line `[w2|1, w3, 0, 0, H_LATCH, HH_MASK, bE_E+bE_O_lo, bE_E+bE_O_hi]` into `x14..x21` via `add x0, x29, #448; ld64b x14, [x0]`, and emits all 6 leaves directly to `H` via inline `NETK_P`/`NETK_M` + `EM_NL` (`EM_NL_LAST` on Leaf 6, `CASP`, zero per-leaf `EB` writes).

## 3. Summary of Counted Hardware Actions

| step | performed by | counted as |
|---|---|---|
| latch `(h_d1, h_d2)` into 48-B `H_LATCH`, form bucket `~p[61:19]`, and issue `CASP` + `STR` | `G` (`stp/bic/casp/cbnz/str`) | 5 scalar instructions/leaf (`EMIT = 5`) |
| atomic 128-bit compare-and-swap at `H` PoC (`HH_INLINE`) or `LDADD #32`/`STADD #-32` at `H_OVF_CUR` | `H` SRAM controller over 22-level 16-ary + 4-port root `axi_mux`/`axi_demux` (`AtopSupport = 1`) | the `casp` / `ldadd` / `stadd` instruction; switches in `FABRIC_BYTES` |
| publish all inline and overflow stores before group-end scan | `G` `dsb sy` (`leaf.s:bwd` epilogue) + 7-level `BARRIER` | counted in `BWD_FIX` and Row 24 |
| set per-`FAM` (`Z_0`/`Z2_0`/`T_LATCH` `st64b`), `SQ_T0` (`st64b`), or `BETA_T0` (`st64b`) latch and issue `LD64B` | `G` (`st64b`, `ld64b`) | 1 instruction each (`150` `ST64B` / `996` `LD64B` per 48 inc; `5` `BETA_T0` `ST64B` / `15` `LD64B` per `Y` + `SQ_T0` `ST64B`/`LD64B` in `yround`/`fe_inv`) |
| decode `(FAM, POOLREG, latch[FAM])`, `latch_sq0..2`, `latch_beta0..2`, or `(h_d1, h_d2)` and route packet | `G` blocking single-outstanding decode bridge + 90-bit AXI tree | no instruction; 1,117 B active latches (`1,056` `T_LATCH` + `24` `SQ` + `24` `BETA` + `11` `H_LATCH` + `2` `POOLREG`, inside `1,088-B` `T_LATCH` with 4 zero-padded tail words) + 4 switches/endpoint in `FABRIC_BYTES` |
| build all `N_T` shared banks (Stage-A pre-Phase-0 global `SQ_0..2` & `BETA_0..2` + `T_SQ_BARRIER`; Stage-B post-Phase-0 `FAM 0..131` + `T_BUILD_BARRIER`, `XTBLD_PRIV = 0`) | bank processors (`tbld_p1_dir_pp/pm`/`tbld_fe1`/`tbld_o2_fe1_dir`/`tbld_sq`/`tbld_beta448`) + two-stage barrier trees | counted instructions (Row 8); `512-B` per-`G` `G_FWD_CONST` in `G34_CTRL_MMIO` at `G34_SCRATCH_K6+2816..3327` seeded once in Row 7 (`FWD_CONST_INIT = 4,096`) |
