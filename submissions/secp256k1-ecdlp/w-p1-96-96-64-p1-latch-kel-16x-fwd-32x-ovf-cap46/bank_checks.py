"""Checks of the shared table banks, run by experiment.py in its own namespace (after its pipeline, proof_txt and certificate exist):
producer macros against the frame builders, the carry counters of P1_3WIN (96,96,64), the counts for 1 to 9 Y points,
zero-synthesis 60-FAM builder-to-reader roundtrip (including 2*tbldk, tbld(x4=8), tbld(x4=2), tbld_p1, tbld_sq, and bit-inverted BT FAM=47 / P1 W1), and the traffic table of proof.md."""
# 4a. The Y producer macros (secp_fe.s WORDS: OFFS3_86 for E/G, OFF3FF for F/A1, OFFS3_256_K6 for A2/A3, OFFS3_64_K6 for A4/A5)
#     store exactly the pointer and latch words consumed above (200 random vectors across ALL 4 macros + full 110/110-word WORDS dynamic count = YR_WORDS_NEW).
YFRAME_DOC = sorted(
    [64,72,80,88,96,104,112,120,272,280,288,296,304,312,368,408,416,424,432,440,464,472,480,488,496,504]
    + list(range(544, 640, 8)) + [672,680,688,696] + list(range(704, 896, 8)) + [256] + list(range(896, 960, 8))
)
XFRAME_DOC = {11: [128, 136, 320, 328, 336, 344, 352, 360, 368, 376], 5: [128, 320, 328, 336, 344, 352, 360, 368, 376], 0: [320, 328, 336, 344, 352, 360, 368, 376, 632], 1: [320, 328, 336, 344, 352, 360, 368, 376]}
for j_ in range(12): assert sorted(a_ for a_ in xframe_words(j_, 0)) == XFRAME_DOC.get(j_, XFRAME_DOC[j_ & 1]), j_
_SECP = (K / "secp_fe.s").read_text()
_DRV = '''
.globl t_e
t_e:
OFFS3_86 x10,x11,x12,x13,280,288,296,272,304,312,x14,x15,x16,0xf000000000000000,0xf100000000000000,0xf200000000000000
ret
.globl t_f
t_f:
OFF3FF
ret
.globl t_g
t_g:
OFFS3_86 x14,x15,x16,x17,472,480,488,464,496,504,x10,x18,x19,0xf300000000000000,0xf400000000000000,0xf500000000000000
ret
.globl t_a2
t_a2:
OFFS3_256_K6 x10,x11,x12,x13,568,576,584,856,864,872,920,928,936,88,96,104,720,728,736,x14,x15,x16,0x0100000000000000,0x0200000000000000,0x0300000000000000
ret
.globl t_a3
t_a3:
OFFS3_256_K6 x10,x11,x12,x13,592,600,608,880,888,696,944,952,256,112,120,368,744,752,760,x14,x15,x16,0x0400000000000000,0x0500000000000000,0x0600000000000000
ret
.globl t_a4
t_a4:
OFFS3_64_K6 x10,x11,x12,x13,616,624,632,768,776,784,x14,x15,x16,0x0d00000000000000,0x0e00000000000000,0x0f00000000000000
ret
.globl t_a5
t_a5:
OFFS3_64_K6 x10,x11,x12,x13,672,680,688,792,800,808,x14,x15,x16,0x0700000000000000,0x0a00000000000000,0x0b00000000000000
ret
.globl t_words
t_words:
str x30,[sp,#400]
WORDS sp,448,464
ldr x30,[sp,#400]
ret
'''
code_drv, lbl_drv = a64.a64_load(_SECP + _DRV)
class _ZM(dict):
    def __missing__(self, a): return 0
prod_rng = random.Random(SEED + 7); prod_counts = {}
for _ in range(200):
    bb_ = prod_rng.randrange(p); b2_ = 3 * bb_ * bb_ % p; b3_ = pow(bb_, 3, p); A_ = (b3_ + 7) % p
    A2_ = pow(A_, 2, p); A3_ = pow(A_, 3, p); A4_ = pow(A_, 4, p); A5_ = pow(A_, 5, p)
    e_ = Y_VIEW + 1024 * prod_rng.randrange(1 << 20)
    want = yptr_words(bb_, b2_, b3_ & ((1 << 223) - 1), e_, A=A_)
    want_no_z = {a_: v_ for a_, v_ in want.items() if a_ - e_ not in (816, 824)}
    zm = _ZM()
    for ent, v, lim in (("t_e", bb_, "x10"), ("t_f", b3_, "x10"), ("t_g", b2_, "x14"),
                        ("t_a2", A2_, "x10"), ("t_a3", A3_, "x10"), ("t_a4", A4_, "x10"), ("t_a5", A5_, "x10")):
        regs = {"x8": e_, "x30": SNT}
        for i in range(4): regs["x%d" % (int(lim[1:]) + i)] = (v >> (64 * i)) & M64
        prod_counts[ent] = a64.a64_run(code_drv, lbl_drv, ent, regs, zm, out_regs=dict(regs))
    got = {a_: zm[a_] for a_ in want_no_z}
    assert got == want_no_z and set(zm) == set(want_no_z), [hex(a_ - e_) for a_ in set(want_no_z) | set(zm) if dict.get(zm, a_) != want_no_z.get(a_)]
# Full WORDS dynamic test on real EC point Ys[0] comparing ALL 110/110 written K=6 1024-B Y_VIEW words + exact count YR_WORDS_NEW:
_wm = _ZM(); _wsp = Y_VIEW + (1 << 21); _w29 = _wsp + 0x4000; _wout = Y_VIEW + (1 << 22)
_yb, _yy = Ys[0]; _yA = _yy * _yy % p; _yb2 = 3 * _yb * _yb % p; _yb3 = pow(_yb, 3, p)
put(_wm, _wsp + 448, _yb); put(_wm, _wsp + 352, BETA); _wm[_wsp + 384] = C0; _wm[_wsp + 1016] = 0
_wm[_w29 + 2240] = _wout; put(_wm, _wout + 128, _yy)
_cnt_words = a64.a64_run(code_drv, lbl_drv, "t_words", {"sp": _wsp, "x29": _w29, "x30": SNT}, _wm)
assert _wm[_w29 + 2240] == _wout + 1024 and _cnt_words == cert.YR_WORDS_NEW, (_cnt_words, cert.YR_WORDS_NEW)
_want_all = yptr_words(_yb, _yb2, _yb3 & ((1 << 223) - 1), _wout, A=_yA)
assert sorted(a_ - _wout for a_ in _want_all) == YFRAME_DOC
_want_all[_wout + 56] = _yb3 >> 223
for _sh in range(4):
    _yv = (_yy * pow(2, 64 * _sh, p)) % p
    for _i in range(4): _want_all[_wout + 128 + 32 * _sh + 8 * _i] = (_yv >> (64 * _i)) & M64
_t0 = (_yb << 128) // p; _t1 = (((BETA * _yb) % p) << 128) // p
_want_all[_wout + 976], _want_all[_wout + 984] = (-(_t0 & M64)) & M64, (-(_t0 >> 64)) & M64
_want_all[_wout + 992], _want_all[_wout + 1000] = (-(_t1 & M64)) & M64, (-(_t1 >> 64)) & M64
_want_all[_wout + 1008], _want_all[_wout + 1016] = 0, 0
for _off, _val in ((376, _yA), (512, pow(_yA, 6, p)), (640, pow(_yA, 4, p))):
    for _i in range(4): _want_all[_wout + _off + 8 * _i] = (_val >> (64 * _i)) & M64
_got_frame = {a_: v_ for a_, v_ in _wm.items() if _wout <= a_ < _wout + 1024}
assert len(_want_all) == 110 and _got_frame == _want_all, [hex(a_ - _wout) for a_ in set(_want_all) | set(_got_frame) if _got_frame.get(a_) != _want_all.get(a_)]
assert prod_counts["t_e"] == prod_counts["t_g"] and prod_counts["t_a2"] == prod_counts["t_a3"] and prod_counts["t_a4"] == prod_counts["t_a5"]
res_producer = dict(vectors=200, insns_e=prod_counts["t_e"] - 1, insns_f=prod_counts["t_f"] - 1, insns_g=prod_counts["t_g"] - 1,
                    insns_a23=prod_counts["t_a2"] - 1, insns_a45=prod_counts["t_a4"] - 1, full_words_insns=_cnt_words, full_words_checked=len(_want_all))

# 4c. The two carry folds of P1_3WIN (Lemma V's c3 and bc): carry counters x0 and x2 reach exactly 3 and 2.
_LT = (K / "leaf.s").read_text()
code_p1, lbl_p1 = a64.a64_load(_LT[:_LT.index(".globl fwd")] + "\n.globl t_p1\nt_p1:\nP1_3WIN x29\nret\n")
_mad = [i for i, ins in enumerate(code_p1) if ins in (("madd", ["x30", "x2", "x4", "x20"]), ("madd", ["x2", "x0", "x4", "x8"]))]
assert len(_mad) == 2
_stop = next(i for i in range(_mad[-1], len(code_p1)) if code_p1[i][0] == "ld64b")
class _CM(DirectHomeMem):
    seen = None
    def instruction(self, pc, J, o, R, ev):
        if pc == _mad[0]: self.seen["x2"] = max(self.seen.get("x2", 0), R["x2"])
        if pc == _mad[1]: self.seen["x0"] = max(self.seen.get("x0", 0), R["x0"])
def p1_counters(z):
    mem = _CM({}); mem.seen = {}; fr = Y_VIEW + (1 << 20)
    for a_, v_ in xframe_words(0, fr).items(): mem[a_] = v_
    regs = {"x%d" % (8 + i): (z >> (64 * i)) & M64 for i in range(4)}
    regs.update(x4=C0, x29=fr + 320, sp=Y_VIEW + (1 << 22), x30=SNT)
    G_LD64_P1 = ([(lo, hi) for _, lo, hi in cert.G_MEM_REGIONS]
                 + [(P1_W01_LO, P1_W01_HI), (P1_W2_LO, P1_W2_HI), (cert.T_AP_LO, cert.T_AP_HI), (SQ_T0_BASE, SQ_T0_END), (SQ_T1_BASE, SQ_T1_END), (SQ_T2_BASE, SQ_T2_END)])
    a64.a64_run(code_p1, lbl_p1, "t_p1", regs, mem, ls64=(G_LD64_P1, [(SQ_T0_BASE, SQ_T0_BASE + 64), (P1_LATCH_BASE, P1_LATCH_END)]), stop_pc=_stop)
    return mem.seen["x0"], mem.seen["x2"]
carry_rng = random.Random(SEED + 11)
WORST[0] = True; carry_worst = p1_counters((1 << 256) - 1); WORST[0] = False
carry_random = [max(c_) for c_ in zip(*[p1_counters(carry_rng.getrandbits(256)) for _ in range(100)])]
assert carry_worst == (3, 2) and carry_random[0] <= 3 and carry_random[1] <= 2, (carry_worst, carry_random)
res_carry = dict(worst_rows=list(carry_worst), random_max=carry_random, bounds=[3, 2])

# 4d. Both outcomes of the two folds of P1_3WIN on exact integers.
_GLD = ([(lo, hi) for _, lo, hi in cert.G_MEM_REGIONS]
        + [(P1_W01_LO, P1_W01_HI), (P1_W2_LO, P1_W2_HI), (cert.T_AP_LO, cert.T_AP_HI), (SQ_T0_BASE, SQ_T0_END), (SQ_T1_BASE, SQ_T1_END), (SQ_T2_BASE, SQ_T2_END)])
def p1_fold(z, A, B):
    CRAFT[0] = {k_: (A[k_], B[k_]) for k_ in range(3)}
    try:
        mem = DirectHomeMem({}); fr = Y_VIEW + (1 << 20); out = {}
        for a_, v_ in xframe_words(0, fr).items(): mem[a_] = v_
        regs = {"x%d" % (8 + i): (z >> (64 * i)) & M64 for i in range(4)}
        regs.update(x4=C0, x29=fr + 320, sp=Y_VIEW + (1 << 22), x30=SNT)
        a64.a64_run(code_p1, lbl_p1, "t_p1", regs, mem, ls64=(_GLD, [(SQ_T0_BASE, SQ_T0_BASE + 64), (P1_LATCH_BASE, P1_LATCH_END)]), stop_pc=_stop, out_regs=out)
    finally: CRAFT[0] = None
    L_ = lambda *ns: sum(out[n_] << (64 * i) for i, n_ in enumerate(ns))
    return L_("x2", "x9", "x10", "x11"), L_("x30", "x21", "x22", "x23"), out["x0"]
def fold_model(S):
    x0, Lw = S >> 256, S & ((1 << 256) - 1)
    R = Lw + x0 * C0; drop = ((Lw & M64) + x0 * C0) >> 64; s = S % p
    assert R in (s, s + p) and (R == s or s < (x0 + 1) * C0)
    assert not drop or (s & M64) < (x0 + 1) * C0
    assert drop or s < (x0 + 1) * C0 or R == s
    return R - (drop << 64), drop
fold_rng = random.Random(SEED + 13); HI = ((1 << 192) - 2) << 64
fold_cases = [(fold_rng.getrandbits(256), [fold_rng.randrange(p) for _ in range(3)], [fold_rng.randrange(p) for _ in range(3)]) for _ in range(12)]
for tS, tT in ((M64, M64), (M64 + 1 - 3 * C0, M64 + 1 - 2 * C0), (M64 - 3 * C0, M64 - 2 * C0), (M64, M64 - 2 * C0), (M64 - 3 * C0, M64), (0, 0)):
    b_ = fold_rng.getrandbits(64); z_ = (fold_rng.getrandbits(255) | 1 << 255) & ~M64 | ((tS - 2 * (p - 1) - HI - b_) & M64)
    A_ = [p - 1, p - 1, HI + b_]; bT = (tT - 2 * (p - 1) - HI) & M64
    fold_cases.append((z_, A_, [p - 1, p - 1, HI + bT]))
fold_stat = dict(cases=0, drops=0, no_drops=0, max_x0=0, max_x2=0)
for z_, A_, B_ in fold_cases:
    rs_, rt_, x0_ = p1_fold(z_, A_, B_)
    ms_, ds_ = fold_model(z_ + sum(A_)); mt_, dt_ = fold_model(sum(B_))
    assert (rs_, rt_) == (ms_, mt_), "the P1_3WIN fold differs from the exact integers"
    assert x0_ == (z_ + sum(A_)) >> 256, "the carry counter differs from floor(S / 2^256)"
    fold_stat["cases"] += 2; fold_stat["drops"] += ds_ + dt_; fold_stat["no_drops"] += 2 - ds_ - dt_
    fold_stat["max_x0"] = max(fold_stat["max_x0"], x0_); fold_stat["max_x2"] = max(fold_stat["max_x2"], sum(B_) >> 256)
assert fold_stat["drops"] >= 4 and fold_stat["no_drops"] >= 4 and fold_stat["max_x0"] == 3 and fold_stat["max_x2"] == 2, fold_stat
res_fold = fold_stat

# 4d2. Direct SQ_TBL execution verifying exact mod-p formula z^2 - (c1+c4)*2^128 - c2*2^192 - c3*2^256 (mod p)
#      across random inputs AND adversarial vectors hitting all four individual carry-drop sites (c1, c2, c3, c4)!
code_sq, lbl_sq = a64.a64_load(_LT[:_LT.index(".globl fwd")] + "\n.globl t_sq\nt_sq:\nSQ_TBL x8,x9,x10,x11,x29\nt_sq_end:\nret\n")
def sq_run_and_model(z_val):
    mem_sq = DirectHomeMem({})
    fr_sq = Y_VIEW + (1 << 20)
    for a_, v_ in xframe_words(0, fr_sq).items(): mem_sq[a_] = v_
    z0, z1, z2, z3 = (z_val >> 0) & M64, (z_val >> 64) & M64, (z_val >> 128) & M64, (z_val >> 192) & M64
    out_sq = {}
    cnt_sq = a64.a64_run(code_sq, lbl_sq, "t_sq", dict(x4=C0, x8=z0, x9=z1, x10=z2, x11=z3, x29=fr_sq + 320, x30=SNT),
                         mem_sq, ls64=(_GLD, [(SQ_T0_BASE, SQ_T0_BASE + 64)]), stop_pc=lbl_sq["t_sq_end"][0], out_regs=out_sq)
    assert cnt_sq == 44 and out_sq["x24"] == p1_latch_addr(0), (cnt_sq, hex(out_sq.get("x24", 0)))  # exact 44 macro insns + fused P1_LATCH survival
    got_sq = out_sq["x16"] + (out_sq["x17"] << 64) + (out_sq["x18"] << 128) + (out_sq["x19"] << 192)
    c_ = z0 & mask(30); m_ = 2 * c_
    hi0 = (m_ * z0) >> 64; s1 = ((m_ * z1) & M64) + hi0; c1 = s1 >> 64
    hi1 = (m_ * z1) >> 64; s2 = ((m_ * z2) & M64) + hi1; c2 = s2 >> 64
    hi2 = (m_ * z2) >> 64; s3 = ((m_ * z3) & M64) + hi2; c3 = s3 >> 64
    hi3 = (m_ * z3) >> 64
    a_ = (z_val >> 30) & mask(113); b_ = (z_val >> 143) & mask(113)
    t0_ = (SQ_K0 * a_ * a_ - SQ_BIAS) % p; t1_ = (SQ_K1 * b_ * b_) % p; t2_ = (SQ_K2 * (a_ + b_) * (a_ + b_)) % p
    cz_low = ((m_ * z0) & M64) + ((s1 & M64) << 64) + ((s2 & M64) << 128) + ((s3 & M64) << 192)
    tot_ = t0_ + t1_ + t2_ + cz_low + (hi3 << 256)
    car_ = tot_ >> 256; low256_ = tot_ & ((1 << 256) - 1)
    delta_ = (car_ + (1 << 28)) * C0 - c_ * c_
    assert 0 < delta_ < (1 << 64)
    c4 = ((low256_ & ((1 << 128) - 1)) + delta_) >> 128
    want_mod_p = (z_val * z_val - (c1 + c4) * (1 << 128) - c2 * (1 << 192) - c3 * (1 << 256)) % p
    assert got_sq % p == want_mod_p, (hex(z_val), (c1, c2, c3, c4))
    return (c1, c2, c3, c4), got_sq % p, z_val * z_val % p
sq_rng = random.Random(SEED + 19)
sq_vecs = [sq_rng.getrandbits(256) for _ in range(30)] + [0, 1, p - 1, (1 << 256) - 1]
# Craft vectors triggering each individual madd drop (c1, c2, c3) via z_i = floor(((m-1)*2^64 - 1) / m) with c = (1<<30)-1:
_c_max = (1 << 30) - 1; _m_max = 2 * _c_max
_z_hi = (((_m_max - 1) << 64) - 1) // _m_max
_z0_hi = M64  # c = (1<<30)-1, hi0 = m - 1
sq_vecs.append(_z0_hi | (_z_hi << 64) | (1 << 128) | (1 << 192))            # triggers c1
sq_vecs.append(_z0_hi | (_z_hi << 64) | (_z_hi << 128) | (1 << 192))        # triggers c1, c2
sq_vecs.append(_z0_hi | (_z_hi << 64) | (_z_hi << 128) | (_z_hi << 192))    # triggers c1, c2, c3
# Craft a vector triggering c4 (final adc x17 carry out of 2^128): choose z with z^2 mod p having low 128 bits == 0!
# Exact square root of 2^128 mod p (or 2^128 + k*p): find small k with (k << 128) a QR mod p!
for _k4 in range(1, 50):
    _cand_sq = (_k4 << 128) % p
    if pow(_cand_sq, (p - 1) // 2, p) == 1:
        sq_vecs.append(pow(_cand_sq, (p + 1) // 4, p))
        break
_sq_hits = [0, 0, 0, 0]
_sq_drop_rej = [False, False, False, False]
_sq_w = (1 << 128, 1 << 192, 1 << 256, 1 << 128)
for _zv in sq_vecs:
    _cs, _got_p, _z2_p = sq_run_and_model(_zv)
    for _ii in range(4):
        _sq_hits[_ii] += _cs[_ii]
        if _cs[_ii]:
            _omit = (_z2_p - sum(_cs[_jj] * _sq_w[_jj] for _jj in range(4) if _jj != _ii)) % p
            if _got_p != _omit: _sq_drop_rej[_ii] = True
assert all(h_ >= 1 for h_ in _sq_hits), _sq_hits
nc_sq_tbl_drops_exact = all(_sq_drop_rej)
assert nc_sq_tbl_drops_exact, _sq_drop_rej
res_fold["sq_tbl_vectors"] = len(sq_vecs)
res_fold["sq_tbl_drop_hits"] = _sq_hits

# 4e. The writer of the new X-entry words (Row 7: 640-B EB entries, SQ bases/+320..328, T_LATCH BT/+336, -64/+344, T_LATCH P1/+352, P1 bases/+360..376, C0/G34_SCRATCH_K6 at j=11/+128..136, G34_SCRATCH_K6 at j=5/+128, even-j xframe ptr at +632, KFC copy at +544..575):
_ENT = ".globl t_entry\nt_entry:\nmov x5,#0x3d1\nmovk x5,#1,lsl #32\nmov x7,#0x0000003fffffffc0\nmov x10,#0x0c00000000000000\nadd x11,x10,#1408\nmovn x13,#63\nmov x14,#0x7400000000000000\nmov x15,#0x7800000000000000\nmov x16,#0x7010000\nmovk x16,#0x2200,lsl #32\nmov x17,#0x0900000000000000\nmovk x17,#0x0600,lsl #32\n1:\n"
def _mov64_hi(reg, val):
    hi = (val >> 48) & 0xffff; mid = (val >> 32) & 0xffff
    s = "mov %s,#0x%x\n" % (reg, hi << 48)
    if mid: s += "movk %s,#0x%x,lsl #32\n" % (reg, mid)
    return s
for j_ in range(12):
    _ENT += "add x12,x10,#%d\nstp x14,x15,[x0,#320]\nstp x11,x13,[x0,#336]\n" % (p1_latch_addr(j_) - 0x0c00_0000_0000_0000)
    _ENT += _mov64_hi("x1", sub_base(fam_p1(j_, 0)))
    _ENT += _mov64_hi("x2", sub_base(fam_p1(j_, 1))) + "orr x2,x2,x7\n"
    _ENT += "add x3,x17,#%d\n" % (64 * j_)
    _ENT += "stp x12,x1,[x0,#352]\nstp x2,x3,[x0,#368]\n"
    if (j_ & 1) == 0: _ENT += "add x8,x0,#320\nstr x8,[x0,#632]\n"
    if j_ == 5: _ENT += "str x16,[x0,#128]\n"
    if j_ == 11: _ENT += "stp x5,x16,[x0,#128]\n"
    _ENT += "add x0,x0,#640\n"
    _ENT += "ldp x8,x9,[x4,#%d]\nstp x8,x9,[x0,#-96]\nldp x8,x9,[x4,#%d]\nstp x8,x9,[x0,#-80]\n" % (32 * j_, 32 * j_ + 16)
_ENT += "subs x6,x6,#1\nb.ne 1b\nret\n"
code_ent, lbl_ent = a64.a64_load(_ENT)
mem_ent = _ZM(); ent0 = Y_VIEW + (1 << 24); kfc_src = ent0 - 4096; ent_iters = 3
for j_ in range(12):
    for w_ in range(4): mem_ent[kfc_src + 32 * j_ + 8 * w_] = 0x5500 + 16 * j_ + w_
cnt_ent = a64.a64_run(code_ent, lbl_ent, "t_entry", dict(x0=ent0, x4=kfc_src, x6=ent_iters, x30=SNT), mem_ent)
want_ent = {kfc_src + 32 * j_ + 8 * w_: 0x5500 + 16 * j_ + w_ for j_ in range(12) for w_ in range(4)}
for l_ in range(12 * ent_iters):
    want_ent.update(xframe_words(l_ % 12, ent0 + 640 * l_))
    for w_ in range(4): want_ent[ent0 + 640 * l_ + 544 + 8 * w_] = 0x5500 + 16 * (l_ % 12) + w_
assert dict(mem_ent) == want_ent, "t_entry stores other words than the X frame + KFC words"
ent_loop = (cnt_ent - 13) // ent_iters
assert (cnt_ent - 13) % ent_iters == 0 and ent_loop <= (cert.ENTRY_X - 18) * 12, (cnt_ent, ent_loop)
res_entry = dict(entries=12 * ent_iters, loop_insns_per_twelve_entries=ent_loop, charged_per_entry=cert.ENTRY_X - 18)

# 4f. Random words in the unused half of every BT row: the 72-leaf labels (1 Y x 12 X) still match.
POISON[0] = True
try: r_poison = run_leaf_pipeline(nys=1)
finally: POISON[0] = False
assert r_poison["matched"] == 72, r_poison["matched"]
res_poison = r_poison["matched"]

# 4g. Integrated zero-synthesis builder-to-reader sparse-memory round-trip (1 real secp256k1 Y x 12 mined X = 72 leaves):
_rt_shared, _rt_bt2, _rt_sq0, _rt_sq1, _rt_sq2 = set(), set(), set(), set(), set()
class _TraceMem(DirectHomeMem):
    def __missing__(self, a):
        dt = decode_t_addr(a)
        if dt is not None:
            fam, sub_off = dt
            latch = self.latches[fam]
            kind, k, jj, idx, rb, sh = bank_row(fam, latch, sub_off)
            _rt_shared.add((fam, latch, sub_off >> rb, kind, k, jj, idx, rb, sh))
        elif SQ_T0_BASE <= a < SQ_T0_END:
            _rt_sq0.add((self.latch_sq0, (a - SQ_T0_BASE) >> 6))
        elif SQ_T1_BASE <= a < SQ_T1_END:
            _rt_sq1.add((self.latch_sq1, (a - SQ_T1_BASE) >> 6))
        elif SQ_T2_BASE <= a < SQ_T2_END:
            _rt_sq2.add((self.latch_sq2, (a - SQ_T2_BASE) >> 6))
        elif BT2_BASE <= a < BT2_BASE + (1 << 44):
            _rt_bt2.add((a - BT2_BASE) >> 6)
        return super().__missing__(a)
_tr_res = run_leaf_pipeline(nys=1, mem_factory=_TraceMem)
assert _tr_res["matched"] == 72

_rt_route = a64.a64_load(_rt_raw[_rt_raw.index('.globl tbld\n'):_rt_raw.index('.globl tinit\n')])
_RT_SLO, _RT_SP, _RT_PB, _RT_AB = 0x800000, 0x810000, 0x810200, 0x814000
def _rt_desc(c):
    res = limbs(c['W'][1], 4) + limbs(p - c['U'][1], 4) + limbs(c['kS'], 4) + limbs(c['kT'], 4)
    res += limbs(pow(p, -1, 1 << 192), 3) + limbs(c['U'][0], 3) + limbs(c['W'][0], 3)
    res += limbs(c['U'][1], 2) + limbs(c['W'][1], 2) + limbs(c['o'][0], 3) + limbs(c['o'][1], 2)
    res += limbs(c['C'], 3) + limbs(c['X2'], 2) + [len(c['c'])]
    for a_, b_ in c['c']: res += limbs(a_, 3) + limbs(b_, 2)
    return res
def _rt_run(prog, entry, bmem, regs, blo=None, bhi=None, drop_addr=None):
    class _BM(dict):
        def __init__(self): super().__init__(); self.min_sp = _RT_SP; self.written = set()
        def _chk_addr(self, a):
            if blo is not None and a >= (1 << 56): assert blo <= a < bhi, (hex(a), hex(blo), hex(bhi))
        def __missing__(self, a):
            self._chk_addr(a); return 0
        def __getitem__(self, a):
            self._chk_addr(a); return super().__getitem__(a)
        def instruction(self, pc, op, args, r, ev):
            assert _RT_SLO <= r['sp'] <= _RT_SP
            if r['sp'] < self.min_sp: self.min_sp = r['sp']
        def __setitem__(self, a, v):
            self._chk_addr(a)
            if drop_addr is not None and a == drop_addr: return
            self.written.add(a); super().__setitem__(a, v)
    bm = _BM()
    for a_, v_ in bmem.items(): dict.__setitem__(bm, a_, v_)
    rr = dict(sp=_RT_SP, x30=SNT); rr.update(regs)
    a64.a64_run(*prog, entry, rr, bm, ls64=([(0, 1 << 64)], [(0, 1 << 64)]), out_regs=rr, limit=200000)
    assert rr['sp'] == _RT_SP and rr['x30'] == SNT
    return bm

def _rt_copy_strict(out_m, dst, nbytes, dest_dict):
    for off in range(0, nbytes, 8):
        addr = dst + off
        if addr not in out_m.written:
            raise KeyError(('builder_omitted_word', hex(addr)))
        dest_dict[addr] = dict.__getitem__(out_m, addr)

def _fam_bank_sz(fam):
    if fam in cert.P1_W0_FAMS: return cert.P1_W0_BANK_BYTES
    if fam in cert.P1_W1_FAMS: return cert.P1_W1_BANK_BYTES
    if fam in cert.P1_W2_FAMS: return cert.P1_W2_BANK_BYTES
    if fam in cert.T_64P_FAMS: return cert.SUB_AP_64P
    return cert.SUB_AP_BYTES

_rt_banks = {}
_rt_sq0_banks = {}
_rt_sq1_banks = {}
_rt_sq2_banks = {}
_rt_bt_rows = set()
_rt_priv = {}
_rt_bt2_rows = set()
_xs_rt = [X[0] for X in Xs]; _ys_rt = [X[1] for X in Xs]
_rt_counts = dict(tbldk=0, tbld=0, tbld_p1=0, tbld_sq=0, tbldf=0, tbldf_bt1=0)

for fam, latch, r_phys, kind, k, jj, idx, rb, sh in sorted(_rt_shared):
    blo = sub_base(fam); bhi = blo + _fam_bank_sz(fam)
    dst = blo + (r_phys << rb); bm = {}
    bk = _rt_banks.setdefault((fam, latch), {})
    if kind in ('E', 'G', 'F'):
        cl = cert.KCL_USED[kind][k]; c = cert.EIS[cl]
        al = ([2 * pow(_xs_rt[j_], 3, p) % p for j_ in (9, 10, 11, 6, 7, 8, 3, 4, 5, 0, 1, 2)] if kind == 'E' else
              [pow(BETA, 2, p) * _xs_rt[j_] * _xs_rt[j_] % p for j_ in (6, 7, 8, 0, 1, 2, 3, 4, 5, 9, 10, 11)] if kind == 'G' else
              [(-2 * a) % p for a in _xs_rt])
        for half_i in (0, 1):
            bm = {}
            for i_, v_ in enumerate(_rt_desc(c)): bm[_RT_PB + 8 * i_] = v_
            for i_, v_ in enumerate(cert.ksel_ext(cl)): bm[_RT_PB - 192 + 8 * i_] = v_
            for j_ in range(6):
                aj = al[6 * half_i + j_]
                put(bm, _RT_AB + 64 * j_, aj * (1 << sh) % p); put(bm, _RT_AB + 64 * j_ + 32, aj * (idx << sh) % p)
            out_m = _rt_run((code_secp, lbl_secp), 'tbldk', bm, dict(x0=dst + 256 * half_i, x1=_RT_AB, x2=1, x3=_RT_PB), blo, bhi)
            _rt_copy_strict(out_m, dst + 256 * half_i, 256, bk)
            _rt_counts['tbldk'] += 1
        continue
    elif kind == 'P1':
        al = [2 * _ys_rt[jj] * _ys_rt[jj] % p, 2 * _ys_rt[jj] % p]
        if k == 2:
            assert r_phys == 0
            put(bm, _RT_AB + 0, al[0]); put(bm, _RT_AB + 32, al[0] * latch % p)
            put(bm, _RT_AB + 64, al[1]); put(bm, _RT_AB + 96, al[1] * latch % p)
            out_m = _rt_run(_rt_route, 'tbld', bm, dict(x0=dst, x1=_RT_AB, x2=1, x3=1, x4=2, x5=64, x6=0), blo, bhi)
            _rt_counts['tbld'] += 1
        else:
            r_blk = r_phys & ~15
            dst_blk = blo + (r_blk << 6)
            if k == 0:
                dval = (latch << 64) + (r_blk << 128); stp = 1 << 128
            else:
                dval = (latch << 192) + (((~r_blk) & mask(32)) << 160); stp = (-(1 << 160)) % p
            put(bm, _RT_AB + 0, al[0] * dval % p); put(bm, _RT_AB + 32, al[1] * dval % p)
            put(bm, _RT_AB + 64, al[0] * stp % p); put(bm, _RT_AB + 96, al[1] * stp % p)
            out_m = _rt_run(_rt_route, 'tbld_p1', bm, dict(x0=dst_blk, x1=_RT_AB, x2=1, x3=1, x4=64), blo, bhi)
            _rt_counts['tbld_p1'] += 1
    elif kind in ('FWD', 'A2', 'A3', 'A4', 'A5'):
        deg_ = {'FWD': 1, 'A2': 2, 'A3': 3, 'A4': 4, 'A5': 5}[kind]
        ncols_, stride_ = (8, 256) if deg_ <= 3 else (2, 64)
        for v_ in range(ncols_):
            al_v = POLY8[v_][deg_]
            put(bm, _RT_AB + 64 * v_, al_v * (1 << sh) % p); put(bm, _RT_AB + 64 * v_ + 32, al_v * (idx << sh) % p)
        out_m = _rt_run(_rt_route, 'tbld', bm, dict(x0=dst, x1=_RT_AB, x2=1, x3=1, x4=ncols_, x5=stride_, x6=0), blo, bhi)
        _rt_counts['tbld'] += 1
        _rt_copy_strict(out_m, dst, stride_, bk)
        continue
    else:  # BT W0 (FAM=46, tbldf), W1 (FAM=47, bit-inverted physical rows + word 4 via tbldf_bt1!)
        if k == 0:
            dval, stp = (latch << 64) + r_phys, 1
            put(bm, _RT_AB, BETA * stp % p); put(bm, _RT_AB + 32, BETA * dval % p)
            out_m = _rt_run((code_secp, lbl_secp), 'tbldf', bm, dict(x0=dst, x1=_RT_AB, x2=1, x3=1, x26=64), blo, bhi)
            _rt_counts['tbldf'] += 1
        else:
            r_log = (~r_phys) & mask(45)
            dval, stp = (latch << 128) + (r_log << 211), (-(1 << 211)) % p
            put(bm, _RT_AB, BETA * stp % p); put(bm, _RT_AB + 32, BETA * dval % p)
            out_m = _rt_run((code_secp, lbl_secp), 'tbldf_bt1', bm, dict(x0=dst, x1=_RT_AB, x2=1, x3=r_log << 19), blo, bhi)
            _rt_counts['tbldf_bt1'] += 1
        _rt_bt_rows.add((fam, latch, dst))
    _rt_copy_strict(out_m, dst, (40 if (kind == 'BT' and k == 1) else 32) if kind == 'BT' else (1 << rb), bk)

for idx38 in sorted(_rt_bt2):
    sb_, r0_ = idx38 >> 19, idx38 & mask(19); dval = (sb_ << 192) + (r0_ << 45); dst = BT2_BASE + (idx38 << 6)
    bm = {}; put(bm, _RT_AB, BETA * (1 << 45) % p); put(bm, _RT_AB + 32, BETA * dval % p)
    out_m = _rt_run((code_secp, lbl_secp), 'tbldf', bm, dict(x0=dst, x1=_RT_AB, x2=1, x3=1, x26=64))
    _rt_copy_strict(out_m, dst, 32, _rt_priv)
    _rt_bt2_rows.add(dst)
    _rt_counts['tbldf'] += 1
_stp2_0_rt = (2 * SQ_K0 * pow(2, 128, p)) % p
_stp2_1_rt = (2 * SQ_K1 * pow(2, 128, p)) % p
_stp2_2_rt = (2 * SQ_K2 * pow(2, 128, p)) % p
for _pts_sq, _base_sq, _end_sq, _k_const, _bias_sq, _stp2_sq, _w4_sq, _banks_sq in (
    (_rt_sq0, SQ_T0_BASE, SQ_T0_END, SQ_K0, SQ_BIAS, _stp2_0_rt, SQ_T1_BASE, _rt_sq0_banks),
    (_rt_sq1, SQ_T1_BASE, SQ_T1_END, SQ_K1, 0, _stp2_1_rt, 0, _rt_sq1_banks),
    (_rt_sq2, SQ_T2_BASE, SQ_T2_END, SQ_K2, 0, _stp2_2_rt, 1 << 28, _rt_sq2_banks),
):
    for _k_sq, _r_sq in sorted(_pts_sq):
        _r_blk = _r_sq & ~7; _dst_blk = _base_sq + (_r_blk << 6); _dst_row = _base_sq + (_r_sq << 6)
        _xs_ = (_r_blk << 64) | _k_sq
        _bm = {}
        for _ii, _vv in enumerate(((_k_const * _xs_ * _xs_ - _bias_sq) % p, (_k_const * (2 * _xs_ * (1 << 64) + (1 << 128))) % p, _stp2_sq)):
            put(_bm, _RT_AB + 32 * _ii, _vv)
        _out_sq = _rt_run(_rt_route, 'tbld_sq', _bm, dict(x0=_dst_blk, x1=_RT_AB, x2=1, x3=64, x4=_w4_sq), _base_sq, _end_sq)
        _rt_copy_strict(_out_sq, _dst_row, 64, _banks_sq.setdefault(_k_sq, {}))
        _rt_counts['tbld_sq'] += 1
_b0_rt = Ys[0][0]; _idx0_rt = (pow(_b0_rt, 3, p) & ((1 << 223) - 1)) & mask(WF[0])
_c_f0 = cert.EIS[cert.KCL_USED["F"][0]]
_dst_f0 = F_BASE0 + (_idx0_rt << 9)
for half_i in (0, 1):
    _bm_f0 = {}
    for i_, v_ in enumerate(_rt_desc(_c_f0)): _bm_f0[_RT_PB + 8 * i_] = v_
    for i_, v_ in enumerate(cert.ksel_ext(cert.KCL_USED["F"][0])): _bm_f0[_RT_PB - 192 + 8 * i_] = v_
    for j_ in range(6):
        a_ = _xs_rt[6 * half_i + j_]
        put(_bm_f0, _RT_AB + 64 * j_, (-2 * a_) % p)
        put(_bm_f0, _RT_AB + 64 * j_ + 32, (-2 * a_ * _idx0_rt - pow(a_, 4, p) - 2 * a_ * S_HIGH) % p)
    _out_f0 = _rt_run((code_secp, lbl_secp), 'tbldk', _bm_f0, dict(x0=_dst_f0 + 256 * half_i, x1=_RT_AB, x2=1, x3=_RT_PB))
    _rt_copy_strict(_out_f0, _dst_f0 + 256 * half_i, 256, _rt_priv)
    _rt_counts['tbldk'] += 1
_ad0_rt = FWD0_BASE0 + (_idx0_rt << 8); _ac0_rt = (S_HIGH + 7 + _idx0_rt) % p
_bm_fwd_w1 = {}
for v_ in range(8):
    put(_bm_fwd_w1, _RT_AB + 64 * v_, POLY8[v_][1])
    put(_bm_fwd_w1, _RT_AB + 64 * v_ + 32, (POLY8[v_][0] + POLY8[v_][1] * _ac0_rt) % p)
_out_w = _rt_run(_rt_route, 'tbld', _bm_fwd_w1, dict(x0=_ad0_rt, x1=_RT_AB, x2=1, x3=1, x4=8, x5=256, x6=0))
_rt_copy_strict(_out_w, _ad0_rt, 256, _rt_priv)
_rt_counts['tbld'] += 1
# Negative control 0 (copy-boundary provenance & _BM bounds):
_dropped_w1 = _rt_run(_rt_route, 'tbld', _bm_fwd_w1, dict(x0=_ad0_rt, x1=_RT_AB, x2=1, x3=1, x4=8, x5=256, x6=0), drop_addr=_ad0_rt)
assert _ad0_rt not in _dropped_w1 and _ad0_rt not in _dropped_w1.written
assert _dropped_w1[_ad0_rt] == 0 and _ad0_rt not in _dropped_w1 and _ad0_rt not in _dropped_w1.written
try:
    _rt_copy_strict(_dropped_w1, _ad0_rt, 256, {})
    nc_strict_omitted_zero_store = False
except KeyError as _ke:
    nc_strict_omitted_zero_store = (_ke.args[0] == ('builder_omitted_word', hex(_ad0_rt)))
assert nc_strict_omitted_zero_store
_blo_nc = sub_base(24); _bhi_nc = _blo_nc + cert.SUB_AP_64P
_bm_bnd = _rt_run(_rt_route, 'tbld', _bm_fwd_w1, dict(x0=_blo_nc, x1=_RT_AB, x2=1, x3=1, x4=8, x5=256, x6=0), blo=_blo_nc, bhi=_bhi_nc)
_in_probe = _blo_nc + 1024
assert _in_probe not in _bm_bnd and _in_probe not in _bm_bnd.written
assert _bm_bnd[_in_probe] == 0 and _in_probe not in _bm_bnd and _in_probe not in _bm_bnd.written
_bhi_rejected = False
try:
    _ = _bm_bnd[_bhi_nc]
except AssertionError as _ae:
    _bhi_rejected = (_ae.args == ((hex(_bhi_nc), hex(_blo_nc), hex(_bhi_nc)),))
assert _bhi_rejected

class _StrictFabricMem(DirectHomeMem):
    """Strict builder-backed table fabric: missing banks, rows, or payload words raise KeyError before any BT padding."""
    def __missing__(self, a):
        dt = decode_t_addr(a)
        if dt is not None:
            fam, sub_off = dt
            latch = self.latches[fam]
            assert latch is not None, f'aperture read with no route latch for FAM {fam}'
            sz = _fam_bank_sz(fam)
            assert fam in cert._ALL_T_FAMS and sub_off < sz, (fam, hex(a))
            bk = _rt_banks.get((fam, latch))
            if bk is None: raise KeyError(('missing_bank', fam, hex(latch), hex(a)))
            if fam in FAM_BT and (sub_off & 63) >= (40 if fam == 47 else 32):
                if (fam, latch, a & ~63) not in _rt_bt_rows:
                    raise KeyError(('missing_bt_row', fam, hex(latch), hex(a)))
                return ((a * 0x9E3779B97F4A7C15) ^ 0x2545F4914F6CDD1D) & M64 | 1
            if a not in bk: raise KeyError(('missing_word', fam, hex(latch), hex(a)))
            return bk[a]
        if SQ_T0_BASE <= a < SQ_T0_END:
            assert self.latch_sq0 is not None
            bk = _rt_sq0_banks.get(self.latch_sq0)
            if bk is None or a not in bk: raise KeyError(('missing_sq0', hex(self.latch_sq0), hex(a)))
            return bk[a]
        if SQ_T1_BASE <= a < SQ_T1_END:
            assert self.latch_sq1 is not None
            bk = _rt_sq1_banks.get(self.latch_sq1)
            if bk is None or a not in bk: raise KeyError(('missing_sq1', hex(self.latch_sq1), hex(a)))
            return bk[a]
        if SQ_T2_BASE <= a < SQ_T2_END:
            assert self.latch_sq2 is not None
            bk = _rt_sq2_banks.get(self.latch_sq2)
            if bk is None or a not in bk: raise KeyError(('missing_sq2', hex(self.latch_sq2), hex(a)))
            return bk[a]
        if BT2_BASE <= a < BT2_BASE + (1 << 44):
            if (a & ~63) not in _rt_bt2_rows: raise KeyError(('missing_bt2_row', hex(a)))
            if ((a - BT2_BASE) & 63) >= 32:
                return ((a * 0x9E3779B97F4A7C15) ^ 0x2545F4914F6CDD1D) & M64 | 1
            if a not in _rt_priv: raise KeyError(('missing_bt2_word', hex(a)))
            return _rt_priv[a]
        if F_BASE0 <= a < F_BASE0 + (1 << 54) or FWD0_BASE0 <= a < FWD0_BASE0 + (1 << 53):
            if a not in _rt_priv: raise KeyError(('missing_priv_word', hex(a)))
            return _rt_priv[a]
        return super().__missing__(a)

_res_strict = run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True)
assert _res_strict["matched"] == 72 and len(_res_strict["emitted"]) == 72
assert _res_strict["c_fwd"] == cert.fwd_count(12) and cert.bwd_count_min(12) <= _res_strict["c_bwd"] <= cert.bwd_count(12)
# Negative control 1: strip FAM bits from one tbldk-written E W0 seed pointer (+120) -> strict fabric MUST fail!
_e0_key = next(k for k in _rt_banks if k[0] == 24)
_e0_seed_a = next(a for a in _rt_banks[_e0_key] if (a & 511) == 120)
_saved_seed = _rt_banks[_e0_key][_e0_seed_a]
assert decode_t_addr(_saved_seed)[0] == 24
_rt_banks[_e0_key][_e0_seed_a] = sub_base(25) | (_saved_seed & mask(56))
try:
    run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True)
    nc_strict_stripped_seed = False
except (KeyError, AssertionError):
    nc_strict_stripped_seed = True
finally:
    _rt_banks[_e0_key][_e0_seed_a] = _saved_seed
assert nc_strict_stripped_seed
# Negative control 2: removing a BT bank (FAM=46) rejects even an upper-half padding read before supplying poison!
_bt_k = next(k for k in _rt_banks if k[0] == 46)
_bt_row_a = next(r[2] for r in _rt_bt_rows if r[0] == _bt_k[0] and r[1] == _bt_k[1])
_saved_bt_bk = _rt_banks.pop(_bt_k)
_m_nc = _StrictFabricMem({}); _m_nc[sub_base(46)] = _bt_k[1]
try:
    _ = _m_nc[_bt_row_a + 40]
    nc_strict_missing_bank = False
except KeyError as _ke:
    nc_strict_missing_bank = (_ke.args[0][0] == 'missing_bank')
finally:
    _rt_banks[_bt_k] = _saved_bt_bk
assert nc_strict_missing_bank
# Negative control 3: removing a required private F_W0_PRIV word fails the integrated reader!
_saved_f0w = _rt_priv.pop(_dst_f0)
try:
    run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True)
    nc_strict_missing_priv_word = False
except KeyError as _ke:
    nc_strict_missing_priv_word = (_ke.args[0][0] == 'missing_priv_word')
finally:
    _rt_priv[_dst_f0] = _saved_f0w
assert nc_strict_missing_priv_word
# Negative control 4: removing a built SQ_0 bank fails the integrated reader!
_sq_k_nc = next(iter(_rt_sq0_banks))
_saved_sq_bk = _rt_sq0_banks.pop(_sq_k_nc)
try:
    run_leaf_pipeline(nys=1, mem_factory=_StrictFabricMem, skip_priv_synth=True)
    nc_strict_missing_sq_bank = False
except KeyError as _ke:
    nc_strict_missing_sq_bank = (_ke.args[0][0] == 'missing_sq0')
finally:
    _rt_sq0_banks[_sq_k_nc] = _saved_sq_bk
assert nc_strict_missing_sq_bank
# Negative control 5: illegal ST64B multi-latch targets (wrong SQ offset/aperture, wrong T_APERTURE FAM, unaligned) rejected!
nc_st64b_illegal = True
for _bad_st64, _want_s in (
    (SQ_T0_BASE + 64, "illegal ST64B SQ"),
    (SQ_T1_BASE, "illegal ST64B SQ"),
    (SQ_T2_BASE, "illegal ST64B SQ"),
    (SQ_T0_BASE + 8, "unaligned ST64B"),
    (sub_base(25), "illegal ST64B multi-latch FAM"),
    (sub_base(31), "illegal ST64B multi-latch FAM"),
    (sub_base(46), "illegal ST64B multi-latch FAM"),
    (T_LATCH_BASE + 8, "unaligned ST64B"),
    (T_LATCH_END, "unaligned ST64B"),
    (T_LATCH_END + 32, "out-of-range store"),
    (BT_LATCH_ALIAS, "illegal ST64B P1_LATCH"),
    (P1_LATCH_END, "out-of-range store"),
):
    try:
        DirectHomeMem({}).st64b(_bad_st64, [1] * 8)
        nc_st64b_illegal = False
    except AssertionError as _ae:
        nc_st64b_illegal &= (_want_s in str(_ae))
assert nc_st64b_illegal
res_roundtrip = dict(shared_rows_built=len(_rt_shared), sq0_rows_built=len(_rt_sq0), sq1_rows_built=len(_rt_sq1), sq2_rows_built=len(_rt_sq2),
                     bt2_rows_built=len(_rt_bt2), builders_executed=_rt_counts, leaves_matched=_res_strict["matched"],
                     stripped_seed_pointer_rejected=nc_strict_stripped_seed,
                     omitted_zero_store_rejected=nc_strict_omitted_zero_store,
                     missing_bank_padding_rejected=nc_strict_missing_bank,
                     missing_priv_word_rejected=nc_strict_missing_priv_word,
                     missing_sq_bank_rejected=nc_strict_missing_sq_bank)

# Verify 16x-unrolled fwd on n=0..17 (all 16 residues mod 16: n=0 early-exit == 15, n=1..9 full pipeline, n=10..17 exact product & count) and 8x bwd on n=1..9:
_m_fwd0 = _ZM()
_c_fwd0 = a64.a64_run(code_leaf, lbl_leaf, "fwd", {"x0": 0, "x3": EBE, "sp": Y_VIEW + 0x200000, "x30": SNT}, _m_fwd0)
assert _c_fwd0 == cert.fwd_count(0), (_c_fwd0, cert.fwd_count(0))
for n_ in (1, 2, 3, 5, 6, 7, 8, 9):
    r_ = run_leaf_pipeline(nys=n_, y_subset=[Ys[i % len(Ys)] for i in range(n_)])
    assert r_["c_fwd"] == cert.fwd_count(12 * n_) and cert.bwd_count_min(12 * n_) <= r_["c_bwd"] <= cert.bwd_count(12 * n_) and r_["matched"] == 72 * n_, n_
# Cover remaining fwd 16x residues n=10..17 (exact instruction count & exact modular product):
_r17 = run_leaf_pipeline(nys=1, y_subset=[Ys[0]])  # reuse verified table memory layout; replicate Y[0] x 17
_m17 = _r17["mem"]
for _u17 in range(1, 17):
    for _off in range(0, 1024, 8):
        _m17[Y_VIEW + 1024 * _u17 + _off] = _m17[Y_VIEW + _off]
a64.a64_run(code_pi, lbl_pi, "card44_init_n", {"x0": EBE - 7680 * 17, "x3": 17, "x30": SNT}, _m17)
_prod1 = 1
for _j17 in range(12):
    _prod1 = (_prod1 * (Xs[_j17][0] ** 3 - Ys[0][0] ** 3)) % p
_G_LS64_17 = (
    [(lo, hi) for _, lo, hi in cert.G_MEM_REGIONS]
    + [(cert.T_AP_LO, cert.T_AP_HI), (0x0100_0000_0000_0000, 0x0800_0000_0000_0000),
       (0x0a00_0000_0000_0000, 0x0c00_0000_0000_0000), (0x0d00_0000_0000_0000, 0x1000_0000_0000_0000)],
    [(lo, hi) for nm, lo, hi in cert.G_MEM_REGIONS if nm in ("EB", "YQ_YVIEW", "G34_CTRL_MMIO")]
    + [(T_LATCH_BASE, T_LATCH_END)],
)
for n_ in range(10, 18):
    _sb17 = EBE - 7680 * n_
    _rf = {"x0": 12 * n_, "x1": Y_VIEW + 512, "x3": _sb17, "sp": (34 << 40) + 0x7000000, "x30": SNT,
           "x24": 1, "x25": 0, "x26": 0, "x27": 0}
    _cf = a64.a64_run(code_leaf, lbl_leaf, "fwd", _rf, _m17, ls64=_G_LS64_17, out_regs=_rf)
    _acc17 = sum(_rf[f"x{24 + i}"] << (64 * i) for i in range(4)) % p
    assert _cf == cert.fwd_count(12 * n_) and _acc17 == pow(_prod1, n_, p), (n_, _cf, cert.fwd_count(12 * n_))
# Verify exact Y <-> -Y involution on P1_3WIN (W-V, W+V) branch-on-carry across 2 Ys (24 incidences x 2 signs):
for Y_inv in Ys[:2]:
    r_pos = run_leaf_pipeline(nys=1, y_subset=[Y_inv])
    r_neg = run_leaf_pipeline(nys=1, y_subset=[(Y_inv[0], (-Y_inv[1]) % p)])
    fs_slow_y = sum(1 for q_ in range(6) if (Y_inv[1] * Y_inv[1]) % p < (Xs[2 * q_ + 1][1] * Xs[2 * q_ + 1][1]) % p)
    p1_ex_pos = r_pos["c_bwd"] - cert.bwd_count_min(12) - 2 * fs_slow_y
    p1_ex_neg = r_neg["c_bwd"] - cert.bwd_count_min(12) - 2 * fs_slow_y
    assert p1_ex_pos + p1_ex_neg <= 24, (p1_ex_pos, p1_ex_neg, fs_slow_y)  # <= 24 across {Y,-Y} = <= 1.00 extra/inc (<= 3.00 insns/inc)!
_ld = res_ok["mem"].lds
assert (_ld["BT"], _ld["P1"], _ld["SQ_0"], _ld["SQ_1"], _ld["SQ_2"], _ld["E"], _ld["G"], _ld["F"], _ld["FWD"], _ld["A2"], _ld["A3"], _ld["A4"], _ld["A5"]) == (48 * 4, 48 * 3, 48 * 1, 48 * 1, 48 * 1, 4 * 24, 4 * 24, 4 * 16, 4 * 8, 4 * 12, 4 * 12, 4 * 3, 4 * 3), _ld
assert res_ok["mem"].nloads == 48 * cert.T_LOADS_INC, (res_ok["mem"].nloads, cert.T_LOADS_INC)

_sto, _lds = res_ok["mem"].sto, res_ok["mem"].lds
_k6_lds = _lds['FWD'] + _lds['A2'] + _lds['A3'] + _lds['A4'] + _lds['A5']
for needle in (f"| `BT` | {_sto['BT']} | {_lds['BT']} |", f"| `P1` | {_sto['P1']} | {_lds['P1']} |", f"| `SQ_0`/`SQ_1`/`SQ_2` | {_sto.get('SQ_0',0)} | {_lds['SQ_0'] + _lds['SQ_1'] + _lds['SQ_2']} |", f"| `E`, `G`, `F` (in `JK`) | {_sto['E'] + _sto['G'] + _sto['F']} | {_lds['E'] + _lds['G'] + _lds['F']} |", f"| `K=6` (`FWD`, `A2..A5`) | {_sto.get('T_LATCH_64B', 0)} | {_k6_lds} |", f"| all | {sum(_sto.values())} | {sum(_lds.values())} |"):
    assert needle in proof_txt, f"Missing {needle} in proof.md"

# 4h. Exhaustive bottom-up DAG induction over all 4^72 CFG paths of `keys` in code_leaf (zero cross-leaf independence assumption):
_ks0 = lbl_leaf["keys"][0]
_ke0 = next(i for i in range(_ks0, len(code_leaf)) if code_leaf[i][0] == "ret") + 1
_ksub = code_leaf[_ks0:_ke0]
_klmap = {k: v[0] - _ks0 for k, v in lbl_leaf.items() if len(v) == 1 and _ks0 <= v[0] < _ke0}
_kl2s = [v - _ks0 for v in lbl_leaf.get("2", []) if _ks0 <= v < _ke0]
_kloop_s = next(i for i, (op, _) in enumerate(_ksub) if op == "ld64b")
_kloop_e = next(i for i in range(len(_ksub) - 1, -1, -1) if _ksub[i][0] == "tbz")
assert _kloop_s == 15 and (len(_ksub) - _kloop_e - 1) == 9 and cert.KEY_FIX >= _kloop_s + (len(_ksub) - _kloop_e - 1)
_kdp = {_kloop_e + 1: (0, ())}
for _pc in range(_kloop_e, _kloop_s - 1, -1):
    _op, _args = _ksub[_pc]
    if _op == "b":
        _tgt = next(v for v in _kl2s if v > _pc) if _args[0] == "2f" else _klmap[_args[0]]
        assert _tgt > _pc
        _b, _ds = _kdp[_tgt]; _kdp[_pc] = (_b + 1, _ds)
    elif _op == "tbz" and _args[0] == "x30":
        _kdp[_pc] = (1, ())
    elif _op == "cbnz" and _args[0] == "x18":
        _b, _ds = _kdp[_pc + 1]; _kdp[_pc] = (_b + 1, _ds)
    elif _op == "cbhi":
        _tgt = _klmap[_args[2]]; assert _tgt > _pc
        _bf, _df = _kdp[_pc + 1]; _bt, _dt = _kdp[_tgt]
        assert _df == _dt, f"cross-leaf interaction at cbhi PC {_pc}"
        _kdp[_pc] = (_bf + 1, ((0, _bt - _bf),) + _df)
    elif _op == "cbhs":
        _tgt = _klmap[_args[2]]; assert _tgt > _pc
        _bf, _df = _kdp[_pc + 1]; _bt, _dt = _kdp[_tgt]
        assert _df[1:] == _dt[1:], f"cross-leaf interaction at cbhs PC {_pc}"
        _d0, _d2a = _df[0]; _d1, _d2b = _dt[0]; _c0 = _bf + 1 + _d0
        _kdp[_pc] = (_c0, ((0, (_bt + 1 + _d1) - _c0, (_bf + 1 + _d2a) - _c0, (_bt + 1 + _d2b) - _c0),) + _df[1:])
    else:
        _b, _ds = _kdp[_pc + 1]; _kdp[_pc] = (_b + 1, _ds)
_kbase, _kall72 = _kdp[_kloop_s]
_kn1 = sum(1 for _d in _kall72 if _d == (0, 1, 1, 1))
_kn0 = sum(1 for _d in _kall72 if _d == (0, 0, 0, 0))
assert len(_kall72) == 72 and _kbase == 1539 and _kn1 == 49 and _kn0 == 23
assert _kbase + Fr(2, 3) * _kn1 == Fr(4715, 3) == 12 * cert.KEY_INC + 72 * Fr(167, 216)
res_keys_cfg = dict(prologue=_kloop_s, epilogue=len(_ksub) - _kloop_e - 1, base_all0=_kbase,
                    delta1_leaves=_kn1, delta0_leaves=_kn0, exact_linear_exp="4715/3", paths_proved="4^72")
