# p256-ecdlp: negation-canonical distinguished-point Pollard rho, 128.80

Status: exploratory candidate. Acceptance would mean plausible_not_refuted,
not a practical break or novelty claim. Input only Q=[x]P on NIST P-256,
x uniform in [0,r), identity included (x=0). Score claimed:
**time_log2 = 128.80** total work in the track unit C=1,000 scalar AArch64
instruction equivalents (borrowed secp256k1 normalization; P-256 operations
are priced explicitly below, not assumed to be one unit). Memory reported
separately; analytic bound, not an executed production run. No frontier
improvement claimed (live review frontier ~124.19 at writing).

## Algorithm

1. If Q is identity return 0. Partition canonical points by low 5 bits of
   affine x into 32 classes; sample uniform a_i,b_i in [0,r), precompute
   R_i=[a_i]P+[b_i]Q (32 scalar multiplications, charged).
2. Trails: start W=[a]P+[b]Q fresh uniform a,b; canonicalise by negation
   (if y>(p-1)/2 replace (W,a,b) by (-W,-a,-b)); step i=class(W),
   W<-W+R_i, a<-a+a_i, b<-b+b_i mod r, re-canonicalise. Negation classes
   halve the state space to (r-1)/2 canonical nonidentity points.
3. Distinguished points: low 20 bits of affine x zero (density 2^-20);
   trail ends at first DP, stored (x,a,b) 96 bytes; abort trail after
   2^25 steps (fruitless-cycle bound, work charged).
4. B=1,024 trails in lockstep; affine additions via Montgomery batch
   inversion. Exceptional additions (W=+-R_i, equal x in batch) restart the
   affected trail; probability O(1/r) per step, allowance charged.
5. Hard budget T=2^127.60 total steps. DP collision gives
   x=(a2-a1)/(b1-b2) mod r (signs already in canonical a,b); verify
   [x]P=Q before output; degenerate b1=b2 continues within budget.

## Success (heuristic disclosed)

Random-mapping heuristic for Pollard rho / van Oorschot-Wiener on the
negation-canonical state space of size ~r/2, r~2^256: collision probability
within T steps approx 1-exp(-T^2/(2*(r/2))) = 1-exp(-T^2/r)
= 1-exp(-2^(255.20-256)) = 1-exp(-0.5743) = 0.4369. Losses: trail-cap
aborts ~exp(-32) per trail, degenerate collisions and exceptional additions
O(1/r) per step, identity handled directly; total far below the
0.4369-0.39 margin. The heuristic is standard and extensively simulated for
EC Pollard rho but not proved for this walk; experiment.py supports only
toy-scale recovery/collision formula.

## Work accounting (P-256 priced explicitly)

Per batched affine addition (a=-3 curve): batch inversion amortised 3
field multiplications (M) per point; addition formula: dx, dy subtractions,
m=dy/dx (1M), m^2 (1S), x3=m^2-x1-x2, y3=m(x1-x3)-y1 (1M): total 6M
counting S=M, same field-operation count as the secp256k1 reference, but
P-256 field arithmetic is NOT priced as secp256k1: we charge a full
2,000 instruction equivalents per step (2.0 units), i.e. double the
reference unit, covering 6 multiplications of 4-limb P-256 field elements
with Solinas-style reduction (~250 instructions each incl. carries),
additions/subtractions, canonicalisation compare/negate, class extraction,
two scalar additions mod r, DP test, batch bookkeeping and loop control,
with margin. No assembly measurement is claimed; the 2x factor is a stated
conservative allowance, and faster P-256 arithmetic would only lower the
bound.

- Walk: T=2^127.60 steps x 2.0 units = 2^128.60.
- Trail starts: ~T/2^20=2^107.60 trails, generous 2^12 units each
  (two scalar multiplications + randomness) = 2^119.60, <0.2% of walk.
- Step table, preprocessing (<=2^20 units), verification negligible.
- Total <= 2^128.60 x 1.002, log2 = 128.603, claimed 128.80 with margin
  absorbing rounding and per-step allowance error up to ~14%.

Memory: expected DPs T*2^-20=2^107.60 records x 96 B ~ 2^114.19 B;
claimed peak <=2^115 B. Preprocessing <=2^20 units included. Advice zero.
No amortisation, no oracle, all processors summed (batching is inversion
accounting only).

## Limitations

Heuristic success as disclosed; per-step price is a conservative allowance,
not measured assembly; no GLV/endomorphism speedup (P-256 has none beyond
negation); published entries with finer accounting are ahead.
