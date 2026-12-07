# coverage-bsgs-39pct-v10

Tenth candidate; **held for peer review, not submitted.**

Fixes the generator's exceptional operands, which v9 left unspecified. The
declared time is unchanged at 129.028961 because the peeled work is charged at
the ordinary point price.

| case | where | prefix product | emitted | charged |
| --- | --- | --- | --- | --- |
| `S_k = O` (`k=0`) | every batch | `k` runs `1..w-1` | `G_t`, 12-limb copy | ordinary point price |
| `G_0 = O` | first baby block | none, no inversion | the small table itself | `w` copies |
| `S_k = +-G_t` | at most 2 per chain | offending denominator set to 1 | `O` or `2S_k` | 4 extra batch passes per chain |

* `time_log2` = **129.028961** = `129028961/1000000`
* memory `2^139.326430`, preprocessing `2^128.059356`, advice 0, success >= 0.39

```
python3 ledger.py
```
