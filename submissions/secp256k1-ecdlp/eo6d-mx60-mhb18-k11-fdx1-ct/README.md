# CurveSmash `secp256k1-ecdlp` Submission: Even/Odd 6D `MX = 60` (`MH_B = 18`, `K_MINE_FILT = 11`, Own-Call `FDX_UB` `M_env`, Strictly Branchless `secp_fe.s`)

## 1. Exact Claim

For uniform unrestricted secp256k1 ECDLP challenges and ideal fresh `RNDR` coins, under the disclosed analytical scalar AArch64 machine model in `proof.md` Section 2.1 and `fabric.md` Sections 1–3, the grouped stored-leaf search succeeds with probability `>= 0.39` and has expected-work upper bound

**`122.572663599529871`** units of `log2(total expected classical computation)`

in the fixed `C = 1,000` scalar AArch64 instruction normalization (`exact rational 122572663599529871/1000000000000000`). All preprocessing, table construction (`T_BUILD_ALL`), Phase-0 mining (`E_MINE`), failed paths, arithmetic, loads/stores, addressing, direct-home atomics, scans, transfers, verification, barriers, and output are charged across all processors; advice is zero with no future-target amortization; peak reserved memory across all endpoints, archive banks, shared table banks, and fabric switches is `1,925,326,710,025,734,419,417,829,155,989,896,378,455,904 B` (`<= 2^140.466084 B < 2^142 B`).

## 2. Core Architecture & Exact Improvements

1. **Contiguous 4-Strip `HH_INLINE` (`MH_B = 18`, `KB_173`) & `155k^24` Power-Law Stopping:**
   - Contiguous 44-bit bucket slice `h_bkt = ~p[61:18]` (`MH_B = 18`, `KEYBITS = 85`, dropping only `p[63:62]`) with exact 4-strip `KB_173 = KB(173)` (`c9_kb`, Factor-96 `c9_kb_173`), tightening `D_LAB_SYM <= 2^-11.3309`, `KB_C132 / KB_BUCKET <= 0.375082`, `PAIRM_L2 <= 1.013410 * 2^-132`, `PAIRM_L3 <= 1.041892 * 2^-264`, and strictly-`B_1 != B_2` `PAIRM_L4_OVF <= 0.997917 * 32 * 2^-396`.
   - Coupled `K_MINE_FILT = 11` (`A(X) < 2^245`, 5-insn `yconsume` `s_hi >= 2^33` skip, borrow-free `FS`, `P_FS_BORROW = 0`) and `G_GROUPS = 155,000, G_EXP = 24, Q1GD = 13,312,000,000,000` (`<= 26/32` active archive banks).
2. **Own-Call `FDX_UB` on `inv(Q_h)` with Schedule-Independent 2-Branch Envelope `M_env` & 8-Regime Bombieri Lemma V:**
   - Replaces only the first own-call `FDX_B` on `inv(Q_h)` in `PAIR7C`/`PAIR7C_I`/`PAIR7C_I_R2_TAIL` (`BWD_BASE_2Y = 78,829`, `BWD_BASE_1Y = 39,416`, `BWD_INC_BASE + 6*(4/3) = 79789/120`), keeping `inv_acc` checked (`FDX_B`) and all `SHX` overflows globally excluded on both branches `{r, r_drop}` via `mult = 72`.
   - Certified by the 2-Branch Envelope Theorem `M_env` (`WLT[9] = (36, 2^66 + 1, 2)`), 8-regime Lemma V pole degrees `(12, 24, 60, 72, 72, 72, 120, 120)` (`sum = 552`, `384` charged modes, `D_M = 264,960`, `D_M_MAX = 317,952`), Bombieri (1966) Thm 6 2-drop bound `_WLT_P_2UP <= 2^-51.3961` (`WLT_PAIR_COEF <= 2^-12.4366`, `DEFWLT <= 2^117.5914`), and exact `NBATCH_MINE = 8 * 48,127,408 * 256 = 98,564,931,584`.
3. **Strictly Branchless Single-Path `kernels/secp_fe.s` (`0` Data-Dependent Branches Across `56,876` Insns):**
   - Eliminates all data-dependent branches in every field macro and routine (`SHX_Y = 8`, `FDX_Y = 10`, `SQR_TBL_NC_BODY_H = 47`, `SQR_TBL_CAN_BODY_H = 53`, `fe_sqr_r = 56`, `fe_sqr_f = 60`, `fe_sqr1_nc_h = 48`, `fe_sqr_k_nc_h(k) = 49k + 1`, `fe_mul_r_nc = 92`, `fe_mul_r = 95`, `P1X_Y_REG/OFF = 89/91`, `PAIR_MUL_Y/_INV/_A5A3 = 176`, `FSUB = 9`, `FADD = 9`, `RED = 8`, `FADD_CAN = 17`, `WORDS_LIVE = 1,226`, `YR_WORDS_NEW = 1,233`).
   - Exact input-independent single-path counts (`c_cold_deterministic`, zero cold-branch distributional assumption): `INV = 13,981`, `YR_FIX = 13,991`, `YR_BLK = 55,002`, `YR_BLK_MINE = 16,758`, `CHUNK_FIXED = 14,333`.
   - Shrinks assembled program size to `4,559,968 B` (`+ 262,144 B = 4,822,112 B <= 5,242,880 B` = `5 MiB`, `69/69` Apple LLVM `clang -cc1as` exit `0`).

## 3. Self-Contained Proofs & Machine-Model Disclosure

- **Joint-indicator Chen–Stein bound (`success.md` §6.2):** Complete `2x2` linear-system rank/degeneracy derivation proving `P(J_alpha = 1, J_beta = 1 | X) <= 36/(r*(r - 1)) < 36/(r - 1)^2` across every overlapping pair `beta in B_alpha \ {alpha}` (1 shared chain, 2 shared chains with `>= 1` distinct offset via the ordered-distinct affine-chain bijection, and 2 shared chains with identical offsets including correlated 6x6 leaf families, connecting `pool(32c+m)//16 = m`, `SHARED_BOTH_CLUST_PAIRS`, swap-free `Gamma`, `MINE_ZERO_ALL^c`, `SAME_A_ALL^c cap X_ORBIT_ALL_POOLS^c`, and `B_X^c` to `det M != 0`), establishing `d5 = P1^2 + 36/(r - 1)^2` and `cs < 2^-79`.
- **Approximate `X`-dependent 132-bit collision bounds (`lemmas.md` §5.2):** Complete 6-step derivation directly on `R_M^{max} = iota(R_M)` (`m(v_max) = 1 + chi(v_max^3 + 7)` exact) decomposing `p_i(B) = p_{i,int}(B) + p_{i,lab}(B) + p_{i,wj}(B)` for arbitrary `(X_1, r_1), ..., (X_k, r_k)`, proving the positive-part Cauchy–Schwarz bound `sum_B (p_1 p_2 - p^{*2})_+ <= _L2_BND`, 3-factor telescoping for `PAIRM_L3`, 2-pair telescoping for strictly-`B_1 != B_2` `PAIRM_L4_OVF`, diagonal reductions (`18/(r - 1)` and `12/(r - 1)`), monotone Riemann integrals (`F4_L2`, `F4_L3`, `F4_L4`, `F4_L4_OVF_DIFF`), and 7/15 squarefree Stepanov–Schmidt sums (`43*sqrt(p)`, `111*sqrt(p)`).
- **Analytical scalar AArch64 machine model & `FEAT_LS64` `ST64B` passive-wire decoding (`proof.md` §2.1, `fabric.md` §§1–3):** Preserves the exact protected fabric/aperture contract (`SERVICE_ALIASES`, `EMIT = 4`, `T_LOADS_INC = 95/4`, `271 B` local MMIO latch state, `FABRIC_BYTES <= 2^108.3351 B` inside `PEAK_BYTES`). Every initiating `ST64B`/`LD64B`/`LDP`/`CAS`/`STP`/`LDADD` is a real scalar AArch64 instruction (ARMv8.7-A `FEAT_LS64` 64-byte MMIO descriptor store) counted 1-for-1 in `R`; fixed compile-time wire bit-slicing of latched descriptor bits into `{base_row, local_offset}` and 90-bit routing tags performs zero arithmetic/ALU operations (identical in hardware primitive to standard DRAM/SRAM `(channel, rank, bank, row, col)` physical-address bit-slicing), while all arithmetic, comparison, carry/borrow, and table-construction work executes exclusively in counted scalar AArch64 instructions.

## 4. Exact Certificate Summary & Verification

| Quantity | Exact / Verified Value |
|---|---|
| `exact_claim_rational` | `122572663599529871/1000000000000000` (`122.572663599529871`) |
| `E_RUN` / `E_TOTAL` (`log2` upper) | `133.896897` / `132.538448` (`27.9989` insns/full-horizon leaf) |
| `LO_RUN` / `P_GATE` (`K_GATE / 2^128`) | `>= 0.999996291997` / `<= 0.390001446126399` (`P_GATE * LO_RUN >= 0.39`) |
| `PEAK_BYTES` (`log2` upper) | `1,925,326,710,025,734,419,417,829,155,989,896,378,455,904` (`<= 2^140.466084 B`) |
| `E_PRE / C` / `E_MINE` (`log2` upper) | `116.0005` / `118.7802` |
| Assembled program (`69/69` `clang -cc1as`) | `4,559,968 + 262,144 = 4,822,112 B <= 5,242,880 B` (`5 MiB`) |
| `run.py <<< '{"seed": 20261123}'` | `all_checks_pass = true`, `720/720` EC leaves, `56/56` negative controls, `~8.1 s`, `~234 MiB` RSS |

Package: `20` files (`<= 32`), every file `<= 65,536 B`, total `< 780 KiB` (`<= 1,048,576 B`). Run `python3 run.py <<< '{"seed": 20261123}'` to execute the full finite verification suite (exact certificate, 69-unit LLVM digest audit, branchless `secp_fe.s` static & runtime audit, 720-leaf E2E pipeline, `2 x 4^720` DAG, 312-FAM round-trip, adversarial tests, and 56 negative controls; finite verification does not simulate production execution or synthesize RTL).
