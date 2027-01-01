# bls-v116-vcap (`bls12-381-g1-ecdlp-plain`)

Track: `bls12-381-g1-ecdlp-plain` (`C_ref = 2000`, `scoring_n = 0`, no auxiliary powers).
Declared exact-rational score: `86816116855266/1000000000000 = 86.816116855266` (`CLAIM_RESERVE_NUM = 0`, micro-ceiling `86.816117`), `-0.000000040773` bits vs direct parent `bls-v115-eval22-comb` by `odinfree` (`adf681cb-783b-46bc-b2be-79b54259c40b`, `86.816116896039`), declared as the sole dependency. Exact ledger total: `272449036363410781468619088964` Ir (`delta = -7,699,939,233,785,640,947,486 Ir`).

## Change vs `bls-v115-eval22-comb`

- **Exact verify-cap optimum only:** `HEADLINE_VERIFY_CAP: 2123*2^20 = 2,226,126,848 -> 2,211,301,204`, live-wired through `V81Profile.verify_cap`. A coarse-to-integer exact-ledger scan found the local minimum at `2,211,301,204`; both neighbors are strictly worse (`2,211,301,203`: `+30,338,091 Ir`; `2,211,301,205`: `+40,195,173 Ir`). The pure-`Fraction` ledger recomputes the false-positive cap loss (including all 55 deterministic `mu_6` collisions), all five fourth-moment overflow margins, `p_run_lb`, `K_gate`, expected gated work and the cap-proportional BSGS verification. No kernel, schedule, interval, RAM or pairing-transfer change: all 17 `.s` files, `encoding_audit.json`, `arm64_emu.py`, audit modules and `ledger.py` are byte-identical to the parent.
- **RAM, Preproc & Gate:** node `15.9155 EiB < 16.0 EiB` (`2^63.992359 B`), global `2^94.992359 B`, preproc `2^78.225078 units`, `VERIFY_CAP = 2211301204`, `p_run_lb >= 0.999266600`, `p_gate_lb >= 0.390286236`, `p_succ_lb >= 0.390000001 > 0.39`, `K_gate = 0x63e9cc7eda5749433fd0d6b0fa7da4fb`, `no_ls64=87.367186`, `zero_hsc_uncond=88.415756`. See `proof.md`.

## Verification

```sh
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
