# Six-class secp256k1 rho with fused F1 and branch key: a 634-instruction step (126.0571)

**Claim.** For a uniform full-production secp256k1 input `Q=[x]P`, the classical cold six-class
(negation + GLV) parallel Pollard-rho attack of `upstream-proof.md`, with the counted kernels and
bookkeeping rows of this document, recovers `x` with probability greater than `0.39001` under the
explicit H1 heuristic. A global meter charges every action before it runs, so on every run its total
work is at most

```text
time_log2 = 126.0571 = 1260571/10000
```

target-group-operation equivalents (C = 1000 scalar AArch64 instructions per unit). Peak memory is
below `2^72` bytes; preprocessing is capped at `2^59` units, charged and included; nonuniform advice is
zero. This is an analytic heuristic bound, not a practical break.

## 1. What changes

This package starts from blocksek's accepted `b5de673a` package (`126.0864`), whose full construction,
fused x3 field kernels, two counted batch loops, walk, census and accounting are reproduced here for review.
The new hot-path work is confined to the analytic arrival rows in section 3:

1. The truncated F1 product is the same exact residue modulo 2^64, but four `MADD` instructions replace four
   `MUL` plus four `ADD` instructions. F1 costs 13 rather than 17 instructions.
2. A `TBZ` on the top bit of canonical y selects the in-place `p-y` subtraction on the high-bit branch.
   A cold check sends the narrow low-bit boundary slab to an exact comparison. A second table base, offset
   by 256 bytes once per batch, lets the two sign branches use short address tails. K overwrites y in the
   same four registers. The ordinary sign/key/partition/address rows cost at most 9 rather than 18
   instructions; cold work is metered separately.

The batch loops stay 105 and 465 instructions. The ordinary step is charged at the high-bit branch's
**worst-case** cost, with no expected-branch discount: **105 + 465 + 64 = 634 instructions = 0.634 units**.
The corresponding traversal and doubling bounds are 658 and 781 instructions. All work and inherited rare
field-kernel events remain charged. The cold-check frequency estimate rests on the same pseudo-random
point premise as the accepted package's small-coordinate failure row and is disclosed in section 5.3.

| item | accepted `b5de673a` | this package |
| --- | ---: | ---: |
| R, cycle detection | 2^20, checkpoint only | unchanged |
| fe_mul / fe_sqr / fe_sub2 | 85 / 64 / 15 | unchanged |
| batch pass 1 / pass 2 | 105 / 465 | unchanged |
| F1 truncated product | 17 | **13** |
| sign/key + partition/address | 12 + 6 = 18 | **at most 9 ordinary; cold billed separately** |
| other analytic arrival rows | 42 | 42 |
| analytic rows | 77 | **64** |
| ordinary / doubling / traversal | 647 / 794 / 671 | **634 / 781 / 658** |
| claimed time_log2 | 126.0864 | **126.0571** |

## 2. The counted kernels

`kernels/gen_loops.py` emits the two loops as straight-line AArch64 (`kernels/secp_loops.s`) and, from the
same emitters, the test wrappers `t_mul`, `t_sqr`, `t_sub` and `t_reduce` (`kernels/secp_tests.s`).
p = 2^256 − C0 with C0 = 2^32 + 977, so 2^256 ≡ C0 (mod p). A field element is four little-endian 64-bit
limbs; **weak** means any value in [0, 2^256), **canonical** means [0, p). Walk points and table points are
canonical, except after the rare event of section 2.4. x4 holds C0 inside the loops.

### 2.1 fe_mul: 32 products and six carry chains (62)

Write `(Hij, Lij)` for the high and low words of `a_i·b_j`. `Lij` sits in column `i+j` and `Hij` in column
`i+j+1` (column k has weight 2^(64k)). The columns 0 to 7 hold 1, 3, 5, 7, 7, 5, 3, 1 words. Reducing a column
of t words to one word takes t − 1 two-word additions, 24 in all. An ADDS/ADCS chain makes one addition per
column and hands its carry to the next column inside the same chain; MUL and UMULH between its instructions
leave the flags alone. Every chain therefore ends with one addition of its last carry. Columns 3 and 4 need
six additions each, so at least six chains are needed; the row-by-row schedule of the public package used
seven (31 additions), this one uses six (30):

| chain | col 1 | col 2 | col 3 | col 4 | col 5 | col 6 | col 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | H00+L01 | H01+L02 | H02+L03 | H03+L13 | H13+c | | |
| 2 | +L10 = z1 | +H10 | +H20 | +H30 | H22+c | | |
| 3 | | +L20 | +L30 | +L22 | H13'+H22' | H23+c | |
| 4 | | +L11 = z2 | +H11 | +H12 | +H31 | H32+c | |
| 5 | | | +L12 | +H21 | +L23 | H23'+H32' | H33+c |
| 6 | | | +L21 = z3 | +L31 = z4 | +L32 = z5 | +L33 = z6 | +c = z7 |

z0 = L00. "+X" adds word X to the column's running sum; "H+c" adds only the incoming carry to a high word.
The chains run in the order 1 to 6, and every word is used exactly once (the experiment's port asserts it).

- **No carry is lost.** A high word is at most ⌊(2^64 − 1)^2 / 2^64⌋ = 2^64 − 2, and chains 1 to 5 end by
  adding one carry bit to a high word no earlier instruction has touched (H13, H22, H23, H32, H33), so
  those ADCs cannot carry out. Chain 6 ends by forming z7 after z0 to z6 are final; the eight limbs then
  satisfy Σ z_k·2^(64k) = a·b < 2^512, so z7 < 2^64. Every other addition's carry is consumed by the next
  instruction of its chain. Hence (z0, …, z7) = a·b exactly.
- Each product is formed just before the addition that consumes it, and an operand limb is released after
  its last product, which keeps the register peak of fe_mul at 15 including its 8 operand limbs.

### 2.2 The reduction (23)

z = L + H·2^256 with L, H < 2^256 (the eight product limbs).

1. **H·C0** (8 + 4): four MUL and four UMULH give g_j, k_j with g_j + 2^64·k_j = z_(4+j)·C0, k_j ≤ C0 − 1.
   ADDS g1+k0, ADCS g2+k1, ADCS g3+k2, ADC k3+c gives H·C0 in five limbs; H·C0 < 2^256·C0, so the ADC
   cannot overflow.
2. **s = L + H·C0** (5): ADDS, 3 ADCS, then ADC into the fifth limb s4. Since
   s ≤ (2^256 − 1)(1 + C0) < (1 + C0)·2^256, s4 ≤ C0.
3. **w = s4·C0** (2): MUL and UMULH; w ≤ C0^2 < 2^65.
4. **t = (s mod 2^256) + w** (4): ADDS, 2 ADCS and ADC, which return t mod 2^256. t ≡ z (mod p) because
   2^256 ≡ C0, and t < 2^256 + C0^2.

**23 = 8 + 4 + 5 + 2 + 4.** There is no final fold (f99114e0 spent 3 instructions on it, the public package
5). If t < 2^256 the result is t, a weak value ≡ z (mod p). If t ≥ 2^256, then C0 ≤ t − p < C0^2 + C0 and
t − p ≡ z, so z mod p = t − p and the result t − 2^256 = z mod p − C0 is wrong. That needs
z mod p < C0^2 + C0, probability (C0^2 + C0)/p < 2^-191.99 for a uniform residue. The reduced values (the
batch products and inverses, λ, λ^2 and λ·(x_W − x3)) are products of pseudo-random field elements, the
premise of the exceptional-addition row, so the event is a failure row of 7·(S_ops + 2^61)·(C0^2 + C0)/p =
2^-62.48 per run, with at most 7 reductions per batched operation (section 5.3). The experiment constructs
such inputs directly (section 2.6): for a chosen high half H it solves for the low half L that puts
s mod 2^256 inside [2^256 − s4·C0, 2^256), including the boundary t = 2^256, and checks that the kernel
returns exactly z mod p − C0.

### 2.3 fe_sqr (64)

- **Off-diagonal sum** O = Σ_(i<j) a_i·a_j·2^(64(i+j)) (12 + 8). Six products. Columns 1 to 6 hold 1, 2, 3, 3,
  2, 1 words, so six two-word additions in two chains: chain A adds L03+L12 (column 3), H03+H12 (column 4)
  and its carry into H13; chain B adds H01+L02, then H02, L13, the incremented H13 with L23, and its carry
  into H23, which is o6. As in fe_mul, the carry-only additions land on untouched high words, and o6 is the
  top limb of O < 2^448. The public package used 9 additions (three chains).
- **Doubling** (6). 2·O ≤ a^2 < 2^512, so no bit is lost: LSR d7 = o6 >> 63 and five EXTR #63 give d2 to d6.
  The low limb d1 = 2·o1 mod 2^64 is not formed: the first diagonal addition is ADDS z1, H00, o1, LSL #1,
  and the bit shifted out of o1 is bit 0 of d2, already taken by the EXTR.
- **Diagonals** (8 + 7). a_i^2 by MUL and UMULH, then ADDS z1, five ADCS for z2 to z6, and ADC
  z7 = d7 + H33 + c, the top limb of a^2 < 2^512, which cannot overflow.
- **Reduction** (23).

**64 = 20 + 8 + 6 + 7 + 23.**

### 2.4 fe_sub (9) and fused fe_sub2 (15) for x3

**fe_sub(a, b)**, a weak, b canonical, is unchanged: SUBS, 3 SBCS; CSEL of C0 on borrow; SUBS, 2 SBCS, SBC.
On borrow the wrapped value is at least C0 + 1, so subtracting C0 cannot borrow again; the result is weak and
≡ a − b. Without a borrow the result is a − b, which is at least p only if a ≥ p and b ≤ a − p < 2^256 − p =
C0. So it is canonical whenever a is, and whenever b ≥ C0.

**fe_sub2(a, b, c)** computes a weak value ≡ a − b − c (mod p) in **15** instructions, against 18 for two
fe_sub calls. Schedule (x18 holds the first borrow mask; it is outside the general pool and was unused in
the base package):

1. raw `t ← a − b` (SUBS, 3 SBCS) and `x18 ← b1 ? C0 : 0` (CSEL; flags preserved) — 5;
2. raw `t ← t − c` (SUBS, 3 SBCS) and `m2 ← b2 ? C0 : 0` (CSEL) — 5;
3. `x18 ← x18 + m2` (ADD; `(b1+b2)·C0 ≤ 2·C0 < 2^33`) — 1;
4. `t ← t − x18` (SUBS, 2 SBCS, SBC) — 4.

After the raw double subtraction the register holds `a − b − c + (b1+b2)·2^256`. Subtracting
`(b1+b2)·C0` yields `a − b − c + (b1+b2)·p`, which is the required residue, **provided the final
subtraction does not itself borrow**. A final borrow needs the intermediate value `< (b1+b2)·C0 ≤ 2·C0`,
probability below `2·C0/2^256 = 2^-223.99` for a pseudo-uniform intermediate; section 5.3 charges
`(S_ops + 2^61)·2·C0/2^256 = 2^-96.29` per run (one x3 formation per ordinary or doubling step). On that
rare event the kernel returns a wrong weak value and the run is counted as a failure of the success bound,
exactly as for the reduction-carry and small-coordinate rows.

The step forms `x3 = fe_sub2(λ^2, x_W, x_T)` and `y3 = fe_sub(λ·(x_W − x3), y_W)`. λ^2 is weak; x_W and
x_T are canonical. Outside the final-borrow event, x3 is canonical unless the small-coordinate event of the
base package fires (x_W < C0), and y3 is canonical unless y_W < C0. Those two events remain a failure row of
`2·(S_ops + 2^61)·C0/p = 2^-96.29` per run. `x_W − x3 = fe_sub(x_W, x3)` needs x3 canonical, which holds
outside the same events. The doubling uses the same fused x3 (section 4).

### 2.5 The two loops (105 and 465)

**Pass 1** is unchanged from the base: LDR of the table pointer and two LDP each for x(T_i) and x(W_i) (5);
dx_i = fe_sub(x(T_i), x(W_i)) (9, canonical); two STP each for acc_(i−1) and dx_i into slot i (4);
acc_i = dx_i·acc_(i−1) with the reduction writing into the four loop-carried registers (85); SUBS + B.NE (2).
**105.**

**Pass 2** (backward, i = n−1 … 1). R ≡ 1/(dx_0···dx_i) stays in x25–x28 across iterations. Per iteration:

| work | instructions |
| --- | ---: |
| LDR table pointer; 2 LDP acc_(i−1); inv = R·acc_(i−1) | 1 + 2 + 85 |
| 2 LDP dx_i; R ← dx_i·R (result into x25–x28) | 2 + 85 |
| 2 LDP y(T_i), 2 LDP y(W_i) (kept to the end); dy = fe_sub(y_T, y_W) | 4 + 9 |
| λ = dy·inv; λ^2 | 85 + 64 |
| 2 LDP x(W_i) (kept); 2 LDP x(T_i); x3 = fe_sub2(λ^2, x_W, x_T) | 2 + 2 + 15 |
| x_W − x3 = fe_sub(x_W, x3); 2 STP x3 | 9 + 2 |
| λ·(x_W − x3); y3 = fe_sub(·, y_W); 2 STP y3 | 85 + 9 + 2 |
| SUBS + B.NE | 2 |
| **total**: 4·85 + 64 + 3·9 + 15 + 13 loads + 4 stores + 2 | **465** |

Walk 0 uses R itself as its inverse after the loop. This is the standard affine addition
λ = (y_T − y_W)/(x_T − x_W), x3 = λ^2 − x_W − x_T, y3 = λ(x_W − x3) − y_W, with canonical outputs outside the
events of section 2.4.

**Registers.** The pool is x5–x17 and x19–x30 (25 registers). x29 and x30 are saved with x19–x28 by the
prologue and restored before RET; the loops call nothing. x0–x3 hold the count and the three array pointers, x4
holds C0, and **x18 holds the first borrow mask of fe_sub2** (section 2.4). The register peak is 25 in pass 2
and 16 in pass 1; there are no spills and no stack access inside either loop. Both loops are single basic
blocks: every conditional is a carry chain or CSEL, and the only branch is the back edge. Opcode histograms:

- pass 1: LDR 1, LDP 4, STP 4, MUL 21, UMULH 21, ADDS 9, ADCS 25, ADC 9, SUBS 3, SBCS 5, SBC 1, CSEL 1,
  B.NE 1 (105);
- pass 2: LDR 1, LDP 12, STP 4, MUL 99, UMULH 99, ADDS 42, ADCS 116, ADC 42, ADD 1, SUBS 11, SBCS 25, SBC 5,
  CSEL 6, EXTR 5, LSR 1, B.NE 1 (465).

Counting is the convention of the public package: one LDP or STP is one instruction.

### 2.6 Evidence

`experiment.py` with `"kernels": true` (the declared initial run) does all of the following:

1. **Limb ports.** Python ports of the generated fe_mul (the six chains, as data), the reduction, fe_sqr and
   fe_sub assert every no-overflow step above: each carry-only ADC, the exact product identity, s4 ≤ C0 and
   w1 ≤ 1. When the last addition of a reduction carries, the port asserts z mod p < C0^2 + C0 and that the
   result is z mod p − C0. They also assert that fe_sub never borrows twice, and that a non-canonical fe_sub
   output has a ≥ p and b < C0. They are checked against big integers on all pairs of 44 edge values (0, 1,
   p − 1, p, p + 1, 2^256 − 1, values near p and near 2^256, every all-ones/all-zeros limb pattern) and on
   random values; every result must equal the port's value, which is z mod p up to weak form except on the
   predicted event. The reductions include 200 constructed inputs whose last addition carries. A 24-walk
   batch built from the ports is checked against affine secp256k1 addition.
2. **The shipped loops, executed.** The AArch64 interpreter executes `kernels/secp_loops.s` on production
   points for batches of 2, 3, 5, 9 and 17 walks, compares every output with affine arithmetic, and reports
   the executed-instruction difference per extra walk. It must be exactly 105 (pass 1) and 465 (pass 2).
3. **The emitters, executed.** The interpreter executes `kernels/secp_tests.s`, the same emitters wrapped as
   functions, on edge and random inputs: 730 products, 444 squares, 818 fe_sub pairs and 402 reductions, at
   least 200 of which carry out of the last addition. Every result must equal the port's value under the
   same rule.
4. **Counts and ledger.** It parses the instruction counts from the shipped files, checks the identities
   105 = 85 + 9 + 5 + 4 + 2 and 465 = 4·85 + 64 + 3·9 + 15 + 13 + 4 + 2, and recomputes the doubling bound,
   the per-batch overhead and the ledger of section 5.

The interpreter of the public package gains one standard A64 form used by fe_sqr: **ADDS with an LSL-shifted
register** (xn + (xm << k mod 2^64), with the carry of that 64-bit sum). The CSNEG form of f99114e0 is no
longer used. All other forms are unchanged.

Before submission, the generated files were also assembled with clang 23 for `aarch64-linux-gnu` and the
object code was run in the Unicorn 2.1.4 AArch64 CPU emulator, off the hosted runner and not shipped, against
a bit-exact model of the kernels. It covered 4,150 walks in random batches of 2 to 199, 4,304 products (41 of
them edge-value products whose last reduction addition carries), 2,048 squares, 11,604 fe_sub pairs (15
non-canonical outputs, all with a ≥ p and b < C0) and 4,547 reductions (2,544 constructed carries). There
were 0 mismatches, every carry case gave z mod p − C0, counts were exactly 105 and 465 per walk, and x19–x30
were restored on return.

## 3. Analytic arrival rows: 77 → 64

These rows cover each class arrival outside the two counted batch loops (section 5.1). The range test (8),
canonical-index decision (13), arrival traffic (3), fingerprint/checkpoint logic (8), length/meter/loop (9),
and share of inversion/calls (1) remain as in the accepted package. The only changed rows are:

| row | accepted `b5de673a` | this package | derivation |
| --- | ---: | ---: | --- |
| F1 truncated product | 17 | **13** | 2 LDP x, 4 UMULH, 4 MADD, 3 ADD |
| sign/key + h/DP/table address | 12 + 6 = 18 | **9 ordinary worst case** | TBNZ, 4 subtracts, AND, CBZ, 2 ADD; cold slab metered separately |
| all other rows | 42 | **42** | unchanged |
| **total** | **77** | **64** | 13 + 9 + 42 |

**Exact F1 fusion.** Let x_i be the four little-endian 64-bit limbs of x and G_i the relevant limbs of
G = floor(2^384 beta/p), held across the arrival pass. The accepted F1 is the sum modulo 2^64 of four low
products x_i G_(5-i) and four high products floor(x_i G_(4-i)/2^64), i=0..3 (`upstream-proof.md` section 1.1).
`MADD` adds a 64-bit product's low half modulo 2^64 to the running accumulator, so the following eleven
arithmetic instructions produce exactly the same F1 as four MUL, four UMULH and seven ADD:

```asm
umulh f, x0, G4
madd  f, x0, G5, f
umulh t, x1, G3
add   f, f, t
madd  f, x1, G4, f
umulh t, x2, G2
add   f, f, t
madd  f, x2, G3, f
umulh t, x3, G1
add   f, f, t
madd  f, x3, G2, f
```

The two existing LDP instructions loading x make the row 13. `MADD` and `UMULH` do not set flags. No error
bound, fallback window or canonical-index decision changes. In the full arrival register map, G1..G5 occupy
x7..x11, p0 = 2^64-C0 and all-ones stay in x12/x13, x14..x17 hold the four x limbs, and F1/scratch can occupy
x18/x19. Thus the snippet does not require saving or reloading the p constants. After the canonical-index
decision, x18 is free for the sign-biased table base. The role-named snippet is exposed as AArch64 in
`kernels/arrival_f1.s` and tested by `arrival_check.py`.

**Exact branch sign/key/table address.** Tab[h][s][j] occupies base + 512h + 256s + 64j, with j in
{0,1,2} and s = [p-y<y]. For canonical nonzero y the exact sign is [y >= (p+1)/2]. Write
H = (p+1)/2 = 2^255 - (C0-1)/2. A high top bit of y implies s=1. A low top bit with high limb
y3 < 2^63-1 implies s=0. Only y3 = 2^63-1 needs the lower-limb comparison: H has limbs
(0xffffffff7ffffe18, 2^64-1, 2^64-1, 2^63-1). The cold path compares y2 and y1 with all-ones and then
y0 with H's low limb. Thus **every** canonical y receives the exact K = min(y,p-y), including the former
uncertain interval [(p+1)/2, 2^255) of width 2^31+488.

At the start of each arrival batch, x4 is the positive table base, x12 = p0 = 2^64-C0 and x13 is all-ones.
Three instructions prepare x23 = x4+256 and x24 = H0: `ADD x23,x4,#256; ASR x24,x12,#1; ADD x24,x24,#1`.
The arithmetic right shift works because p0 has its sign bit set. This raises fixed per-batch work from
24,749 to 24,752; even four extra save/restore instructions for x23 and x24 would leave it below 2^15.
In each arrival, y occupies x14..x17, j occupies x19,
x20 is h, x21 is the outgoing table address and x22 is scratch. The full inlinable schedule in
`kernels/arrival_f1.s` is:

```asm
tbnz x17, #63, sign_negative
eor  x22, x17, x13, lsr #1
cbz  x22, sign_border
sign_positive:
and  x20, x14, #0xfffff
cbz  x15, distinguished
add  x21, x4, x20, lsl #9
add  x21, x21, x19, lsl #6
b    sign_done
sign_negative:
subs x14, x12, x14
sbcs x15, x13, x15
sbcs x16, x13, x16
sbc  x17, x13, x17
and  x20, x14, #0xfffff
cbz  x15, distinguished
add  x21, x23, x20, lsl #9
add  x21, x21, x19, lsl #6
sign_done:
ret                          // wrapper only; replaced by continuation when inlined
sign_border:
cmp  x16, x13
b.ne sign_positive
cmp  x15, x13
b.ne sign_positive
cmp  x14, x24
b.lo sign_positive
b    sign_negative
distinguished:
ret                          // wrapper only; replaced by report handler when inlined
```

The wrapper RETs are excluded from the per-arrival price. The high-bit ordinary path executes 9 instructions
and the low-bit ordinary path 8, including its branch over the negative tail. The cold slab path executes at
most 18. Every arrival is charged the 9-instruction ordinary price, including distinguished arrivals;
entering the slab is a separately metered action charged
0.032 units (32 more instructions), covering its at most 9-instruction surcharge and control. The existing
arrival-traffic store writes x21 to the pointer array on the ordinary path. The original point remains in
its walk slot, so overwriting y with p-y does not require a copy. x23 and x24 fit the accepted arrival
register budget; the maximum live state is smaller than the accepted simultaneous y, p-y and j selection.
`arrival_check.py` tests the exact F1 identity, all sign branches and values on both sides of H.

The new assembly sign routine is used only in phase 1. Phase-2 operations and collision re-walks retain
the exact unbatched canonicalization and their separate 600-unit-per-operation price. Therefore
OPS_ALL = S_ops + 2^61 bounds every use of the new sign routine, including traversal and doubling arrivals.
Under the inherited pseudo-uniform point-arrival premise, the probability of y3 = 2^63-1 is at most
3·2^192/(r-1): each of the 2^192 y values in the slab has at most three x-roots on the curve. The expected
cold charge is at most 0.032·OPS_ALL·3·2^192/(r-1) < 2^60 units. The 2^60 expected row is added to the
ledger of section 5.3. This statistical premise controls work; correctness is exact for every y.

With R = 2^20, the table still contains 2^20·512 bytes = 512 MiB; its three unused entries per row remain
padding. All checkpoint, traversal and report logic remains as in the accepted package.
- **G_1..G_5 in registers.** F1 multiplies the four x limbs by the five limbs G_1..G_5 of G = ⌊2^384·β/p⌋
  (`upstream-proof.md` section 1.1). The arrival pass keeps them in five registers for the whole pass, loaded
  once per batch (LDP, LDP, LDR: 3 instructions in the per-batch overhead of section 4), so F1 loads only the
  x limbs. Register map of the arrival pass: x0 loop counter; x1–x4 walk-slot, pointer-array, trail-record
  and table pointers; x5, x6 the processor's block remainder and operation count; x7–x11 G_1..G_5; x12 p0;
  x13 2^64 − 1; x23 the negative table base; x24 H0; x29 and x30 saved by the prologue. After reserving x23
  and x24, x14–x22 and x25–x30 remain for one walk's values, and x18 is reused after F1. The sign branch
  overwrites y rather than holding y and p-y simultaneously; the checkpoint compare holds K's three
  fingerprint words, three loaded words and the table address.
- **Length.** Only the low limb is updated per arrival: ADDS #1 and STR, then B.CS to a carry path. The
  carry path runs only when the low limb wraps. It loads, increments and stores the high limb, compares it
  with 20 and abandons the trail at 20, at most 6 instructions. The length grows by one per operation, so it
  first reaches L_max = 20·2^64 exactly at such a carry, and testing the cap there alone is exact. A trail
  wraps at most once per 2^64 of its operations, so a run has fewer than (W/0.634)/2^64 < 2^63 carries. The
  carry path is metered as its own action at 0.01 units; its expected total is below 2^57 units, inside the
  2^70 "other" random row. The low limb still gives length mod 64 (checkpoint).
- **Checkpoint.** With cycles caught by the checkpoint alone (section 5.1), the row loads K_cp's three words
  (LDP + LDR), compares them with fp(K) (CMP, 2 CCMP, B.EQ) and tests length mod 64 (TST, branch). Clearing
  the history stores the marker 2^64 − 1 in K_cp's top word; no fingerprint has it, because K ≤ (p − 1)/2 makes
  limb 3 of K below 2^63. The write K_cp ← fp(K) runs only when length mod 64 = 0. Its STP + STR are metered as
  their own action at 0.002 units when they run. Apart from a trail's first write (covered by the 2^13-unit
  start price), a trail writes at most once per 64 of its operations. Phase 1 performs fewer than
  S_ops + 2^61 operations, so section 5.3 charges ⌈(S_ops + 2^61)/64⌉ writes at 2 instructions each as a hard
  row. Phase-2 and re-walk operations are priced at 600 units each and cover their own writes.
- **Zero denominator.** See section 4.

## 4. Prices and per-batch overhead

- **Ordinary step:** 105 + 465 + 64 = **634** instructions = 0.634 units.
- **Traversal step:** 634 + 24 = **658** (the 24 instructions to track and resume the minimum-fp member are
  unchanged).
- **Doubling:** the batched doubling shares the product chain and inversion. Its arithmetic is
  5 fe_mul (425) + 2 fe_sqr (128) + dx = 2y by one weak addition (9) + 3x^2 by two weak additions with a
  second carry fold (2·14) + x3 = fe_sub2(λ^2, x, x) (15) + x − x3 (9) + y3 = fe_sub(λ·(x − x3), y)
  (9) = 623, with the kernels and the rare events of section 2.
  - **Traffic: 30** (the public package allowed 72). The loads, stores, pointer updates and loop control are
    at most the addition loops' 5 + 4 + 2 and 13 + 4 + 2. A doubling walk reads its own y for dx = 2y in the
    forward pass and acc, dx, x and y in the backward pass, with no table point. It stores the same dx, acc,
    x3 and y3, and shares R in registers.
  - **List moves: 34** (the public package counted 50). Moving the walk to and from the doubling list is
    the upstream 16 loads and 16 stores of 64-bit words, the walk's x and y out and back. They pair into
    8 LDP and 8 STP, plus 18 other instructions.
  - **Escape logic: 30**, as upstream (with checkpoint-only detection it is now only the clearing of the
    history, one STR of the marker into K_cp, well inside the 30).

  The doubling is 623 + 30 + 64 + 34 + 30 = **781**. The weak additions, the 15 and the 30 are those of
  `upstream-proof.md` section 5.3.
- **Zero-denominator test, once per batch.** Pass 1 multiplies the n canonical dx_i into acc_(n−1). dx_i ≡ 0
  only if dx_i = 0, and p is prime, so outside the rare event of section 2.2 acc_(n−1) ≡ 0 (mod p) exactly
  when some x(T_i) = x(W_i). Before the
  inversion, acc_(n−1) is canonicalised and tested: ADDS, 3 ADCS, 4 CSEL, 3 ORR, CBZ, 12 instructions per
  batch. Only when it fires does the batch take the cold path, an event of probability < 2^-114 over the whole
  run as before. Pass 1 is re-run with the per-walk test, each walk with dx_i = 0 is flagged abandoned, and its
  dx_i is replaced by 1 in the product and its slot, exactly as in the public package. The re-run, at most
  2^16·(105 + 4) < 2^23 instructions, is metered as its own action at 2^13 units and falls in the "other"
  random row.
- **Per-batch fixed work:** inversion I ≤ 24,322 (unchanged `secp_fe.s`, `upstream-proof.md` section 5.1–5.2),
  prologue, walk 0 and epilogue of the two passes (138 − 105 + 777 − 465 = 345), 64 for the call and
  return, 12 for the zero test, 3 for the constants p0 and 2^64 − 1, 3 for loading G_1..G_5 and 3 for
  x23/x24's negative table base and H0: 24,752. Allowing four further instructions to save and restore
  x23/x24 gives 24,756 < 2^15. Batches have at least 2^15 walks, so the share row stays 1.

Every other price (reports 40.4, probes 0.05, starts 2^13, fallbacks 0.5, phase-2 and re-walk operations 600,
refills 0.03, words, attempts, store initialisation) is unchanged; the length carry (0.01), cold slab
(0.032) and checkpoint write (0.002) are their own actions. The table now has 2^20 entries (section 5.1).

## 5. The walk at R = 2^20, H1 and the exact budget

### 5.1 The walk change

The walk is that of `upstream-proof.md` section 2 with two changes: the table has R = 2^20 rows instead of
2048, and cycles are detected by the checkpoint alone. Everything else is unchanged: the class key |y|, the
canonical index, the twisted table Tab[h][t] = [u_t^{-1}]M_h with h = K mod R, the distinguished classes
(limb 1 of K zero, θ = 2^-64), M = 2^20 walks, L_max = 20·2^64 and the checkpoint period 64. At each class
arrival, in order:

```
if K distinguished: report (K, a, b); end trail
if length >= L_max: abandon trail
if fp(K) == K_cp: traverse the cycle once more (<= 64 steps, else abandon), resume at the member of its
     minimum-fp class remembered during the traversal, ESC; clear history; continue
if length mod 64 == 0: K_cp <- fp(K)
P <- P + Tab[h][t]
```

"Clear history" stores the marker of section 3 in K_cp. ESC is the doubling escape P ← [2]P, a class map.

- **Merging lemma.** Let trails A and B arrive at the same class C, with any histories. Until one of them
  escapes, both apply F and visit the same classes. A trail escapes only after K = K_cp. K_cp is set at an
  arrival, and the arrivals up to the next refresh are F-steps. So a repeat of K_cp is a cycle Z of F of length
  ≤ 64, and Z contains no distinguished class. Every escape from Z leaves from its minimum-fp class and goes to
  E(Z) = class(2c(min Z)), which depends only on Z. If A escapes from Z, B follows the same F path and enters
  Z. B sets K_cp inside Z within 64 arrivals, returns to it after |Z| ≤ 64 more, and escapes to the same E(Z)
  after a traversal of |Z| and one doubling. So A and B are again at a common class after at most
  64 + 64 + 64 + 1 = 193 extra operations of one of them. By induction they reach the same distinguished
  class, unless one of them first hits L_max or an exceptional addition (failure events). History is cleared
  at every doubling and starts have none, so K = K_cp always witnesses a real cycle of F.
- **Cycle rates.**
  - A 2-cycle needs the next class to use the same partition index with the inverse twist: rate 1/(6R) =
    2^-22.585 per step.
  - Other cycles of length 3 to 64 need every partition index used at least twice: rate at most
    Σ_L Σ_b S2(L, b)·R^-(L−b) = 2^-37.99999 at R = 2^20, the sum of `upstream-proof.md` section 4. That sum is
    2^-19.9954 at R = 2048, and `certificate.py` recomputes it exactly at both R.
  - Cycles of length 65..200 are rarer still (below 2^-206 per step already at R = 2048).
  - A cycle in which some partition index is used only once closes by chance: a fresh step lands on one of
    the trail's own t earlier classes, with probability at most t/N under H1's pseudo-random key fields. Over
    a trail that is at most L_max^2/(2N) = 2^-117.8 (the bound of H1's non-fruitless-return clause), under
    2^-54 in a whole run; their doublings and traversals cost under 2^-47 units, inside the 2^70 "other" row
    of section 5.3. On the toy group such cycles occur at about (trail age)/N per step and dominate the
    census's doubling counts at large R (section 5.2).
  - So the expected number of doublings is below (1/(6R) + 2^-37.99999)·(S_ops + 2^60) + 2^-54
    < 2^-22.5849·(S_ops + 2^60). Every 2-cycle is traversed in 2 steps and other short cycles in at most 64,
    so the expected number of traversal steps is below (2/(6R) + 64·2^-37.99999)·(S_ops + 2^60) + 64·2^-54
    < 2^-21.5839·(S_ops + 2^60). Only linearity of expectation over the pseudo-random partition and twist of
    each new class is used.
- **Detection delay.** A cycle is caught within 63 + |Z| ordinary steps of entering it. That is ordinary work:
  it is counted in S_ops, and its arrivals are counted in T_c. At R = 2^20 it is below 65·2^-22.585 + 128·2^-38,
  under 2^-16.5 of all operations.
- **Table.** 2^20 rows of 512 bytes (section 3), 512 MiB = 2^29 bytes. Even with one copy on each of the 2^16
  nodes (2^45 bytes in all), each node stays below 2^56 bytes and peak memory below 2^72 bytes
  (`upstream-proof.md` section 5.3, "Memory": the store is 2^71.64 bytes, 2^55.64 per node). Building it
  takes 2^20 draws of [c]P + [d]Q at ≤ 2^13 units each plus twists: below 2^33.1 units, charged in the hard
  extras (< 2^34) and in preprocessing, which stays below its 2^59 cap.
- **Instruction counts.** R enters the step only through the 20-bit mask of the AND that forms h and through
  the table base. The partition field becomes bits 0..19 of K, still disjoint from the distinguished bits
  64..127, the routing bits 128..143 and the bucket bits 144..193.
- **Precedent.** The accepted BLS12-381 G1 package 67154fda uses this walk at R = 2^20 with checkpoint-only
  detection. Its section on cycles makes the same rate and delay arguments.

### 5.2 H1 at R = 2^20

H1 keeps its form: P(T_c ≤ S_ops) ≥ 1 − exp(−(S_ops/κ)^2/(2N')) with κ = 1.01 and N' = N·R/(R − 1), now at
R = 2^20. T_c counts every class arrival, including the repeated arrivals inside fruitless cycles and during
the detection delay. Its other parts are as in `upstream-proof.md` section 4: pseudo-random key fields, the
non-fruitless return bound, and a uniform twist index independent of the partition index. κ = 1.01 was
calibrated by the public q29 census at R = 2048 (+0.70 % ± 0.12 %, 200,000 trials, eight tables). f99114e0
added a census of the walk as specified here (`census_cp.py`, `census-cp-q29.json`, carried unchanged; the
kernels do not enter it). It is an independent implementation, run on q29 (N = 2^24.83) with dp_bits 5 and a
fresh table for every 4,000 trials:

| R | mean T_c/√N (model) | slowdown | s.e.: trials / tables | P[T_c ≤ S0] | index-repeating cycles per op (model) | coincidental cycles per op (model) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2048 | 1.26336 (1.25362) | +0.78 % | 0.21 % / 0.23 % | 0.3896 | 7.92·10^-5 (8.23·10^-5) | 1.09·10^-6 (0.93·10^-6) |
| 2^16 | 1.25758 (1.25332) | +0.34 % | 0.21 % / 0.31 % | 0.3900 | 2.47·10^-6 (2.54·10^-6) | 1.33·10^-6 (0.93·10^-6) |
| 2^20 | 1.26017 (1.25331) | +0.55 % | 0.21 % / 0.19 % | 0.3896 | 1.80·10^-7 (1.59·10^-7) | 0.54·10^-6 (0.93·10^-6) |

Each row is 64,000 trials on 16 tables, about 4.27·10^8 operations.

- **Slowdown.** At R = 2^20 the slowdown is +0.55 % ± 0.21 %, 2.2 standard errors below κ − 1 = 1 %; at
  R = 2^16 it is +0.34 % ± 0.21 %, and the two pool to +0.44 % ± 0.15 %. The table-to-table spread is
  comparable to the per-trial error. P[T_c ≤ S0] is at or above H1's value at that budget,
  1 − 0.605^(1/1.01^2) = 0.3890 (binomial s.e. 0.0019). κ = 1.01 is kept.
- **R = 2048.** The checkpoint-only walk runs each 2-cycle until the next checkpoint catches it, about 37
  arrivals, all counted in T_c: about 0.3 % of the arrivals at R = 2048, under 2^-16.5 at R = 2^20 (section
  5.1). So the R = 2048 row has the largest slowdown, and the hosted toy, which keeps R = 2048 because it
  draws a fresh table per trial, is not the H1 evidence for R = 2^20.
- **Charged cycles.** Each detected cycle is classified by the partition indices of its steps. The
  index-repeating cycles, the ones the ledger charges, number 33,861, 1,051 and 77 against the model's
  1/(6R) + Σ = 35,221, 1,083 and 67.8. The model ignores that a 2-cycle through a distinguished class ends
  the trail instead (1 in 32 here); the R = 2^20 count is 1.1 Poisson standard errors above it.
- **Toy self-meetings.** The coincidental cycles (468, 568 and 232) are the self-meetings of
  `upstream-proof.md` section 6: a trail of age ℓ meets its own past at about ℓ/N per step. Their model,
  Σ min(length + 1, 64)/N, gives 0.93·10^-6 per operation; pooled over all 48 tables they occur at
  0.99·10^-6. Their per-table counts are heavy-tailed, because every trial of a chunk walks the same table
  and many trails fall into the same few short cycles (table-spread s.e. 0.44, 0.34 and 0.12·10^-6). They
  make the raw doubling rate at R = 2^20, 7.2·10^-7 per operation, 4.6 times 1/(6R); in production they are
  bounded by the L_max^2/(2N) clause (section 5.1).
- **Trap test.** The long-trail test of `upstream-proof.md` section 6 (q29, no distinguished points, 150
  trails of 2,048 operations, seed 7), rerun with this walk through `experiment.py`'s `long_trails` mode,
  finds non-fruitless returns in 0/150 (R = 4) and 4/150 (R = 8) trails with the doubling escape, against
  48/150 and 18/150 with the additive control. Ordinary self-collisions predict about 10/150.

### 5.3 The exact budget

H1 and κ = 1.01 remain the disclosed heuristic, supported only at toy scale. The exact cold sign branch
uses the inherited pseudo-uniform point-arrival premise only to bound how often its extra work is needed;
no production-size experiment validates that extrapolation. With the random charges this small, the Markov
headroom is h = 0.000165 and the floor p0 = 0.3901753, which keeps the success floor at
0.3900101 > 0.39001 > 0.39 with W below 2^126.0571.

```text
N'     = ((r-1)/6) * 2^20/(2^20 - 1)
S0     = sqrt(2*N'*ln(1/(1-0.3901753)))      = 2^126.6996628
S_ops  = 1.01*S0                             = 2^126.7140181
phase1 = 0.634*(S_int + 2^60)                = 2^126.056573
hard extras                                  = 2^111.806818
   checkpoint writes 0.002*ceil((S_int + 2^61)/64)        2^111.748234
   upstream rows (table < 2^34, refills at the new cap)    2^107.155501
expected random extras                       = 2^101.7709
   doublings  (0.781 - 0.634)*(1/(6R) + 2^-37.99999)*(S_ops + 2^60)     2^101.36
   traversals (0.658 - 0.634)*(2/(6R) + 64*2^-37.99999)*(S_ops + 2^60)  2^99.75
   starts 2^13*(S_ops/2^64 + 2^20)                                     2^75.71
   cold sign slab <= 0.032*(S_ops + 2^61)*3*2^192/(r-1)                 < 2^60
   words, attempts, probes, small batches, fallbacks, zero-test re-runs, length carries   2^70
allowance A = ceil(extras/0.000165)          = 2^114.3361
W_ledger = phase1 + hard + A                 = 2^126.057074
```

`certificate.py` uses the exact rates; `experiment.py` rounds them up to 2^-22.5849 and 2^-21.5839. The
conservative ledger with the additional exact-cold row gives W_ledger = 2^126.057074.

In exact milli-units (`certificate.py`):

```text
S_int             = 139546939379019289183162248360078303600
phase 1           = 88472759566298229342855817694210385465184
checkpoint writes = 4360841855594352787045877855290374924
hard (incl. it)   = 4541567652313393707339936112654708692
cold exact work   = 726226055224491371451
extras (incl. it) = 4326030265666273031361109287347898
A                 = 26218365246462260796127935074835745455
W_ledger          = 88503519499196955452302652659295287969801
```

W_ledger = 2^126.057074 < 2^126.0571. The next lower four-decimal cap, 126.0570, is below W_ledger and is not
claimed. Against the cap's headroom (cap − phase 1 − hard = 2^114.420257 units), the Markov ratio is
0.000155654 < 0.000165, so the meter halts early with probability below h. The 2·10^-7 covers every other
failure event: the rows of `upstream-proof.md` section 4 (trail cap < 10^-7, preprocessing cap < 2^-30 and
smaller ones), the three inherited kernel rows of section 2 (dropped carry, small coordinate, fe_sub2 final
borrow). Together they remain below 1.01·10^-7. The new sign path has no correctness failure row. So

```text
success >= 0.3901753 - 0.000165 - 2e-7 = 0.3900101 > 0.39001 > 0.39.
```

`certificate.py` checks everything in exact integer and rational arithmetic: the inherited kernel identities
(85, 64, 105, 465), the 64 arrival rows, the prices 634, 781 and 658, the cycle sums, every ledger row including
the checkpoint writes, table and exact-cold work, the inherited kernel failure rows and their sum with the
upstream rows, and W^10000 < 1000^10000·2^1260571 and W^10000 > 1000^10000·2^1260570. It
prints `CERTIFICATE: PASS`. The counter widths, preprocessing cap and memory are re-checked there.

## 6. Provenance, files and limitations

The accepted blocksek submission `b5de673a` supplies the six-class walk, table layout, H1, census, field
kernels, counted batch loops, meter and ledger structure used here. Its `upstream-proof.md` also identifies
earlier public contributions in that line, including bradcush `736c001a` for the preceding 650-instruction
walk. This package declares the accepted submission as a material dependency; the full inherited proof and
kernel evidence are reproduced so that the new calculation can be reviewed in context. No earlier score or
acceptance verdict is a correctness premise.

New here are the exact four-MADD F1 fusion, the branch-based sign/key/table-address schedule, its exact
cold comparison and metered work row, and the revised 634-instruction ledger. The coefficient arithmetic, rare-event
field reductions, toy census and collision heuristic are inherited unchanged. We inspected omega0.xyz and
the local simplification repository while choosing experiments, but no Droplet rule, Simmy implementation or
generated circuit appears in the attack; those sources do not justify its score.

- `proof.md`: this argument. `upstream-proof.md`: the construction (abridged; its kernel, row, price, walk and
  ledger numbers are superseded here).
- `experiment.py`: inherited production-input checks, the toy pipeline and batch-kernel checks.
  `arrival_check.py`: exact F1 identity and boundary-sign checks for the new arrival snippets.
  `certificate.py`: the revised exact ledger and success-floor certificate.
- `census_cp.py`, `census-cp-q29.json`: the census of section 5.2. The public census of the two-cycle walk at
  R = 2048 (`census.py`, `census-q29.json`) is in 02feb284's package.
- `kernels/arrival_f1.s`: the new inlinable arrival snippets. `kernels/gen_loops.py` (inherited generator),
  `kernels/secp_loops.s` (counted loops), `kernels/secp_tests.s`
  (emitter wrappers), `kernels/secp_fe.s` and `kernels/secp_walk.c` (inversion kernels and their C source,
  unchanged), `kernels/strip_asm.py`, `kernels/build.sh`.

The limitations are the upstream ones plus the new cold-work frequency extrapolation. H1 is a random-mapping
heuristic supported at toy scale. The step price is the executed count of the shipped batch loops plus an
explicitly listed analytic arrival schedule; no production-size run or full arrival-loop instruction trace
is claimed. The rare field-kernel rows and the cold-work estimate rely on pseudo-random point or field values.
The attack is impractical and does not imply a deployed secp256k1 break.
