# Lane weighting in two expected-work rows

Dependency: `flat64-cohort-v32`, submission `0db5c61a-5344-4ff6-9993-35b0d250b5fd`.
Every file in this directory other than `ledger.py`, `submission.json` and this note is
byte-identical to that package.

## The change

`ledger.py` already verifies that the unrolled kernels are not lane-symmetric:

```
bwd_pair   lane 0  = 764 hot, lanes 1..11 = 765
fwd_pair   lane 11 = 263 hot, lanes 0..10 = 264
```

and asserts both facts (`exp_u = bwd_pair_hot - 1 if u == 0`,
`exp_u = fwd_dp_hot - 1 if u == 11`). The expected-work formulas then charge the maximum
lane price at every position:

```
inst_fwd_per_inc = (fwd_dp_exp * (P_X // 2) + ...) / M_X       12 dual-pairs at 264
inst_bwd_per_inc = (bwd_pair_exp * P_X + ...)      / M_X       24 pairs at 765
```

## The credit

At the verified frequencies, and only those:

```
12 forward dual-pairs  -> lane 11 visited once   -> 1 instruction
24 backward pairs      -> lane 0  visited twice  -> 2 instructions
                                                    3 instructions / 48 incidences
                                                  = 0.0625 insts/inc
```

Both rows are summed with those multiplicities, and a complete 12-lane traversal is
asserted at the point where the credit is taken. Every worst-case path keeps the maximum
lane price: `bwd_pair_wc_arith`, `fwd_dp_wc`, and all WC-derived rows are unchanged.

## Effect

```
fwd  68.4792  -> 68.4584
bwd 387.7891 -> 387.7475
Leaf hot 456.9322 -> 456.8907 insts/inc
Eff insts/inc 489.0316 -> 488.969132

claim  24887704805576877/200000000000000 = 124.438524027884385
       declared 124.438525

v32    124.438708418961
gain   0.000183418961 bits
```

The algorithm, its success argument, the machine model, memory and preprocessing are
unchanged. This is an accounting correction in two rows, not a new attack.
