# Technical Appendix (`flat64-cohort-v21`): Exhaustive Phase-0 Sidon Proof & Kernel Optimizations

This appendix provides the complete term-by-term derivation of **Lemma 1(3)** (all 8 $(m, k)$ Sidon topologies and masked second moment of Topology C, matching `ledger.py` verbatim with zero unproven independence assumptions) and documents the bit-exact arithmetic/addressing invariants of the `flat64-cohort-v21` assembly optimizations.

---

## 1. Exhaustive Derivation of Lemma 1(3): All 8 $(m, k)$ Phase-0 Sidon Topologies

Let $N := N_{\text{pts}} = P0\_PTS\_TOT$, $C_0 = P0\_CHAINS\_TOT$, $M_0 = \binom{C_0}{2} L_0^2 < \frac{1}{2} N^2$, $q := q_{0,\text{ub}} = \frac{2\cdot 2^{56}}{r}$, and $\mu := \mu_{0,\text{ub}} = M_0 q$. Recall that $\mathcal{P}_{\text{raw}}$ is the unconditional pre-selection set of unordered mined pairs $e = \{u, v\}$ with distinct chains $c(u) \neq c(v)$, $X(u), X(v) \neq \mathcal{O}$, $x(X(u)) \neq x(X(v))$, and $\mathrm{bin}(X(u)) = \mathrm{bin}(X(v))$.

### 1.1 Exact Classification of All Non-Trivial 1- to 4-Term Relations Mod Prime $r > 3$

Pass 1 and Pass 2 of the deterministic Sidon filter (`proof.md` Sec. 2.3) check for `0` and collisions among canonical keys $\mathrm{canon}(a_u)$, $\mathrm{canon}(2 a_u)$, and $\mathrm{canon}(a_u \pm a_v)$ across active endpoints. Because $r > 3$ is prime ($2, 3 \in \mathbb{F}_r^*$), equating any key to $0$ or equating two keys $L_1 \equiv \pm L_2 \pmod r$ over a minimal support of $m \in \{1, 2, 3, 4\}$ distinct endpoints yields the following exhaustive list of normalized linear relations:

- **$m = 1$ (1 relation)**: $a_1 \equiv 0 \pmod r$.
- **$m = 2$ (10 relations; 8 if both endpoints lie in one pair $e \in \mathcal{P}_{\text{raw}}$)**:
  - $a_1 \equiv \pm a_2$ (`2` eqs; ruled out within a mined pair $e \in \mathcal{P}_{\text{raw}}$ because $x(X(u)) \neq x(X(v)) \implies a_u \not\equiv \pm a_v$!),
  - $a_1 \equiv \pm 2 a_2$ (`2`), $2 a_1 \equiv \pm a_2$ (`2`), $a_1 \equiv \pm 3 a_2$ (`2`), $3 a_1 \equiv \pm a_2$ (`2`) (`8` remaining eqs).
- **$m = 3$ (16 relations)**:
  - $a_1 \pm a_2 \pm a_3 \equiv 0$ (`4` sign patterns),
  - $2 a_i \pm a_j \pm a_\ell \equiv 0$ (`3` choices of the doubled variable $\times 4$ sign patterns = `12` eqs).
- **$m = 4$ (8 relations)**:
  - $a_1 \pm a_2 \pm a_3 \pm a_4 \equiv 0$ (`8` sign patterns).

### 1.2 Exact Conditioning Principle (Zero Unproven Mining-vs-Relation Independence)

On the event $\{W_{\text{reuse}} = 0\}$ (no Phase-0 chain appears in two distinct pairs of $\mathcal{P}_{\text{raw}}$), any $k$ distinct pairs $e_1, \dots, e_k \in \mathcal{P}_{\text{raw}}$ use **$2k$ distinct Phase-0 chains**, so their $2k$ endpoint scalars $(a_1, \dots, a_{2k})$ are **strictly i.i.d. uniform on $\mathbb{Z}_r$**.

For any single relation $c_w a_w + \sum_{i \neq w} c_i a_i \equiv 0 \pmod r$ ($c_w \in \{\pm 1, \pm 2, \pm 3\} \subset \mathbb{F}_r^*$), pick one constrained endpoint $w$ in the support and condition on all OTHER scalars in the support:
1. **Linear relation probability**: Because $c_w$ is invertible mod $r$, $a_w$ is uniquely determined as a function of the other support scalars, occurring with exact probability **$1/r$**.
2. **Mining probability for every pair $e_j = \{u_j, v_j\}$ ($j = 1, \dots, k$)**:
   - *Case (a) — Unconstrained partner*: One endpoint $u_j$ is in the relation (possibly $u_j = w$) and its partner $v_j$ is **outside** the relation support. Because $a_{v_j}$ is uniform on $\mathbb{Z}_r$ strictly independent of all relation scalars, $\Pr[\mathrm{bin}(X(v_j)) = \mathrm{bin}(X(u_j)) \mid \text{all support scalars}] \le q_{0,\text{ub}} = q$ deterministically!
   - *Case (b) — Both endpoints in the relation, neither is $w$*: Both $u_j, v_j$ belong to the free conditioning scalars (independent of $w$ and of all other pairs), so $\Pr[\mathrm{bin}(X(v_j)) = \mathrm{bin}(X(u_j))] \le q$ independently!
   - *Case (c) — Both endpoints in the relation AND one is the constrained scalar $w$*: Once the conditioning scalars are fixed, $a_w$ is deterministically fixed by the relation, so we **DO NOT** assume independence of $e_j$'s mining event and the relation; we drop $e_j$'s mining factor and upper-bound $\Pr[\mathrm{bin}(X(w)) = \mathrm{bin}(X(z)) \mid \text{relation}] \le \mathbf{1}$!

### 1.3 Term-by-Term Verification of All 8 $(m, k)$ Topologies (Exact Match to `ledger.py`)

Applying the exact conditioning rule of Sec. 1.2 across all 8 valid pairs $(m, k)$ ($m \in \{1..4\}$, $\lceil m/2 \rceil \le k \le m$):

| # | Topology $(m, k)$ | Partner Structure | Dropped Mining? | Joint Prob Bound | Tuple Count $\times$ Eqs | Exact Bound in `ledger.py` |
| --- | :---: | --- | :---: | :---: | --- | --- |
| 1 | $(4, 4)$ | 4 pairs, 1 ep each (4 Case a) | None | $q^4 / r$ | $\binom{M_0}{4} \cdot 2^4 \cdot 8 = \frac{16}{3} M_0^4$ | `16 * mu_p0_ub**4 / R` ($\ge 3\times$ exact) |
| 2 | $(4, 3)$ | 1 full pair (Case b) + 2 half pairs (Case a; $w$ in a half pair) | None | $q^3 / r$ | $M_0 \binom{M_0}{2} \cdot 2^2 \cdot 8 = 16 M_0^3$ | `16 * mu_p0_ub**3 / R` (exact) |
| 3 | **$(4, 2)$ (Top. C)** | **2 full pairs ($e_1$ Case b, $e_2 \ni w$ Case c)** | **Drop $e_2$ ($\le 1$)** | **$q / r$** | $\frac{1}{2} \binom{N}{2}^2 \cdot 8 \le N^4$ | **`E_bad_C = N^4 * q / R`** (exact) |
| 4 | $(3, 3)$ | 3 pairs, 1 ep each (3 Case a) | None | $q^3 / r$ | $\binom{M_0}{3} \cdot 2^3 \cdot 16 = \frac{64}{3} M_0^3$ | `64 * mu_p0_ub**3 / R` ($\ge 3\times$ exact) |
| 5 | $(3, 2)$ | 1 full pair (Case b) + 1 half pair (Case a; $w$ in half pair) | None | $q^2 / r$ | $M_0^2 \cdot 2 \cdot 16 = 32 M_0^2$ | `64 * mu_p0_ub**2 / R` ($\ge 2\times$ exact) |
| 6 | $(2, 2)$ | 2 pairs, 1 ep each (2 Case a) | None | $q^2 / r$ | $\binom{M_0}{2} \cdot 2^2 \cdot 10 = 20 M_0^2$ | `20 * mu_p0_ub**2 / R` (exact) |
| 7 | $(2, 1)$ | 1 full pair ($e_1 \ni w$ Case c; 8 eqs) | Drop $e_1$ ($\le 1$) | $1 / r$ | $\binom{N}{2} \cdot 8 \le 4 N^2$ | `4 * N^2 / R` (exact) |
| 8 | $(1, 1)$ | 1 half pair ($w = u_1$ Case a: $a_{u_1} = 0$) | None | $q / r$ | $M_0 \cdot 2 \cdot 1 = 2 M_0$ | `2 * mu_p0_ub / R` (exact) |

### 1.4 Exact Masked Second Moment of Topology C ($\tilde{N}_{\text{bad,C}} := N_{\text{bad,C}} \mathbf{1}_{W_{\text{reuse}} = 0}$)

Let $\Omega_C$ be the set of all 4-chain-distinct unordered pairs of mined pairs $\omega = \{e_1, e_2\}$ ($e_1 = \{u_1, v_1\}$, $e_2 = \{u_2, v_2\}$) with indicator $I_\omega = 1$ iff both $e_1, e_2 \in \mathcal{P}_{\text{raw}}$ and one of the 8 relations $a_{u_1} \pm a_{v_1} \pm a_{u_2} \pm a_{v_2} \equiv 0 \pmod r$ holds. By Sec. 1.3 row 3, $\mathbb{E}[N_{\text{bad,C}}] \le N^4 q / r =: E_{\text{bad,C}} \le 0.632813$.

In $\mathbb{E}[\tilde{N}_{\text{bad,C}}^2] = \sum_{\omega, \omega' \in \Omega_C} \mathbb{E}[I_\omega I_{\omega'} \mathbf{1}_{W_{\text{reuse}} = 0}]$, every pair $(\omega, \omega')$ falls into exactly four exhaustive chain-overlap cases:
1. **Cross-pair chain overlap** (some pair $e \in \omega$ shares a chain with a *distinct* pair $e' \in \omega'$, $e \neq e'$): On $I_\omega I_{\omega'} = 1$, both $e, e' \in \mathcal{P}_{\text{raw}}$ share a chain, forcing $W_{\text{reuse}} \ge 1$ identically, so $I_\omega I_{\omega'} \mathbf{1}_{W_{\text{reuse}} = 0} = \mathbf{0}$!
2. **Identical ($\omega = \omega'$)**: Contributes $\sum_\omega \mathbb{E}[I_\omega^2 \mathbf{1}_{W_{\text{reuse}}=0}] \le \mathbb{E}[N_{\text{bad,C}}] \le E_{\text{bad,C}}$.
3. **Disjoint ($\omega \cap \omega' = \emptyset$, 8 distinct chains)**: Independence of the 8 distinct chains gives $\sum_{\omega \perp \omega'} \mathbb{E}[I_\omega]\mathbb{E}[I_{\omega'}] \le E_{\text{bad,C}}^2$.
4. **One shared pair ($\omega = \{e_1, e_2\}$, $\omega' = \{e_1, e_3\}$ with $e_2 \neq e_3$, 6 distinct chains = 6 i.i.d. uniform scalars $a_{u_1}, a_{v_1}, a_{u_2}, a_{v_2}, a_{u_3}, a_{v_3}$)**:
   Condition on $(a_{u_1}, a_{v_1}, a_{u_2}, a_{u_3})$:
   - $e_1$ mines with prob $\le q$ (depends solely on $u_1, v_1$);
   - Relation $\omega$ uniquely fixes $a_{v_2}$ (prob $1/r$);
   - Relation $\omega'$ uniquely fixes $a_{v_3}$ (prob $1/r$, strictly independent of $a_{v_2}$ because $v_2, v_3$ lie on distinct chains!);
   - Drop BOTH $e_2$'s and $e_3$'s mining conditions (bounded by $1 \times 1 = 1$, zero independence assumption!).
   Across $\le (N^2/2)^3 = N^6/8$ ordered triples $(e_1, e_2, e_3)$ and $8 \times 8 = 64$ pairs of sign patterns, the total contribution is $\le 8 N^6 q / r^2 \le 64 N^6 q / r^2 =: E_{\text{bad,C,shared}} \le 8.49 \times 10^{-8}$.

Combining all four cases gives $\mathbb{E}[\tilde{N}_{\text{bad,C}}^2] \le E_{\text{bad,C}} + E_{\text{bad,C}}^2 + E_{\text{bad,C,shared}} \le 1.033264$, so Markov on $\tilde{N}_{\text{bad,C}}^2$ gives $\Pr[\tilde{N}_{\text{bad,C}} \ge 2^{18}] \le 1.5036 \times 10^{-11}$, and Markov on $N_{\text{bad,other}}$ gives $\Pr[N_{\text{bad,other}} \ge 2^{17}] \le 6.3949 \times 10^{-14}$ ($\delta_{\text{p0,sidon}} \le 1.5100 \times 10^{-11}$). $\square$

---

## 2. Bit-Exact Invariants of the `flat64-cohort-v21` Assembly Optimizations

1. **Dual-pair 64B-packed `tau0` + `2D eps_tab_2d` + `ld64b x0, [sp]` (`fwd_p256.s`, `277` hot / 2 pairs = `138.5`/pair)**:
   - Each of the `12` dual-pair `tau0` tables packs Pair A's 32B row into `[+0..+31]` and Pair B's 32B row into `[+32..+63]`, built by two independent 1D-Dirichlet (`K_dir = 1,024`) calls to `tbld_tau0_p256` (`stp+stp`, zero `st64b`, `tt_loop_32_hot = 258`).
   - `fwd_pair_p256` uses a 64B-aligned `256`-B stack frame storing `t_off_2..5` at `[sp, #0..31]` (`ld64b x0, [sp]` in 1 insn) and `y_base` at `[sp, #32..63]`, accumulates `e_A` in `(x16,x17,x20,x21)` (`carry_A` in `x8`) and `e_B` in `(x26..x29)` (`carry_B` in `x9`), folds both carries via ONE `ld64b` from the `4 KiB` `eps_tab_2d[8*cA + cB]`, writes `P_{2k+1}` directly into `(x0..x3)` (`st64b x0, [x23]`) while keeping `e_B` live in `(x26..x29)` across `MontMul` A, and executes `MontMul` B with zero `ld64b` reload.
2. **Aligned-window `bfi`/`bic`/`csel` (`bwd_pos_p256.s` / `bwd_neg_p256.s`, `777` hot/pair)**:
   - 43-bit windows (`Win 0, 1, 3, 4` of `c1` and `comb`) are `2^49`-aligned: `bfi Xbase, Xwin, #6, #43` replaces `and #0x7FFFFFFFFFF; add ..., lsl #6` (`-1` insn/window).
   - 42-bit windows (`Win 2, 5` of `c1`, `Win 2` of `comb`) are `2^48`-aligned and stored in bit-inverted index order `~w = (2^42 - 1) - w` with base pointer `BASE | (0x3FFFFFFFFFF << 6)` (bits `[5:0] == 0`): `bic Xbase, Xbase, Xreg, lsr #16` clears bits `[47:6]` by `Xreg[63:22]` and preserves bits `[63:48] = BASE[63:48]` and bits `[5:0] = 0` (`-1` insn/window).
   - 43-bit `comb` `Win 5` stores `Win5_c0 = Win5_BASE | (0x3FFFFFFFFFF << 6)` in word 5 (`x13`) and `Win5_c1 = (Win5_BASE + 2^48) | (0x3FFFFFFFFFF << 6)` in word 7 (`x15`); `add x0, x28, #64/#192` and `ld64b x8, [x0]` preserve NZCV from `adcs x30, x13, x11`, so `csel x15, x15, x13, cs; bic x15, x15, x30, lsr #16` replaces `adc x7, xzr, xzr; extr; add` (`-1` insn/half).
3. **`bic` `~d0`/`~d1` pointer indexing + `ubfx` flush recovery (`bwd_*`, `route_p256.s`)**:
   - `HOP1_PTRS` (`0xFFC8_0000_0000_0000`) and `HOP2_PTRS` (`0xFFC8_0080_0000_0000`) are `2^39`-aligned. Prologues OR `#0x7FFFFFFFF8` (`0xFFFFFFFFF << 3`) into the base pointer, enabling single-instruction `bic Xptr, Xbase, Xkey, lsr #25` (`-4` insns/pair in `bwd`, `-255` insns/block in `relay1_block_p256` -> `1,426` hot). Flush stubs recover true `d0` / `d1` in 1 instruction via `ubfx x1, x14/x6, #14, #36` from `2^50`-aligned `HOP1_STAGE`/`HOP2_STAGE` (`0xFFC0`/`0xFFC4`).
