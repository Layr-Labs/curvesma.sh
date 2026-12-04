# Storage and addressing

Objects are bounded and addressed by (owner, local index); store16.py is the reference ([11]).

## Relation collection

A segment is one line b5 = k of a slice, held as its L4 x W0 box (cell = idx4 W0 + r0 + b0; <= 2^59.639 positions,
store16.line_box_bound), so a cell index fits 60 bits; 16-byte row descriptors in 2^16-entry pages mark the region cells,
the only ones written.

Record format (c36). Every record walk, the slice walk included, emits the run walk's 8-byte record (cell mod 2^32: uint32, 16 log2 p of the
walked ideal: uint32): records carry scores only (proof.md section 3), so the ideal id the c35 slice-walk record carried (cell: uint64,
ideal: uint64) was never read. The slice walk writes each record directly to the current page of its chunk, chunk = cell >> 30 (chunk id
< 2^30), through a 2^30-entry tail table (8 GiB), with the run walk's page rule: a page is the lower half (1 MiB, 2^17 records) of a 2^21-aligned
window and a tail lies in [page, page + 2^20], so the page is full exactly when bit 20 of the tail is set. Hot path (scatter8.s in
kernels_asm.b85; inline at the hit): lsr, tail load, post-indexed stp of (w cell, w score), tail store, tbnz bit 20: 5 instructions; charged 7
(the c35 16-byte scatter's charge, which also covers the same five as a bl/ret routine). rec8_check.py interprets scatter8.s ([10s], inside the audit):
300,000 records over five chunks, two page hand-offs, every page's records in emission order equal (cell mod 2^32, score), hand-off queue exact,
6 instructions per call (5 inline), cold path <= 14 per full page. Full pages go to the chunk's page directory in order; the chunk owner copies
them and applies them to its 2^30-entry uint16 sum array (2 GiB) with lean8 (KERNELS.md: copy 1.0626 + hand-off 0.0009 per record, apply
3.1252; the chunk's two low id bits sit in the array base, so cell mod 2^32 addresses the cell), then scans it against the thresholds (no recovery).
Open pages hold <= 2^30 x 1 MiB = 2^50 bytes per line in flight (2 MiB windows: 2^51 bytes of address space).

Price per retained slice-walk record, end to end: scatter 7 + copy and hand-off 1.07 (REC_ROUTE7) = 8.07 (REC_ROUTE; was 10.01 for the 16-byte
record: scatter 7 + copy 3 + hand-off 0.0009, measured under qemu-aarch64 8.2.2, differential 2^18 -> 2^19 records), apply 3.13 (C_APPLY = C_APPLY7, lean8;
was 5.76, the 16-byte apply of slice12oh.c, still listed in measurements-oh.txt). The sums the owners hold are unchanged: the same cells receive
the same scores in the same order. Run-walk records (same format) are scattered inside the measured walk (KERNELS.md); copy and hand-off 1.07, apply 3.13.
Plus 0.02 per cell (CELLRES, KERNELS.md); the scan (scan64b.s) resets each f sum it
reads to H, each survivor is emitted as a 32-byte record (cell, si, s, 0) whose s is the survivor's sieve score, which the recheck (L - s) and stage B (O = L - s - Lm)
read; its SENTINEL is cleared after the scan (cold path <= 93 instructions per survivor, charged in the scan-survivor ledger row; scan_check.py checks every record's s).
Contaminated runs' primes in [2^63, 2^64) take the wide path (same records).
Stage B: rechecked survivors (N_f, z, L, s, cell: 25 words) wait in waves of 2^15; wave, trees and P24 (3.1 MB): < 2^27 bytes; a worker's last partial wave is misc.
Primes in [2^48, 2^64) on a run (KERNELS.md, rec7): a run's slices live together (one walk per (run, ideal pair) emits
records into every slice's chunks): <= 2,048 a-values (RUN_T), 2^77.1 cells (slices <= vb (1751/2000)^3 x 0.999595) in boxes of <= 20.35 x
their cells, 4 bytes per position and 0.575 16-byte records per cell: below 2^83.6 bytes. Each slice adds a (Kl+1) x 16-byte line table (< 2^16 bytes) at offset 2^18 t of the run's table: address space, resident in the 4 KiB pages touched (<= 2^16 + 2^12 bytes per a-value; with huge pages up to the 2^18 reserved); run-walk pages are lower halves of 2 MiB windows (upper halves never written); its lines' tail tables and open pages (above) add < 2^72.1 bytes per run. T enters the walk only as the slab width (< 2^11) and the number of line tables; cell and tail widths do not change. The six 7-dim bases per ideal take < 2 KiB each: < 2^73.2 bytes.

## Descent nodes

A node's sieve emits records (u64 owner = index >> 40, u64 offset = index mod 2^40, u16 16 log2 p; separate f and g
streams; dsieve16 rec_t) to the owner, which adds into its two 2^40-entry uint16 score arrays (a score is <= 16 x
the norm size, below 2^16 at every node). All owners hold their arrays at once: a node of half count H uses 4H bytes, at
R = 384 (H < 2^102.44) 2^104.44 bytes over < 2^62.44 owners, offsets < 2^40. The kernel refuses balls whose half count
reaches 2^103; [7] audits every sieved node (largest score 32,709) and store16.check round-trips the split at the
boundaries, including index 2^94. Records stream through unstored; transfer at 64-bit owner ids: four 16-bit radix passes (64) + append 6 + flush 4 + directory 2 + dispatch 8 = 84 per
record, inside SIEVE_HIT. 2^40 workers hold the exact ball index tables (12 x (R^2 + 1) x (2R + 1) x 16 bytes =
2^34.34 at R = 384, 2^74.4 in all); nodes run singly, so the descent's peak is 2^104.44 + 2^74.4 < 2^105 bytes.

## Linear algebra

N <= 2^56.7309 < 3 x 2^64/320 elements of four 64-bit limbs. The n = 130 sequences advance in groups of five; x_j and
chi x_j share 320-byte slot j (bytes 320 j, 320 j + 160; vector v at + 32 v), 2^64/320 slots per owner (four owners).
A row stores per owner four groups (sign x unit/general) of offsets; each owner sends a (pos, neg) partial sum up
a fixed tree to the row owner, which reduces with _row_red: pos - neg mod r in [0, 2r); the Schirokauer columns are right-hand sides (proof.md section 4). Kernels (kernels_asm.b85) are counted by [10].

Krylov passes (c39: krylov5c.s, generated by gen_k5c.py, replaces c34's hand-written krylov5b.s; both, and the compiled krylov5.s, stay in kernels_asm.b85 for reference). A stored entry
is the absolute address of x_j or chi x_j (slot base + 320 j, + 160 for chi x_j) in its owner's space: each owner process has one fixed slot base, so the
offsets are converted once, one add per stored entry when the matrix is loaded (< 2^65 instructions in all: misc row), and the per-entry base add disappears.
owner_part handles the four groups (sign x unit/general) of one owner inline, with no calls. Unit group: the 25 accumulator limbs (five vectors,
five limbs) stay in registers; per entry one ldr (post-indexed) of the address, ten ldp, twenty adds/adcs, five cinc (36), and the loop is unrolled four
times with a computed entry (Duff: add, lsr, and, two or three tbnz/b per group), so subs, b.ne run once per four entries: 146 per four entries, 36.5 per entry,
7.3 per unit vector-entry (krylov5b.s: 38, 7.6). General group, in two passes (vectors 0-2 with 15 accumulator limbs in registers, then vectors 3-4 with 10),
not five: per entry and pass one ldr, one ldrb (coefficient c < 2^8), subs, b.ne, and per vector two ldp, four mul and four umulh, a four-instruction carry chain
forming c x (< 2^264, five limbs, no overflow), adds + three adcs + adc into the accumulator (19): 61 + 42 = 103 per entry, 20.6 per vector-entry (was 23). Block and sign are fixed per group. a + b chi is |a| entries on x_j, |b| on chi x_j; as before, a coefficient c <= 4 is stored
as c unit entries (so the dense-band grouping and its measured price ratio see the same entries), larger c as one general entry: k5 charged C_ENTRY_K
(PREREG-U campaign recomputed at these prices, section 9, [10]). The grouped/plain price ratio (0.8406, tables) is (U a' + G b)/(U a + G b) with only unit
entries grouped (a' <= a, a' a fixed fraction of a: grouped sums are added by the same unit loop); it is increasing in (G b)/(U a), and b/a falls from 33/7.8
(the campaign's prices) to 23/7.6 (c34) and 20.6/7.3 (c39), so the charged ratio still bounds it.
owner_part's fixed work (prologue/epilogue, accumulator loads and stores, count tests, pointer resets, the Duff entry and the unrolled loop's remainder
2 ceil(u/4) - u/2 <= 1.5 per unit group) is at most 179 instructions per owner and five vectors (all four groups nonempty, both unit counts = 1 mod 4; 23 when all
are empty): every call costs at most 179 + 36.5 per unit entry + 103 per general entry. krylov_check.py interprets krylov5c.s instruction by instruction ([10]; 120
cases including every unit count 1-8 per sign with general counts 0-2, all-ones limbs, 2^255, zero, 255 coefficients, empty groups; sums exact modulo 2^320,
callee-saved registers and sp restored; the maximum 179 is also reached and not exceeded over all unit counts 0-8 x 0-8 and general counts 0-3 x 0-3, and the
remainder repeats mod 4); an independent Unicorn AArch64 emulation of the Keystone-assembled listing (3,000 random cases, counts 0-13) gave identical sums and the
same maximum 179. (c34's krylov5b.s: 176 + 38 u + 115 g; the same harness reproduced the compiled krylov5.s at 267 + 39 u + 165 g, its callgrind figures.) + 6 args/call: 37 per vector. Each new chi x_j is
_chi_mul (Montgomery, chi 2^256 mod r, exact; c37: hand-written in la_hand.s, the compiled 194-instruction listing stays in la_mac.s): 3 args + call + 144 = 148 <= 150 (C_CHI, [10]).
la_hand.s _chi_mul: 4 x 4 operand-scanning product (63), then four word REDC rounds (18, 18, 18, 17): m = t_i n' (n' = -r^-1 mod 2^64 = 0xfffffffeffffffff, one movn);
as r_0 = 0xffffffff00000001, t_i + lo(m r_0) = 0 mod 2^64 with a carry exactly when t_i != 0 (cmp t_i, #1), so lo(m r_0) is never formed; the top carry of round i
is added with hi(m r_3) in round i + 1 (y CM + M r < 2^512: none after round 3); 6 ldp, 2 stp, ret. No callee-saved register, no branch. The output is REDC(y CM)
itself, bit for bit the compiled routine's, < 2r for every y < 2^256. la_check.py ([10]) interprets it on 409 inputs (0, 1, r - 1, r, 2r - 1, 2^256 - 1, 2^255, 2^64 - 1, chi, random)
against Python's REDC and chi y mod r, with callee-saved registers, sp, x18 and the written bytes checked; an independent Unicorn AArch64 emulation (20,000 inputs) agrees.
Dense-band tables (proof.md section 4): each group's 4th owner (free >= 2^64 - 320 max(N - 3 x 2^64/320, 2^28) > 2^63.99 bytes), 2^47.71 x 160 bytes (26 groups: < 2^60), by red_row_u (tab.txt: 18.40 Ir per element).

Row tail (four owners): 3 sends (_send_pair 15 + 18 transfer), 3 combines (_combine 32 + 2), _row_red 65 + 6
args/call (pos, neg < 2^323, output < 2r), headers 10/owner (40), routing 40, owner_part 4 x ceil((179 + 6)/5) = 4 x 37 (c39; c34: 176): 500 (C_ROW, owner10.row_tail).
_row_red (one Barrett step): D = pos - neg + ceil(2^323/r) r < 2^324 + r, q = floor(floor(D/2^248) mu/2^79), mu = floor(2^327/r), output
D - q r mod 2^256; 0 <= D/r - q < 1 + 2^248/r + D/2^327 < 1.14, so the output is D - q r, in [0, 2r). Horner/generator reductions:
_row_redc(0, 0, s) on Montgomery forms (R = 2^320), 266, charged 270 (C_RED9); generator terms 78 (c37: la_hand.s _bw_full, was 97 compiled). _row_red and _row_redc are straight-line (callgrind
65, 260 Ir/call; the compiled _chi_mul 194); 800,000 / 50,007 / 60,007 random and extreme inputs match Python.
Projection and generator multiply-accumulate (c37, la_hand.s, same interfaces as bw_dot2.s and bw_dot.s's _bw_full, which stay for reference): per term, load a (two or four limbs,
post-indexed ldp) and b (four limbs), form the 6- or 8-limb product with the operand-scanning rows of _chi_mul (2 x 4: 29, 4 x 4: 63), add it to the 7- or 9-limb
accumulator in one adds/adcs chain with adc into the top limb, subs, b.ne: 41 per projection term (C_PROJ 41, was 60 for bw_dot2.s's 59) and 78 per generator term
(C_FULL 78, was 97). la_check.py checks both loops (n = 0, 1, 2, 3, 7 terms; all-ones, zero and random limbs): accumulators exact modulo 2^448 / 2^576, per-term count
exactly 41 / 78 by differences, fixed work 17 / 23 plus saves; Unicorn: 3,000 cases agree with Python and with the compiled listings (59 / 97 per term).

## Aggregate

Peak storage is <= 2^105 bytes. The main phase
stays below 2^86 bytes: a run's sum arrays and records (< 2^83.6), rec7 bases, active record pages, stored
relations (< 2^80), the sparse matrix (< 2^70.8), Krylov block (< 2^71), Horner/projection vectors (< 2^76), the generator's sequence and Kronecker workspace (< 2^85),
factor base (< 2^70, plus c38's setup6f entries: F_0..F_5, O, n' <= 80 bytes per ideal, < 2^66 bytes: < 2^70.1), canonical-list staging 2^78, P_g, P2, a wave and their trees (< 2^74), and smaller tables.
