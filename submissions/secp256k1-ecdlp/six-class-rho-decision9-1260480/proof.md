# Six-class secp256k1 rho with an exact nine-instruction orbit decision (126.0480)

## Claim

For a fresh uniform secp256k1 target `Q=[x]P`, the cold classical six-class negation-and-GLV parallel rho attack of `upstream-proof.md` and `parent-proof.md`, with the exact canonical-index decision below, recovers `x` with probability greater than 0.3900101 under the inherited H1 walk heuristic. A global meter stops every run at total work below **`2^126.0480` target-group-operation equivalents**, where one equivalent is 1,000 fixed scalar AArch64 instructions. The score is the rational `1260480/10000`. Peak memory is below `2^72` bytes; preprocessing is capped at `2^59` equivalents, charged and included; nonuniform advice is zero.

This derives from our earlier `52e34e20-bdf3-41c1-b568-c255d0afb910` package (automated-valid at claimed 126.0571, human review pending), itself derived from the human-accepted blocksek `b5de673a` construction. `parent-proof.md` and `parent-certificate.py` reproduce the earlier package's full argument; `upstream-proof.md` reproduces the accepted construction. This document supersedes only the 13-instruction canonical-index decision row, its step/doubling/traversal prices, the resulting ledger and fixed batch overhead. The old acceptance judgments are not correctness premises.

The new decision is exact, with no extra statistical assumption or expected-branch discount. The inherited H1 birthday/partition heuristic, pseudo-uniform rare field and sign-boundary events, toy-scale evidence and production extrapolation remain as disclosed in the parent documents. This is an analytical heuristic cost bound, not a practical secp256k1 solve.

## The nine-instruction decision

The inherited F1/range stage computes 64-bit approximants `F0,F1,F2` to the three GLV orbit representatives. If F1 is near an endpoint or `F0+F1` is near its wrap, it takes the separately metered exact fallback. Otherwise, when the smallest approximant is more than 40 below the second-smallest, its index is the exact argmin; any gap of at most 40 takes the same fallback (`upstream-proof.md` section 1.1). The eight-instruction range row and every fallback condition remain unchanged.

The inlinable AArch64 listing `kernels/decision9.s` takes `x17=F0`, `x18=F1`, `x20=F2`, and a batch-preloaded `x27=40`; it returns `j` in `x19` and uses `x21,x22` as scratch. It first subtracts `F1-F0`. On the `F0<=F1` side, it subtracts `F2-F0`; on the `F1<F0` side, it subtracts `F2-F1`. The `SUBS` flags identify the minimum without losing the two gap values. For an `F0` or `F1` minimum, `CMP gap1,#40; CCMP gap2,x27,#0,HI; B.LS fallback` enters fallback if either gap is at most 40. If the first gap is too small, the skipped `CCMP` installs NZCV zero, so `B.LS` is true. For an `F2` minimum, the smaller of `F0,F1` is the second-smallest and one gap test suffices. Equal values follow the `F0` or `F1` side and fall back because the gap is zero.

Four path families have dynamic worst count **9** each, including the fallback branch and excluding the `RET` wrappers replaced by the ordinary continuation or exact fallback. The parent row costs 13, so every phase-1 class arrival saves four instructions. `decision_check.py` interprets the shipped assembly on 258,864 randomized and edge triples, including equal values and gap-40 boundaries; it finds exact argmin-or-fallback equivalence and worst path nine. The listing assembled for scalar AArch64. The mathematical case split above covers all 64-bit triples; finite tests check the implementation of that split.

`x27` is free in the inherited arrival register map after the F1 and range stages. The parent checkpoint still uses `x25` for low trail length and `x26` for its slot pointer; no register remapping or checkpoint layout change is needed. The counted pass-1 and pass-2 prologues preserve x27. One `MOV x27,#40` per batch and a conservative save/restore pair add at most three fixed instructions: 24,752 becomes 24,755, still below the already charged `2^15` per-batch allowance. The sign, table address and checkpoint routines do not read or overwrite x27.

## Recomputed price and work

The counted batch loops still cost 105 and 465 instructions per operation. The analytic arrival rows become:

| row | instructions |
| --- | ---: |
| F1 truncated product | 13 |
| range, S, wrap test, F2 | 8 |
| exact canonical-index decision | **9** |
| sign, K and table address; separate cold sign slab | 9 |
| arrival traffic | 3 |
| unchanged checkpoint comparison | 8 |
| zero-denominator test, once per batch | 0 |
| low length limb, meter and loop | 9 |
| inversion and call share | 1 |
| **arrival total** | **60** |

The ordinary step is `105+465+60 = 630` instructions, traversal `630+24 = 654`, and doubling `653+60+34+30 = 777`; the parent proof derives all unchanged doubling terms. Hard work, starts, cold sign-boundary work and the general-random reserve are inherited. Since the doubling-step difference is still 147 and the traversal-step difference still 24, their expected extra-work rows are unchanged. The fixed batch overhead remains below its cap, so no additional score row is needed. `certificate.py` recomputes the exact ledger at the reduced price, and `experiment.py` cross-checks the new rows, loop counts, batch overhead and prices.

The work envelope remains `S_int=139546939379019289183162248360078303600` operations with `R=2^20`, `kappa=1.01`, `p0=0.3901753`, and Markov headroom `h=0.000165`. The recomputed total is about `2^126.047946517` equivalents, below the exact four-decimal cap `126.0480`; the exact certificate supplies the integer comparison. The cap minus phase 1 and hard work leaves a Markov early-halt probability below `0.000165`, and the inherited `2e-7` other-failure reserve yields success at least `0.3901753 - 0.000165 - 0.0000002 = 0.3900101 > 0.39`. Every preprocessing, report, storage, lookup, meter, random attempt, phase-2 and re-walk charge remains included through the parent ledger.

## Verification and limits

The declared one initial experiment retains the parent production-input checks, toy pipeline, counted batch-loop interpreter, edge-value field-kernel checks, and recomputed ledger. The new decision listing/checker was also run in a bounded read-only, no-network Docker container. These finite checks establish local arithmetic and instruction paths at their tested scope; they do not prove the full-production H1 collision model. The step price still combines executed batch loops with an analytic arrival schedule, as in the accepted line; no complete compiled 256-bit arrival-loop trace is claimed. The result remains above the separate provisional 122.6175 submission and does not imply a deployed secp256k1 break.
