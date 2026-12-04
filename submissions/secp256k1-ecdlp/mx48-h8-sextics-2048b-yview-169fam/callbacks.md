# Analytic callback construction and bounds

This page binds the analytic routines called by the current scalar drivers.
The protected cost model permits analytic instruction-equivalent bounds;
these routines are finite shared algorithms, not claimed assembled bodies.
The existing field, leaf and service sources are independently replayed and
assembled. The equations below supply the analytic bounds; certificate.py charges them.
The delivered experiments check only the finite cases explicitly reported in their output.

## Binding to actual source

Sources: `proof.md`, `success.md` Section 7, `certificate.py`, `experiment.py`,
`kernels/secp_fe.s`, and `kernels/ystage.s` labels `ychain_metadata`,
`yproduce_group`, `yworker_once`, `yboot_g`, `yboot_mining`, and `yphase0_mine`.

Let STATE=34 TiB+0x7640000, CB0=34 TiB+0x2000000, YSP=34 TiB+0x4000000,
and C_b=CB0+2304b, for b<256. Field elements are four little-endian 64-bit
limbs; points occupy an x field followed by a y field.

|Location|Binding|
|---|---|
|STATE+0,+8|Fixed physical G identity `(c,m)`; G id is `1024*c+m`|
|STATE+88|CHAIN_SET function address|
|STATE+96|Actual hooked yround function address|
|STATE+104|Persistent YSP|
|STATE+112|Reserved (unused; direct lock-free `G -> H` needs no `fin1`)|
|STATE+168|Reserved (unused; no relay tier `R`)|
|STATE+176|Original mining callback; returns status in x0|
|C_b+0..63|Current center C|
|C_b+64i..64i+63, 1<=i<=16|Point [i]S|
|C_b+1088..1151|Point [33]S|
|C_b+1152..2239|yround prefix/denominator scratch, not additional point tables|
|C_b+2240|Next frame cursor (`2,048` B ordinary, `512` B mining)|
|C_b+2248,+2256,+2264|Absolute k, originating cluster c', next u|
|C_b+2272,+2280,+2288|Group-first k and reverse route words|
|C_b+2296|Original CN pointer `84 TiB+64*(k-1)`|
|CB0-128..CB0-97|Field one, initialized once per batch|
|YSP+352..383,+384|beta and C0=2^32+977|
|YSP+424,+416|CB begin and CB end|
|YSP+1016|0 for mining, 1 for ordinary generation|
|YSP+1024..1616|75-word class-C descriptor (for `b^4`, `E = (C, B, B, B)`), populated before ordinary generation|

The CHAIN_SET call is concretely `x0=C_b, x1=CN64`. It must consume the two
stored scalars c,s, set C=[c]P, S=[s]P, and write precisely the point slots
above. It may clobber general registers but must restore its incoming SP and
return normally through LR. yproduce_group reconstructs its registers after
the BLR. ychain_metadata then overwrites the metadata slots, including the
frame cursor. This callback must not redraw coins or read archive records.

The 17 additions in CHAIN_SET have a literal construction: obtain S from the
second scalar multiplication; construct [2]S through [16]S using 15 complete
adds (the first is doubling); double [16]S to [32]S; add S to obtain [33]S.
The two last operations are two more adds. No [17]S through [31]S table is
needed. An S!=O of prime order r cannot make these small multiples infinite.

For emitted index u, set `(rho,q)=divmod(u,33)` and
`delta(u)=33*rho+(0 if q==32 else (16-q//2)*(1-2*(q%2)))`.
The literal round emits C+16S,C-16S,...,C+S,C-S,C, then advances its center by
33S. The source initializer and its post-round center checks agree with this
ordering. This ordering, rather than the simpler but incorrect delta=u, must
be used in every request reconstruction.

## Mining callback contract

The mining callback is a single loop body shared by all G nodes, not a call
into the archive hook. It reads immutable `(c,m)` from STATE and computes
`g=1024*c+m` as a 58-bit integer (in Phase 1-3, the pool is the rank-5 GF(1024)
projection `32*m+(((c&31)^gf1024_mul((c>>5)&1023,m))&31)` with polynomial 0x409;
Phase 0 mines into one unpartitioned global pool without a pool prefix).
Its high mining-metadata word is zero; the two-bit high-G field remains reserved.

Its algorithm is:

1. Retain the Row-2 `NODES*GEN_MUL` reserve (covering initial generator setup);
   each Phase-0 mining chain draws its own fresh independent Q-coefficient `b_(g,b)`
   below so selected `X` points from distinct chains of the same generator never
   share a `Q`-coefficient across destination pools.
2. For B=0,256,...,NBATCH_MINE-256, populate 256 chain blocks, with
   NBATCH_MINE=121,833,472,000 (475,912,000 * 256) as computed in certificate.py. For each absolute
   chain b=B+j, draw fresh i.i.d. uniform `b_b` in [0,r), `c_b` in [0,r), and `s_b` in [1,r),
   write their exact 96 bytes `(b_b, c_b, s_b)` at `2048 TiB + 96*b` in `CNM`, compute
   `R_(g,b) = [b_b]Q` (paid by `+GEN_MUL` per mining chain in `GEN_MINE_Y`), set
   `C = R_(g,b) + [c_b]P` (`+CHAIN_ADD`) and `S = [s_b]P`, and construct the same
   17-point step table (`CHAIN_SET + GEN_MUL + CHAIN_ADD + 3*COIN_SCALAR + 96` charged per chain).
   `CNM` begins at 2048 TiB (`96 * NBATCH_MINE = 11,696,013,312,000` bytes per `G`) in the current map.
3. Set the persistent yround mining flag to zero and invoke the actual mining
   yround 992 times on the 256 blocks. For each chain's 32,736 frames, invoke
   `A(X) < 2^250`-filtered 171-bit `xemit_ovf` (`kernels/route.s`, `XEMIT_SKIP = 7` insns/pt on
   skipped points `A[255:250] != 0`, plus `+10` hot / `+11` saturated = `XEMIT_EMIT_EXTRA = 11` insns
   on surviving points, plus `NBATCH_MINE * 16` fixed call/prologue overhead) on
   `A = y^2` at frame bytes 376..407. Metadata is `w2 = (1 << 63) | (g mod 2^64)`,
   `w3 = (g >> 64) | (idx << 2)`, `idx = 32736*b + u`. For surviving points (`A < 2^250`),
   `xemit_ovf` emits 171 contiguous bits `A[249:79]` (zero pool prefix): latching
   `(d1, d2) = (A[122:79], A[166:123])` via 48-byte `H_LATCH` `STP` and writing
   `q = A[249:212] << 26`, `p = A[211:167] << 19`,
   appending `[w2, w3, q, p]` directly into `R2_OVERFLOW` via `LDADD #32` at
   `H_OVF_CUR` (bounded by `cbhs x18, x4, 3f` at `x4 = H_OVF_BUF_END = 0x8000_0000_0000_0000`
   with `movn x0, #31; stadd x0, [x19]` rollback in `Z / 2^64 Z`, obeying the same mod-`2^64`
   saturation invariant as `EM_NL` in `fabric.md` Section 2.1). Crucially, `xemit_ovf` **never touches
   `HH_INLINE`**, so `ovf_scan_p0` indexes `HH_OVF` (`~p[61:21]`) only and
   `hh_ovf_clr` zeroes only the touched `HH_OVF` buckets before `yhome_reset`.
4. Execute `DSB SY` (ensuring all `R2_OVERFLOW` stores reach every home's PoC) and
   return `x0 = 0` only after all local mining work has completed. A scalar draw
   failure returns `x0 = 1` and enters the run's no-output failure path; it must
   not be treated as successful completion of Phase 0.

Use the callback allocation
`MC=34 TiB+0x7900000`, length64 KiB, in Normal G34 memory. This is above the
current generic service region's end0x7850000. The binding is: active chain's `b_b` at+0..31,
`R_(g,b).x` at+32..63, `R_(g,b).y` at+64..95, `R_(g,b)`-infinity flag+96, initialization
flag+104, saved incoming SP/LR+112/+120, absolute chain b+128, batch-local
j+136, mining round+144, point u+152, pool+160, G-low/G-high+168/+176,
pending status+184 and current CNM pointer+192. Bytes+256..16383 hold input
and coefficient scratch (including the `48 * 256 = 12,288`-B Phase-4 reply buffer at `MC+256..MC+12543`, well below the 8 KiB stack at `MC+57344..MC+65536`); the private stack grows downward from MC+65536,
with at most8192 live bytes including nested field calls. The unused gap
separates stack and persistent state. Whole-Phase0 control reads the status
only after the kind-5 worker's DONE; `CNM` (`2048 TiB + 96*b`, storing `(b_b, c_b, s_b)`) remains live
through Phase-0 candidate replies (`pfilt`), selected-`X` reconstruction (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 48*REQ_RESERVE`), and ordinary candidate resolution. The current map checks this Normal interval and charges32768 initialization instructions per G. This initializes its64KiB with the existing4-instruction/two-word loop; scratch is reused, not allocated per chain.

For H resolution, let B=2^55-32MiB (its generic base). The16 separate2KiB
PE stacks occupy [B+3*65536+8192,B+3*65536+40960). Generic handler state
uses the start of B+4*65536. Resolve scratch is [B+4*65536+24576,B+4*65536+32768) (`8 KiB`);
the 48-X resolve processes `Y_1` in four 12-X quarters (each keeping 72 leaves = `72 * 64 = 4,608 B <= 8,192 B` in `resolve_scratch`) and compares `Y_2`'s 288 leaves one at a time against each quarter (`3*48*CAND_LEAVES = 21.3M << 48*2^21 = 100.7M` inside `RESOLVE_RESERVE`) against
them, so 8 KiB suffices;
its private8KiB stack ends at B+5*65536. The main caller saves SP/LR in
scratch, switches to that stack, then restores both. These intervals are
Normal, disjoint from inbox/handler state and other stacks; the map checks
them. Charge8192/H to initialize scratch/stack (`16 KiB` = `4,096` insns in 4-insn/16-B loop `<= 8,192`) and bind its entry. Scratch
operands are written before use; no uninitialized word supplies a coefficient.

## Direct-home `ovf_scan`, Phase-0 queues, reports and selected-point fetches

Generic ACK certifies that the receiver copied or enqueued the message.
Application work runs explicitly after its input wave and counters complete;
ACK alone never certifies reconstruction, report generation or pool selection.
With the relay tier eliminated (`N_REL = 0`), both Phase 0 and Phase 4 use direct
`H <-> G` requests and replies (`kernels/route.s: reqh, reqh0, sendh_from_req, sendh`): `reqh`
reads the uniform 32-byte record `[rec+0] = (w2, w3)`, packs `[1, H_lo, H_hi, w2, w3, reply_va]`
verbatim via `REQPUT_P4` (keeping bit-0 tag and bit 63 = bit 35 of `k - 1` intact in the queued
record for `G`'s request server to mask on decode; `REQPUT_P0` likewise packs raw `(w2, w3)`
with bit 63 masked on decode), and decodes the 58-bit `G` identity directly via `ubfx` (`w2[57:0]`
in Phase 0; `1024*c + m` in Phase 4). On `G`, `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into
`REQ_64B`, and `sendh_from_req` (falling through into `sendh`) loads `H_lo, H_hi, reply_va`
directly from that queued `REQ_64B` slot `[x10]` in AArch64 assembly to send replies directly
from `G` back to `H` under the 90-bit role-`H` route tag
`(dest_lo = H_lo, dest_hi = (2 << 24) | H_hi)` (`0x2000000`). Every generic message uses
`generic.s`'s pure-AArch64 `SWP` `INBOX_LOCK` + `LDAXR`/`WFE` monitored waits (`REMOTE+264 -> CTRL_PE15+56`,
`READY = 0` before handler, `stlr xzr` release after handler); all many-to-one generic waves
(including Phase-0 collector report requests) are serialized by explicit `GO`/`DONE` control tokens
(`EXCH_ROW += 2*ALLN*MSG`, `GENERIC_WAVE_MINE = 4*N_HOME*MSG + 2*NODES*MSG + 2*N_POOLS*MSG`),
eliminating cross-sender wave contention on every many-to-one wave (with any self-directed `GO`/reply overlap covered by the separate control allowance below).

**Group-end `ovf_scan` and Phase-0 `ovf_scan_p0` / `hh_ovf_clr` / `yhome_reset`.**
After each ordinary group's global barrier (`BARRIER`), every home `H` runs
`ovf_scan0` + `ovf_scan` (`kernels/route.s`, 32x-unrolled `OVF_REC`, measured
marginal `129/16 = 8.0625` insns/rec = `OVF_SCAN_REC`, fixed `<= OVF_SCAN_GRP = 192`)
over the new slice `[ovf_frontier, min(H_OVF_CUR, H_OVF_BUF_END))` of `R2_OVERFLOW`:
1. For each overflow record `[rec] = (w2, w3, q, p)`, `OVF_REC` checks `HH_INLINE[~p[61:19]]`
   for `q[63:26]` equality via `eor x12, x12, x6; cbhi x20, x12, ovf_ih_\idx` (with
   `x20 = 1 << 26` preloaded in `ovf_scan0`, local `OVF_IH` blocks within `<= 628 B << 1,020 B`):
   on a match, `OVF_IH` (`OVF_INL_HIT = 10`) verifies both top bits `p[63:62]` (`eor; tst #0xc000000000000000; b.ne`)
   and emits candidate pair `(inl_slot, rec)` into `H_HCC_CAND` (clamped at `cand_end`).
2. `OVF_REC` then inserts `rec` into `HH_OVF[~p[61:21]]` (`HB_OVF = 41`, `16 TiB/H`,
   `8`-byte bucket head pointers) via `swp` / `str`, chaining prior occupants through
   `NX_OVF` (`[0xffa0_0000_0000_0000, 0xffa4_0000_0000_0000)`). On a non-empty chain,
   `ovf_chain` (`OVF_CHAIN_VISIT = 8` per visited node) checks `q[63:26]` (`OVF_VER = 3`
   then checks full `p[63:19]` across the 4 sibling inline buckets) and emits `(old_rec, rec)`
   (`OVF_LS1 = 7`) on a full 171-bit key match.
3. Finally `ovf_scan` advances `ovf_frontier` to the scanned end.
In Phase 0, `ovf_scan_p0` (`OVF_P0_REC = 6`) skips `HH_INLINE` (which `xemit_ovf` never
touched) and chains directly in `HH_OVF` checking `q[63:26]` (`A[249:212]`, 38 bits)
and `p[63:19]` (`A[211:167]`, 45 bits, matching all 171 contiguous bits `A[249:79]` for filtered `A < 2^250`).
After Phase 0 resolves, `hh_ovf_clr` (`HH_OVF_CLR_FIX = 12`, `HH_OVF_CLR_REC = 6`) walks
`R2_OVERFLOW` and zeroes only the touched `HH_OVF` buckets, and `yhome_reset` (`H_RESET_INIT = 20`)
resets `H_OVF_CUR`, `ovf_frontier`, `cand_cur`, and `nx_cur` so Phase 1 starts with clean
`HH_INLINE` and `HH_OVF` without a second `ZERO_INIT`.

At every `G`, command 1 invokes `dlvq` with request arena
`[A, A + 64*REQ_CAP)`, where `A = 0xd100000000000000` and `REQ_CAP = 256*119*2^39`.
The cursor word is at `A - 8`, initialized to `A`; the exclusive limit is `A + 64*REQ_CAP`.
The map reserves the cursor granule and the complete request arena.
Leave that descriptor bound throughout both phases. Single-pool global Phase-0 mining uses
the sole controller `G` (`g = 2^58`) as the single global collector; its command 2 invokes
`dlvq` with a `TKT_CAP = 2^24` ticket arena (`1 GiB`) and report/selection/hash-table
arrays (`2^23`-slot `CH_TBL` + `A_TBL`, `2 GiB` report buffer, `96 MiB` selected-pair output)
inside controller `EB` (`128 GiB`, unused by the control-only endpoint `2^58`). Commands 0/3
retain direct-copy `dlv`. A ticket carries the originating 88-bit `H` identity and
candidate slot. Rejected tickets still execute and pay their full attempt
service; the `TKT_CAP = 2^24` cap never replaces the charged attempt population.

Let M=34TiB+0x7a00000 (collector counters/cursor) and controller `EB` (`42 TiB`, `128 GiB`)
for the `TKT_CAP = 2^24` ticket queue (`1 GiB`), `TKT_CAP` 128-byte reports (`2 GiB`),
open-addressed `2^23`-slot `CH_TBL` (`256 MiB`) & `A_TBL` (`256 MiB`), `K_NEED_MINE = 786,432`
selected 128-byte report scratch (`96 MiB`), and `2 * K_NEED_MINE = 1,572,864` fetched 128-byte
`X` descriptors (`192 MiB`, `< 3.0%` of `128 GiB` controller `EB`), so fetching `X` descriptors
cannot overwrite any selected report before its two indices are consumed. These intervals have
existing Normal backing, disjoint from generic state and mining callback storage.

Cold generic_collector_init installs command2, initializes its cursor and both
counter words, and drains its stores. Charge64 instructions per collector for
the body, five64-bit arguments and call/return, plus8 per G to select the
collector identities (conservatively include the sole controller in this
8*(NODES+1) selector census). The ordinary generic initializer still runs and retains
its full price. Report and selection arrays are count-limited: the driver
writes each entry before reading it; unused entries are never consumed.

A home sends a mining candidate's ticket only after both of its replies are in. The mining request server's
reply word is A(X)=y(X)^2 mod p as a canonical integer (one canonical square, at most 104 instructions with its
final reduction below p, charged in PF_CAND), and it lands as message 0
of the request's REQPUT reply slot; the slots step by 1536 B, so A(U) is at the candidate's first slot and A(V)
1536 B later. The home runs `pfilt` (`kernels/route.s`) on those two words and on the chain identities `(g, floor(idx/32736))` in its own two records (words 0-1 at `[rec+0]`, `[rec+8]`, with bit 63 masked off `w2`, through the candidate's list entry; exact via `umulh(w3>>7, 0x8020080200802009)>>9`), and sends the ticket only on 1. Its driver `ptick` (callback-safe: all live loop state sits in `x19..x29` and survives caller-saved clobbering across `blr x22`, with `x20` advancing as the candidate-slot cursor, verified against a caller-saved-clobbering sink in `encoding_checks.py`) iterates over a home's candidates with `x19 = H_lo = H_id[63:0]`, `x24 = H_hi = H_id[87:64]` (preserving the full 88-bit home identity), `x20 = starting candidate slot`, `x21 = 64-B command-2 ticket message slot in H's resolve_scratch`, and `x22 = collector command-2 ticket send callback`; on `pfilt == 1`, `ptick` writes the 6-word command-2 message `[2, H_lo, H_hi, cand_slot, rec_ptr_u, rec_ptr_v, 0, 0]` to `[x21]`, invokes `blr x22`, and increments its passing count `x28` (returned in `x3`; 9 loop insns non-passing, 17 passing + 13 fixed prologue/epilogue + `<= 49` for `pfilt`, charged in `PF_CAND = 49 + 17 + 13 + 2*104 = 287`; `PSEL_POOL = 2^52` covers `psel_global`'s static ceiling `2,533,278,112,284,672`). At the collector, unchanged `dlvq` enqueues the 5 payload words `[H_lo, H_hi, cand_slot, rec_ptr_u, rec_ptr_v]` into the ticket slot so the collector reconstructs the exact 90-bit role-`H` return route `(dest_lo = H_lo, dest_hi = (2 << 24) | H_hi)` (`0x2000000`) for its report request. Each passing ticket's send callback is one command-2 message (`MSG = 256`) inside the candidate's RESOLVE allowance (`success.md` 6.4's resolves/tickets); `ROUTE_MINE`'s `8 * MSG` are the direct `H <-> G` request and reply legs (conservatively retaining the 8-message envelope). `H_HCC_CAND` holds a `0x105000`-byte header
(1 MiB+8*2048+4096), then the candidate list (`CAND_CAP = 2^35` entries of 16 B), then the reply arena (`CAND_CAP * 24,576` B, total `24,592 B/cand`: Phase 4 uses `CAND_CAP` pairs of `12,288`-B slots via `REQPUT_P4` `+12288`, while Phase 0 packs replies densely into the lower eighth of the same arena as pairs of `1,536`-B slots via `REQPUT_P0` `+1536` and `ptick` `+3072`), so the first reply slot is at `2^62 + 0x105000 + 16*CAND_CAP`. H's report for an accepted ticket orders
the pair with the smaller A first. So the tickets
follow the candidate/reply wave, and their descriptors, cursor and counter granules still differ from the
request arena's. Drain the ticket wave before enumerating its accepted
entries; use `(load(cursor_word) - ticket_queue_start) / 64`, not the wrapping attempt
counter, as the accepted count (`<= TKT_CAP = 2^24`). Seal that arena through report fetching and selection. Because only the sole global collector fetches reports, at most one sender issues report requests to homes at any time (guaranteeing zero `INBOX_LOCK` contention on every home). For each accepted ticket, the global collector sends a command1 report request to H. After the preceding
candidate/reply wave drains, reset all H report queue cursors and counters
before admitting reports; charge64*N_HOME once in the cold census. During
this serialized report phase H main waits on its local queue completion
counter with an unsigned>=1 local monitor wait, verifies cursor==queue_start+64,
snapshots the single
request into private scratch, and
resets the queue/counter BEFORE sending any report reply. It then constructs
the report and sends its four copies. The collector sends no next request
until those copies complete. After its fourth send returns H goes straight
to the next wait, preserving any next request that has already arrived.
A generic control copy can also increment the shared H counter: if the queue
is empty, follow its phase/control flag instead of reading a stale report
request. The cursor/phase guard belongs to the local control allowance. Here the wait
uses LDAXR;CMP;B.HS on the counter and threshold1, otherwise WFE;B to retry,
then CLREX;RET on success. Unlike the inherited exact-total wcnt, this phase
must accept a counter already beyond1 after a control copy. One entry stale
event and the required publication allow at most two failed five-instruction
passes plus the five-instruction success/return path:15 instructions, inside
256. At most `TKT_CAP = 2^24` report requests plus the fixed phase controls occur;
the counter cannot wrap 64 bits in this phase. Charge an additional 256 instructions per possible accepted report for local
wait/decode/reset (well inside `256 * 1024 * N_POOLS` in the cold census).
This bounds the local wcnt wait, fixed-word parsing, cursor/counter reset and
call setup conservatively; all five message envelopes and their existing 32
extra instructions remain. Descriptor construction retains its 64-instruction
per-message glue. Copy its 128-byte report in four command0 messages to the collector's known
report slot (`TKT_CAP * (5*MSG + 32)` envelope in `E_MINE`). Invoke `psel_global` on
only the accepted reports (`<= TKT_CAP`), selecting `K_NEED_MINE = 24 * N_POOLS = 786,432`
globally chain-disjoint, distinct-`A` pairs (`24` pairs = `48` points per pool across all `2^15` pools),
preserving its caps/failure rule. Clear/reuse an ordinary
request cursor only after that entire request/reply wave drains; never
rebind command1 as a ticket descriptor between phases. Explicitly reset the
G request cursor/counters after the mining candidate wave before selected
fetches, then after selected fetches before ordinary Phase4. Charge64 per G
for each reset in the cold census; the finite reset stores the start and
zeroes both counter words with a DSB after drain.

Each selected-X fetch sends one command1 request directly to the decoded
origin G. In this separate drained phase its five queued words are
(kind,idx,collector-route-low,collector-route-high,destination-local-pointer);
the driver switches its decode mode explicitly before admitting this wave.
Enqueue all `2 * K_NEED_MINE = 48 * N_POOLS = 1,572,864` selected requests before processing any. Their total
population is `1,572,864`, below each G request capacity even if all target one G.
Freeze each G's accepted count from its cursor distance. Then the coordinator
activates one G main at a time with a command0 phase token and waits for its
command0 DONE before activating the next. A local Normal phase flag occupies
[MC+8192,MC+8224), on its own2KiB monitor granule below the private stack.
The coordinator has the same flag allocation. Only its first64-bit word is
meaningful; the remaining payload is padding and is not read by the main.
Local mains use the inherited
LDAXR/WFE monitor condition; these are ordinary node-local memory stores.
Clear the coordinator's DONE flag before each activation, and initialize each
G flag before this one-time sweep. Main processes its frozen request count,
then sends DONE. PE15 remains available for direct copies even when origin
G equals collector G. Collectors consume results only after this sweep drains.
Charge1024*(NODES+1) for the two256-instruction messages and at most512
local flag/wait/decode/control instructions per activation; add2048*N_POOLS
for collector enqueue/release controls. Both are explicit cold census rows.
The origin executes its charged reconstruction and copies the 128-byte result
in four command-0 messages directly to the sole global collector (`g = 2^58`) at
`selected_base + 128*(2*q + s) + 32*k` for global selected pair `0 <= q < K_NEED_MINE = 786,432`,
pair member `s in {0, 1}`, and chunk `0 <= k < 4` (equivalently `selected_base + 128*(48*p + j) + 32*k`
for pool `0 <= p < N_POOLS = 32,768`, pool slot `0 <= j < 48`, occupying `1,572,864 * 128 B = 192 MiB`
inside controller `EB`, preserving exact report-to-descriptor association directly to the global
collector `G`, not through `sendh`, whose ordinary reply route is `H`). Wait for all four copy completions before consuming
the selected descriptor. Charge the request separately as `2*K_NEED_MINE*MSG = 48*N_POOLS*MSG` (covered inside `2*K_NEED_MINE*(REQ_SERVE + 5*MSG)` in `E_MINE`);
retain all four reply charges and every REQ_SERVE allowance. The report's
origin/indices remain live in the separate psel_global scratch through both fetches.
Distribution to each G then uses the inherited four messages per128-byte X
and its existing descriptor storage. Fixed-layout descriptor construction is
inside the64-instruction glue envelope, in addition to the actual sender,
receiver and wait costs. This is an analytic finite phase algorithm composed
from the measured service, not a hidden completing-store callback.

## A concrete modular-r inverse inside the existing allowance

The total envelope `384*200=76800` need not assume 384 long Euclidean
divisions. The following binary extended-GCD algorithm uses at most 511
iterations, each at most 40 A64 instructions in the register layout below.

For canonical 0<a<r initialize `(u,v,x,y)=(a,r,1,0)`. Maintain
`u mod r=a*x mod r`, `v mod r=a*y mod r`, and canonical x,y in [0,r). Repeat until u=0:

```
if u even:   u=u/2;          x=half_r(x)
elif v even:v=v/2;          y=half_r(y)
elif u>=v:  u=(u-v)/2;      x=half_r((x-y) mod r)
else:       v=(v-u)/2;      y=half_r((y-x) mod r)
```

Here `half_r(z)=(z+r*(z&1))/2`, retaining the carry above bit 255. Return y
only if v=1. Zero input is rejected; it must not be passed off as an inverse.
The strictly decreasing integer potential `bit_length(u)+bit_length(v)`
starts at most 512 and ends at 1, proving at most 511 iterations for every
valid full-size input. Gcd invariance and primality give v=1 at termination.

Use u=x0..x3, v=x4..x7, x=x8..x11, y=x12..x15, fixed r=x16..x19, and
scratch x20..x23. Keep the result pointer on a 16-byte stack slot and make no
calls in the loop. SP and LR are preserved; x29 need not be modified.

* Loop test: three ORR plus CBZ =4.
* Parity decisions: at most two TBZ =2.
* Four-limb u-v comparison: SUBS plus three SBCS, then B.LO =5.
* On the v branch, recompute v-u in four instructions; on the u branch use
  the comparison's existing difference. Four EXTR/LSR instructions halve it.
* Coefficient subtraction: four SUBS/SBCS, B.HS, and at most four
  ADDS/ADCS/ADC adding r =9.
* Coefficient half and back edge: TBZ; at most four ADDS/ADCS, CSET of the
  257th bit and B; four EXTR; B to the loop =12.

The longer odd-v branch is `4+2+5+4+4+9+12=40`. The odd-u branch is 36;
the even branches are smaller. Loads, constants, initialization, the final
v=1 check, output stores, status and return fit within 100 instructions.
Thus the all-input dynamic bound is `511*40+100=20540 <76800`.
The static inverse body, with separate u/v half paths and all setup/error
paths, fits within 192 instructions; no inverse lookup table is needed.

This inverse envelope is an analytic bound from the invariant and potential
above. No claim is made that the leaf experiment executes this callback body.

## Reconstruction, resolution and output state

The reconstruction layer must recover actual point coefficients, not just
coordinates. A mined X from chain `(g, b)` has `X = [a_X]P + [b_(g,b)]Q`, where
`b_(g,b)` is the fresh per-chain `Q`-coefficient stored with `(c_b, s_b)` at `CNM + 96*b`
(reconstructed on origin `g` via `[b_(g,b)]Q + [a_X]P` inside `REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 48*REQ_RESERVE`) and
`a_X = c_b + delta(u)*s_b mod r`; an ordinary Y has
`a_Y = c_k + delta(u)*s_k mod r` (and `Q`-coefficient `0`). A leaf is
`phi^t(X) + epsilon*Y`, hence coefficients
`(lambda^t*a_X + epsilon*a_Y, lambda^t*b_(g,b))` modulo r.
Per record, precompute {z, lambda*z, -z - lambda*z} for each of `a_X, b_(g,b), a_Y`
using lambda^2=-1-lambda (three modular multiplications). Leaf/orientation
coefficients then use indexed copies and add/sub, so the24-multiplication
reserve covers both records and solve work. Apply each canonical sign/phi to
both coefficients. Records carry no incidence index j, so a record names its
Y and pool but not its X: the ordinary request server's reply carries the pool's
48 X's with their coefficients (48 256-B replies of X64,Y64,three scalars96,flags32: 384 messages, which `sendh` numbers 0..383 directly to the home's 12,288-B reply slot + 32 each using the 90-bit role-`H` route `(H_lo, (2 << 24) | H_hi)`; the server builds them in `MC+256..MC+12543` of its callback scratch),
and the resolver reconstructs the 288 leaves of each of the pair's two Ys over those 48 X's
and compares all 288x288 leaf pairs; only a pair of equal oriented points is used.
A mining-selected X reply uses128B for X and its two coefficients. For equal oriented points `(A1,B1),(A2,B2)` with
B1!=B2, the recovered scalar is `(A2-A1)/(B1-B2) mod r`; check [x]P=Q
before output. A zero denominator is a useless tie and is not inverted.

The RESOLVE row pays two candidate envelopes, each containing 48 times
the inherited message population, 96 sets of six reconstructed leaves (the
pool's 48 X's for each record, processed in four 12-X quarters of 72 leaves inside `resolve_scratch = 8,192 B`), 82,944 comparison allowances, and two
inverse-plus-scalar-verification allowances. Shared loops over the 48 X's,
288 leaves, 82,944 pairs and the two orientation candidates are sufficient. Loops must stop/skip deterministically on an unusable pair;
they must not introduce unlimited retries beyond these charged populations.
The fixed OUTPUT allowance is 2^20 instructions. The exceptional Q=O input
outputs x=0 through the gate's separately charged path.

## Conservative replacement that avoids the exact inherited scalar price

The following complete construction is charged its envelope 912688 per scalar
multiplication, including an optional affine addend and small-index reconstruction.
It replaces the inherited645410 price; certificate.py uses GEN_MUL=912688, the
envelope derived below, in each affected row.

Internal points are Jacobian triples; O is (0,1,0). Affine inputs also carry
an explicit infinity flag. All field outputs are canonical. Keep every
long-lived temporary in a fixed stack slot below offset 4096; calls may
clobber general registers. A multiplication call plus canonicalization has
the following conservative bound: 105 existing instructions +4 argument/BL
instructions +2 LDP +2 C0 materialization +8 RED +2 STP =123<=128.
A square similarly costs 80+3+14=97<=104. A canonical add can use four input
LDP, two C0 instructions, FADD's nine instructions, RED's eight, two output
STP and five call/return/argument instructions: 30<=32. Subtraction is
cheaper. A call with known stack addresses can inline that wrapper. These
bounds explicitly include canonicalization; MULX=109 is not silently
assumed to return a canonical representative.

Complete doubling is:

```
if Z==0 or Y==0: return (0,1,0)
A=X^2; B=Y^2; C=B^2
D=2*((X+B)^2-A-C); E=3*A; F=E^2
X'=F-2*D; Y'=E*(D-X')-8*C; Z'=2*Y*Z
```

This has 2 multiplications, 5 squares, 14 additions/subtractions. Their
bound is 1224; 56 more instructions cover tests, point state and call glue,
giving DBL_NEW=1280. Complete mixed addition is:

```
if affine addend is O: return T
if T.Z==0: return (x,y,1)
ZZ=Z^2; U=x*ZZ; V=y*Z*ZZ
H=U-X; R=2*(V-Y)
if H==0: return double(T) if R==0 else (0,1,0)
HH=H^2; I=4*HH; J=H*I; K=X*I
X'=R^2-J-2*K; Y'=R*(K-X')-2*Y*J; Z'=2*Z*H
```

The ordinary branch has 8 multiplications, 3 squares and 12 small field
operations, costing 1720 before glue. The equal-point branch costs at most
3 multiplications +1 square +3 small operations +128 tests/glue +1280
doubling =1992. MADD_NEW=2048 covers all branches, including O and opposite
points. The shared double is called rather than copied into this branch.

Scalar multiplication starts T=O, and for bits 255 down to 0 performs
`T=double(T)` and, if the bit is one, `T=mixed(T,A)`. It then performs one
optional mixed addition and one normalization. Normalization checks Z=0,
otherwise computes z=1/Z, z2=z*z, x=X*z2, y=Y*z2*z and canonicalizes outputs;
30000 covers the existing inverse, all wrappers, finite/O flag and copying.
The per-bit 64-instruction allowance covers bit selection, spills, loop
control and calls beyond the group-operation envelopes. A 4096-instruction
setup/return allowance and an additional 8192 for small signed delta/index
scalar arithmetic give

```
256*(1280+2048+64)+30000+2048+4096+8192 =912688 <1048576.
```

The small scalar delta has magnitude below 2^22. Compute delta*s modulo r
with at most 22 modular double-and-add steps; even 128 instructions/step,
plus 1024 for decoding/sign and c addition, is below 8192. This includes the
reserved 66-bit G field decode and division of the mining index by constant 32736
(ordinary A64 UDIV on the <2^56 index), and does not use a stored oracle.

certificate.py charges CHAIN_ADD=24485: complete affine addition checks O,
equal/opposite points and uses the usual slope formula, with the doubling
slope 3*x^2/(2*y) on equal points. The envelope
`22549+3*128+2*104+10*32+1024=24485` covers inversion, canonical arithmetic,
point tests and glue. Thus the 17-point step construction need
not be doubled merely because scalar multiplication is charged more.

### Initial infinity without an unchecked return code

Define CHAIN_SET to replace **only an infinite initial center** by the fixed
finite base point P in its CB. Keep the original stored coins and nonzero S;
construct [1]S..[16]S,[33]S normally and return through the ordinary ABI.
This is a defined fallback on an excluded event, not a claimed equality
between P and O. It requires no ordinary-driver status check or new retry.
Its copying/tests fit the conservative scalar setup allowance above.

The event is already in the original probability populations: delta(32)=0,
so C=O is one of the round's 33 emitted-point exclusions in
`D_YGEN=YROUNDS*(YPC+2*16+2)/(r-1)` in certificate.py. For mining,
it is explicitly part of `P_MINE_ZERO_ALL=S_MINE_TOT/r` in certificate.py.
Outside those original bad events the fallback is never used and every
point/coin identity is unchanged. On the event the ordinary affine kernels
still have finite trip counts and all original saturating caps apply.
Original coins must be retained for reconstruction and final [x]P=Q
verification; surrogate CB coordinates are never substituted for them.
The original D_BATCH/g_def populations, enlarged by success.md Section 7 for pair-inverse
canonicality, and mining DEF_MINE/EXC_WORK must remain charged. This does not authorize shrinking an exception reserve.

### Additional resolve work

Each RESOLVE has two CAND_ITEM envelopes. Charge an additional 48 * 2^21 per
RESOLVE (one for each of the pool's 48 X's) for coefficient arithmetic, 4-quarter recomputation, and canonicalization. Each envelope
allows24 modular-r multiplications at256 double-and-add steps of128
instructions,72 comparisons/orientation cases at1024,128 further
four-limb operations at128, and65536 parsing/copy/output instructions:
942080 per envelope,1884160 total, below2097152. The inherited four
inverse allowances each exceed the20540 bound above. A further 48 * 4096 per
REQ_SERVE cover parse/reply glue for the 48 X's beyond the retained1024.

## Constructive larger static bound

The existing mapping reserves a1MiB program image. Use a
256KiB reservation for the following *specified shared-loop design*.
This avoids pretending the earlier 64-KiB allocation was certified.
Here a primitive assignment means a four-limb copy/constant/compare,
canonical field or order add/sub, an existing field-kernel call with its
canonicalization, a register/stack scalar operation, a conditional branch,
or a call with fixed-frame arguments. Each expands to at most 64 static
A64 instructions (field multiply/inverse *bodies* are existing shared
code; their new call/normalization sites are at most 32). Fixed-size
schoolbook limb loops are shared helpers, not hidden primitive oracles.

The finite construction and count are:

|Bodies to emit|Construction establishing the static ceiling|Slots|
|---|---|---:|
|Five point helpers|The displayed double, mixed, affine-add, normalize and scalar-driver bodies, each <=64 primitive assignments including their exceptional branches/copies, at <=32 static instructions each. These bodies use field-p operations/copies/calls, not the more expensive general order arithmetic|10240|
|Order/word helpers|Binary inverse192; modular add/sub128 total; modular multiply's 256-bit loop128; small scalar loop128; full index/decode256; GF(1024) multiply loop128; two-try scalar sampler96; bounded schoolbook limb multiply/reduction loop512 (four-limb coefficients and up to32-limb schedule integers). Sum1568, round up for entry alignment|2048|
|X/setup descriptor bodies|Eight coefficient branches of<=8 field assignments, plus a shared<=56-assignment window/EISR/vector body, at32 instructions:3840. Add2048 for descriptor copies, templates and dispatch; round up|8192|
|CHAIN_SET and mining|The explicit 17-add loop, three scalar calls (`[b]Q`, `[c]P`, `[s]P`), 256-chain fill loop, 992-yround loop, frame/xemit loop, 58-bit identity/pool calculation, state loads/stores and success/failure exit: <=64 primitive assignments per body for two bodies, at64 each|8192|
|Request and resolve drivers|Two bodies, each <=64 assignments excluding calls into the already-listed arithmetic helpers: decode/load/delta/reconstruct/reply; 48-X loop,six-leaf loop,82,944-pair loop,two-orientation loop,inverse/verify/output|8192|
|Cold/phase control|Descriptor-run loop, read/write+alias pair loop, role-register setup, node-state word loop, tree-barrier loop, group/phase loop, gate/output and finite failure/drain loop: eight bodies, each <=32 assignments at64|16384|
|Constants and descriptors|<=4096 64-bit words: <=128 current mapping records of <=16 words, two 75-word EISR descriptors (classes B and C) each with its 24-word ksel table below it, fixed curve/order/point constants, role-register tables, per-template offsets and shared parameter words. This covers the current service-region splits, not just the 36 inherited records|8192|
|Local long-branch expansion/alignment|At most 128 new bodies/basic blocks, at most 8 instruction slots each|1024|
|Collector/reset callers|Assembled argument/guard/call wrappers 30+16|46|
|Table-bank driver|One body, <=32 assignments at 64 instructions: decode (pool, FAM, window, bank) or global (SQ_0/SQ_1/SQ_2, bank) from the endpoint index, receive the pool's 48 X's (skipped for global BT/SQ_0/SQ_1/SQ_2), compute per-bank start/step/2nd-difference values (at most 48 fe_mul_f invocations and shifted-digit reduction), dispatch of 8*tbldk/tbld_p1/tbld_sq/tbld(x4=32,8,2)/tbldf/tbldf_bt1 with row count, DSB SY and completion barrier|2048|
|Total conservative construction||64558|

64558 instruction/data slots is 258232 bytes, below the 262144-byte
reservation by 3912 bytes. The program image including the current assembled-source count is
`ASSEMBLED_BYTES + 262144 <= 1048576` (`541340 + 262144 = 803484 <= 1048576`), checked against
the actual source count by `experiment.py`. This is a constructive algorithmic ceiling,
not a measurement of yet-unemitted code. Every large production count is a
loop bound; no code table is indexed by a node, chain, row or successful
search result. If additional helpers are introduced, this census must be
updated rather than calling the leftover space evidence automatically.

The 48 X coefficient families have the following construction:
`P1` slopes `2*y^2` and `2*y` on `(96, 96, 64)` windows (`W0`: `R = 32` 1D rows, 256 GiB/bank, and `W1`: `R = 32` bit-inverted 1D physical rows `~r`, 256 GiB/bank, both built by non-canonical `[0, 2^256)` signed-stride `±64` 16x-unrolled branch-on-carry `tbld_p1` at `24 + (7247/512)*n` + `E_P1_CARRY` insns; `W2`: `R = 0`, 1 single 64-B row per bank at `P1_W2_AP_0..47` `FAM 120..167`, built by `tbld(x4=2, nrows=1)` at `26 + 40` insns/bank); the `K = 6` (`H = 8`) sextic/quartic polynomial tables `FWD` (32 columns on `(45, 89, 89)` at shifts `(0, 45, 134)`, 1,024-B rows via `tbld(x4=32)` = `92 + 640*n`), `A2` and `A3` (32 columns each on `(86, 85, 85)` at shifts `(0, 86, 171)`, 1,024-B rows via `tbld(x4=32)`), and `A4` and `A5` (8 columns each on `(86, 85, 85)`, 256-B rows via `tbld(x4=8)` = `26 + 160*n`); `E` `(2*x^3, 0)`, `F`
`(-2*x, -x^4)`, `G` `(beta^2*x^2, 0)` on `(86, 85, 85)` at shifts `(0, 86, 171)` (`F` on `(45, 89, 89)`, 2,048-B rows via `8*tbldk` with stride `#2048`); global `BT` `beta` on `(96, 96, 64)` (`FAM = 118` `BT0` at `[0xfc00..., +256 GiB)` with `R = 32` and `word 4 = BT1_MASKED`, `FAM = 119` `BT1` at `[0xffff_ffc0..., 2^64)` with `R = 32` bit-inverted physical rows `~r` and `word 4 = BT2_BASE`, and `FAM = 168` `BT2` 1-row `64-B` banks at `[0xfd00..., +64 B)` with `word 4 = exact umulh(d, C0)`, all three built by unified `tbldf_bt1` at `10 + 40*n` insns, deleting private `BT2_38_PRIV`: `proof.md` Section 3.1); and global `SQ_0` (`[0x7400..., 0x7480...)`, `2^64` banks x `2^49` 64-B rows `(T_0[a] = (K_0*a^2 - 2^28*C0) mod p, SQ_T1_BASE, 0, 0, 0)`, `32 PiB`), `SQ_1` (`[0x7600..., 0x7680...)`, `2^64` banks x `2^49` 64-B rows `(T_1[b] = K_1*b^2 mod p, 0, 0, 0, 0)`, `32 PiB`), and `SQ_2` (`[0x7800..., 0x7900...)`, `2^64` banks x `2^50` 64-B rows `(T_2[s] = K_2*s^2 mod p, 2^28, 0, 0, 0)`, `64 PiB`), all three built by unified deterministic signed-stride `±64` 8x-unrolled branch-on-carry 2nd-order finite-difference `tbld_sq(dst, desc, n_blocks8, stride, word4_const)` at `<= 36 + (57/4)*n` insns (`48 B` stack), where bank `k` has `x(r) = k + r*2^64` with initial `(v(0), d(0), step2)` computed within `T_BANK_START = 2^15` insns. Each linear table row is `alpha*d + gamma mod p`; shifts and
window layouts are the fixed arrays in `experiment.py` and `proof.md` Section 3.
All large row loops are actual `tbld`/`tbld_p1`/`tbldk`/`tbldf`/`tbldf_bt1`/`tbld_sq` bodies. The new
setup computes only their finite initial/step descriptors: S,N,f and
D,D-U,D-W,D-U-W from proof.md and success.md Section 7 Lemma E. Four-limb schoolbook products
and the existing EISR body implement its fixed-dimension vector arithmetic.
Each coefficient branch uses at most eight field assignments (the longest
is the pair-forward intercept or F's two coefficients). The common
56-assignment body exceeds the direct count of window scaling, two residues
and four two-coordinate step vectors. The descriptor copies themselves use
one loop body; the eight families do not each receive a duplicate vector
builder.

The cold/phase functions are also parameterized: emit descriptors by
iterating at most 128 current registry records; initialize homogeneous runs
with a four-instruction loop per pair of words; emit role registers
from their finite value table; initialize state from a finite offset/value
table; perform the original two-wave tree barrier using indexed child
loops and counted waits; iterate group bounds, calling the actual existing
phase bodies; stop on the existing stop/failure flags. No table descriptor,
tree node or group gets a private copy of executable control code. Hardware
configuration constants and all service-pointer/state initialization must
be part of the package's finite tables and paid boot work.

The constant inventory does not hide an uncharged 45,001-entry schedule in
the executable image. The sole controller can generate m_g by binary search
on integer m in [0,Q1GD], comparing
`m^32*G_GROUPS^56 <= Q1GD^32*g^56`. At most 46 comparisons, at most 16
fixed-exponent products per comparison, and at most 40 limbs per operand
suffice (the largest comparison integer has at most 2,340 bits). The same
bounded schoolbook helper stores a full 80-limb result. At a very loose
65536 instructions per product, the whole schedule costs at most
`45001*46*16*65536 = 2170600554496 < 2^42` once on the controller. Group values
are consumed sequentially or kept in explicitly allocated Normal data,
not cloned as executable control. Charge `COLD_SCHEDULE` once in certificate.py's explicit cold census,
in addition to the retained 2^114 cold reserve. This construction makes the fixed schedule
parameters, rather than 45,001 generated answers, the static constants.

The two 24-word ksel tables below the EISR descriptors are derived constants too. The controller derives
them once by the cell scan of certificate.py's ksel, which certificate.py charges at a very loose 1024
instructions for every (cell, candidate) range test and for each of 4 per-cell steps (decode, table fill,
check, corner points): `KSEL_BUILD = 1024*sum(cells*(candidates+4)) = 1024*(54*10 + 48*10) = 1024*1020 = 1,044,480`
instructions, over the two 3-window classes B and C with 54 and 48 cells (`c10k`) and 6 candidates each (`NCAND`).
`certificate.py` adds it to `COLD_TOTAL` (Row 1, inside preprocessing).

## Current archive and request identities

Ordinary records carry `w2 = 1 | (m << 3) | ((c & 32767) << 13) | (((k - 1) & (2^36 - 1)) << 28)`
(bit 0 = `1` so `(w2, w3)` is strictly nonzero for `CASP` even at `g = 0, k = 1`, while preserving bit 63 = bit 35 of `k - 1` so `k = 1` and `k = 2^35 + 1` stay distinct; bits `2..1` zero: no incidence index `j`)
and `w3 = ((k - 1) >> 36) | ((c >> 15) << 9) | (u << 42)`.
After masking bit 0 off `w2`, their inverse is `m = (w2 >> 3) & 1023`, `c = ((w2 >> 13) & 32767) | (((w3 >> 9) & (2^33 - 1)) << 15)`,
`k = 1 + ((w2 & ~1) >> 28) + ((w3 & 511) << 36)`, and `u = w3 >> 42`. The ordinary request server
reads its own immutable `CN` at `84 TiB + 64*(k - 1)`, checks the decoded local identity,
and uses `delta(u)` above. `reqh` routes directly from `H` to `G` at `1024*c + m` (and `reqh0` to `w2[57:0]` in Phase 0, masking bit 63), packing `[1, H_lo, H_hi, w2, w3, reply_va]` so `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into `REQ_64B` and `sendh` replies directly from `G` to `H`.

For each owner, archive group-relative chain `r = k - first` uses `bank = r >> 27` and
`slot = r & (2^26 - 1)`. There are 1,024 banks, each with `2^26` chain slots and a
`2^37`-byte payload reservation per slot (`B_DATA = [0, 2^63)` for `2,048-B` `Y` records). The largest of the 45,000 groups is
`154,309,826` chains, requiring 3 banks (`<= 1,024`). Metadata tags retain absolute `k`;
changing a bank or slot must never change the coin identity. Each `EB` entry occupies
`640` bytes (`+320/+328 = SQ_T0/SQ_T2` bases, `+336 = BT0_BASE+64`, `+344 = 0`, `+352 = BT0_BASE`, `+360..376 = P1` bases, `+128/+136 = C0/G34_SCRATCH_K6` for `j = 47`, `+128 = G34_SCRATCH_K6` for `j in {5, 11, ..., 41}`, `+512..543 = G_-`, `+544..575 = static KFC copy`, `+576..607 = z_{2q}` spill & `+632 = e+320` for even `j`; `ENTRY_X = 18 + 14 + 8 = 40`
in Row 7). The complete `B` map and generic/control addresses are specified in `fabric.md`
and checked in `certificate.py`.


## Table banks (role T)

`proof.md` Section 3.4 gives the inventory and `fabric.md` Section 2.3 the 169-`FAM` aperture
(`P1_W01_APERTURE` + `P1_W2_AP_0..47` + `T_APERTURE` + `K6_AP_A/B/C`) + global `SQ_T0`/`SQ_T1`/`SQ_T2`. There are
`N_T = 87,042,771,890,474,360,992,956,416` (`2^86.1699`) shared table-bank endpoints:
`N_T_BT = 3 * 2^64` global `BT` banks (`2^65` 256-GiB `BT0`/`BT1` + `2^64` 64-B single-row `BT2`), `N_T_64P = 2,197,756,618,156,802,048` 64-PiB
compact `E/G/F/FWD/A2/A3/A4/A5` banks, `N_T_W0 = N_T_W1 = 48 * 2^79` (`2^84.5850` each) 256-GiB `P1` W0/W1 banks,
`N_T_W2 = 48 * 2^79` (`2^84.5850`) 64-B single-row `P1` W2 banks, and `N_T_SQ0 = N_T_SQ1 = N_T_SQ2 = 2^64` global squaring banks (32/32/64 PiB).
Each bank's identity is decoded from its disjoint 88-bit role-`B` endpoint index (`fabric.md` Section 1).
After the pools' 48-point sets are selected (Phase 0), the controller sends each per-pool bank
the 48 points `X_1 .. X_48` of its pool (global `BT`/`SQ_0`/`SQ_1`/`SQ_2` banks depend only on
`beta`/fixed constants; all `N_T` banks conservatively receive `T_NODE = NODE_INIT + T_SETUP`,
`T_SETUP = MX * XSETUP + (4 * MX + 4) * MSG + 4096 = 48 * XSETUP + 196 * MSG + 4096`). A bank then:
1. computes the coefficient families of its table (`XSETUP = 2^17` a point): `alpha_j` for `FAM`
   (`E`: `2 x_j^3`; `G`: `beta^2 x_j^2`; `F`: `-2 x_j`; `P1` of point `j`: `2 y_j^2` and `2 y_j`;
   `FWD`/`A2`/`A3`/`A4`/`A5`: the elementary symmetric coefficients of the eight monic sextics `Q_0..Q_7` and 24 monic quartics `R_0..R_23`; global `BT`: `beta`; global `SQ_0`/`SQ_1`/`SQ_2`: `K_0, K_1, K_2`);
2. forms `step_j` and `start_j` (at most 48 `fe_mul_f` of 105 instructions plus reduction; `T_BANK_START = 2^15`
   charged per bank);
3. runs the builder on `T`'s dedicated 64-KiB `builder_stack` (`[0x800000, 0x810000)` inside `T_CTRL_CODE`,
   with `builder_scratch` at `[0x810000, 0x820000)`, disjoint from `program` and PE stacks;
   `tbldk -> fe_mul_f` uses `<= 2,176 B` of stack depth) writing directly into its backed aperture:
   - `8 * tbldk` (stride `#2048`) for `E`, `G`, `F` (`R = 45`, 2,048-B rows; eight calls fill `+0..255, ..., +1792..2047` in `JK48` traversal order: descending triples `15..0` for `E`, even-UP/odd-DOWN `PERM_F` for `F`, ascending `0..15` for `G`; writes `FAM`-bearing seed/link words `+120`/`+248`),
   - `tbld_p1` (`kernels/route.s`, 16x-unrolled signed-stride `±64` non-canonical branch-on-carry `st64b` dual-residue mod-`p` builder, `<= 24 + (7247/512)*n` + `E_P1_CARRY`) for 1D `P1` W0 (`R = 32`, `256 GiB`, step `2^128`) and bit-inverted `P1` W1 (`R = 32`, `256 GiB`, step `-2^160 mod p`), plus `tbld(x4=2, nrows=1)` (`26 + 40` insns/bank) for single-row 64-B `P1` W2 (`FAM 120..167`, `P1_W2_AP_0..47`),
   - `tbld(x4=32)` for `FWD`/`A2`/`A3` (`R = 46`, 1,024-B 32-col rows, `92 + 640*n`) and `tbld(x4=8)` for `A4`/`A5` (`R = 48`, 256-B 8-col rows, `26 + 160*n`),
   - unified `tbldf_bt1` (`10 + 40*n` insns, `str x3, [x0, #32]` for word 4) for global `BT0` (`FAM = 118`, `R = 32`, `256 GiB` at `[0xfc00..., +256 GiB)`, step `2^64`, word 4 = `BT1_MASKED`), bit-inverted `BT1` (`FAM = 119`, `R = 32`, `256 GiB` at `[0xffff_ffc0..., 2^64)`, step `-2^96 mod p`, word 4 = `BT2_BASE`), and 1-row `64-B` `BT2` (`FAM = 168`, `R = 0`, at `[0xfd00..., +64 B)`, word 4 = exact `umulh(d, C0)`), and
   - unified deterministic signed-stride `x3 in {+64, -64}` branch-on-carry `tbld_sq` (`<= 36 + (57/4)*n`, `x4 = word4_const`) for global `SQ_0` (`[0x7400..., 0x7480...)`, `32 PiB`), `SQ_1` (`[0x7600..., 0x7680...)`, `32 PiB`), and `SQ_2` (`[0x7800..., 0x7900...)`, `64 PiB`);
4. executes `DSB SY` and participates in the explicit 7-level reduction-tree completion barrier across all
   `N_T + NODES + 1` endpoints (`T_BUILD_BARRIER = 7 * (40 + 2*MSG) * (N_T + NODES + 1) ≈ 2^98.0858` instructions in Row 8),
   separating table construction from the first leaf kernel;
5. is verified by `table_check.py` (testing stride-2048 `tbldk`, `tbld_p1` including boundary `v + step == p`
   and bit-inverted `P1` W1, `tbld(x4=32)`, `tbld(x4=8)`, and `tbld(x4=2)`, and unified `tbldf_bt1` across `BT0` (`FAM = 118`), bit-inverted `BT1` (`FAM = 119`), and 1-row `BT2` (`FAM = 168`) up to bank
   index `2^64 - 1` inside bounded per-`FAM` intervals on `T`'s `builder_stack`, checking stack depth
   and embedded `+120`/`+248` pointers) and by `bank_checks.py`'s integrated zero-synthesis 169-FAM
   builder-to-reader round-trip test (288/288 exact EC leaves).
A generator's private table setup uses `G`'s dedicated 64-KiB `builder_stack` (`[34 TiB + 0x7c00000, 34 TiB + 0x7c10000)`)
and `builder_scratch` (`[34 TiB + 0x7c10000, 34 TiB + 0x7c20000)`) inside `G34_CTRL_MMIO`, plus its boot store of `POOLREG`
(`POOLREG_INIT = 16`) and the private windows of `F` (`64 PiB`, `8*tbldk`) and `FWD` (`32 PiB`, `tbld(x4=32)`) (`XTBLD_PRIV`, `2^45` rows each in Row 8; zero private `BT2`).
