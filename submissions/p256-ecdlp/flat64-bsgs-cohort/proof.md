# NIST P-256 ECDLP: Gate-Free Deterministic BSGS Cohort MITM + `bfxil` 64-Bit `w0` (`2^125.843772`)

## 1. Claim & Parameters
- **Target:** Recover $x \in [0, r-1]$ from $Q = [x]P$ on NIST P-256 (`secp256r1`, classical ECDLP, `C = 1,000` scalar AArch64 insns/unit).
- **Group Order & Equivalence Quotient:**
  - $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$ (`256` bits).
  - $r = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551$ (`256` bits, prime).
  - Using sign-equivalence $\{P, -P\}$ (`X`-coordinate matching), the number of equivalence classes is $N = (r - 1)/2 + 1 \approx 2^{255}$.
- **Claimed Worst-Case Total-Work Bound (Zero `K_GATE`):** Every run executes at most $W_{\max} \le 2^{125.843772}$ (`31460943/250000`) reference units (`w_max_log2 = 125.843771`) with deterministic coverage success probability $P(\text{success}) \ge 0.3901 \ge 0.39$.

## 2. Gate-Free Deterministic BSGS Cohort MITM Architecture
1. **Random-Offset `0.3902 * N` Deterministic Tiling (Zero Pre-Walk Abort):**
   - Draw a uniform random shift $s_0 \in [0, r-1]$ and form $Q' = Q - [s_0]P = [x']P$ where $x' = (x - s_0) \bmod r$ is uniform on $[0, r-1]$.
   - Choose $M_{\text{cov}} = \lceil 0.3902 \cdot N \rceil$ and balance $T_{\text{fwd}} \cdot T_{\text{bwd}} \ge M_{\text{cov}}$ with $T_{\text{fwd}} = 2^{127.483782}$ and $T_{\text{bwd}} = 2^{126.158504}$.
   - Forward computes $[a \cdot T_{\text{bwd}}]P$ for $a \in [1, T_{\text{fwd}}]$; backward probes $Q' + [b]P$ for $b \in [0, T_{\text{bwd}})$. A match on $X$-coordinate recovers $x' \equiv \pm a \cdot T_{\text{bwd}} - b \pmod r$ and hence $x = (x' + s_0) \bmod r$.
   - Since $2 \cdot M_{\text{cov}} / r \ge 0.3902$, the uniform random shift $s_0$ places $x'$ inside the covered set with exact probability $\ge 0.3902$ on every run. Subtracting $\delta_{\text{tail}} \le 10^{-4}$ for Abel-lag/probe-window boundary tails gives $P(\text{success}) \ge 0.3901 \ge 0.39$.
   - **No `K_GATE` / no abort averaging:** Every single run executes the full $W_{\max}$ budget, so $2^{125.843772}$ is a true **worst-case total-work bound**, not an expected-work average.
2. **Forward Cohort (`c_fwd_total = 160.427083` insns/pt):**
   - Evaluates forward cohorts in `12`-dual-pair batches (`24` X-points per `fwd_pair` call, `3,137` AArch64 insns -> `130.7083` insns/pt) combined with leader-precomputed `9`-line `YPIPE` packets (`951` insns / `32` Y-points = `29.71875` insns/pt).
   - Packs exact 64-bit `w0 = [L1_hi(50b) | L2_hi(14b)]` via single-instruction `bfxil x0, x2, #14, #14` with centered rounding (`[-11, +11] / [-5, +5] / [-5, +5]`), plus exact 20-bit step index `u`, distributed across `grid72` (`2^72` nodes).
   - **Per-Node Peak RAM:** Each node holds `T_fwd / 2^72 = 2^{55.4838}` entries at `50%` hash-table load (`2^{56.4838}` slots at `16 B/slot`) plus `2^{46} B` candidate buffer = `2^{60.483845} B < 2^{64} B` per node.
3. **Backward Probe (`c_bwd_total = 402.0` insns/pt) & Exact-`u` R2 Resolution:**
   - Probes in `2`-point `bwd_pair` batches (`740` insns / `2` = `370` insns/pt) plus `32`-insn `64`-bit `w0` hash-table probe and `8`-insn Stage-2 `|dw1| <= 22 mod 2^20` check.
   - Exact-`u` 1-step R2 resolution (`RES_BLK_STEPS = 1`) costs `cand_res_wc = 9,242,092` insns worst-case per candidate (including both-sign `[x]P = Q` verification). False-positive filter rate (`2^{-64} \cdot 45 / 2^{20}`) contributes `< 2^{48}` insns (`< 2^{-78}` of `W_max`).

## 3. Executable Verification Summary (`experiment.py`)
Running `python3 -B experiment.py` verifies:
1. **NIST P-256 Curve & Order Invariants:** Checks $G \in E(\mathbb{F}_p)$ (`256`-bit $p$) and $[r]G = \mathcal{O}$ (`256`-bit $r$).
2. **`bfxil` 64-Bit `w0` Packing & Centered Rounding (`1,000` samples):** Verifies bit-exact `bfxil x0, x2, #14, #14` packing and centered error bounds `|e1| <= 11`, `|e2| <= 5`.
3. **Toy Random-Offset `0.3902` BSGS Cohort Recovery (`200` trials):** Verifies exact residue coverage `>= 0.3902` on `r_t = 955` and `90/200` (`45% >= 39%`) live discrete-log recoveries.
4. **Pure-`Fraction` Worst-Case Ledger (`accounting.py`):** Confirms `w_max_log2 = 125.843771`, `per_node_ram_log2 = 60.483845 < 64.0`, `p_success = 0.3901 >= 0.39`, and `time_log2 = 31460943/250000 = 125.843772`.
