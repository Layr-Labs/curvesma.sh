# BLS12-381 Fixed-$G_1$ Pairing Inversion in $< 4\text{ TB}$ RAM (v10)

This package presents a complete classical algorithm for the `Holindauer/curvesmash/bls12-381-fixed-g1-invert-g2` challenge operating strictly inside **`3.120010 TB` (`< 4.000 TB`)** of total RAM with zero nonuniform advice.

## Headline Numbers
- **Claimed Score (`time_log2`, reduced rational):** `3072/25 = 122.88` (exact 50-digit ledger: `122.866266` gated expected dense $\mathbb{F}_{p^{12}}$ mul units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit, `+0.013734` bits headroom; full-run expected `124.218813`; literal pointwise 192-bit conservative-meter hard cap `132.000000`).
- **Peak Total Storage:** `3,120,009,698,976` bytes = **`3.120010 TB`** (`2.837632 TiB`, `memory_log2_bytes = 41.504688 < 41.863137`).
- **Success Probability:** $\ge 0.39110058 > 0.39$ (randomized gate $p_{\text{gate}} = 0.3916$, conditional failure budget $\le 0.00127532$ including pointwise-full-rollback-flush Markov early-abort bounded directly on $\mathbb{E}[M_{\text{var}}]$ `0.00076175`, DP overflow `0.00051357`, and exact 2D Frobenius Gauss–Minkowski + discrete Abel TV coupling `1.561e-11`, under explicitly disclosed heuristics H1–H2).

## What Changed in v10 (Closing the Exact 2D Frobenius Subspace Law & Coprime Observable Coupling)
1. **Exact 2-Dimensional Frobenius Subspace Law (`(a, w*a, b, w*b)` where `w = Z6^2 mod p`) & Unconditional $j^*$ Independence:**
   - Replaces the 4-coordinate model of v9 with the exact 2-dimensional BLS12-381 Frobenius subspace $c_1(\pi^2(y)) = Z_6 c_1(y) \implies \kappa(\pi^{2m}) = Z_6^m a$, $\kappa(\pi^{2m+1}) = Z_6^m b$, proving $\det(M_\kappa) \not\equiv 0 \pmod p$ so $c_1(y) \sim \mathrm{Unif}(\mathbb{F}_{p^2}) \iff (a, b) \sim \mathrm{Unif}(\mathbb{F}_p^2)$ **identically**.
   - Proves the exact 2D support $I_\omega = \{1 \le k \le (p-1)/3 : k < (\omega k \bmod p) < p - 2k\}$ ($\#I_\omega = (p-1)/6$), exact PMF $\Pr[K=k] = \frac{12 N_\omega(k) - 36}{p^2}\mathbf{1}[k \in I_\omega]$, and **proves (rather than assuming!)** exact $j^* \in \mathbb{Z}/12\mathbb{Z}$ uniformity and independence from $K$ outside $E_{\text{bad}} = \{K=0\} \cup \{f_\omega(a) = f_\omega(b)\}$ ($\#E_{\text{bad}} = 8p - 7$, prob $< 2^{-377.7}$).
   - Exhaustively verifies all $p^2$ **constrained 2D Frobenius pairs** on $p \in \{31, 61, 97, 307\}$ (exact PMF, exact tie count $6p-5$, exact $j^*$ uniformity, exact 2D Minkowski trapezoid bounds, and the full Abel–Minkowski TV inequality against brute-force TV).
2. **Elimination of the BLS12-381 $\omega/p \approx 3/|u_{\text{BLS}}|$ `K[0]` Resonance via Coprime Lattice Observables at Zero Net CFG Cost:**
   - Identifies that on BLS12-381, $\omega/p \approx 2^{-62.17}$ causes $I_\omega$ to wrap only $3.657$ times per 64-bit window, biasing a contiguous `UMULH(K[0], 3)` selector on a 64-bit DP sub-interval.
   - Replaces `UMULH(K[0], 3)` / `K[1..2]` DP / 210-bit `K_ord` with exact **`r_0 = K mod 3`** (`7`-inst `ADDS/ADCS/ADC` fold + `UMULH` magic, zero rounding bias!), **`DP = (K mod 2^107 == 0)`** (`K[0] == 0 && (K[1] & ((1<<43)-1)) == 0`, coprime to 3), and **25-bit `K_ord = K[5] >> 36`** (`L = 356`, `9,089,120` buckets, single-register `LSR #36` + `CMP`, while cycle escapes minimize full 381-bit `K`), preserving exact static CFG maxima **`595` Ir hot / `1,074` Ir det** unchanged (`7/7` kernels compiled under `clang -Werror`).
   - Proves via exact integer scaled Gauss reduction of BLS12-381's $\Lambda_1, \Lambda_3, \Lambda_{3\cdot 2^{107}}$, Minkowski fundamental-parallelogram tiling on convex trapezoids, and exact discrete Abel summation (zero smoothing error) that $\mathrm{TV}((K_{\text{ord}}, r_0, \mathrm{DP}, j^*), \mathcal{D}_{\text{ord}} \otimes \mathrm{Unif}(3) \otimes \mathrm{Bern}(2^{-107}) \otimes \mathrm{Unif}(12)) \le 3.1476 \times 10^{-50} < 2^{-164.44}$ per orbit ($T_{\max}\cdot\mathrm{TV}_1 \le 1.561 \times 10^{-11} < 2^{-35.8}$ across $T_{\max}$ orbits, added explicitly to `p_fail_cond`).

## Package Files
- [submission.json](submission.json): Exact reduced rational claim (`3072/25 = 122.88`) and bounded experiment specification.
- [proof.md](proof.md): Complete proof, exact 2D Frobenius law & Gauss–Minkowski + discrete Abel TV coupling lemma, distribution-free Lemma 4.2, exact pointwise flush decomposition, static CFG bounds + literal 192-bit metered Markov bound, disclosed heuristics H1–H2, and 50-digit ledger.
- [KERNELS.md](KERNELS.md): Architecture, exact static CFG longest-path audit, and exact 23-instruction outer walk loop listing of all 7 strict scalar ARMv8.0-A (`-mgeneral-regs-only`) kernels.
- [asm_core.py](asm_core.py), [kernels.py](kernels.py), [bls12_math.py](bls12_math.py), [experiment.py](experiment.py): Zero-external-path-dependency stdlib-only verification suite (`~7.2 s`, `~64 MiB` RSS, every file `< 62 KiB`).

## Local Reproduction
```bash
python3 -I -B experiment.py <<< '{"seed": 20261202, "fq12_trials": 32, "orbit_trials": 256}'
```
