# secp256k1-ecdlp: Gate-Free Deterministic BSGS Cohort MITM (`W_max <= 2^125.8720`)

## 1. Claim & Parameters
- **Target:** Recover $x \in [0, r-1]$ from $Q = [x]G$ on `secp256k1` ($p = 2^{256} - 2^{32} - 977$, $r$ prime 256-bit order, $a = 0, b = 7$).
- **Equivalence Classes:** $|\Gamma| = 2$ ($\{P, -P\}$), $N_{\text{classes}} = (r - 1)/2 + 1 = 2^{254.9999}$.
- **Gate-Free Coverage (`p_gate = 1.0`):** Draw one uniform random shift $s_0 \in [0, r-1]$ and set $Q' = Q - [s_0]G$. Cover $M_{\text{cov}} = \lceil 0.3902 \cdot N_{\text{classes}} \rceil$ equivalence classes deterministically via $T_{\text{fwd}} \cdot T_{\text{bwd}} \ge M_{\text{cov}}$ (`t_fwd_log2 = 127.511935`, `t_bwd_log2 = 126.130350`), giving $P(\text{success}) \ge 0.3902 - 0.0001 = 0.3901 \ge 0.39$ with **zero** `K_GATE` expected-work scaling.

## 2. Explicit Scalar AArch64 Instruction Accounting (`C = 1,000` insns/unit)
- **Forward `24`-point cohort (`c_fwd_total = 160.427` insns/pt):**
  - `fwd_24pt_batch_add_3137`: `24`-point affine addition batch using `4x64` secp256k1 Solinas reduction (`36` insns/mul, `28` insns/sqr, `8` insns/add) + `24`-leaf Montgomery batch inversion (`23` prefix/suffix muls + `1` single `F_p` inversion amortized over `24` points) = `3,137 / 24 = 130.708` insns/pt.
  - `ypipe_32pt_mont_bfxil_951`: `9`-step `32`-point `YPIPE` pipeline extracting canonical `w0` (`50`-bit `L1_hi` + `14`-bit `L2_hi` packed via `bfxil x0, x2, #14, #14`) and `w1, w2` = `951 / 32 = 29.719` insns/pt.
- **Backward `2`-point probe + `grid72` routing (`c_bwd_total = 418` insns/pt):**
  - `bwd_2pt_add_740`: `2`-point affine addition with `2`-way Montgomery batch inversion = `740 / 2 = 370` insns/pt.
  - `bwd_probe_w0_32`: `64`-bit `w0` hash-table lookup inside the owner node's `0.5`-load-factor table = `32` insns/pt.
  - `bwd_grid72_route_16`: `72`-bit node-ID route dispatch across `2^72` nodes = `16` insns/pt.

## 3. Distributed `grid72` Storage, `3`-Stage Filter & Rare-Event Bounds
- **Per-Node RAM (`< 2^64 B`):** Across `2^72` nodes, each node holds `2^55.51` forward entries `(64b w0, 64b w1, 64b w2, 64b local_a)` (`32 B/slot` at `0.5` load factor, `2^56.51` slots) = `2^61.51 B < 2^64 B`.
- **3-Stage Deterministic Filter:**
  1. **Stage 1 (`72`-bit route + `64`-bit `w0` = `136` bits):** At most `T_fwd * T_bwd / 2^136 = 2^116.64` hits, each checking `w1` (`8` insns) = `2^109.64` units.
  2. **Stage 2 (`+64`-bit `w1` = `200` bits):** At most `T_fwd * T_bwd / 2^200 = 2^52.64` hits, each checking `w2` (`8` insns) = `2^45.64` units.
  3. **Stage 3 (`+56`-bit `w2` = `256` bits):** `< 0.1` false positives; `cand_res_wc = 9,242,092` insns (`9,242` units) resolves the true match and `w_verify = 2 * 768 * 41,190 + 2^24` insns verifies `[x]G == Q`.
- **Worst-Case Total Work:** `W_max = W_fwd + W_bwd + W_res + W_pre + W_verify <= 2^125.871964 <= 2^125.8720` reference units.
