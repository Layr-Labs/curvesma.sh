"""Single-command reproducible runner for the verified 7-prime Shoup-Solinas CRT7 NTT engine
(876-bit basis, all m <= 127 so 2*q < 2^128, all NTT lengths >= 2^51).
Runs:
  1. Crandall-fast Solinas trinomial fwd_modq7 & dynamic MUL benchmark
  2. Shoup-Solinas fixed-twiddle mul (8,064 exact tests, zero-MUL lo_qq)
  3. End-to-end deg-16 CRT7 poly mul, subproduct tree, and Newton inverse mod X^16
  4. Brent-Kung series_exp16 (7/7 primes exact on exp(f)*exp(-f)==1 & k!*[X^k]exp(X)==1)
"""
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = [
    "crandall_solinas7_bench.py",
    "shoup_solinas7_bench.py",
    "shoup_solinas_ntt_e2e.py",
    "shoup_solinas_series_exp.py",
]


def main():
    t0 = time.perf_counter()
    results = {}
    for s in SCRIPTS:
        p = HERE / s
        st = time.perf_counter()
        out = subprocess.check_output([sys.executable, "-B", str(p)], cwd=str(HERE), text=True)
        results[s] = {"elapsed_s": round(time.perf_counter() - st, 3), "stdout_tail": out.strip().splitlines()[-3:]}
    print(json.dumps({"ok": True, "total_elapsed_s": round(time.perf_counter() - t0, 3), "results": results}, indent=2))


if __name__ == "__main__":
    main()
