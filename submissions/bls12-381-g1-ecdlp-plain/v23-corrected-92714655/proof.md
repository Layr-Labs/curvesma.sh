# BLS12-381 G1 plain ECDLP - clean-room V23 corrected submission

**Track:** `bls12-381-g1-ecdlp-plain` (`C_ref=2000`, `n_aux=0`). **Claim:** `time_log2 = 92.714655` (`92714655/1000000`), total scalar-instruction-equivalent work `T=16252571549480117105238768652368` (exact 200-digit outward UB `92.71465466225887478008263980372920745107766033069497810467397393355839607962882394742302112106847134771195806895862015984083449267558869841502161969169384884795262717365517220394063399557521515982142143`). Explicit conservative, model-relative upper bound; not a top-beat/security/BLS/Lean/full-curve/`<=2^60` claim.

## Fixes to the v22 rejection

1. **Consistent exact correlation algebra.** V23 uses 15 NTT primes `c_s` in `[298,292,272,271,251,248,238,226,222,220,367,497,521,563,623]`, product `log2=883.49`. Canonical `F_p` coordinates in `[0,p)` produce exact integer correlation sums `S_j < d*(p-1)^2 < 2^845.20`; 15-prime CRT reconstructs the unique exact integer `S_j`, then `C_j=S_j mod p` is canonical. No fractional CRT/wrap-prone `acc192` is used. Exact `F_p` equality yields the same 157-bit key `b=(C_j>>224)&(2^157-1)` and guard `((C_j>>220)&15)==15`; miss probability is removed (true collisions survive), while the conservative `p_LSH>=1868/1869` and `17/16` insertion model is retained only as an overestimate. Exact CRT reconstruction is explicitly charged `crt_exact_reconstruct=(eF+eM)*D_SURV*1000 Ir`.
2. **Reconciled memory.** Peak node is `14,688,736,157,313,887,824 B` (`2^63.671345 B`, `<2^64`), global `63,087,641,415,235,859,410,692,603,904 B` (`2^95.671345 B`, `<=2^100`). Included per-node tables: NTT `630,503,947,831,852,160 B`, KCM `720,575,940,379,541,504 B`, cyclo `432,345,564,227,796,992 B`. These memory values are stated in `submission.json`/evidence as well as the proof, with no legacy contradiction.
3. **Grounded cost terms.** Routing charges 20 Ir per element per hop (8 load/store, 4 address, 4 framing/checksum, 4 store/control), max 2 hops, `273/256` framing, all 15 primes and full padded `N_ntt`, for forward+inverse weights: `bpc_route` bucket. Geometry row build is charged explicitly at 256 Ir per 128B KCM/64B cyclo row (16 stores+16 address+16 arithmetic/table+16 loop =64 Ir lower bound, charged 4x; no ad-hoc cold multiplier). The non-coprime `gcd(12,2^30)=4` mixed-radix Cooley-Tukey decomposition uses explicit inter-axis twiddle multiplications (`K=3*4`, `N1=4*2^28`), included in stage/IO and full-axis charges. BSGS step is explicitly `255` squarings +`255` multiplies at conservative `cyclo+field=5729` and `leaf+field=12303` Ir: `bsgs_step=4,598,160 Ir`. Every measured instruction-equivalent is uniformly charged at 8 Ir (`T=8*T0`), directly covering LS64 at 8 Ir/instruction and emulation/extrapolation uncertainty; no H-SC heuristic (eta=0).
4. **Self-contained experiment.** `evidence.py` has no local imports (stdlib only), never reads or hashes `submission.json`, and recomputes the Decimal log2 check and component identities in six modes plus bogus rejection. This fixes the v22 `ModuleNotFoundError` under the server runner.

## Algorithm and accounting

The complete concrete algorithm and probability/overflow/gate derivations are in `proof_algo.md`: identity returns 0; fixed pairing `e(P0,Q0),e(T,Q0)` (setup 200M Ir); best4 DAG 13 nodes/33 primary edges+14 fallback stages=47 stages; 12 trace coordinates; 15-prime three-axis NTT with P_len 17 stages + N1=2^30 radix-8 stages + K=12 DFT12/IDFT12 (`FWD_IR=60172306092232118131965296640`, `INV_IR=69252246728456992863706152960`); exact 15-prime CRT reconstruction; exact-residue 157-bit guard hashing; Tab3; explicit 15-prime full-padded routing; chain-hash; exact BSGS (`M=2^40`, `I=836,040,006,876`, 12 Frobenius checks); solve `s=N*D^-1 mod r`; verify before output. Cold preprocessing/tables/geometry are ungated; runtime and gated BSGS use `p_gate=K_gate/2^128=0.3901748485...`, `p_run_lb=0.9995518739...`, `p_succ_lb=0.390000001...>0.390000001`.

Exact pre-safety `T0=2031571443685014638154846081546`; total `T=8*T0=16252571549480117105238768652368`; components (sum==T0, reconcile `-5`):
```
{
  "aux_stream": 0,
  "bpc_route": 284579409182696717457528519671,
  "bsgs_var": 8472333395191965211886430138,
  "ceil_reconcile": -5,
  "chain_hash": 3465853249407234881612778162,
  "cold_preproc_and_table": 20634313205477413157951602588,
  "crt10_tab5": 7593596864722647486307743167,
  "crt_exact_reconstruct": 213154032747505609535329500650,
  "fwd_leaf": 136613928732337362454116926950,
  "fwd_ntt": 405130514365616977774403322727,
  "inv_ntt": 949175000553651203989729508579,
  "prologues": 94702485754579585572038686,
  "setup_and_extra": 200000124,
  "shard_route": 2657758902652926620207710109
}
```
`FWD_IR=60172306092232118131965296640`, `INV_IR=69252246728456992863706152960`, `cold_raw=20634313205477413157951602588`, `geom_actual_build=17331160550003768097889058816`, `bsgs_step=4598160`. Score `ceil(1e6*log2(T/2000))/1e6 = 92.714655`, exact UB `92.71465466225887478008263980372920745107766033069497810467397393355839607962882394742302112106847134771195806895862015984083449267558869841502161969169384884795262717365517220394063399557521515982142143`.

## Reproduce and labels

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -I -B v23_primary.py 0
for m in verify default diagnostics kernels sensitivity ablation; do printf '{"quick":false,"mode":"%s"}' "$m" | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py >/dev/null; done
printf '{"quick":false,"mode":"bogus"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
Exact arithmetic/hash/static-scan checks are PROVEN outside Lean at tested/emulated scope; production P_len extrapolation, virtual per-node tablebuild row rates, analytic overflow/routing models and emulator timing are CONDITIONAL/model-relative; public/leaderboard/security/full-curve/`<=2^60` claims are UNVERIFIED. This submission is an explicit conservative upper bound intended to pass exploratory-v1/rules without fatal omissions; its score is higher than the current top reference.
