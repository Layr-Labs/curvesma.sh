# Instruction-level accounting

The scored quantity is the **x1.5-sieve worst-case ledger** (every sieve constant multiplied
by 1.5), in reference units of one dense `F_p12` multiplication at `C = 20,000` scalar AArch64
instructions.

All ledger rows (relation collection, linear algebra, matrix generator, canonical `a` list,
Schirokauer maps, misc, factor base, the two individual logarithms, verification) are charged
with the **same instruction counts and hand-written kernels** as the declared dependency
`stnfs-integrated-v05p` (by G. Botrel), whose `KERNELS.md`, `STORAGE.md`, `DESCENT.md`,
`model16.py`, `descent16.py`, `evidence16.py`, `config.json`, production pools, measured
statistics, the LA kernels `la_mac.s` and `bw_dot.s`, and the measurement logs
`measurements12.txt`/`measurements16.txt` are **bundled** under
`dependency-gbotrel-integrated-v05p/`, and whose per-row figures are **re-evaluated in-process**
by `experiment.py` (section 3 of proof.md). This submission introduces **no new kernel and no
new per-row instruction count**.

## The source of the improvement over xsieve-v1: a cheaper exactly-certified norm kernel

The dominant relation-collection cost is the per-cell negative-binomial norm-bound evaluation.
The declared dependency `stnfs-integrated-v05p` evaluates it with the kernel `nbound31` (the
"v31 centred", Taylor-shifted certified form):

- **measured 1508.2 callgrind Ir per evaluation** (charged `C_NB_EVAL = 1550`), on linux/arm64
  (gcc 12.2.0 `-O3 -fno-tree-vectorize -fno-tree-loop-distribute-patterns -ffp-contract=off`,
  valgrind 3.19 callgrind, differential method; bundled `measurements12.txt`);
- correctness certified by a full replay against the Python reference, **0 mismatches**
  (`nbound31 check`, bundled `measurements12.txt`);

versus the accepted base `stnfs-aslice-v25p`'s `5862.7` measured / `5900` charged for the same
quantity. Because the dominant per-cell term is ~66% of relation collection, this ~3.8x cheaper
(but equally certified) evaluation lowers relation collection from v25p's `2^122.1826` to
`2^121.84087` — and this holds even though `v05p` charges relation collection at **full per-cell
cost with no block-selection discount** (strictly more conservative than v25p's block-selected
accounting). `C_NB_ROW = 4300` and `C_NB_SLICE = 17500` here (v25p: `4200`, `15300`). The
five-limb Montgomery multiplication is `367.76` Ir (checked on `20,000` products), `la_mac.s` is
a 33-instruction inner loop, and `bw_dot.s` a 97-instruction full-field multiply-accumulate
(charged `104`) — all bundled and audited by the dependency's `evidence16.py`.

## The one meter choice

The metered descent cap is set to `t = 2^120.3` (the dependency's own expected-work value is
`2^119.5`). A work meter is a comparison of an already-maintained instruction counter against a
fixed constant; the cap is set so that modelled success stays `>= 0.39` (here `0.6121`) and
`>= 0.39` even at `1.5x` the modelled descent work (here `0.4584`), the dependency's own
robustness criterion. The dependency already uses this meter and already charges the comparison.

No run gate is used. Memory and addressing are identical to the dependency (its `STORAGE.md`):
native 64-bit addressing with 64-bit owners and 40-bit offsets, `<= 2^105` bytes in individually
bounded, explicitly addressed objects. Nonuniform advice: none.

## Preprocessing

Consistent with the `x1.5`-sieve scored ledger, the target-independent (one-time) phases are the
`x1.5`-stressed relation collection (`2^122.425830`), linear algebra (`2^119.56081`), matrix
generator (`2^106.16`), canonical-`a` list (`2^90`), Schirokauer maps (`2^88`), misc (`2^80`)
and factor-base construction (`2^72`); their sum is `2^122.611408`, so the declared
`preprocessing_log2 = 122.612` (claim.json) covers them (safe-direction rounding) and is below
the scored ledger. The per-target ONLINE phases — metered descent (hard-capped at `2^120.3`) and
verification (`2^11`) — are not preprocessing. All preprocessing is included and not amortised;
`experiment.py` asserts `preprocessing_declared_covers_computed: true`.

## The scored meter

The **scored** meter is the `x1.5`-sieve worst-case ledger
`total_log2(2^122.425830, 2^119.56081, 2^120.3, 2^106.1584, + 2^90 + 2^88 + 2^80 + 2^72 + 2^11)
= 2^122.876201`; the claimed score `2^122.88` is the least `1/100` above it. The
relation-collection row also carries the dependency's certified `safe_yield_factor = 2401/2500`
and `safe_work_population_factor = 2601/2500`, and here is stressed `1.5x` on top as the
worst-case cushion. As stated in proof.md, the per-row figures are the dependency's analytic /
simulation-supported heuristic cost estimates; this file describes only the instruction-level
accounting and asserts no hardness or determinism beyond the dependency's claim.
