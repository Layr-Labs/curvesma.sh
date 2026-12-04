# Memory Fabric and Explicit Scalar Services (Direct Lock-Free `G -> H` Flat 64-Bit Analytical Machine)

This document specifies the memory-fabric construction and explicit scalar service
bindings used by this 4-strip L2/Schmidt `HH_INLINE` (`HB = 43`), `BT1`-word-4 `ROWSG`,
`P1_3WIN (101, 101, 54)` 1-EiB zero-latch, and global `W = 115` `SQ_TBL` stored-leaf search.
Building on `e52fb5f3` (`122.885319192516393`), `8f3df51a` (`122.897053444563165`), `4ba1c1a0` (`122.913322309625779`),
`9eedf288` (`123.013427197172411`), `d3525e89`, `33d00789`, `283cdacf`, and `4e2d5241`,
it provides two global read-only squaring apertures (`SQ_T01` at `[0x8000..., 0x8200...)` and
`SQ_T2` at `[0x8400..., 0x8800...)`, with dedicated 64-bit route latches `latch_sq01` and
`latch_sq2`), six 1-EiB zero-latch `P1_W2` apertures at 1-EiB slots `{0x1, 0x9, 0xa, 0xb, 0xc, 0xf} << 60`,
the relay-free `G -> H` atomic architecture (`N_REL = 0`, 48-byte local MMIO `H_LATCH` `STP`,
128-bit `CASP` into 4-strip `HH_INLINE` `256 TiB/H`, 64-bit `LDADD #32` into `H_OVF_CUR`),
32 per-`FAM` table latches `latch[0..31]`, global `BT` at `FAM = (30, 31)` (with `BT1` word 4)
+ private `BT2_26_PRIV` at `[0, 4 GiB)`, and per-pool `P1` `(101, 101, 54)`.

Every payload transfer, route-register update, atomic memory operation, software dispatch,
command, acknowledgement, and wait is executed by a counted scalar AArch64 instruction.
No memory write waits for software `RET`; bus responses acknowledge only the underlying
memory, atomic, or register transaction.

## 1. Local 64-Bit Flat Address Spaces and 90-Bit Shared Fabric Routing

Each processor accesses a uniform 64-bit flat analytical local address space `[0, 2^64)`
(disclosed as an analytical machine convention in `proof.md` Section 2, with only
explicitly backed regions counted in `PEAK_BYTES = 2^138.895373 B < 2^142 B`). A CPU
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
- `N_T = 7,253,628,830,764,859,453,014,016` (`2^82.5850`) shared table banks (Section 2.3):
  `N_T_LARGE = 37,019,588,936,985,477,120` (`2^65.0049`) 128-PiB banks,
  `N_T_W0 = 6 * 2^79` (`2^81.5850`) 8-TiB `P1` W0 banks,
  `N_T_W1 = 6 * 2^79` (`2^81.5850`) 8-TiB `P1` W1 banks,
  `N_T_W2 = 196,608` (`6 * 2^15`) 1-EiB zero-latch `P1` W2 banks,
  `N_T_SQ01 = 2^64` 128-PiB global `SQ_01` banks, and
  `N_T_SQ2 = 2^64` 256-PiB global `SQ_2` banks.

All `B` and `T` endpoints occupy pairwise-disjoint slices of the 88-bit index space under
role code `B = 3` (`< 2^88`, verified by `certificate.py: c_t_bank_field`):
- Archive banks `B`: `[0, 2^58)` via `(owner48 << 10) | bank10`.
- Per-pool compact tables `E, G, F, fwd, P1_W2` (16 sub-families `sf in 0..15`,
  `pool < 2^15`, `bank < 2^40`): `[2^58, 3 * 2^58)` via `2^58 + ((pool << 44) | (sf << 40) | bank)`.
- Global `BT` windows 0 and 1 (`FAM in {30, 31}`, pool-independent, `L < 2^64`):
  `[2^65, 2^66)` via `((2 + (FAM - 30)) << 64) | L`.
- Global `SQ_01` and `SQ_2` squaring banks (pool-independent, `L < 2^64`):
  `[2^66, 2^67)` via `(4 << 64) | L` for `SQ_01` (`[2^66, 5*2^64)`) and `(5 << 64) | L` for `SQ_2` (`[5*2^64, 6*2^64)`).
- Per-pool `P1` windows 0 and 1 (`12` sub-families `idx = 1 + 2*j + k in 1..12`,
  `pool < 2^15`, `L < 2^64`): `[2^79, 13 * 2^79)` via `(idx << 79) | (pool << 64) | L`.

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
per-switch state is at most `22 KiB < 64 KiB`. For `E = ALLN + N_BANK + N_T + 1 = 2^88 + 2*2^58 + N_T + 1 ≈ 1.0234 * 2^88`
physical endpoints, a full padded 90-bit tree (22 16-ary levels + 4-port root) has
`2*(1 + 4*(16^22 - 1)/15) ≈ 0.5333 * 2^88 < 4*E` internal switches (`> 7.5x` headroom);
reserving 4 switches of `64 KiB` plus `1 MiB` of bridge/control state per endpoint is
strictly conservative and totals `FABRIC_BYTES <= 2^108.3554 B`, included inside
`PEAK_BYTES = 2^138.895373 B < 2^142 B`.

## 2. Endpoint Decode, Direct Lock-Free `G -> H` Atomics, and Table Aperture

### 2.1 Direct Lock-Free `G -> H` Leaf Delivery (`CASP` + 48-Byte `H_LATCH` `STP` + `LDADD`)

Eliminating the relay tier removes `H1`, `H2U`, `LC1`, `LC2`, `RC2`, `E2P`, `DPW_RCB`, and
every `K1`/`K2B` block-flush handshake (`FLUSH`, `FLUSH2`, `h2s`, `dlvh`, `fin1`, `fin`).
Instead, each generator `G` has four non-RAM decode apertures mapped into its flat 64-bit
space (`certificate.py: SERVICE_ALIASES`, checked disjoint from all backed `G` RAM), replacing
the prior `1,024 TiB` `H_LATCH_NORM`/`H_LATCH_INV` apertures with a single **48-byte** local
MMIO register block `H_LATCH`:

| `G` aperture | Address interval (half-open) | Width | Semantics |
|---|---|---|---|
| `H_LATCH` | `[0x2000_0000_0000_0000, 0x2000_0000_0000_0030)` | 48 B | Six 8-B MMIO register aliases: `+0`/`+16` set `h_d1 = w >> 20`; `+8`/`+40` set `h_d2 = w >> 20`; `+24` sets `h_d2 = (~w) >> 20`; `+32` sets `h_d1 = (~w) >> 20` |
| `T_LATCH` | `[0x2000_0000_0000_0040, 0x2000_0000_0000_0140)` | 256 B | 32 8-B MMIO direct-write aliases to `latch[0..31]`: `T_LATCH + 8*fam` sets `latch[fam] = w` (`P1_W2` zero-latch FAMs and unused FAMs rejected; enables `STP` fusion of adjacent FAM pairs in `P1_3WIN`, `BLK3F_FUSED`, and `fwd`) |
| `H_HH_APERTURE` | `[0x3000_0000_0000_0000, 0x3001_0000_0000_0000)` | 256 TiB | Forwards `CASP` / `STP` at offset `off` to home `(h_d1, h_d2)` at `HH_INLINE + off` |
| `H_OVF_CUR_APERTURE` | `[0x3200_0000_0000_0000, 0x3200_0000_0000_1000)` | 4 KiB | Forwards `LDADD #32` / `STADD #-32` to home `(h_d1, h_d2)` at `H_OVF_CUR` (`0x3200_0000_0000_0000`) |
| `H_OVF_BUF_APERTURE` | `[0x3400_0000_0000_0000, 0x3404_0000_0000_0000)` | 1 PiB | Forwards `STP` at offset `off` to home `(h_d1, h_d2)` at `R2_OVERFLOW + off` |

**Per-initiator latch registers (explicit analytical machine premise).** `G`'s decode endpoint
holds one private 88-bit home route latch `(h_d1[43:0], h_d2[43:0])` (11 bytes, counted in
`FABRIC_BYTES`), exposed via six 8-byte MMIO write aliases inside `H_LATCH` (`48 bytes`). Under
the blocking in-order bridge premise above, each `STP` (`stp \a,\c,[x20]` in `LJ0C`,
`stp \d,x0,[x20,#16]` in `SLH`, `stp x0,\b,[x20,#32]` in `SLV`, `stp x15,x14,[x20]` in
`xemit_ovf`) updates both `h_d1` and `h_d2` locally with zero fabric traffic before the next
instruction issues — working identically even when `STP` retires as two sequential 64-bit
local stores (no 128-bit single-copy atomicity premise is needed) — and every subsequent remote
`CASP`/`LDADD`/`STADD`/`STP` captures its route on issue and completes at the destination home's
PoC before `dsb sy` and the group-end `BARRIER`. Slots `+24` (`H_D2_INV`) and `+32` (`H_D1_INV`)
apply bitwise NOT to the stored 64-bit word before extracting bits `[63:20]`, matching `SLH`/`SLV`
where the third coordinate is held inverted (`~L_hat`), eliminating `and`/`bic` and freeing `x1`
and `x21` in `keys` to hoist `H_OVF_CUR` and `H_OVF_BUF_END`.

**AXI5 remote atomic semantics (`AtopSupport = 1`).** Each home `H` backs:
- `HH_INLINE`: `[0x3000_0000_0000_0000, 0x3001_0000_0000_0000)` (`2^43` 32-byte slots = `256 TiB`,
  indexed by `~p[61:19]`, i.e., `bic \s, x4, \p, lsr #14` with `x4 = 0x3000_ffff_ffff_ffe0`).
  Each 32-byte slot stores `[+0..15] = (w2, w3)` (16-byte aligned) and `[+16..31] = (q, p)`.
- `H_OVF_CUR`: `[0x3200_0000_0000_0000, 0x3200_0000_0000_1000)` (single 64-bit cursor
  initialized to `0x3400_0000_0000_0000`).
- `R2_OVERFLOW`: `[0x3400_0000_0000_0000, 0x3404_0000_0000_0000)` (`CAP_H = 2^45` 32-byte
  slots = `1 PiB`, end `0x3404_0000_0000_0000`).

On the hot leaf-emission path (`kernels/leaf.s: EM_NL`, 5 instructions/leaf):
1. `G` executes a single `STP` into `H_LATCH` (`[x20]`, `[x20,#16]`, or `[x20,#32]`) to set
   `(h_d1, h_d2)` (1 instruction).
2. `G` computes `s = 0x3000_ffff_ffff_ffe0 & ~(p >> 14)` (`bic`, 1 instruction) and issues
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
   - **Occupied bucket (`o0 != 0`, CASP loser, cold path `hh_cold`, `+6` instructions normal = `H_HIT_DELTA`, `+7` saturated):**
     using hoisted `x1 = 0x3200_0000_0000_0000` (`H_OVF_CUR`) and `x21 = 0x3404_0000_0000_0000`
     (`H_OVF_BUF_END`), `G` sets `x0 = 32` and executes `ldadd x0, x18, [x1]` (AXI5
     `AtomicLoad`, `AWATOP = 6'b100000`, `ADD`), atomically returning the previous cursor in
     `x18` and advancing `H_OVF_CUR` by 32 at `H`'s PoC. `G` checks `cbhs x18, x21, hdrop`:
     if below the cap, `G` writes `stp x2, x3, [x18]` and `stp \q, \p, [x18, #16]` into its
     exclusively allocated 32-byte slot in `R2_OVERFLOW`; if saturated (`x18 >= 0x3404_0000_0000_0000`),
     `G` writes **nothing** to `R2_OVERFLOW` and executes `movn x0, #31; stadd x0, [x1]` (AXI5
     `AtomicStore`, adding `-32 mod 2^64` back to `H_OVF_CUR`). Both paths reload `(x18, x19) = (0, 0)`
     via `ldp x18, x19, [sp]` (backed by one-time boot zeroing `yboot_yzero` of `[+0..+15]` across all
     `2^26` 512-B slots of owner Buffer A / member `YVIEW`, which `yreceive_owner` never overwrites and
     caps at `count <= 2^26 - 1`) before returning to the leaf loop (`7` insns normal vs `1` `stp` ->
     `H_HIT_DELTA = 6`; `8` insns saturated -> `+1` in `W_DET_MAX`). Phase 0 `xemit_ovf` uses the
     identical `cbhs` + `movn x0, #31; stadd` bounce-back and 48-byte `H_LATCH` `STP`.

**Pathwise non-wrapping proof for `H_OVF_CUR`:** Let `c_0 = 0x3400_0000_0000_0000`,
`E = 0x3404_0000_0000_0000`, and `m(t) <= NODES = 2^58` be the number of generators currently
between an overshooting `ldadd #32` (which returned `old >= E`) and its matching `stadd #-32`.
Every non-overshooting `ldadd #32` had `old <= E - 32` so its post-state is `<= E`; every
overshooting `ldadd #32` increments both `H_OVF_CUR` by `+32` and `m(t)` by `+1`, and its
matching `stadd #-32` decrements both by `-32` and `-1`. By induction on serialized PoC
atomics, at every instant `c_0 <= H_OVF_CUR(t) <= E + 32 * m(t) <= 0x3404_0000_0000_0000 + 32 * 2^58 = 0xb404_0000_0000_0000 < 2^64`,
so `H_OVF_CUR` **never wraps mod `2^64`** on any execution path (even under full adversarial
collision storms), no generator ever observes an in-bounds `old < E` after saturation, and
after all generators finish (`m = 0`), `H_OVF_CUR <= E` identically.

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
packs `[1, H_lo, H_hi, w2, w3, reply_va]` verbatim via `REQPUT_P4` (preserving the raw tagged
`w2`, including bit 0 and bit 63 = bit 35 of `k - 1`, which `G`'s request server masks with
`~1` on decode; `REQPUT_P0` likewise packs raw `(w2, w3)` with bit 63 masked on decode), and
extracts the 58-bit `G_id` directly via `ubfx` (ordinary: `1024*c + m`; mining: `w2[57:0]`).
On `G`, `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into the 64-byte `REQ_64B` slot, and
`sendh_from_req` (falling through into `sendh`) loads `H_lo, H_hi, reply_va` directly from that
queued `REQ_64B` slot `[x10]` in AArch64 assembly to send the 48 reply messages (ordinary) or 1
canonical `A(X)` message (mining) back to `H` using the 90-bit role-`H` tag `(H_lo, (2 << 24) | H_hi)`.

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

### 2.2 Owner-Shared `Y` Transport, `576`-B `EB`, and Generic Scalar Service (`MSG = 256`)

The `Y` staging and archive layer keeps `N_CLUST = 2^48` (33 slice bits, 15 low cluster
bits), `G_GROUPS = 45,000` (`m_g = floor(Q1GD * (g/45000)^(24/32))`, `Q1GD = 28,672,000,000,000`),
and `1,024` archive banks per owner (`bank = r >> 27`, `slot = r & (2^27 - 1)`, max 70
active banks). Each archive bank `B` keeps its unchanged five backed regions (`B_DATA`,
`B_META`, `B_INBOX`, `B_CTRL`, `B_CODE_GENERIC`, `4,611,686,020,628,348,928 B/bank`).

Updates for the 90-bit fabric and direct-home `keys`:
- **90-bit role-`B` command routes (`ystage.s`):** specialized archive commands set
  `role B = 3` at bit 24 of `dest_hi` (`orr x2, ..., #0x3000000`, matching `generic.s`'s
  `lsr x4, x3, #26`).
- **`576`-byte `EB` entries (`pointer_init.s`, `ytransport.s`, `leaf.s`):** each `EB` entry
  occupies `576` bytes (`9 * 64` B; `6 * 576 = 3,456 = 54 * 64` B per `Y`; `CH * 6 * 576 = 13.5 GiB << 128 GiB`
  inside `EB [42 TiB, 42 TiB + 128 GiB)`), with internal pointers seeded by
  `pointer_init.s:card44_init` (`card44_init_n`). Bytes `+512..543` hold `G_-` and bytes
  `+544..575` hold a static copy of `KFC` (`t128(x_X), t128(beta*x_X)`), allowing `KPH` to
  read both in a single `ld64b`; `keys` also borrows `sp = Y_VIEW` (deleting `KPH1`/`MHB1`
  and `str x29` in `fwd`, saving `4` insns/Y), inlines `PHP1..5` at `SLH e_m0..m4` with
  hoisted `T3` adds (`KEY_INC = 761/6`, `PJ_MEAN = 83/108`), and pairs with `8x`-unrolled
  `fwd`/`bwd` (`FWD_INC = 2577/48`, `BWD_INC = 31851/48` with `T_LATCH` `STP`, `BWDPK10` cleanup, `SQ_TBL`, and `BT1` word-4 checked `ROWSG`).
- **Generic bases:** `G` at `34 TiB + 0x7800000`, `H` at `2^55 - 32 MiB`, `B` at
  `2^62 + 2^34`, and `T` at `192 TiB + 20 MiB`. Generic messages remain charged at
  `MSG = 256` instructions each; callbacks keep `GEN_MUL = 912,688`, six
  `RESOLVE_RESERVE = 2^21` per resolve, and six `REQ_RESERVE = 4,096` per request.
- **Single-pool direct-home Phase 0 (`xemit_ovf`, `ovf_scan_p0`, `hh_ovf_clr`, `yhome_reset`):**
  In Phase 0, `G` executes 171-bit contiguous `xemit_ovf` (`8 + 14n` insns hot, `<= 8 + 15n` with saturated
  `STADD #-32` bounce-back, bounded by `XEMIT_HOT * n` (`XEMIT_HOT = 16`) for `n = PTS_MINE_CHAIN = 32,736`
  plus `NBATCH_MINE * 8` fixed call overhead), latching `(d1, d2) = (A[128:85], A[172:129])`
  via 48-byte `H_LATCH` `STP` and appending `[w2, w3, q = A[255:218] << 26, p = A[217:173] << 19]` directly to `R2_OVERFLOW` via `LDADD #32` at `H_OVF_CUR` —
  **never touching `HH_INLINE`**. After the Phase-0 barrier, `H` runs `ovf_scan_p0` using
  `HH_OVF` only (`HB_OVF = 41`, `16 TiB/H`, indexed by `~p[61:21]`), resolves candidates via
  `reqh0`/`pfilt`/`ptick` (preserving full 88-bit home IDs in `ptick -> dlvq` to the single global collector `psel_global`), runs
  `hh_ovf_clr` to zero only the `<= S_MINE_TOT` touched `HH_OVF` buckets, and runs
  `yhome_reset` to reset `H_OVF_CUR`, `ovf_frontier`, `cand_cur`, and `nx_cur`. Thus
  `ZERO_INIT` (`256 TiB` `HH_INLINE` + `16 TiB` `HH_OVF` = `272 TiB/H`) runs **only once**
  at startup!

### 2.3 Table Banks (Role `T`), 32 Per-`FAM` Route Latches, Six 1-EiB `P1_W2` Apertures, and Global `SQ_T01`/`SQ_T2`

**Banks.** Each table bank of family `FAM in 0..31` (24 active sub-aperture families inside
`[2^62, 2^63)`: `P1` W0/W1 in `2..18`, `20..22` `E`, `23..25` `G`, `26..27` `F`, `28..29` `fwd`,
`30..31` global `BT`) backs `[2^62 + (FAM << 57), 2^62 + (FAM << 57) + B_size)` plus `16 MiB`
`T_CTRL_CODE` (`[0x10000, 0x1010000)`) and `2 MiB` `T_GENERIC` (`192 TiB + 20 MiB`). The six
per-pool zero-latch `P1_W2` banks (`FAM in {4, 7, 10, 13, 16, 19}`) back six dedicated 1-EiB
apertures `P1_W2_AP_0..5` at slots `{0x1, 0x9, 0xa, 0xb, 0xc, 0xf} << 60`, and the two global
squaring families back `[0x8000_0000_0000_0000, 0x8200_0000_0000_0000)` (`SQ_01`) and
`[0x8400_0000_0000_0000, 0x8800_0000_0000_0000)` (`SQ_2`) alongside identical `T_CTRL_CODE` and
`T_GENERIC`. There are six bank classes (`certificate.py: T_SPEC`):
- **Large 128-PiB banks (`N_T_LARGE = 37,019,588,936,985,477,120 ≈ 2^65.0049`, 12 families):**
  `B_size = 2^57 B`, `T_BYTES = 2^57 + 21 MiB = 144,115,188,097,875,968 B`. Hold global `BT0`
  (`FAM = 30`, `R = 51`, `tbldf`) and bit-inverted `BT1` (`FAM = 31`, `R = 51`, physical row `~r`,
  `word 4 = umulh(d_hi, C0)`, built by `tbldf_bt1` at `10 + 42*n` insns), per-pool `E`/`G`/`F`
  (`R = 49`, 256-B rows), and per-pool `fwd` (`R = 50`, 128-B rows, `tbld`: `48 + 80*n`).
- **8-TiB `P1` W0 & W1 banks (`N_T_W0 = N_T_W1 = 6 * 2^79 ≈ 2^81.5850` each, 12 families):**
  `B_size = 2^43 B` (`R = 37` rows x 64 B: W0 2D `2^27 x 2^10`, W1 bit-inverted `~x5[63:27]`),
  `T_W0_BYTES = T_W1_BYTES = 2^43 + 21 MiB = 8,796,115,042,304 B`, built by deterministic
  branch-on-carry `tbld_p1` (`<= 52 + (131/8)*n` insns).
- **1-EiB zero-latch `P1` W2 banks (`N_T_W2 = 6 * 2^15 = 196,608`, 6 dedicated 1-EiB apertures `P1_W2_AP_0..5`):**
  `B_size = 2^60 B` (`R = 54` rows x 64 B, `1` bank per `(pool, X_j)`, zero latch stores!),
  `T_W2_BYTES = 2^60 + 21 MiB = 1,152,921,504,628,867,072 B`.
- **Global 128-PiB `SQ_01` banks (`N_T_SQ01 = 2^64`, aperture `[0x8000..., 0x8200...)`):**
  `B_size = 2^57 B` (`2^51` 64-B rows `(T_0[x], T_1[x])`), `T_SQ01_BYTES = 144,115,188,097,875,968 B`,
  built by deterministic branch-on-carry 8x-unrolled 2nd-order finite-difference `tbld_sq01` (`<= 52 + (105/4)*n` insns).
- **Global 256-PiB `SQ_2` banks (`N_T_SQ2 = 2^64`, aperture `[0x8400..., 0x8800...)`):**
  `B_size = 2^58 B` (`2^52` 64-B rows `(T_2[s], 0)`), `T_SQ2_BYTES = 288,230,376,173,731,840 B`,
  built by deterministic branch-on-carry 8x-unrolled 2nd-order finite-difference `tbld_sq2` (`<= 36 + (57/4)*n` insns).

Total `T` memory across all `N_T = 7,253,628,830,764,859,453,014,016` banks is `2^125.8584 B`
(`< 0.012%` of `PEAK_BYTES`). Before leaf kernels run, each bank's processor builds its rows on
`builder_stack` (`tbldk`, `tbld_p1`, `tbld_sq01`, `tbld_sq2`, `tbld`, `tbldf`, `tbldf_bt1`), ends
with `DSB SY`, and passes the 7-level completion barrier (`T_BUILD_BARRIER = 2^94.5009` insns in Row 8).
Afterwards banks serve reads purely from local RAM.

**Apertures of a reader (`T_APERTURE`, `P1_W2_AP_0..5`, `SQ_T01_APERTURE`, `SQ_T2_APERTURE`).**
`G`'s decode endpoint holds `POOLREG` (15 bits at `20 TiB`, written once at boot), 32 per-`FAM`
64-bit route latches `latch[0..31]` (`256 B/G`), and two dedicated 64-bit squaring route latches
`latch_sq01`, `latch_sq2` (`16 B/G`, all initialized to `0` and counted inside `FABRIC_BYTES`).
Serving `PE0` in program order (`MaxTrans = 1`):
1. A store of 64-bit value `v` to `[2^62, 2^63)` updates **`latch[a[61:57]] = v`** locally; a
   store to local MMIO **`T_LATCH + 8*fam`** (`[0x2000_0000_0000_0040, +256)`) identically updates
   **`latch[fam] = v`** locally (enabling one `STP` to update adjacent pairs `(fam, fam+1)` in
   program order on the blocking bridge with zero 128-bit single-copy atomicity premise); a
   store to `SQ_T01` (`[0x8000..., 0x8200...)`) updates **`latch_sq01 = v`** locally; a store to
   `SQ_T2` (`[0x8400..., 0x8800...)`) updates **`latch_sq2 = v`** locally (no fabric packet).
2. A `LD64B` from `[2^62, 2^63)` routes to role-`B` bank `(FAM, POOLREG, latch[FAM])`; a `LD64B`
   from `P1_W2_AP_j` routes directly to zero-latch role-`B` bank `(fam_p1(j, 2), POOLREG, 0)`; a
   `LD64B` from `SQ_T01` routes to global role-`B` bank `(4 << 64) | latch_sq01`; a `LD64B` from
   `SQ_T2` routes to global role-`B` bank `(5 << 64) | latch_sq2`, carrying unmodified address `a`
   and returning 64 bytes into the eight target registers.

Across all table apertures:
- `JK`, `fwd`, `P1`, `BT`, `SQ_01`, and `SQ_2` execute `256` 8-byte route-latch writes (`204` scalar
  store instructions after `52` `T_LATCH` `STP` fusions) and `384` `LD64B` over 24 incidences
  (`10.67` 8-byte latch writes / `8.50` store instructions and `16.0` `LD64B` per incidence).
- `SQ_TBL` (`48` insns/inc) issues 3 `str + ld64b` pairs per incidence (`T_0[a]`, `T_1[b]`, `T_2[a+b]`).
- `P1_3WIN` `(101, 101, 54)` performs 1 fused `STP` into `T_LATCH` for `(W0, W1)` (`W2` is 0-latch at
  `P1_W2_AP_0..5`), while `BG`'s `BLK3F_FUSED` performs 1 fused `STP` into `T_LATCH + 8*30` for
  `(BT0, BT1)` and reads `BT0 -> BT2 -> BT1` so `BT1` word 4 (`x16`) feeds checked `ROWSG` directly.

## 3. Summary of Counted Hardware Actions

| step | performed by | counted as |
|---|---|---|
| latch `(h_d1, h_d2)` into 48-B `H_LATCH`, form bucket `~p[61:19]`, and issue `CASP` + `STP` | `G` (`stp/bic/casp/cbnz/stp`) | 5 scalar instructions/leaf (`EMIT = 5`) |
| atomic 128-bit compare-and-swap at `H` PoC (`HH_INLINE`) or `LDADD #32`/`STADD #-32` at `H_OVF_CUR` | `H` SRAM controller over 22-level 16-ary + 4-port root `axi_mux`/`axi_demux` (`AtopSupport = 1`) | the `casp` / `ldadd` / `stadd` instruction; switches in `FABRIC_BYTES` |
| publish all inline and overflow stores before group-end scan | `G` `dsb sy` + 7-level `BARRIER` | counted in `KEY_FIX` and Row 25 |
| set per-`FAM` (`T_AP` `str` or `T_LATCH` `stp`) or `SQ_T01`/`SQ_T2` latch and issue `LD64B` | `G` (`str`/`stp`, `ld64b`) | 1 instruction each (`204` store insns / `256` latch writes, `384` `LD64B` per 24 inc) |
| decode `(FAM, POOLREG, latch[FAM])`, `P1_W2_AP_j`, `latch_sq01/sq2`, or `(h_d1, h_d2)` and route packet | `G` blocking single-outstanding decode bridge + 90-bit AXI tree | no instruction; 285 B latches (`256` `T_LATCH` + `16` `SQ` + `11` `H_LATCH` + `2` `POOLREG`) + 4 switches/endpoint in `FABRIC_BYTES` |
| build all `N_T` shared banks + private tables + `DSB SY` + `T_BUILD_BARRIER` | bank processors (`tbldk`/`tbld_p1`/`tbld_sq01`/`tbld_sq2`/`tbld`/`tbldf`/`tbldf_bt1`) + barrier tree | counted instructions (Rows 8 and 9) |
