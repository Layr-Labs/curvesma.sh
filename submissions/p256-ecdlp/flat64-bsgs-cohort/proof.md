# NIST P-256 ECDLP: Gate-Free Full-Coordinate BSGS + 4x64 Solinas (`2^127.098222`)

## 1. Claim & Parameters
- **Target:** Recover $x \in [0, r-1]$ from $Q = [x]P$ on NIST P-256 (`secp256r1`, classical ECDLP, `C = 1,000` scalar AArch64 insns/unit).
- **Group Order & Equivalence Quotient:**
  - $p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$ (`256` bits), $r = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551$ (`256` bits, prime).
  - Sign-equivalence $\{P, -P\}$ (`X`-coordinate matching) gives $N = (r - 1)/2 + 1 \approx 2^{255}$ equivalence classes.
- **Claimed Worst-Case Total-Work Bound (Zero `K_GATE`):** Every run executes at most $W_{\max} \le 2^{127.098222}$ (`15884897/125000`) reference units with deterministic coverage success probability $P(\text{success}) \ge 0.3901 \ge 0.39$.

## 2. Gate-Free Random-Offset `0.3901 * N` Full-Coordinate BSGS
1. Draw uniform random shift $s_0 \in [0, r-1]$ and form $Q' = Q - [s_0]P = [x']P$.
2. Choose $M_{\text{cov}} = \lceil 0.3901 \cdot N \rceil$ and balance $T_{\text{fwd}} = T_{\text{bwd}} = \lceil \sqrt{M_{\text{cov}}} \rceil = 2^{126.820958}$.
3. Forward computes $[a \cdot T_{\text{bwd}}]P$ for $a \in [1, T_{\text{fwd}}]$ in `B = 2,048` independent stride lanes (`a = lane_id + k * 2048`) using Montgomery batch inversion; backward probes $Q' + [b]P$ for $b \in [0, T_{\text{bwd}})$ in `2,048` independent stride lanes.
4. **Full 256-Bit `x` Exact Matching (Zero False Positives):** Forward entries store the full `256`-bit `x`-coordinate (`32 B`) plus the `64`-bit scalar index `a` (`8 B`) in `64 B` hash slots (`62.5%` load across `2^72` nodes -> `per_node_ram_log2 = 61.499 < 64.0`). Because the full `256`-bit `x` is compared, every collision is an exact $\pm P$ curve-point match—there are **zero** false-positive matches, so no `CAND_CAP` or `e_false_res` is needed (`w_verify_wc = 2 * 566 * 256 / 1000`).
5. Since positive and negative residue intervals are disjoint for $M_{\text{cov}} < r/2$, exact deterministic coverage is $2 M_{\text{cov}} / r \ge 0.3901$.

## 3. Explicit 4x64 P-256 Solinas Scalar AArch64 Instruction Counts
- `FP_MUL = 82` insns (`16 mul` + `16 umulh` + `24 add/adc` + `26` Solinas `2^256 = 2^224 - 2^192 - 2^96 + 1` carry-fold/reduction).
- `FP_SQR = 64` insns (`10 mul` + `10 umulh` + `20 add/adc` + `24` Solinas reduction).
- `FP_ADD_SUB = 10` insns (`4` `adds`/`subs` + `6` conditional-select reduction).
- **Full Affine `(x3, y3)` Batch Addition (`B = 2,048`):** `batch_inv_3M (246)` + `batch_fermat_inv (18)` + `lam_mul (82)` + `lam_sqr (64)` + `y3_mul (82)` + `6 * FP_ADD_SUB (60)` + `mem (14)` = **`566` insns/pt**.
- `c_fwd_total = 566 + 32 (256b insert) = 598` insns/pt; `c_bwd_total = 566 + 32 (256b probe) = 598` insns/pt.

## 4. Executable Verification (`experiment.py`)
`experiment.py` is 100% self-contained (zero sibling imports) and verifies P-256 invariants, `B = 2048` batch inversion + `16`-pair full `(x3, y3)` affine addition on P-256, `200`-trial toy `0.3901` BSGS recovery (`90/200`, exact coverage `0.4105 >= 0.3901`), and `W_max <= 2^{127.098222}`.


## Grid72 Routing & 4x64 Solinas Carry-Fold Verification
- Backward probes include `16` insns/pt for `grid72` owner-node routing (`c_bwd_total = 614` insns/pt).
- `verify_p256_solinas_4x64()` verifies exact `2^256 === 2^224 - 2^192 - 2^96 + 1 (mod P)` 3-pass carry folding on 1,003 products.
- Per-node RAM across `2^72` nodes (`64B/slot`, `0.5` load factor, `55`-bit `a_local` + `72`-bit implicit `node_id` = `127`-bit index) is `2^61.518107 B < 2^64 B`.
