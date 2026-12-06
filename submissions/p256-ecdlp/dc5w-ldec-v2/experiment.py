#!/usr/bin/env python3
"""Standalone Python stdlib verification harness for dc5w-ldec-v2 (NIST P-256).

Executes every active ARMv8.7-A kernel in field_ldec_p256.s + route_home_p256.s
via a64_sim.py and checks the exact pure-Fraction certificate ledger.py:
  1. Canonical/257-bit P-256 Montgomery arithmetic & 255S+12M gfp_inv_p256.
  2. Paired batch-inv pipeline on real mined 1-word-Delta_x P-256 pairs.
  3. Exact 1,929-insn ldec_5w_emit_y8_p256 (err [-9,+10]/[0,+19], 68b step),
     ypipe_fwd_p256, zero_ht_block64_p256, bar_quiesce_p256, build_*_step_p256.
  4. End-to-end 2-hop routing + twin-collision P-256 key recovery + negatives.
  5. Small-group (Z_100003) disjoint-family diagnostic + ledger.py assertions.
"""
import json
import math
import random
import sys
from pathlib import Path

from a64_sim import (
    A64Program, P, A_P256, B_P256, R_ORDER, G_P256, R_MOD_P, R_INV,
    to_limbs, from_limbs, mem_put64, mem_get64, ec_add, ec_mul, lab192_exact,
)
from ledger import compute_ledger, HT_BYTES, PROBE_CAP


def sqrt_mod_p256(a):
    y = pow(a % P, (P + 1) // 4, P)
    return y if (y * y) % P == (a % P) else None


def make_mined_p256_pair(rng):
    X0 = ec_mul(G_P256, rng.randrange(2, R_ORDER - 1))
    x0m = (X0[0] * R_MOD_P) % P
    for d3 in range(1, 200):
        x1 = ((x0m + (d3 << 192)) * R_INV) % P
        y1 = sqrt_mod_p256((pow(x1, 3, P) + A_P256 * x1 + B_P256) % P)
        if y1 is not None and x1 != X0[0]: return X0, (x1, y1), d3
    raise RuntimeError('pair mining failed')


def build_y_frame(Y, mh):
    xm = (Y[0] * R_MOD_P) % P; xsqm = (xm * xm * R_INV) % P; my = (mh * Y[1]) % P
    g, rem = [], my
    for _ in range(7): rem <<= 64; q, rem = divmod(rem, P); g.append(q)
    cf = [(((cz * (1 << 256) * my) % P) << 192) // P for cz in range(5)]
    pkts = [to_limbs(xm) + to_limbs(xsqm), g + [0], *[to_limbs(cf[c], 3) + [0]*5 for c in range(1, 5)]]
    return xm, xsqm, g, cf, pkts


def eval_ldec_y8(prog, Xs, Y, mh, ah, invs, sn_pk, st_lo, p_col, ports):
    assert len(Xs) == 8 and len(invs) == 8
    inv_a, yp, sp = 0x5000, 0x6000, 0x100000; mem, tp = {}, []
    _, _, g, cf, _ = build_y_frame(Y, mh)
    mem_put64(mem, yp, g + [0])
    for cz in range(5): mem_put64(mem, yp + 64 + 64*cz, to_limbs(cf[cz], 3) + [0]*5)
    coffs = [0, 1 << 58, (1 << 58) + (1 << 57), (1 << 58) + (2 << 57), (1 << 58) + (3 << 57)]
    for idx, (X, il) in enumerate(zip(Xs, invs)):
        mem_put64(mem, inv_a + 32*idx, to_limbs(il))
        c1b, cbb = 0x2000000000000000 + idx*(3 << 58), 0x8000000000000000 + idx*(7 << 57)
        tp.extend([c1b, cbb])
        xX, yX = X; c1, c2, c3 = (3*xX*xX - 3) % P, (2*yX*yX) % P, (2*yX) % P
        rw, cfw, _ = prog.run('gfp_sqr4_257_p256', {k: to_limbs(il)[k] for k in range(4)})
        w257 = (cfw << 256) | from_limbs(rw[8:12])
        assert w257 < (1 << 257) and (w257 % P) == (il * il * R_INV) % P
        ivs = [(il >> sh) & ((1 << 51) - 1) for sh in (0, 51, 102, 153)] + [il >> 204]
        a0 = (((mh * xX + ah) % P) << 256) // P
        for k, (vk, sh) in enumerate(zip(ivs, (0, 51, 102, 153, 204))):
            step = (((mh * c1 * R_INV * (1 << sh)) % P) << 256) // P
            v192 = (((a0 if k == 0 else 0) + vk * step) & ((1 << 256) - 1)) >> 64
            mem_put64(mem, c1b + (k << 57) + (vk << 6), to_limbs(v192, 3) + [0]*5)
        wvs = [w257 & ((1 << 52) - 1), (w257 >> 52) & ((1 << 51) - 1), (w257 >> 103) & ((1 << 51) - 1),
               (w257 >> 154) & ((1 << 51) - 1), ((w257 >> 205) & ((1 << 51) - 1))*2 + ((w257 >> 256) & 1)]
        for k, vk in enumerate(wvs):
            if k < 4:
                sh = (0, 52, 103, 154)[k]; wv = vk << sh
                l192 = ((vk * ((((mh * c2 * R_INV * (1 << sh)) % P) << 256) // P)) & ((1 << 256) - 1)) >> 64
            else:
                wv = ((vk >> 1) << 205) + ((vk & 1) << 256)
                s205 = (((mh * c2 * R_INV * (1 << 205)) % P) << 256) // P
                s256 = (((mh * c2 * R_INV * (1 << 256)) % P) << 256) // P
                l192 = (((vk >> 1) * s205 + (vk & 1) * s256) & ((1 << 256) - 1)) >> 64
            mem_put64(mem, cbb + coffs[k] + (vk << 6), to_limbs((c3 * wv * R_INV) % P, 4) + to_limbs(l192, 3) + [0])
    mem_put64(mem, sp, [sn_pk, st_lo] + tp); n0 = len(ports[p_col])
    _, _, st = prog.run('ldec_5w_emit_y8_p256', {0: inv_a, 1: yp, 2: p_col, 31: sp}, mem=mem, ports=ports)
    assert st == 1929 and len(ports[p_col]) == n0 + 16
    pkts, out = ports[p_col][n0:], {}
    for pos, idx in enumerate(range(7, -1, -1)):
        pp, pm = pkts[2*pos], pkts[2*pos + 1]
        assert pp[3] == sn_pk and pp[4] == st_lo and pp[5] == ((idx << 2) | 1)
        assert pm[3] == sn_pk and pm[4] == st_lo and pm[5] == ((idx << 2) | 3)
        for pkt in (pp, pm):
            L = from_limbs(pkt[0:3])
            assert pkt[6] == (L >> 156) and pkt[7] == ((L >> 119) & ((1 << 37) - 1))
        out[idx] = (pp, pm)
    return out


def verify_batch_inv_y4(prog, rng):
    pairs = [make_mined_p256_pair(rng) for _ in range(4)]
    Ys = [ec_mul(G_P256, rng.randrange(2, R_ORDER - 1)) for _ in range(2)]
    mem = {}; cf, d01, prf, xm_p, sp = 0x2000, 0x10000, 0x12000, 0x14000, 0x100000
    for c in range(6): mem_put64(mem, cf + 32*c, to_limbs((c * ((1 << 256) - P)) % P))
    mem_put64(mem, sp, [cf]); tb = 0x1000000000000000
    for j, Y in enumerate(Ys):
        ym = (Y[0] * R_MOD_P) % P; ysq = (ym * ym * R_INV) % P; yf = 0x4000 + 448*j
        mem_put64(mem, yf, to_limbs(ym) + to_limbs(ysq))
        yvs = [(ym >> sh) & ((1 << 51) - 1) for sh in (0, 51, 102, 153)] + [ym >> 204]
        for dp in range(2):
            for k, (vk, sh) in enumerate(zip(yvs, (0, 51, 102, 153, 204))):
                vals = []
                for X0, X1, _ in (pairs[2*dp], pairs[2*dp + 1]):
                    x0m, x1m = (X0[0] * R_MOD_P) % P, (X1[0] * R_MOD_P) % P
                    base = (x0m * x1m * R_INV) % P if k == 0 else 0
                    vals.extend(to_limbs((base - (x0m + x1m) * (vk << sh) * R_INV) % P))
                mem_put64(mem, tb + dp*(3 << 58) + (k << 57) + (vk << 6), vals)
        prog.run('tau0_y4_p256', {19: tb, 28: yf, 29: d01 + 128*j, 31: sp}, mem=mem)
        for p, (X0, X1, _) in enumerate(pairs):
            g = from_limbs(mem_get64(mem, d01 + 128*j + 32*p, 4))
            assert g < (1 << 256) and (g % P) == ((Y[0] - X0[0]) * (Y[0] - X1[0]) * R_MOD_P) % P
    l1 = to_limbs(R_MOD_P); mem_put64(mem, prf - 32, l1)
    rf, _, _ = prog.run('fwd_pair_y4_p256', {0: l1[0], 1: l1[1], 2: l1[2], 3: l1[3], 18: d01, 19: prf, 22: 2}, mem=mem)
    ri, _, _ = prog.run('gfp_inv_p256', {0: rf[0], 1: rf[1], 2: rf[2], 3: rf[3], 31: sp})
    for p, (_, X1, d3) in enumerate(pairs): mem_put64(mem, xm_p + 48*p, to_limbs((X1[0] * R_MOD_P) % P) + [d3, 0])
    acc = ri[0:4]
    for j in (1, 0):
        io = 0x16000 + 256*j
        rb, _, _ = prog.run('bwd_unpair_y4_p256', {0: xm_p, 1: io, 18: d01 + 128*j, 19: prf + 128*j - 32, 28: 0x4000 + 448*j, 22: acc[0], 23: acc[1], 24: acc[2], 25: acc[3], 31: sp}, mem=mem)
        acc = rb[22:26]
        for p, (X0, X1, _) in enumerate(pairs):
            i0, i1 = from_limbs(mem_get64(mem, io + 64*p, 4)), from_limbs(mem_get64(mem, io + 64*p + 32, 4))
            assert i0 < (1 << 256) and (i0 % P) == (pow((Ys[j][0] - X0[0]) % P, -1, P) * R_MOD_P) % P
            assert i1 < (1 << 256) and (i1 % P) == (pow((Ys[j][0] - X1[0]) % P, -1, P) * R_MOD_P) % P
    return True


def verify_aux_kernels(prog, rng):
    Y = ec_mul(G_P256, rng.randrange(2, R_ORDER - 1)); _, _, _, cf, pkts = build_y_frame(Y, rng.randrange(1, P))
    pin, pout, yf = 0xF0000200, 0xF0000300, 0x30000; mem, pts = {}, {pin: [list(p) for p in pkts], pout: []}
    _, _, st = prog.run('ypipe_fwd_p256', {0: pin, 1: yf, 2: pout}, mem=mem, ports=pts)
    assert st == 24 and pts[pout] == pkts and mem_get64(mem, yf + 128, 8) == [0]*8 and from_limbs(mem_get64(mem, yf + 384, 3)) == cf[4]
    mz = {HT_BYTES + 8*i: 0xDEAD for i in range(2048)}
    prog.run('zero_ht_block64_p256', {0: HT_BYTES, 1: 1}, mem=mz)
    assert all(mz.get(HT_BYTES + 8*i, 0) == 0 for i in range(2048))
    pb0, pb1 = 0xF0000400, 0xF0000500; pbar = {pb0: [[0x12]+[0]*7, [0x21]+[0]*7], pb1: []}
    prog.run('bar_quiesce_p256', {0: pb0, 1: pb1, 2: 0x04, 3: 1}, ports=pbar); assert pbar[pb1][0][0] == 0x37
    l0, dl, z0, dz = rng.randrange(1 << 256), rng.randrange(1 << 256), rng.randrange(P), rng.randrange(P)
    a0, b0, da, db = [rng.randrange(P) for _ in range(4)]; m1, m2, m3 = {}, {}, {}
    prog.run('build_c1_step_p256', {**{i: to_limbs(l0)[i] for i in range(4)}, **{4+i: to_limbs(dl)[i] for i in range(4)}, 18: 0x1000, 19: 4}, mem=m1)
    prog.run('build_comb_step_p256', {**{i: to_limbs(z0)[i] for i in range(4)}, **{4+i: to_limbs(dz)[i] for i in range(4)}, **{8+i: to_limbs(l0)[i] for i in range(4)}, **{12+i: to_limbs(dl)[i] for i in range(4)}, 18: 0x2000, 19: 4}, mem=m2)
    prog.run('build_tau0_step_p256', {**{i: to_limbs(a0)[i] for i in range(4)}, **{4+i: to_limbs(b0)[i] for i in range(4)}, **{8+i: to_limbs(da)[i] for i in range(4)}, **{12+i: to_limbs(db)[i] for i in range(4)}, 18: 0x3000, 19: 4}, mem=m3)
    for j in range(4):
        assert from_limbs(mem_get64(m1, 0x1000 + 64*j, 3)) == (((l0 + j*dl) & ((1 << 256) - 1)) >> 64)
        assert from_limbs(mem_get64(m2, 0x2000 + 64*j, 4)) == (z0 + j*dz) % P
        assert from_limbs(mem_get64(m3, 0x3000 + 64*j, 4)) == (a0 + j*da) % P
        assert from_limbs(mem_get64(m3, 0x3000 + 64*j + 32, 4)) == (b0 + j*db) % P
    return True


def verify_e2e_routing_and_negatives(prog, rng):
    x_priv = rng.randrange(2, R_ORDER - 1); Q = ec_mul(G_P256, x_priv)
    u_xs = [rng.randrange(2, R_ORDER - 1) for _ in range(8)]; Xs = [ec_mul(G_P256, u) for u in u_xs]
    a1, b1, b2 = rng.randrange(1, R_ORDER), rng.randrange(1, R_ORDER), rng.randrange(1, R_ORDER)
    while b2 in (b1, (-b1) % R_ORDER): b2 = rng.randrange(1, R_ORDER)
    a2 = (u_xs[3] - u_xs[5] + a1 + (b1 - b2) * x_priv) % R_ORDER
    Y1, Y2 = ec_add(ec_mul(G_P256, a1), ec_mul(Q, b1)), ec_add(ec_mul(G_P256, a2), ec_mul(Q, b2))
    assert ec_add(Xs[3], Y1) == ec_add(Xs[5], Y2)
    while True:
        mh, ah = rng.randrange(1, P), rng.randrange(P)
        lh, lt = lab192_exact(ec_add(Xs[3], Y1)[0], mh, ah), lab192_exact(ec_add(Xs[5], (Y1[0], (-Y1[1]) % P))[0], mh, ah)
        if all(32 < (lv & ((1 << 62) - 1)) < ((1 << 62) - 32) for lv in (lh, lt)): break
    pc, pr = 0xF0000000, 0xF0000100; ports = {pc: [], pr: []}
    sn1, st1, sn2, st2 = (1 << 60) | 0xabc, 0x11, (2 << 60) | 0xabd, 0x22
    for Y, sn, st in ((Y1, sn1, st1), (Y2, sn2, st2)):
        eval_ldec_y8(prog, Xs, Y, mh, ah, [(pow((Y[0] - X[0]) % P, -1, P) * R_MOD_P) % P for X in Xs], sn, st, pc, ports)
    assert len(ports[pc]) == 32
    for _ in range(2): prog.run('relay_block16_p256', {20: pc, 21: pr}, mem={pc + 64: 16, pr + 64: 16}, ports=ports)
    assert len(ports[pc]) == 0 and len(ports[pr]) == 32
    htm, cb, ce = {pr + 128: 16}, 0x20000, 0x21000; cp = cb
    for _ in range(2):
        rh, _, _ = prog.run('home_block16_p256', {21: pr, 26: HT_BYTES, 27: cp, 28: ce}, mem=htm, ports=ports); cp = rh[27]
    assert cp - cb == 128  # Primary collision + Theorem 1 same-family twin
    smap = {(sn1, st1): (a1, b1), (sn2, st2): (a2, b2)}
    for ci in range(2):
        cw = mem_get64(htm, cb + 64*ci, 8)
        (aa, ba), (ab, bb) = smap[(cw[1], cw[2])], smap[(cw[5], cw[6])]
        xa, sa = (cw[3] >> 2) & 7, (-1 if (cw[3] & 2) else 1)
        xb, sb = (cw[7] >> 2) & 7, (-1 if (cw[7] & 2) else 1)
        rec = None
        for eps in (1, -1):
            db = (sa * ba - eps * sb * bb) % R_ORDER
            if db:
                xc = ((eps * (u_xs[xb] + sb * ab) - (u_xs[xa] + sa * aa)) * pow(db, -1, R_ORDER)) % R_ORDER
                if ec_mul(G_P256, xc) == Q: rec = xc; break
        assert rec == x_priv
    for p0, pi in (([100, 1, 1, 1], [129, 2, 2, 1]), ([100, 1, 1, 0x101], [100, 2, 2, 1])):
        mn = {pr + 128: 1}; mem_put64(mn, HT_BYTES, p0)
        rn, _, _ = prog.run('home_drain1_p256', {21: pr, 26: HT_BYTES, 27: cb, 28: ce}, mem=mn, ports={pr: [[pi[0], 0, 0, pi[1], pi[2], pi[3], 0, 0]]})
        assert rn[27] == cb
    lb = (1 << 64) - 64; mw = {pr + 128: 1}; mem_put64(mw, lb, [100, 1, 1, 1, 200, 2, 2, 1])
    prog.run('home_drain1_p256', {21: pr, 26: HT_BYTES, 27: cb, 28: ce}, mem=mw, ports={pr: [[3 << 62, (1 << 55) - 1, 0, 9, 9, 1, 0, 0]]})
    assert mw[HT_BYTES] == (3 << 62) and mw[HT_BYTES + 24] == ((1 << 8) | 1)
    mc = {pr + 128: 1}; mem_put64(mc, HT_BYTES, [100, 1, 1, 1, 200, 2, 2, 1])
    prog.run('home_drain1_p256', {21: pr, 26: HT_BYTES, 27: cb, 28: ce}, mem=mc, ports={pr: [[500, 0, 0, 7, 7, ((PROBE_CAP - 1) << 8) | 1, 0, 0]]})
    assert (HT_BYTES + 64) not in mc
    return True


def small_group_diagnostic(rng, n_trials):
    r = 100003; S = (r - 1) // 2; base = math.sqrt(math.pi * S / 2.0); res = {}
    for pf in (1, 16):
        pl = []
        for _ in range(n_trials):
            fams = [[rng.randrange(1, r) for _ in range(4)] for _ in range(pf)]
            seen, pts, hit = set(), 0, False
            while not hit:
                fi, y = rng.randrange(pf), rng.randrange(1, r)
                for x in fams[fi]:
                    for u in ((x + y) % r, (x - y) % r):
                        if u == 0: continue
                        ku = min(u, r - u); pts += 1
                        if ku in seen: hit = True; break
                        seen.add(ku)
                    if hit: break
            pl.append(pts)
        res[f'pf_{pf}'] = {'empirical_ratio': round((sum(pl)/len(pl))/base, 4), 'theory_ratio': round(1.0/math.sqrt(1.0 - 1.0/(2.0*pf)), 4)}
    return res


def run(params):
    seed, trials = int(params.get('seed', 20261206)), int(params.get('trials', 32))
    rng, here = random.Random(seed), Path(__file__).resolve().parent
    prog = A64Program([here / 'field_ldec_p256.s', here / 'route_home_p256.s'])
    edge = [0, 1, 2, P - 1, P - 2, (1 << 64) - 1, R_MOD_P]
    for a, b in [(a, b) for a in edge for b in edge] + [(rng.randrange(P), rng.randrange(P)) for _ in range(trials)]:
        la, lb = to_limbs(a), to_limbs(b)
        rm, _, _ = prog.run('gfp_mul4_canon_p256', {0: la[0], 1: la[1], 2: la[2], 3: la[3], 4: lb[0], 5: lb[1], 6: lb[2], 7: lb[3]})
        assert from_limbs(rm[0:4]) == (a * b * R_INV) % P < P
        rs, _, _ = prog.run('gfp_sqr4_canon_p256', {k: la[k] for k in range(4)})
        assert from_limbs(rs[0:4]) == (a * a * R_INV) % P < P
        al = a + P if a + P < (1 << 256) else a
        r2, c2, _ = prog.run('gfp_sqr4_257_p256', {k: to_limbs(al)[k] for k in range(4)})
        w2 = (c2 << 256) | from_limbs(r2[8:12]); assert w2 < (1 << 257) and (w2 % P) == (a * a * R_INV) % P
    for a in [1, 2, P - 1, R_MOD_P] + [rng.randrange(1, P) for _ in range(min(trials, 16))]:
        al = a + P if a + P < (1 << 256) else a
        ri, _, _ = prog.run('gfp_inv_p256', {**{k: to_limbs(al)[k] for k in range(4)}, 31: 0x100000})
        assert from_limbs(ri[0:4]) == (pow(a, -1, P) * R_MOD_P * R_MOD_P) % P
    assert verify_batch_inv_y4(prog, rng) and verify_aux_kernels(prog, rng)
    ep_lo, ep_hi, em_lo, em_hi = 99, -99, 99, -99
    for _ in range(min(trials, 16)):
        Xs = [ec_mul(G_P256, rng.randrange(2, R_ORDER - 1)) for _ in range(8)]
        Y = ec_mul(G_P256, rng.randrange(2, R_ORDER - 1)); mh, ah = rng.randrange(1, P), rng.randrange(P)
        invs = []
        for X in Xs:
            iv = (pow((Y[0] - X[0]) % P, -1, P) * R_MOD_P) % P
            if iv + P < (1 << 256) and rng.randrange(2): iv += P
            invs.append(iv)
        out = eval_ldec_y8(prog, Xs, Y, mh, ah, invs, (3 << 60) | 7, 42, 0xF0000000, {0xF0000000: []})
        for idx, X in enumerate(Xs):
            pp, pm = out[idx]
            ep = (lab192_exact(ec_add(X, Y)[0], mh, ah) - from_limbs(pp[0:3])) % (1 << 192)
            if ep >= (1 << 191): ep -= (1 << 192)
            em = (lab192_exact(ec_add(X, (Y[0], (-Y[1]) % P))[0], mh, ah) - from_limbs(pm[0:3])) % (1 << 192)
            if em >= (1 << 191): em -= (1 << 192)
            assert -9 <= ep <= 10 and 0 <= em <= 19
            ep_lo, ep_hi, em_lo, em_hi = min(ep_lo, ep), max(ep_hi, ep), min(em_lo, em), max(em_hi, em)
    assert verify_e2e_routing_and_negatives(prog, rng)
    diag, led = small_group_diagnostic(rng, 200), compute_ledger()
    assert led['claimed_score_rational'] == '12457/100' and led['exact_time_log2_hi'] <= 124.57
    assert led['p_overall_lb'] >= 0.39 and led['nonuniform_advice_bytes'] == 0
    assert led['compute_node_ram_bytes'] < (1 << 64) and led['storage_node_ram_bytes'] < (1 << 64)
    return {'status': 'pass', 'seed': seed, 'trials': trials, 'ldec_plus_err_range': [ep_lo, ep_hi], 'ldec_minus_err_range': [em_lo, em_hi], 'end_to_end_key_recovery_ok': True, 'negative_controls_ok': True, 'small_group_diagnostic': diag, 'ledger': led}


if __name__ == '__main__':
    params = {'seed': 20261206, 'trials': 32}
    if len(sys.argv) >= 3 and sys.argv[1] == '--input': params = json.loads(Path(sys.argv[2]).read_text())
    elif len(sys.argv) >= 2: params = json.loads(Path(sys.argv[1]).read_text()) if Path(sys.argv[1]).exists() else json.loads(sys.argv[1])
    elif not sys.stdin.isatty():
        raw = sys.stdin.read().strip()
        if raw: params = json.loads(raw)
    print(json.dumps(run(params), indent=2))
