# BLS12-381 Fixed-$G_1$ Pairing Inversion ($G_2$ Recovery) in $< 4\text{ TB}$ RAM

This submission solves the `bls12-381-fixed-g1-invert-g2` challenge (given uniform nonidentity $P \in G_1$ and independent uniform $z \in G_T$, return $Q \in G_2$ with $e(P, Q) = z$ under pinned `py_ecc` v8.0.0) in **strictly less than $4\text{ TB}$ of total peak storage** (**`3.120 TB`** = `2.838 TiB`, `memory_log2_bytes = 41.5047`).

## Key Results

- **Claimed Score (`time_log2`):** `3062/25 = 122.48` (exact ledger: `122.47815`, gated expected dense $\mathbb{F}_{p^{12}}$ multiplication units at $C = 20{,}000$ scalar ARMv8.0-A Ir/unit; full-run expected `123.831`, pointwise hard cap `126.090`).
- **Peak Total Storage:** `3,120,008,689,032` bytes (`3.120009 TB < 4.000 TB`, zero nonuniform advice).
- **Success Probability:** $\ge 0.3911085 > 0.39$ over uniform nonidentity $P \in G_1$, uniform $z \in G_T$, and fresh algorithm coins (under disclosed random-map/walk heuristics H1–H2).

## Main Technical Innovations

1. **Eisenstein-Hexagonal $\mathbb{Z}[\zeta_6]^6$ Quotient Compression:** Exploits the exact BLS12-381 $G_T$ Frobenius identity $\pi^j(M_r)\cdot\pi^{j+4}(M_r) = \pi^{j+2}(M_r)$ ($\Phi_{12}(\pi) = 0$) to collapse the $36$ step generators ($R = 3$) into $6$ Eisenstein hexagons $\mathbb{Z}[\zeta_6]$, shrinking shell counts exponentially while extending steady-state block length at norm $d = 13$ to $E[\text{blk}] \approx 28.32$ steps per flush.
2. **Depth-13 Canonical Spanning-Tree DFS Preprocessing (`7.3 KiB` scratch):** Visits every one of the $2{,}450{,}198{,}556$ canonical entries exactly once without holding an intermediate BFS frontier in RAM, keeping peak preprocessing storage strictly identical to walk storage (`3.120 TB`).
3. **3-Limb Hilbert-90 + $(u_{\text{BLS}}+1)/C_3$ 12-Key Engine:** Computes all 12 canonical Frobenius keys in `lazy_step_kernel` (`3,330` Ir) and `root_key_kernel` (`2,377` Ir) with zero full 6-limb key multiplications.
4. **33-Mul Signed 13-Limb Toom-6 Flush (`flush_toom6_kernel`, `16,144` Ir):** Performs a full $\mathbb{F}_{p^{12}}$ multiplication in $0.807$ reference units using signed 832-bit two's-complement reconstruction, branchless $+2^{448}p$ sign-fix, and 12 in-register 7-step Montgomery REDCs.
5. **Memoryless Multi-Scale Cycle Escapes & Exact $\mathbb{Z}[\zeta_6]^6$ Tail Bound:** Eliminates 2-cycles and 3/4-cycles lazily inside blocks, detects all $5\dots 2^{33}$-cycles via a 16-scale checkpoint (`< 1` Ir/step), and proves by exact $\mathbb{Z}[\zeta_6]^6$ Local CLT that cycles $> 2^{33}$ occur at rate $\le 2^{-163}$ per step ($< 2^{-34}$ across the entire capped walk).

## Files

- [`submission.json`](submission.json): Formal claim, exact rational score (`3062/25`), and declared verification experiment.
- [`proof.md`](proof.md): Complete mathematical proof, algorithm, memory audit, work ledger, and explicit disclosure of heuristics and limitations.
- [`KERNELS.md`](KERNELS.md): Scalar ARMv8.0-A (`-mgeneral-regs-only`) kernel architecture, overflow proofs, instruction counts, and `clang -Werror` audit.
- [`asm_core.py`](asm_core.py): Self-contained stdlib-only ARMv8.0-A emitter, strict NZCV emulator, GAS renderer, Montgomery/12-key building blocks, and $\mathbb{Z}[\zeta_6]^6$ ranking/spanning-tree helpers.
- [`kernels.py`](kernels.py): All six verified scalar ARMv8.0-A (`-mgeneral-regs-only`) kernel builders.
- [`experiment.py`](experiment.py): Standalone verification suite reproducing exact identities, `py_ecc` v8.0.0 pairing vectors, kernel emulation + 4 negative-control mutants, exhaustive bijective ranking & DFS spanning tree ($L=1..4$), end-to-end BLS12-381 walk, toy $\mathbb{F}_{1867^{12}}$ and $u=25$ censuses, and the full `< 4 TB` storage & cost ledger.
