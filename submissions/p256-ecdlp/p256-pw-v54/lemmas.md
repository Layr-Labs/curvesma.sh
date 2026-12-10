# Mathematical Lemmas for `p256-pw-v54`

All constants and formulas below match `certificate.py` verbatim. Throughout, $p = 2^{256} - C_0$ ($C_0 = 2^{224} - 2^{192} - 2^{96} + 1 < 2^{224}$), $r = |E(\mathbb{F}_p)|$ is the odd prime group order of NIST P-256 (zero 2-torsion), $R_{\text{SQ}} = 2^{114} \bmod p$, $M_X = 96$, $L_{\text{chain}} = 15887 \cdot 33 = 524,271$, $Q_2 = M_X L_{\text{chain}} = 50,330,016$, $\text{CH} = 2^{20}$, $\text{CHK} = 2$, $N_{\text{sub}} = 1,024$, $K_S = 54$, $\text{HB} = 44$, and $\text{HB}_{\text{ovf}} = 39$.

---

## Lemma 1 (NIST P-256 LDEC Identity, 2-Wise Affine Hash Uniformity, and Exact Negative-Covariance Chebyshev for `D_LAB_SYM`)

**Statement.** Let $E/\mathbb{F}_p: y^2 = x^3 - 3x + b$ be NIST P-256, and let $(M, A_{\text{aff}})$ be drawn uniformly from $\mathbb{F}_p^* \times \mathbb{F}_p$ at startup with $f(x) = M x + A_{\text{aff}} \bmod p$.
1. For any affine points $X = (A, y_A)$ and $Y = (B, y_B)$ on $E(\mathbb{F}_p)$ with $A \ne B$ and $z = (B - A)^{-1} \in \mathbb{F}_p$,
   $$x(X \mp Y) = E(X, Y) \pm 2 y_Y U(X, Y) \pmod p,$$
   where $E(X, Y) = A + (3 A^2 - 3) z + 2 y_A^2 z^2 \pmod p$ and $U(X, Y) = y_A z^2 \pmod p$.
2. For every $x \in \mathbb{F}_p$, $f(x)$ is uniform on $\mathbb{F}_p$; for every distinct pair $x_1 \ne x_2 \in \mathbb{F}_p$, $(f(x_1), f(x_2))$ is exact uniform on $\{(u, v) \in \mathbb{F}_p^2 : u \ne v\}$.
3. For any fixed subset $S \subset \mathbb{F}_p$ of exact cardinality $M_S = |S| > 0$, define $N_E(M, A_{\text{aff}}; S) := |\{Q \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\} : f(x(Q)) \in S\}|$. Then over uniform $(M, A_{\text{aff}}) \in \mathbb{F}_p^* \times \mathbb{F}_p$:
   $$\mathbb{E}[N_E(M, A_{\text{aff}}; S)] = (r - 1)\frac{M_S}{p}, \qquad \operatorname{Var}(N_E(M, A_{\text{aff}}; S)) < 2(r - 1)\frac{M_S}{p}.$$
   Consequently, for any $\varepsilon > 0$,
   $$\Pr_{M, A_{\text{aff}}}\!\left[N_E(M, A_{\text{aff}}; S) > (1 + \varepsilon)(r - 1)\frac{M_S}{p}\right] \le \frac{2}{\varepsilon^2 (r - 1) M_S / p}.$$

**Proof.**
1. By affine chord addition, $x(X \mp Y) = ((y_B \pm y_A) z)^2 - A - B = (y_B^2 + y_A^2) z^2 - A - B \pm 2 y_B y_A z^2$. Substituting $B = A + z^{-1}$ into $y_B^2 = B^3 - 3B + b$ gives $y_B^2 = y_A^2 + (3A^2 - 3)z^{-1} + 3A z^{-2} + z^{-3}$; multiplying by $z^2$ and subtracting $A + B = 2A + z^{-1}$ yields $E(X, Y) = A + (3A^2 - 3)z + 2 y_A^2 z^2$.
2. For $x_1 \ne x_2$ and $u \ne v$ in $\mathbb{F}_p$, the system $M x_1 + A_{\text{aff}} = u$, $M x_2 + A_{\text{aff}} = v$ has the unique solution $M = (u - v)(x_1 - x_2)^{-1} \in \mathbb{F}_p^*$, $A_{\text{aff}} = u - M x_1 \in \mathbb{F}_p$, giving exact probability $1/(p(p - 1))$.
3. Because NIST P-256 has odd prime order $r$, there are no points of order 2 ($y(Q) \ne 0$ for all $Q \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}$), so the map $Q \mapsto x(Q)$ is exact 2-to-1 onto $X_E := \{x(Q) : Q \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\}\}$ with $|X_E| = (r - 1)/2$. Write $N_E(M, A_{\text{aff}}; S) = 2 \sum_{u \in X_E} I_u$ where $I_u = \mathbf{1}[f(u) \in S]$. By (2), $\mathbb{E}[I_u] = M_S / p$, giving $\mathbb{E}[N_E] = 2 |X_E| M_S / p = (r - 1) M_S / p$. For every $u \ne u'$ in $X_E$, by (2) $(f(u), f(u'))$ is uniform on distinct pairs in $\mathbb{F}_p^2$, so
   $$\operatorname{Cov}(I_u, I_{u'}) = \frac{M_S(M_S - 1)}{p(p - 1)} - \frac{M_S^2}{p^2} = -\frac{M_S(p - M_S)}{p^2(p - 1)} < 0.$$
   Dropping all strictly negative off-diagonal covariances yields $\operatorname{Var}(\sum_{u \in X_E} I_u) < \sum_{u \in X_E} \operatorname{Var}(I_u) \le |X_E| (M_S / p) = \frac{r - 1}{2}\frac{M_S}{p}$, hence $\operatorname{Var}(N_E) = 4 \operatorname{Var}(\sum I_u) < 2(r - 1) M_S / p$. Applying Chebyshev's inequality completes (3). $\square$

---

## Lemma 2 (Zero-Fold Non-Overlapping 6-Table `SQ_TBL`, Exact Signed-Carry Ranges, and Signed 1-Word `MontMul1`)

**Statement.**
1. Write any 256-bit unsigned word $x_u \in [0, 2^{256})$ plus signed top carry $\text{sgn} \in \{-9, \dots, +9\}$ as
   $$x_{\text{full}} = x_u + 2^{256}\text{sgn} = a + 2^{115} m + 2^{141} b_u + 2^{256}\text{sgn},$$
   where $a = x_u[114:0] = a_0 + 2^{90} a_1$ ($a_0 < 2^{90}$, $a_1 < 2^{25}$), $m = x_u[140:115] < 2^{26}$, $b_u = x_u[255:141] = b_0 + 2^{88} b_1$ ($b_0 < 2^{88}$, $b_1 < 2^{27}$), and $s = a + b_u < 2^{116}$. Define the six non-overlapping tables scaled by $2^{-116} \bmod p$:
   - $\text{SQ}_0(a, \text{sgn}) = 2^{-116}((1 - 2^{141}) a^2 + 2\cdot\text{sgn}\cdot 2^{256} a) \bmod p$ ($19 \cdot 2^{115}$ rows $\times 64\text{ B}$),
   - $\text{SQ}_1(b_u, \text{sgn}) = 2^{-116}((2^{282} - 2^{141}) b_u^2 + 2\cdot\text{sgn}\cdot 2^{397} b_u) \bmod p$ ($19 \cdot 2^{115}$ rows $\times 64\text{ B}$),
   - $\text{SQ}_2(s) = 2^{25} s^2 \bmod p$ (addressed via zero-XOR 117-bit passive wire $(w_1[51], w_5[51], w_5[50:0], w_4[63:0])$, $2^{117}$ rows $\times 64\text{ B}$, independent of $\text{sgn}$),
   - $\text{SQ}_{M0}(m, a_0) = m \cdot a_0 \in [0, 2^{116}) \subset [0, 2^{128})$ ($2^{116}$ rows $\times 16\text{ B}$, words 0..1),
   - $\text{SQ}_{M1}(m, b_0) = (m \cdot b_0) \ll 13 \in [0, 2^{127}) \subset [0, 2^{128})$ ($2^{114}$ rows $\times 16\text{ B}$, words 2..3, zero overlap with $\text{SQ}_{M0}$),
   - $\text{SQ}_{M2}(m, a_1, b_1, \text{sgn}) = 2^{-116}(2^{230} m^2 + 2^{206} m a_1 + 2^{345} m b_1 + 2\cdot\text{sgn}\cdot 2^{371} m + \text{sgn}^2 2^{512}) \bmod p$ ($19 \cdot 2^{78}$ rows $\times 64\text{ B}$).
   Then $\text{SQ}_0 + \text{SQ}_1 + \text{SQ}_2 + (\text{SQ}_{M0} \mid (\text{SQ}_{M1} \ll 128)) + \text{SQ}_{M2} \equiv 2^{-116} x_{\text{full}}^2 \pmod p$ with exact raw sum $< 4p + 2^{255} < 4.5 \cdot 2^{256}$ (carry $x_9 \in \{0, 1, 2, 3, 4\}$), zero dropped carries, and $D_{\text{WLT}} = D_M = 0$.
2. For any 4-limb $I_m \in [0, 2^{256})$ with signed carry $c_I \in \{-5, \dots, +4\}$ and mined 63-bit multiplier $d_m \in (0, 2^{63})$, letting $t = (I_m + c_I 2^{256}) d_m = t_0 + 2^{64} t_{\text{hi}}$ ($t_0 \in [0, 2^{64})$), the 1-word Montgomery reduction $(t + t_0 p) / 2^{64} = t_{\text{hi}} + t_0(2^{192} - 2^{160} + 2^{128} + 2^{32})$ is exact modulo $p$ ($p \equiv -1 \pmod{2^{64}}$) and satisfies $-3 \cdot 2^{256} \le (t + t_0 p)/2^{64} < 4 \cdot 2^{256}$, i.e., signed output carry $x_{16} \in \{-3, \dots, +3\}$ computed cleanly via `mul`/`smulh`/`adds`/`adc`.
3. Propagating exact carries through `leaf.s` without folding in `BWD_RPAIR`, `BWD_PAIR_EVAL`, `BWD_PAIR_TAIL`, or `P256_INC_BODY` guarantees:
   - `BWD_RPAIR` sum of $9$ terms ($< 9 \cdot 2^{256}$) $\implies c_R \in \{0, \dots, 8\}$;
   - `LF_SQ_MUL_UF` difference of two raw sums in $[0, 4.5 \cdot 2^{256})$ $\implies c_{\text{out}} \in \{-5, \dots, +4\}$;
   - `LF_SQ_RAW_1/2` sum/diff of two operands with $c_1, c_2 \in \{-5, \dots, +4\}$ (or $c_R \in \{0..8\}$ with $c_Q \in \{0\}$) $\implies \text{sgn} \in \{-9, \dots, +9\}$ (19 exact copies in `SQ_0`/`SQ_1`/`SQ_M2`);
   - $z_{2m+1}$ carry $\in \{-5, \dots, +4\}$ and $z_{2m} = z_{2m+1} - \text{MontMul1}(I_{P_m}, d_m)$ carry $c_z \in \{-5 - 3 - 1, \dots, 4 + 3\} = \{-9, \dots, +7\}$ (17 exact copies in `Z_0`);
   - `P256_INC_BODY` raw square $z^2_{\text{raw}}$ carry $x_7 \in \{0, \dots, 4\}$ (5 exact copies in `ZZ2_W2`).

**Proof.** Expanding $(a + 2^{115} m + 2^{141} b_u + 2^{256}\text{sgn})^2$ in $\mathbb{Z}$ and dividing by $2^{116}$ gives:
- $2^{-116}((1 - 2^{141})a^2 + (2^{282} - 2^{141})b_u^2 + 2^{141}(a+b_u)^2) = 2^{-116}(a^2 + 2 a b_u 2^{141} + b_u^2 2^{282})$;
- $2^{-116}(2 m a_0 2^{115}) = m a_0 = \text{SQ}_{M0} < 2^{26 + 90} = 2^{116} < 2^{128}$;
- $2^{-116}(2 m b_0 2^{256}) = 2^{141} m b_0 = 2^{128} \cdot (2^{13} m b_0) = 2^{128} \text{SQ}_{M1}$, with $\text{SQ}_{M1} < 2^{13 + 26 + 88} = 2^{127} < 2^{128}$;
- All remaining cross terms ($m^2$, $m a_1$, $m b_1$, $\text{sgn}\cdot a$, $\text{sgn}\cdot b_u$, $\text{sgn}\cdot m$, $\text{sgn}^2$) match $\text{SQ}_0, \text{SQ}_1, \text{SQ}_{M2}$ identically.
In `SQ_2`, because $w_1 = x_u[127:64]$ has bit $51$ equal to $m[0]$ and $w_5 = (a[114:64] + 2^{51} m[0]) + b_u[114:64] + \text{carry}_{64}$ leaves $w_5[51] = (a + b_u)[115] \oplus w_1[51]$, the 2-bit pair $(w_1[51], w_5[51])$ uniquely determines $(a + b_u)[115]$ with zero runtime XOR. For (2), $t_0 p + t_0 = t_0(p + 1) = 2^{64} t_0(2^{192} - 2^{160} + 2^{128} + 2^{32})$; since $-5 \cdot 2^{256} < I_m + c_I 2^{256} < 5 \cdot 2^{256}$ and $0 < d_m < 2^{63}$, $|t| < 5 \cdot 2^{319}$, so $-2.5 \cdot 2^{256} < (t + t_0 p)/2^{64} < 3.5 \cdot 2^{256}$, proving $x_{16} \in \{-3, \dots, +3\}$. All ranges in (3) follow immediately by interval arithmetic. $\square$

---

## Lemma 3 (3-Channel Torus ULP Bounds, Non-Wrapping `mod 2^{64}`, Exact Thickened-Box `PAIRM_L2`, `KB_145`, `KB_168`, and `KB_168_PT`)

**Statement.** For $v \in \mathbb{F}_p$, define $T(v) = \lfloor 2^{192} v / p \rfloor = (T_2(v), T_1(v), T_0(v)) \in \{0, \dots, 2^{64} - 1\}^3$ so $T_k(v) = \lfloor 2^{64(3 - k)} v / p \rfloor \bmod 2^{64}$ ($k \in \{2, 1, 0\}$).
1. **Exact ULP bounds (`O_ERR_2 = O_ERR_1 = 10`, `O_ERR_0 = 14`):** For every leaf $Q = X_j \pm Y$ evaluated by `P256_INC_BODY`, let $\hat{L}_k(Q) \in \{0, \dots, 2^{64} - 1\}$ be the computed word:
   - Five 320-bit torus summands (`Z_0`, `Z_1`, `Z2_0`, `Z2_1`, `ZZ2_W2`) each incur floor truncation in $[0, 1)$ plus builder drift $< 2^{39} \cdot 2^{-128} = 2^{-89}$, giving exact error $e_E \in [0, E_{\text{err,hi}})$ where $E_{\text{err,hi}} = 5 + 5 \cdot 2^{-89}$.
   - `MUL_F192_3CH + c*(r_2, r_1, r_0)` with $U = \sum_{i=0}^3 v_i 2^{64i} + c \cdot 2^{256} \in [0, 3p)$ ($c \in \{0, 1, 2\}$) and $F_{\text{fast}} = \lfloor 2^{448}(2 y_Y \bmod p)/p \rfloor - \varepsilon_F$ ($\varepsilon_F \in [0, 2)$) drops:
     - On $k = 6$ ($L_2$): at most $8$ carries from partial products at limb 5, PLUS $c(r_1 2^{64} + r_0)/2^{128} < 2$, PLUS $< 2^{-126}$ from $U \varepsilon_F / 2^{384}$ $\implies e_{O,2} \in [0, O_{\text{err},2})$ with $O_{\text{err},2} = 10 + 2^{-50}$;
     - On $k = 5$ ($L_1$): at most $8$ carries from limb 4, PLUS $c \cdot r_0 / 2^{64} < 2$, PLUS $< 2^{-62}$ $\implies e_{O,1} \in [0, O_{\text{err},1})$ with $O_{\text{err},1} = 10 + 2^{-50}$;
     - On $k = 4$ ($L_0$): at most $8$ carries from limb 3 and lower partial products, PLUS $U \varepsilon_F / 2^{256} < 3p \cdot 2 / 2^{256} < 6$ $\implies e_{O,0} \in [0, O_{\text{err},0})$ with $O_{\text{err},0} = 14 + 2^{-50}$.
   - Combining $+Y$ ($E - O$) and $-Y$ ($E + O$) leaves, every leaf $Q$ satisfies modulo $2^{64}$:
     $$\hat{L}_k(Q) - T_k(f(x(Q))) \in \bigl(-E_{\text{err,hi}} - O_{\text{err},k},\; +O_{\text{err},k}\bigr) \pmod{2^{64}},$$
     of total width $E_{\text{err,hi}} + 2 O_{\text{err},k} \le \Delta_k$ where $\Delta_2 = \Delta_1 = 26 = Q_{1,\text{tol}}$ and $\Delta_0 = 34 \le 36 = Q_{\text{tol}}$.
   - Therefore, for ANY two leaves $Q_A, Q_B$ with $x(Q_A) = x(Q_B)$, their signed differences modulo $2^{64}$ satisfy
     $$|\hat{L}_2(Q_A) - \hat{L}_2(Q_B)| \le 25 < 26, \qquad |\hat{L}_1(Q_A) - \hat{L}_1(Q_B)| \le 25 < 26, \qquad |(\hat{L}_0(Q_A) - \hat{L}_0(Q_B)) \bmod 2^{64}| \le 33 < 34 \le 36.$$
2. **Non-wrapping on $(D_1, D_2)$ and zero false negatives of 3-in-1 `q_60` (`D_LAB_q = 0`):**
   - If two leaves $Q_A, Q_B$ with $x(Q_A) = x(Q_B)$ share the same Home $(D_1, D_2) = (\hat{L}_2[63:20], \hat{L}_1[63:20])$ and 44-bit `HH_INLINE` bucket $s = \texttt{HH\_MASK} \mathbin{\&} \neg(\hat{L}_0 \gg 13)$, then $\hat{L}_2(Q_A) - \hat{L}_2(Q_B) = \hat{L}_2(Q_A)[19:0] - \hat{L}_2(Q_B)[19:0]$ as integers (with zero mod-$2^{20}$ wrap, since wrapping across $0 \leftrightarrow 2^{20}-1$ changes $D_1 = \hat{L}_2[63:20]$ by $\pm 1$ mod $2^{44}$), and identically for $\hat{L}_1[19:0]$. Hence the non-wrapping `cmp #53` (`+-26`) checks in `ovf_ih_shared`/`ovf_emit11_shared`/`ovf_emit19_shared` accept 100% of same-bucket true collisions.
   - In `q_60 = (L_0[19:0] << 44) | (L_2[43:40] << 40) | (L_1[19:0] << 20) | L_2[19:0]`, matching $D_1 = L_2[63:20]$ cancels $L_2[43:40]$ identically. The remaining low 40 bits contribute a borrow of at most $1$ into bit 44, so $|(q_{60}(A) - q_{60}(B)) \bmod 2^{64}| \le 34 \cdot 2^{44} + 2^{40} < 37 \cdot 2^{44}$. Hence the 8-insn prefilter `((q_60_A - q_60_B + (37<<44)) mod 2^64) < (74<<44)` and the mod-$2^{20}$ `L_0[19:0]` check (`+-36`) reject **zero** true same-bucket collisions ($D_{\text{LAB},q} = 0$).
3. **Boundary-straddle set $S_{\text{lab}}$ and `D_LAB_SYM`:**
   - Two leaves with $x(Q_A) = x(Q_B)$ can land on opposite sides of a bin cut $B_j = j \cdot 2^c$ only if $T_k(v) \in [B_j - O_{\text{err},k}, B_j + E_{\text{err,hi}} + O_{\text{err},k})$, which contains at most $\lceil E_{\text{err,hi}} + O_{\text{err},k} \rceil + \lceil O_{\text{err},k} \rceil - 1 = \Delta_k$ integers per cut (exact: $16 + 11 - 1 = 26 = \Delta_2 = \Delta_1$ and $20 + 15 - 1 = 34 = \Delta_0$).
   - Across all $2^{44}$ cuts of $T_2$ ($\le 2^{192}$ residues each), $2^{108}$ cuts of $(T_2, T_1)$ ($\le 2^{128}$ each), and $2^{175}$ cuts of $(T_2, T_1, T_0)$ at $2^{17}$ ($\le 2^{64}$ each), the total bad residue set $\text{Bad}_{\text{lab}} \subset \mathbb{F}_p$ has cardinality at most $(26 + 26 + 8 \cdot 34) \cdot 2^{236} = 81 \cdot 2^{238} =: M_{\text{lab}}$. Padding $\text{Bad}_{\text{lab}}$ to a superset $S_{\text{lab}}$ of exact size $M_{\text{lab}}$ and applying Lemma 1(3) with $\varepsilon = 2^{-30}$ shows that the event
     $$E_{M, A, \text{good}} := \left\{\frac{N_E(M, A_{\text{aff}}; S_{\text{lab}})}{r - 1} \le (1 + 2^{-30})\frac{M_{\text{lab}}}{p} \le D_{\text{LAB,sym}} := \frac{1327105}{2^{32}}\right\}$$
     fails with probability at most $P_{M,A,\text{lab,fail}} = \frac{2}{2^{-60}(r - 1) M_{\text{lab}} / p} < 2^{-183.3399}$.
4. **Exact thickened-box cardinalities, pointwise bounds (`KB_HOME`, `KB_BUCKET`, `KB_145_PT`, `KB_168_PT`), and 2-wise affine pair bounds (`PAIRM_L2`, `KB_145`, `KB_168`):**
   - For any fixed bin $[a, b)$, $\hat{L}_k(Q) \in [a, b)$ forces $T_k(v) \in (a - O_{\text{err},k}, b + E_{\text{err,hi}} + O_{\text{err},k})$, which contains at most $(b - a) + \Delta_k$ integers. Setting $W_2 = 2^{20} + 26$, $W_1 = 2^{20} + 26$, $W_0 = 8(2^{17} + 34)$ (exact 8 disjoint strips of `HH_MASK`, dropping `L_0[63:62]` and `L_0[24]`), and $P_{192} = \lceil p / 2^{192} \rceil = 2^{64}$:
     - Every fixed Home $h = (D_1, D_2)$ has thickened preimage $|B_{\text{home}}(h)| \le B_{\text{home}} := W_2 W_1 \cdot 2^{64} P_{192}$ in $\mathbb{F}_p$;
     - Every fixed 8-strip bucket $b = (D_1, D_2, s)$ has thickened preimage $|B_{\text{thick}}(b)| \le B_{\text{bkt}} := W_2 W_1 W_0 P_{192}$ in $\mathbb{F}_p$.
   - **Fixed-bucket vs `exists-b` pointwise bounds (valid deterministically for EVERY $(M, A_{\text{aff}})$, `ycoin`, and carry via 2-to-1 curve pigeonhole):**
     For any fixed Home $h$ or fixed bucket $b$:
     $$\text{KB}_{\text{HOME}} = \frac{2 B_{\text{home}}}{r - 1}, \qquad \text{KB}_{\text{BUCKET}} = \text{KB}_{C132} = \frac{2 B_{\text{bkt}}}{r - 1}.$$
     For an arbitrary fixed point $Q_1$ (which may straddle a bin cut under carry variation), the event that **there exists** a bucket $b$ containing both $\hat{L}(Q_1)$ and $\hat{L}(Q_2)$ (resp. passing prefilter, resp. passing 3-channel match) constrains $T(Q_2) - T(Q_1)$ to the 12 fixed cosets $(c \cdot 2^{62} + b \cdot 2^{24}) \bmod 2^{64}$ on $T_0$ and intervals of width $\le 2 W_2, 2 W_1$ (or $105, 105$ for 3-channel match) on $T_2, T_1$, yielding unconditional `exists-b` pointwise bounds:
     $$\text{KB}_{\text{BUCKET,pt}} = \frac{2 \cdot 12 B_{\text{bkt}}}{r - 1} = 12\,\text{KB}_{\text{BUCKET}} < 2^{-127.4146}, \qquad \text{PAIRM\_MAX} = \text{KB}_{\text{BUCKET,pt}} + \frac{2}{r - 1},$$
     $$\text{KB}_{145,\text{pt}} = \frac{2 (2 W_2)(2 W_1)(12 \cdot 143) P_{192}}{r - 1} < 2^{-138.2551}, \qquad \text{KB}_{168,\text{pt}} = \frac{2 \cdot 105 \cdot 105 \cdot (12 \cdot 141) P_{192}}{r - 1} < 2^{-166.8470}.$$
   - **Exact 2-wise affine pair bounds (averaged over uniform $(M, A_{\text{aff}}) \in \mathbb{F}_p^* \times \mathbb{F}_p$):** For any two leaves $Q_1, Q_2$ with $x(Q_1) \ne x(Q_2)$, summing over all $2^{132}$ buckets $b = (D_1, D_2, s)$ using Lemma 1(2) yields:
     $$\Pr_{M, A_{\text{aff}}}\bigl[\exists b : Q_1, Q_2 \in b \mid x(Q_1) \ne x(Q_2)\bigr] \le \sum_{b \in \{0,1\}^{132}} \frac{|B_{\text{thick}}(b)|(|B_{\text{thick}}(b)| - 1)}{p(p - 1)} \le \frac{2^{132} B_{\text{bkt}}(B_{\text{bkt}} - 1)}{p(p - 1)} =: \text{KB}_{\text{bkt,pair}}.$$
     Adding $2/(r - 1)$ for $x(Q_1) = x(Q_2)$ yields **`PAIRM_L2 = 2/(r - 1) + KB_bkt_pair < 1.000619 * 2^{-132}`**. Identically, inside each fixed bucket $b$, for every $V_1 \in B_{\text{thick}}(b)$:
     - Passing the prefilter `+(37<<44) < (74<<44)` forces $|(T_0(V_2) - T_0(V_1)) \bmod 2^{20}| \le 37 + 34 = 71$ ($\le 143$ values per strip of width $2^{17} + 34 < 2^{20} - 143$, hence $\le 8 \cdot 143 = 1,144$ values of $T_0(V_2)$), giving
       $$\text{KB}_{145} = \frac{2}{r - 1} + \frac{2^{132} B_{\text{bkt}} (W_2 W_1 \cdot 1144 P_{192})}{p(p - 1)} < 2^{-141.8396}.$$
     - Passing the full 3-channel verifier (including exact 44-bit `x8` check on `HH_OVF` hits!) forces $|T_2(V_2) - T_2(V_1)| \le 26 + 26 = 52$ ($\le 105$), $|T_1(V_2) - T_1(V_1)| \le 52$ ($\le 105$), and $|(T_0(V_2) - T_0(V_1)) \bmod 2^{20}| \le 36 + 34 = 70$ ($\le 8 \cdot 141 = 1,128$ across the 8 fixed strips of $b$), giving
       $$\text{KB}_{168} = \frac{2}{r - 1} + \frac{2^{132} B_{\text{bkt}} (105 \cdot 105 \cdot 1128 P_{192})}{p(p - 1)} < 2^{-168.4315}.$$
   - **Deterministic fixed-difference-window + degree-4 fiber bounds for same-$Y$ pairs (proved in `success.md` Lemma L(1), holding for EVERY fixed $(X, M, A_{\text{aff}}) \in G_X \times \mathbb{F}_p^* \times \mathbb{F}_p$ with zero moving window and zero hash averaging):** Taking $d = (u_B - u_A) \bmod p = M(x(B(Y)) - x(A(Y))) \bmod p$ with $T(d) \equiv T(u_B) - T(u_A) + \eta \pmod{2^{192}}$ ($\eta \in \{-1, 0\}$, limb borrows $b_0, b_1 \in \{0, 1\}$, 12 fixed coset centers $(c \cdot 2^{62} + b \cdot 2^{24}) \bmod 2^{64}$) and inverting $M$ onto the degree-4 morphism $g(Y) = x(Y - P_2) - x(Y - P_1)$ ($P_1 \ne P_2$ on $G_X$, $|g^{-1}(c)| \le 4$ plus $2$ poles) gives
     $$\text{KB}_{\text{BUCKET,diff}} = \frac{4 \cdot 12 B_{\text{bkt}} + 2}{r - 1} < 2^{-126.4145}, \qquad \text{KB}_{145,\text{diff}} = \frac{4(4 W_2 W_1 \cdot 1728 P_{192}) + 2}{r - 1} < 2^{-137.2450}, \qquad \text{KB}_{168,\text{diff}} = \frac{4(106 \cdot 106 \cdot 1704 P_{192}) + 2}{r - 1} < 2^{-165.8094}. \qquad \square$$

---

## Lemma 4 (Exact Branchless P-256 Builders & Explicit `ZZ2_W2` Bank Layout, Zero Dirichlet Search)

1. `tbld_p256_lin` (`K6_32`/`K6_8`, `137/8`), `tbld_p256_sq_quad` (`SQ_0..2`, `241/8`), `tbld_sq_m0` (`SQ_M0`/`SQ_M1`, `25/8`), and `tbld_p256_sq_m2` (`SQ_M2`, `129/8`) are exact 16$\times$-unrolled branchless loops with zero drift (`SQ_M2` stores $2^{25}$ rows = $a_1$ per 2-GiB bank with zero step jumps; `SQ_M0`/`SQ_M1` store $2^{52}$ rows inside $a_0$/$b_0$ with zero step jumps).
2. `tbld_p256_z_torus` (`Z_0`/`Z_1`, `57/8`) and `tbld_p256_z2_u_torus` (`Z2_0`/`Z2_1`/`ZZ2_W2`, `169/8`) accumulate 320-bit fixed-point steps across at most $2^{39}$ rows/bank (drift $< 2^{39} \cdot 2^{-128} = 2^{-89}$ ULP, `DIRICHLET_SEARCH_BOUND = 0`). In `ZZ2_W2`, the 102-bit index $(z_{\text{hi}}[49:0], z^2_{\text{hi}}[51:0])$ puts $z^2_{\text{hi}}[37:0]$ as the 38-bit inner bank row index and $(x_7, z_{\text{hi}}[49:0], z^2_{\text{hi}}[51:38])$ as the bank selector, guaranteeing constant step per 16-TiB bank with zero mid-bank wraps. $\square$

---

## Lemma 5 (Metered Cold Fold Fixups Across All 49 Sites/Y: Explicit `ycoin` Cancellation, Two-Sided Signed Wrap, and Mod-$r$ Denominator)

**Statement.** Eliminating folds from `BWD_RPAIR`, `BWD_PAIR_EVAL`, `BWD_PAIR_TAIL`, and `P256_INC_BODY` leaves exactly **49** metered cold fold sites per $Y$ (`FIX_BATCH = 49 * CH = 51,380,224`):
1. `16 FWD_FP` (`LF_FOLD_POS` on $Q_0, \dots, Q_{15}$): positive carry $c \le 13$, so a cold wrap occurs iff clean $Q_h(x_Y) \in [C_0, 14 C_0)$ (exact width $13 C_0$); degree $\le 6$ in $x_Y \implies \le 12$ points on $E(\mathbb{F}_p)$ per residue $\implies$ weight $16 \cdot 12 \cdot 13 = 2,496$.
2. `16 FWD_FS` (`LF_FOLD_SIGNED` on $\rho$-blinded running products in `fwd`): `ycoin` draws $\rho$ uniformly from $[1, r)$ via 8-attempt `RNDR` **after** `ybank_seal`, independent of all $Y$ values, archive ordering, and schedule. Since $r < p$, each nonzero $\rho \in [1, r) \subset \mathbb{F}_p^*$ maps $\rho \mapsto \rho \cdot u \bmod p$ ($u \ne 0$) injectively into $\mathbb{F}_p^*$, so every residue in $\mathbb{F}_p^*$ is hit with probability **at most $1/(r - 1)$** (explicitly using denominator $r - 1$, not $p - 1$). Because `LF_FOLD_SIGNED` accepts $c \in \{-5, \dots, +4\}$ and can wrap on **either** end (`carry = +1` or `carry = -1`), its two-sided cold wrap window $[C_0, 5 C_0) \cup [p - 5 C_0, p)$ has total width $9 C_0 \le 10 C_0$ $\implies$ weight $16 \cdot 10 = 160$.
3. `16 QLOOP_FS` (`LF_FOLD_SIGNED` on $Q_h^{-1}$ unpacked in `bwd_qloop`): here the `ycoin` factor $\rho$ **cancels** in $Q_h^{-1}(x_Y)$, leaving a degree-6 rational function of $x_Y$ (at most $12$ points on $E(\mathbb{F}_p)$ per residue) with two-sided signed wrap width $\le 10 C_0$ $\implies$ weight $16 \cdot 12 \cdot 10 = 1,920$.
4. `1 BWD_END_FS` (at most 1 final fold of `inv_acc` per chunk $\le 1$ per $Y$): conservatively treated with degree $\le 6$ ($\le 12$ pts) and two-sided width $\le 10 C_0$ $\implies$ weight $1 \cdot 12 \cdot 10 = 120$.

Summing all 49 sites gives exact `_FIX_WEIGHT_Y = 2496 + 160 + 1920 + 120 = 4,696`, hence
$$\mathbb{E}[\text{fixups}/Y] \le \frac{4696 \cdot C_0}{r - 1}, \qquad E_{\text{fix}} = L_{\text{chain}} \cdot \mathbb{E}[\text{fixups}/Y] + \text{CHK} \cdot D_{\text{batch}} \cdot \text{FIX\_BATCH} \approx 0.573224 < 1,$$
$$\text{EF}_Q = \frac{E_{\text{fix}}}{\Delta_F - (34 + 256 \cdot 4 \cdot 31 \cdot 2) \text{FIX\_BATCH}} < 2^{-100.8028}, \qquad d_f = \text{SLF} \cdot q_{1p} (\text{EF}_Q + \text{CHK} \cdot D_{\text{batch}}) < 2^{-54.5835}.$$
Because `ychunk` enforces the stop threshold $\Delta_F - \text{guard}$ on its 128-bit cumulative meter (`YS[192..207]`) and every chunk adds at most $\text{FIX\_BATCH}$ fixups, the meter never overflows $\Delta_F = 2^{100}$ under any fabric schedule (with $256 \cdot 4 \cdot 31 \cdot 2 \cdot \text{FIX\_BATCH}$ explicitly reserved for tainted `yround` blocks in `PHIN_OVF4`). $\square$

---

## Lemma 6 (GF(32) `0x25` Pools, Monotone Cumulative `OVF_CHAIN_VISIT = 7`, and `OVF_CHAIN_PREFILT`)

1. Multiplication in $\mathbb{F}_{32} = \mathbb{F}_2[t]/(t^5 + t^2 + 1)$ (`0x25`) bijects cluster members across 512 pools (`pool_of_gen(32*c + m) = 16*m + ((u_c ^ gf32_mul(v_c, m)) & 15)`), invariant under archive routing $\sigma = (s_{\text{hi}}(Y) \ll 9) \mid (c' \mathbin{\&} 511)$, giving exact `GOOD_NODE_PAIRS`.
2. In `route.s:ovf_scan`, inserting the $m$-th record into an `HH_OVF` chain adds $w(1) = 0$, $w(2) = 7$, $w(m) = 6(m - 1) + 2$ ($m \ge 3$) instructions on prefilter misses, with exact cumulative sum $W_{\text{tot}}(m) = 3m(m - 1) + 2m - 3$ ($m \ge 2$) satisfying $W_{\text{tot}}(n + d) - W_{\text{tot}}(n) \le 7(dn + \binom{d}{2})$ for all $n \ge 0, d \ge 1$ (`OVF_CHAIN_VISIT = 7`).
3. On any `HH_OVF` chain visit between two overflowed records $(R_A, R_B)$, the cold verifier `ovf_emit11_shared`/`ovf_emit19_shared` (`OVF_VER = 26`, which checks exact 44-bit `x8` equality before the 3-channel check) runs **only** when the fast-path prefilter `+(37<<44) < (74<<44)` triggers. For a distinct-chain triple $\{Q_1, Q_2, Q_3\}$ in one `HH_INLINE` bucket $b$, whichever of the **3** unordered pairs loses `HH_INLINE` `CASP` to the remaining winner must pass the prefilter; taking the schedule-independent union bound over all $3$ possible losing pairs (each pair contributing $\le \text{PAIRM\_L2} \cdot \text{KB}_{145,\text{pt}}$ via pointwise $\text{KB}_{145,\text{pt}}$) gives $3 \cdot \text{\_WTRIPLES} \cdot \text{KB}_{145,\text{pt}} \cdot \text{PAIRM\_L2}$. Symmetrically, for a distinct-chain quadruple $\{Q_1, Q_2, Q_3, Q_4\}$ partitioned into two sibling `HH_INLINE` buckets $(b_1, b_2)$ sharing `x10` (3 pairings of the 4 leaves into two pairs, and $2 \times 2 = 4$ possible choices of the losing record from each pair, hence $3 \cdot 4 = 12$ possible losing pairs across $(b_1, b_2)$), taking the schedule-independent union bound over all **12** losing pairs gives $12 \cdot \text{\_WQUADS} \cdot \text{PAIRM\_L2} \cdot \text{\_SIBS} \cdot \text{KB}_{C132} \cdot \text{KB}_{145,\text{pt}}$. Summing yields `OVF_CHAIN_PREFILT = 3*_WTRIPLES*KB_145_PT*PAIRM_L2 + _T3_SAME + 12*_WQUADS*PAIRM_L2*_SIBS*KB_C132*KB_145_PT + _T4_SAME`, billed at full `OVF_VER = 26` in Row 16. $\square$
