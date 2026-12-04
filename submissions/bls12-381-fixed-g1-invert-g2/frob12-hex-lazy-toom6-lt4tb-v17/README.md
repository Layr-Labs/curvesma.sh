# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v17)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge: given nonidentity $P \in G_1$ and $z \in G_T$, it returns $Q = [x]Q_0$ with $e(P, Q) = z$ by solving $z = e(P, Q_0)^x$ with a Frobenius-12 class, distinguished-point Pollard rho walk. The walk runs strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed score (`time_log2`, reduced rational):** `124/1 = 124`. The exact 50-digit ledger gives `123.047453` gated expected dense $\mathbb{F}_{p^{12}}$ multiplication units at `C = 20,000` scalar ARMv8.0-A instructions per unit (`+0.952547` bits headroom); full-run expected `124.400000`; literal pointwise 192-bit meter hard cap `132.000000`.
- **Peak total storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688`).
- **Success probability:** $\ge 0.39052511 > 0.39$ (randomized run gate $p_{\text{gate}} = 0.3916$; conditional failure budget $\le 0.00274487$, made of the metered-cap Markov early abort `0.00089761`, DP-table overflow `0.00053259`, abort-on-first-`TRAIL_TIMEOUT` `0.00131467` (Theorem 4.4), bad multiplier setup `3.025e-16`, collision beyond $7.5\sqrt{N}$ `1.831e-10`, and smaller terms listed in `proof.md` §7.3).
- **Heuristics (disclosed, `proof.md` §6):** H1(a) is an observable-level random-oracle law for the 4-tuple $(j^*, K \bmod 3, \mathrm{DP}, K_{\text{ord}})$ on visited orbits; raw $c_1(y)$ is explicitly *not* assumed close to uniform on $\mathbb{F}_{p^2}$. H1(b) sets the collision scale $c_\rho = 1.12$ with a Rayleigh tail. H2 covers short-scale walk rates. Lemma 4.2a/b, Theorem 4.3 and Theorem 4.4's per-trail bound are derived from H1(a); the run-level sums also use H1(b) and H2.

## What Changed in v17 (vs. rejected v16, `c60e967e`)

v16 was rejected on two points; v17 addresses both. v16 itself already carried the fixes for v15's
rejection (observable-level H1(a), the mechanism-faithful real-field ladder, `c_rho` raised to `1.12`,
the escape charge raised to `0.0080`, and the score moved from `122.88` to `123`); v17 keeps all of
those and changes only the two items below. Nothing else in the algorithm, storage, detector, escape
or kernels changed.

1. **Normal walk step charged at the full lazy-step worst case (answers v16's main objection).**
   v16 charged the normal lazy evaluation at the fast CFG bound `3,330` Ir and absorbed the `slow_min`
   key-minimization branch into the `0.5`-Ir miscellaneous allowance. The reviewer noted that the
   `slow_min` branch depends on the runner-up conjugate keys, which H1(a)'s 4 observables do not
   specify, so the fast-path frequency was not justified. v17 charges every normal walk step at the
   full `lazy_step` CFG worst case `3,713` Ir (the bound that already includes the late `slow_min`
   path), so the per-step cost is a pointwise upper bound with no assumption about the runner-up-key
   distribution. This raises the per-step ledger from `5,653.2134` to `6,048.6609` Ir, the gated
   expected work from `2^122.949909` to `2^123.047453`, and the claimed score from `123` to `124`
   (`+0.952547` bits of headroom). The success probability and the whole failure budget are unchanged:
   the 192-bit meter already used the worst-case charges, so `E[M_var]`, `M_var_cap` and every
   `p_fail_*` term are identical to v16.

2. **Census cycle signature uses the outgoing F1 shift (answers v16's fidelity point).**
   The reviewer noted that `fq12_census.py` stored each cycle vertex with its *incoming* shift and
   used that in the `E_sym` selection signature, whereas the specification uses the vertex's *outgoing*
   F1 shift. v17 builds the signature from the outgoing shift, which for a deterministic cycle equals
   the next cycle vertex's stored shift (`cyc[(i+1) mod L][4]`), and shifts the `Delta_j` sum
   correspondingly. The `experiment.py` walks already stored the outgoing shift, so this change is
   confined to `fq12_census.py`. Because the `S_min` candidate set depends only on `K_ord` (unchanged)
   and no two cycle vertices shared a `K_ord` value in any run at these scales, the change is
   behaviorally null: every census output field is byte-identical to v16, and the signature now
   literally matches the spec.

## Package Files
- [submission.json](submission.json): exact reduced rational claim (`124/1`) and bounded experiment specification.
- [proof.md](proof.md): algorithm specification, reduction, storage/work/metering/abort-on-timeout ledger, and disclosed observable-level heuristics H1(a), H1(b) and H2.
- [F1_ANALYSIS.md](F1_ANALYSIS.md): Lemma 4.1a (ideal-orbit structural non-degeneracy), the lifted-coordinate representation (§2), Lemma 4.2a ($E_{\text{sym}}$, two-step coupling, single-query freshness), Lemma 4.2b ($Q^*$ and pointwise `REDIR_2C`), Theorem 4.3 (including the 4-case $L = 2$ bound), and Theorem 4.4 (setup $\mathcal{M}_{\text{good}}$, formal-variable tape coupling, causal Azuma–Hoeffding timeout bound).
- [KERNELS.md](KERNELS.md): architecture, cold-dispatch priority, static CFG longest-path audit and the 23-instruction outer walk loop for all 7 scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [fq12_census.py](fq12_census.py), [experiment.py](experiment.py): stdlib-only verification suite with no external path dependency (about 10–12 s and about 55 MiB RSS; every file under 64 KiB).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
The output is deterministic for a given seed. The only fields that depend on the environment are `clang_audit` (the hosted `python:3.12` runner has no clang) and `elapsed_seconds`.
