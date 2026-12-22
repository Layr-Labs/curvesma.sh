# P256-STB-v6 Octad-CAS (`p256-stb-v6-octad-cas`)

## Summary

- **Track:** `p256-ecdlp` (NIST P-256 ECDLP under `classical-group-work-v2`, `C = 1,000` scalar ARMv8.7-A instructions per target-group-operation equivalent, success probability `>= 0.39`).
- **Claimed Score:** **`123.659710860721992`** (`-681.89 mbit`, **`37.67%`** total work reduction vs incumbent `flat64-eqsum-v59` `124.341603243933916`, **`-23.18 mbit`** vs `p256-stb-v5-octad-cas` `123.682888671494659`).
- **Exact Rational Certificate:** `15457463857590249/125000000000000` with pure-`Fraction` `log2` enclosure `[123.659710860721991852, 123.659710860721991853]` (`E_run <= 285.061397` effective scalar ARMv8.7-A instructions/incidence, `p_gate <= 0.390010984717139`, `lo_run >= 0.999971834851917`).
- **Architecture (`P256-STB-v6-Octad`, Direct-Home AXI5 CAS):**
  1. **`r = 4` Equal-Sum Dual-Octad Pipeline (`M_X = 16` X-points/G-node, `18`-bank `100`-bit `K_FWD`, pre-offset `x20 = Y_CTX + 320`, unified 6-bank `L_0..L_3`, zero-spill `I_{p,2}` & `I_{p,3}`, zero-`mov` `L_3`):** Cuts `fwd` to **`31.3751`** insns/inc and `bwd` to **`248.7501`** insns/inc (`-4.50`/inc vs v5) with `x19 = R256_TRIG` pinned throughout.
  2. **Carry-Extended 5-Table Toom-3 `Q_TBL_TOOM3 (96+96+64, c_ext in [-1, 3])` (`57` hot body insns, `72` standalone, `15`-insn prep `v_3 = 2(v_1 + c) - a` using `adc ..., x15`, `0` `LD64B` overlaps):** Defers all `4` `z_{2m}` `efold[c]` carries (`x15 in [0, 3]`) and branchless `sbc x30, x15, xzr` odd-leaf carries (`x30 in [-1, 3]`, eliminating all `4` `b.cs +p` branches; `x30` preserved at `[sp, #336]` across cold `1.3%` even-leaf CAS overflow) straight into `Q_TBL_TOOM3` with zero growth in `T_0..T_3` (`13 * 2^96 + 8 * 2^64` billed rows/X -> `STB_SHARD = 248.02 GiB/H-node`, exact `[-9, +9]` 3-limb torus error).
  3. **81/87-Insn Zero-Overlap `RED256_3WIN` (`mul_red256_v5_fn`, `87` hot body insns, `108` total; `81` insns on all `4` `z_{2m}` multiplies with deferred `efold`, `0` cold branches on leaf path, `0` `LD64B` overlaps):** Places schoolbook low limbs `L` in `(x16, x17, x29, x30)` across `mul_red256_v5_fn` and all `9` `bwd_k8` multiplies, freeing `x0..x7` for overlap-free `ld64b x0, [x12/x13]` and `ld64b x8, [x0]`.
  4. **Complete Unconditional Zero-Weil-Sum `r = 4` 4-Collision Octad Phase-0 Proof ([phase0.md](phase0.md)):** Uses exact closed-form rational Holder weight $w(s) = (m/q_p)^3$ ($\sum w^{4/3}$ rational, asymptotically tight to $1/5$), deterministic Stage-B 8-distinct-chain check (`delta_p0_samechain_oct == 0` identically, zero 3-wise chain assumption), opposite-sign Efron-Stein variance, and 8-point extended full-pool Sidon bounds (`mu_oct_lb >= 262271513.0`, `285.9x` margin, `delta_phase0 <= 4.9881e-07`).
  5. **Direct-Home AXI5 CAS (`N_H = 2^89, HB = 44, HB_OVF = 41, N_G = 2^57 < 2^58`):** Halves CAS inline overflow rate (`2^133` global inline slots) with zero-`bfi` contiguous 11-bit tag `L0[30:20]` (`tst x11, #0x7FF00000`) + 20-bit guard `L0[19:0]` (exact `158.643`-bit filter), wrap-free `tbz #63` `H_OVF_CUR` clamp, `orr x8, x8, #1` bit-0 guard, `mov x15, #0` CAS-miss invariant, `dsb sy` before barrier, ZERO remote `SWP`, and local H-node `home_ovf_scan_p256` (`313` steps).

## Document Index

- [proof.md](proof.md): End-to-end work accounting, exact pure-`Fraction` cost ledger, failure-tail budget, and sensitivity tables.
- [machine.md](machine.md): Scalar ARMv8.7-A execution model, explicit AXI5 remote-atomic & shared T-bank declaration, strictly disjoint `< 2^64 B` flat virtual memory maps, and native `cs-arm64` ELF / Valgrind `Ir` verification.
- [lemmas.md](lemmas.md): Exact `Q_TBL_TOOM3 (96+96+64)` interpolation & `15`-insn prep proof, `RED256_3WIN` WLT bound, `r = 4` Newton `J_4/J_3/J_2` & Level-2 Lagrange `L_0..L_3` identities, `[-9, +9]` torus envelope, and Chen-Stein survival bounds.
- [phase0.md](phase0.md): Complete unconditional zero-Weil-sum `r = 4` 4-collision Equal-Sum Octad Phase-0 mining proof (`N_P0 = 2^73`, exact rational Holder, deterministic 8-distinct-chain Stage B).

## Reproducibility

```bash
python3 -I -B experiment.py
python3 -I -B ledger.py
```

Both flat layout and Docker `/snapshot/experiment.py + /snapshot/files/*` layout are supported and verified.
