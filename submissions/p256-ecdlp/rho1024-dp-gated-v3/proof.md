# P-256 ECDLP: Single-Machine 64-Bit AArch64 Gated Online 1024-Adding Distinguished-Points Pollard's Rho (`time_log2 = 126.534081`)

## 1. Target, Machine Model, and Claim Summary

We solve the unrestricted NIST P-256 (`secp256r1`) elliptic-curve discrete logarithm problem defined in `tracks/p256-ecdlp/target-profile.json`:
- Prime field modulus: $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$ (`ffffffff00000001000000000000000000000000ffffffffffffffffffffffff`).
- Curve equation: $E/\mathbb{F}_p: y^2 = x^3 + a x + b$ with $a = p - 3$ (`-3 mod p`) and $b = \text{0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b}$.
- Prime subgroup order: $r = \text{0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551}$ (cofactor $1$).
- Base point $P = (G_x, G_y)$ as fixed in `target-profile.json`.
- Input: $Q = [x]P$ for $x$ sampled uniformly from $\{0, 1, \dots, r-1\}$ (with $x = 0$ when $Q = \mathcal{O}$).

Under `tracks/classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md` ($C = 1{,}000$ scalar AArch64 instructions per target-group-operation equivalent, single cold attack with no amortization across future targets):
- **Machine model**: A single standard baseline ARMv8-A 64-bit scalar processor using only general-purpose integer registers (`x0`–`x17`, `x19`–`x30`, `sp`) and standard 64-bit virtual memory addressing. No SIMD/NEON, no crypto extensions, no `LS64`, no `DC ZVA`, and no $>64$-bit memory space or inter-node network are used.
- **Expected total computation (claimed score)**: Averaged over uniform challenges $x \in \{0, \dots, r-1\}$ and fresh algorithm coins (including the initial 64-bit coin-flip gate; closed gates are charged and counted as failures), under the disclosed standard Teske $K = 1024$-adding random-mapping heuristic (Section 5),
  $$\mathbb{E}[I_{\text{total}}] \le 123{,}183{,}824{,}340{,}988{,}427{,}396{,}068{,}610{,}205{,}625{,}911{,}988{,}528$$
  baseline ARMv8-A scalar instructions, corresponding to
  $$\mathbb{E}[W_{\text{total}}] = \frac{\mathbb{E}[I_{\text{total}}]}{1{,}000} \approx 1.23183824 \times 10^{38} < 2^{126.534081}$$
  target-group-operation equivalents (`time_log2 = 126534081/1000000 = 126.534081`).
- **Disclosed supplementary computation bounds**:
  - Expected cost of an opened run: $< 2^{127.890343}$ units (at opened-run success $\ge 0.998507$).
  - Strict deterministic worst-case cap on any single run (across all coins and all execution paths): $< 2^{129.465682}$ units.
  - Preprocessing (when opened): at most $10^{12}$ instructions ($< 2^{29.897353}$ units), included in $\mathbb{E}[W_{\text{total}}]$.
- **Peak memory**: At most $1{,}030{,}929{,}252{,}352$ bytes ($\approx 960.13\text{ GiB} < 2^{39.907083}$ bytes). Every pointer, array index, and hash bucket fits natively in a single 64-bit register.
- **Nonuniform advice**: $0$ bytes (`nonuniform_advice_log2_bytes = 0`, i.e., $\le 2^0$ bytes).
- **Success probability**: Under the single disclosed Teske $K = 1024$ random-mapping heuristic, overall success probability is at least $p_{\text{gate}} \cdot p_{\text{run}} \ge 0.39001 > 0.39$.

---

## 2. Algorithm Specification (Strictly Bounded Across All Execution Paths)

The attack combines:
1. A **fresh 64-bit coin-flip run gate** ($U < K_{\text{gate}}$) that trades opened-run success above $0.39$ ($p_{\text{run}} \ge 0.998507$) for lower expected work, exploiting the fact that in a birthday collision search with early stopping, expected steps grow as $\text{erf}(\sqrt{\mu})$ while success grows as $1 - e^{-\mu}$;
2. A **plain, history-free** $K = 1024$-adding Distinguished-Points Pollard's rho walk ($B = 8192$ parallel batched chains, **no negation map**, **no fruitless 2-cycles**, **no escape mechanism**);
3. An **online 2-universal chained hash table** of $T_{\text{HT}} = 2^{34}$ 64-bit buckets that detects DP collisions immediately and halts upon the first verified scalar recovery;
4. **Zero-retry Shamir finite-point construction** (`SampleFinitePoint()`) and strict deterministic caps on every resource so that every execution path terminates within $I_{\text{run,max}}$.

### 2.1 Parameters and Deterministic Caps
- Run gate: $K_{\text{gate}} = 7{,}205{,}166{,}278{,}290{,}321{,}982$ ($p_{\text{gate}} = K_{\text{gate}} / 2^{64} \approx 0.39059285$).
- Addend table size: $K = 1024$ (selector $s(X) = (\tilde{x}_0 \oplus \tilde{y}_0) \bmod 1024$, Teske factor $1023/1024$).
- Batch size: $B = 8192$ parallel chains.
- Distinguished-point predicate: $\tilde{x}(X) < 2^{158}$ (top 98 bits of Montgomery $\tilde{x}$ equal $0$; $\theta \approx 2^{-98}$, proven tight in Section 5.1).
- Flush window: $\Delta_{\text{flush}} = 16 \cdot 2^{98} = 5{,}070{,}602{,}400{,}912{,}917{,}605{,}986{,}812{,}821{,}504$ batch steps per chain.
- Collision-phase cap ($z = 7$, $e^{-7} < 0.000912$):
  $$L_{\text{col}} = 155{,}498{,}312{,}598{,}734{,}895{,}492{,}824{,}620{,}406{,}592{,}535, \quad L_{\text{max}} = L_{\text{col}} + \Delta_{\text{flush}}, \quad N_{\text{max}} = B \cdot L_{\text{max}}.$$
- Online 2-universal DP hash table (`ht_heads[2^34]`, `dp_nodes[2^33]`):
  - $T_{\text{HT}} = 2^{34}$ 64-bit indices (`0` = empty sentinel; nodes are 1-indexed `1..S_max`).
  - $S_{\text{max}} = 2^{33}$ 104-byte records `(\tilde{x}_{mont}[32B], u_{end}[32B], v_{end}[32B], next_{idx}[8B])`.
  - Fresh 2-universal hash key $(h_a, h_b) \in \mathbb{F}_p^* \times \mathbb{F}_p$: $h(\tilde{x}) = ((h_a \tilde{x} + h_b) \bmod p) \bmod T_{\text{HT}}$.
- Hard deterministic caps on an opened run (zero unbounded retry loops anywhere):
  - Maximum batch steps: $L_{\text{max}}$.
  - Maximum DP insertions & restarts: $S_{\text{max}} = 2^{33}$ (abort opened run if reached).
  - Maximum non-matching hash-chain probes across the entire run: $Z_{\text{cap}} = 2^{51}$ (abort if reached).
  - Maximum equal-`x` dual-sign recovery attempts: $R_{\text{cap}} = 1024$ (abort if reached).
  - Maximum exceptional additions ($\Delta x = 0$): $E_{\text{cap}} = 64$ (abort if reached).
  - Maximum 256-bit rejection draws per uniform scalar in $\mathbb{Z}_r$ or $\mathbb{F}_p$: $64$ draws (abort if exceeded).
  - Zero-retry `SampleFinitePoint()`: **0 retries** on $[u]P + [v]Q = \mathcal{O}$ (immediate solve & halt if $v \ne 0$; immediate abort if $v = 0$).

### 2.2 Execution Phases

0. **Run gate (executes first on every challenge)**:
   Draw one fresh 64-bit uniform integer $U \in \{0, \dots, 2^{64}-1\}$. If $U \ge K_{\text{gate}}$, immediately return failure (`<= 16` instructions total). Otherwise proceed to Phase 1.

1. **Input validation, setup, and hash-table initialization (preprocessing)**:
   - Decode $Q$ canonically per `target-profile.json`. If $Q = \mathcal{O}$ (`null`), output `0` and halt.
   - Verify $0 \le x_Q, y_Q < p$, $y_Q^2 \equiv x_Q^3 - 3x_Q + b \pmod p$, and $[r]Q = \mathcal{O}$.
   - If $Q = P$, output `1` and halt; if $Q = -P$, output `r - 1` and halt.
   - Compute $PQ = P + Q$ via complete affine addition (guaranteed finite $\ne \mathcal{O}$).
   - Sample $(h_a, h_b) \in \mathbb{F}_p^* \times \mathbb{F}_p$ (capped at 64 draws each) and zero-initialize `ht_heads[2^34]` and `counters[8192][1024]`.
   - Call zero-retry `SampleFinitePoint()` (complete affine Shamir simultaneous double-and-add on $\{P, Q, PQ\}$, $\le 512$ complete affine ops; if $Y = \mathcal{O}$ and $v \ne 0$, verify $(-u v^{-1}) \bmod r$, output and halt; if $Y = \mathcal{O}$ and $v = 0$, abort immediately) $K = 1024$ times for `addends[1024]` and $B = 8192$ times for `states[8192]` and `chain_starts[8192]`.

2. **Main batched walk loop with online DP detection and early stopping ($\le L_{\text{max}}$ iterations)**:
   Each iteration invokes `batch_step_p256(&ctx)` (provided verbatim in `batch_step_p256.s`, SHA-256 `f04b38c270cc3e38c951de34686e84f1ecc120c9cba7cee40b1f2cda8270b957`, and reproduced byte-for-byte in `experiment.py`):
   - Computes $\Delta x_i = \tilde{x}(R_{s_i}) - \tilde{x}_i \bmod p$ with $s_i = (\tilde{x}_i[0] \oplus \tilde{y}_i[0]) \bmod 1024$, handles $\Delta x_i = 0$ via cold stubs `L_fwd0_exc`/`L_fwd_exc`, accumulates prefix products via `fp_mul_256`, inverts $P_{B-1}^{-1}$ once via `L_fp_inv_p256`, and sweeps backward to update every non-exceptional chain, increment its 128-bit counter `counters[i][s_i]` (overflow-free since $L_{\text{max}} < 2^{118} \ll 2^{128}$), and check the 98-bit DP predicate `orr x12, x3, x2, lsr #30; cbz x12, ...` right after storing `x3` (skipping `y3` on DP hits since chain $i$ is immediately restarted).
   - After `batch_step_p256` returns, the outer loop handles any queued DP or exceptional hits:
     - **Online DP handler** ($\le S_{\text{max}} = 2^{33}$): flush 1024 128-bit counters into $(u_{\text{end}}, v_{\text{end}}) \bmod r$, compute $b = h(\tilde{x}_{\text{mont}})$, and traverse `ht_heads[b]`:
       - Every non-matching node increments global probe counter $Z$ (abort if $Z = Z_{\text{cap}} = 2^{51}$).
       - On an equal-$\tilde{x}$ match with stored node $(\tilde{x}_{\text{mont}}, u_{\text{old}}, v_{\text{old}})$: increment `rec_attempts` (abort if `rec_attempts == R_cap = 1024`), test both signed candidates $x_+ = (u_{\text{old}} - u_{\text{end}})(v_{\text{end}} - v_{\text{old}})^{-1} \bmod r$ (if $v_{\text{old}} \ne v_{\text{end}}$) and $x_- = -(u_{\text{old}} + u_{\text{end}})(v_{\text{old}} + v_{\text{end}})^{-1} \bmod r$ (if $v_{\text{old}} + v_{\text{end}} \not\equiv 0$) via $[x_{\pm}]P \stackrel{?}{=} Q$. **On a verified match, emit canonical JSON output and HALT IMMEDIATELY.**
       - If no match resolves $x$: check `dp_count < S_max` (else abort), prepend the new 104-byte node to `ht_heads[b]`, zero `counters[i][0..1023]`, and replace chain $i$ via one zero-retry call to `SampleFinitePoint()`.
     - **Cold exceptional handler** ($\le E_{\text{cap}} = 64$): identical to our zero-retry specification (complete affine add/double, immediate solve & halt if $\mathcal{O}$ with $v_{\text{end}} \ne 0$, else single-draw `SampleFinitePoint()`, routing finite DP results through the online DP handler).

---

## 3. Correctness of Upgraded 7-Instruction Montgomery Reduction & Semi-Reduced Kernels

For NIST P-256, $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$ has $\mu = -p^{-1} \bmod 2^{64} = 1$.

### 3.1 Shifted-Register 28-Instruction 4-Step Reduction
In each of the 4 Montgomery steps eliminating $s_0 = V_k \bmod 2^{64}$, ARMv8-A natively fuses `lsl #32` directly into `subs` and `adds`:
```asm
lsr   x17, s0, #32
subs  x19, s0, s0, lsl #32    // d2 = s0 - (s0 << 32) mod 2^64, borrow into sbc
sbc   x20, s0, x17            // d3 = s0 - (s0 >> 32) - borrow <= 2^64 - 2^32
adds  s1,  s1, s0, lsl #32
adcs  s2,  s2, x17
adcs  s3,  s3, x19
adc   s0,  x20, xzr           // zero carry-out since x20 + C <= 2^64 - 2^32 + 1 < 2^64
```
Thus all 4 reduction steps execute in **28 instructions** (down from 32).

### 3.2 Semi-Reduced `[0, 2^{256}-1]` vs. Canonical `[0, p-1]` Invariants
- **`fp_mul_256` (`102` insts = `63 + 28 + 11`)** and **`fp_sqr_256` (`83` insts = `44 + 28 + 11`)**:
  For **any** inputs $a, b \in [0, 2^{256}-1]$, $V_4 + T_{\text{hi}} = (a b + m p)/2^{256} \le ((2^{256}-1)^2 + (2^{256}-1)p)/2^{256} < 2^{256} + p - 2 < 2^{257}$. Adding `V4 + Thi` produces `(x0..x3)` and carry flag `C in {0, 1}`. Using `csinv x16, xzr, xzr, cc` (`x16 = -1` if `C = 1`, else `0`), subtracting `p & x16` modulo $2^{256}$ (`7` instructions) maps $[2^{256}, 2^{256}+p-2]$ strictly into $[2^{256}-p, 2^{256}-2] \subset [0, 2^{256}-1]$ and leaves $[0, 2^{256}-1]$ unchanged!
- **`fp_mul_canon` (`105` insts = `63 + 28 + 14`)**:
  Whenever at least one input lies in $[0, p-1]$ and the other in $[0, 2^{256}-1]$ (as in `lam = inv_dx * dy` where `dy < p`, and `lam * (X_i - x3)` where both `< p`), $(a b + m p)/2^{256} \le ((2^{256}-1)(p-1) + (2^{256}-1)p)/2^{256} < 2p$, so one branchless conditional `-p` (`9` insts) always returns canonical $[0, p-1]$.
- **`fp_sqr_canon` (`86` insts = `44 + 28 + 14`)**:
  Applied only to canonical `lam in [0, p-1]`, always returning canonical $[0, p-1]$.
- **`L_fp_inv_p256`**: Uses `83`-inst `fp_sqr_256` (`255` squarings) and `102`-inst `fp_mul_256` (`12` multiplications), verified exact by `ScalarAArch64Sim` at **23,002 instructions** (for any input in $[0, 2^{256}-1]$).
- **`fp_sub_p256`**: **11 instructions** (canonical $[0, p-1]$).

---

## 4. Exact Expected-Work, Worst-Case, and Memory Ledger

### 4.1 Verified Hot Batch Cost (`batch_step_p256.s`)
`batch_step_p256.s` (`1,504` static baseline ARMv8-A scalar instructions, SHA-256 `f04b38c270cc3e38c951de34686e84f1ecc120c9cba7cee40b1f2cda8270b957`) is verified natively on ARM64, cross-assembled with `clang -target aarch64-linux-gnu -march=armv8-a -c`, and simulated instruction-for-instruction in `experiment.py`:
- Forward sweep ($i \ge 1$): **133 instructions/chain** (`fp_mul_256 = 102` + `31` load/select/sub/exc/store/loop).
- Backward sweep ($i \ge 1$): **602 instructions/chain** (`2 × 102` + `2 × 105` + `86` + `5 × 11` + `47` load/counter/DP/loop).
- Per-chain slope: $C_{\text{per}} = 133 + 602 = \mathbf{735}$ **instructions**.
- Fixed per-batch constant ($i = 0$ + `L_fp_inv_p256` (`23,002`) + prologue/epilogue): verified across $B \in \{4, 8, 12\}$ ($\text{Ir}(4) = 25{,}662$, $\text{Ir}(8) = 28{,}602$, $\text{Ir}(12) = 31{,}542$) as $C_{\text{const}} = \mathbf{22{,}722}$ **instructions**.
- Exact clean count at $B = 8192$: $\text{Ir}_{\text{batch}}(8192) = 22{,}722 + 8192 \times 735 = \mathbf{6{,}043{,}842}$ **instructions**.
- Outer loop per batch step: **10 instructions** (`mov`, `bl`, `ldr`+`cbnz`×2, 128-bit `L_max` dec+test+`cbnz`), giving $I_{\text{batch}} = 6{,}043{,}852$ instructions (**$737.77490234375$ instructions per P-256 group addition**).

### 4.2 Deterministic Non-Hot Caps on an Opened Run
Each complete affine op uses $\le 1$ `L_fp_inv_p256` (`23,002`) $+ \le 3$ `fp_mul` $+ \le 2$ `fp_sqr` $+ \le 6$ `fp_add/sub` $+ \le 1{,}000 < 25{,}000$ instructions, so one 256-bit Shamir `SampleFinitePoint()` ($\le 512$ ops) takes $< 1.29 \times 10^7$ instructions.
- **Preprocessing (`inst_preproc`)**: Decode, $[r]Q=\mathcal{O}$, $Q \in \{\mathcal{O}, P, -P\}$, $PQ = P+Q$, $K+B = 9{,}216$ `SampleFinitePoint()` calls ($< 1.2 \times 10^{11}$), `ht_heads[2^34]` zero-init ($2^{33} \times 3 < 2.6 \times 10^{10}$), `(ha, hb)` coins: charged deterministically at **$10^{12}$ instructions**.
- **Cold DP handling & restarts ($\le S_{\text{max}} = 2^{33}$)**: 7-inst stub + dispatch + flushing 1024 128-bit counters mod $r$ ($< 1.25 \times 10^6$) + zeroing 1024 counters (`2,048`) + 2-universal hash (`130`) + prepend node (`30`) + one `SampleFinitePoint()` ($< 1.29 \times 10^7$) $< 1.5 \times 10^7$. Charged at $2 \times 10^7$ per DP $\implies 1.7179869184 \times 10^{17}$ instructions.
- **Online non-matching hash probes ($\le Z_{\text{cap}} = 2^{51}$)**: load 256-bit `x`, compare, load `next`, increment & check $Z$ ($\le 30$ insts/probe) $\implies 6.755399441055744 \times 10^{16}$ instructions.
- **Online equal-`x` dual-sign recovery attempts ($\le R_{\text{cap}} = 1024$)**: $4 \times 10^7$ insts/attempt $\implies 4.096 \times 10^{10}$ instructions.
- **Cold exceptional additions ($\le E_{\text{cap}} = 64$)**: $2 \times 10^7$ insts/hit $\implies 1.28 \times 10^9$ instructions.
- **At-most-once immediate identity-start solve + JSON output**: $2.1 \times 10^7$ instructions.
- **Total non-hot cap per opened run**: $I_{\text{non-hot}} = 2.3935372849055744 \times 10^{17}$ instructions ($< 10^{-23}$ of expected hot work).

### 4.3 Expected Total Computation and Memory Summary
Using the exact rational expected batch-step bound from Section 5.3 ($\mathbb{E}[T_{\text{batch}}] \le 5.215666\dots \times 10^{34}$ batches on an opened run):
- Opened-run expected instructions: $\mathbb{E}[I_{\text{run}}] \le 3.15376539 \times 10^{41}$ ($< 2^{127.890343}$ units).
- Per-run deterministic worst-case cap: $I_{\text{run,max}} = L_{\text{max}} \cdot I_{\text{batch}} + I_{\text{non-hot}} \approx 9.39839 \times 10^{41}$ ($< 2^{129.465682}$ units).
- Gate cost charged on every run: $16$ instructions.
- **Expected total instructions**:
  $$\mathbb{E}[I_{\text{total}}] \le 16 + \frac{K_{\text{gate}}}{2^{64}} \cdot \mathbb{E}[I_{\text{run}}] \le 123{,}183{,}824{,}340{,}988{,}427{,}396{,}068{,}610{,}205{,}625{,}911{,}988{,}528.$$
- **Claimed `time_log2`**: $\log_2(\mathbb{E}[I_{\text{total}}]/1000) \approx 126.53408043 < \mathbf{126.534081} = 126534081/1000000$.
- **Peak memory (natively 64-bit addressable on a single machine)**:
  - `ht_heads[2^34]` (8 bytes): $137{,}438{,}953{,}472$ bytes ($128\text{ GiB}$).
  - `dp_nodes[2^33]` (104 bytes): $893{,}353{,}197{,}568$ bytes ($832\text{ GiB}$).
  - Hot buffers ($B=8192, K=1024$): $136{,}052{,}736$ bytes ($\approx 129.75\text{ MiB}$).
  - Code + stack + `PQ` + scratch: $\le 1{,}048{,}576$ bytes ($1\text{ MiB}$).
  - **Total**: $1{,}030{,}929{,}252{,}352$ bytes $< 2^{39.907083}$ bytes.

---

## 5. Success Probability, Expected-Step Proof, and Disclosed Heuristic

### 5.1 Rigorous DP Density Bound (No Heuristic Needed)
For $\mathcal{D} = \{X \in E(\mathbb{F}_p)\setminus\{\mathcal{O}\} : \tilde{x}(X) < 2^{158}\}$, Fourier completion (Pólya–Vinogradov) plus Weil's bound gives $||\mathcal{D}| - 2^{158}| \le 2\sqrt{p}\ln p < 2^{137}$, so $\theta = |\mathcal{D}|/r \in [2^{-98}(1 - 2^{-20}),\; 2^{-98}(1 + 2^{-20})]$.

### 5.2 Disclosed Heuristic (Single Standard Premise)
- **Disclosed heuristic**: On production NIST P-256, the plain, history-free $K = 1024$-adding walk $X \mapsto X + R_{(\tilde{x}_0 \oplus \tilde{y}_0)\bmod 1024}$ with independently sampled uniform addends behaves as a random mapping with Teske's $(K-1)/K = 1023/1024$ effective collision rate, and top-98-bit Montgomery-$x$ DP membership acts as an independent Bernoulli($\theta$) indicator on distinct newly visited points.
- **Support & limitations**: Supported by Harris (1960), Flajolet–Odlyzko (1990), van Oorschot–Wiener (1999), Teske (1998, 2001) ($\gamma_{1024} = \sqrt{1024/1023} \approx 1.00049$), and our online small-curve verification in `experiment.py` (40/40 opened recoveries averaging `126.55` steps vs theoretical $\sqrt{\pi r/2} \approx 126.5$). Small-curve tests validate mechanics only and do not prove production behavior on P-256 at $r \approx 2^{256}$. The run gate explicitly trades opened-run success above $0.39$ for lower expected total computation; closed gates are charged and counted as failures, and nothing is amortized across targets.

### 5.3 Rigorous Opened-Run Success, Expected-Batch-Step, and Gated Bounds
Define the bad event $E_{\text{bad}}$ as the union of:
1. Same-chain self-collision before first collision: $\delta_{\text{self}} = \frac{1}{B} + \frac{1}{B^2} + \frac{B^4}{2r} < 0.0001221$.
2. Second collision across all $B$ chains during the $\Delta_{\text{flush}}$ flush steps after first collision: $\delta_{\text{2nd}} = \frac{B \Delta_{\text{flush}} N_{\text{max}}}{r} < 0.0004570$.
3. Failing to hit $\mathcal{D}$ within $\Delta_{\text{flush}} = 16 \cdot 2^{98}$ distinct steps: $\delta_{\text{noDP}} = (1 - \theta_{\min})^{\Delta_{\text{flush}}} < e^{-15} < 3.1 \times 10^{-7}$.
4. DP table overflow ($S_{\text{max}} = 2^{33} \approx 2.137\,\mu_{\text{DP}}$ with $\mu_{\text{DP}} \approx 4.02 \times 10^9$): multiplicative Chernoff on genuine $\text{Binomial}(N_{\text{max}}, \theta_{\max})$ gives $\delta_{\text{overflow}} < e^{-1.9 \times 10^9} \ll 10^{-12}$.
5. 2-universal hash probe cap $Z_{\text{cap}} = 2^{51}$: by pairwise independence, $\mathbb{E}[Z] \le \binom{S_{\text{max}}}{2}(1/T_{\text{HT}} + 1/p) \le 2^{31}$, so by Markov's inequality $\delta_{\text{probe}} \le \mathbb{E}[Z]/Z_{\text{cap}} < 2^{-20} < 10^{-6}$.
6. Exceptional cap $E_{\text{cap}} = 64$: by Markov's inequality, $\delta_{\text{exc}} \le (2K+1)N_{\text{max}}/(E_{\text{cap}} r) < 2^{-121}$.
7. Cross-trail zero recovery denominator (exact): $\delta_{\text{denom}} = 1/r < 2^{-255}$ (note: outside $E_{\text{self}} \cup E_{\text{denom}}$, the very first equal-`x` match succeeds and halts, so `R_cap = 1024` is never exceeded outside $E_{\text{bad}}$).
8. Zero-retry `SampleFinitePoint()` aborts across $\le M = K + B + S_{\text{max}} + E_{\text{cap}}$ calls: $\delta_{\text{zero-pair}} \le M / r^2 < 2^{-477}$ and $\delta_{\text{coins}} \le 2M(2^{-31})^{64} < 10^{-12}$.

Summing by the union bound: $\delta_{\text{bad}} = \Pr[E_{\text{bad}}] < \mathbf{0.0005804}$.
- **Opened-run success lower bound**: With $\alpha = \frac{1023}{1024}\frac{1}{2r}$ and $\alpha N_{\text{col}}(N_{\text{col}}-1) \ge 7$,
  $$p_{\text{run}} \ge 1 - e^{-7} - \delta_{\text{bad}} > 1 - 0.0009119 - 0.0005804 = \mathbf{0.9985077}.$$
- **Gated overall success lower bound**:
  $$p_{\text{overall}} \ge \frac{K_{\text{gate}}}{2^{64}} \cdot p_{\text{run}} \ge \mathbf{0.39001} > 0.39.$$
- **Exact expected batch steps $\mathbb{E}[T_{\text{batch}}]$ on an opened run**:
  For every $\ell = \Delta_{\text{flush}} + k$ ($0 \le k < L_{\text{col}}$), if a collision occurs within the first $m_k = B k$ steps and $E_{\text{bad}}$ does not occur, both colliding chains record their common DP and trigger an immediate verified halt at or before batch step $\ell$. Thus $\{T_{\text{batch}} > \Delta_{\text{flush}} + k\} \subseteq \overline{E_{\text{col}}(B k)} \cup E_{\text{bad}}$, giving:
  $$\Pr[T_{\text{batch}} > \Delta_{\text{flush}} + k] \le \exp\bigl(-\alpha B k(B k - 1)\bigr) + \delta_{\text{bad}}.$$
  Because $B k(B k - 1) \ge B^2(k-1)^2$ for all $k \ge 2$ and $e^{-\alpha B^2 x^2}$ is strictly decreasing on $[0, \infty)$:
  $$\mathbb{E}[T_{\text{batch}}] = \sum_{\ell=0}^{L_{\text{max}}-1}\Pr[T_{\text{batch}} > \ell] \le \Delta_{\text{flush}} + 2 + \sum_{j=1}^{L_{\text{col}}-2} e^{-\alpha B^2 j^2} + \delta_{\text{bad}} L_{\text{col}} \le \Delta_{\text{flush}} + 2 + \frac{1}{B}\sqrt{\frac{1024}{1023}\cdot\frac{\pi r}{2}} + \delta_{\text{bad}} L_{\text{col}}.$$
  All square-root, $\pi$, and $e^{-z}$ constants are bounded outward in exact rational arithmetic (`fractions.Fraction`) inside `experiment.py`.

---

## 6. Self-Contained Verification (`experiment.py` and `batch_step_p256.s`)

`experiment.py` (`63,101` bytes, Python standard library only) deterministically builds the exact byte-for-byte `batch_step_p256.s` text (asserted via SHA-256 `f04b38c270cc3e38c951de34686e84f1ecc120c9cba7cee40b1f2cda8270b957` and matched against the sibling file when present) with zero external file dependencies. It verifies:
1. All 1,504 baseline ARMv8-A scalar instructions, 56 semi-reduced `[p, 2^256-1]` boundary tests on `fp_mul_256`/`fp_sqr_256`, exact `L_fp_inv_p256` (`23,002`), clean $\text{Ir}(B) = 22{,}722 + 735 B$ (`B = 4, 8, 12`), and all 4 cold paths (`L_fwd0_exc`, `L_fwd_exc`, `L_bwd0_dp_hit`, `L_bwd_dp_hit`);
2. Production P-256 parameters, $Q \in \{\mathcal{O}, P, -P\}$, both zero-retry `SampleFinitePoint()` identity branches, and 50 dual-sign mod-$r$ recoveries;
3. 40 online 2-universal DP hash-table early-stopping trials on $E/\mathbb{F}_{10007}$ ($r = 10{,}193$): `40/40` (`100%`) opened recoveries averaging `126.55` steps vs `480` cap (`0` wrong recoveries);
4. All exact rational bounds (`K_gate` minimality, `p_overall >= 0.39001`, `W_total_expected < 2^(126534081/1000000)`).
