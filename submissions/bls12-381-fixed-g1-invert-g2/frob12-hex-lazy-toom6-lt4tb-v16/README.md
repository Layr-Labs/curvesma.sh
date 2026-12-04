# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v16)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge: given nonidentity $P \in G_1$ and $z \in G_T$, it returns $Q = [x]Q_0$ with $e(P, Q) = z$ by solving $z = e(P, Q_0)^x$ with a Frobenius-12 class, distinguished-point Pollard rho walk. The walk runs strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed score (`time_log2`, reduced rational):** `123/1 = 123`. The exact 50-digit ledger gives `122.949909` gated expected dense $\mathbb{F}_{p^{12}}$ multiplication units at $C = 20{,}000$ scalar ARMv8.0-A instructions per unit (`+0.050091` bits headroom); full-run expected `124.302456`; literal pointwise 192-bit meter hard cap `132.000000`.
- **Peak total storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688`).
- **Success probability:** $\ge 0.39052511 > 0.39$ (randomized run gate $p_{\text{gate}} = 0.3916$; conditional failure budget $\le 0.00274487$, made of the metered-cap Markov early abort `0.00089761`, DP-table overflow `0.00053259`, abort-on-first-`TRAIL_TIMEOUT` `0.00131467` (Theorem 4.4), bad multiplier setup `3.025e-16`, collision beyond $7.5\sqrt{N}$ `1.831e-10`, and smaller terms listed in `proof.md` §7.3).
- **Heuristics (disclosed, `proof.md` §6):** H1(a) is an observable-level random-oracle law for the 4-tuple $(j^*, K \bmod 3, \mathrm{DP}, K_{\text{ord}})$ on visited orbits; raw $c_1(y)$ is explicitly *not* assumed close to uniform on $\mathbb{F}_{p^2}$. H1(b) sets the collision scale $c_\rho = 1.12$ with a Rayleigh tail. H2 covers short-scale walk rates. Lemma 4.2a/b, Theorem 4.3 and Theorem 4.4's per-trail bound are derived from H1(a); the run-level sums also use H1(b) and H2.

## What Changed in v16 (vs. rejected v15, `704b0956`)
1. **Observable-level H1(a) (answers v15's objection):** v15 implicitly transferred an ideal uniform-$\mathbb{F}_{p^2}$ model to real $G_T$, although raw $c_1(y)$ has TV distance $\ge 1 - r/p^2 \approx 1$ from uniform. v16 states H1 directly on the 4 observables the algorithm reads. Lemma 4.1a is scoped to the ideal benchmark: it shows that the 12-way Hilbert-90 minimum adds no structural coupling between the observables there. It is not used as a real-$G_T$ transfer bound.
2. **Mechanism-faithful real-field ladder (answers v15's scope objection):** the synthetic hash-minimum census is gone. `fq12_census.py` runs the literal submitted walk (exact $K$, $K \bmod 3$, truncated $K_{\text{ord}}$, `REDIR_2C`, $E_{\text{sym}}(C)$, abort-on-first-timeout, exact DLP recovery) in real $\mathbb{F}_{q^{12}}^*$ subgroups with $q^2/r \approx 2^{34}$–$2^{44}$, including the exact small BLS12 curve $u = -56$ ($N = 819{,}280$), with identical-rule random-oracle controls.
3. **More conservative collision scale:** $c_\rho$ is raised from `1.080` to `1.12`, because the `Phi12-N2k` dense point estimate (`1.0889 ± 0.0238`) exceeded `1.080`. The new `h1b_c_rho_support` output block lists every per-scale estimate (all six are below `1.12`; the maximum is `1.0889`). It also lists the four per-scale tail quantiles that exceed the $c_\rho = 1.12$ Rayleigh curve: all come from 32-trial runs, each by $\le 1.5$ trials. The claim moves from `3072/25` to `123/1`.
4. **More conservative escape charge:** the 8-ring + tier escape rate is charged at `0.0080` (was `0.0060`). The real BLS12-381 walk measures `0.00550`, and the census scales measure `0.0018`–`0.0051`.
5. **Consistency repairs:** the `proof.md` §6 H2 diagnostics are regenerated from the actual seed-`20261202` output; an earlier draft quoted stale values. The $\mathbb{E}[T_{\text{tot}}]$ line in §7.3 is corrected to `9.2790e37` steps ($2^{126.1253}$), matching the ledger code. The `p_fail_381key` value is unified at `2.723e-35`. The 8,000-step walk now reports distinct full keys (`7,949`) separately from distinct $K_{\text{ord}}$ values, giving `9` $K_{\text{ord}}$ coincidences against `7.94` expected under the 2D key law.

## Package Files
- [submission.json](submission.json): exact reduced rational claim (`123/1`) and bounded experiment specification.
- [proof.md](proof.md): algorithm specification, reduction, storage/work/metering/abort-on-timeout ledger, and disclosed observable-level heuristics H1(a), H1(b) and H2.
- [F1_ANALYSIS.md](F1_ANALYSIS.md): Lemma 4.1a (ideal-orbit structural non-degeneracy), the lifted-coordinate representation (§2), Lemma 4.2a ($E_{\text{sym}}$, two-step coupling, single-query freshness), Lemma 4.2b ($Q^*$ and pointwise `REDIR_2C`), Theorem 4.3 (including the 4-case $L = 2$ bound), and Theorem 4.4 (setup $\mathcal{M}_{\text{good}}$, formal-variable tape coupling, causal Azuma–Hoeffding timeout bound).
- [KERNELS.md](KERNELS.md): architecture, cold-dispatch priority, static CFG longest-path audit and the 23-instruction outer walk loop for all 7 scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [fq12_census.py](fq12_census.py), [experiment.py](experiment.py): stdlib-only verification suite with no external path dependency (about 10–12 s and about 55 MiB RSS; every file under 64 KiB).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
The output is deterministic for a given seed. The only fields that depend on the environment are `clang_audit` (the hosted `python:3.12` runner has no clang) and `elapsed_seconds`.
