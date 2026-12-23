# `p256-flat64-v7-octad`: Private Flat-64 Equal-Sum Octad Solver with 2-Chain Tree Unpack, Alpha-Scaling Dual `L_m`, and QR `s_0/s_4` Folding for NIST P-256

**Track:** `p256-ecdlp`  
**Certified Bound (`time_log2`):** `124.271621903811852` (exact rational `31067905475952963/250000000000000`, `C = 1,000` scalar ARMv8.7-A instructions per target-group-operation equivalent; `-0.050959976` bits / `-3.47%` total work vs `neon-p256-a64-v1` at `124.322581879464998`, and `-0.069981340` bits vs `flat64-eqsum-v59` at `124.341603243933916`)  
**Algorithmic Success Probability:** `>= 0.39` (`p_gate * lo_run >= 39/100`, with `lo_run >= 0.999970754163365` and 6-instruction constant-time `gate_p256`)  
**Peak Memory:** `15.760 EiB` (`2^63.978166 B < 2^64 B`) per $G$-node, `8.027 EiB` (`2^63.004923 B < 2^64 B`) per $H$-node, `2^136.010445 B` cluster-wide  
**Preprocessing:** `<= 2^117.703661` units (fully charged inside `time_log2`)  
**Nonuniform Advice:** `0` bytes (`2^0 B`)

## Architecture Summary

`p256-flat64-v7-octad` executes strictly inside the role-separated private flat 64-bit scalar ARMv8.7-A (`+ls64+lse+rng`) cluster model `grid73_sep` (`N_H = 2^36 x 2^37 = 2^73` home/relay nodes and `N_G = 2^27 x 2^37 = 2^64` generator nodes) with zero shared remote lookup tables, zero `>64-bit` addressing, zero custom memory bridges, zero MMIO accelerators, zero remote atomics, and bounded 1-packet hardware FIFOs (`107,008 B/node`):

1. **Equal-Sum Octad (`r = 4, M_X = 8`, `16` leaves/$Y$) Inside Strictly `< 2^64 B` Private Flat-64 RAM:** Each $G$-node evaluates eight NIST P-256 elliptic curve points forming four equal-sum pairs ($x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = x_6 + x_7 = s \bmod p$) via four synergistic algebraic reductions that fit all local tables strictly under $2^{64}$ bytes (`15.760 EiB` total $G$-node RAM):
   - **2-Chain Depth-2 Tree Unpack (`fwd_octad_{pos|neg}_p256` + `bwd_octad_p256`):** Splits the four pair factors into two independent sign-paired prefix chains $P_A = \prod Q_{01}$ and $P_B = \prod Q_{23}$ ($Q_{01} = \sigma_Q(v_{01}^2 - d_{01}^2)$ with $\sigma_Q \in \{+1, -1\}$) inverted by a single shared `gfp_inv_p256` on $P_A P_B$ in `batch_y_driver_octad_p256`. Computing `Q_23 = Q_01 + sig_q*(2*delta*v_01 + K)` via a compact `2.625 PiB` 6-window `(43,43,43,43,43,41)` table eliminates a second squaring (`fwd_octad_{pos|neg}_p256`: `371` hot insns/octad, `47.6876` insts/inc), while `I_01` and `I_23` unpack to `(I_{p,0}, I_{p,1})` and `(I_{p,2}, I_{p,3})` via two `2.625 PiB` 6-window tables (`bwd_octad_p256`: `2,800` hot insns/octad, `353.0001` insts/inc). Precomputing `[u+c_1, u+c_3]` in `fwd_octad_{pos|neg}_p256` while `v_01` is register-resident (`ld64b` + `st64b` into `pbuf+128`) and packing `d_01^2` into `efold[0..1]+32` eliminate redundant spills.
   - **Alpha-Scaling Dual `(L_0, L_1)` / `(L_2, L_3)` Tables:** Defining $L_m(t) = (t - x_{2m+1})/(x_{2m} - x_{2m+1})$ yields $z_{2m} = I_{p,m} L_m(t)$ and $z_{2m+1} = z_{2m} - I_{p,m}$ with a deterministic universal double-borrow guard over $[0, 2^{256})^2$, eliminating all four 5-window `I_{p,m}` tables (`-3.00 EiB`) and replacing them with two `0.750 EiB` dual 5-window tables on pre-sliced $t$ (`(L_0, L_1)` pointers pre-computed into `Y_CTX[64..103]` once per cohort by `yprep_octad_p256`).
   - **Quadratic-Residue `s_0, s_4` Folding:** Because $p \equiv 3 \pmod 4$, flipping $X_0 \mapsto \pm X_0$ and $X_4 \mapsto \pm X_4$ after drawing $M$ guarantees $s_0^2 \equiv M y_0$ and $s_4^2 \equiv M y_4 \pmod p$ (choosing random signs on $s_0, s_4$ for exact uniformity on $\mathbb{F}_p^*$ over $(M, \sigma_0)$ and $(M, \sigma_4)$). Folding $K_0 = \sigma_Q \lambda_p 2^{-128} s_0 (x_0 - x_1)$ and $K_2 = \sigma_Q \lambda_p 2^{-128} s_4 (x_4 - x_5)$ into the two chain scales makes `MontSqr(z_0)` and `MontSqr(z_4)` output $u_0, u_4$ directly in standard form, replacing 50-instruction `comb_0`/`comb_4` with 31-instruction torus-only `c2_0`/`c2_4`.
2. **Explicit Scalar Delivery, Bounds-Checked Flushes, and Full Contiguous `DC ZVA`:** Cohort `Y_CTX` delivery is executed and billed explicitly via `ypipe_tx_pkt32_p256` and `y_pipe_step_p256` (`perY = 4.4011` insts/inc); `L_bo_flush_common` resets and flushes bounded local `HOP1_STAGE` queues through `tx_col_sched_p256` with zero out-of-range writes; and `zero_zva_2048` zeroes the full contiguous `8.000 EiB` `HH_TABLE` on every $H$-node (no interleaved quarter-zeroing).
3. **Zero-Heuristic Proofs:** Every branch expectation, 10-row centered torus error envelope (`[-10,+10]`, `[-5,+5]`, `[-5,+5]`), Carry-Invariant Thickened-Box Dominating Process, Fixed-Difference-Window + Degree-4 Pole-Divisor Fiber Lemma, unconditional zero-Weil-sum 4-collision Octad Phase-0 mining (`phase0.md`, closed-form rational Holder weight $w(s) = (m/q_p)^3$ and deterministic Stage-B 8-distinct-chain check), `K_DIR` table build, Chen-Stein survival, Abel-summation `L_LAG = 75` flush convolution, 2-slot Spitzer-Renewal probing with resampling coupling (`lemmas.md`), and RCB-2016 projective callbacks (`rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`) are certified in exact `fractions.Fraction` arithmetic in `ledger.py`.

## Exact Sensitivities (`ledger.py`)

- **Primary certified bound:** `124.271621903811852` (`434.896510` effective instructions per $X$-incidence)
- **`no-LS64` (4x `ldp`/`stp` per `ld64b`/`st64b`):** `124.583666042909019` (`+105.02` insts/inc)
- **`256B-ZVA` (`DCZID_EL0.BS = 6`):** `124.284664774225627` (`+3.95` insts/inc)
- **`sw8-13st` (complete 8-traffic-class radix-8 13-stage scalar-switched fabric with marker-wave quiescence):** `124.589220618369506` (`+107.10` insts/inc)

## Files and Reproduction

- `proof.md`, `lemmas.md`, `phase0.md`, `machine.md`: Complete zero-heuristic mathematical proof, supporting analytical lemmas, Phase-0 4-collision Octad proof, and memory/ISA/callback specifications.
- `field_fwd_p256.s`, `tbld_p256.s`, `fwd_octad_p256.s`, `bwd_octad_p256.s`, `relay1_p256.s`, `home_a_p256.s`, `home_b_p256.s`, `route_p256.s`: 8 ARMv8.7-A assembly units (`15,190` instructions, `60,760 B .text`, `clang -Werror` clean, `83/83` SP ops `0 mod 64`, `0` SIMD/FP, `0` `LD64B` overlaps).
- `encoding_audit.json`, `kernel_counts.py`, `ledger.py`: SHA-256 audit manifest and pure-`Fraction` certificate generator.
- `a64_sim.py`, `experiment.py`: Live AArch64 ISA/mesh/switch emulator and end-to-end verification suite.

Run isolated verification:
```bash
echo '{"seed": 20261209}' | python3 -I -B experiment.py
```

This is an analytical classical complexity bound, not a practical break of NIST P-256.
