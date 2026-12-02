# P-256 ECDLP: Single-Machine 64-Bit AArch64 Plain 64-Adding Distinguished-Points Pollard's Rho (`time_log2 = 127.682859`)

## 1. Target, Machine Model, and Claim Summary

We solve the unrestricted NIST P-256 (`secp256r1`) elliptic-curve discrete logarithm problem defined in `tracks/p256-ecdlp/target-profile.json`:
- Prime field modulus: $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$ (`ffffffff00000001000000000000000000000000ffffffffffffffffffffffff`).
- Curve equation: $E/\mathbb{F}_p: y^2 = x^3 + a x + b$ with $a = p - 3$ (`-3 mod p`) and $b = \text{0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b}$.
- Prime subgroup order: $r = \text{0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551}$ (cofactor $1$).
- Base point $P = (G_x, G_y)$ as fixed in `target-profile.json`.
- Input: $Q = [x]P$ for $x$ sampled uniformly from $\{0, 1, \dots, r-1\}$ (with $x = 0$ when $Q = \mathcal{O}$).

Under `tracks/classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md` ($C = 1{,}000$ scalar AArch64 instructions per target-group-operation equivalent, single cold attack with no amortization across future targets):
- **Machine model**: A single standard baseline ARMv8-A 64-bit scalar processor using only general-purpose integer registers (`x0`–`x17`, `x19`–`x30`, `sp`) and standard 64-bit virtual memory addressing. No SIMD/NEON, no crypto extensions, no `LS64`, no `DC ZVA`, and no $>64$-bit memory space are used.
- **Deterministic worst-case computation**: Every execution path (across all inputs and all algorithm coin outcomes, with zero unbounded retry loops) executes at most
  $$I_{\text{total}} = 273{,}130{,}605{,}768{,}543{,}853{,}479{,}377{,}959{,}124{,}907{,}963{,}920{,}140$$
  baseline ARMv8-A scalar instructions, corresponding to
  $$W_{\text{total}} = \frac{I_{\text{total}}}{1{,}000} \approx 2.73130606 \times 10^{38} < 2^{127.682859}$$
  target-group-operation equivalents (`time_log2 = 127682859/1000000 = 127.682859`).
- **Preprocessing**: At most $10^{12}$ instructions ($W_{\text{pre}} = 10^9 < 2^{29.897353}$ units), included in $W_{\text{total}}$.
- **Peak memory**: At most $206{,}165{,}086{,}208$ bytes ($\approx 192.01\text{ GiB} < 2^{37.585010}$ bytes). Every pointer, array index, and radix-sort bucket counter fits natively in a single 64-bit general-purpose register.
- **Nonuniform advice**: $0$ bytes (`nonuniform_advice_log2_bytes = 0`, i.e., $\le 2^0$ bytes).
- **Success probability**: Under the single disclosed standard Teske $K = 64$-adding random-mapping heuristic (Section 5), the algorithm recovers $x$ with probability at least $0.409439 > 0.39$.

---

## 2. Algorithm Specification (Strictly Bounded Across All Execution Paths)

The attack is a **plain, history-free** $K = 64$-adding Distinguished-Points Pollard's rho walk (with **no negation map**, **no fruitless 2-cycles**, and **no escape mechanism**), running $B = 4096$ parallel chains batched via Montgomery's inversion trick in Montgomery field representation.

### 2.1 Parameters and Hard Deterministic Caps
- Addend table size: $K = 64$.
- Parallel chains (batch size): $B = 4096$.
- Collision-phase batch steps per chain:
  $$L_{\text{col}} = 86{,}016{,}186{,}051{,}247{,}577{,}697{,}381{,}089{,}453{,}276{,}915, \quad N_{\text{col}} = B \cdot L_{\text{col}}.$$
- Distinguished-point (DP) predicate: on the Montgomery $x$-coordinate $\tilde{x} = x \cdot 2^{256} \bmod p$,
  $$X \in \mathcal{D} \iff \tilde{x}(X) < 2^{156} \quad (\text{top 100 bits of } \tilde{x} \text{ equal } 0),$$
  giving density $\theta \approx 2^{-100}$ (proven tight in Section 5.1).
- Flush window: $\Delta_{\text{flush}} = 20 \cdot 2^{100} = 25{,}353{,}012{,}004{,}564{,}588{,}029{,}934{,}064{,}107{,}520$ batch steps per chain.
- Total deterministic batch steps per chain:
  $$L_{\text{total}} = L_{\text{col}} + \Delta_{\text{flush}} = 86{,}041{,}539{,}063{,}252{,}142{,}285{,}411{,}023{,}517{,}384{,}435, \quad N_{\text{total}} = B \cdot L_{\text{total}}.$$
- Step selector: $s(X) = (\tilde{x}_0 \oplus \tilde{y}_0) \bmod 64$, using only the lowest 6 bits of the Montgomery coordinates $\tilde{x}$ and $\tilde{y}$ (disjoint from the top 100 DP bits, and breaking $+X/-X$ symmetry).
- Hard deterministic runtime/storage caps (zero unbounded retry loops anywhere):
  - Maximum DPs recorded (and maximum DP restarts): $S_{\text{max}} = 2^{30}$. If `dp_count == S_max`, the batch loop terminates immediately.
  - Maximum exceptional additions ($\Delta x = 0$): $E_{\text{cap}} = 64$. If `exc_count == E_cap`, the batch loop terminates immediately.
  - Maximum rejection-sampling draws per uniform scalar in $\mathbb{Z}_r$: $64$ independent 256-bit draws (immediately abort if exceeded).
  - Single-draw finite-point construction `SampleFinitePoint()` (Section 2.2): **0 retries** on $[u]P + [v]Q = \mathcal{O}$ (immediate solve & halt if $v \ne 0$; immediate abort if $v = 0$).

### 2.2 Strictly Bounded Point Construction (`SampleFinitePoint`)
After verifying $Q \notin \{\mathcal{O}, P, -P\}$ in Phase 1, the precomputed sum $P Q = P + Q$ is a finite affine point $\ne \mathcal{O}$. Every addend $R_s$, initial chain start $X_{i,0}$, DP restart, and exceptional $\mathcal{O}$-hit restart is constructed by a single call to `SampleFinitePoint()` with **zero retry loops**:
1. Sample $u \in \{0, \dots, r-1\}$ by taking at most $64$ independent 256-bit draws; if all $64$ draws are $\ge r$, immediately **abort** (return failure).
2. Sample $v \in \{0, \dots, r-1\}$ by taking at most $64$ independent 256-bit draws; if all $64$ draws are $\ge r$, immediately **abort** (return failure).
3. Compute $Y = [u]P + [v]Q$ via complete affine Shamir simultaneous double-and-add scanning bits $255$ down to $0$ of $(u, v)$ using $\{P, Q, PQ\}$ (at most $256$ complete affine doublings $+ 256$ complete affine additions $= 512$ complete affine group operations, handling intermediate $\mathcal{O}$, equal-$x$ doubling, and inverse cancellation explicitly via an `is_infinity` boolean flag).
4. **Identity-point rule (zero retries)**:
   - If $Y = \mathcal{O}$ and $v \ne 0$: then $u + v x \equiv 0 \pmod r$, so compute $x_{\text{cand}} = (-u \cdot v^{-1}) \bmod r$ via Fermat inversion mod $r$, verify $[x_{\text{cand}}]P \stackrel{?}{=} Q$, emit the canonical 64-hex-character JSON output, and **halt immediately with success**.
   - If $Y = \mathcal{O}$ and $v = 0$ (which happens iff $u = v = 0$, probability $1/r^2$): **abort immediately** (return failure).
   - Otherwise $Y$ is guaranteed a finite affine point $\ne \mathcal{O}$; convert $(x_Y, y_Y)$ to Montgomery form and return $(Y, u, v)$.

Because `SampleFinitePoint()` never retries on $Y = \mathcal{O}$, **every point entering `addends[64]` and `states[B]` is guaranteed finite ($\ne \mathcal{O}$)**, and the total number of calls across the entire execution is strictly bounded by $K + B + S_{\text{max}} + E_{\text{cap}} = 1{,}073{,}746{,}048$.

### 2.3 Execution Phases

1. **Input validation and setup (preprocessing)**:
   - Decode $Q$ canonically per `target-profile.json`. If $Q = \mathcal{O}$ (`null`), output $x = 0$ and halt.
   - Verify $0 \le x_Q, y_Q < p$, $y_Q^2 \equiv x_Q^3 - 3 x_Q + b \pmod p$, and $[r]Q = \mathcal{O}$.
   - If $Q = P$, output $x = 1$ and halt. If $Q = -P$ ($x_Q = G_x, y_Q = p - G_y$), output $x = r - 1$ and halt.
   - Compute $PQ = P + Q$ via complete affine addition (guaranteed $\ne \mathcal{O}$).
   - Call `SampleFinitePoint()` $K = 64$ times to populate `addends[64]` and `(a_tab[64], b_tab[64])`.
   - Call `SampleFinitePoint()` $B = 4096$ times to populate `states[B]` and `chain_starts[B]`, and zero-initialize the `B * 64` 128-bit counters `counters[B][64]`.

2. **Main batched walk loop ($L_{\text{total}}$ iterations)**:
   Each iteration calls `batch_step_p256(&ctx)` (provided verbatim in `batch_step_p256.s`, SHA-256 `787198ab09c76b8f21c8aa25af236f9da9fb0d47a9882314e989d271c112eedd`, and reproduced byte-for-byte inside `experiment.py`):
   - Selects $s_i = (\tilde{x}_i[0] \oplus \tilde{y}_i[0]) \bmod 64$ for each chain $i \in \{0, \dots, B-1\}$ and computes $\Delta x_i = \tilde{x}(R_{s_i}) - \tilde{x}_i \bmod p$.
   - If any $\Delta x_i = 0$ (cold branch `L_fwd0_exc` / `L_fwd_exc`), records chain index $i$ in `ctx.exc_hits`, sets bit 63 of `step_idx[i]`, and substitutes $\tilde{1} = 2^{256} \bmod p$ into `dx_buf[i]` so the batch product stays nonzero.
   - Computes prefix products $P_i = \prod_{j=0}^i \Delta x_j$ in Montgomery form, inverts $P_{B-1}^{-1}$ once via Fermat's little theorem ($u^{p-2} \bmod p$), and sweeps backward to update every non-exceptional chain $i$ via incomplete affine addition $X_i \leftarrow X_i + R_{s_i}$.
   - Increments the 128-bit counter `counters[i][s_i]` by $1$. Because every chain takes at most $L_{\text{total}} < 2^{117} \ll 2^{128}$ total steps, a 128-bit counter can **never** overflow.
   - Checks the DP predicate `orr x12, x3, x2, lsr #28; cbz x12, ...`; on a hit, appends $i$ to `ctx.dp_hits`.
   - After `batch_step_p256` returns, the outer loop inspects `ctx.dp_hit_count` and `ctx.exc_hit_count`:
     - **Cold DP handler** (at most $S_{\text{max}} = 2^{30}$ invocations): if `dp_count == S_max`, terminate the batch loop immediately; otherwise flush the 64 128-bit counters into
       $$u_{\text{end}} = \left(u_{\text{start}} + \sum_{s=0}^{63} \text{cnt}[s]\cdot a_s\right) \bmod r, \quad v_{\text{end}} = \left(v_{\text{start}} + \sum_{s=0}^{63} \text{cnt}[s]\cdot b_s\right) \bmod r,$$
       append the 96-byte record $(\tilde{x}_{\text{mont}}, u_{\text{end}}, v_{\text{end}})$ to `dp_table[dp_count++]`, zero `counters[i][0..63]`, and replace chain $i$ via a single call to `SampleFinitePoint()`.
     - **Cold exceptional handler** (at most $E_{\text{cap}} = 64$ invocations): if `exc_count == E_cap`, terminate the batch loop immediately; otherwise increment `exc_count`, compute $X_i + R_{s_i}$ with complete affine doubling/addition, and increment `counters[i][s_i]`. If the result is $\mathcal{O}$, flush counters to $(u_{\text{end}}, v_{\text{end}}) \bmod r$: if $v_{\text{end}} \ne 0$, verify $x = (-u_{\text{end}} v_{\text{end}}^{-1}) \bmod r$ via $[x]P \stackrel{?}{=} Q$, output and halt; if $v_{\text{end}} = 0$, re-initialize chain $i$ via one call to `SampleFinitePoint()` and zero `counters[i][0..63]`. If the result is finite and lies in $\mathcal{D}$, route it through the DP handler (counted against $S_{\text{max}}$).

3. **Deterministic radix sort and full worst-case adjacent recovery scan**:
   - Run 16 passes of 16-bit LSD radix sort over the $n \le S_{\text{max}} = 2^{30}$ 96-byte records in `dp_table`, keying on all 256 bits of $\tilde{x}_{\text{mont}}$ (ping-ponging with `dp_scratch[S_max]`).
   - Scan every adjacent pair $j \in \{0, \dots, n-2\}$ in sorted order. Whenever $\tilde{x}_j = \tilde{x}_{j+1}$, test both signed recovery identities:
     - If $v_j \not\equiv v_{j+1} \pmod r$: $x_+ = (u_j - u_{j+1})(v_{j+1} - v_j)^{-1} \bmod r$; verify $[x_+]P \stackrel{?}{=} Q$.
     - If $v_j + v_{j+1} \not\equiv 0 \pmod r$: $x_- = -(u_j + u_{j+1})(v_j + v_{j+1})^{-1} \bmod r$; verify $[x_-]P \stackrel{?}{=} Q$.
   - On the first verified scalar ($[x]P = Q$), emit its canonical 64-hex-character JSON encoding and halt.

---

## 3. Correctness of P-256 4×64-Bit Montgomery Arithmetic in `batch_step_p256.s`

Let $R = 2^{256}$. For NIST P-256, $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$ satisfies $p \equiv -1 \pmod{2^{64}}$, so $\mu = -p^{-1} \bmod 2^{64} = 1$.

### 3.1 Exact 32-Instruction 4-Step Montgomery Reduction
Given any 512-bit product $T = T_{\text{lo}} + T_{\text{hi}} \cdot 2^{256}$ with $0 \le T \le (p-1)^2$, write $V_0 = T_{\text{lo}} \in [0, 2^{256}-1]$. For each step $k = 0, 1, 2, 3$, let $s_0 = V_k \bmod 2^{64}$ and define $V_{k+1} = (V_k + s_0 \cdot p) / 2^{64}$. Since $s_0 \cdot p = -s_0 + s_0 \cdot 2^{96} + s_0 \cdot (2^{256} - 2^{224} + 2^{192})$, adding $-s_0$ cancels the low 64-bit limb of $V_k$ identically to $0$, leaving:
$$V_{k+1} = \lfloor V_k / 2^{64} \rfloor + s_0 \cdot 2^{32} + s_0 \cdot (2^{192} - 2^{160} + 2^{128}).$$
With $x_{\text{lo}} = (s_0 \ll 32) \bmod 2^{64}$ and $x_{\text{hi}} = s_0 \gg 32$:
- $s_0 \cdot 2^{32} = x_{\text{lo}} + x_{\text{hi}} \cdot 2^{64}$;
- $s_0 \cdot (2^{64} - 2^{32} + 1) = d_2 + d_3 \cdot 2^{64}$, computed in 2 instructions (`subs d2, s0, x_lo; sbc d3, s0, x_hi`) with $0 \le d_2 + d_3 \cdot 2^{64} < 2^{128}$ and $d_3 \le 2^{64} - 2^{32}$.
- Adding $(x_{\text{lo}}, x_{\text{hi}}, d_2, d_3)$ into $(s_1, s_2, s_3, 0)$ takes 4 instructions (`adds`, `adcs`, `adcs`, `adc`). Because $d_3 \le 2^{64} - 2^{32}$, `d3 + carry` is strictly $< 2^{64}$ (**zero carry-out possible**), and by induction $V_{k+1} < (2^{256} + (2^{64}-1)p)/2^{64} = p + (2^{256}-p)/2^{64} < p + 2^{160} < 2^{256}$.

Thus 4 reduction steps take **32 instructions**. Adding $V_4 + T_{\text{hi}}$ (`5` instructions) yields $(T + m \cdot p)/2^{256} < 2p$, so one branchless conditional subtraction of $p$ (`9` instructions using pinned `x24 = -1`, `x25 = p1`, `p2 = 0`, `x26 = p3`) always returns the canonical residue in $[0, p-1]$.

### 3.2 Exact Instruction Counts of Core Field Operations (Inlined, Canonical $[0, p-1]$)
- **`fp_mul_p256`**: $63$ (4×4 $\to$ 8-limb schoolbook) $+ 32$ (4-step Montgomery reduction) $+ 5$ ($V_4 + T_{\text{hi}}$) $+ 9$ (conditional $-p$) = **109 instructions**.
- **`fp_sqr_p256`**: $44$ (6 off-diagonal products, double, 4 diagonal squares) $+ 46$ (same reduction) = **90 instructions**.
- **`fp_sub_p256`**: 4-limb subtract (`subs`/`sbcs`×3) + borrow mask (`sbc t0, xzr, xzr`) + mask `p1, p3` (`and`×2) + conditional add `p` (`adds`/`adcs`/`adcs`/`adc`) = **11 instructions**.
- **`L_fp_inv_p256`**: Fermat addition chain for $p - 2$ (`255` squarings $+ 12$ multiplications), verified directly by `ScalarAArch64Sim` at **24,871 instructions** exact.

---

## 4. Complete Deterministic Worst-Case Instruction and Memory Ledger

### 4.1 Hot Batch Step (`batch_step_p256.s`) — Exact Instruction Count
Every instruction of `batch_step_p256.s` (`1,565` static instructions, SHA-256 `787198ab09c76b8f21c8aa25af236f9da9fb0d47a9882314e989d271c112eedd`) is audited and simulated by `ScalarAArch64Sim` inside `experiment.py` (and assembled with `clang -target aarch64-linux-gnu -march=armv8-a -c` and executed natively on ARM64):
- **Forward sweep per chain ($i \ge 1$)**: `3` (load `X_i, Y_i[0]`) + `4` (`s`, store `s`, `&addends[s]`) + `2` (load `Rx_s`) + `11` (`dx_i = Rx_s - X_i`) + `4` (`dx_i == 0` check) + `2` (store `dx_i`) + `109` (`P_i = P_{i-1} * dx_i`) + `2` (store `P_i`) + `3` (ptr advance & loop) = **140 instructions**.
- **Backward sweep per chain ($i \ge 1$)**: `2` (save `inv`) + `3` (load `P_{i-1}`) + `109` (`inv_dx = inv * P_{i-1}`) + `8` (load `s`, exc check, `&addends[s]`, `Ry_s`, `Y_i`) + `7` (exact 128-bit `counters[i][s]++`) + `11` (`dy`) + `109` (`lam`) + `2` (save `lam`) + `90` (`lam^2`) + `27` (`x3 = lam^2 - X_i - Rx_s`) + `144` (`y3`, store `x3, y3`, 3-inst DP check) + `117` (`inv_next = inv * dx_i`, loop) = **629 instructions**.
- **Per-chain cost ($i \ge 1$)**: $C_{\text{per}} = 140 + 629 = \mathbf{769}$ **instructions**.
- **Fixed per-batch cost** ($i = 0$ forward/backward + `L_fp_inv_p256` (`24,871`) + prologue/epilogue): verified by `ScalarAArch64Sim` across $B \in \{4, 8, 12\}$ as $C_{\text{const}} = \mathbf{24{,}570}$ **instructions** ($\text{Ir}(4) = 27{,}646$, $\text{Ir}(8) = 30{,}722$, $\text{Ir}(12) = 33{,}798$).
- **Exact clean dynamic count at $B = 4096$**: $\text{Ir}_{\text{batch}}(4096) = 24{,}570 + 4096 \times 769 = \mathbf{3{,}174{,}394}$ **instructions**.
- **Outer batch loop control**: `mov x0, x19` (1), `bl batch_step_p256` (1), `ldr` + `cbnz` on `dp_hit_count` (2), `ldr` + `cbnz` on `exc_hit_count` (2), 128-bit `L_total` decrement + zero test + branch (`subs`, `sbcs`, `orr`, `cbnz`, 4) = **10 instructions/batch**.
- Effective hot cost per P-256 group addition: $(3{,}174{,}394 + 10) / 4096 = \mathbf{775.0009765625}$ scalar ARMv8-A instructions.

### 4.2 Non-Hot Work (All Paths Strictly Bounded, Zero Retry Loops, Zero Rarity Assumptions)
Each complete affine elliptic-curve operation uses at most $1$ `L_fp_inv_p256` (`24,871` insts) $+ \le 3$ `fp_mul` (`327`) $+ \le 2$ `fp_sqr` (`180`) $+ \le 6$ `fp_add/sub` (`120`) $+ \le 1{,}000$ branch/infinity/load/store overhead $< 27{,}000$ instructions. Hence a 256-bit Shamir multiplication $[u]P + [v]Q$ or single scalar multiplication $[x]P$ ($\le 512$ complete affine ops) takes $< 13{,}824{,}000$ instructions, so one `SampleFinitePoint()` call (128 coin draws $\le 5{,}120$ + Shamir $< 13.83 \times 10^6$ + Montgomery conversion `218`) takes $< 14 \times 10^6 < \mathbf{20{,}000{,}000}$ instructions.

1. **Preprocessing (`inst_preprocessing`)**: Canonical input decode, on-curve & $[r]Q = \mathcal{O}$ check, $Q \in \{\mathcal{O}, P, -P\}$ check, $PQ = P + Q$, $K = 64$ addends + $B = 4096$ initial starts via single-draw `SampleFinitePoint()` ($4{,}160 \times 1.4 \times 10^7 < 5.9 \times 10^{10}$), and zeroing hot buffers ($< 2^{24}$). Charged deterministically at **$10^{12}$ instructions**.
2. **Cold DP-hit handling (`inst_dp_cold_total`, capped at $S_{\text{max}} = 2^{30}$)**: Per DP hit: 7-inst cold stub + dispatch ($\le 50$) + flushing 64 128-bit counters mod $r$ ($< 10^5$) + zeroing 64 counters (`128`) + appending 96-byte record (`40`) + one zero-retry `SampleFinitePoint()` call ($< 1.4 \times 10^7$). Charged at **$20{,}000{,}000$ instructions/DP** $\implies 2^{30} \times 2 \times 10^7 = 2.147483648 \times 10^{16}$ instructions.
3. **Cold exceptional additions (`inst_exc_cold_total`, capped at $E_{\text{cap}} = 64$)**: Per hit: $\le 16$-inst stub + complete affine add/double ($< 27{,}000$) + counter update + either immediate $\mathcal{O}$-hit recovery or one zero-retry `SampleFinitePoint()` call ($< 1.4 \times 10^7$). Charged at **$20{,}000{,}000$ instructions/hit** $\implies 1.28 \times 10^9$ instructions.
4. **Immediate identity-start solve (`inst_lucky_solve`)**: Executed at most once (since it halts immediately on $Y = \mathcal{O}, v \ne 0$): 1 Fermat mod-$r$ inversion ($< 2 \times 10^5$) + 1 verification $[x]P = Q$ ($< 1.4 \times 10^7$). Charged at **$20{,}000{,}000$ instructions**.
5. **Deterministic 16-pass 16-bit LSD radix sort (`inst_radix_sort`)**: Over $n \le S_{\text{max}} = 2^{30}$ 96-byte records. Every bucket count ($\le 2^{30}$) and byte offset ($< 2^{37}$) fits natively in a 64-bit register (`idx * 96 = (idx << 6) + (idx << 5)`). Per pass: clear $65{,}536$ 64-bit buckets (`98,304`), count sub-pass (`9` insts/rec), prefix sum (`393,216`), scatter copying 96 bytes via 6 `ldp` + 6 `stp` (`24` insts/rec) $= 33 n + 491{,}520 < 100 S_{\text{max}} + 10^6$. Over 16 passes: $16(100 S_{\text{max}} + 10^6) = 1.7180029184 \times 10^{12}$ instructions.
6. **Worst-case adjacent scan & dual-sign recovery (`inst_scan_and_recovery`)**: With **zero** rarity assumption on equal-`x` adjacencies, we charge **every single one** of the up to $S_{\text{max}} = 2^{30}$ adjacent pairs at the full worst-case cost of loading both 96-byte records, comparing $\tilde{x}$, running both signed Fermat inversions mod $r$ ($< 3 \times 10^5$), and verifying both candidates via $[x_{\pm}]P \stackrel{?}{=} Q$ ($< 2.8 \times 10^7$). Charged at **$40{,}000{,}000$ instructions/pair** $\implies 2^{30} \times 4 \times 10^7 = 4.294967296 \times 10^{16}$ instructions.
7. **Output formatting (`inst_output`)**: **$10^6$ instructions**.

### 4.3 Summary Table
| Component | Deterministic Upper Bound (Instructions) | Share of Total |
| --- | ---: | ---: |
| Preprocessing & setup | $1{,}000{,}000{,}000{,}000$ | $< 10^{-29}$ |
| Hot batched walk ($L_{\text{total}} \times 3{,}174{,}404$) | $273{,}130{,}605{,}768{,}543{,}853{,}479{,}377{,}894{,}697{,}679{,}220{,}001{,}740$ | $> 99.99999999\%$ |
| Cold DP handling & restarts ($\le 2^{30}$) | $21{,}474{,}836{,}480{,}000{,}000$ | $< 10^{-25}$ |
| Cold exceptional additions ($\le 64$) | $1{,}280{,}000{,}000$ | $< 10^{-32}$ |
| Immediate identity-start solve ($\le 1$) | $20{,}000{,}000$ | $< 10^{-33}$ |
| 16-pass 16-bit radix sort ($\le 2^{30}$) | $1{,}718{,}002{,}918{,}400$ | $< 10^{-29}$ |
| Worst-case full dual-sign scan ($\le 2^{30}$) | $42{,}949{,}672{,}960{,}000{,}000$ | $< 10^{-24}$ |
| Canonical JSON output | $1{,}000{,}000$ | $< 10^{-35}$ |
| **Total instructions ($I_{\text{total}}$)** | **$273{,}130{,}605{,}768{,}543{,}853{,}479{,}377{,}959{,}124{,}907{,}963{,}920{,}140$** | **$100\%$** |
| **Total units ($W_{\text{total}} = I_{\text{total}} / 1{,}000$)** | **$2.7313060576854386 \times 10^{38}$** | **$\log_2 W < 127.682859$** |

### 4.4 Peak Memory Layout (Native 64-Bit Address Space)
- `dp_table[2^30]` + `dp_scratch[2^30]` (96 bytes/record): $206{,}158{,}430{,}208$ bytes ($\approx 192.00\text{ GiB}$).
- Radix bucket count/offset array ($65{,}536 \times 8$ bytes): $524{,}288$ bytes.
- Hot batch buffers for $B = 4096$, $K = 64$: `states` ($262{,}144$) + `addends` ($4{,}096$) + `dx_buf` ($131{,}072$) + `prod_buf` ($131{,}072$) + `step_idx` ($32{,}768$) + `counters` ($4{,}194{,}304$) + `chain_starts` ($262{,}144$) + `dp_hits`/`exc_hits` ($65{,}536$) = $5{,}083{,}136$ bytes.
- Code (`batch_step_p256.s` $\approx 6.3\text{ KiB}$ + cold/sort handlers) + `PQ` (`64` bytes) + stack + randomness scratch: $\le 1{,}048{,}576$ bytes ($1\text{ MiB}$).
- **Peak total memory**: $206{,}165{,}086{,}208$ bytes $< 2^{37.585010}$ bytes.

---

## 5. Success Probability Analysis and Disclosed Heuristic

### 5.1 Rigorous DP Set Density Bound (No Heuristic Needed)
The DP set $\mathcal{D} = \{ X \in E(\mathbb{F}_p) \setminus \{\mathcal{O}\} : \tilde{x}(X) < 2^{156} \}$ corresponds to $x \equiv R^{-1} t \pmod p$ for $t \in \{0, \dots, 2^{156}-1\}$. By standard Fourier completion (Pólya–Vinogradov) combined with Weil's character-sum bound for genus-1 curves over $\mathbb{F}_p$,
$$\left| |\mathcal{D}| - 2^{156} \right| \le 2\sqrt{p}\ln p < 2^{137},$$
so $\theta = |\mathcal{D}| / r \in \bigl[2^{-100}(1 - 2^{-18}),\; 2^{-100}(1 + 2^{-18})\bigr]$.

### 5.2 Disclosed Heuristic (Single Standard Premise)
- **Disclosed heuristic**: On production NIST P-256, the plain, history-free $K = 64$-adding walk $X \mapsto X + R_{(\tilde{x}_0 \oplus \tilde{y}_0) \bmod 64}$ with independently sampled uniform addends $R_s = [a_s]P + [b_s]Q$ behaves as a random mapping on $G$ with Teske's $(K-1)/K = 63/64$ effective collision rate, and the top-100-bit Montgomery-$x$ DP membership $\mathbf{1}[X \in \mathcal{D}]$ acts as an independent Bernoulli($\theta$) indicator on distinct newly visited points.
- **Support**: Classical birthday/random-mapping theory (Harris 1960; Flajolet–Odlyzko 1990), parallel distinguished-points analysis (van Oorschot–Wiener 1999), Teske's analysis of $r$-adding walks (Teske 1998, 2001) giving $\gamma_{64} \approx \sqrt{64/63} \approx 1.0079$, and our finite multi-step verification in `experiment.py`.
- **Limitations and extrapolation**: Finite experiments at $r = 10{,}193$ validate the mechanics and zero-retry recovery logic only at that scale; they do not prove the absence of unforeseen algebraic correlations on NIST P-256 at $r \approx 2^{256}$. While all instruction and memory bounds in Section 4 are 100% deterministic and unconditional across every execution path, the $\ge 0.39$ production success bound relies on this standard disclosed heuristic.

### 5.3 Complete Probabilistic Bound
For challenges $Q \in \{\mathcal{O}, P, -P\}$, the algorithm succeeds deterministically with probability $1$. For all remaining uniform challenges $x \in \{2, \dots, r-2\}$, under the disclosed heuristic:
1. **First collision within the collision phase ($N_{\text{col}} = B L_{\text{col}}$ steps)**:
   $$\Pr[\text{first collision at step } t^* \le N_{\text{col}}] \ge 1 - \exp\left(-\frac{63}{64}\cdot \frac{N_{\text{col}}(N_{\text{col}}-1)}{2r}\right) > 0.41.$$
2. **Cross-chain vs. same-chain self-collision**:
   $$\delta_{\text{self}} = \frac{1}{B} + \frac{1}{B^2} + \frac{B^4}{2r} < 0.0002443.$$
3. **Flush-window DP detection ($\Delta_{\text{flush}} = 20 \cdot 2^{100}$)**:
   Any second collision across all $B$ chains during the $B \cdot \Delta_{\text{flush}}$ flush steps occurs with probability at most $\delta_{\text{2nd}} = B \Delta_{\text{flush}} N_{\text{total}} / r < 0.0003161$. Conditioned on no second collision during the flush window, failing to hit a DP in $\Delta_{\text{flush}}$ distinct steps has probability at most $\delta_{\text{noDP}} = (1 - \theta_{\min})^{\Delta_{\text{flush}}} \le \exp(-20(1 - 2^{-18})) < 10^{-8}$.
4. **DP table overflow ($S_{\text{max}} = 2^{30}$)**:
   Conditioned on no second collision before detection, DP hits prior to detection are stochastically dominated by $1 + \text{Binomial}(N_{\text{total}}, \theta_{\max})$ with mean $\mu_{\text{DP}} \approx 2.78 \times 10^8$. By the multiplicative Chernoff bound on this genuine Binomial distribution, $\delta_{\text{overflow}} < e^{-2 \times 10^8} \ll 10^{-12}$.
5. **Exceptional additions cap ($E_{\text{cap}} = 64$)**:
   By Markov's inequality, $\delta_{\text{exc}} \le 65 N_{\text{total}} / (64 r) < 2^{-126}$.
6. **Nonzero recovery denominator (exact)**:
   For any collision between distinct trails with independent starts, $v_1' - v_2' \bmod r$ is exactly uniform on $\mathbb{Z}_r$, giving $\delta_{\text{denom}} = 1/r < 2^{-255}$.
7. **Zero-retry `SampleFinitePoint()` aborts (exact)**:
   - Hitting $Y = \mathcal{O}$ with $v \ne 0$ **succeeds immediately** (zero loss).
   - Hitting $Y = \mathcal{O}$ with $v = 0$ (i.e., $u = v = 0$) across at most $M = K + B + S_{\text{max}} + E_{\text{cap}} = 1{,}073{,}746{,}048$ calls has union-bound probability $\delta_{\text{zero-pair}} \le M / r^2 < 8.01 \times 10^{-146} < 2^{-480}$.
   - Scalar rejection sampling (64 draws per scalar across $\le 2M$ scalars): $\delta_{\text{coins}} \le 2M (2^{-31})^{64} < 2^{-1950} < 10^{-12}$.

Combining all failure events by the union bound:
$$\Pr[\text{success}] \ge 0.41 - \delta_{\text{self}} - \delta_{\text{2nd}} - \delta_{\text{noDP}} - \delta_{\text{overflow}} - \delta_{\text{exc}} - \delta_{\text{denom}} - \delta_{\text{zero-pair}} - \delta_{\text{coins}} > 0.41 - 0.0005603 > \mathbf{0.409439} > 0.39.$$

---

## 6. Self-Contained Finite Evidence (`experiment.py` and `batch_step_p256.s`)

`experiment.py` uses Python's standard library only and deterministically constructs the exact byte-for-byte `batch_step_p256.s` text (asserted via SHA-256 `787198ab09c76b8f21c8aa25af236f9da9fb0d47a9882314e989d271c112eedd`, and cross-checked against the sibling file when present locally) so that single-file execution in the isolated Docker runner requires zero external file reads. It verifies:
1. **Static & dynamic ARMv8-A audit**: Audits all 1,565 instructions, measures `L_fp_inv_p256` (`24,871` exact), verifies bit-for-bit P-256 output across $B \in \{4, 8, 12\}$ confirming $\text{Ir}(B) = 24{,}570 + 769 B$, and verifies all four cold paths (`L_fwd0_exc`, `L_fwd_exc`, `L_bwd0_dp_hit`, `L_bwd_dp_hit`).
2. **Production moduli & zero-retry edge cases**: Verifies SEC 2 P-256 constants, $Q \in \{\mathcal{O}, P, -P\}$, Shamir $[u]P + [v]Q = \mathcal{O}$ for both $v \ne 0$ (immediate solve) and $v = 0$ (immediate abort), and 50 random production mod-$r$ dual-sign recoveries.
3. **End-to-end multi-step $K = 64$ DP rho**: Runs 60 trials on prime-order $a = -3$ curve $E/\mathbb{F}_{10007}$ ($r = 10{,}193$) using strictly zero-retry `sample_finite_point()` and independent `[x_cand]P == Q` verification (`42/60 = 70.0%` recovered, `0` wrong recoveries).
4. **Exact rational ledger**: Confirms `W_total < 2^(127682859/1000000)` and `p_success_lb >= 0.409 > 0.39`.
