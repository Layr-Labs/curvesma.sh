# `RANK-BRIDGE.md`: exact 1D-kernel rank bridge (`H-SM`, `H-R`, Cauchy-Binet Gram, `H-X`)

## 1. Separated Premises

The purged $A_{\mathrm{rect}}=[M_{\mathrm{prod}}\mid S_{\mathrm{prod}}]$ follows zero-loss `_dc`-guarded Markowitz merge (`TEXC_REL=2^{-22}`, $W=13.0\le19.5=W_{\mathrm{row}}$) and unit-lower-triangular $L_{\mathrm{rec}}$. `verify_tower_algebra_and_crt` verifies `H-SM`; the residual class-group/unit-log rank premise is explicit (random $W_f,W_g$ preserve rank 5 w.p. $\ge1-5/r$). `H-R` asserts $\operatorname{rank}(M_{\mathrm{prod}})=c_{\mathrm{live}}$ and $\operatorname{rank}(A_{\mathrm{rect}})=c_{\mathrm{live}}+4$, so the kernel is the true 1D span. Cauchy-Binet gives $\Pr[\det(M_g)=0]\le c_{\mathrm{live}}/2^{64}$; `H-X` and `hx_z6.py` lines 159–220 prove deterministic `PM-Basis` extraction of the kernel log vector.

## 2. Live UNPLANTED Checks (`hx_z6.py`)

`seed=901`: `unplanted_two_sided_5sm_bw_check` gives ranks $M=M_g=59$, $A_{\mathrm{rect}}=63$, 4-SM `ker_dim=0`, BW ranks $C_d=O_e=59$, $\operatorname{rank}(R')=4$, exact 1D kernel on `68/68` rels (`[245]`), live DLP $275^{468}\equiv679\pmod{1187}$; `z6_schur_operator_check` gives `prod_eq_schur=adj_eq_schur_T=gram_symmetric=True`, ranks $M_{\mathrm{prod}}=M_g=63$, `cauchy_binet_full_rank_ok=True` (parameters in `hx_z6.py`).
