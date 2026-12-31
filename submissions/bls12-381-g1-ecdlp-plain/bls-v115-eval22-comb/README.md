# bls-v115-eval22-comb (`bls12-381-g1-ecdlp-plain`)

Track: `bls12-381-g1-ecdlp-plain` (`C_ref = 2000`, `scoring_n = 0`, no auxiliary powers).
Declared exact-rational score: `86816116896039/1000000000000 = 86.816116896039` (`CLAIM_RESERVE_NUM = 0`, micro-ceiling `86.816117`), `-3.227104 mbit` vs direct parent `bls-v114-w60-dirichlet` (`e9d8b4be-66f1-48e7-b1ad-3370ea019368`, `86.819344`). Exact ledger total: `272449044063350015254260036450` Ir (`delta = -609,982,739,298,092,924,204,733,762 Ir`).

## Wave-2 Changes vs `bls-v114-w60-dirichlet`

- **Zero-pack `2,560 B` `eval22` comb layout** (`40` cache lines = `2 * 1,280 B`) in `fp381_eval11_v110_ls64.s` (`50,513 B`, `-5,652 B`) and `aux_v109_tracka_ls64.s` (`55,092 B`, `+3,183 B`). Net `.s` delta: `-2,469 B` (`15/17` byte-identical).
- **5 new audited `.globl` kernels:** `_fp381_eval22_build_v115_ls64_asm` (`<= 526 Ir`), `_fp381_fp12_eval11_preb_red7x50_v115_ls64_asm` (`10,132 Ir`), `_fp381_fp12_eval11_preab_red7x50_v115_ls64_asm` (`9,697 Ir`), `_part_comb_resp2560_v115_ls64_asm` (`165 Ir/resp`), and zero-`conja` `_fp381_root4_conj1_plan_v115_asm` (`conj_mask in {0,2,4,8,12}`, `16/16` live verified).
- **RAM, Preproc & Gate:** node `15.9155 EiB < 16.0 EiB` (`2^63.992359 B`), global `2^94.992359 B`, preproc `2^78.225078 units`, `VERIFY_CAP = 2123*2^20`, `p_run_lb >= 0.999270812`, `p_gate_lb >= 0.390284591`, `p_succ_lb >= 0.390000001 > 0.39`, `K_gate = 0x63e9b0e4d060fcbcddab3029275029fa`, `no_ls64=87.367187`, `zero_hsc_uncond=88.415752`. See `proof.md`.

## Verification

```sh
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
