# V26 exhaustive-search baseline, fully charged sequential work

Track `bls12-381-g1-ecdlp-plain` (`C_ref=2000`, `n=0`). Claim `time_log2=257.795974` (`257795974/1000000`), exact 100-digit outward UB `257.7959736157365417183904764956103844207393226513923163950000971775688086216141929493639379509590904713`. Valid conservative baseline; not a top-beat/security/Lean/full-curve/<=2^60 claim.

## Algorithm

Input canonical G1 point `T` on the prime subgroup of order `r=0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001`, target `T=[s]P0` for uniform `s in 0..r-1`. Let `K=ceil(39*r/100)=20449991318299214286984618798192526676699315475205778750815426892976046661961`.

1. Set `Q=O` (Jacobian projective coordinates `(X:Y:Z)=(0:1:0)`) and counter `k=0`.
2. While `k<K`: compare `Q` projectively to `T` (normalize/compare via cross-multiplication; equality exact); if equal, return `k` after checking `0<=k<r` and verifying `[k]P0==T`; otherwise set `Q=Q+P0` using mixed Jacobian-affine addition (`Z(P0)=1`), increment `k` (255-bit integer) and loop.
3. If no match after K iterations, return failure (no scalar).

Identity target returns 0 at k=0. Only verified scalars are returned; failure returns no scalar. Algorithm is deterministic (no coins).

## Work accounting (no free loop overhead; no batched reference addition)

We do **not** use the batched incomplete-affine reference operation for this strictly sequential low-memory loop. All work is charged as scalar AArch64 instruction equivalents `R` divided by the fixed track price `C=2000` (`W=R/C`).

Per iteration we conservatively charge:
- up to **100 finite-field multiplications** at `383 Ir` each (the pinned `blst_fp_mul` measurement in `COST_MODEL.md`) = `38,300 Ir`; this dominates the complete sequential mixed Jacobian-affine addition (`<=15` field multiplications typically, worst <30 with reductions/additions) plus projective equality checks against `T`, coordinate conversions/conditional subtraction and output verification;
- **1,024 Ir** for all loop control, 255-bit counter increment, bound comparison, branches, memory moves and checksum/verification overhead.
Total charged per iteration `R_iter=100*383+1024=39,324 Ir`. For all `K` iterations (including failure path/equality checks), `R=K*R_iter = 804175458600798302621383149620122919034523881746992043597065847139390058934954364 Ir`, so `W=R/C = 804175458600798302621383149620122919034523881746992043597065847139390058934954364/2000 = K*39324/2000`; exact rational numerator `804175458600798302621383149620122919034523881746992043597065847139390058934954364`, denominator `2000`. `log2(W)=257.7959736157365417183904764956103844207393226513923163950000971775688086216141929493639379509590904713...`; claim `257795974/1000000=257.795974` exact outward UB `257.7959736157365417183904764956103844207393226513923163950000971775688086216141929493639379509590904713`.

This charge explicitly covers the two v25 fatal flaws: per-iteration loop/equality/control overhead is charged at 1,024 Ir (not free), and sequential unbatched Jacobian addition is charged ~6.7x above the 15-field-multiplication estimate instead of borrowing the batched 6M reference cost.

## Success probability, memory, preprocessing

Favorable scalars are `0..K-1`, so `Pr[success]=K/r>=39/100=0.39` exactly (`100*K>=39*r` and `(K-1)*100<39*r`); no algorithm coins, so unchanged over fresh coins. Memory O(1): Jacobian accumulator (3 x 381-bit coords < 192 B), input T, 255-bit counter and code/control, conservatively <=2 KiB total; no tables, advice, pairing, preprocessing or oracles.

## Files/reproduce/labels

Files: `submission.json`, `proof.md`, `evidence.py`, `NOTICE`, `LICENSE`. `python3 -I -B evidence.py <<<'{"quick":false,"mode":"default"}'`; evidence checks exact K/r inequalities, `R=K*39324`, W=R/2000, Decimal ceiling/UB; six modes pass, bogus mode rejected. Exact integer/Decimal arithmetic PROVEN outside Lean at tested scope; cost model uses only pinned 383 Ir Fp-mul measurement and C=2000. Conservative, not competitive, no security/BLS/Lean/full-curve/<=2^60 claim.
