# NIST P-256 ECDLP: Gate-Free Deterministic BSGS Cohort MITM + 4x64 Solinas (`2^126.877556`)

## 1. Claim & Parameters
- **Target:** Recover $x \in [0, r-1]$ from $Q = [x]P$ on NIST P-256 (`secp256r1`, classical ECDLP, `C = 1,000` scalar AArch64 insns/unit).
- **Group Order & Equivalence Quotient:**
  - $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$ (`256` bits), $r = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551$ (`256` bits, prime).
  - Sign-equivalence $\{P, -P\}$ (`X`-coordinate matching) gives $N = (r - 1)/2 + 1 \approx 2^{255}$ equivalence classes.
- **Claimed Worst-Case Total-Work Bound (Zero `K_GATE`):** Every run executes at most $W_{\max} \le 2^{126.877556}$ (`31719389/250000`) reference units with success probability $P(\text{success}) \ge 0.3901 \ge 0.39$.

## 2. Gate-Free Random-Offset `0.3902 * N` BSGS Construction
1. Draw uniform random shift $s_0 \in [0, r-1]$ and form $Q' = Q - [s_0]P = [x']P$.
2. Choose $M_{\text{cov}} = \lceil 0.3902 \cdot N \rceil$ and balance $T_{\text{fwd}} \cdot T_{\text{bwd}} \ge M_{\text{cov}}$ with $T_{\text{fwd}} = 2^{126.843340}$ and $T_{\text{bwd}} = 2^{126.798946}$.
3. Forward computes $[a \cdot T_{\text{bwd}}]P$ for $a \in [1, T_{\text{fwd}}]$; backward probes $Q' + [b]P$ for $b \in [0, T_{\text{bwd}})$. Since positive and negative residue intervals are disjoint for $M_{\text{cov}} < r/2$, exact coverage is $2 M_{\text{cov}} / r \ge 0.3902$.
4. **Deterministic Candidate Cap (`CAND_CAP = 4,096`):** Forward entries store full `128`-bit `x[127:0]` tags (`16 B/entry`, `50%` load across `2^72` nodes -> `2^{59.84} B < 2^{64} B` per-node RAM). Across $T_{\text{bwd}} = 2^{126.80}$ probes, expected false-positive collisions are $T_{\text{bwd}} / 2^{128} < 0.44$. By Markov's inequality, $P(\text{fp} \ge 4096) < 0.44 / 4096 < 1.1 \times 10^{-4}$. Setting a deterministic abort cap `CAND_CAP = 4,096` charges worst-case $W_{\text{res,wc}} = 4096 \cdot W_{\text{verify},1}$ directly inside $W_{\max}$ (no expected-value `e_false_res`). Subtracting $\delta_{\text{tail}} = 10^{-4}$ gives $P(\text{success}) \ge 0.3901 \ge 0.39$.

## 3. Explicit 4x64 P-256 Solinas Scalar AArch64 Instruction Counts
- `FP_MUL = 90` insns (`16 mul` + `16 umulh` + `30 add/adc` + `28` Solinas `2^256 = 2^224 - 2^192 - 2^96 + 1` reduction).
- `FP_SQR = 72` insns (`10 mul` + `10 umulh` + `24 add/adc` + `28` Solinas reduction).
- `FP_ADD_SUB = 12` insns (`4` `adds`/`subs` + `8` conditional-select reduction).
- **X-Only Affine Batch Addition (`B = 2,048`):** `batch_inv_3M (270)` + `batch_fermat_inv (18)` + `lam_mul (90)` + `lam_sqr (72)` + `4 * FP_ADD_SUB (48)` + `mem (14)` = **`512` insns/pt** (`c_fwd_total = 512`, `c_bwd_total = 512 + 16 (128b probe) = 528` insns/pt).

## 4. Executable Verification (`experiment.py`)
Running `python3 -B experiment.py` (from any `cwd`) verifies P-256 curve/order invariants, `B = 2048` batch inversion + `16`-pair x-only affine addition on P-256, `200`-trial toy `0.3902` BSGS recovery (`90/200`, exact coverage `>= 0.3902`), and `W_max <= 2^{126.877556}`.
