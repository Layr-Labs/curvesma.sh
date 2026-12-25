# BN254 `bn254-pairing-inversion` v3000-thmA1 Proof & Transparency Ledger

- **Claim (`FIX-U`):** `E[W] <= 2^71.184330132 u` (`"71184330132"/"1000000000"`, `exp_run=72.542781217`, `gate_K=7194244577235879602`, `p_run>=0.999998`, `p_succ>0.39`).
- **Deltas:** **`-160.479 mbit`** vs armored `v2800` `CZ(-gamma)` (`71.344809268 u`); **`-201.237 mbit`** vs `35c90e21`/`47ab57fb` (`71.385567412 u`).
- **Mandatory Sensitivity Rows (Same Armored `v2800` Codebase & Kernels):**
  - `cz_minus_gamma` (`use_thm_a1=False, use_db=True`): **`71.344809268 u`** (`+160.479 mbit`)
  - `plain_dickman_rho` (`use_thm_a1=False, use_db=False`): **`71.197467584 u`** (`+13.137 mbit`)
  - `no_ls64_scalar`: **`71.324779 u`** (`+140.448 mbit`)
- **Tower, ISA & Curve:** BN254 `(6,2)` `MONIC_M1` Special-exTNFS (`C=20,000`, pure scalar ARMv8.7-A+LS64+LSE, `0` SIMD/FP/SVE/`x18`/`ADRP`/libc/LS64-overlap, `18/18` dual-target `clang -Werror`). All kernels (`64x64` JointVor `W24_L1_64=0.6865`, `c6` pass on all 4 `ak(...)` branches, `Q14` `_dr` fix, `z=11` fast default) and 186-run `W26-LA` (`AR=128,W=18.0,col_lost_dyn=0`) ladder are **identical** to armored `v2800`.

## 1. Theorem A1 (3-Layer Explicit Honesty Disclosure)
`v2200b`..`v2800` apply `Cl(u, log2 x) = rho(u) - gamma*rho(u-1)/ln(x)` (`CZ(-gamma)`), whose sign is opposite to the true de Bruijn-Hildebrand-Saias correction `+(1-gamma)*rho(u-1)/ln(x)` (`1-gamma=+0.4228>0`).
1. **Layer 1 -- Integer Smoothness (UNCONDITIONAL):** `fd_bounds.py::thm_a1_lb()` runs live (~2.8s) in 50-digit `Decimal` via Hildebrand + Dusart (2018) Thm 4.2 (`|theta(t)-t|<=151.3*t/(ln t)^4`), `P_0=1,000,000`, `M=1,200`, `um=7.5`, `h=1/1200<1/log2(y)`, `L1W6-F1` fixed (`ROUND_CEILING` on `denom_hi=u_hi-term1_lo`), `*(1-1e-14)` downward rounding. Zero blob; `0/908,080` violations at `y in {128,256,512,1024}`.
2. **Layer 2 -- `O_{K_h}` Transfer (GRH-CONDITIONAL):** Assumes **GRH** (Grenie-Molteni 2019: `|psi_{K_h}(t)-t|/t<=6.34e-3` at `t=10^10`) + standard NFS/TNFS heuristic.
3. **Layer 3 -- Scope:** Saves **0 AArch64 insns** vs `v2800` (`is_algorithmic_cut = false`); `P_0=2M..10.54M` tightens further (`~-6..-29 mbit`).

## 2. Ledger (`log2 u`, Verbatim Synced to `declared.json`) & Flat-64 RAM
`log2_V=84.443043`, `collection=72.408922864`, `two_logs=68.493006608`, `lists=67.155533280`, `la=62.316568320`, `gen=57.801233648`, `split=63.697296465`, `misc=61.800726437`, `fb=61.018961780`, `sm=60.258000942`, `gtree=59.967212171`, `wrapper=53.712288`, `cert=50.000001`, `canon=49.878221054`, `log_reconstruct=45.970288563`, `chi_setup=35.712287621`, `verify=11.000001`.
RAM: `emit=63.5493`, `list=63.9189`, `f_node=63.3942`, `score=54.5837`, `total=98.0335<100`.
