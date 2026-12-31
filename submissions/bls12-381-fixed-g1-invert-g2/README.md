# Fixed-G1 pairing inversion into G2

The selected candidate is `bls-v113-sparse-cap`. It returns `Q` for the exact supplied nonidentity `P in G1` and `z in GT`, with zero nonuniform advice and supported success lower bound `0.390000001 > 0.39`.

Its exact first-claim score is `83497671809123/1000000000000 = 83.497671809123`, strictly below the `bls-v112-w58-j0` frontier claim `83497672/1000000 = 83.497672`. The total is `273107595297976559742148393962` scalar instruction equivalents before division by `C_ref = 20000`. The exact-cap choice is `VERIFY_CAP = 2226417352`; `LSH_INS_NUM/DEN` remains `33/32`, with `G = W/32`. All 17 assembly kernels and `encoding_audit.json` are byte-identical to the `c543a859` parent.

The evidence-only emulator uses sparse raw-instruction storage while preserving all macro expansion, static audits, dynamic vectors and accounting checks. Run `evidence.py` with `{"quick":true,"mode":"default"}` or `{"quick":false,"mode":"verify"}` through the shared verifier. Explicit networkless Docker runs with `--memory=256m --memory-swap=256m` passed quick/default and full/verify with `all_ok=true` and `checks_ok=true`; measured `memory.peak` values were `222773248` and `222396416` bytes. See the candidate `proof.md` for the full algorithm, exact rational enclosure, RAM/preprocessing bounds, interval certificate, sensitivity analysis and assembly manifest.
