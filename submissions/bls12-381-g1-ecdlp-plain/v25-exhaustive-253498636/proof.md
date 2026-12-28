# Clean-room V25 exhaustive-search upper bound for BLS12-381 G1 plain ECDLP

Track: `bls12-381-g1-ecdlp-plain` (`C_ref=2000`, `n=0`). Claim: `time_log2 = 253.498636` (`253498636/1000000`), exact 100-digit outward upper bound `253.4986354421347127515093773996217688971086847623895839353098869991194640278074321818410994859408281423`. This is a simple, unconditionally correct classical upper bound, not a competitive/top-beat/security/Lean claim.

## Algorithm (complete and concrete)

Input: canonical G1 point `T` on the BLS12-381 prime-order subgroup of order `r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001`; target is `T=[s]P0` with uniform `s in 0..r-1`, where `P0` is the standard BLS12-381 G1 generator prescribed by the target profile.

Let `K = ceil(39*r/100) = 20449991318299214286984618798192526676699315475205778750815426892976046661961`.

1. Initialize `Q = O` (identity) and `k = 0`.
2. Loop while `k < K`: if `Q == T`, return `k` (after checking `0<=k<r` and `[k]P0==T`); else set `Q = Q + P0` and `k = k+1`.
3. If loop ends without match, return failure (no scalar).

This handles the identity target exactly (`T=O` matches at k=0, returning 0). It returns only a scalar verified by `[k]P0=T`; a wrong scalar is never returned. It is deterministic apart from the uniform challenge `T`.

## Work, success probability, memory, preprocessing

- For every `s in [0,K-1]`, the loop finds `k=s` after exactly `s` additions (checking equality each iteration); for `s in [K,r-1]`, it performs `K-1` additions and returns failure. As an upper bound for every challenge, charge `K` G1 additions total (also covering the final check/loop and any failure path), i.e. `H=K` target-group reference operations and `R=0` other instruction equivalents. Under `COST_MODEL.md`, one G1 addition is the reference operation (cost 1) with `C=2000`; therefore total work is `W=H+R/C=K`, and `log2(W)=log2(K)=253.4986354421...`, rounded upward to `253.498636` (`253498636/1000000`), with exact 100-digit outward UB `253.4986354421347127515093773996217688971086847623895839353098869991194640278074321818410994859408281423`.
- Uniform challenge success probability: the favorable scalars are `0,...,K-1`, so `Pr[success] = K/r >= 39/100 = 0.39` (verified exactly by `100*K >= 39*r`). No randomized algorithm coins are used, so success probability is unchanged over fresh algorithm coins. Required threshold `>=0.39` is met. No acceptance gate or amplification is needed.
- Memory: O(1) group elements (two G1 points/accumulator plus scalar counter; at most ~256 bytes of group/control state, or <1 KiB including code). No advice, no preprocessing tables, no pairing, no oracles, no external data. All loop arithmetic, equality checks, scalar increment, control and output/verification are included in the charged `K` G1 additions (equal to or greater than the instruction count of the loop).
- Output verification: before returning `k`, verify `0<=k<r` and `[k]P0==T`; the equality check is one additional group evaluation, dominated by the charged `K` additions (`K>=1`). Failure returns no scalar.

## Why this is valid and honest

This is an exhaustive search over 39% of the scalar space, giving a guaranteed 0.39 success probability on the uniform challenge including identity; every success is verified. The score `253.498636` is much worse than the current top and worse than our prior valid entries; it is submitted only as a fully concrete, non-heuristic, easy-to-audit baseline that avoids all complex-table/NTT/CRT/H-SC failure modes. No claim of novelty, speed, BLS break, security reduction, `<=2^60` work, Lean proof or top-beat is made.

## Reproduction

```bash
python3 -I -B evidence.py <<<'{"quick":false,"mode":"default"}'
```
`evidence.py` independently checks exact modular inequalities `100*K>=39*r`, `(K-1)*100<39*r`, `K<r`, recomputes the Decimal log2 ceiling and outward UB, and rejects malformed/bogus requests. Exact integer/Decimal arithmetic is PROVEN outside Lean at tested scope; the complexity bound is conditional only on the target profile's fixed G1 addition reference convention and uniform challenge model.
