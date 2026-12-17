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
|STATE+0,+8|Fixed physical G identity `(c,m)`; G id is `32*c+m`|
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
|C_b+2240|Next frame cursor (`4,096` B ordinary, `512` B mining)|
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

The ordinary-run `yround` ledger charges deterministic all-branch static ceilings (`YR_FIX = YR_FIX_MAX = 14,220`, `YR_BLK = YR_BLK_MAX = 56,584`, `YR_BLK_MINE = YR_BLK_MINE_MAX = 18,254`, `INV = INV_MAX = 14,210`, checked by `c_cold_deterministic`) with no cold-branch expectation charge (`lemmas.md` Section 1.4); `D_YGEN = YROUNDS*(YPC + 34)/(r-1)` is unchanged.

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
`g=32*c+m` as a 58-bit integer (in Phase 1-3, the pool is the GF(32) Vandermonde map
`16*m + ((u_c ^ gf32_mul(v_c, m)) & 15)` with `u_c = c & 15`, `v_c = (c >> 4) & 0x1f`,
giving `N_POOLS = 2^9 = 512`, identically invariant under archive routing `sigma = (s_hi << 9) | (c' & 511)`;
Phase 0 mines into one unpartitioned global pool without a pool prefix).
Its high mining-metadata word is zero; the two-bit high-G field remains reserved.

Its algorithm is:

1. Retain the Row-2 `NODES*GEN_MUL` reserve (covering initial generator setup);
   each Phase-0 mining chain draws its own fresh independent Q-coefficient `b_(g,b)`
   below so selected `X` points from distinct chains of the same generator never
   share a `Q`-coefficient across destination pools.
2. For B=0,256,...,NBATCH_MINE-256, populate 256 chain blocks, with
   NBATCH_MINE=98,564,931,584 (8 * 48,127,408 * 256) as computed in certificate.py. For each absolute
   chain b=B+j, draw fresh i.i.d. uniform `b_b` in [0,r), `c_b` in [0,r), and `s_b` in [1,r) via two-try `RNDR` rejection sampling (whose try-count vector in `{1, 2}^3` is statistically independent of the accepted uniform values),
   write their exact 96 bytes `(b_b, c_b, s_b)` at `2048 TiB + 96*b` in `CNM`, compute
   `R_(g,b) = [b_b]Q` (paid by `+GEN_MUL` per mining chain in `GEN_MINE_Y`) and
   `C = [c_b]P + R_(g,b)` using the strictly constant-time 4-bit fixed-window complete projective `GEN_MUL` construction below (with `R_(g,b)` supplied as its built-in optional projective addend; `CHAIN_SET` covers both scalar multiplications and the 17 affine step additions), compute `S = [s_b]P`, and construct the same
   17-point step table (`CHAIN_SET + GEN_MUL + 3*COIN_SCALAR + 96` charged per chain; the 17-point table depends only on `S`, never on `b_b` or `c_b`).
   `CNM` begins at 2048 TiB (`96 * NBATCH_MINE = 9,462,233,432,064` bytes per `G`) in the current map.
   Because every arithmetic operation touching `b_b` or `c_b` (both here and in Phase-0 `reqh0` reconstruction of `X = [b_b]Q + [a_X]P`) executes the exact same instruction sequence, zero scalar-dependent branches, and fixed stack/register memory addresses independent of `(b_b, c_b)` (and `yround`/`xemit_ovf` depend only on curve coordinates `(C, S)`), the entire Phase-0 execution trace—including every arrival timestamp, remote `LDADD #32` insertion order at `H_OVF_CUR`, `ovf_scan_p0` candidate order, command-2 ticket/report order, and `psel_global` selection—is strictly oblivious to `(b_b)` conditional on `(P_(g,b,0), S_(g,b))` and `RNDR` try counts (`success.md` Section 6.1).
3. Set the persistent yround mining flag to zero and invoke the actual mining
   yround 992 times on the 256 blocks. For each chain's 32,736 frames, invoke
   `A(X) < 2^245`-filtered (`K_MINE_FILT = 11`, `tst x12, #0xffe0000000000000`) 171-bit `xemit_ovf` (`kernels/route.s`, `XEMIT_SKIP = 7` insns/pt on
   skipped points `A[255:245] != 0`, plus `+10` hot / `+11` saturated = `XEMIT_EMIT_EXTRA = 11` insns
   on surviving points, plus `NBATCH_MINE * 16` fixed call/prologue overhead) on
   `A = y^2` at frame bytes 376..407. Metadata is `w2 = (1 << 63) | (g mod 2^64)`,
   `w3 = (g >> 64) | (idx << 2)`, `idx = 32736*b + u`. For surviving points (`A < 2^245`),
   `xemit_ovf` emits 171 contiguous bits `A[244:74]` (zero pool prefix): latching
   `(d1, d2) = (A[117:74], A[161:118])` via 16-byte `H_LATCH` `STP` and writing
   `q = A[244:192] << 11` (`q[63:26] = A[244:207]`), `p = A[206:143]` (`p[63:19] = A[206:162]`),
   appending `[w2, w3, q, p]` directly into `R2_OVERFLOW` via `LDADD #32` at
   `H_OVF_CUR` (bounded by `tbz x18, #63, 3f` against `R2_OVERFLOW = [0xfff8..., 2^64)`
   with `str xzr, [x19]; dsb sy` wrap-to-0 clamp after the 32-B sink slot `0xffff_ffff_ffff_ffe0`,
   obeying the same mod-`2^64` saturation invariant as `EM_J`/`HH_H` in `fabric.md` Section 2.1). Crucially, `xemit_ovf` **never touches
   `HH_INLINE`**, so `ovf_scan_p0` chains in zeroed `[0, 4096)` halves of 8-KiB blocks of `HH_OVF` (`[x8]`, `x4 = 0x7000_0fff_ffff_eff0`, `bic x8, x4, x7, lsr #15`) and
   `hh_ovf_clr` zeroes only the touched `[x8]` words in `HH_OVF` before `yhome_reset` (leaving `HH_INLINE` untouched).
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
and coefficient scratch (including the `60 * 256 = 15,360`-B Phase-4 reply buffer at `MC+256..MC+15615`, well below the 8 KiB stack at `MC+57344..MC+65536`); the private stack grows downward from MC+65536,
with at most8192 live bytes including nested field calls. The unused gap
separates stack and persistent state. Whole-Phase0 control reads the status
only after the kind-5 worker's DONE; `CNM` (`2048 TiB + 96*b`, storing `(b_b, c_b, s_b)`) remains live
through Phase-0 candidate replies (`pfilt`), selected-`X` reconstruction (`REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 60*REQ_RESERVE`), and ordinary candidate resolution. The current map checks this Normal interval and charges32768 initialization instructions per G. This initializes its64KiB with the existing4-instruction/two-word loop; scratch is reused, not allocated per chain.

For H resolution, let B=2^55-32MiB (its generic base). The16 separate2KiB
PE stacks occupy [B+3*65536+8192,B+3*65536+40960). Generic handler state
uses the start of B+4*65536. Resolve scratch is [B+4*65536+24576,B+4*65536+32768) (`8 KiB`);
the 60-X resolve processes `Y_1` in five 12-X fifths (each keeping 72 leaves = `72 * 64 = 4,608 B <= 8,192 B` in `resolve_scratch`) and compares `Y_2`'s 360 leaves one at a time against each fifth (`2*60*CAND_LEAVES << 60*2^21` inside `RESOLVE_RESERVE`), so 8 KiB suffices;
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
tests `tbz x14/x15, #63` to distinguish inline `HH_INLINE` `s_1` pointers (bit 63 = `0`: `ldr x3, [s_1]`, `s_0 = (s_1 & ~0x1ff0) + ((s_1 & 0xff0) >> 1)`, `ldr x2, [s_0]`) from `R2_OVERFLOW` records (bit 63 = `1`: `ldp x2, x3, [rec]`), packs `[1, H_lo, H_hi, w2, w3, reply_va]`
verbatim via `REQPUT_P4` (keeping bit-0 tag and `w2[61:17] = k - 1` intact in the queued
record for `G`'s request server to mask on decode; `REQPUT_P0` likewise packs raw `(w2, w3)`
with bit 63 masked on decode), and decodes the 58-bit `G` identity directly via `ubfx`/`bfi` (`w2[57:0]`
in Phase 0; `(w3[43:0] << 14) | w2[16:3] = 32*c + m` in Phase 4). On `G`, `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into
`REQ_64B`, and `sendh_from_req` (falling through into `sendh`) loads `H_lo, H_hi, reply_va`
directly from that queued `REQ_64B` slot `[x10]` in AArch64 assembly to send replies directly
from `G` back to `H` under the 90-bit role-`H` route tag
`(dest_lo = H_lo, dest_hi = (2 << 24) | H_hi)` (`0x2000000`). Every generic message uses
`generic.s`'s strict 18-ERG 2-KiB-spaced pure-AArch64 `SWP` `INBOX_LOCK` + `LDAXR`/`WFE` monitored waits (`PE 0..15` at `+2048*p` ERGs `0..15`, `INBOX_LOCK` ERG 16 `REMOTE+2048 -> CTRL_PE15+2048`, `READY` ERG 17 `REMOTE+4096 -> CTRL_PE15+4096`, `READY = 0` before handler, `stlr xzr` release after handler); all many-to-one generic waves
(including Phase-0 collector report requests) are serialized by explicit `GO`/`DONE` control tokens
(`EXCH_ROW += 2*ALLN*MSG`, `GENERIC_WAVE_MINE = 4*N_HOME*MSG + 2*NODES*MSG + 2*N_POOLS*MSG`),
eliminating cross-sender wave contention on every many-to-one wave (with any self-directed `GO`/reply overlap covered by the separate control allowance below).

**Group-end `ovf_scan` and Phase-0 `ovf_scan_p0` / `hh_ovf_clr` / `yhome_reset`.**
After each ordinary group's global barrier (`BARRIER`), every home `H` runs
`ovf_scan0` + `ovf_scan` (`kernels/route.s`, 1792x (`32 x 56`) + `56`-rec single-chunk tail compacted 7-insn `SWP` direct-`s` `OVF_REC`, measured
marginal `12577/1792 = 7.018415` insns/rec = `OVF_SCAN_REC`, fixed `<= OVF_SCAN_GRP = 178`)
over the new slice `[ovf_frontier, H_OVF_CUR_clamped)` of `R2_OVERFLOW` (`[0xfff8..., 0xffff_ffff_ffff_ffe0)`):
1. Because every inline `CAS` winner writes `stp x17, \q, [x15, #16]` into `[s_1, s_1 + 8]` (the unzeroed `[4096, 8192)` half of the 8-KiB block) strictly write-before-read
   across all `2^44` buckets (zero danger zone: `P_DANGER_P0 = P_DANGER_X8 = 0`, `OVF_FA_GUARD = 0`), while each
   overflow loser writes `stp \q, \s1, [x18, #16]` (storing the 16-B-aligned `HH_INLINE` payload VA `s_1`), `OVF_REC` reads `(q, s_1)` directly in 1 `ldp x6, x8, [x24], #32`,
   loads `q_0` from `[x8, #8]` (`ldr x12, [x8, #8]`), and checks `q[63:23]` equality via
   `eor x12, x12, x6; cbhi x20, x12, ovf_ih_\idx` (`x20 = 1 << 23`, `MH_A = 23`): on a match, `OVF_IH` (`OVF_INL_HIT = 9` via
   1-insn `OVF_IHTRAMP` + `.text.cold` `ovf_ih_shared`) emits `(x8, rec)` on the 173-bit inline match (priced via `KB_172 = KB(KEYBITS + D1 + D2 - 2) = KB(173)` with `KEYBITS = 87` across
   `d_cl`, `d_rq`, `lam_int`, `_OVF_SL_CL`, `ELIST`, and `DEFWLT`).
2. `OVF_REC` computes the `HH_OVF` slot address in 1 instruction via `and x10, x8, x16` (`x16 = 0x7000_0fff_ffff_eff0` mapping `HH_INLINE` `s_1` at `0x7100...` directly into the zeroed `[0, 4096)` half of every 8-KiB block of `HH_OVF` at `0x7000...`, `HB = 44`, `HB_OVF = 39`, `_SIBS = 31`, `_OVF_GROUPS = 32`), swaps via `swp x24, x11, [x10]`, and branches `cbnz x11, ovf_chain_\idx` (when `x11 == 0`, the single-entry head is already written; when `x11 != 0`, `ovf_chain`/`ovf_firsttag` overwrite `[x10]` with `str x13, [x10]`). Initializing `nx_cur` to `NX_OVF_BASE - 8 = 0xfff3_ffff_ffff_fff8` with pre-indexed `stp x11, x24, [x13, #16]!; str x13, [x10]` + `ldp x11, x19, [x11]` gives `m`-th overflow arrival chain work `0` (`m=1`), `6` (`m=2`), and `5*(m-1) + 2` (`m >= 3`), so cumulative work `W_tot(m) = 5*C(m, 2) + 2*m - 3` (`m >= 2`) satisfies `W_tot(m) <= 6*C(m, 2)` and monotone cumulative Abel domination `W_tot(n + d) - W_tot(n) <= 6*(d*n + C(d, 2))` (`OVF_CHAIN_VISIT = OVF_CHAIN_VISIT_DANGER = 6`) via `NX_OVF` (`[0xfff4..., 0xfff8...)`),
   checking `q[63:23]` (`cbhs x12, x20`) and verifying sibling bucket identity `ldr x22, [x11/x19, #-24]; cmp x22, x8` in `ovf_emit11_shared`/`ovf_emit19_shared` (`OVF_VER = OVF_VER_FALSE = 8`, `OVF_LS1 = 13`, `DEFK2 + DEFL = 21 * DEFL_PAIRS`).
3. Finally `ovf_scan` advances `ovf_frontier` to the scanned end.
In Phase 0, `ovf_scan_p0` (`OVF_P0_REC = 6` via `swp x24, x11, [x8]`, `OVF_P0_CHAIN_VISIT = 7`, `OVF_P0_VER = 3`, `OVF_P0_LS1 = 8`) uses the zeroed `[0, 4096)` halves of 8-KiB blocks of `HH_OVF` at `0x7000...` (`x4 = 0x7000_0fff_ffff_eff0`, `bic x8, x4, x7, lsr #15`, leaving `HH_INLINE` at `0x7100...` untouched) checking
`q[63:23]` (`A[244:204]`, 41 bits) and all 45 bits `p[63:19]` (`A[206:162]`, `eor x12, x23, x7; lsr x12, x12, #19; cbnz`, matching all 171 contiguous bits `A[244:74]` for filtered `A < 2^245`).
After Phase 0 resolves, `hh_ovf_clr` (`HH_OVF_CLR_FIX = 15`, `HH_OVF_CLR_REC = 6`) walks
`R2_OVERFLOW` and zeroes only the touched `[x8]` words in `HH_OVF` (`bic x8, x16, x7, lsr #15`), and `yhome_reset` (`H_RESET_INIT = 20`)
resets `H_OVF_CUR = 0xfff8_0000_0000_0000`, `ovf_frontier`, `cand_cur`, and `nx_cur = 0xfff3_ffff_ffff_fff8` (`NX_OVF_BASE - 8`) so Phase 1 starts with clean
`HH_INLINE` and `HH_OVF` without a second `ZERO_INIT`.

At every `G`, command 1 invokes `dlvq` with request arena
`[A, A + 64*REQ_CAP)`, where `A = 0x8000000000000000` (`8 EiB`) and `REQ_CAP = 256*933*2^39`.
The cursor word is at `A - 8`, initialized to `A`; the exclusive limit is `A + 64*REQ_CAP`.
The map reserves the cursor granule and the complete request arena.
Leave that descriptor bound throughout both phases. Single-pool global Phase-0 mining uses
the sole controller `G` (`g = 2^58`) as the single global collector; its command 2 invokes
`dlvq` with a `TKT_CAP = 2^23` ticket arena (`512 MiB`) and report/selection/hash-table
arrays (`2^22`-slot `CH_TBL` + `A_TBL`, `1 GiB` report buffer, `4.5 MiB` selected-report + `X`-descriptor output)
inside controller `EB` (`4 TiB`, unused by the control-only endpoint `2^58`). Commands 0/3
retain direct-copy `dlv`. A ticket carries the originating 88-bit `H` identity and
candidate slot. Rejected tickets still execute and pay their full attempt
service; the `TKT_CAP = 2^23` cap never replaces the charged attempt population.

Let M=34TiB+0x7a00000 (collector counters/cursor) and controller `EB` (`42 TiB`, `4 TiB`)
for the `TKT_CAP = 2^23` ticket queue (`512 MiB`), `TKT_CAP` 128-byte reports (`1 GiB`),
open-addressed `2^22`-slot `CH_TBL` (`128 MiB`) & `A_TBL` (`128 MiB`), `K_NEED_MINE = 15,360`
selected 128-byte report scratch (`1.875 MiB`), and `2 * K_NEED_MINE = 30,720` fetched 128-byte
`X` descriptors (`3.75 MiB`; total `1,797.625 MiB = 1.7555 GiB`, `< 0.044%` of `4 TiB` controller `EB`), so fetching `X` descriptors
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
1536 B later. The home runs `pfilt` (`kernels/route.s`) on those two words and on the chain identities `(g, floor(idx/32736))` in its own two records (words 0-1 at `[rec+0]`, `[rec+8]`, with bit 63 masked off `w2`, through the candidate's list entry; exact via `umulh(w3>>7, 0x8020080200802009)>>9`), and sends the ticket only on 1. Its driver `ptick` (callback-safe: all live loop state sits in `x19..x29` and survives caller-saved clobbering across `blr x22`, with `x20` advancing as the candidate-slot cursor, verified against a caller-saved-clobbering sink in `encoding_checks.py`) iterates over a home's candidates with `x19 = H_lo = H_id[63:0]`, `x24 = H_hi = H_id[87:64]` (preserving the full 88-bit home identity), `x20 = starting candidate slot`, `x21 = 64-B command-2 ticket message slot in H's resolve_scratch`, and `x22 = collector command-2 ticket send callback`; on `pfilt == 1`, `ptick` writes the 6-word command-2 message `[2, H_lo, H_hi, cand_slot, rec_ptr_u, rec_ptr_v, 0, 0]` to `[x21]`, invokes `blr x22`, and increments its passing count `x28` (returned in `x3`; 9 loop insns non-passing, 17 passing + 13 fixed prologue/epilogue + `<= 49` for `pfilt`, charged in `PF_CAND = 49 + 17 + 13 + 2*104 = 287`; `PSEL_POOL = PSEL_STATIC_CEILING = 24,740,672,569,344` covers `psel_global`'s static ceiling with `mov x7, #0x800000` clamp). At the collector, unchanged `dlvq` enqueues the 5 payload words `[H_lo, H_hi, cand_slot, rec_ptr_u, rec_ptr_v]` into the ticket slot so the collector reconstructs the exact 90-bit role-`H` return route `(dest_lo = H_lo, dest_hi = (2 << 24) | H_hi)` (`0x2000000`) for its report request. Each passing ticket's send callback is one command-2 message (`MSG = 256`) inside the candidate's RESOLVE allowance (`success.md` 6.4's resolves/tickets); `ROUTE_MINE`'s `8 * MSG` are the direct `H <-> G` request and reply legs (conservatively retaining the 8-message envelope). `H_HCC_CAND` holds a `0x105000`-byte header
(1 MiB+8*2048+4096), then the candidate list (`CAND_CAP = 2^36` entries of 16 B), then the reply arena (`CAND_CAP * 32,768` B, total `32,784 B/cand`: Phase 4 uses `CAND_CAP` pairs of `16,384`-B slots via `REQPUT_P4` `+16384` (`add x13, x13, #0x4000`, holding `60 * 256 = 15,360` B per request), while Phase 0 packs replies densely into the lower fraction of the same arena as pairs of `1,536`-B slots via `REQPUT_P0` `+1536` and `ptick` `+3072`), so the first reply slot is at `2^62 + 0x105000 + 16*CAND_CAP`. H's report for an accepted ticket orders
the pair with the smaller A first. So the tickets
follow the candidate/reply wave, and their descriptors, cursor and counter granules still differ from the
request arena's. Drain the ticket wave before enumerating its accepted
entries; use `(load(cursor_word) - ticket_queue_start) / 64`, not the wrapping attempt
counter, as the accepted count (`<= TKT_CAP = 2^23`). Seal that arena through report fetching and selection. Because only the sole global collector fetches reports, at most one sender issues report requests to homes at any time (guaranteeing zero `INBOX_LOCK` contention on every home). For each accepted ticket, the global collector sends a command1 report request to H. After the preceding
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
256. At most `TKT_CAP = 2^23` report requests plus the fixed phase controls occur;
the counter cannot wrap 64 bits in this phase. Charge an additional 256 instructions per possible accepted report for local
wait/decode/reset (`256 * TKT_CAP = 2^31`, well inside `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND <= 2^113.0066` in the cold census).
This bounds the local wcnt wait, fixed-word parsing, cursor/counter reset and
call setup conservatively; all five message envelopes and their existing 32
extra instructions remain. Descriptor construction retains its 64-instruction
per-message glue. Copy its 128-byte report in four command0 messages to the collector's known
report slot (`TKT_CAP * (5*MSG + 32)` envelope in `E_MINE`). Invoke `psel_global` on
only the accepted reports (`<= TKT_CAP`), selecting `K_NEED_MINE = 30 * N_POOLS = 15,360`
globally chain-disjoint, distinct-`A` pairs (`30` pairs = `60` points per pool across all `512` pools),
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
Enqueue all `2 * K_NEED_MINE = 60 * N_POOLS = 30,720` selected requests before processing any. Their total
population is `30,720`, below each G request capacity even if all target one G.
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
`selected_base + 128*(2*q + s) + 32*k` for global selected pair `0 <= q < K_NEED_MINE = 15,360`,
pair member `s in {0, 1}`, and chunk `0 <= k < 4` (equivalently `selected_base + 128*(60*p + j) + 32*k`
for pool `0 <= p < N_POOLS = 512`, pool slot `0 <= j < 60`, occupying `30,720 * 128 B = 3.75 MiB`
inside controller `EB`, preserving exact report-to-descriptor association directly to the global
collector `G`, not through `sendh`, whose ordinary reply route is `H`). Wait for all four copy completions before consuming
the selected descriptor. Charge the request separately as `2*K_NEED_MINE*MSG = 60*N_POOLS*MSG` (covered inside `2*K_NEED_MINE*(REQ_SERVE + 5*MSG)` in `E_MINE`);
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
(reconstructed on origin `g` via `[b_(g,b)]Q + [a_X]P` inside `REQ_SERVE = 2^10 + 2*GEN_MUL + CHAIN_ADD + 60*REQ_RESERVE`) and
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
60 X's with their coefficients (60 256-B replies of X64,Y64,three scalars96,flags32: 480 messages, which `sendh` numbers 0..479 directly to the home's 16,384-B reply slot + 32 each using the 90-bit role-`H` route `(H_lo, (2 << 24) | H_hi)`; the server builds them in `MC+256..MC+15615` of its callback scratch),
and the resolver reconstructs the 360 leaves of each of the pair's two Ys over those 60 X's
and compares all 360x360 leaf pairs; only a pair of equal oriented points is used.
A mining-selected X reply uses128B for X and its two coefficients. For equal oriented points `(A1,B1),(A2,B2)` with
B1!=B2, the recovered scalar is `(A2-A1)/(B1-B2) mod r`; check [x]P=Q
before output. A zero denominator is a useless tie and is not inverted.

The RESOLVE row pays two candidate envelopes, each containing 60 times
the inherited message population, 120 sets of six reconstructed leaves (the
pool's 60 X's for each record, processed in five 12-X fifths of 72 leaves inside `resolve_scratch = 8,192 B`), 129,600 comparison allowances, and two
inverse-plus-scalar-verification allowances. Shared loops over the 60 X's,
360 leaves, 129,600 pairs and the two orientation candidates are sufficient. Loops must stop/skip deterministically on an unusable pair;
they must not introduce unlimited retries beyond these charged populations.
The fixed OUTPUT allowance is 2^20 instructions. The exceptional Q=O input
outputs x=0 through the gate's separately charged path.

## Constant-time fixed-schedule scalar multiplication inside `GEN_MUL = 674,608`

The following complete, strictly constant-time (zero scalar-dependent or coordinate-dependent branches, fixed memory-access sequence) construction is charged its conservative envelope `GEN_MUL = 674,608` per scalar multiplication, including an optional projective addend and small-index reconstruction. `certificate.py` uses `GEN_MUL = 674,608` in every affected row.

Internal points are homogeneous projective triples `(X : Y : Z)` with `O = (0 : 1 : 0)`. Affine inputs also carry an explicit infinity flag (`is_inf in {0, 1}`) and are converted branchlessly via 12 `CSEL` instructions into `(0, 1, 0)` when `is_inf = 1` or `(x, y, 1)` when `is_inf = 0`. All field outputs are canonical in `[0, p)`. Keep every long-lived temporary in a fixed stack slot below offset `4,096` (including the 16-entry 96-byte window table `table[0..15]`, occupying `1,536` bytes); calls may clobber general registers. Every field operation inside `GEN_MUL` binds **exclusively** to the dedicated strictly branchless, zero-branch, fixed-trace constant-time entrypoints in `kernels/secp_fe.s` (`fe_mul_ct`, `fe_mul_nc_ct`, `fadd_ct`, `fsub_ct`, `red_ct` — never the separate branching `fe_mul_r`/`fe_mul_r_nc`/`FADD`/`FADD_CAN`/`FSUB`/`RED` routines, which are used only inside `yround`/`fe_inv` on public curve coordinates `(C, S)`). Specifically, every multiplication and squaring uses **pure-register branchless schoolbook `fe_mul_ct`** (`FE_MUL_R_BODY` + `REDC_CAN_OUT` + `ret`, `95` insns, zero branches, zero `SQ_TBL` reads, canonical `[0, p)`): a call with 2 `LDP` + 2 `C0` + pointer setup + `bl fe_mul_ct` (`95`) + 2 `STP` costs `<= 103 <= 128` instructions (exact fixed instruction count, also used for squaring `a * a`). Every canonical addition (`fadd_ct`: `FADD_CT` + `RED_CT` + `ret`, `18` insns, zero branches) or subtraction (`fsub_ct`: `FSUB_CT` + `ret`, `10` insns, zero branches) with 4 input `LDP`, 2 `C0`, `bl`, and 2 output `STP` costs `<= 27 <= 32` instructions (exact fixed instruction count; static zero-branch and fixed-trace invariance across all inputs are verified directly on the assembled `secp_fe.s` in `fabric_delta_checks.py`/`bank_checks.py`).

Complete branchless projective doubling `DBL_CT` (Renes-Costello-Batina 2016, Algorithm 9 for `y^2 = x^3 + 7`, `a = 0`, `b_3 = 3*7 = 21`; valid for all `P in E(F_p)` including `O = (0 : 1 : 0)` with zero branches):

```
t0 = Y*Y; Z3 = t0+t0; Z3 = Z3+Z3; Z3 = Z3+Z3
t1 = Y*Z; t2 = Z*Z; t2 = b_3*t2
X3 = t2*Z3; Y3 = t0+t2; Z3 = t1*Z3
t1 = t2+t2; t2 = t1+t2; t0 = t0-t2
Y3 = t0*Y3; Y3 = X3+Y3
t1 = X*Y; X3 = t0*t1; X3 = X3+X3
return (X3, Y3, Z3)
```

This executes exactly 9 pure-register branchless field multiplications (including `b_3 * t2` via `fe_mul_ct` with constant `21`) and 9 canonical branchless additions/subtractions (`fadd_ct`/`fsub_ct`): `9*128 + 9*32 = 1,440` instructions, plus at most `96` stack/glue instructions, giving `DBL_CT = 1,536` (exact fixed instruction trace).

Complete branchless projective addition `ADD_CT` (Renes-Costello-Batina 2016, Algorithm 7 for `a = 0`, `b_3 = 21`; valid for all `P, Q in E(F_p)` including `P = O`, `Q = O`, `P = Q`, and `P = -Q` with zero branches):

```
t0 = X1*X2; t1 = Y1*Y2; t2 = Z1*Z2
t3 = X1+Y1; t4 = X2+Y2; t3 = t3*t4; t4 = t0+t1; t3 = t3-t4
t4 = Y1+Z1; X3 = Y2+Z2; t4 = t4*X3; X3 = t1+t2; t4 = t4-X3
X3 = X1+Z1; Y3 = X2+Z2; X3 = X3*Y3; Y3 = t0+t2; Y3 = X3-Y3
X3 = t0+t0; t0 = X3+t0; t2 = b_3*t2
Z3 = t1+t2; t1 = t1-t2; Y3 = b_3*Y3
X3 = t4*Y3; t2 = t3*t1; X3 = t2-X3
Y3 = Y3*t0; t1 = t1*Z3; Y3 = t1+Y3
t0 = t0*t3; Z3 = Z3*t4; Z3 = Z3+t0
return (X3, Y3, Z3)
```

This executes exactly 14 pure-register field multiplications (including the two `b_3` multiplications) and 19 canonical additions/subtractions: `14*128 + 19*32 = 2,400` instructions, plus at most `160` stack/glue instructions, giving `ADD_CT = 2,560` (exact fixed instruction trace).

**Constant-time 4-bit fixed-window scalar multiplication:** Given 256-bit scalar `k`, affine base `A` (branchlessly converted to `A_p`), and optional affine addend `B` (branchlessly converted to `B_p`, or `(0, 1, 0)` when unused):
1. Precompute `table[0] = (0, 1, 0)`, `table[1] = A_p`, and `table[i] = ADD_CT(table[i-1], A_p)` for `i = 2..15` (`14 * 2,560 = 35,840` instructions).
2. Initialize `T = (0, 1, 0)`. For window index `w = 63` down to `0` (64 fixed windows): execute 4 complete doublings `T = DBL_CT^4(T)` (`4 * 1,536 = 6,144` instructions); extract nibble `nib = (k >> (4*w)) & 15`; perform a **constant-time linear scan** over all 16 entries `i = 0..15` (`cmp i, nib` + 12 `CSEL` over the 12 limbs of `table[i]`, accessing all 16 slots in fixed order `0..15`, `16 * 32 = 512` instructions); and accumulate `T = ADD_CT(T, sel)` (`2,560` instructions), plus `<= 64` nibble/loop glue (`64 * 9,280 = 593,920` instructions).
3. Unconditionally execute `T = ADD_CT(T, B_p)` (`2,560` instructions) for the optional addend.
4. Normalize via **pure-register constant-time Fermat inversion** `z = Z^(p-2) mod p`: fixed 255-squaring + 15-multiplication addition chain using pure-register zero-branch `fe_mul_nc_ct` (`FE_MUL_R_NC_BODY` + `REDC_NC_OUT` + `ret`, `92` insns incl. `ret`, zero branches, zero `SQ_TBL` lookups, + `<= 4` glue = `96` insns/step -> `<= 270 * 96 = 264,960`) plus zero-branch `red_ct` (`9` insns), `x = X*z` and `y = Y*z` via `fe_mul_ct`, `is_O = (Z == 0)` via `ORR`/`CMP`/`CSET`, and branchless `CSEL` output (`<= 27,000 <= 30,000` instructions; for `Z = 0`, `0^(p-2) = 0` executes the identical fixed trace).

Adding `4,096` setup/return instructions and `8,192` for fixed-iteration constant-time small signed delta/index scalar arithmetic yields:

```
35,840 + 64*(6,144 + 512 + 2,560 + 64) + 2,560 + 30,000 + 4,096 + 8,192
  = 674,608 = GEN_MUL < 1,048,576.
```

The small scalar delta has magnitude below `2^22`. Compute `delta*s mod r` with a fixed 22-step branchless (`CSEL`) modular double-and-add loop (`<= 128` instructions/step, exact fixed instruction count independent of `delta` and `s`), plus `1,024` for decoding/sign and branchless `c` addition, below `8,192`. This includes the reserved 66-bit `G` field decode and constant-time division of the mining index by constant `32,736` (using exact Barrett/fixed-multiplier `UMULH` + shift rather than variable-latency `UDIV`, so even Phase-0 `reqh0` has zero data-dependent timing), and does not use a stored oracle.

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

Each RESOLVE has two CAND_ITEM envelopes. Charge an additional 60 * 2^21 per
RESOLVE (one for each of the pool's 60 X's) for coefficient arithmetic, 5-fifth recomputation, and canonicalization. Each envelope
allows24 modular-r multiplications at256 double-and-add steps of128
instructions,72 comparisons/orientation cases at1024,128 further
four-limb operations at128, and65536 parsing/copy/output instructions:
942080 per envelope,1884160 total, below2097152. The inherited four
inverse allowances each exceed the20540 bound above. A further 60 * 4096 per
REQ_SERVE cover parse/reply glue for the 60 X's beyond the retained1024.

## Constructive larger static bound

The existing mapping reserves a `5 MiB` program image (`PROGRAM_BYTES = 5,242,880 B`). Use a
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
|Five point helpers|The displayed double, complete-add, affine-add, normalize and scalar-driver bodies, each <=64 primitive assignments including their exceptional branches/copies, at <=32 static instructions each. These bodies use field-p operations/copies/calls, not the more expensive general order arithmetic|10240|
|Order/word helpers|Binary inverse192; modular add/sub128 total; modular multiply's 256-bit loop128; small scalar loop128; full index/decode256; GF(32) pool-map helper 128; two-try scalar sampler96; bounded schoolbook limb multiply/reduction loop512 (four-limb coefficients and up to 40-limb schedule integers). Sum1568, round up for entry alignment|2048|
|X/setup descriptor bodies|Coefficient branches of <=8 field assignments, plus a shared <=56-assignment window/vector body, at 32 instructions: 3840. Add 2048 for descriptor copies, templates and dispatch; round up|8192|
|CHAIN_SET and mining|The explicit 17-add loop, three scalar calls (`[b]Q`, `[c]P`, `[s]P`), 256-chain fill loop, 992-yround loop, frame/xemit loop, 58-bit identity/pool calculation, state loads/stores and success/failure exit: <=64 primitive assignments per body for two bodies, at64 each|8192|
|Request and resolve drivers|Two bodies, each <=64 assignments excluding calls into the already-listed arithmetic helpers: decode/load/delta/reconstruct/reply; 60-X loop, six-leaf loop, 129,600-pair loop, two-orientation loop, inverse/verify/output|8192|
|Cold/phase control|Descriptor-run loop, read/write+alias pair loop, role-register setup, node-state word loop, tree-barrier loop, group/phase loop, gate/output and finite failure/drain loop: eight bodies, each <=32 assignments at64|16384|
|Constants and descriptors|<=4096 64-bit words: <=128 current mapping records of <=16 words, fixed curve/order/point constants, role-register tables, per-template offsets and shared parameter words. This covers the current service-region splits, not just the 36 inherited records|8192|
|Local long-branch expansion/alignment|At most 128 new bodies/basic blocks, at most 8 instruction slots each|1024|
|Collector/reset callers|Assembled argument/guard/call wrappers 30+16|46|
|Table-bank driver|One body, <=32 assignments at 64 instructions: decode (pool, FAM, window, bank) or global (SQ_0..2 / SQ_M0..M2 / BETA_0..2, bank) from the endpoint index, receive the pool's 60 X's and Dirichlet stride descriptor (skipped for global SQ_0..2, SQ_M0..M2, and BETA_0..2), compute per-bank start/step/2nd-difference values (at most 60 fe_mul_f invocations and shifted-digit reduction), dispatch of tbld_p1_dir_pp/pm, tbld_fe1, tbld_o2_fe1_dir, tbld_sq_dir, tbld_sq2_dir, tbld_sq_m0, tbld_sq_m2, tbld_beta448, or tbld(v=32,8) with row count, DSB SY and completion barrier|2048|
|Total conservative construction||64558|

64558 instruction/data slots is 258232 bytes, below the 262144-byte
reservation by 3912 bytes. The program image including the current assembled-source count is
`ASSEMBLED_BYTES + 262144 <= 5242880` (`4566764 + 262144 = 4828908 <= 5242880`), checked against
the actual source count by `experiment.py`. This is a constructive algorithmic ceiling,
not a measurement of yet-unemitted code. Every large production count is a
loop bound; no code table is indexed by a node, chain, row or successful
search result. If additional helpers are introduced, this census must be
updated rather than calling the leftover space evidence automatically.

The 60 X coefficient families have the following construction:
Asymmetric 5-bank `Z_0/1`, `Z2_0/1`, and joint `ZZ2_W2` (`W_Z = (103, 103, 50)`, `W_Z2 = (102, 102, 52)`): `Z_0`/`Z_1` (`FAM 0..119`, `R = 39` 1D rows x 256 B, `128 TiB/bank`, built by `2x 4096x tbld_p1_dir_pp/pm` normalized 32-bit `UDIV` exact-run-length `K_Z39 = 5,734` + unified `4096x` (`32x128`) 6-insn 2-limb 2D-Dirichlet `st64b tbld_fe1` `B = 128`, `K_FE1 = 2,710` at exact deterministic `<= 394 + (1297624024519537/49254684950528)*n`), `ZZ2_W2` (`FAM 240..299`, `R = 38` 1D rows x 256 B, `64 TiB/bank`, `o2_d = 0`, built by `2x 4096x tbld_p1_dir_pp/pm` `K_Z38 = 4,551` + unified `4096x` `tbld_fe1` `K_FE1 = 2,710` at exact deterministic `<= 394 + (16533929038594097/625484677251072)*n`), and `Z2_0`/`Z2_1` (`FAM 120..239`, `R = 38` 1D rows x 256 B, `64 TiB/bank`, built by `2x 4096x tbld_p1_dir_pp/pm` `K_Z38 = 4,551` + `2048x` (`16x128`) `UDIV` 2-limb 3D-Dirichlet `tbld_o2_fe1_dir` `B_ab = 32`, `mul/umulh` resync, `K_O2 = 2,185`, `K_O2AB = 173` at exact deterministic `<= 500 + (8413607088714014023/273336803958718464)*n`, `E_Z_CARRY = 0`); the `12`-FAM joint-packed `K = 6` (`H = 10`) sextic/quartic polynomial tables `K6_32` (`FAM 300..306`, 7 uniform `102`-bit banks at `R = 45` via `20x 4096x tbld_p1_dir_pp/pm` `K = 22,934` at `<= 3,200 + (5061183590109750925/25216199671414784)*n`, paired with `2-MiB` `sub_fwd_const` `1,024 x 2,048-B` per-sub-slice sextic+quartic constants, `FWD_CONST_INIT = 2,097,152`) and `K6_8` (`FAM 307..311`, 5 banks at `R = 47` via `5x 4096x tbld_p1_dir_pp/pm` `K = 36,406` at `<= 800 + (32095410605703190045/640461125133008896)*n`); and global `SQ_0..2`/`SQ_M0..M2` (1D-Dirichlet `tbld_sq_dir`/`tbld_sq2_dir` + `16x` linear `tbld_sq_m0` + `256x` `clz` exact-run-length `tbld_sq_m2`) and `BETA_0/1/2` (`16x` `tbld_beta448` `<= 15 + (73/8)*n`). Each linear table row is `alpha*d + gamma mod p` (or its 2-limb Dirichlet torus map `F_E1`); shifts and
window layouts are the fixed arrays in `experiment.py` and `proof.md` Section 3.
All large row loops are actual `tbld`/`tbld_p1_dir_pp`/`tbld_p1_dir_pm`/`tbld_fe1`/`tbld_o2_fe1_dir`/`tbld_sq_dir`/`tbld_sq2_dir`/`tbld_sq_m0`/`tbld_sq_m2`/`tbld_beta448` bodies. The
setup computes only their finite initial/step descriptors via four-limb schoolbook products.
Each coefficient branch uses at most eight field assignments. The common
56-assignment body exceeds the direct count of window scaling, residues
and step vectors. The descriptor copies themselves use one loop body.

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

The constant inventory does not hide an uncharged 154,501-entry schedule in
the executable image. The sole controller can generate m_g by binary search
on integer m in [0,Q1GD], comparing
`m^32*G_GROUPS^24 <= Q1GD^32*g^24` (`G_GROUPS = 154,500`, `G_EXP = 24`, `Q1GD = 13,390,000,000,000`, `q_g in [65,000,053, 1,718,241,539]`). At most 46 comparisons, at most 16
fixed-exponent products per comparison, and at most 40 limbs per operand
suffice. The same
bounded schoolbook helper stores a full 80-limb result. At a very loose
65536 instructions per product, the whole schedule costs at most
`154501*46*16*65536 = 7452277866496 < 2^43` once on the controller. Group values
are consumed sequentially or kept in explicitly allocated Normal data,
not cloned as executable control. Charge `COLD_SCHEDULE` once in certificate.py's explicit cold census,
inside `COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND <= 2^113.0066`. This construction makes the fixed schedule
parameters, rather than 154,501 generated answers, the static constants.

## Current archive and request identities

Ordinary records carry `w2 = 1 | (m << 3) | ((c & 511) << 8) | (((k - 1) & (2^45 - 1)) << 17)`
(bit 0 = `1` so `w2` is strictly nonzero for 64-bit `CAS` even at `g = 0, k = 1`, while holding all 45 bits of `k - 1` in `w2[61:17]`; bits `2..1` zero: no incidence index `j`; `c & 511 = sigma & 511` matches the 44-bit owner-slice routing `sigma = (s_hi(Y) << 9) | (c & 511)`, while `K_S = 54` sub-banks add 10 sub-slice bits `sub = b^3[211:202]` inside `owner_sub = (y_tag << 9) | (c & 511)`)
and `w3 = (c >> 9) | (u << 44)` (44 bits `c[52:9]` + 20 bits `u`, `< L_CHAIN = 524,271`).
After masking bit 0 off `w2`, their inverse is `m = (w2 >> 3) & 31`, `c = ((w2 >> 8) & 511) | ((w3 & (2^44 - 1)) << 9)`,
`k = 1 + ((w2 & ~1) >> 17)`, and `u = w3 >> 44`. The ordinary request server
reads its own immutable `CN` at `84 TiB + 64*(k - 1)`, checks the decoded local identity,
and uses `delta(u)` above. `reqh` routes directly from `H` to `G` at `32*c + m` (and `reqh0` to `w2[57:0]` in Phase 0, masking bit 63), packing `[1, H_lo, H_hi, w2, w3, reply_va]` so `dlvq` stores `[H_lo, H_hi, w2, w3, reply_va]` into `REQ_64B` and `sendh` replies directly from `G` to `H`.

For each owner, archive group-relative chain `r = k - first` uses `bank = r >> 26` and
`slot = r & (2^26 - 1)`. There are 32 banks, each with `2^26` chain slots and a
`2^37`-byte payload reservation per slot (`B_DATA = [0, 2^63)` for `4,096-B` `Y` records). Every one of the 154,500 power-law groups has
`q_g in [65,000,053, 1,718,241,539]` chains, requiring `<= 26` active banks (`<= 32`). Metadata tags retain absolute `k`;
changing a bank or slot must never change the coin identity. Fused `bwd+EM_J` eliminates per-leaf `EB` writes (`EB = [42 TiB, 46 TiB)`, `4 TiB`, holds `1,024` disjoint `4-GiB` `Q_ACC[sub]` slots `[42 TiB + 4*sub GiB, 42 TiB + 4*(sub + 1) GiB)` anchored at odd `2-GiB` midpoints `42 TiB + (2*sub + 1)*2 GiB` (`<= 640 * 2^21 = 1.25 GiB < 2 GiB`, exact bit-31 `tbnz x3,#31` termination, `0.75 GiB` below + `2 GiB` above guard slack) on generators and the base `1,797.625 MiB` (`1.7555 GiB`) Phase-0 collector arrays on controller `g = 2^58`). Direct lock-free `G -> B` allocation (`YALLOC_B_BODY`, `23` inlined insns inside `WORDS` via `B_LATCH` + `B_META_AP` `LDADD #1` + unconditional wrap-free bit-63 `G_YDROP` clamp + inline `EXPAND_K6_INPLACE`) writes all 38 live `4,096-B` `Y_VIEW` lines directly into unzeroed `B_DATA[slot]` (strict write-before-read: every word read by `fwd`/`bwd` is written by `WORDS` and all unreferenced offsets are never read, verified end-to-end on `0xDEADBEEFCAFEBABE`-poisoned `B_DATA` in `bank_checks.py`) and `yowner_round`/`yaccept_scalar` forward `(owner_sub_base, bank_slot, k)` to `yconsume`/`ychunk`, which sweeps all `N_SUB = 1,024` sub-banks directly through sealed read-only `YVIEW` (`38 TiB`) with single-`fe_inv` chunking (`#chunks <= 1 + 2*floor(T/(CH+1)) <= 31`, `E[#chunks] <= 1 + 2*L_CHAIN/(CH + 1) < 2 = CHK`) over 4-page `16-KiB` per-flag 2-KiB ERG-isolated control blocks (`card54_y = 64` per chain, zero per-`Y` copies, verified in `archive_check.py` and `experiment.py`). One-time `pointer_init.s:xframe_init` (`731` dynamic insns once per `G` node, Row 7) writes `[H_OVF_CUR, #32]` at `+240`, single-line `EM_NL` (`[x29,#448]`, `[H_ACT_1, H_ACT_0, w2|1, w3, 0, sp-64, H_ACT_2, x29+320]`, with `sp - 64` stored per-`Y` at `+488` by `K6_PREP_TAIL`), the 30 `C1BSPLIT` descriptor lines `[+512 + 64*q + 0/8/56]`, the 60 x 64-B per-`X_j` aperture lines at `G34_SCRATCH_K6 - (576 + 64*j)` (`j = 0..54`) and `G34_SCRATCH_K6 + (3392 + 64*(j-55))` (`j = 55..59`), and the two shared 64-B `Z_ACT` Slice-1/Slice-2 pointer lines at `G34_SCRATCH_K6 + 3712` and `+ 3776` (with `w7 = x29` self-reload in Slice 2). The complete `B` map and 18-ERG `generic.s` layout are specified in `fabric.md`
and checked in `certificate.py`.


## Table banks (role T)

`proof.md` Section 3.4 gives the inventory and `fabric.md` Section 2.3 the 312-`FAM` aperture
(`Z_TRIG_APERTURE` + `Z_ACT_APERTURE` + `T_FWD_APERTURE` + `K6_AP_A/C`) + global `SQ_T0..T2` + global `BETA_T0..T2`. There are
`N_T = 2,834,360,675,993,913,896,468,480` (`<= 2^81.2293`) shared table-bank endpoints:
`N_T_Z128 = 120 * 2^73` (`<= 2^79.9069`) 128-TiB `Z_0` & `Z_1` banks,
`N_T_Z64 = 180 * 2^73` (`<= 2^80.4919`) 64-TiB `Z2_0`, `Z2_1`, & joint `ZZ2_W2` banks,
`N_T_64P = 645,636,042,579,834,306,560` (`<= 2^69.1293`) 64-PiB joint-packed `K6_32`/`K6_8` banks, `N_T_SQ0 = 2^65`, `N_T_SQ1 = 2^65`, `N_T_SQ2 = 2^67` global 64-PiB squaring banks (`w1[51]`-split `SQ_2`), `N_T_SQM0 = 2^46` (64 PiB), `N_T_SQM1 = 2^51` (128 TiB), `N_T_SQM2 = 2^66` (64 PiB) global middle-`m` banks, and `N_T_BETA = 2^41` (`2^40` `BETA_0` + `2^39` `BETA_1` + `2^39` `BETA_2`) global 4-PiB 448-bit `beta`-torus banks.
Each bank's identity is decoded from its disjoint 88-bit role-`B` endpoint index (`fabric.md` Section 1).
After the pools' 60-point sets are selected (Phase 0), the controller computes the per-pool Dirichlet strides (`DIRICHLET_SEARCH_BOUND <= 2^52.9340` insns inside `COLD_EXPLICIT_BOUND <= 2^113.0066`, using `<= 16 GiB` inside its backed `4 TiB` `EB` arena) and sends each per-pool bank
the 60 points `X_0 .. X_59` and stride descriptor of its pool (global `SQ_0..2`/`SQ_M0..M2` and `BETA_0..2` banks depend only on
fixed constants; all `N_T` banks conservatively receive `T_NODE = NODE_INIT + T_SETUP`,
`T_SETUP = MX * XSETUP + (4 * MX + 8) * MSG + 4096 = 60 * XSETUP + 248 * MSG + 4096`). A bank then:
1. computes the coefficient families of its table (`XSETUP = 2^17` a point): per-`X_j` `Z_0/1`, `Z2_0/1`, and joint `ZZ2_W2` scaled residues and torus increments, `K6_32`/`K6_8` elementary symmetric coefficients of the ten monic sextics `Q_0..Q_9` and 30 monic quartics `R_0..R_29`, global `SQ_0..2`/`SQ_M0..M2` constants `K_0, K_1, K_2`, and global `BETA_0..2` 448-bit `beta`-torus rounded steps;
2. forms `step_j` and `start_j` (`T_BANK_START = 2^15` charged per bank);
3. runs the builder on `T`'s dedicated 64-KiB `builder_stack` (`[0x800000, 0x810000)` inside `T_CTRL_CODE`,
   with `builder_scratch` at `[0x810000, 0x820000)`) writing directly into its backed aperture:
   - `2x 4096x tbld_p1_dir_pp/pm` (normalized 32-bit `UDIV` exact-run-length, `K_Z39 = 5,734`, `20481/2048` fast loop) + unified `4096x` (`32x128`) 6-insn 2-limb 2D-Dirichlet `st64b tbld_fe1` (`B = 128`, `K_FE1 = 2,710`, `TBLDFE1_FIX = 74`) for `Z_0`/`Z_1` (`FAM 0..119`, `R = 39` `128 TiB`, deterministic `<= 394 + (1297624024519537/49254684950528)*n`), `2x 4096x tbld_p1_dir_pp/pm` (`K_Z38 = 4,551`) + unified `4096x` `tbld_fe1` (`K_FE1 = 2,710`) for `ZZ2_W2` (`FAM 240..299`, `R = 38` `64 TiB`, `o2_d = 0`, deterministic `<= 394 + (16533929038594097/625484677251072)*n`), and `2x 4096x tbld_p1_dir_pp/pm` (`K_Z38 = 4,551`) + `2048x` (`16x128`) `UDIV` 2-limb 3D-Dirichlet `tbld_o2_fe1_dir` (`B_ab = 32`, `mul/umulh` resync, `K_O2 = 2,185`, `K_O2AB = 173`) for `Z2_0`/`Z2_1` (`FAM 120..239`, `R = 38` `64 TiB`, deterministic `<= 500 + (8413607088714014023/273336803958718464)*n`, `E_Z_CARRY = 0`),
   - `20x 4096x tbld_p1_dir_pp/pm` (`K = 22,934`, deterministic `<= 3,200 + (5061183590109750925/25216199671414784)*n`) for 7-bank `K6_32` (`FAM 300..306`, `R = 45`, 2,048-B 40-col rows), and `5x 4096x tbld_p1_dir_pp/pm` (`K = 36,406`, deterministic `<= 800 + (32095410605703190045/640461125133008896)*n`) for 5-bank `K6_8` (`FAM 307..311`, `R = 47`, 512-B 10-col rows),
   - 1D-Dirichlet vertex-split 1024x dynamic-`U` negative-`step2` `tbld_sq_dir` (`SQ_0`/`SQ_1`: `R=50, B=1, K=32,768, K_eff=32,767`) and `tbld_sq2_dir` (`w1[51]`-split `SQ_2`: `2^67` banks, `R=50, B=1, K=32,768, K_eff=32,767`) for global 64-PiB `SQ_0`/`SQ_1`/`SQ_2`, `16x` linear `tbld_sq_m0` (`25/8` insns/row) for global `SQ_M0`/`SQ_M1`, and `256x` `clz` exact-run-length `tbld_sq_m2` (`513/128` insns/row + `8,192`/bank) for global `SQ_M2`,
   - deterministic 16x-unrolled 7-limb `st64b` adder `tbld_beta448` (`<= 15 + (73/8)*n`) for global `BETA_0`/`BETA_1`/`BETA_2`;
4. executes `DSB SY` and participates in the explicit two-stage 7-level reduction-tree completion barriers (`T_SQ_BARRIER <= 2^79.9173` pre-Phase-0 and `T_BUILD_BARRIER <= 2^93.1452` post-Phase-0);
5. is verified by `table_check.py` (testing `tbld`, normalized 32-bit `UDIV` exact-run-length `4096x` `tbld_p1_dir_pp`/`tbld_p1_dir_pm`, `4096x` 2-limb 2D-Dirichlet `B = 128` `tbld_fe1`, `2048x` `16x128` `UDIV` exact-run-length 2-limb 3D-Dirichlet `B_ab = 32` `mul/umulh` `tbld_o2_fe1_dir`, 1D-Dirichlet vertex-split `1024x` `tbld_sq_dir`/`tbld_sq2_dir`, and `16x` `tbld_beta448`, asserting every constant against `certificate.py`), by `fabric_delta_checks.py` (testing `tbld_sq_m0`, `tbld_sq_m2`, and `SQ_T0` passive-latch semantics and bounds), and by `bank_checks.py` (verifying middle-`m` `SQ_TBL` `fe_sqr_r`/`fe_sqr_f`/`SQR_TBL_NC_BODY_H`/`fe_inv` and `yround`/direct-`B` `WORDS` across `33/33` direct-`B` frames within `[0, 1 + 7/2^19]` alongside the strict-provenance 312-FAM + `SQ_0..2`/`SQ_M0..M2` builder-to-reader round-trip test of `360/360` exact EC leaves, with `+128..+159` padding of `Z_0`/`Z_1` poisoned). `bank_checks.py` also verifies the leaf 31-insn `SQ_TBL` on carry-free vectors for the clean-path identity `2^-116*z^2 mod p` and on crafted carry-drop vectors for the exact congruence `2^-116*z^2-c1*2^256-c2*2^64 (mod p)` (`sq_tbl_drop_hits` nonzero); those carry-drop outputs are not claimed to satisfy the clean-path identity and are charged in `SQ_M2_ADD_BAD`/`SQ_FOLD_BAD` plus the Lemma V WLT/perturbation inventory.
A generator's private table setup uses `G`'s dedicated 64-KiB `builder_stack` (`[34 TiB + 0x7c00000, 34 TiB + 0x7c10000)`)
and `builder_scratch` (`[34 TiB + 0x7c10000, 34 TiB + 0x7c20000)`) inside `G34_CTRL_MMIO`, plus its boot store of `POOLREG`
(`POOLREG_INIT = 16`, plus one-time boot initialization of its `2-MiB` per-sub-slice constant table `sub_fwd_const` at `G34 + 0x8000000` (`1,024 x 2,048 B`: `+0..+319` 10 sextic `Q_0..Q_9` + `+320..+1279` 30 quartic `R_0..R_29` constants per sub-slice) charged as `FWD_CONST_INIT = 2,097,152` insns/G in Row 7; zero private generator lookup tables, `XTBLD_PRIV = 0`).
