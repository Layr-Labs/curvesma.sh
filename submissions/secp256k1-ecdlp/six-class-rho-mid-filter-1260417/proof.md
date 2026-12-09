# Six-class secp256k1 rho with K2-first checkpoint filtering (126.0417)

## Claim, parents and scope

For a fresh uniform secp256k1 target `Q=[x]P`, the cold classical six-class negation-and-GLV parallel rho attack of `upstream-proof.md`, `parent-proof.md` and `decision-parent-proof.md`, with the exact K2-first checkpoint routine and full work ledger below, recovers `x` with probability greater than 0.3900101 under the disclosed H1 and H2 statistical premises. A global meter stops every run at total work below **`2^126.0417` target-group-operation equivalents**, one equivalent being 1,000 fixed scalar AArch64 instructions. The score is the rational `1260417/10000`. Peak memory stays below `2^72` bytes; preprocessing is capped at `2^59` equivalents, charged and included; nonuniform advice is zero.

This derives directly from our `381eeb9e-e774-458e-af5e-8003a56350da` decision-only submission, claimed at 126.0480 and awaiting review when this document was prepared. That submission derives from our `52e34e20-bdf3-41c1-b568-c255d0afb910` F1/sign package and the human-accepted blocksek `b5de673a` six-class construction. The three carried proof files and two carried certificates reproduce those arguments. This document supersedes only the checkpoint comparison row, its private slot order, prices, cold-work expectation and final ledger. The old scores and review judgments are not correctness premises.

The new comparison and record permutation are exact for every key. H2 is an additional *work-frequency* heuristic. It is not needed for equality, cycle detection or the GLV orbit decision. This is an analytical heuristic cost bound, not an actual 256-bit discrete-log computation.

## 1. K2-first equality without changing the fingerprint

The inherited logical checkpoint fingerprint is `(K0,K2,K3)`, three 64-bit limbs of the canonical class key `K`. The `K0` low 20 bits supply the walk partition `h=K mod R`, `R=2^20`; short 2-cycles therefore create structurally correlated `K0` comparisons. This package stores the same logical fingerprint in the *private checkpoint slot* as `(K2,K0,K3)` and compares K2 first. The top word remains K3, so writing the all-ones cleared-history marker to the top word still makes equality impossible because canonical `K3<2^63`. Reports and the class key itself retain their inherited order. The physical permutation affects only that private 24-byte checkpoint slot.

The inlinable AArch64 `kernels/checkpoint_mid_first.s` uses `x16=K2`, `x14=K0`, `x17=K3`, `x25=low(length)`, `x26=checkpoint-slot pointer`. On a K2 mismatch it executes `LDR; CMP; B.NE; TST; B.NE`, **five** instructions, against the parent comparison row's eight. On a K2 match with a different logical fingerprint it executes nine; on a full match it executes seven before the unchanged cycle handler. `LDP` fetches K0 and K3 on the cold path; the full equality check uses `CMP; CCMP; B.EQ`, so neither the marker nor a collision of K2 alone can produce a false cycle. The optional checkpoint refresh writes `STP x16,x14; STR x17`, still exactly two instructions at length multiples of 64, in the unchanged separate hard-work row. Wrapper `RET`s are replaced by the continuation in an arrival loop and excluded from these counts.

The decision-only parent already preloads `x27=40` once per batch. This routine does not touch x27. `x18,x19,x22` are scratch after the F1, decision, sign and table-address stages. It preserves the four current K limbs and `x21` table address. No new per-arrival register spill or load is needed. The fixed batch overhead remains the parent's conservative 24,755 instructions, below the charged `2^15`. Phase-2 and re-walk operations retain their separately priced 600-unit implementation.

`check_checkpoint_mid.py` interprets both the listed fast and complete-comparison snippets on 34,408 marker, equality, write-boundary and randomized cases. It reconstructs the logical `(K0,K2,K3)` from each physical slot, finds identical cycle/write results and confirms the 5/9/7 branch counts. The listing assembled for scalar AArch64. The equality and slot-permutation arguments above apply to every 64-bit key; the finite test checks the instruction implementation.

## 2. H2: a conservative adaptive K2 match allowance

Let `O = S_int + 2^61` bound phase-1 arrivals including its meter remainder. H2 is the additional ensemble expected-count premise

```text
E[ number of unequal-class phase-1 arrivals with current K2 = checkpoint K2 ] <= O / R,
R = 2^20.
```

For a fresh pseudo-random class, a full 64-bit K2 match would have chance about `2^-64`; H2 allows `2^44` times that rate. K2 occupies bits disjoint from the partition field, so the two-cycle equality of low 20 bits does not force a K2 match. Still, the walk adaptively revisits classes, and the inherited H1 wording does not prove this pairwise expected-count bound. H2 is explicit and applies over fresh target and algorithm coins, **not** as a pointwise conditional probability after arbitrary observed history. If production K2 comparisons concentrate beyond H2, the 126.0417 work claim is unsupported, while the parent 126.0480 decision-only attack remains unaffected.

The parent construction bounds the expected short-cycle detection rate by `c = 1/(6R) + other_cycles(R)`, with `other_cycles(R)<2^-37.999`. Charging two K2 matches per detection covers a detected equality and an optional traversal comparison. On the separately bounded non-fruitless-return whole-run event, probability below `2^-54` in the inherited model, every phase-1 arrival is pessimistically charged as cold. Thus the expected cold count is at most `O*(1/R + 2c + 2^-54)`. Each such visit receives **32 additional scalar instructions**, covering the at-most-four-instruction difference from the five-instruction hot price plus local meter/control. The exact certificate gives this cold row `2^102.163279558` equivalents.

The bundled `census_h2.py` and raw q29 results probe this work-frequency premise at small scale. At `R=2^16`, 16,000 toy trials over four independent tables produced 103,222,889 unequal checkpoint comparisons. An upper seven-bit key slice disjoint from both partition and distinguished-point bits matched 805,898 times versus 806,429 under the independent comparison model (ratio 0.99934, Poisson standard error about 0.00111). The *partition* bits matched 1,821 times versus 1,575 (ratio 1.156); same-trail revisits supplied much of the excess. At `R=2^20`, 16,000 q29 trials produced 102,880,414 unequal comparisons; a separately selected upper eight-bit slice matched 414,818 times versus a distinguished-point-conditioned expectation of 414,840 (ratio 0.99995, Poisson standard error about 0.00155), whereas partition matches were 114 versus 98. These toy bits are proxies, not secp256k1's 64-bit K2. Their agreement supports using a disjoint field and reveals why K0-first filtering was a weaker premise; it does not certify H2 on the production curve.

## 3. Prices, ledger and success

The inherited counted batch loops still cost 105 and 465 instructions per added point. Their unchanged executed-code checks and the exact nine-instruction orbit decision are in `decision-parent-proof.md`. The analytic arrival rows now sum to **57**: F1 13, range 8, orbit decision 9, sign/K/table address 9, traffic 3, K2-first checkpoint **5**, zero-denominator share 0, length/meter/loop 9, inversion/call share 1. Ordinary step is `105+465+57 = 627` instructions; traversal is `627+24 = 651`; doubling is `653+57+34+30 = 774`. The inherited sign-boundary cold row, optional checkpoint writes, table, report store and all other costs remain charged. The new checkpoint cold row is additional.

`certificate.py` runs the full decision-parent exact certificate and recalculates the derivative in integer and rational arithmetic. It conservatively keeps that parent's hard meter-refill row, computed at the larger 126.0480 cap. Its exact output is:

```text
phase 1               2^126.040555437 equivalents
hard                  2^111.806817502 equivalents
K2 checkpoint cold    2^102.163279558 equivalents
all expected extras   2^102.980382840 equivalents
Markov allowance      2^115.545629195 equivalents
total                 2^126.041629661 equivalents
```

The exact total is `87561104329548198108604587783665317312298` milli-units, below `1000*2^126.0417`; `126.0416` is below it. The Markov ratio at this cap is `0.0001541463 < 0.000165`. With H1's `p0=0.3901753` and the inherited `2e-7` other-failure reserve, the full-production success floor stays `0.3901753 - 0.000165 - 0.0000002 = 0.3900101 > 0.39`. Preprocessing, advice, memory, phase 2, re-walks, verification, storage, unsuccessful trials and meter actions are included through the carried parent ledger.

## 4. Verification and limits

The single declared initial experiment retains the parent production-input checks, toy pipeline, counted batch-loop interpreter, edge-value field-kernel checks, and recomputed score. The new K2-first checker and toy H2 census were run separately in bounded, read-only, no-network Docker; they are evidence at their actual scales. No complete compiled 256-bit arrival-loop trace or full-production attack is claimed. A reviewer should inspect the H2 extrapolation and the inherited H1 walk model independently of the exact assembly equivalence. The result remains far above the separate provisional 122.6175 AI-valid claim and does not imply a deployed secp256k1 break.
