"""plan16_shape.py -- production shape ratios of the shipped PLAN16 (read from the package tables)."""
import sys, json, base64, lzma, math
from pathlib import Path
PKG = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(PKG))
import q15_descent16 as Q
st = json.loads(lzma.decompress(base64.b85decode("".join((PKG / "q15_stats.b85").read_text().split()))).decode())
Pm = Q.P(); Q.load_stats(st, Pm); Pm.MESH = 384; Pm.TRUNC = 0.0
LX = Pm.LX
out = dict(LX_over_b0=[], n_over_b0=[], nA_over_n=[], nA_over_LX=[], n_over_LX=[], S_over_b0=[], u_f=[], kAkB=[])
for (b0, side), (n, iA, kA, kB, R) in sorted(Q.PLAN16.items()):
    h = (n - LX) / Pm.MESH if n > LX else 0.0
    nA = LX + iA * h if n > LX else LX
    S = math.log2(Q.load_cells()[R])
    out["LX_over_b0"].append(round(LX / b0, 4))
    out["n_over_b0"].append(round(n / b0, 4))
    if kA > 0:
        out["nA_over_n"].append(round(nA / n, 4))
        out["nA_over_LX"].append(round(nA / LX, 4))
    if kB > 0:
        out["n_over_LX"].append(round(n / LX, 4))
    out["S_over_b0"].append(round(S / b0, 4))
    out["kAkB"].append((kA, kB))
    c_hi = (min(b0 + Pm.BIN, Pm.LMAX) + S) / 16.0
    nf = 72.0 * c_hi - (b0 if side == "f" else 0.0)
    ng = 24.0 * c_hi + Pm.LOG2U8 - (b0 if side == "g" else 0.0)
    out["u_f"].append(round((nf if side == "f" else ng) / LX, 2))
r = {k: [min(v), max(v)] for k, v in out.items() if k != "kAkB"}
from collections import Counter
print(json.dumps(r))
print("kAkB counts", sorted(Counter(out["kAkB"]).items(), key=lambda x: -x[1]))
print("special-side u = (N_special/q)/LX range", r["u_f"], "median", sorted(out["u_f"])[len(out["u_f"]) // 2])
lb, nA, n, kA, kB = 18, 24, 28, 3, 1
print("miniature: LX/b0 %.4f n/b0 %.4f nA/n %.4f nA/LX %.4f n/LX %.4f S/b0 at 2^13 %.4f at 2^16 %.4f" % (lb / 29, n / 29, nA / n, nA / lb, n / lb, 13 / 29, 16 / 29))
