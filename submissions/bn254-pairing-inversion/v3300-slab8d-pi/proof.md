# BN254 `bn254-pairing-inversion` v3300-slab8d-w28-pi Proof
## 1. Cost Model, FIX-U & Sensitivities
BN254 (`k=12, log2(p^12)=3048`), (6,2) MONIC_M1 C_6 exTNFS `h(t)=t^6-2t^5+t^4+2t^3-4t+3` (`disc=-184832`), scalar ARMv8.7-A+LS64+LSE (`C_ref=20000`, 0 SIMD/FP/SVE/x18/ADRP/libc). FIX-U: `gate_K=7194244577235879602` (`p_succ=0.999998>0.39`), `exp_run=72.438975409`, claim **`71.080524324 u`** (`"71080524324"/"1000000000"`). Preprocessing is `72.438975409` log2 u (all one-target setup included). Sensitivities: `no_ls64_scalar=71.222575`, `no_lse_scalar=71.768344`, `cz_minus_gamma=71.317709`, `plain_dickman=71.168821`.
Lineage: fused from `a930b947-755f-40e1-beff-787352efc117` (71.086436647, W27 8D-o4 slab) and `b8d5afc6-6d1c-4c77-8428-5a60db4f3c3c` (71.098419351, W28 stack).
## 2. Smoothness (Layer 1 Unconditional + Layer 2 NFS Heuristic)
Layer 1 (`fd_bounds.py::thm_a1_lb`): live certified float64 `math.sumprod` prover (`P0=10.54M, M=6000, nb=16, um=7.35, pd=1-1e-11, pu=1+1e-11`) lower-bounds rational `Psi_Z(y^u,y)/y^u` via Hildebrand + Buthe (2018) Thm 2 + Dusart (2018) Thm 4.2.
Layer 2 (standard NFS/TNFS heuristic): Murphy-alpha-adjusted norms modeled as random integers (`log2_V=84.360067`, `Ra=309.62`).
## 3. Stacked W27 + W28 Upgrades
- W27 `8D-o4` slab (`p in [40.5,44.5]`, `det(U)=-1`, `Ra_live=309.5<=309.62<317`): 144 live lattices, `u3=3.10202<=3.1025`, `grand_miss=0`.
- W28 `CLAT_1040` (`z=40`, SHA-256 `w23_clat` + 52-lat live spot; full 1040-lat in `filtsim:ht,n=40`): `[44.5,66.25]` `u3=4.43181<=4.4320` (`nols64<=4.9800, nolse<=7.3950`).
- W28 `S4_CY_DAG` (`936/468`-node `Kc/Kd`, SHA-256 `5ce6a50ef8c6b46a...`, strict `max(_6v,w27_s4_ram_b)<2^63`): `two_logs=68.354531162`.
- W28 `K1/K2/K3`: `crt14` 435->456.75<=457.0, `pack14` 203->15.225<=15.25, `la_u192` 223->273.05<=274.0, `mont4` 151->158.55<=159.0.
## 4. Ledger (`log2 u`, ceil9) & RAM
Cell=4.742755 (rep=0.897176, b2=3.121870, lll=0.086879, sz=0.200769, cof=0.436062). collection=72.318079917 chi_setup=35.712287621 la=62.311928446 gen=56.558514972 lists=66.544218568 two_logs=68.354531162 canon=49.878190810 sm=60.258000223 misc=61.793020158 fb=61.018961780 split=63.696798795 gtree=59.966832426 log_reconstruct=45.970287843 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
RAM: score_node=63.9851 list=63.9189 emit=63.5493 f_node=63.3942 total=95.8510<100.
Kernels SHA-256(16): kernels_desc.s:2df892ce548218cb kernels_pt.s:72174ce76d8a821f kernels_v32.s:05391d890ff1a30d kernels_w11_boot_ecm.s:04136895aa728241 kernels_w11_cof_b15.s:4a2e5facb7c3df29 kernels_w11_dmr.s:0af452241c55575b kernels_w11_s4.s:598628331c9b890f kernels_w23.s:f195e328f28f5f74 kernels_w27.s:00eeea4cf3556078
Output row (pairing inversion): output=11.761902224 log2 u (KP=69456896 / C_ref=20000).
