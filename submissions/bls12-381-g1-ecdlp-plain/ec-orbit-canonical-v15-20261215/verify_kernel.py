#!/usr/bin/env python3
"""Compile and run the exact supplied C kernel (fp_mont.c,
fe_montmul) and assert exact equality and canonical output < p on
edge and random canonical inputs. This validates the priced kernel
implementation itself, not a different model."""
import ctypes, os, random, shutil, subprocess, sys, tempfile

P = 4002409555221667393417789825735904156556882819939007885332058136124031650490837864442687629129015664037894272559787
LIMBS = 6
MONT_BITS = 384
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fp_mont.c")

def limbs(x):
    return [(x >> (64 * i)) & ((1 << 64) - 1) for i in range(LIMBS)]

def unlimbs(v):
    return sum(x << (64 * i) for i, x in enumerate(v))

def expected(a, b):
    if MONT_BITS:
        return a * b * pow(1 << MONT_BITS, -1, P) % P
    return a * b % P

def main():
    cc = shutil.which("cc") or shutil.which("gcc") or shutil.which("clang")
    if not cc:
        print("no C compiler available; kernel not compile-checked here")
        return
    with tempfile.TemporaryDirectory() as td:
        so = os.path.join(td, "kernel.so")
        subprocess.run([cc, "-O2", "-shared", "-fPIC", SRC, "-o", so],
                       check=True, capture_output=True, text=True)
        lib = ctypes.CDLL(so)
        fn = getattr(lib, "fe_montmul")
        arr = ctypes.c_ulonglong * LIMBS
        fn.argtypes = [arr, arr, arr]
        fn.restype = None
        rng = random.Random(20261215)
        edge = [0, 1, 2, P - 1, P - 2, P // 2]
        cases = [(a, b) for a in edge for b in edge]
        cases += [(rng.randrange(P), rng.randrange(P)) for _ in range(20000)]
        cases += [(P - 1 - rng.randrange(1000), P - 1 - rng.randrange(1000))
                  for _ in range(2000)]
        for a, b in cases:
            out = arr()
            fn(out, arr(*limbs(a)), arr(*limbs(b)))
            res = unlimbs(list(out))
            assert res == expected(a, b), (a, b, res)
            assert 0 <= res < P
        print(f"exact C kernel ok: {len(cases)} cases, exact equality, output < p")

if __name__ == "__main__":
    main()
