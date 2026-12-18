import math

def exact_s_dist(B_bits, N_bits=None, L_bits=58, max_bits=520):
    oms = 0.0
    if N_bits is not None:
        u = N_bits / L_bits
        xi = math.log(max(2.0, u * math.log(max(2.0, u))))
        for _ in range(8):
            f = (math.exp(xi) - 1.0) / xi - u
            df = (xi * math.exp(xi) - math.exp(xi) + 1.0) / (xi * xi)
            xi -= f / df
        oms = xi / (L_bits * math.log(2.0))
    dist = [0.0] * (max_bits + 1); dist[0] = 1.0
    for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]:
        pr = min(0.95, (1.0 / p) * (p ** oms))
        st = int(round(math.log2(p))); out = [0.0] * (max_bits + 1); g = 1.0 - pr
        for k in range(25):
            pk = g * (pr ** k)
            if pk < 1e-35 or k * st > max_bits: break
            sh = k * st
            for i in range(max_bits + 1 - sh): out[i + sh] += dist[i] * pk
        dist = out
    for k in range(6, B_bits):
        lam = math.log((k + 1) / k) * (2.0 ** (oms * (k + 0.5)))
        pmf = [math.exp(-lam)]
        for j in range(1, 25): pmf.append(pmf[-1] * lam / j)
        out = [0.0] * (max_bits + 1)
        for j, pk in enumerate(pmf):
            if pk < 1e-35: break
            sh = int(round(j * (k + 0.5)))
            if sh > max_bits: break
            for i in range(max_bits + 1 - sh): out[i + sh] += dist[i] * pk
        dist = out
    tail = [0.0] * (max_bits + 1); s = 0.0
    for i in range(max_bits, -1, -1): s += dist[i]; tail[i] = s
    return tail

def check_mod_r_rank(pr, r_val, rng, nc=128, ns=16):
    nrr = 2 * nc
    v_true = [rng.randrange(1, r_val) for _ in range(nc + ns)]
    inv_last = pow(v_true[-1], -1, r_val)
    rmat = []
    for _ in range(nrr):
        rc = [ci for ci, pi in enumerate(pr[:nc]) if rng.random() < pi]
        if len(rc) < 2: rc = rng.sample(range(nc), 2)
        row = [0] * (nc + ns)
        dot = 0
        for ci in rc:
            sgn = rng.choice([-1, 1]) % r_val
            row[ci] = sgn
            dot = (dot + sgn * v_true[ci]) % r_val
        for si in range(ns - 1):
            sv = rng.randrange(r_val)
            row[nc + si] = sv
            dot = (dot + sv * v_true[nc + si]) % r_val
        row[-1] = (-dot * inv_last) % r_val
        rmat.append(row)
    piv = 0
    for c in range(nc + ns):
        prw = next((r for r in range(piv, nrr) if rmat[r][c] != 0), None)
        if prw is None: continue
        rmat[piv], rmat[prw] = rmat[prw], rmat[piv]
        inv = pow(rmat[piv][c], -1, r_val)
        pv = rmat[piv]
        for j in range(c, nc + ns): pv[j] = (pv[j] * inv) % r_val
        for r in range(piv + 1, nrr):
            f = rmat[r][c]
            if f:
                rr = rmat[r]
                for j in range(c, nc + ns): rr[j] = (rr[j] - f * pv[j]) % r_val
        piv += 1
    assert piv == nc + ns - 1, f"rank={piv} != {nc + ns - 1}"
    return piv
