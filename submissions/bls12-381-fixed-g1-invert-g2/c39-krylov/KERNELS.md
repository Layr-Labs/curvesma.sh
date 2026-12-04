# Kernels

Counts are differential callgrind Ir on linux/arm64, Debian12, GCC12.2 -O3
-fno-tree-vectorize -fno-tree-loop-distribute-patterns, Valgrind3.19. kernels_asm.b85 and kernels_nm.b85 (c38: norms2.s, norms2.txt, gen_norms2.py) are base85/lzma text sections: listings,
sources, patches and logs. model16.py holds charged constants. No SIMD is used. Machine premise: FEAT_LSE. Line run and run-walk apply add to an aligned 16-bit cell by one staddh (mod 2^16, no flags), one instruction as Valgrind counts.

## Main collection

Basis. Coordinates use common12's basis e_j of O_h (e_0 = 1; [0c]); an ideal (p, s, r) is a(s) = r b(s) mod p,
x(s) = sum x_j e_j(s): setups load e_1(s)..e_5(s) from the factor-base entry (measured: s^j by four power steps).
Walks, records and bounds are basis-blind.

slice12 recentres by exact adjugate remainders (measurements12.txt: checks MATCH). Record walk prices are exact quotients in REC_TAB;
setup6 (per (slice, pair) and per (run, pair)) is 60+72+21.13 instructions (c38: setup6f.s; was 406.87+72+21.13 for slice12.c's setup6), empty cosets1600. Line path: (cat linewalk.ed; echo w) | ed -s slice12.c (084b480c; no comments, .text as measured). A line
b5 = k is its L4 x W0 box (cell = idx4 W0 + r0 + b0): a walk level keeps one index, the inner run (x8) is staddh at q,
then q += 2 D0. Reference binary64 operations in order: same nodes and hits in order; in-order traces vs c9's
walk (each hit's (k, idx4, b0), each node's bits) (and c13's) match on 48 runs; brute force MATCH; log hits as c9's. LINE_TAB: the larger of base TAB and pooled
groups+2SE (measurements12x.txt; cachegrind, = callgrind on the old walk's 281 run pairs); cap4.91 above2^18.78. Apply was 5.76 per 16-byte slice-walk record (c35); c36 slice-walk records use the run walk's 8-byte format and lean8 (STORAGE.md, scatter8.s). CELLRES (no hits): total minus layout, scan (with leaf lists) and zero is0.002 per cell(2^24->2^26), charged0.02 (CELL_ROUTE). Scan (f only; c36: scan64b.s in kernels_asm.b85, hand-written; c35's scan64.s and slice12oh.c's scan_segment/SCAN8 kept for reference) is 51/64 = 0.796875 per
cell plus 29.08 per leaf (42.88 in c35): 64-cell groups of 51 instructions (eight ldp, sixteen packed subtracts of T x 0x0001000100010001, an or-tree, one tst against
0x8000800080008000 before any store, eight stp of H); the remainder (< 64 cells) takes at most one 32-, one 16- and one 8-cell group, each selected by one tbz on the length
(25, 13 and 7 instructions when taken; no loop), then a masked tail of 1..7 cells: 17 instructions with a 32-byte TAILK entry per tail length (lane masks m0, m1 and H masks
m0 & H4, m1 & H4; H4 = 0x8000800080008000), reset w & ~m | (m & H4), test ((w - T) & (m & H4)) by cbnz. scan_check.py interprets the listing for every leaf length
1..64 and 256 (per-leaf overhead at most 29.078125 <= 29.08, at length 25 = 16 + 8 + 1; [10s]). c38 charges each leaf its interpreted overhead for its length instead of that maximum: model16.SCAN_OV_S (lengths 1..63) and SCAN_OV_L (length mod 64, lengths >= 64; 13.5 to 30.078125, multiples of 1/64), with per-leaf cost 51/64 L + ov(L); scan_check.py's table ov(L) = per-leaf instructions - 51/64 L for L = 1..191 must equal model16.scan_ov ([10s], audit scan_kernel) and repeat with period 64 on 129..191 (a 64-cell group is the same 51 instructions wherever it falls, so the remainder path alone sets ov for L >= 64); pool_row's leafov sums ov over the row's scan leaves (exact lengths, p2a coset halving as before); an independent Unicorn AArch64 emulation of the assembled listing (400 random
segments, survivor densities 0-20%) gave identical survivors and memory. A group with a survivor takes a cold path that re-reads and resets it pairwise and appends
a 32-byte survivor record (cell, si, s, 0) carrying the survivor's sieve score s = (H + s - T) + T - H, read from the lane of w - T before the reset, then writes SENTINEL
(c36; c35's scan64.s emitted (cell, si) only): <= 93 instructions per survivor, charged per survivor inside C_NORMS (c38; c36-c37 charged it in its own ledger row 2^104.76): every survivor is normed, and C_NORMS = 16,700 >= norms2 max 16,598 + 7 (call) + 93; the ledger row stays at a nominal 2^66.
scan_check.py's reference emits (cell, si, s) and the interpreted kernel must match it record for record, so the score hand-off to the recheck (proof.md section 3) is checked.
The previous SCAN8 measurement (1.125 per cell; slice12oh.c and measurements-oh.txt) is kept for reference. Cells hold H + s (H = 2^15, s, T < 2^15): w - T has bit 15 iff s >= T. Layout is28.57 per suffix entry plus2^21 per slice and2^17
per2^32-byte segment; logs include allocation/zeroing. Norms (c38: norms2.s in kernels_nm.b85, nm_check.py; c37's norms.c and norms.txt, <= 48,231 Ir, kept for reference): nk() has norms.c's interface and outputs (N_f in 24 words, N_g in 12, L = lg(N_f), the compare L - sc <= T) and the same algebra (U = a^2, V = W b^2 mod h; F = U^3 (U^3 - 2 U^2 V + 2 V^3) + V^5 (U + V); N(F) through c_j = sum_i (-1)^i F_(i+j) F_i, g = M c and the cubic norm), regrouped as N = (g3 A + g4 B + g1 C)/64 with A = g0 g3 - 4 g1 g2, B = 2 g2^2 - g0 g1, C = 2 g1^2 (= g0 (g3^2 - g1 g4) + 2 (g1 (g1^2 - g2 g3) - g2 (g1 g3 - g2 g4)), norms.c's X4). It is generated straight-line C (gen_norms2.py, in kernels_asm.b85): 64-bit and __int128 arithmetic up to U^3, S, V^3 (exact by the bounds), then fixed-width product scanning over signed 64-bit digits (each word in [-2^63, 2^63); one MAC = mul, smulh, asr, adds, adcs, adc; a column's three-word accumulator emits one two's-complement word), with no tables, loops or calls except lg's. Widths: nm_check.bounds() propagates |values| through the exact dataflow for |coordinates| <= 2^13 and requires every stored value below 2^62 (64-bit), 2^126 (128-bit) or 2^(64n - 2) (n-word digit arrays; pm values before halving): F < 2^250 (4 words), c, g, 4 g1 < 2^505 (8), A, B, C < 2^1004 (16), 64 N < 2^1507 (24); g side 102, 205, 209, 415, 623 bits in 2, 4, 4, 7, 10 words. norms2.s is the objdump listing of nk() (aarch64-linux-gnu-gcc-12 -O3 -march=armv8.1-a -fno-tree-vectorize -fno-tree-loop-distribute-patterns -fno-stack-protector -ffixed-x18; 16,496 instructions; one rodata word). nm_check.py ([5t], audit norms2_kernel) interprets it instruction by instruction on 72 inputs (random |x_j| <= 2^13, all-extreme sign patterns, the zero pair, N = 1): N_f and N_g equal common12.norms word for word, L equals norms.c's lg and floor(16 log2 N_f) - 1 <= L <= floor(16 log2 N_f), the return value is [L - sc <= T]; callee-saved registers, sp and x18 untouched; nothing written outside the frame but nf, ng and *L; at most 16,598 instructions (the zero pair; random inputs 16,517-16,520; the only data-dependent part is lg). norms2.txt: qemu-aarch64 instruction counts (insn plugin; old 46,799 / new 16,539 per call with the driver loop) and a differential run of norms2 against norms.c on 10,000,000 inputs (uniform, extreme, extreme-and-zero, sparse, mixed magnitudes): 0 mismatches. C_NORMS 16,700 >= 16,598 + 7 + 93 (the scan survivor cold path). Bounds (f only): one evaluation is nbound31f's, bit-identical to the reference (measurements12.txt: 1154.6 on single rows). nb2 (C, not shipped: bytes) = model16.two_level around it (both levels, merge, scan-leaf cut) and embedding_bounds.hull; row contexts are inputs. Campaign (setting, law, size and rule fixed before the first draw): draw i by random.Random("c26-nb2:" + str(i)), a priced S then G region row with probability proportional to weight(qa) x evaluations / box cells / fk; unit = its box-block; Ir = (3 calls - 1 call)/2. On all 512 the hulls, leaves (interval, bounds, scope), evaluations and scan pieces equal the Python reference. Per evaluation mean 1173.6, sd 41.1, + 2 SE 1177.3, largest 1301.7 (255,728 evaluations): C_NB_EVAL = max(1154.6, 1178). Hulls per row 154.9, + 2 SE 155.10: C_NB_ROW = ceil(222.15 + 155.10) = 378 (nbrow.txt: 222.15 per row, 1254 per slice, charged 18500; nbrow.c not shipped). nb2.txt: n, sum, sum of squares, maximum of ceil(10 x); [10s] recomputes both prices.

For2^63<=p<2^64, wide12.c prepares a __int128 lattice (entries guarded at2^40),
then the unchanged walk; wide12.txt: identical .text, exact reductions, 400/400 planted
hits, MATCH. setup6w=141.00; REC_TAB_W x1.01, setup6 and1600 per empty coset cover these;
four preparations (A and coset) at5615924 per ideal fit the2^71.6 row.

## rec7: fixed-level DFS

rec7 enumerates L7={(b,t):t=r*b(s) mod p} over one canonical a-run, with a slab
t_lo<=t<=t_hi and the b metric in slice_mb.h. Source is original rec7.c
(sha25604a2ab937a56eebf)
plus rec7.ed ((cat rec7.ed; echo w) | ed -s rec7.c; wide basis preparation; walk7 calls walk7a.S from gen7.py). Prepare7w uses __int128 rows,
quad-precision GSO, a2^40 guard, congruence/determinant checks. A failed basis takes the slice walk.
Two-limb recentring is the inherited rec7 range assumption (entries below2^28).

Refinement lemma. walk7a runs the reference DFS levels 6..1 as fixed loops with the reference's binary64
operations on the same operands in order, so the same nodes and leaves. Integer bookkeeping is exact: slab clip
l0=max(l0,-floor(v/ad)), h0=min(h0,floor((W-v)/ad)), v=sgd t-TLs; runs split at k=0 into folded one-sign
sub-runs; so the same records in the same order. Page emission: the walk runs STORAGE.md's scatter itself. With {row, tails}
at entry (t << 14) + k of the run's line table (line k < 2^14 of a-value t; 8 Ir per entry, layout: carried over, not re-measured at this pitch): cell = row[i4] + b0, one post-indexed stp of (cell mod 2^32, log)
at tails[cell >> 30], tail stored back, hand-off iff its bit 20 is set (11 instructions; 9 where the entry address is a stepped register). Lemma: cell < 2^60, so the
index is < 2^30; a page is the lower half of a 2^21-aligned window, a tail a multiple of 8 in [page, page + 2^20], so stores stay in the page, full exactly when
bit 20 is set; a chunk gets its records in emission order. The stream equals the previous emitter's: page fingerprints and counts on all 5,120 draws, record by record (capture hook) on strata 0-7. Checks, 0 mismatches: 270 brute-force cosets, wide 432 pairs
(1728/1728 planted), in-order trace vs c14's walk (TCHECK; 32-record pages, a table per 4 lines); eight wrong
variants fail it.

Price: production campaign of x-walk-asm (ours; walk7a's cosets and records; rec7.txt XA, K7 lines; strata, sizes, estimator and seeds fixed before the first draw). A draw is one walk production makes: (row, quarter-octave band, ideal) with probability proportional to the reference charge weight(qa) x ln(band) x ref(l, T) x 1/p: a pool S or G region row the model prices with rec7; a degree-one prime ideal of the band (1/p); walked on the row's own run: sub-run t = 2u of the row's class (X: all b; Y: b_0 = 2k + 1 in the P2 basis), the config's b metric in those coordinates, the run's parabola lam_c A^2 - kap Q_a(a + t e_0) as centre and radius, residues r e_k(s)/2 mod p, coset -a(s)/2, stretch 660 up to 128 a-values, 90 above. Draw i of stratum k: random.Random("xwa-bls31:k:i"); 512 draws in each of 10 strata of the model density l (edges 4.99, 8, 10, ..., 24); all 5,120 kept. kappa = Ir / (H x ref): Ir = instructions of 2 cosets - 1 (callgrind); H = 2 x 0.999595 vb fk sum_u (lam_c - kap qa(2u))^3 / p, the hits the model charges for the walk (measured hits/H 1.0003..1.0008 per stratum); ref = REC7_TAB's interpolant, the envelope of c21's 544 bench points (x REC7_R2 = 1.29 above 1,024 a-values). REC7_K = mean + 2 SE per stratum (0.4612..0.6009; sd 0.03..0.08); model16.step7 = ref x REC7_K. [10r] recomputes every K from each stratum's count, sum and sum of squares of the values rounded up to 0.001. ref bounds every stratum's mean (K <= 1, checked); no per-walk bound is claimed (0 of the 5,120 walks exceed it; largest 0.813). Not modelled: the half-step centre offset of b_0 = 2k + 1. K7 counts whole walks with their page emission: no further per-record term. Run-walk records are 8 bytes (cell mod 2^32, 16 log2 p), stored by stp w7, w18, [x1], #8; campaign, trace and checks are this walk's. Owner (lean8.txt; MATCH vs C): page copy 1.0626 per record (16 ldp + 16 stp + subs + b.ne per 32), apply 3.1252 (per record ldp w, w; add; staddh; subs + b.hs per 16; 16-bit sums, the chunk's two low id bits in the array base). REC_ROUTE7 = 1.07 (copy + STORAGE.md's 0.0009 hand-off), C_APPLY7 = 3.13. Pair walk: f is
even in x ([0b]), so (b,t) is a hit of (p,s,r) iff (-b,t) is one of (p,s,-r): one walk per pair over both signs of b5
(the bench) emits both ideals' hits, 2 x coset cells/p. model16 reads ref at l = lg+1+log2(lower/upper) - log2 p ([3]), one
setup6 per pair. Basis preparation is unchanged, <=3995157 narrow and
150271737 wide instructions; six bases (2 for A, 2 per run coset) per2^59.56 ideals from2^48 to2^64, all at
the larger price times2^0.05, fit2^75.09 units.

## Coset walks (P2)

On b_0 = 2k + 1 or t = 2u the kernels run unchanged on the lattice in (k, b_1..b_5) or u (constants halved mod p, one
region axis halved); the target (c - 1)/2 adds 9.0 Ir to setup6 (415.87), charged 10. COSL lines: the line walk on b_0 = 2k at 2^25, below LINE_TAB ([10r]).

## Descent

dsieve16 certifies congruences/determinant, enumerates, leaf-tests and ranks hits
(checks throughR256, DESCENT.md). Hit1100 (walk/rank1000, transfer84, apply9); scan5, zero1,
bound2400 per cell; pair setup2^25.1.

## Stage B (K1, K2)

K1 = the FFT SRT below with P24 (1,077,871 primes, 24,197,143 bits, checked), root by two exact divisions (k1.c, sha256 602bb96d7ee63748). On 6 waves of real pool norms every remainder equals mpz_mod; charged as FFTPTS, per leaf: 758,037 (2^14 leaves), 748,999 (2^15; 3 waves, + 2 SE 749,038), 870,463 (2^16). K2 (k2.c, sha256 ce36ea41483bd5f1, plain C): 2-part, Montgomery reduction of y, 10 Montgomery squarings, divstep gcd, exact division, both logs; on 1,024 real norms every output equals Python's; Ir = (3 calls - 1 call)/2 per leaf: mean 70,433, sd 2,330, + 2 SE 70,579, largest 78,471. C_SB = 749,038 + 70,579 + 200 (25-word hand-over, window test; allowance) <= 820,000. Sources not shipped (bytes); sb.txt: n, sum, sum of squares, maximum; [10k].

## FFT SRT: band strip and g batch

srtf.c (sha256 ac0437e59fb4865a): the proof.md SRT lemma over GMP 6.2.1 (Debian arm64, static; same toolchain).
Exact vs mpz_mod and a gcd strip (archive fft.txt SRTWAVES). FFTPTS N:charged (rounded up): differential
Ir + 1000 per allocator call + realloc copies, x 1.10 (NEON copies <= 8.1%); all <= F(N) = 8.5 N log2(N)^2 + 1200
([10b], audit); charged/F 0.85 at 2^20, 0.46 at 2^26. Above 2^26 limbs (P_g 2^64.03, root ~2^65.2) a product is a
distributed Schoenhage-Strassen multiplication (pieces of ~sqrt(4N) limbs multiplied locally; 6 transposes at the
descent's 84 per record: + 504 N, model16.fft_F). H-FFT: local work <= F; the largest measured c = charged/(N log2 N
log2 log2 N) is 33.31 (2^20): 13.1k per limb at 2^65.2 vs F's 36.1k.

_combine is hand-written (two adds/adcs chains, 32 instructions; idea: yukonautominer, Provenance); 2,000,000 inputs equal to the compiled one.

## Pair setup (c38: setup6f.s, setup_check.py)

The per-(slice, pair) and per-(run, pair) setup computes the walk's constant c = a(s) r^-1 mod p from the slice's (or run's) a-vector. slice12.c's setup6 does it by
Horner in s with 13 Barrett reductions (bar_red): 391.49 instructions per call at p = 1048583, 354.11 at p = 2^63 - 25 (setup6f.txt: qemu-aarch64 8.2.2 with the
libinsn plugin, aarch64 GCC 12 at the measurement flags, differential against an empty call in the same driver), which the bench of measurements12.txt
priced at 406.87 and 374.07 per (slice, pair) with its driver (15.38 and 19.96 per unit above the function).

setup6f.s (hand-written, 39 instructions, straight-line, no stack) reads per ideal F_j = e_j(s) r^-1 2^64 mod p (j = 0..5, e_0 = 1), O = p 2^40, p and
n' = -p^-1 mod 2^64 from the factor-base entry and the six coordinates a_j (|a_j| < 2^37 supported; production |a_j| < 2^12.1 from the region's quadratic form).
It accumulates U = O + sum a_j F_j with mul/smulh and adds/adc (F_j < p < 2^63, so the signed high product is exact; 0 <= U < p 2^41), then one Montgomery step:
m = U_lo n', c = (U + m p)/2^64 = U_hi + umulh(m, p) + [U_lo != 0] (the low word cancels; cmp U_lo, #1 gives the carry), c < 2p, and one conditional subtract
(subs, csel) gives c in [0, p). Since O = 0 mod p and every F_j carries the factor 2^64, c = U 2^-64 = sum a_j e_j(s) r^-1 (mod p) exactly: the value setup6 returns.
setup_check.py ([10], audit setup6f_kernel) interprets the listing on 3,000 cases (p of 15..63 bits, random and extreme a_j up to 2^37 - 1, random e_j(s)):
the output equals sum a_j e_j(s) r^-1 mod p and, on the 1,500 power-basis cases (e_j(s) = s^j, |a_j| <= 4095), slice12.c's setup6 ported line by line
(bar_init, bar_red, aoff); plus 64 edge cases with U_lo = 0 (O = p 2^64, a = 0); 39 instructions on every input; registers, sp and memory as required.
The same driver gives identical checksums for setup6 and setup6f over 300,000 calls at four primes. Charged 39 + 21 = 60 per (slice, pair), covering the
bench driver's larger overhead (19.96); C_SETUP6 = 60 + 72 + 21.13 keeps the other two terms. Wide primes (p >= 2^63; setup6f needs p < 2^63) keep setup6w (141.00 per call in its bench loop, wide12.txt): each wide pair is
charged WIDE_SETUP x C_SETUP6 = 1.53 x 153.13 = 234.29 >= 141.00 + 72 + 21.13 ([10w]; WIDE_SETUP was 1 while setup6's 406.87 covered setup6w). Preparation per ideal: F_j by six modular multiplications, O by two shifts, n' by Newton
(7 steps): < 2^9 instructions, inside the factor-base row (2^23.4 per prime); the entry gains <= 80 bytes per ideal (STORAGE.md).

