#!/usr/bin/env python3
"""Finite toy probe for low-limb tails in selected rho additions.

This is statistical evidence at toy scope only. It imports the bundled toy
walk from experiment.py and must run in a no-network Docker container.
"""
import json
import math
import random
import runpy
import sys
from pathlib import Path
from collections import defaultdict
from contextlib import redirect_stdout
from io import StringIO

CURVE = sys.argv[1] if len(sys.argv) > 1 else 'q29'
R = int(sys.argv[2]) if len(sys.argv) > 2 else 2048
N_WALK = int(sys.argv[3]) if len(sys.argv) > 3 else 400000
N_FRESH = int(sys.argv[4]) if len(sys.argv) > 4 else 100000
BIT_WINDOWS = ((12, 8), (12, 16), (16, 8), (16, 16))

saved_stdin = sys.stdin
sys.stdin = StringIO('{"toy":false,"production_checks":0,"kernels":false}')
with redirect_stdout(StringIO()):
    e = runpy.run_path(str(Path(__file__).parent / 'experiment.py'))
sys.stdin = saved_stdin

rng = random.Random(20261209123)
E = e['make_toy'](CURVE)
q, r = E.q, E.r
xs = rng.randrange(1, r)
T = E.fmul(xs)
W = e['Walker'](E, R, 7, T, rng, start_point=lambda c, d: E.fmul(c + d * xs))

counts = defaultdict(lambda: defaultdict(int))
samples = defaultdict(int)

def record(mode, P, Q, Z):
    if Z is None:
        return
    dx = (Q[0] - P[0]) % q
    dy = (Q[1] - P[1]) % q
    tt = (P[0] - Z[0]) % q
    values = dict(dx=dx, dy=dy, tt=tt, x3=Z[0], y3=Z[1])
    samples[mode] += 1
    for name, value in values.items():
        for bits, width in BIT_WINDOWS:
            if (value & ((1 << bits) - 1)) >= (1 << bits) - width:
                counts[mode][f'{name}:{bits}:{width}'] += 1

# Fresh uniform subgroup points, with the same production partition/twist table selection.
for _ in range(N_FRESH):
    while True:
        P = E.fmul(rng.randrange(1, r))
        K, t, _ = W.canon(P)
        Q = W.step_target(P, K, t)[0]
        if P[0] != Q[0]:
            Z = E.add(P, Q)
            break
    record('fresh', P, Q, Z)

# The actual trail control, checkpoint escapes and DP stopping of the published toy walk.
orig_add_checked = W.add_checked

def instrumented_add(P, Q):
    Z = orig_add_checked(P, Q)
    record('walk', P, Q, Z)
    return Z

W.add_checked = instrumented_add
while samples['walk'] < N_WALK:
    P = E.fmul(rng.randrange(1, r))
    if P is not None:
        W.run_trail(P)

# Exact integer baseline for a uniformly chosen residue in [0,q).
def base_fraction(bits, width):
    L = 1 << bits
    complete, remainder = divmod(q, L)
    eligible = complete * width + max(0, remainder - (L - width))
    return eligible / q

result = dict(curve=CURVE, q=q, subgroup_order=r, R=R,
              seed=20261209123, toy_generator_seed=1,
              window_definition="canonical field output f, f mod 2^bits in [2^bits-width, 2^bits)",
              fresh=samples['fresh'], walk=samples['walk'],
              walk_stats=W.stats, windows={})
for bits, width in BIT_WINDOWS:
    base = base_fraction(bits, width)
    for name in ('dx','dy','tt','x3','y3'):
        key=f'{name}:{bits}:{width}'
        result['windows'][key] = dict(base=base,
            fresh_count=counts['fresh'][key], fresh_ratio=counts['fresh'][key]/(samples['fresh']*base),
            walk_count=counts['walk'][key], walk_ratio=counts['walk'][key]/(samples['walk']*base))
print(json.dumps(result, indent=2, sort_keys=True))
