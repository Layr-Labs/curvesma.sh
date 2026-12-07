"""H5 Fano-charge sensitivity for the CM-STNFS descent (evidence only).

Re-runs this package's own descent evaluator (q15_descent16.evaluate) at
several charged Fano factors F = 1 / NB_ALPHA and prints Phi_tree, the
expected number of boot runs, and the live two-log work for each.  The
package's charged operating point is F = 2.5 (NB_ALPHA = 0.4, hard-coded in
q15_descent16.py and mirrored in cm_data.json / proof.md); the other rows
only measure how the Boole/Wald bound moves if a larger factor is charged.
Pure standard library.  Prints exactly one JSON object on stdout.
"""
import base64
import json
import lzma
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import q15_descent16 as DS


def main():
    st = json.loads(
        lzma.decompress(base64.b85decode("".join((HERE / "q15_stats.b85").read_text().split()))).decode()
    )
    rows = []
    for fano in (2.0, 2.5, 3.0, 4.0):
        pm = DS.P()
        DS.load_stats(st, pm)
        pm.NB_ALPHA = 1.0 / fano
        pm.MAX_PHI_TREE = 0.99
        res = DS.evaluate(pm, DS.PLAN16, DS.BOOT16, eval_cost=True)
        boot = res["boot"]
        rows.append(
            {
                "fano_charge": fano,
                "nb_alpha": round(pm.NB_ALPHA, 6),
                "phi_tree": round(boot["phi_tree"], 6),
                "e_boot_runs": round(boot["e_boot_runs"], 6),
                "two_log_units": round(res["two_log_units"], 6),
                "charged": fano == 2.5,
            }
        )
    print(json.dumps({"h5_fano_sensitivity": rows}, separators=(",", ":")))


if __name__ == "__main__":
    main()
