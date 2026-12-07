# BLS12-381 G1 Plain ECDLP: Batched 6-Fold Automorphism (GLV + Negation) Distinguished-Points Pollard's Rho

This document specifies a concrete, bounded classical algorithm for the protected `bls12-381-g1-ecdlp-plain` track (given only $T = [x]P_0 \in G_1$, recover canonical $x \in [0, r-1]$) and proves its exact cost bound in the `classical-group-work-v2` reference model ($C = 2{,}000$ scalar AArch64 instructions per batched incomplete affine $G_1$ addition). This submission seeks CurveSmash's exploratory `plausible_not_refuted` acceptance standard, not formal proof certification or a practical break. Every heuristic assumption, its literature/empirical support, and its extrapolation limits are disclosed explicitly. No prior submission, searched advice, or amortization across targets is assumed.

---

## 1. Protected Target Parameters and 6-Fold Automorphism Group

From the protected `target-profile.json`:
- Parameter seed: $u = -\texttt{0xd201000000010000} = -15{,}132{,}376{,}222{,}941{,}642{,}752$.
- Base field prime ($381$-bit, $p \equiv 7 \pmod{12}$):
  $$p = \frac{(u-1)^2(u^4-u^2+1)}{3} + u = \texttt{0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab}$$
  with $\log_2(p) = 380.7006716188\dots$
- Prime subgroup order ($255$-bit, $r \equiv 1 \pmod 6$):
  $$r = u^4 - u^2 + 1 = \texttt{0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001}$$
  $$r = 52435875175126190479447740508185965837690552500527637822603658699938581184513$$
  with $\log_2(r) = 254.8570894130\dots$ and $\frac{1}{2}\log_2(r) = 127.4285447065\dots$
- Curve $E/\mathbb{F}_p: y^2 = x^3 + 4$ ($j = 0$), prime-order subgroup $G_1 = \langle P_0 \rangle$ of order $r$, cofactor $h = (u-1)^2/3$.

### 1.1 Order-6 CM Automorphism Group $\langle -1, \phi \rangle$

Since $E$ has $j = 0$ and $p \equiv 1 \pmod 3$, $\mathbb{F}_p^*$ contains primitive cube roots of unity satisfying $\beta^2 + \beta + 1 \equiv 0 \pmod p$, defining the $\mathbb{F}_p$-rational endomorphism $\phi(x, y) = (\beta x \bmod p,\, y)$. Together with the negation map $\tau(x, y) = (x, -y \bmod p)$, they generate a cyclic automorphism group $A = \langle -1, \phi \rangle = \{\pm 1, \pm \phi, \pm \phi^2\}$ of order $6$ on $G_1$. Because $r = u^4 - u^2 + 1$, the eigenvalue of $\phi$ on $G_1$ satisfies $\lambda^2 + \lambda + 1 \equiv 0 \pmod r$ with:
$$\lambda = -u^2 \bmod r = \texttt{0x73eda753299d7d483339d80809a1d804a7780001fffcb7fcfffffffe00000001}$$
$$\beta = \texttt{0x00000000000000005f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe}$$
$$\tilde{\beta} = \beta \cdot 2^{384} \bmod p = \texttt{0x051ba4ab241b61603636b76660701c6ec26a2ff874fd029b16a8ca3ac61577f7f3b8ddab7ece5a2a30f1361b798a64e8}.$$
Directly verified on `generator_P0` in `experiment.py`: $\phi(P_0) = [\lambda]P_0$ and $\phi^2(P_0) = [\lambda^2]P_0$.

**Lemma 1 (Exact Orbit Decomposition).** Every $P \in G_1 \setminus \{\mathcal{O}\}$ has $x(P) \ne 0$ and $y(P) \ne 0$, and therefore has an $A$-orbit of size **exactly $6$**.
*Proof.* Any point $(x, 0) \in E(\mathbb{F}_p)$ has order $2$, which cannot divide the odd prime $r$. The points $(0, \pm 2) \in E(\mathbb{F}_p)$ satisfy $2(0, 2) = (0, -2) = -(0, 2)$ and thus have order $3$, which cannot divide the prime $r > 3$. Hence $x(P) \ne 0$ and $y(P) \ne 0$ for all $P \in G_1 \setminus \{\mathcal{O}\}$. Because $\beta \not\equiv 1 \pmod p$ has order $3$ and $p$ is odd, $\{x, \beta x, \beta^2 x\}$ are three distinct elements of $\mathbb{F}_p^*$ and $\{y, -y\}$ are two distinct elements of $\mathbb{F}_p^*$, yielding six distinct affine points $\{\pm(x,y), \pm(\beta x, y), \pm(\beta^2 x, y)\}$. $\square$

Consequently, the quotient set $\mathcal{X}_6 = G_1 / A$ has cardinality:
$$N_6 = \frac{r - 1}{6} + 1 = 8{,}739{,}312{,}529{,}187{,}698{,}413{,}241{,}290{,}084{,}697{,}660{,}972{,}948{,}425{,}416{,}754{,}606{,}303{,}767{,}276{,}449{,}989{,}763{,}530{,}753$$
with $\lceil\sqrt{N_6}\rceil = 93{,}484{,}290{,}280{,}173{,}269{,}405{,}716{,}346{,}539{,}132{,}669{,}325$ and $\log_2\sqrt{N_6} = 126.1360634562\dots$

### 1.2 Single-Multiplication Montgomery Canonicalization

All walk coordinates are stored in canonical 6-limb ($6 \times 64$-bit) Montgomery form $\tilde{v} = v \cdot 2^{384} \bmod p \in [0, p-1]$, matching `blst_fp_mul`. Because the Montgomery map is an $\mathbb{F}_p$-linear bijection and $p$ is odd:
1. $\widetilde{-y} = p - \tilde{y}$, so $\tilde{y}$ and $p - \tilde{y}$ have opposite least significant bits (`y_tilde[0] & 1`). Selecting the unique representative with **even $\tilde{y}$** canonicalizes negation without leaving Montgomery form.
2. Since $\beta^2 + \beta + 1 \equiv 0 \pmod p$, we compute the three $x$-coordinates of the orbit using **only one** Montgomery multiplication:
   $$\tilde{x}_0 = \tilde{x}, \qquad \tilde{x}_1 = \text{MontMul}(\tilde{x}_0, \tilde{\beta}), \qquad \tilde{x}_2 = p - ((\tilde{x}_0 + \tilde{x}_1) \bmod p).$$
   Define $\text{canon}_6(\tilde{x}, \tilde{y}) = (\tilde{x}_{\min}, \tilde{y}_{\text{even}})$ where $\tilde{x}_{\min} = \min(\tilde{x}_0, \tilde{x}_1, \tilde{x}_2)$ under standard 384-bit unsigned integer ordering, and $\tilde{y}_{\text{even}} = \tilde{y}$ if $(\tilde{y}_0 \ \&\ 1) = 0$ else $p - \tilde{y}$. By Lemma 1, $\text{canon}_6$ maps each 6-element orbit to a unique canonical point $(\tilde{x}_{\min}, \tilde{y}_{\text{even}}) \in G_1 \setminus \{\mathcal{O}\}$ and determines a unique scalar multiplier $\mu \in \{\pm 1, \pm \lambda, \pm \lambda^2\} \pmod r$ such that $\text{canon}_6(P) = [\mu]P$.

---

## 2. Complete Bounded Algorithm

### 2.1 Fixed Algorithmic Parameters
- **Parallel batch size:** $B = 16{,}384 = 2^{14}$ active walks advanced in lockstep via Montgomery batch inversion.
- **Adding-walk offset table size:** $m = 2^{24} = 16{,}777{,}216$ random affine points $M_j = [c_j]P_0 + [d_j]T$ ($0 \le j < m$), stored in Montgomery form ($96$ bytes each; $1.5\text{ GiB}$ total).
- **Short-cycle escape window:** $L_{\max} = 6$ (6-entry ring buffer per active walk storing recent canonical points and 64-bit hashes).
- **Distinguished point (DP) density:** $\theta = 2^{-73}$ (mean trail length $1/\theta = 2^{73}$ steps; two-tier hash predicate below).
- **Per-trail step timeout:** $L_{\text{timeout}} = 20 \cdot 2^{73} = 188{,}894{,}659{,}314{,}785{,}808{,}547{,}840 < 2^{77.33}$.
- **DP buffer capacity:** $N_{\text{DP,max}} = 2^{54}$ records of $128$ bytes each (`48 B` canonical $\tilde{x}$ + `32 B` initial $a_{i,0}$ + `32 B` initial $b_{i,0}$ + `16 B` padding/flags; $2^{61}$ bytes primary + $2^{61}$ bytes radix-sort ping-pong buffer $= 2^{62}$ bytes).
- **Batch step cap ($c = 1.20$):**
  $$S = \left\lceil \frac{6\lceil\sqrt{N_6}\rceil}{5B} \right\rceil = 6{,}846{,}993{,}917{,}004{,}878{,}130{,}301{,}490{,}225{,}034{,}132,$$
  yielding total walk steps $T = B \cdot S = 112{,}181{,}148{,}336{,}207{,}923{,}286{,}859{,}615{,}846{,}959{,}218{,}688 \approx 1.20000000\sqrt{N_6}$.

### 2.2 Keyed Hash, Partition Map, and Two-Tier DP Predicate
At startup, draw 24 fresh independent uniform 64-bit keys $K^{(1)}_0,\dots,K^{(1)}_5$, $A^{(1)}_0,\dots,A^{(1)}_5$ (with $A^{(1)}_i$ forced odd), and $K^{(2)}_0,\dots,K^{(2)}_5$, $A^{(2)}_0,\dots,A^{(2)}_5$ (with $A^{(2)}_i$ forced odd). For any 6-limb canonical $\tilde{x} = (\tilde{x}_0, \dots, \tilde{x}_5)$:
$$u_1 = \sum_{i=0}^{5} (\tilde{x}_i \oplus K^{(1)}_i) \cdot A^{(1)}_i \bmod 2^{64}, \qquad z_1 = \text{SplitMix64}(u_1),$$
where $\text{SplitMix64}(w)$ applies the standard bijective 64-bit finalizer (`w = (w ^ (w >> 30)) * 0xbf58476d1ce4e5b9; w = (w ^ (w >> 27)) * 0x94d049bb133111eb; return w ^ (w >> 31)`).
- **Branch index:** $j(\tilde{x}) = z_1 \ \&\ (2^{24} - 1) \in \{0, \dots, 2^{24} - 1\}$ (low 24 bits of $z_1$).
- **Two-tier DP predicate ($\theta = 2^{-73}$):**
  - *Tier 1 (checked every step):* test $(z_1 \gg 24) == 0$ (top 40 bits of $z_1$ are zero, completely disjoint from the 24-bit branch index $j$).
  - *Tier 2 (evaluated ONLY when Tier 1 holds, rate $2^{-40}$):* compute $u_2 = \sum_{i=0}^{5} (\tilde{x}_i \oplus K^{(2)}_i) \cdot A^{(2)}_i \bmod 2^{64}$, $z_2 = \text{SplitMix64}(u_2)$, and declare the point **distinguished** iff $(z_2 \gg 31) == 0$ (top 33 bits of $z_2$ are zero).
  - Combined DP probability is $2^{-40} \cdot 2^{-33} = 2^{-73}$, depending solely on the canonical equivalence class $[\tilde{x}]$ and fixed per-run keys.

### 2.3 Pseudocode

```text
ALGORITHM Solve_BLS12_381_G1_ECDLP(T):
1. INPUT VALIDATION & IDENTITY CASE:
   - Parse T canonically per target-profile.json.
   - If T == infinity: return x = 0 (64 lowercase hex zeros).
   - Verify y^2 == x^3 + 4 (mod p) and [r]T == infinity; convert P0, T to Montgomery form.

2. PREPROCESSING:
   - Sample fresh hash keys (K^(1), A^(1), K^(2), A^(2)).
   - For j = 0 .. m - 1 (m = 2^24):
       Sample uniform c_j, d_j in [0, r-1] via bounded 255-bit rejection sampling (cap 1024 draws/scalar).
       Compute M_j = [c_j]P0 + [d_j]T (using unbatched Jacobian double-and-add; convert to affine Mont.).
       If M_j == infinity: if d_j != 0, test x = (-c_j * d_j^-1) mod r; if [x]P0 == T return x; else resample.
   - Initialize global trail-sampling draw counter D_draws = 0 (global cap 2^58 draws) and DP count n_dp = 0.
   - For k = 0 .. B - 1 (B = 16384):
       StartWalk(k)  // samples fresh uniform (a0[k], b0[k]), computes Y = canon_6([a0]P0 + [b0]T),
                     // sets P[k] = Y, hist[k] = [Y], t_steps[k] = 0. (If Y==O, try direct solve.)

3. MAIN BATCHED WALK LOOP (for s = 1 .. S):
   - For k = 0 .. B - 1:
       j[k] = z1(P[k].x) & (m - 1)
       Delta[k] = (M[j[k]].x - P[k].x) mod p
       If Delta[k] == 0:
           // P[k] == +/- M[j[k]]: exceptional affine case -> direct linear relation!
           Mark exc[k] = true; set Delta[k] = Mont(1)  // preserves batch inversion for all other walks
       Else:
           Mark exc[k] = false
   - Execute ONE Montgomery batch inversion of (Delta[0], ..., Delta[B-1]) and compute all B
     batched incomplete affine additions Q[k] = P[k] + M[j[k]]  [B reference operations].
   - For k = 0 .. B - 1:
       If exc[k]:
           Replay walk k from (a0[k], b0[k]) tracking (a, b) mod r to step t_steps[k];
           test both signs (b +/- d_{j[k]})*x == (-/+ c_{j[k]} - a) mod r;
           if [x]P0 == T return x; else StartWalk(k); continue.
       P[k] = canon_6(Q[k])
       t_steps[k] += 1
       Compute z1 = H1(P[k].x)
       If IsDP(P[k].x, z1):
           If n_dp < N_DP_max:
               DP_buf[n_dp++] = (P[k].x, a0[k], b0[k])
           StartWalk(k); continue.
       If P[k].x matches any entry hist[k][idx].x (checking cached z1 first, then full 6-limb x):
           // Stateless short-cycle escape (catches ALL cycles of length 2, 3, 4, 5, 6)
           C = hist[k][idx .. end]
           R* = argmin_{R in C} R.x   // unique 384-bit unsigned minimum over C
           Q_esc = DoubleAffine(R*)   // standalone affine doubling (if Q_esc==O, StartWalk(k))
           P[k] = canon_6(Q_esc); hist[k] = [P[k]]; t_steps[k] += 1
           Compute z1 = H1(P[k].x)
           If IsDP(P[k].x, z1):
               If n_dp < N_DP_max: DP_buf[n_dp++] = (P[k].x, a0[k], b0[k])
               StartWalk(k); continue.
       Else:
           Append P[k] to ring buffer hist[k] (retaining at most L_max = 6 most recent points).
       If t_steps[k] >= L_timeout:
           StartWalk(k)   // abandon rare unescaped cycle or long tail

4. SORTING, COLLISION REPLAY, RECOVERY, AND VERIFICATION:
   - Perform 16-pass LSB radix sort (8 bits/pass) on DP_buf[0 .. n_dp - 1] keyed by the first
     16 bytes (128 bits) of canonical x_tilde using the ping-pong buffer.
   - Scan adjacent sorted pairs (u, u+1). For up to 2 pairs where full 48-byte x_tilde matches
     and (a0_1, b0_1) != (a0_2, b0_2):
       Replay trail 1 from (a0_1, b0_1) tracking (a1, b1) mod r (using exact same step, canon_6
       multiplier mu in {+/-1, +/-lambda, +/-lambda^2}, and short-cycle doubling escape) until
       reaching DP x_tilde.
       Replay trail 2 from (a0_2, b0_2) identically to obtain (a2, b2) mod r at DP x_tilde.
       If (b2 - b1) mod r != 0:
           x = (a1 - a2) * (b2 - b1)^(-1) mod r
           Verify [x]P0 == T. If true, output canonical 64-hex-char x and HALT.
   - Otherwise report failure.
```

*(Note: During `StartWalk(k)` and replay, scalar multiplications and point additions use unbatched Jacobian coordinates and are billed in full inside $R_{\text{extra}} = 2^{100}$ instructions, NEVER as batched $1$-unit reference operations.)*

---

## 3. Correctness and Unconditional Nondegeneracy Theorem

### 3.1 Merge Preservation Under Stateless Short-Cycle Escape
Let $f_0: \mathcal{X}_6 \to \mathcal{X}_6$ be the base transition $f_0(P) = \text{canon}_6(P + M_{j(P.x)})$. Suppose two distinct trails collide at a canonical point $U \in \mathcal{X}_6$:
1. If $U$ does not lie on a cycle of length $\le 6$ of $f_0$, both trails take identical transitions under $f_0$ until either hitting the same DP or entering the same short cycle $C$ of length $\ell \le 6$.
2. If a trail enters a simple cycle $C = \{R_0, \dots, R_{\ell-1}\}$ of length $\ell \le 6$ (at any entry vertex $R_v \in C$):
   - If $C$ contains a DP $D$, every trail entering $C$ visits $D$ in at most $\ell - 1$ steps (strictly before repeating its entry vertex) and terminates at $D$. (The probability a short cycle of length $\le 6$ contains $\ge 2$ DPs is $\le \binom{6}{2}\theta^2 = 15 \cdot 2^{-146}$, negligible.)
   - If $C$ contains no DP, the trail completes one revolution of $C$ in exactly $\ell \le L_{\max}$ steps, detects the repeat of its entry vertex inside the 6-entry window, recovers the exact vertex set $C$, selects the **unique** $R^* = \arg\min_{R \in C} R.x$ (independent of entry vertex $R_v$!), jumps deterministically to $P_{\text{exit}} = \text{canon}_6(2 R^*)$, and clears its window. Hence any two trails entering $C$ at arbitrary vertices exit to the **exact same state $(P_{\text{exit}}, \text{empty window})$** and remain merged identically thereafter.
3. Replay determinism: Because the forward walk depends solely on canonical point coordinates (never on $(a, b)$), replaying a colliding trail from its stored $(a_{i,0}, b_{i,0})$ reproduces the exact same sequence of steps, escapes, and DP termination while tracking the exact linear invariant $P = [a]P_0 + [b]T$.

### 3.2 Unconditional Nondegeneracy Theorem ($\Pr[b_2 - b_1 \equiv 0 \pmod r] = 1/r$)
**Theorem 3 (No Random-Relation Heuristic Needed for Nondegeneracy).** Fix the unknown challenge scalar $x \in [0, r-1]$, and condition on the hash keys, all offset discrete logarithms $s_j = c_j + x d_j \bmod r$ ($0 \le j < m$), and all initial trail discrete logarithms $s_{i,0} = a_{i,0} + x b_{i,0} \bmod r$. Then:
1. Conditional on $\{s_j\}$ and $\{s_{i,0}\}$, every $b_{i,0}$ and $d_j$ remains independently and uniformly distributed in $\mathbb{F}_r$ (since for each choice of $b_{i,0}$, there is a unique $a_{i,0} = s_{i,0} - x b_{i,0} \bmod r$, and bounded rejection sampling is exactly uniform conditional on acceptance).
2. The entire point trajectory of every trail — every branch $j$, every canonicalization multiplier $\mu_t \in \{\pm 1, \pm \lambda, \pm \lambda^2\}$, every cycle-escape doubling, every DP hit, and which pair of distinct trails $(i_1, i_2)$ collides first — depends **only** on the hash keys, $\{s_j\}$, and $\{s_{i,0}\}$, and is completely independent of $\{b_{i,0}, d_j\}$.
3. Along trail $i_1$ (taking $t_1$ steps with $e_1$ cycle-escape doublings and canonicalization multipliers $\mu_1, \dots, \mu_{t_1}$), the final coefficient of $T$ is
   $$b_1 = \left(2^{e_1} \prod_{t=1}^{t_1} \mu_t\right) b_{i_1,0} + \sum_{j=0}^{m-1} n_{1,j} d_j \pmod r.$$
   Since $r > 2$ is prime and every $\mu_t \in \{\pm 1, \pm \lambda, \pm \lambda^2\} \subset \mathbb{F}_r^*$, the coefficient $C_{i_1} = 2^{e_1}\prod_t \mu_t$ is **unconditionally nonzero modulo $r$**.
4. Because trails $i_1 \ne i_2$ have distinct independent initial coins ($b_{i_1,0}$ does not appear in $b_2$), the difference $b_2 - b_1 \equiv -C_{i_1} b_{i_1,0} + \text{(terms independent of } b_{i_1,0}\text{)} \pmod r$ is **exactly uniform in $\mathbb{F}_r$**.

Therefore, conditional on ANY collision between two distinct trails, $\Pr[b_2 - b_1 \equiv 0 \pmod r] = 1/r < 2^{-254.85}$. When $b_2 - b_1 \not\equiv 0 \pmod r$, $[a_1]P_0 + [b_1]T = D = [a_2]P_0 + [b_2]T$ yields $(b_2 - b_1)x \equiv a_1 - a_2 \pmod r$, uniquely recovering $x$ since $r$ is prime, which is verified by $[x]P_0 = T$. $\square$

---

## 4. Success Probability Heuristic, Support, Sensitivity, and Limitations

### 4.1 Disclosed Random-Walk Heuristic
For an idealized uniform random map on $N_6$ equivalence classes visited over $T_{\text{eff}}$ useful steps, the birthday non-collision probability is $\prod_{k=0}^{T_{\text{eff}}-1}(1 - k/N_6) \approx \exp(-T_{\text{eff}}^2 / (2N_6))$.
- **Adding-walk efficiency:** An $m$-adding walk is not an independent random map; Teske (*Math. Comp.* 70(234), 2001) and Bos–Kleinjung–Lenstra (*ANTS-IX*, 2010) model its effective step rate as $\eta_m \approx 1 - 1/m$. For $m = 2^{24}$, $\eta_m = 1 - 2^{-24} > 0.99999994$.
- **Unescaped fruitless cycles ($\ell \ge 7$):** For a cycle of length $\ell$ to be fruitless under $\langle -1, \phi \rangle$, the cumulative automorphism multipliers on each distinct offset $M_a$ used in the cycle must sum to $0$ in $\mathbb{Z}[\zeta_6]$. Because the shortest vanishing sums of 6th roots of unity have length $2$ ($1 - 1 = 0$) or $3$ ($1 + \lambda + \lambda^2 = 0$), every distinct offset must appear at least twice, so the number of distinct offsets satisfies $d \le \lfloor \ell / 2 \rfloor$. Since our $L_{\max} = 6$ escape eliminates all cycles of length $\le 6$, every unescaped fruitless cycle has $\ell \ge 7$, requiring $\ell - d \ge \lceil \ell/2 \rceil \ge 4$ independent index coincidences in $\{0, \dots, m-1\}$. Conservatively bounding the combinatorial pattern count by $256$, the per-step probability of entering an unescaped fruitless cycle is at most $256 / m^4 = 2^{8 - 96} = 2^{-88}$. Over a trail of average length $1/\theta = 2^{73}$, the timeout rate from unescaped fruitless cycles is $< 2^{73 - 88} = 2^{-15} < 3.1 \times 10^{-5}$.
- **Other negligible losses:**
  - Normal trail timeout ($t > 20/\theta$): $e^{-20} < 2.1 \times 10^{-9}$.
  - Unfinished in-flight trails at step cap $T$: at most $B \cdot L_{\text{timeout}} < 2^{91.4}$ steps, a fraction $< 2^{-35}$ of $T \approx 2^{126.4}$.
  - Expected post-collision trail merge length: $1/\theta = 2^{73}$, a fraction $< 2^{-53}$ of $T$.
  - DP buffer overflow ($N_{\text{DP}} > 2^{54}$ when $\mathbb{E}[N_{\text{DP}}] = \theta T \approx 2^{53.40} = 1.188 \times 10^{16}$): by Chernoff bound, $< \exp(-0.25 \cdot 10^{16} / 3) \approx 0$.
  - Rejection-sampling failure: one 255-bit draw succeeds with probability $r / 2^{255} \approx 0.9057$; per-scalar cap $1024$ fails with probability $< 0.0943^{1024} < 2^{-3480}$, and global trail-draw cap $2^{58}$ (for $\le 2^{56}$ scalars, expected $1.104 \cdot 2^{56}$) fails with probability $< e^{-2^{55}} \approx 0$.
  - Identity target $T = \mathcal{O}$ ($x = 0$): succeeds deterministically with probability $1$.

Thus $T_{\text{eff}} \ge 0.999 \, T \approx 1.1988 \sqrt{N_6}$, yielding the heuristic collision-probability prediction:
$$P_{\text{pred}} = 1 - \exp\!\left(-\frac{1.1988^2}{2}\right) = 1 - e^{-0.7186} \approx \mathbf{0.5125} \quad (\text{ideal } c=1.20:\; 1 - e^{-0.72} = \mathbf{0.5132}).$$

### 4.2 Sensitivity Margin Over the Protected 0.39 Threshold
Even if the actual walk mixing on $G_1 / \langle -1, \phi \rangle$ suffers an unmodeled slowdown factor $\alpha$ relative to an ideal random map ($P = 1 - \exp(-\alpha \cdot 0.72)$):
- $\alpha = 1.00$ (ideal / Teske $m=2^{24}$): $P = 0.5132$
- $\alpha = 0.90$ ($10\%$ slowdown): $P = 0.4769 \gg 0.39$
- $\alpha = 0.80$ ($20\%$ slowdown): $P = 0.4379 > 0.39$
- $\alpha = 0.70$ ($30\%$ slowdown): $P = 0.3959 > 0.39$

We conservatively declare an exploratory success probability lower bound of **`>= 0.45`** (providing a $+0.06$ margin above $0.39$ and absorbing $>15\%$ hypothetical mixing degradation).

### 4.3 Explicit Disclosure of Limitations & Scope of Experiments
- **Material heuristic assumption:** We assume that the keyed universal+SplitMix64 partition on Montgomery $\tilde{x}$ together with $m = 2^{24}$ uniform random offsets and stateless $L_{\max}=6$ doubling escape exhibits standard birthday collision-time statistics on $G_1 / \langle -1, \phi \rangle$ at $2^{126}$-scale without pathological clustering or anomalous mixing slowdowns. This is an explicitly disclosed exploratory heuristic, NOT an unconditional theorem at production size $r$.
- **Scope of `experiment.py`:** `experiment.py` verifies exact full-width BLS12-381 parameterization, $\phi(P_0) = [\lambda]P_0$, Montgomery canonicalization identities, exact 80-digit score arithmetic, and empirical 6-fold & 2-fold DP walks (with replay, identity case, escapes, timeouts, and failures) on small $j = 0$ curves $y^2 = x^3 + 4$ ($r = 6{,}229$ and $r = 20{,}011$). Small-curve experiments confirm implementation correctness and finite-scale statistics only; extrapolating to $r \approx 2^{255}$ is part of the disclosed heuristic.
- **Unconditional cost & memory caps:** Every computational work bound ($H, R, W$) and memory bound ($\le 2^{63}$ bytes) holds deterministically and unconditionally regardless of whether the collision heuristic holds.

---

## 5. Complete Cost Accounting in the Reference Model (`C = 2,000`)

Under `classical-group-work-v2.json` and `COST_MODEL.md`:
- Reference operation: **batched incomplete affine BLS12-381 $G_1$ addition** (`6M` with $S=M$, $A=0$, calibrated from `blst_fp_mul` = $383$ scalar AArch64 instructions, $6 \times 383 = 2{,}298$, rounded to fixed $C = 2{,}000$). Each batched incomplete affine addition costs $H = 1$ unit; its internal `6M` operations are not double-counted.
- All other work is charged by its justified scalar 64-bit AArch64 instruction count $R$ divided by $C = 2{,}000$. Total work is $W = H + R/2{,}000$.

### 5.1 Per-Walk-Step Non-Reference Instruction Budget ($R_{\text{step}} \le 800$ insns)

| Walk-Step Component | Concrete Scalar AArch64 Implementation | Charged Insns |
| :--- | :--- | ---: |
| 6-fold $\tilde{x}_1 = \text{MontMul}(\tilde{x}_0, \tilde{\beta})$ | 1 call to `blst_fp_mul` (measured 383 insns) + call/register glue | `400` |
| 6-fold $\tilde{x}_2 = -(\tilde{x}_0 + \tilde{x}_1) \bmod p$ | 6-limb add + conditional sub $p$ + 6-limb sub from $p$ | `55` |
| 3-way 6-limb minimum $\min(\tilde{x}_0, \tilde{x}_1, \tilde{x}_2)$ | Two 6-limb unsigned compares (`subs`/`sbcs`) + 12 `csel` moves | `75` |
| Negation parity canonicalization (even $\tilde{y}$) | Test `y_tilde[0] & 1`, constant-time $p - \tilde{y}$ (6 `subs`/`sbcs` + 6 `csel`) | `35` |
| 6-limb keyed universal hash + SplitMix64 + Tier-1 DP | 6 loads, 6 `eor`, 6 `madd`, 3 shifts/xors, 2 `mul`, mask $j$, `lsr`/`cbz` | `55` |
| Short-cycle ring buffer ($L_{\max} = 6$) | Compare `z1` vs 6 cached hashes (6 loads + 6 `cmp`/branch) + store 12 words `(x,y)` + ring index | `60` |
| Offset table address & point load $M_{j_k}$ | Scale $j_k \times 96$, base add, 12 × 64-bit loads | `25` |
| Exceptional denominator guard $\Delta_k = 0$ | 6 loads + 5 `orr` + `cbz` (substituting $\tilde{1}$ if zero) | `12` |
| Per-walk 128-bit step counter, timeout, batch loop | 2-word `adds`/`adc`, timeout `cmp`, batch index loop control | `25` |
| Amortized single `Fp` inversion per batch ($B = 16{,}384$) | Addition chain $a^{p-2}$ ($\le 500 \times 383 = 191{,}500$; bound $220{,}000 / 16{,}384 = 13.4$) | `20` |
| Amortized short-cycle escape doubling $\text{canon}_6(2R^*)$ | Standalone affine double ($\le 220{,}000$ insns) at rate $\le 1/(6m) + O(1/m^2) < 2^{-25}$/step ($< 0.01$ insn/step) | `5` |
| Amortized Tier-2 hash ($2^{-40}$) & DP record write ($2^{-73}$) | $55 \cdot 2^{-40} + 100 \cdot 2^{-73} \ll 10^{-8}$ insns/step | `5` |
| **Exact itemized subtotal** | | **`772`** |
| **Conservative safety padding** | Absorbs any uncounted spill/alignment/register moves | **`+28`** |
| **Total Charged $R_{\text{step}}$** | **$800 / 2{,}000 = 0.40$ reference units/step** | **`800`** |

Thus each walk-step costs exactly $1 + 800/2{,}000 = 1.40 = \frac{7}{5}$ reference units.

### 5.2 All Non-Walk Work ($R_{\text{extra}} \le 2^{100}$ Scalar AArch64 Instructions)
Every setup, initialization, sorting, replay, recovery, verification, and output phase is billed in full in raw scalar AArch64 instructions (never amortized and never using batched 1-unit pricing for unbatched ops):
1. **Input validation & identity check** (`T` decode, on-curve, $[r]T = \mathcal{O}$): $\le 2^{22}$ insns.
2. **Preprocessing $m = 2^{24}$ random offsets $M_j = [c_j]P_0 + [d_j]T$:**
   - Bounded rejection sampling ($2^{25}$ scalars, $\le 1024$ draws each, $\le 50$ insns/draw): $\le 2^{41}$ insns (expected $\le 2^{32}$).
   - Unbatched Jacobian double-and-add ($\le 512$ group ops $\times 8{,}000$ insns/op $= 2^{22}$ insns per $M_j$) plus batched affine Montgomery conversion ($\le 2^{36}$ insns): $2^{24} \cdot 2^{22} + 2^{36} < 2^{46.01}$ insns.
   - Combined preprocessing cost: $(2^{46.01} + 2^{41}) / 2{,}000 < 2^{35.1} < \mathbf{2^{36}}$ target-group-operation equivalents (`preprocessing_log2 <= 36`, included in full inside $R_{\text{extra}} = 2^{100}$).
3. **Trail restarts & initial points** ($\le 2^{55}$ total trails = $N_{\text{DP,max}} + \text{timeouts}$):
   - Global rejection-sampling cap ($2^{58}$ draws $\times 50$ insns): $\le 2^{64}$ insns.
   - Unbatched Jacobian $[a_{i,0}]P_0 + [b_{i,0}]T$ ($\le 2^{22}$ insns/trail $\times 2^{55}$ trails): $\le 2^{77}$ insns.
4. **16-pass LSB Radix Sort & Linear Collision Scan on $N_{\text{DP,max}} = 2^{54}$ 128-byte records:**
   - 16 passes $\times 2^{54}$ records $\times 80$ insns/record (histogram + prefix sum + 16-word copy + addressing): $\le 2^{65}$ insns.
   - Linear adjacent comparison scan ($2^{54} \times 40$ insns): $\le 2^{60}$ insns.
5. **Colliding-Trail Replay (up to 2 candidate pairs = 4 trails, each $\le L_{\text{timeout}} = 20 \cdot 2^{73} < 2^{77.33}$ steps):**
   - Unbatched Jacobian addition + affine conversion or Jacobian-to-affine + 6-fold canon + scalar `(a, b) mod r` update ($\le 16{,}384 = 2^{14}$ insns/step): $4 \cdot 20 \cdot 2^{73} \cdot 2^{14} < 2^{93.4}$ insns.
6. **Scalar Recovery, Final Verification $[x]P_0 = T$, and Canonical JSON Output:**
   - Extended Euclidean inversion mod $r$, one scalar multiplication $[x]P_0$, equality check, hex formatting: $\le 2^{24}$ insns.
7. **Total Non-Walk Sum:** $< 2^{93.4} + 2^{77} + 2^{65} + 2^{46} < 2^{94} \ll \mathbf{2^{100} = R_{\text{extra}}}$ ($>64\times$ safety headroom!).

### 5.3 Exact Total Work and Rational Score Computation
$$H = B \cdot S = 112{,}181{,}148{,}336{,}207{,}923{,}286{,}859{,}615{,}846{,}959{,}218{,}688$$
$$R = 800 \cdot H + 2^{100} = 89{,}744{,}918{,}670{,}233{,}989{,}229{,}715{,}922{,}079{,}064{,}078{,}155{,}776$$
$$W = H + \frac{R}{2{,}000} = \frac{7}{5} H + \frac{2^{100}}{2{,}000}$$
Evaluating $\log_2(W)$ to 80 decimal digits (independently verified in `experiment.py`):
$$\log_2(W) = 126.884524689173\dots$$
Rounding upward to 6 decimal places gives the exact rational upper bound:
$$\text{time\_log2} = \mathbf{\frac{126884525}{1000000}} = \mathbf{\frac{5075381}{40000}} = \mathbf{126.884525}, \qquad 2^{126884525/1000000} > W.$$

### 5.4 Peak Total Memory, Preprocessing, and Nonuniform Advice
- **DP primary array:** $2^{54} \times 128\text{ B} = 2^{61}\text{ B}$.
- **Radix-sort ping-pong buffer:** $2^{54} \times 128\text{ B} = 2^{61}\text{ B}$.
- **Offset table ($m = 2^{24}$):** $2^{24} \times 96\text{ B} = 1.5\text{ GiB} = 1{,}610{,}612{,}736\text{ B}$.
- **Active walk state ($B = 16{,}384$, incl. 6-entry ring buffers, Montgomery scratch, counters):** $16{,}384 \times 1{,}024\text{ B} = 16\text{ MiB}$.
- **Code, stack, radix histogram, hash keys:** $< 16\text{ MiB}$.
- **Total Peak Storage:** $2^{62} + 1.65 \times 10^9\text{ B} \approx 2^{62.0000005}\text{ B} < \mathbf{2^{63}\text{ bytes}}$ (`memory_log2_bytes <= 63`). Every pointer fits natively inside a 64-bit AArch64 virtual address space (no wide addressing needed).
- **Preprocessing:** $\le 2^{36}$ reference units (`preprocessing_log2 <= 36`, fully included in $W$).
- **Nonuniform Advice:** `0` bytes (`nonuniform_advice_log2_bytes = 0`). Only public profile constants $(p, r, u, P_0)$ and algebraically derived $(\beta, \tilde{\beta}, \lambda)$ are used.

---

## 6. Comparison with Alternative Classical Approaches

1. **2-Fold Negation-Map Batched DP Pollard's Rho ($G_1/\{\pm 1\}$):** Same framework without $\phi$; $N_2 = (r-1)/2 + 1$, $R_{\text{step}} = 240$ ($1.12$ units/step), $c = 1.20 \implies \log_2(W) = \mathbf{127.355078}$ ($+0.470553$ bits slower than our 6-fold algorithm).
2. **Plain Floyd Pollard's Rho (no automorphisms, $2\lceil\sqrt{r}\rceil$ iters, 3 ops/iter):** $\log_2(W) = \mathbf{130.177006}$ ($+3.29$ bits slower).
3. **Pollard's Kangaroo:** Designed for bounded intervals $[a, b]$ of width $D \ll r$. On uniform full-group $x \in [0, r-1]$, tame+wild kangaroo requires $\sim 2.2\sqrt{r}$ steps $\implies \log_2(W) \approx \mathbf{128.73}$ ($+1.85$ bits slower).
4. **Baby-Step Giant-Step (BSGS):** Deterministic full BSGS ($p=1$) costs $\log_2(W) \approx \mathbf{129.11}$ with $\sim 2^{135}$ bytes RAM; partial negation-BSGS ($p=0.39$, $2\sqrt{0.195r}$ ops plus 136-bit addressing and radix sort) costs $\log_2(W) \approx \mathbf{127.93}$ with $\sim 2^{133}$ bytes RAM — slower and requiring astronomical non-64-bit storage.
5. **Pairing Transfer to $G_T \subset \mathbb{F}_{p^{12}}^*$ (MOV/FR) + NFS / exTNFS / STNFS:**
   - Mapping $T \mapsto z = e(T, Q_0) = g^x \in \mathbb{F}_{p^{12}}^*$ ($Q = p^{12} \approx 2^{4568.41}$) costs only $\sim 2^{20}$ insns.
   - Asymptotic $L_Q(1/3, c)$ gives $2^{163.78}$ (NFS) and $2^{148.80}$ (Kim–Barbulescu general exTNFS), both far slower than Pollard's rho; Special exTNFS (STNFS) gives asymptotic $L_Q(1/3, (32/9)^{1/3}) = 2^{129.99}$.
   - Concrete STNFS evaluations (Barbulescu–Duquesne, *J. Cryptol.* 2019; Guillevic, *PKC* 2020; Aranha–El Housni–Guillevic 2022) estimate $\sim 2^{126}$ abstract gates/word-ops. Translating Guillevic–Singh's 4-word linear algebra metric to actual 4-limb scalar AArch64 instructions ($\ge 210$ insns per nonzero $\mathbb{F}_r$ entry, $+5.7$ bits), adding Block Wiedemann ($3\times$), 6D lattice sieving, ECM cofactorization, $2^{60}$-byte filtering/sorting, Schirokauer maps, and cold single-target descent (zero amortization) yields conservatively audited $R_{\text{STNFS}} \approx 2^{138}\text{–}2^{142}$ scalar AArch64 instructions. Dividing by the mandatory track price $C = 2{,}000$ gives $\log_2(W) \approx 127.0\text{–}131.0$ (exceeding our `126.884525`, which sets the exact crossover at $R_{\text{STNFS}} < 2^{137.8503}$ scalar AArch64 instructions, or $2^{123.5626}$ dense $\mathbb{F}_{p^{12}}$ units at $C_{G_T} = 20{,}000$). STNFS remains eligible for future work if completely concretized and certified, but is not asserted optimal here.
6. **Pohlig–Hellman / Weil Descent:** Inapplicable because $r$ is prime ($r - 1$ smoothness does not aid Pohlig–Hellman on $G_1$) and $\mathbb{F}_p$ is a prime field.