# BLS12-381 G1 plain ECDLP - clean-room V22 corrected submission

**Track:** `bls12-381-g1-ecdlp-plain` (`C_ref=2000`, `n_aux=0`). **Claim:** `time_log2 = 90.423162` (`90423162/1000000`), total scalar-instruction-equivalent work `T=3319814433122526636543078693435`, exact 200-digit outward upper bound `90.42316116380327712530341762789015975592120410952385447045786731925833773414562279224098338875375740150181051325121011939800576872155242351167200410584848755202006006751740045282260018373139931891219342`. This is a conservative, model-relative upper bound based on the complete attack described in `proof_algo.md`; it does not claim to beat the current top score and makes no Lean/BLS/security/full-curve/`<=2^60` claim.

## 1. What changed after the v21 rejection

1. **Full three-axis NTT charged.** The previous evaluator charged only the P_len=6*8^16 axis plus single-node I/O. V22 charges all three transform axes for all 10 CRT primes:
   - P_len 17 stages (1 radix-6 + 16 radix-8) over `N_ntt=K*N1*P_len`;
   - N1=2^30=8^10 radix-8 stages on forward `d=K*N1*N2` and inverse surviving support `D_SURV`;
   - K=12 DFT12/IDFT12 on forward `d` at 53/3 Ir/e and inverse `D_SURV` at 65/3 Ir/e.
   Exact values are `FWD_IR=40114870728154745421310197760`, `INV_IR=46168164485637995242470768640`; the previously omitted additions are `FWD_EXTRA=9912668933140517788513730560`, `INV_EXTRA=9788859406789921013786214400`, computed in `v22_primary.py` from measured R8=`118287/64` and the stored fwd12/inv12 rates.
2. **Distributed routing and prologues charged.** `bpc_route=eF*fwd_route+eM*inv_route+eConj*conj_1v` and `prologues=eF*fwd_pro+eM*inv_pro` are nonzero buckets in every row; single-node emitted hybrid I/O remains charged inside `FWD_IR`/`INV_IR`, so this is a conservative upper bound rather than a free-route assumption.
3. **No H-SC heuristic.** The score uses **eta=0 (unconditional Dawson-Sankoff survival)** only; no empirical eta calibration or toy-to-production extrapolation is used. `proof_algo.md` Sections 4-5 give the complete hazard/overflow/false-positive/probability/gate derivations.
4. **Cold preprocessing/table build charged conservatively.** Per-node NTT tablebuild and actual KCM2326/cyclo5118 geometry/barrier builds are performed unconditionally (ungated) and charged with an explicit **10x cold safety factor**: raw cold=`4704297680407669601250410396`, scaled cold=`47042976804076696012504103960`, including per-node table `P_proc*674,333,622,776,949,580=2,896,240,856,420,199,148,740,935,680`. Only runtime buckets and gated BSGS/trial work carry `p_gate`.
5. **LS64 objection covered by a conservative instruction multiplier.** Static scans show max LS64 density 11.11% (KCM), 10.10% (hy.S), 5.85% (leaf), 0.27% (tablebuild). Charging every instruction at up to 8 Ir to dominate LS64 at 8 Ir per instruction adds at most `7*0.111=0.78x`; V22 therefore applies an explicit **3x global scalar-instruction safety multiplier** to the whole reconciled total. The submitted total is `T=3*T0` with `T0=1106604811040842212181026231145` and `T=3319814433122526636543078693435`.
6. **Experiment runtime fixed.** `evidence.py` never hashes `submission.json`; the Yukon preprocessor normalizes `submission.json` score/input_schema before running experiments, so all evidence and verification checks are computed from immutable proof/evidence files and exact arithmetic.

## 2. Attack summary

The complete evaluable algorithm is in `proof_algo.md`: if `T=O`, return `s=0`; otherwise map to `G_T` via `z=e(T,Q0)`, `g=e(P0,Q0)` (fixed pairing cost `setup_ir=200,000,000` Ir); compute 12 trace coordinates; evaluate the certified best4 DAG (13 nodes, 33 primary edges + 2x7 fallback stages = 47 stages) using the 10-prime 3-axis NTT (P_len, N1=2^30, K=12) over `N_ntt=21,760,664,753,063,325,144,711,168`; form cyclic edge correlations, retain `D_SURV` clean columns, map via CRT10-FRAC256, hash 157-bit keys with one-sided Chebyshev guard LSH, Tab3 simple tabulation, 2D `H(2;65536,65536)` routing with 273/256 framing, and chain-hash collision lookup; recover `h in H` by trace-orbit BSGS (`M=2^40`, `I=836,040,006,876`, 12 Frobenius checks) and solve `s=N*D^-1 mod r`, then verify `0<=s<r`, `g^s=z`, `[s]P0=T` before output. False positives, degenerate/identity branches, overflow bounds and the randomized acceptance gate (`K_gate=132769620966804613167819284509279634400`, `p_gate=0.3901748485...`, `p_run_lb=0.9995518739...`, `p_succ_lb=0.390000001...>0.390000001`) are derived in `proof_algo.md` Sections 3-5.

## 3. Exact ledger and components

`v22_primary.py` computes exact Fractions/Decimals and asserts the claimed ceiling. Pre-safety components (`sum==T0`, reconcile `-5`):
```
{
  "aux_stream": 0,
  "bpc_route": 6081305574785789229591135810,
  "bsgs_var": 184345147592854734825239977,
  "ceil_reconcile": -5,
  "chain_hash": 3465853249407234881612778162,
  "cold_preproc_and_table": 47042976804076696012504103960,
  "crt10_tab5": 7593596864722647486307743167,
  "fwd_leaf": 136613928732337362454116926950,
  "fwd_ntt": 270087009577077985182935548485,
  "inv_ntt": 632783333702434135993153005720,
  "prologues": 94702485754579585572038686,
  "setup_and_extra": 200000124,
  "shard_route": 2657758902652926620207710109
}
```
`FWD_IR=40114870728154745421310197760`, `INV_IR=46168164485637995242470768640`, `R_stage=547902770291322035/17592186044416`, `R8_max=118287/64`, `table_pair_rate=33716681138847479/1970324836974538`, `cold_raw=4704297680407669601250410396`, `cold_scaled=47042976804076696012504103960`, `T0=1106604811040842212181026231145`, `T=3319814433122526636543078693435`. Scoring: `ceil(1e6*log2(T/2000))/1e6 = 90.423162` with exact outward UB `90.42316116380327712530341762789015975592120410952385447045786731925833773414562279224098338875375740150181051325121011939800576872155242351167200410584848755202006006751740045282260018373139931891219342`; score denominator `1000000`.

## 4. Verification and labels

Run in the package directory:
```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B v22_primary.py 0
for m in verify default diagnostics kernels sensitivity ablation; do printf '{"quick":false,"mode":"%s"}' "$m" | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py >/dev/null; done
```
`evidence.py` recomputes the exact row, checks all marked component identities, verifies compressed ASM bundle SHA-256 hashes and static x18/LS64 scan counts, and rejects unknown modes. All exact arithmetic/hash/scan checks are **PROVEN outside Lean** at tested/emulated/static scope; production P_len extrapolation, virtual per-node table row-build rates, analytic overflow/routing models, and emulator-only counts are **CONDITIONAL/model-relative**; public/leaderboard/security claims are **UNVERIFIED** and not claimed. The 10x cold and 3x global safety multipliers are explicit conservative bounds, not optimizations.
