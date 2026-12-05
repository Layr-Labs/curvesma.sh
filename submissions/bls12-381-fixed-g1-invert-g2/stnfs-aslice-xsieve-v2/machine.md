# Instruction-level accounting

The scored quantity is the **x1.5-sieve worst-case ledger** (every sieve constant multiplied
by 1.5), in reference units of one dense `F_p12` multiplication at `C = 20,000` scalar AArch64
instructions.

All ledger rows are charged with the **same instruction counts and hand-written kernels** as the
declared dependency `stnfs-aslice-v25p` (by G. Botrel), whose `KERNELS.md`, `STORAGE.md`,
`DESCENT.md`, `model16.py`, `descent16.py`, `evidence16.py`, `config.json`, production pools,
measured statistics, the LA kernel `la_mac.s` and the measurement logs are **bundled** under
`dependency-gbotrel-aslice-v25p/` and **re-evaluated in-process** by `experiment.py`. This
submission introduces **no new kernel and no new per-row instruction count**; it only charges the
per-cell norm-bound evaluation at the **certified cheaper** kernel the dependency's own `KERNELS.md`
already names.

## The one change: the certified cheaper norm-bound kernel

`model16.py` charges the per-cell norm-bound evaluation through the cost term

```
    thr = C_NB_EVAL * evals/blen + C_NB_ROW / rlen + C_NB_SLICE / S        (model16.evaluate, p_all)
```

As shipped it uses `C_NB_EVAL = 5900`, `C_NB_ROW = 4200`, `C_NB_SLICE = 15300` — the older kernel
`nbound12`, measured in the bundled `measurements12.txt` at `5862.7` Ir per evaluation. The bundled
dependency's **own `KERNELS.md`** documents a cheaper certified kernel:

> certified norm bounds (**1,550** per evaluation, **4,300** per row, **17,500** per slice;
> `embedding_bounds.py`, `nbound31`)

and the bundled `nbound31-kernel-measurements.txt` (a callgrind log from G. Botrel's integrated
line) certifies it:

- **measured 1508.2 callgrind Ir per block evaluation** on linux/arm64 (GCC 12.2.0 `-O3
  -fno-tree-vectorize -fno-tree-loop-distribute-patterns -ffp-contract=off`, valgrind 3.19,
  differential method); the charged `C_NB_EVAL = 1550` covers it;
- correctness certified by a full replay against the Python reference `embedding_bounds.py`
  (bundled), **0 mismatches** over 2401 pool rows / 151140 points
  (`nbound31 check ... mismatches=0`).

`experiment.py` parses this log, asserts `mismatches = 0` and `1508.2 <= 1550`, and only then
charges `1550/4300/17500`. These three constants enter `model16.evaluate` **only** through `thr`
in `p_all` — a pure per-cell **cost** term. They do not affect the yield, retention,
block-selection fractions, feasibility, linear algebra, descent, or success; `experiment.py`
asserts the linear algebra (`2^120.994269`) and the relation yield / feasibility are byte-identical
after the swap. The relation-collection row therefore falls by exactly the per-cell cost
arithmetic: `2^122.182584 -> 2^121.583703` (`0.598882` bit). The five-limb Montgomery multiply is
`367.76` Ir and `la_mac.s` is a 33-instruction inner loop, both unchanged and audited by the
dependency's `evidence16.py`.

## The descent meter (unchanged from xsieve-v1)

The metered descent cap is `t = 2^121.9`, **identical** to the AI-validated `stnfs-aslice-xsieve-v1`.
A work meter is a comparison of an already-maintained instruction counter against a fixed constant;
the cap keeps modelled success `>= 0.39` (here `0.6259`) and `>= 0.39` even at `1.5x` the modelled
descent work (here `0.4409`), the dependency's own robustness criterion. No run gate is used. Memory
and addressing are identical to the dependency (`STORAGE.md`): native 64-bit addressing, `<= 2^105`
bytes in individually bounded, explicitly addressed objects. Nonuniform advice: none.

## Preprocessing

Consistent with the x1.5-sieve scored ledger, the target-independent (one-time) phases are the
x1.5-stressed relation collection (`2^122.168666`, with the certified cheaper kernel), linear
algebra (`2^120.994269`), matrix generator (`2^90`), Schirokauer maps (`2^88`), misc (`2^80`) and
factor-base construction (`2^72`); their sum is `2^122.697806`, so the declared
`preprocessing_log2 = 122.85` (claim.json) covers it and is below the scored ledger. The per-target
ONLINE phases — metered descent (`2^121.9`) and verification (`2^11`) — are not preprocessing. All
preprocessing is included and not amortised; `experiment.py` asserts
`preprocessing_declared_covers_computed: true`.

## The scored meter

The **scored** meter is the x1.5-sieve worst-case ledger
`total_log2(2^122.168666, 2^120.994269, 2^121.9, + small rows + 2^11 verify) = 2^123.353362`;
the claimed score `2^123.3534` is the least `1/10000` above it. The relation-collection row carries
the dependency's certified safe correction factors and is stressed `1.5x` on top as the worst-case
cushion. The improvement over xsieve-v1 (`2^123.647740`) is exactly the certified cheaper kernel
lowering the relation-collection row by `0.598882` bit; the total falls `0.294378` bit because the
unchanged capped descent (`2^121.9`) and the other rows set the rest of the positive sum. As stated
in proof.md, the per-row figures are the dependency's analytic / simulation-supported heuristic cost
estimates and the kernel cost is the bundled callgrind measurement; this file describes only the
instruction-level accounting and asserts no hardness or determinism beyond the dependency's claim.
