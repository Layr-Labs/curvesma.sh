# Memory Fabric and Explicit Scalar Services (Flat 64-Bit Analytical Machine)

This document specifies the memory-fabric construction and explicit scalar service
bindings used by this flat64 three-window stored-leaf search, combining the shared
table-bank architecture of `d3525e89`/`33d00789` (extended here with `FAM`-in-address
sub-apertures, raw 64-bit route latches, global `BT` `(115,115,26)` and per-pool `P1`
`(96,96,64)`, Section 2.4) with the `K1 = 4,096` / `K2B = 16,384` block transport of
`a8c8101e` and 1-record-direct `HCHGI`. It adapts the explicit scalar push/ACK fabric
of `283cdacf` (`soispoke`) to the uniform 64-bit flat analytical address space
(`[0, 2^64)` per processor, matching the disclosed convention of submission `4e2d5241`)
with `NODES = 2^58` arithmetic generators and explicit `TBZ`/`TBNZ` block-end checks
(no VMSAv9-128 stage-1 permission faults or tail aliases).

Every payload transfer, route-register update, software dispatch, command,
acknowledgement, and wait is executed by a counted scalar AArch64 instruction.
No memory write waits for software `RET`; bus responses acknowledge only the
underlying memory or register transaction.

## 1. Local 64-Bit Flat Address Spaces and Shared Fabric Routing

Each processor accesses a uniform 64-bit flat analytical local address space
`[0, 2^64)` (disclosed as an analytical machine convention in `proof.md` Section 2,
with only explicitly backed regions counted in `PEAK < 2^138` bytes). A CPU
transaction enters one local decode endpoint whose fixed range decode selects
either local RAM/registers or the shared fabric.

A fabric packet carries:
- a 64-bit destination-local address (`ADDR_WIDTH = 64`),
- a fixed port class, and
- an 84-bit destination tag `(role[1:0], index[81:0])` with role codes
  `G = 0`, `R = 1`, `H = 2`, `B = 3`, zero-extended for smaller roles.

There are `NODES = 2^58` arithmetic generators (`0 .. 2^58 - 1`), one additional
control-only `G` endpoint numbered `2^58` (carrying a full reserved `G` state
allowance and zero arithmetic chains), `N_REL = 2^40` relays (`0 .. 2^40 - 1`),
`N_HOME = 2^82` homes (`0 .. 2^82 - 1`), `2^58` archive banks `B`, and
`N_T = 3,626,814,415,382,430,531,715,072` (`2^81.5850`) shared table banks (Section 2.4):
`N_T_LARGE = 36,956,538,543,007,596,544` (`2^65.0025`) 128-PiB banks and
`N_T_SMALL = 12 * 2^78 = 3,626,777,458,843,887,524,118,528` (`2^81.5850`) 256-GiB banks.
All `B` and `T` endpoints occupy pairwise-disjoint slices of the 82-bit index space
under role code `B = 3` (`< 2^82`):
- Archive banks `B`: `[0, 2^58)` via `(owner48 << 10) | bank10`.
- Per-pool compact tables `E, G, F, fwd, P1_W2` (16 sub-families `sf in 0..15`,
  `pool < 2^14`, `bank < 2^40`): `[2^58, 2^59)` via `2^58 + (pool << 44 | sf << 40 | bank)`.
- Global `BT` windows 0 and 1 (`FAM in {0, 1}`, pool-independent, `L < 2^64`):
  `[2^65, 2^66)` via `((2 + FAM) << 64) | L`.
- Per-pool `P1` windows 0 and 1 (`12` sub-families `idx = 1 + 2*j + k in 1..12`,
  `pool < 2^14`, `L < 2^64`): `[2^78, 13 * 2^78)` via `(idx << 78) | (pool << 64) | L`.

Because `13 * 2^78 < 2^82`, all four ranges are pairwise disjoint and fit inside the
unchanged 82-bit index field (`certificate.py: c_t_bank_field`). Unused indices are
decode errors. Sideband route tags are fixed endpoint wires/register outputs, not
arbitrary-width scalar CPU ALUs. Variable destination identifiers are written by
counted scalar stores to local route registers before sending.

Routing uses a shared fan-in tree of 16-input AXI multiplexers (`axi_mux`)
followed by a fan-out tree of 16-output AXI demultiplexers (`axi_demux`, PULP AXI
commit `ee000c0eba9e1c2b6ffdab163a2957419d143461`), decoding successive 4-bit
slices of the 84-bit destination tag over 21 levels. Instantiating
`MaxTrans = 1`, `MaxWTrans = 1`, `UniqueIds = 1` enforces one locally outstanding
transaction per direction per bridge so no `2^ID` counter array is required.

Channel bit budget at each switch: `DATA_WIDTH = 512`, `ADDR_WIDTH = 64`,
`ID_WIDTH <= 88` (4 local initiator bits + 84 routing-prefix bits),
`USER_WIDTH <= 192` (two 84-bit tags + two 4-bit PE IDs + 8-bit class = 184 bits).
Every buffered channel fits inside 1,024 bits. With 16 ports, 5
channels, 2 slots, 16 one-entry selection FIFOs of 128 bits, and 4,096 bits of
arbitration state, per-switch state is at most `21,248 B < 64 KiB`. For
`E = 2^82 + 2*2^58 + 2^40 + 1 + N_T ≈ 1.75 * 2^82` physical endpoints, a full
padded 84-bit 16-ary fan-in + fan-out tree has `2*(2^84 - 1)/15 ≈ 0.5333 * 2^82 < 4*E`
internal switches (more than 13x headroom); reserving 4 switches of `64 KiB` plus
`1 MiB` of bridge/control state per endpoint is strictly conservative and is
included in `FABRIC_BYTES = 2^103.1293 B` inside `PEAK_BYTES = 2^137.950642 B < 2^138 B`.

## 2. Endpoint Decode and Contiguous Block Windows (No Faults, No Tail Aliases)

### 2.1 G-to-R (`H1` contiguous 256-KiB stride, `K1 = 4,096`)

On generator `G`, the contiguous hop-1 block window `H1` occupies
`[64 PiB, 320 PiB) = [0x0100_0000_0000_0000, 0x0500_0000_0000_0000)` (`2^40`
relays x `256 KiB` stride). For relay `d1 < 2^40`, block `d1` occupies
`[H1_BASE + (d1 << 18), H1_BASE + (d1 << 18) + 262144)`:
- bytes `0..31`: block header (`len` at `+8`, `seq` at `+16`),
- bytes `32..131103`: 4,096 32-byte records (`n = 0..4095`).

Record `n = 4,095` writes directly to offset `131072..131103` (where bit 17 is 1),
requiring no permission fault and no tail-alias reissue. `EM` (and `xemit`) executes
`tbnz \s, #17, gf\l`, jumping to `FLUSH7` which resets `LC1[d1] = base + 32`
(`sub #131072; add #32`), writes the header `(131072, seq+1)`, clears G's local scalar ACK
register at `0x1800_0000_0000`, executes `DSB SY`, writes `RREADY` (`0x0800_0000_0000 + 8*d1`),
executes `DSB SY`, and polls ACK with `WFE` (`FLUSH = 18` straight, 26 at the wait bound).
The endpoint maps `H1` displacement `262144*d1 + offset` directly to relay `d1`'s
preallocated 256-KiB receive slot `196 TiB + 262144*m + offset` (member `m in 0..1023`).
On `R`, `bulk_r_receive` (15 straight loop instructions, `R_RECV = 23` at the wait bound)
wakes on `RREADY`, binds `SP` to member `m`'s preinitialized 2,048-pointer source table
(32-KiB stride at `192 TiB + 32 MiB`; its words at `+16384` and `+16392` hold the slot's first
record and `G`'s ACK alias), calls `h2s`, issues `DSB SY`, and writes `G`'s scalar ACK. A
group's partial blocks go by `fin1` with the same header and handshake (`seq` counts the
`G`'s blocks for that relay) through `h2s`'s partial path (`h2big` 1024-record chunks plus
binary 1..512 chunks).

Each block-end handshake wait (`FLUSH7`, `fin1`, `hfshared`, `fin`, `xemit`, `bulk_r_receive`,
`bulk_h_receive`) polls with `LDR; CBNZ` (or `LDR; CBZ; BR`) and otherwise `WFE; B`: 2 or 3
instructions when the ACK is present and 4 more for each failed pass. One stale event plus one
publication, with no spurious wakes, allow at most two failed passes, so each side is charged its
executed straight path plus 8.

As in `283cdacf`, `G`'s main processor (`PE0`) and member-offer consumer (`PE9`)
carry fixed 4-bit initiator port constants on `USER.srcPE`. A nonzero `RREADY`
commit latches `srcPE` and sets a valid bit; a second commit while valid returns
`SLVERR`. `R`'s ACK write returns to the latched `USER.dstPE` and clears valid.
Only one `G` arithmetic source is active globally per member-offer/epoch turn, and
every source clears its ACK level before publishing `RREADY`.

### 2.2 R-to-H (`H2U` contiguous 1-MiB stride, `K2B = 16,384`)

On relay `R`, the contiguous hop-2 block window `H2U` occupies
`[8 EiB, 12 EiB) = [0x8000_0000_0000_0000, 0xC000_0000_0000_0000)` (`2^42`
homes x `1 MiB` stride; above the relay's candidate-record buffer, which `RELAY_CAP` sizes).
For home `d2 < 2^42`, block `d2` occupies
`[H2U_BASE + (d2 << 20), H2U_BASE + (d2 << 20) + 1048576)`:
- bytes `0..31`: header/scratch,
- bytes `32..524319`: 16,384 32-byte records (`n = 0..16383`).

Record `n = 16,383` writes directly to offset `524288..524319` (bit 19 = 1). `H2B` executes
`tbnz x11, #19, hf\l`; `hf\l` is a two-instruction trampoline (`adr x19, hn\l; b hfshared`,
2,176 sites, zero exception entry) into one shared stub that resets `LC2[d2] = base + 32`,
advances `RC2[d2]` by `524288` (once `RC2[d2]` reaches `CAP_H`, the stub leaves it at the cap
and returns without a flush), clears R's scalar ACK at `0x8008`, writes `HREADY`
(`0x2000_0000_0000 + LC2_addr`), polls ACK with `WFE`, and returns by `br x19` (`FLUSH2 = 21`
straight, 29 at the wait bound). The endpoint transfers payload bytes `32..524319` directly
into home `d2`'s 64-byte-aligned `R2` cursor (`[2^55, 2^55 + 32767 TiB)`), bounded
by `CAP_H`. On `H`, `bulk_h_receive` (`BULK_H = 33` per block inside `BLOCKH = 16,520`:
25 of its 27 static instructions run straight, and 33 at the wait bound) wakes on
`HREADY`, runs `dlvh` directly over `R2` via per-record post-increment `ldp x16, x17, [x24], #32`
and 1-record-direct `HCHGI` (`dlvh` non-`HCHGI` measured `16,458 = DLVHB` insns,
`NEW_INSERT = 3`, `MAIN_VISIT = 7`, `UNWEIGHTED_VISIT = 7`, `HCHG_VER = 5`, `HCHG_LS1 = 7`),
advances the `R2` cursor by `524288`, and writes `R`'s scalar ACK. Because post-increment
`x24 = rec_addr + 32` is always `>= 32` and 32-byte aligned (bit 3 = 0, disjoint from 16-byte+8
chain tag pointers with bit 3 = 1), `R2` offset 0 needs no special backup copy. Partial
end-of-group tails use `fin` (`add x8, x8, #0x100000`, step `1 MiB`) with the same explicit
scalar handshake.

### 2.3 Owner-Shared Y Transport and Generic Scalar Service (`MSG = 256`)

The current Y staging source uses `N_CLUST = 2^48`, with 33 slice bits and
15 low cluster bits. Every group-relative chain index `r` uses
`bank = r >> 27`, `slot = r & (2^27 - 1)`. With `G = 45,000` groups (`m_g = floor(Q1GD * (g/45000)^(18/32))`,
`Q1GD = 256 * 117,000,000,000 = 29,952,000,000,000`), the maximum group has `72,275,946,552`
chains, hence `539` active banks out of `1,024`. Each bank has the following backed regions
(all intervals are half-open):

| Region | Begin | Length |
|---|---:|---:|
| Payload | 0 | 2^62 bytes |
| Metadata | 2^62 | 2^31 bytes |
| Payload and command inboxes | 2^62+2^32 | 2^24 bytes |
| Bank control | 2^62+2^33 | 2^24 bytes |
| Generic service, code and stacks | 2^62+2^34 | 2^24 bytes |

Each chain slot reserves `2^35` payload bytes and `16` metadata bytes. Metadata
contains the saturated frame count and the absolute chain tag. Payload
frame `n` begins at `(slot<<35)+(n<<9)+64`. The `2^26-1` cap keeps its full `448`
payload bytes inside that slot. Unused virtual gaps are not allocated;
`certificate.py` sums the backed intervals and all `2^58` banks explicitly.

G source control is `34 TiB + 0x7200000`: route `(owner48, bank10)` at `+0/+8`, ACK `+16`,
READY `+24` and 512-byte outgoing aperture `+4096`. The archive port targets
B inbox `2^62 + 2^32` and READY at `BCTRL + 24`, where `BCTRL = 2^62 + 2^33`.
B PE1 runs the actual `yreceive` copy. Its return route at `BCTRL + 32/+40`
and ACK `+48` addresses the producer G ACK on PE0. ErrorACK2 is a nonzero
event. The sender retains its data until the receiver's ACK.

B replay uses the same outgoing aperture with replay class and route `(owner, 0)`.
It targets G endpoint `(owner << 10)`, inbox `34 TiB + 0x7510000` and owner control
`34 TiB + 0x7500000` at READY `+24`, PE8. Owner return words and ACK `+48` target
`BCTRL + 16` on B PE0. Both endpoints execute the 448-byte copy through scalar
instructions. `yreplay_request` checks the absolute tag before reading data.
The owner's slot is zero; the shared receiver's larger bound does not change
its buffer address. `ybank_begin` writes each active metadata entry before use.

Specialized commands use G control `34 TiB + 0x7600000`, aperture `+4096`, ACK `+16`
and READY `+24`. Command inboxes are G `34 TiB + 0x7610000` or
B `2^62 + 2^32 + 65536`. Receiver control is the source control base `+512`.
The 84-bit route selects a valid G or B endpoint. The receiver saves the
source route and issues completion only after begin/seal/release/replay
work completes. The controller at G index `2^58` enumerates all `2^48` owners
and the needed bank prefix. Capacity guards reject a group above `2^37`.

Local member offers use the explicit `yoffer`/`yconsume` handshakes across the
1,024 members of one owner. Only the selected member may consume the shared
frame. ACK follows actual `yconsume` return before the owner reuses that
frame. The member read-only alias `[38 TiB, 38 TiB + 2^35)` maps to the
owner backing `[40 TiB, 40 TiB + 2^35)`, with no extra backing allocation; it
performs no implicit software callback. The actual `ychunk` driver
keeps the 128-bit fixup meter and invokes the counted `fwd`/`inverse`/`bwd`/`keys`
routines.

Generic bases are G `34 TiB + 0x7800000`, R `192 TiB + 20 MiB`, H `2^55 - 32 MiB`, and
B `2^62 + 2^34`. At each base the first three 64-KiB pages are control, remote
and ACK aliases; the next two are inbox and handler state. B code is
separately reserved at generic base `+1 MiB`, within the 16-MiB backed region.
A fixed initiator index selects one of 16 route slots. A counted store to
`REMOTE + 256` publishes the already copied request to receiver PE15. The
receiver saves the source route and selector before calling its bounded
copy/queue handler, then replies through its private state. Only that
receiver's actual ACK releases the sender. Bulk, Y and generic services have
distinct PE/event assignments; generic receipt alone does not certify
application completion. The phase algorithm in `callbacks.md` supplies the
separate application work and drain barriers.

Generic messages are charged 256 instructions each, including their counted
send/receive/ACK paths and descriptor glue. Scalar callbacks are charged
`GEN_MUL = 912,688`, six `RESOLVE_RESERVE = 2^21` a resolve and six `REQ_RESERVE = 4,096`
a request inside the certificate. Each endpoint has 16 reserved interfaces/PE slots; their
state and program delivery are in the cold census. The per-group bank allowance pays
4,096 instructions per specialized command and 8 per metadata slot, above the measured
source envelopes; `certificate.py` applies it to each active owner/bank and the full group
chain population.

The instruction model includes the stated device ordering and event behavior
in `proof.md`. This construction does not assume that a bus write waits for
a software routine to return. Every wait for application completion is a
separate scalar protocol step. Kernel tests exercise finite service paths;
they do not synthesize this fabric or run its full production population.

### 2.4 Table Banks (Role `T`) and the `FAM`-in-Address `T` Aperture

**Banks.** A table bank of family `FAM in 0..29` is a passive memory endpoint with the same local
address space `[0, 2^64)` as every other processor; its table RAM backs its own family sub-aperture
starting at `sub_base(FAM) = 2^62 + (FAM << 57)`. There are two bank sizes (`certificate.py: T_BANK_REGIONS, T_BYTES, T_SMALL_BYTES`):
- **Large banks (`N_T_LARGE = 36,956,538,543,007,596,544 ≈ 2^65.0025`, 18 families):** back
  `2^57` bytes (128 PiB) at `[2^62 + (FAM << 57), 2^62 + (FAM << 57) + 2^57)`, plus a 16-MiB
  code/control region at `0x10000` (which explicitly contains the 64-KiB `builder_stack` at
  `[0x800000, 0x810000)` and 64-KiB `builder_scratch` at `[0x810000, 0x820000)` for `tbldk`/`tbld`/`tbldf`,
  disjoint from `program`) and generic service pages at `192 TiB + 20 MiB` (`T_BYTES = 2^57 + 21 MiB`).
  These hold global `BT` windows 0 and 1 (`2^65` banks), per-pool `E`, `G`, `F` (`R = 49`, 256-B rows),
  per-pool `fwd` (`R = 50`, 128-B rows), and per-pool `P1` window 2 (`R = 51`, 64-B rows).
- **Small banks (`N_T_SMALL = 12 * 2^78 = 3,626,777,458,843,887,524,118,528 ≈ 2^81.5850`, 12 `P1` W0/W1 families):**
  back `2^38` bytes (256 GiB) at `[2^62 + (FAM << 57), 2^62 + (FAM << 57) + 2^38)` plus the same
  21 MiB of code/control/generic state (`T_SMALL_BYTES = 2^38 + 21 MiB`). These hold per-pool `P1`
  windows 0 and 1 (`96`-bit windows, `R = 32` rows x 64 B = 256 GiB per bank, `2^64` banks per window
  per `X_j` per pool). Their aggregate data size is `12 * 2^78 * 2^38 = 3 * 2^118 B`, well below the
  `2^138 B` peak memory cap (total `T` memory including all large and small banks and their control
  regions is `<= 2^122.2501 B`, `< 0.002%` of `PEAK_BYTES`).

All `N_T = N_T_LARGE + N_T_SMALL = 3,626,814,415,382,430,531,715,072` banks carry disjoint
indices under role `B` as specified in Section 1. Before the leaf kernels run, each bank's
own processor runs its unchanged builder (`tbldk`/`tbld`/`tbldf`; `callbacks.md`, "Table banks")
on `T`'s dedicated 64-KiB `builder_stack` `[0x800000, 0x810000)`, writing directly into its backed
family interval `[2^62 + (FAM << 57), 2^62 + (FAM << 57) + B_size)` (so `tbldk`'s embedded seed
pointers at `+120`/`+248` carry `FAM` in `[61:57]` directly), ends with `DSB SY`, and participates
in an explicit 7-level reduction-tree completion barrier across all `N_T + NODES + 1` endpoints
(`T_BUILD_BARRIER = 7 * (40 + 2*MSG) * (N_T + NODES + 1) ≈ 2^93.50` instructions in Row 8).
Afterwards the banks run no software for reads; they answer read requests from local memory.

**Aperture of a reader (`FAM`-in-address `[61:57]` + raw 64-bit latch `L`).** The local range
`[2^62, 2^63)` of every arithmetic generator `G` is not RAM: it is an aperture of `G`'s local
decode endpoint (`certificate.py: SERVICE_ALIASES`), partitioned by address bits `[61:57]` into
32 fixed 128-PiB sub-apertures (`FAM in 0..31`; 30 used: `0..1` global `BT`, `2..19` per-pool `P1`,
`20..22` `E`, `23..25` `G`, `26..27` `F`, `28..29` `fwd`). The endpoint has two registers:
`POOLREG` (14 bits, device register at `20 TiB`, written once at boot under `POOLREG_INIT = 16`),
and the raw 64-bit *route latch* `L` (written by any store to the aperture — carrying the bank
index directly without packing `FAM` bits into `L`). It serves `PE0`'s accesses in program order
(`MaxTrans = 1`):
1. a store of any width to an aperture address sets `L` to the stored 64-bit value and completes;
   no data goes anywhere;
2. a load from aperture address `a in [2^62, 2^63)` decodes `FAM = a[61:57]` and in-bank offset
   `off = a[56:0]`, captures `L`, and emits a read request on the `AR` channel targeting the unique
   role-`B` bank selected by `(FAM, POOLREG, L)` (ignoring `POOLREG` for global `BT` `FAM in {0, 1}`)
   carrying the unmodified 64-bit address `a = 2^62 + (FAM << 57) + off` directly to the bank.
   The bank serves 64 bytes from its backed sub-aperture interval
   `[2^62 + (FAM << 57), 2^62 + (FAM << 57) + B_size)` at address `a` (unbacked offsets are decode
   errors) and returns them on the `R` channel into the eight registers of `LD64B`. Waiting for the
   response is not an instruction.

Because `FAM` is carried in the load address `a[61:57]` rather than in `L`:
- `BT` windows 0 and 1 (`115` bits each) and `P1` windows 0 and 1 (`96` bits each) store a raw
  64-bit limb (`q` or `c` for `BT`, `x2` or `x5` for `P1`) directly to `L` with zero shift, mask,
  or `bfxil` instructions, leaving `BT` window 2 at `26` bits (a private 4-GiB `G` table `BT2_26_PRIV`
  at `0x0600_0000_0000_0000` with zero aperture traffic).
- `OFFS3_86` and `OFF3FF` embed the sub-aperture base directly in each `Y`-frame pointer and store
  raw unshifted bank indices as latch words (`71` instructions/Y, down from `94`).
- Within `JK` and `fwd`, reading window 2 first on the second pass reuses the already-latched
  value of `L` across pass boundaries, cutting 4 route-latch stores per `Y` (`16` stores across 4 `Y`s).

**Price and sensitivity.** Every read pays every scalar instruction executed by `G` (`extr`, `bfi`,
`ubfx`, `lsr`, `str` of `L`, `ld64b`). Over the full horizon the aperture serves at most
`2^130.0525` `LD64B` (`13` an incidence, down from `15` because `BT` window 2 is local RAM;
`232` route stores and `312` aperture `LD64B` over 24 incidences = `9.67` stores and `13` aperture
loads per incidence, `832` aperture payload bytes/inc). The endpoint's two registers and the
switch state of all `N_T` bank endpoints are counted in `FABRIC_BYTES`. A reviewer who charges
`k` extra scalar instructions per aperture `LD64B` changes the bound by about `0.020` bit per unit
of `k` (`proof.md` Section 3.4).

| step | performed by | counted as |
|---|---|---|
| form the digit, the bank index, and the sub-aperture row address | the generator (`extr`, `bfi`, `ubfx`, `lsr`, `eor`) | scalar instructions in `FWD_INC`, `BWD_INC`, `YR_BLK` |
| set the raw 64-bit latch `L` | the generator: one `str` to the aperture | one instruction |
| issue the read | the generator: one `ld64b` from sub-aperture `FAM = a[61:57]` | one instruction |
| capture `L`; decode `FAM = a[61:57]`; build the role-`B` destination tag (Section 1) and source tag | the generator's decode endpoint: two registers and fixed combinational decode | no instruction; registers counted in `FABRIC_BYTES` |
| carry the request and the 64-byte response | the 16-ary AXI switch tree (five channels, tags in `USER`) | no instruction; switches counted in `FABRIC_BYTES` |
| read the 64 bytes | the bank's backed sub-aperture memory at the unmodified address `a = 2^62 + (FAM << 57) + a[56:0]` | no instruction; bank bytes counted in `PEAK_BYTES` |
| deliver the 64 bytes to the eight registers | the response completing `ld64b` | the `ld64b` |
| write the rows, issue `DSB SY`, and pass the completion barrier | each bank's own processor and the barrier tree | counted instructions (Rows 8 and 9) |
