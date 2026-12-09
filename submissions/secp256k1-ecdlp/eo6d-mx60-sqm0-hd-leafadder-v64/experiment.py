"""A64."""
import gc,hashlib,json,os,pathlib,random,re,sys,time,io,contextlib,runpy
from collections import defaultdict as dd
from fractions import Fraction as Fr
T0 = time.time()
cfg = json.loads(sys.stdin.read() or "{}")
SEED = int(cfg.get("seed",20261204))
HERE = next(b for b in (pathlib.Path(__file__).resolve().parent,pathlib.Path("/snapshot/files"),pathlib.Path.cwd())
            if (b / "certificate.py").is_file())
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE / "kernels"))
import certificate as cert
import a64
import functools as _ft
a64.expand = _ft.lru_cache(maxsize=None)(a64.expand)
csum = cert.summary()
assert csum["all_checks_pass"],csum["failed"]
_max_q1g = max(cert.Q1G)
_no = io.StringIO()
with contextlib.redirect_stdout(_no): runpy.run_path(str(HERE / "numeric_check.py"),run_name="__main__")
numeric_result = json.loads(_no.getvalue()); del _no
assert numeric_result.pop("certificate") == json.loads(json.dumps(csum))
for _ca in ("WGL","WGR","WGG_FIX","MAIN_G","MAIN_CROSS_G","MAIN_SAME_G","SAMEX","TRIPLES_G","QUADS_G","SG","PHIN","PHIN_OVF","Q1G","MQ1","MG"):
    if hasattr(cert,_ca): delattr(cert,_ca)
gc.collect()
K = HERE / "kernels"
BASES = {0: 34 * (1 << 40) + 0x7800000,1: 192 * (1 << 40) + (20 << 20),2: (1 << 55) - (32 << 20),3: (1 << 63) + (1 << 34)}
def materialize(text,role=2,pe=0):
    base = BASES[role]
    vals = {16: base + 2048 * pe,32: base + 65536,40: base + 2 * 65536,48: base + 3 * 65536,64: base + 4 * 65536}
    def sub(m):
        reg,kind = m.group(1),int(m.group(2)); v = vals[kind]
        return "\n".join(("mov" if j == 0 else "movk") + " " + reg + ",#" + str((v >> (16 * j)) & 65535) + ("" if j == 0 else ",lsl #" + str(16 * j)) for j in range(4))
    return re.sub(r"^CONST (x\d+),(\d+)\s*$",sub,text,flags=re.M)
code_leaf,lbl_leaf = a64.a64_load((K / "leaf.s").read_text())
_ys_src = (K / "ystage.s").read_text() + "\n" + (K / "ytransport.s").read_text()
code_ys,lbl_ys = a64.a64_load(_ys_src)
code_secp_ys,lbl_secp_ys = a64.a64_load((K / "secp_fe.s").read_text() + "\n" + _ys_src)
len_secp = len(code_secp_ys) - len(code_ys)
_rt_raw = (K / "route.s").read_text()
code_rt,lbl_rt = a64.a64_load(materialize((K / "generic.s").read_text() + "\n" + _rt_raw,role=2,pe=0))
code_pi,lbl_pi = a64.a64_load((K / "pointer_init.s").read_text())
tot_insns = len(code_leaf) + len_secp + len(code_rt) + len(code_ys) + len(code_pi)
tot_bytes = tot_insns * 4
generic_count = len(a64.a64_load(materialize((K / "generic.s").read_text(),role=2,pe=0))[0])
assembled_variants = tot_bytes + 15 * 4 * generic_count
assert assembled_variants == csum["program"]["assembled"],(assembled_variants,csum["program"]["assembled"])
assert assembled_variants + 262144 <= cert.PROGRAM_BYTES
def rt_target(i,t):
    if t[:-1].isdigit() and t[-1:] in ("f","b"):
        c = lbl_rt[t[:-1]]
        return [q for q in c if q > i][0] if t[-1] == "f" else [q for q in c if q <= i][-1]
    return lbl_rt[t][0] if t in lbl_rt and len(lbl_rt[t]) == 1 else None
tb_all = [(abs(4 * (rt_target(i,ops[-1]) - i)),ops[-1]) for i,(mn,ops) in enumerate(code_rt)
          if mn in ("tbz","tbnz") and rt_target(i,ops[-1]) is not None]
assert len(tb_all) == sum(1 for mn,ops in code_rt if mn in ("tbz","tbnz"))
tb_far = max((d for d,_ in tb_all),default=0)
assert tb_far < 32768
def mask(w): return (1 << w) - 1
Z_AP_LO,Z_AP_HI = cert.Z_AP_LO,cert.Z_AP_LO + 300 * cert.Z_128T_BYTES
Z_TRIG_LO,Z_TRIG_HI = cert.Z_TRIG_LO,cert.Z_TRIG_LO + cert.Z_TRIG_BYTES
Z_ACT_LO,Z_ACT_HI = cert.Z_ACT_LO,cert.Z_ACT_LO + cert.Z_ACT_BYTES
FAM_BASE_64P = cert.FAM_BASE_64P
TOP8_TO_FAM = {v: k for k,v in FAM_BASE_64P.items()}
def sub_base(fam):
    if fam < 300: return Z_AP_LO + (fam << 47)
    assert 300 <= fam < 312,fam
    return FAM_BASE_64P[fam] << 56
def decode_t_addr(a):
    if (a >> 56) in TOP8_TO_FAM: return TOP8_TO_FAM[a >> 56],a & mask(56)
    return None
FAM_K6_32 = (300,301,302,303,304,305,306)
FAM_K6_8  = (307,308,309,310,311)
K6_32_SPEC=((57,1,0,0,0,0),(57,1,102,2,2,0),(57,2,2,0,0,0),(57,2,104,0,0,0),(57,2,206,3,52,0),(57,3,52,0,0,0),(57,3,154,0,0,0))
K6_8_SPEC=((56,4,0,0,0,0),(56,4,103,0,0,0),(55,5,0,4,50,206),(55,5,52,0,0,0),(55,5,154,0,0,0))
H_LATCH_BASE,H_LATCH_END = 0x0c00_0000_0000_0000,0x0c00_0000_0000_0030
T_LATCH_BASE,T_LATCH_END = 0x0c00_0000_0000_09c0,0x0c00_0000_0000_0a40
H_HH_BASE    = 0x7000_0000_0000_0000
H_HH_END     = 0x7001_0000_0000_0000
H_OVF_CUR    = 0x7200_0000_0000_0000
H_OVF_BUF_BASE = 0xfff8_0000_0000_0000
H_OVF_BUF_END  = 0xffff_ffff_ffff_ffe0  
H_OVF_REGION_END = 1 << 64
NX_OVF_BASE    = 0xfff4_0000_0000_0000
SQ_T0_BASE,SQ_T0_END = cert.SQ_AP_T0_LO,cert.SQ_AP_T0_LO + cert.SQ_AP_T0_BYTES
SQ_LEAF_BASE = cert.SQ_AP_LEAF_LO
SQ_T1_BASE,SQ_T1_END = cert.SQ_AP_T1_LO,cert.SQ_AP_T1_LO + cert.SQ_AP_T1_BYTES
SQ_T2_BASE,SQ_T2_END = cert.SQ_AP_T2_LO,cert.SQ_AP_T2_LO + cert.SQ_AP_T2_BYTES
BETA_T0_BASE,BETA_T0_END = cert.BETA_AP_T0_LO,cert.BETA_AP_T0_LO + cert.BETA_AP_BYTES
BETA_T1_BASE,BETA_T1_END = cert.BETA_AP_T1_LO,cert.BETA_AP_T1_LO + cert.BETA_AP_BYTES
BETA_T2_BASE,BETA_T2_END = cert.BETA_AP_T2_LO,cert.BETA_AP_T2_LO + cert.BETA_AP_BYTES
G34_SCRATCH_K6 = 0x2200_0701_0000
rng = random.Random(SEED)
M64 = (1 << 64) - 1
M128 = (1 << 128) - 1
def extr(hi,lo,sh): return (((hi << 64) | lo) >> sh) & M64
def bfi(dst,src,lsb,w):
    m = ((1 << w) - 1) << lsb
    return (dst & ~m) | ((src & ((1 << w) - 1)) << lsb)
for _ in range(5000):
    w = rng.getrandbits(256); w2 = rng.getrandbits(256)
    a,q,c_,d = w & M64,(w >> 64) & M64,(w >> 128) & M64,(w >> 192) & M64
    a2,q2,c2,d2 = w2 & M64,(w2 >> 64) & M64,(w2 >> 128) & M64,(w2 >> 192) & M64
    w0_,w1_,w2_,w3_ = a,q,c_,d; w4_,w5_,w6_,w7_ = q2,c2,d2,a2
    z0_r,z0_b = w0_ & mask(39),w3_
    z1_r,z1_b = w1_ & mask(39),((w0_ >> 39) | ((w1_ >> 39) << 25) | (((w2_ >> 38) & 0x3fff) << 50)) & M64
    zz_r,zz_b = w2_ & mask(38),((w2_ >> 52) | ((w4_ >> 38) << 12) | ((w5_ >> 38) << 38)) & M64
    z20_r,z20_b = w4_ & mask(38),w6_
    z21_r,z21_b = w5_ & mask(38),w7_
    assert (z0_r | (z0_b << 192)) + (((z1_b & mask(25)) << 39) | (z1_r << 64) | (((z1_b >> 25) & mask(25)) << 103) | (((z1_b >> 50) & mask(14)) << 166)) + ((zz_r << 128) | ((zz_b & mask(12)) << 180)) == w
    assert ((z20_r << 64) | (z20_b << 192)) + (z21_b | (z21_r << 128)) + ((((zz_b >> 12) & mask(26)) << 102) | (((zz_b >> 38) & mask(26)) << 166)) == w2
    assert (z0_r << 8) + 256 <= cert.Z_128T_BYTES and (z1_r << 8) + 256 <= cert.Z_128T_BYTES
    assert (zz_r << 8) + 256 <= cert.Z_64T_BYTES and (z20_r << 8) + 256 <= cert.Z_64T_BYTES and (z21_r << 8) + 256 <= cert.Z_64T_BYTES
    b0_r,b0_b = a & mask(46),(a >> 46) | ((q & mask(22)) << 18)
    b1_r,b1_b = (q >> 22) | ((c_ & mask(4)) << 42),(c_ >> 4) & mask(39)
    b2_r,b2_b = (c_ >> 43) | ((d & mask(25)) << 21),d >> 25
    assert (b0_r | (b0_b << 46)) + ((b1_r | (b1_b << 46)) << 86) + ((b2_r | (b2_b << 46)) << 171) == w
    v202 = w & mask(202); w3_ = rng.getrandbits(256)
    a3,q3,c3,d3 = w3_ & M64,(w3_ >> 64) & M64,(w3_ >> 128) & M64,(w3_ >> 192) & M64
    r0_,l0_ = a & mask(45),extr(q,a,45) & mask(57)
    r1_,l1_ = extr(c_,q,38) & mask(45),bfi(extr(d,c_,17) & 0x1fffffffffffffc,a2,0,2)
    r2_,l2_ = (a2 >> 2) & mask(45),extr(q2,a2,47) & mask(57)
    r3_,l3_ = extr(c2,q2,40) & mask(45),extr(d2,c2,21) & mask(57)
    r4_,l4_ = (d2 >> 14) & mask(45),bfi((d2 >> 7) & 0x01f0000000000000,a3,0,52)
    r5_,l5_ = extr(q3,a3,52) & mask(45),extr(c3,q3,33) & mask(57)
    r6_,l6_ = extr(d3,c3,26) & mask(45),d3 >> 7
    assert (r0_ | (l0_ << 45)) + ((r1_ | ((l1_ >> 2) << 45)) << 102) == v202
    assert (l1_ & 3) + ((r2_ | (l2_ << 45)) << 2) + ((r3_ | (l3_ << 45)) << 104) + ((r4_ | ((l4_ >> 52) << 45)) << 206) == w2
    assert (l4_ & mask(52)) + ((r5_ | (l5_ << 45)) << 52) + ((r6_ | (l6_ << 45)) << 154) == w3_
    r7_,l7_ = a2 & mask(47),extr(q2,a2,47) & mask(56)
    r8_,l8_ = extr(c2,q2,39) & mask(47),extr(d2,c2,22) & mask(56)
    r9_,l9_ = a3 & mask(47),bfi(d2 >> 14,a3 >> 47,50,5)
    r10_,l10_ = extr(q3,a3,52) & mask(47),extr(c3, q3, 35) & mask(55)
    r11_, l11_ = extr(d3, c3, 26) & mask(47), d3 >> 9
    assert (r7_ | (l7_ << 47)) + ((r8_ | (l8_ << 47)) << 103) + ((l9_ & mask(50)) << 206) == w2
    assert (r9_ | ((l9_ >> 50) << 47)) + ((r10_ | (l10_ << 47)) << 52) + ((r11_ | (l11_ << 47)) << 154) == w3_
    sq_z0 = a & 1; sq_m = (a >> 1) & mask(31)
    sq_a_lo, sq_a_hi = extr(q, a, 32), extr(c_, q, 32) & mask(48)
    sq_b_lo, sq_b_hi = extr(d, c_, 16), d >> 16
    sq_a = sq_a_lo + (sq_a_hi << 64); sq_b = sq_b_lo + (sq_b_hi << 64); sq_s = sq_a + sq_b
    assert sq_z0 + 2 * sq_m + (sq_a << 32) + (sq_b << 144) == w and sq_s < (1 << 113)
    assert SQ_T0_BASE + ((sq_a >> 63) << 6) + 64 <= SQ_T0_END
    assert SQ_T1_BASE + ((sq_b >> 63) << 6) + 64 <= SQ_T1_END
    assert SQ_T2_BASE + ((sq_s >> 64) << 6) + 64 <= SQ_T2_END
p, r, C0, BETA = cert.p, cert.r, cert.C0, cert.BETA_P
BETA2 = (BETA * BETA) % p
SQ_BIAS = ((1 << 30) * C0) % p
SQ_K0 = (pow(2, 62, p) - pow(2, 174, p)) % p
SQ_K1 = (pow(2, 286, p) - pow(2, 174, p)) % p
SQ_K2 = pow(2, 174, p)
SQ_INV4 = pow(4, -1, p)
GX = int("79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798", 16)
GY = int("483ada7726a3c4655da4fbfc0e1108a8fd17b448a68554199c47d08ffb10d4b8", 16)
SNT = 0x5E5E5E5E5E5E5E5E
BT = (1, BETA, BETA2)
def ec_add(P, Q):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0]:
        if (P[1] + Q[1]) % p == 0: return None
        s = 3 * P[0] * P[0] * pow(2 * P[1], -1, p) % p
    else:
        s = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, p) % p
    x = (s * s - P[0] - Q[0]) % p
    return (x, (s * (P[0] - x) - P[1]) % p)
def ec_mul(k, P):
    R = None; A = P
    while k:
        if k & 1: R = ec_add(R, A)
        A = ec_add(A, A); k >>= 1
    return R
def put(m, a, v, n=4):
    for i in range(n): m[a + 8 * i] = (v >> (64 * i)) & M64
def limbs(v, n=4): return [(v >> (64 * i)) & M64 for i in range(n)]
def t128(v): return ((v % p) << 128) // p
def round_fe1(v): return ((((v % p) << 129) + p) // (2 * p)) & M128
def ffast_words(c):
    c %= p; f = (c << 128) + ((c * C0) >> 128)
    return [(f >> (64 * i)) & M64 for i in range(6)]
def exk(x): return max((BT[m] * x % p, m) for m in range(3))
def rfields(a, b):
    hv, lv, hu, lu = a >> 64, a & M64, b >> 64, b & M64
    return (lv >> 20), (lu >> 20), (hu >> 19), (hv >> 23)
def class_label(x):
    v = exk(x)[0]; d1, d2, p45, q38 = rfields(t128(v), t128(BETA * v % p))
    return (d1, d2, p45 & mask(43), q38)
CUBE_EXP = pow(3, -1, (p - 1) // 3)
Xs = []
for q in range(30):
    X0 = ec_mul(rng.randrange(1, r), (GX, GY))
    A0 = pow(X0[1], 2, p)
    for dlt in range(1, 50000):
        A1 = (A0 + dlt) % p
        if pow(A1, (p - 1) // 2, p) == 1 and pow((A1 - 7) % p, (p - 1) // 3, p) == 1:
            y1 = pow(A1, (p + 1) // 4, p); x1 = pow((A1 - 7) % p, CUBE_EXP, p)
            if pow(x1, 3, p) == (A1 - 7) % p: Xs.extend([X0, (x1, y1)]); break
_Y_C = {}
def _y_ok(Y):
    if Y in _Y_C: return True
    Ay, Yn, res = (Y[1] * Y[1]) % p, (Y[0], (-Y[1]) % p), []
    if any((X[1] * X[1]) % p == Ay for X in Xs): return False
    for j, X in enumerate(Xs):
        for t in range(3):
            pX = (BT[t] * X[0] % p, X[1])
            for s, Ys_ in ((1, Y), (-1, Yn)):
                P = ec_add(pX, Ys_)
                if P is None: return False
                x = P[0]; vs = (x, BETA * x % p, BETA2 * x % p); hs = [t128(v_) >> 64 for v_ in vs]
                if any(h_ < 256 or h_ >= M64 - 255 for h_ in hs) or min(abs(hs[0] - hs[1]), abs(hs[0] - hs[2]), abs(hs[1] - hs[2])) < 256: return False
                v = max(vs); a, b = t128(v), t128(BETA * v % p); hv, lv, hu, lu = a >> 64, a & M64, b >> 64, b & M64
                if not (96 <= (hv & 0x7fffff) <= 0x7fff9f and 96 <= (hu & 0x7ffff) <= 0x7ff9f and 112 <= (lv & 0xfffff) <= 0xfff8f and 112 <= (lu & 0xfffff) <= 0xfff8f): return False
                res.append(((j, t, s), (lv >> 20, lu >> 20, (hu >> 19) & mask(43), hv >> 23)))
    _Y_C[Y] = res; return True
while True:
    Y0 = ec_mul(rng.randrange(1, r), (GX, GY))
    if _y_ok(Y0): break
s_slice = pow(Y0[0], 3, p) >> 202
Ys = [Y0]
while len(Ys) < 4:
    b3 = (s_slice << 202) | rng.getrandbits(202)
    if b3 >= p: continue
    Ay = (b3 + 7) % p
    if pow(Ay, (p - 1) // 2, p) == 1 and pow(b3, (p - 1) // 3, p) == 1:
        xy = pow(b3, CUBE_EXP, p); yy = pow(Ay, (p + 1) // 4, p)
        if pow(xy, 3, p) == b3 and pow(yy, 2, p) == Ay and _y_ok((xy, yy)): Ys.append((xy, yy))
FWD_ACC_END = 0x2a00_8000_0000
G_SUB_CONST = 0x2200_0800_0000
FF_OFFS = (128, 176, 224, 272, 320, 368, 416, 464, 512, 576)
Y_VIEW = 38 << 40
S_HIGH = s_slice << 202
As = [pow(X[1], 2, p) for X in Xs]
def _make_coeffs(X):
    a, yX = X; A = (yX * yX) % p; a2 = (a * a) % p; a3 = (a2 * a) % p; a4 = (a2 * a2) % p
    return dict(E0_z=(3*a3+2*A)%p, E0_z2=(24*a3*A)%p, E1_0=a, E1_z=(3*a4+4*a*A)%p, E1_z2=(24*a4*A)%p,
                E2_z=(3*a2)%p, E2_z2=(24*a2*A)%p, O0_z=(2*yX)%p, O0_z2=(24*a3*yX)%p,
                O1_z=(4*a*yX)%p, O1_z2=(24*a4*yX)%p, O2_z2=(24*a2*yX)%p)
XCOEFFS = [_make_coeffs(X) for X in Xs]
def _pmul(a_, b_):
    r_ = [0] * (len(a_) + len(b_) - 1)
    for i_, x_ in enumerate(a_):
        for j_, y_ in enumerate(b_): r_[i_ + j_] = (r_[i_ + j_] + x_ * y_) % p
    return r_
def _proots(rts_):
    pol_ = [1]
    for rt_ in rts_: pol_ = _pmul(pol_, [(-rt_) % p, 1])
    return pol_
Ps = [_proots([As[2*q], As[2*q+1]]) for q in range(30)]
Qs = [_pmul(_pmul(Ps[3*h], Ps[3*h+1]), Ps[3*h+2]) for h in range(10)]
POLY40 = [Qs[1], Qs[0], Qs[3], Qs[2], Qs[5], Qs[4], Qs[7], Qs[6], Qs[9], Qs[8]]
for _g in range(5):
    _b = 6 * _g
    POLY40 += [_pmul(Ps[_b + 1], Ps[_b + 2]), _pmul(Ps[_b], Ps[_b + 2]), _pmul(Ps[_b], Ps[_b + 1]),
               _pmul(Ps[_b + 3], Ps[_b + 4]), _pmul(Ps[_b + 4], Ps[_b + 5]), _pmul(Ps[_b + 3], Ps[_b + 5])]
POLY40 = tuple(POLY40)
PERTURB_Z, PERTURB_SQ, WORST = [False], [False], [False]
def fam_kind(f):
    if 0 <= f < 120: return 'Z'
    if 120 <= f < 240: return 'Z2'
    if 240 <= f < 300: return 'ZZ2'
    if f in FAM_K6_32: return 'K6_32'
    assert f in FAM_K6_8, 'unknown FAM %d' % f
    return 'K6_8'
def bank_row(fam, latch, sub_off):
    if 0 <= fam < 240:
        is_z2 = fam >= 120
        f0 = fam - 120 if is_z2 else fam
        j, k = divmod(f0, 2)
        if not is_z2:
            assert sub_off < cert.Z_128T_BYTES, hex(sub_off)
            return 'Z', k, j, (latch << 39) | ((sub_off >> 8) & mask(39)), 8, 0
        assert sub_off < cert.Z_64T_BYTES, hex(sub_off)
        return 'Z2', k, j, (latch << 38) | ((sub_off >> 8) & mask(38)), 8, 0
    if 240 <= fam < 300:
        j = fam - 240; assert sub_off < cert.Z_64T_BYTES, hex(sub_off)
        return 'ZZ2', 2, j, (latch << 38) | ((sub_off >> 8) & mask(38)), 8, 0
    if fam in FAM_K6_32:
        k = fam - 300; lb_ = K6_32_SPEC[k][0]; assert latch < (1 << lb_)
        return 'K6_32', k, None, (latch << 45) | ((sub_off >> 11) & mask(45)), 11, 0
    assert fam in FAM_K6_8, 'unknown FAM %d' % fam
    k = fam - 307; lb_ = K6_8_SPEC[k][0]; assert latch < (1 << lb_)
    return 'K6_8', k, None, (latch << 47) | ((sub_off >> 9) & mask(47)), 9, 0
def row_value_words(kind, k, j, idx, rb, sh):
    """Row content as {byte offset: 64-bit word} for all 312 shared aperture FAMs + SQ_0..2."""
    w = {}
    def putw(o, v, n=4):
        for i in range(n): w[o + 8 * i] = (v >> (64 * i)) & M64
    if kind in ('Z', 'Z2', 'ZZ2'):
        c = XCOEFFS[j]
        if WORST[0]:
            for off in (0, 32, 64, 96, 128): putw(off, p - 1, 4)
            putw(160, 0, 2); putw(176, 0, 2)
            return w
        if kind == 'ZZ2':
            latch, row = idx >> 38, idx & mask(38)
            dz = (row << 128) | ((latch & mask(12)) << 180)
            dz2 = (((latch >> 12) & mask(26)) << 102) | (((latch >> 38) & mask(26)) << 166)
            putw(0, (c["E0_z"] * dz + c["E0_z2"] * dz2) % p, 4)
            putw(32, (c["E2_z"] * dz + c["E2_z2"] * dz2) % p, 4)
            putw(64, (c["O0_z"] * dz + c["O0_z2"] * dz2) % p, 4)
            putw(96, (c["O1_z"] * dz + c["O1_z2"] * dz2) % p, 4)
            putw(128, (c["O2_z2"] * dz2) % p, 4)
            e1 = (c["E1_z"] * dz + c["E1_z2"] * dz2) % p
            putw(160, round_fe1((-BETA2 * e1) % p), 2); putw(176, round_fe1((-e1) % p), 2)
            return w
        is_z2 = (kind == 'Z2')
        r_bits = 38 if is_z2 else 39
        b, row = idx >> r_bits, idx & mask(r_bits)
        if not is_z2:
            if k == 0:
                dval = row | (b << 192)
            else:
                dval = ((b & mask(25)) << 39) | (row << 64) | (((b >> 25) & mask(25)) << 103) | (((b >> 50) & mask(14)) << 166)
        else:
            if k == 0:
                dval = (row << 64) | (b << 192)
            else:
                dval = b | (row << 128)
        sf = "_z2" if is_z2 else "_z"; e0 = (c["E0" + sf] * dval) % p
        if not is_z2 and PERTURB_Z[0] and k == 0 and j == 0: e0 = (e0 + (1 << 200)) % p
        putw(0, e0, 4); putw(32, (c["E2" + sf] * dval) % p, 4); putw(64, (c["O0" + sf] * dval) % p, 4)
        putw(96, (c["O1" + sf] * dval) % p, 4); putw(128, (c["O2_z2"] * dval) % p if is_z2 else 0, 4)
        e1 = (c["E1" + sf] * dval + (c["E1_0"] if is_z2 and k == 0 else 0)) % p
        putw(160, round_fe1((-BETA2 * e1) % p), 2); putw(176, round_fe1((-e1) % p), 2)
    elif kind == 'SQ_0':
        z0_ = (idx >> 63) & 1; a_ = ((idx >> 64) << 63) | (idx & mask(63))
        v0 = (SQ_K0 * a_ * a_ + z0_ * ((a_ << 31) + SQ_INV4) - SQ_BIAS) % p
        if PERTURB_SQ[0]: v0 = (v0 + (1 << 180)) % p
        putw(0, v0, 4); putw(32, SQ_T1_BASE, 4)
    elif kind == 'SQ_1':
        z0_ = (idx >> 63) & 1; b_ = ((idx >> 64) << 63) | (idx & mask(63))
        putw(0, (SQ_K1 * b_ * b_ + z0_ * (b_ << 143)) % p, 4); putw(32, 0, 4)
    elif kind == 'SQ_2':
        putw(0, (SQ_K2 * idx * idx) % p, 4); putw(32, 1 << 30, 4)
    elif kind == 'SQ_M0': putw(0, (((idx >> 1) & mask(31)) * idx), 2)
    elif kind == 'SQ_D':
        bk_, row_ = idx & M64, idx >> 64
        m_, dhi_ = bk_ >> 33, bk_ & mask(33)
        dlo_, carry_ = row_ >> 2, row_ & 3
        assert m_ < (1 << 31) and dhi_ < (1 << 33) and dlo_ < (1 << 31)
        z3_ = (dhi_ << 31) | dlo_
        putw(0, (cert.C0 * ((1 << 30) + ((m_ * z3_) >> 64) + carry_) - m_ * m_) & M64, 1)
    elif kind == 'K6_32':
        _, rdeg, rsh, pdeg, pbits, psh = K6_32_SPEC[k]
        l_, r_ = idx >> 45, idx & mask(45)
        d_prev = l_ & mask(pbits) if pbits else 0
        d_row = ((l_ >> pbits) << 45) | r_
        for ci_, pol_ in enumerate(POLY40):
            val_ = (pol_[rdeg] * (d_row << rsh) + (pol_[pdeg] * (d_prev << psh) if pbits else 0)) % p
            putw(32 * ci_, val_, 4)
    elif kind == 'K6_8':
        _, rdeg, rsh, pdeg, pbits, psh = K6_8_SPEC[k]
        l_, r_ = idx >> 47, idx & mask(47)
        d_prev = l_ & mask(pbits) if pbits else 0
        d_row = ((l_ >> pbits) << 47) | r_
        for ci_ in range(10):
            pol_ = POLY40[ci_]
            val_ = (pol_[rdeg] * (d_row << rsh) + (pol_[pdeg] * (d_prev << psh) if pbits else 0)) % p
            putw(32 * ci_, val_, 4)
    else:
        raise ValueError(f"unknown kind {kind!r}")
    return w
class _HomeMem(dd):
 def __init__(s,t): super().__init__(int); s._touches=t
 def __getitem__(s,a,_lo=H_HH_BASE,_hi=H_HH_END,_dg=dd.__getitem__):
  if _lo<=a<_hi: s._touches.add(("r",a))
  return _dg(s,a)
 def __setitem__(s,a,v,_lo=H_HH_BASE,_hi=H_HH_END,_ds=dict.__setitem__):
  if _lo<=a<_hi: s._touches.add(("w",a))
  _ds(s,a,v)
class HomeNode:
 def __init__(s):
  s.hh_inl=set(); s.hh_inl_touches=set(); s.mem=_HomeMem(s.hh_inl_touches)
  s.mem[H_OVF_CUR]=H_OVF_BUF_BASE
  s.mem[(1<<55)-160]=0x4000_0000_0010_5000; s.mem[(1<<55)-152]=0x4000_0000_0010_5000+(1<<30)
  s.mem[(1<<55)-144]=NX_OVF_BASE-8; s.mem[(1<<55)-136]=NX_OVF_BASE+(1<<30); s.mem[(1<<55)-128]=H_OVF_BUF_BASE
 @property
 def ovf_cur(s): return s.mem[H_OVF_CUR]
 @ovf_cur.setter
 def ovf_cur(s,v): s.mem[H_OVF_CUR]=v&M64
 def casp_hh(s,a,e0,e1,n0,n1):
  assert H_HH_BASE<=a<H_HH_END and (a&31)==0; s.hh_inl_touches.add(("casp",a))
  o0,o1=s.mem[a],s.mem[a+8]
  if o0==e0 and o1==e1: s.mem[a],s.mem[a+8]=n0,n1; s.hh_inl.add(a)
  return o0,o1
 def ldadd_ovf(s,a,val):
  assert a==H_OVF_CUR; old=s.mem[H_OVF_CUR]; s.mem[H_OVF_CUR]=(old+val)&M64; return old
 def w8(s,a,v):
  assert (H_HH_BASE<=a<H_HH_END) or (H_OVF_BUF_BASE<=a<H_OVF_REGION_END),hex(a); s.mem[a]=v&M64
_GLOBAL_RC = {}
class DirectHomeMem(dict):
 def __init__(s,homes):
  super().__init__(); s.homes=homes; s.latches=[None]*320
  s.z_act=None; s.latch_sq=[None,None,None]; s.latch_m0=None; s.latch_z3=None; s.latch_beta=[None,None,None]
  s.h_d1=s.h_d2=None; s.nstores=s.nreads=s.nloads=0; s.sto={}; s.lds={}
  s.casp_hits=s.casp_misses=0; s._row_cache=_GLOBAL_RC
 def _cur_home(s):
  assert s.h_d1 is not None and s.h_d2 is not None,"remote H access without latched (d1, d2)"
  return s.homes.setdefault((s.h_d1,s.h_d2),HomeNode())
 def st64b(s,a,words):
  assert (a&63)==0,f"unaligned ST64B: {hex(a)}"
  if a in (SQ_T0_BASE,SQ_LEAF_BASE):
   w0_,w1_,w2_,w3_,w4_,w5_,w6_,w7_=(x_&M64 for x_ in words)
   z0_=w0_&1; a_=(w0_>>32)|(w1_<<32)|((w2_&0xffff)<<96)
   b_=((w2_>>16)|(w3_<<48))&mask(112) if a==SQ_LEAF_BASE else w6_|((w7_&mask(48))<<64)
   sq2_=a_+b_ if a==SQ_LEAF_BASE else (w4_|((w5_&mask(49))<<64))
   s.latch_sq=[((z0_<<63)|(a_&mask(63)),a_>>63),((z0_<<63)|(b_&mask(63)),b_>>63),(sq2_&M64,sq2_>>64)]
   s.latch_m0=w0_; s.latch_z3=w3_
   s.nstores+=1; s.sto['SQ_0']=s.sto.get('SQ_0',0)+1; return
  if T_LATCH_BASE<=a<T_LATCH_END:
   assert a+64<=T_LATCH_END,f"out-of-range ST64B T_LATCH: {hex(a)}"
   f0=(a-T_LATCH_BASE)>>3; assert f0 in (0,8),f"illegal ST64B T_LATCH fam {f0}"
   for i_ in range(8):
    if f0+i_<12: s.latches[300+f0+i_]=words[i_]&M64
    else: assert (words[i_]&M64)==0,f"nonzero T_LATCH pad word {f0+i_}"
   s.nstores+=1; s.sto['T_LATCH_64B']=s.sto.get('T_LATCH_64B',0)+1; return
  if Z_TRIG_LO<=a<Z_TRIG_HI:
   assert ((a-Z_TRIG_LO)&255)==0,f"illegal ST64B Z_TRIG offset: {hex(a)}"
   j_=(a-Z_TRIG_LO)>>8; w0_,w1_,w2_,w3_,w4_,w5_,w6_,w7_=(x_&M64 for x_ in words)
   s.z_act=(j_,((2*j_,w3_,w0_&mask(39)),(2*j_+1,((w0_>>39)|((w1_>>39)<<25)|(((w2_>>38)&0x3fff)<<50))&M64,w1_&mask(39)),(240+j_,((w2_>>52)|((w4_>>38)<<12)|((w5_>>38)<<38))&M64,w2_&mask(38)),(120+2*j_,w6_,w4_&mask(38)),(120+2*j_+1,w7_,w5_&mask(38))))
   s.nstores+=1; s.sto['Z']=s.sto.get('Z',0)+1; return
  if Z_ACT_LO<=a<Z_ACT_HI or (a>>56) in TOP8_TO_FAM: raise AssertionError(f"illegal ST64B multi-latch target: {hex(a)}")
  if SQ_T0_BASE<=a<SQ_T2_END or SQ_LEAF_BASE<=a<SQ_LEAF_BASE+80: raise AssertionError(f"illegal ST64B SQ aperture target: {hex(a)}")
  if a==BETA_T0_BASE:
   w0_,w1_,w2_,w3_=(words[i_]&M64 for i_ in range(4))
   s.latch_beta=[(((w0_>>46)|((w1_&mask(22))<<18)),w0_&mask(46)),((w2_>>4)&mask(39),((w1_>>22)|((w2_&mask(4))<<42))),((w3_>>25)&mask(39),((w2_>>43)|((w3_&mask(25))<<21)))]
   s.nstores+=1; s.sto['BETA_0']=s.sto.get('BETA_0',0)+1; return
  if BETA_T0_BASE<=a<BETA_T2_END: raise AssertionError(f"illegal ST64B BETA aperture target: {hex(a)}")
  for k_,w_ in enumerate(words): s[a+8*k_]=w_
 def __setitem__(s,a,v):
  v&=M64; dt=decode_t_addr(a)
  if dt is not None:
   fam,_=dt; s.latches[fam]=v; s.nstores+=1; kd=fam_kind(fam); s.sto[kd]=s.sto.get(kd,0)+1
  elif Z_TRIG_LO<=a<Z_ACT_HI: raise AssertionError(f"illegal scalar write to Z_TRIG/Z_ACT: {hex(a)}")
  elif SQ_T0_BASE<=a<SQ_T2_END or SQ_LEAF_BASE<=a<SQ_LEAF_BASE+80: raise AssertionError(f"illegal SQ latch scalar write: {hex(a)}")
  elif BETA_T0_BASE<=a<BETA_T2_END: raise AssertionError(f"illegal BETA latch scalar write: {hex(a)}")
  elif H_LATCH_BASE<=a<H_LATCH_END:
   off=a-H_LATCH_BASE
   if off in (0,16): s.h_d1=v>>20
   elif off in (8,40): s.h_d2=v>>20
   elif off==24: s.h_d2=(~v&M64)>>20
   elif off==32: s.h_d1=(~v&M64)>>20
   else: raise AssertionError(f"unaligned H_LATCH MMIO offset {off}")
  elif T_LATCH_BASE<=a<T_LATCH_END:
   off=a-T_LATCH_BASE; assert (off&7)==0,f"unaligned T_LATCH MMIO offset {off}"; sl_=off>>3
   assert 0<=sl_<12,f"illegal T_LATCH FAM {sl_}"; fam=300+sl_; s.latches[fam]=v; s.nstores+=1; kd=fam_kind(fam); s.sto[kd]=s.sto.get(kd,0)+1
  elif H_LATCH_END<=a<H_LATCH_BASE+(1<<50): raise AssertionError(f"out-of-range store to local H_LATCH/T_LATCH MMIO block: {hex(a)}")
  elif a==H_OVF_CUR: h_=s._cur_home(); h_.ovf_cur=v; h_.mem[H_OVF_CUR]=v
  elif (H_HH_BASE<=a<H_HH_END) or (H_OVF_BUF_BASE<=a<H_OVF_REGION_END): s._cur_home().w8(a,v)
  else: dict.__setitem__(s,a,v)
 def casp(s,a,e0,e1,n0,n1):
  assert H_HH_BASE<=a<H_HH_END; o0,o1=s._cur_home().casp_hh(a,e0,e1,n0,n1)
  if o0==e0 and o1==e1: s.casp_misses+=1
  else: s.casp_hits+=1
  return o0,o1
 def ldadd(s,a,val):
  if a==H_OVF_CUR: return s._cur_home().ldadd_ovf(a,val)
  old=s[a]; s[a]=(old+val)&M64; return old
 def _z_target(s,a):
  if Z_TRIG_LO<=a<Z_TRIG_HI:
   j_,off_=divmod(a-Z_TRIG_LO,256)
   assert s.z_act is not None and s.z_act[0]==j_ and off_<64,f"illegal Z_TRIG read: {hex(a)}"
   fam,lt,row=s.z_act[1][0]; return fam,lt,(row<<8)|off_
  if Z_ACT_LO<=a<Z_ACT_HI:
   k_,off_=divmod(a-Z_ACT_LO,256)
   assert s.z_act is not None and 0<=k_<5 and off_<192,f"illegal Z_ACT read: {hex(a)}"
   fam,lt,row=s.z_act[1][k_]; return fam,lt,(row<<8)|off_
  if (a>>56) in TOP8_TO_FAM:
   fam=TOP8_TO_FAM[a>>56]; lt=s.latches[fam]; assert lt is not None; return fam,lt,a&mask(56)
  return None
 def _sq_target(s,a):
  leaf_alias=SQ_LEAF_BASE<=a<SQ_LEAF_BASE+80
  if leaf_alias:
   a=SQ_T0_BASE+(a-SQ_LEAF_BASE)
  if SQ_T0_BASE+64<=a<SQ_T0_BASE+80:
   assert s.latch_m0 is not None,"unlatched SQ_M0 read"
   return 3,SQ_T0_BASE+64,'SQ_M0',s.latch_m0,0,a-SQ_T0_BASE-64
  if SQ_T2_BASE+(1<<33)<=a<SQ_T2_BASE+(1<<35) and (a&7)==0:
   assert s.latch_m0 is not None and s.latch_z3 is not None,"unlatched SQ_D read"
   t_=(a-SQ_T2_BASE)>>3
   assert (1<<30)<=t_<=(1<<30)+3,"out-of-window SQ_D carry"
   bank_=(((s.latch_m0>>1)&mask(31))<<33)|(s.latch_z3>>31)
   row_=((s.latch_z3&mask(31))<<2)|(t_&3)
   return 4,SQ_T2_BASE+(1<<33),'SQ_D',bank_,row_,0
  for k_,lo_,nm_ in ((0,SQ_T0_BASE,'SQ_0'),(1,SQ_T1_BASE,'SQ_1'),(2,SQ_T2_BASE,'SQ_2')):
   if lo_<=a<lo_+64:
    assert s.latch_sq[k_] is not None,f"unlatched {nm_} read"
    lt,row=s.latch_sq[k_]; return k_,lo_,nm_,lt,row,a-lo_
  if SQ_T0_BASE<=a<SQ_T2_END: raise AssertionError(f"out-of-window SQ read: {hex(a)}")
  return None
 def _row(s,a,n):
  zt=s._z_target(a)
  if zt is not None: fam,lt,so=zt; rk=bank_row(fam,lt,so); mask_=(1<<rk[4])-1
  else:
   st=s._sq_target(a)
   if st is None: return None,0
   _,_,nm_,lt,row,so=st; rb_=3 if nm_=='SQ_D' else (4 if nm_=='SQ_M0' else 6); rk=(nm_,0,None,(row<<64)|lt,rb_,0); mask_=(1<<rb_)-1
  s.nreads+=n
  if n==8 or (so&63)==0: s.nloads+=1; s.lds[rk[0]]=s.lds.get(rk[0],0)+1
  ck=(WORST[0],PERTURB_Z[0],PERTURB_SQ[0],rk); rw=_ROW_CACHE.get(ck)
  if rw is None:
   if len(_ROW_CACHE)>=8192: _ROW_CACHE.clear()
   rw=row_value_words(*rk); _ROW_CACHE[ck]=rw
  return rw,so&mask_
 def ld64b(s,a):
  if type(s) is DirectHomeMem:
   rw,bo=s._row(a,8)
   if rw is not None:
    res=rw.get(-1-bo)
    if res is None: g=rw.get; res=(g(bo,0),g(bo+8,0),g(bo+16,0),g(bo+24,0),g(bo+32,0),g(bo+40,0),g(bo+48,0),g(bo+56,0)); rw[-1-bo]=res
    if a==SQ_LEAF_BASE: res=res[:4]+((s.latch_m0>>1)&mask(31),)+res[5:]
    return res
  res=(s[a],s[a+8],s[a+16],s[a+24],s[a+32],s[a+40],s[a+48],s[a+56])
  return res[:4]+((s.latch_m0>>1)&mask(31),)+res[5:] if a==SQ_LEAF_BASE else res
 def __missing__(s,a):
  if a==H_OVF_CUR: return s._cur_home().ovf_cur
  rw,bo=s._row(a,1); return 0 if rw is None else rw.get(bo,0)
def yptr_words_60(b3_lo, A, e):
    def bits_(v, lo, wd): return (v >> lo) & mask(wd)
    w = {}
    A2 = A * A % p; A3 = A2 * A % p; A4 = A2 * A2 % p; A5 = A4 * A % p
    k6_32_rl = (
        (bits_(b3_lo,   0, 45), bits_(b3_lo,  45, 57)),
        (bits_(b3_lo, 102, 45), (bits_(b3_lo, 147, 55) << 2) | bits_(A2, 0, 2)),
        (bits_(A2,      2, 45), bits_(A2,     47, 57)),
        (bits_(A2,    104, 45), bits_(A2,    149, 57)),
        (bits_(A2,    206, 45), (bits_(A2,   251,  5) << 52) | bits_(A3, 0, 52)),
        (bits_(A3,     52, 45), bits_(A3,     97, 57)),
        (bits_(A3,    154, 45), bits_(A3,    199, 57)),
    )
    k6_8_rl = (
        (bits_(A4,      0, 47), bits_(A4,     47, 56)),
        (bits_(A4,    103, 47), bits_(A4,    150, 56)),
        (bits_(A5,      0, 47), (bits_(A5,    47,  5) << 50) | bits_(A4,    206, 50)),
        (bits_(A5,     52, 47), bits_(A5,     99, 55)),
        (bits_(A5,    154, 47), bits_(A5,    201, 55)),
    )
    for k, (rk, lk) in enumerate(k6_32_rl):
        pk = sub_base(FAM_K6_32[k]) | (rk << 11)
        offs = (800 + 8 * k, 928 + 8 * k, 1056 + 8 * k, 1184 + 8 * k, 1312 + 8 * k) + tuple(1600 + 64 * c_ + 8 * k for c_ in range(15))
        for c_, off_ in enumerate(offs): w[e + off_] = pk + 64 * c_
        w[e + 1408 + 8 * k] = lk
    for c_ in range(15): w[e + 1600 + 64 * c_ + 56] = G34_SCRATCH_K6 + 2432 + 64 * c_
    for k, (rk, lk) in enumerate(k6_8_rl):
        pk = sub_base(FAM_K6_8[k]) | (rk << 9)
        for c_, base_o in enumerate((856, 984, 1112, 1240, 1368)): w[e + base_o + 8 * k] = pk + 64 * c_
        w[e + 1464 + 8 * k] = lk
    for off_ in (1504, 1512, 1520, 1528): w[e + off_] = 0
    return w
def extract_home_records(homes):
    recs = []
    for (d1, d2), h in homes.items():
        for a in sorted(h.hh_inl):
            w2, w3, qv, pv = h.mem[a], h.mem[a + 8], h.mem[a + 16], h.mem[a + 24]
            assert pv == 0, (hex(a), hex(pv))
            bkt = (~((a - H_HH_BASE) >> 5)) & mask(43)
            recs.append((d1, d2, bkt, qv >> 23, w2, w3, "inl"))
        end_ovf = H_OVF_BUF_END if (h.ovf_cur < H_OVF_BUF_BASE or h.ovf_cur >= H_OVF_BUF_END) else h.ovf_cur
        for a in sorted(k for k in h.mem if H_OVF_BUF_BASE <= k < end_ovf and (k & 31) == 0):
            w2, w3, qv, sv = h.mem[a], h.mem[a + 8], h.mem[a + 16], h.mem[a + 24]
            assert H_HH_BASE <= sv < H_HH_END and (sv & 31) == 0, (hex(a), hex(sv))
            bkt = (~((sv - H_HH_BASE) >> 5)) & mask(43)
            recs.append((d1, d2, bkt, qv >> 23, w2, w3, "ovf"))
    return recs
_EXP_C = {}; _YV_C = {}; _ROW_CACHE = {}
_G_LS64_C = (
    [(Z_TRIG_LO, Z_TRIG_HI), (Z_ACT_LO, Z_ACT_HI), (Y_VIEW, Y_VIEW + (1 << 37)), (SQ_T0_BASE, SQ_T0_BASE + 64), (SQ_LEAF_BASE, SQ_LEAF_BASE + 64), (SQ_T1_BASE, SQ_T1_BASE + 64), (SQ_T2_BASE, SQ_T2_BASE + 64),
     (1 << 56, 8 << 56), (cert.T_AP_LO, cert.T_AP_HI), (13 << 56, 16 << 56)] + [(lo, hi) for _, lo, hi in cert.G_MEM_REGIONS],
    [(SQ_T0_BASE, SQ_T0_BASE + 64), (SQ_LEAF_BASE, SQ_LEAF_BASE + 64), (T_LATCH_BASE, T_LATCH_END)] + [(lo, hi) for nm, lo, hi in cert.G_MEM_REGIONS if nm in ("EB", "G34_CTRL_MMIO")]
    + [(Y_VIEW, Y_VIEW + (1 << 37))] + [(Z_TRIG_LO + 256 * j_, Z_TRIG_LO + 256 * j_ + 64) for j_ in range(60)],
)
def _yview_frame(u, Y, mutate):
    k = (u, Y, mutate == 'perturb_ffast')
    w = _YV_C.get(k)
    if w is not None: return w
    e = Y_VIEW + 4096 * u; b, yy = Y; B = yy * yy % p; b2 = b * b % p; b3_lo = pow(b, 3, p) & ((1 << 202) - 1)
    w = {e + o: 0xdeadbeefcafebabe for o in range(0, 4096, 8)}
    B6_ = pow(B, 6, p)
    for o in (768, 896, 1024, 1152, 1280): put(w, e + o, B6_)
    put(w, e + 1536, pow(B, 4, p))
    for ci, cv in enumerate((b, BETA*b%p, b2, BETA*b2%p, (-b*yy)%p, BETA*b*yy%p, BETA2*yy%p, (-yy)%p, (-b2*yy)%p, BETA*b2*yy%p)):
        ws = ffast_words(cv)
        if mutate == 'perturb_ffast' and ci == 0: ws[3] ^= 1
        for wi, wv in enumerate(ws): w[e + FF_OFFS[ci] + 8 * wi] = wv
    w[e+560], w[e+568], w[e+624], w[e+632], w[e+1568] = B&M64, (B>>64)&M64, (B>>128)&M64, (B>>192)&M64, 0x123|(0x45678<<9)|(u<<44)
    w.update(yptr_words_60(b3_lo, B, e)); _YV_C[k] = w; return w
def run_leaf_pipeline(perturb_z=False, nys=2, mutate=None, mem_factory=None, skip_priv_synth=False,
                      w2_base=0x1234567800000000, homes=None, y_subset=None, s_override=None):
    PERTURB_Z[0] = perturb_z; PERTURB_SQ[0] = (mutate == 'perturb_sq')
    Ys_run = (globals()['Ys'][:nys] if y_subset is None else y_subset); NY = len(Ys_run)
    if homes is None: homes = {}
    mem = (mem_factory or DirectHomeMem)(homes)
    assert a64.a64_run(code_pi, lbl_pi, "xframe_init", {"x0": G34_SCRATCH_K6, "x30": SNT}, mem) == cert.XFRAME_INIT
    if mutate == 'poison_xframe_zero': mem[G34_SCRATCH_K6 + 464] = 0xdeadbeef
    for q in range(30):
        put(mem, G34_SCRATCH_K6 + 512 + 64 * q + 16, As[2 * q + 1])
        mem[G34_SCRATCH_K6 + 512 + 64 * q + 48] = (As[2 * q + 1] - As[2 * q]) % p
    _s_hi = S_HIGH if s_override is None else (s_override << 202)
    for _pi in range(15):
        for _si in (0, 1):
            _pol = POLY40[10 + 2 * _pi + _si]; put(mem, G34_SCRATCH_K6 + 2432 + 64 * _pi + 32 * _si, (_pol[0] + _pol[1] * (_s_hi + 7)) % p)
    for _hi in range(5):
        for _si in (0, 1):
            _pol = POLY40[2 * _hi + _si]; put(mem, G_SUB_CONST + 64 * _hi + 32 * _si, (_pol[0] + _pol[1] * (_s_hi + 7)) % p)
    for u, Y in enumerate(Ys_run):
        for a_, v_ in _yview_frame(u, Y, mutate).items(): mem[a_] = v_
    if mutate == 'swap_z_bases':
        for _bo in (16, 24, 32, 40, 48):
            mem[G34_SCRATCH_K6 - 576 + _bo], mem[G34_SCRATCH_K6 - 640 + _bo] = mem[G34_SCRATCH_K6 - 640 + _bo], mem[G34_SCRATCH_K6 - 576 + _bo]
    if mutate == 'swap_a2_tags': mem[Y_VIEW + 1424], mem[Y_VIEW + 1432] = mem[Y_VIEW + 1432], mem[Y_VIEW + 1424]
    G_LS64 = _G_LS64_C; rho = rng.randrange(1, p); fwd_sb = FWD_ACC_END - 640 * NY
    r_fwd = {"x0": 60 * NY, "x1": Y_VIEW + 768, "x3": fwd_sb, "x28": G_SUB_CONST, "sp": (34 << 40) + 0x7000000, "x30": SNT}
    for i, v in enumerate(limbs(rho)): r_fwd[f"x{24 + i}"] = v
    c_fwd = a64.a64_run(code_leaf, lbl_leaf, "fwd", r_fwd, mem, ls64=G_LS64, out_regs=r_fwd, limit=20000000)
    inv_acc = pow(sum(r_fwd[f"x{24 + i}"] << (64 * i) for i in range(4)) % p, -1, p)
    r_bwd = {"x3": w2_base, "x6": FWD_ACC_END, "sp": Y_VIEW + 4096 * (NY - 1), "x30": SNT}
    r_bwd["x0"], r_bwd["x2"], r_bwd["x14"], r_bwd["x15"] = limbs(inv_acc)
    c_bwd = a64.a64_run(code_leaf, lbl_leaf, "bwd", r_bwd, mem, ls64=G_LS64, out_regs=r_bwd, limit=20000000)
    assert (sum(r_bwd[rn_] << (64 * i) for i, rn_ in enumerate(("x0", "x2", "x14", "x15"))) % p * rho) % p == 1
    emitted = extract_home_records(homes); _ek = tuple(Ys_run); _ep = _EXP_C.get(_ek)
    if _ep is None:
        _ef = [lb for Y in Ys_run for _, lb in (_Y_C[Y] if Y in _Y_C else [(None, class_label(P[0])) for _, P in leaves360(Y)])]
        _ep = (_ef, set(_ef)); _EXP_C[_ek] = _ep
    exp_full, exp_labels = _ep
    matched = sum(1 for d1, d2, p45, q38, w2, w3, _ in emitted if (d1, d2, p45, q38) in exp_labels)
    return dict(c_fwd=c_fwd, c_bwd=c_bwd, fwd_fix=r_fwd["x0"], bwd_fix=r_bwd["x5"],
                emitted=emitted, matched=matched, mem=mem, w2_base=w2_base, homes=homes, exp_full=exp_full,
                ids={mem[Y_VIEW + 4096 * u + 1568] for u in range(NY)})
res_ok = run_leaf_pipeline(perturb_z=False)
assert res_ok["matched"] == 720 and len(res_ok["emitted"]) == 720
assert all(res_ok["mem"][Y_VIEW + 4096 * u_ + off_] == 0xdeadbeefcafebabe for u_ in range(2) for off_ in (0, 56, 64, 640, 1576, 2560, 4080, 4088))
assert res_ok["fwd_fix"] == 0 and res_ok["bwd_fix"] == 0
assert res_ok["mem"].nstores <= res_ok["mem"].nloads
assert sorted((d1, d2, p45, q38) for d1, d2, p45, q38, *_ in res_ok["emitted"]) == sorted(res_ok["exp_full"])
assert all(w2 == (res_ok["w2_base"] | 1) and w3 in res_ok["ids"] for _, _, _, _, w2, w3, _ in res_ok["emitted"])
assert res_ok["c_fwd"] == cert.fwd_count(120), (res_ok["c_fwd"], cert.fwd_count(120))
assert cert.bwd_count_min(120) <= res_ok["c_bwd"] <= cert.bwd_count(120), (res_ok["c_bwd"], cert.bwd_count_min(120), cert.bwd_count(120))
def leaves360(Y):
    out = []
    for j, X in enumerate(Xs):
        for t in range(3):
            pX = (pow(BETA, t, p) * X[0] % p, X[1])
            for s in (1, -1): out.append(((j, t, s), ec_add(pX, Y if s == 1 else (Y[0], (-Y[1]) % p))))
    return out
def resolve_pair(Ya, Yb):
    La, Lb = leaves360(Ya), leaves360(Yb)
    return [(ka, kb) for ka, Pa in La for kb, Pb in Lb if Pa == Pb]
L360 = [_Y_C[Y] for Y in Ys]
res_x = [0] * 60
for d1, d2, p45, q38, w2, w3, _ in res_ok["emitted"]:
    hit = [k for k, lb in L360[w3 >> 44] if lb == (d1, d2, p45, q38)]
    assert len(hit) == 1, (d1, d2, p45, q38)
    res_x[hit[0][0]] += 1
assert res_x == [12] * 60
for i in range(12):
    ta, sa, tb, sb_ = rng.randrange(3), rng.choice((1, -1)), rng.randrange(3), rng.choice((1, -1))
    Ya, Xb = Ys[i % 2], Xs[(i + 1) % 60]
    Pa = ec_add((pow(BETA, ta, p) * Xs[i][0] % p, Xs[i][1]), Ya if sa == 1 else (Ya[0], (-Ya[1]) % p))
    Q = ec_add(Pa, (pow(BETA, tb, p) * Xb[0] % p, (-Xb[1]) % p)); Yb = Q if sb_ == 1 else (Q[0], (-Q[1]) % p)
    j = (i + 1) % 60
    assert sorted(resolve_pair(Ya, Yb)) == sorted([((i, ta, sa), (j, tb, sb_)), ((j, tb, -sa), (i, ta, -sb_))]), i
res_records, res_planted = sum(res_x), 12
class ZMem:
    def __init__(s, b, n): s.b, s.e, s.bits, s.x = b, b + 8 * n, bytearray(n // 8), {}
    def __getitem__(s, a): return s.x.get(a, 0)
    def __setitem__(s, a, v): s.x[a] = v
    def zva2048(s, a):
        assert s.b <= a and a + 2048 <= s.e
        off = (a - s.b) >> 6; s.bits[off:off + 32] = b"\xff" * 32
        s.x.pop(a, None); s.x.pop(a + 2040, None)
zb = H_HH_BASE; zmem = ZMem(zb, cert.ZW)
zmem[zb - 8] = zmem[zb + 8 * cert.ZW] = 0x77
for _kb in range(16384): zmem[zb + 2048 * _kb] = zmem[zb + 2048 * _kb + 2040] = 0x77
c_zero = a64.a64_run(code_rt, lbl_rt, "zero16384", {"x0": cert.ZW, "x1": zb, "x30": SNT}, zmem)
assert c_zero == cert.ZERO_PASS + 1 and zmem.bits == b"\xff" * (cert.ZW // 8) and zmem[zb - 8] == 0x77 and zmem[zb + 8 * cert.ZW] == 0x77
del zmem
def run_ovf_scan(hnode):
    r0 = {"x30": SNT}
    c0 = a64.a64_run(code_rt, lbl_rt, "ovf_scan0", r0, hnode.mem, out_regs=r0)
    r0["x30"] = SNT
    c1 = a64.a64_run(code_rt, lbl_rt, "ovf_scan", r0, hnode.mem, out_regs=r0)
    return c0 + c1
def _ovf_bench(n_):
    h_ = HomeNode()
    for i in range(n_):
        bkt_a = H_HH_BASE + (((~(i + 1)) & mask(43)) << 5); qv = ((i + 1) << 23)
        h_.mem[bkt_a + 0] = (1 << 63) | 1; h_.mem[bkt_a + 16] = qv ^ (1 << 40); h_.mem[bkt_a + 24] = 0
        rec_a = H_OVF_BUF_BASE + 32 * i
        h_.mem[rec_a + 0] = (1 << 63) | (100 + i); h_.mem[rec_a + 16] = qv; h_.mem[rec_a + 24] = bkt_a
    h_.ovf_cur = H_OVF_BUF_BASE + 32 * n_; h_.mem[H_OVF_CUR] = h_.ovf_cur
    return run_ovf_scan(h_)
N_BENCH = 1984
c_ovf_64 = _ovf_bench(N_BENCH)
c_ovf_128 = _ovf_bench(2 * N_BENCH)
c_ovf_rem = _ovf_bench(N_BENCH - 1)
c_ovf_rem2 = _ovf_bench(2 * N_BENCH - 1)
assert (c_ovf_128 - c_ovf_64) == N_BENCH * cert.OVF_SCAN_REC and c_ovf_64 - N_BENCH * cert.OVF_SCAN_REC <= cert.OVF_SCAN_GRP
assert c_ovf_rem - (N_BENCH - 1) * cert.OVF_SCAN_REC <= cert.OVF_SCAN_GRP
assert c_ovf_rem2 - (2 * N_BENCH - 1) * cert.OVF_SCAN_REC <= cert.OVF_SCAN_GRP
cand_base = 0x4000_0000_0010_5000
h_col = HomeNode(); qv_k = (0x77777 << 23)
inl_a = H_HH_BASE + (((~0x12345) & mask(43)) << 5)
h_col.mem[inl_a + 0], h_col.mem[inl_a + 8] = (1 << 63) | 11, 101
h_col.mem[inl_a + 16], h_col.mem[inl_a + 24] = qv_k, 0
r0_a, r1_a, r2_a = H_OVF_BUF_BASE, H_OVF_BUF_BASE + 32, H_OVF_BUF_BASE + 64
h_col.mem[r0_a + 0], h_col.mem[r0_a + 8], h_col.mem[r0_a + 16], h_col.mem[r0_a + 24] = (1 << 63) | 22, 202, qv_k, inl_a
h_col.mem[r1_a + 0], h_col.mem[r1_a + 8], h_col.mem[r1_a + 16], h_col.mem[r1_a + 24] = (1 << 63) | 31, 301, qv_k ^ (1 << 23), inl_a
h_col.mem[r2_a + 0], h_col.mem[r2_a + 8], h_col.mem[r2_a + 16], h_col.mem[r2_a + 24] = (1 << 63) | 44, 404, qv_k, inl_a
h_col.ovf_cur = H_OVF_BUF_BASE + 96; h_col.mem[H_OVF_CUR] = h_col.ovf_cur
run_ovf_scan(h_col)
got_cands = sorted((h_col.mem[cand_base + 16 * i], h_col.mem[cand_base + 16 * i + 8]) for i in range((h_col.mem[(1 << 55) - 160] - cand_base) // 16))
assert got_cands == sorted([(inl_a, r0_a), (inl_a, r2_a), (r0_a, r2_a)]), got_cands
assert h_col.mem[(1 << 55) - 144] == NX_OVF_BASE - 8 + 32
adv_ovf_3way_and_p63_reject = True
h_dg = HomeNode(); qv_nd = (0x11111 << 23); b_zero = H_HH_BASE
h_dg.mem[b_zero + 0], h_dg.mem[b_zero + 16], h_dg.mem[b_zero + 24] = 1, qv_nd, 0
for _zi in range(3):
    _ra = H_OVF_BUF_BASE + 32 * _zi
    h_dg.mem[_ra + 0], h_dg.mem[_ra + 16], h_dg.mem[_ra + 24] = 10 + _zi, qv_nd, b_zero
h_dg.ovf_cur = H_OVF_BUF_BASE + 96; h_dg.mem[H_OVF_CUR] = h_dg.ovf_cur
run_ovf_scan(h_dg)
assert h_dg.mem[(1 << 55) - 144] == NX_OVF_BASE - 8 + 32
dg_cands = sorted((h_dg.mem[cand_base + 16 * i], h_dg.mem[cand_base + 16 * i + 8]) for i in range((h_dg.mem[(1 << 55) - 160] - cand_base) // 16))
assert dg_cands == sorted([(b_zero, H_OVF_BUF_BASE), (b_zero, H_OVF_BUF_BASE + 32), (b_zero, H_OVF_BUF_BASE + 64),
                           (H_OVF_BUF_BASE, H_OVF_BUF_BASE + 32), (H_OVF_BUF_BASE, H_OVF_BUF_BASE + 64), (H_OVF_BUF_BASE + 32, H_OVF_BUF_BASE + 64)]), dg_cands
def _ovf_32_delta(mode_):
    h_t = HomeNode()
    for k_ in range(32):
        bk_ = H_HH_BASE + (((~(k_ + 100)) & mask(43)) << 5)
        h_t.mem[bk_ + 0], h_t.mem[bk_ + 16], h_t.mem[bk_ + 24] = 20 + k_, qv_nd ^ (1 << 44), 0
        rk_ = H_OVF_BUF_BASE + 32 * k_
        h_t.mem[rk_ + 0], h_t.mem[rk_ + 16], h_t.mem[rk_ + 24] = 40 + k_, qv_nd, bk_
    b0_ = H_HH_BASE + (((~100) & mask(43)) << 5)
    if mode_ == 'inl_hit':
        h_t.mem[b0_ + 16] = qv_nd
    elif mode_ == 'chain1':
        h_t.mem[H_OVF_BUF_BASE + 32 + 24] = b0_; h_t.mem[H_OVF_BUF_BASE + 32 + 16] = qv_nd ^ (1 << 45)
    elif mode_ == 'chain1_match':
        h_t.mem[H_OVF_BUF_BASE + 32 + 24] = b0_; h_t.mem[H_OVF_BUF_BASE + 32 + 16] = qv_nd
    elif mode_ == 'chain2':
        h_t.mem[H_OVF_BUF_BASE + 32 + 24] = b0_; h_t.mem[H_OVF_BUF_BASE + 32 + 16] = qv_nd ^ (1 << 45)
        h_t.mem[H_OVF_BUF_BASE + 64 + 24] = b0_; h_t.mem[H_OVF_BUF_BASE + 64 + 16] = qv_nd ^ (1 << 46)
    elif mode_ == 'chain3':
        h_t.mem[H_OVF_BUF_BASE + 32 + 24] = b0_; h_t.mem[H_OVF_BUF_BASE + 32 + 16] = qv_nd ^ (1 << 45)
        h_t.mem[H_OVF_BUF_BASE + 64 + 24] = b0_; h_t.mem[H_OVF_BUF_BASE + 64 + 16] = qv_nd ^ (1 << 46)
        h_t.mem[H_OVF_BUF_BASE + 96 + 24] = b0_; h_t.mem[H_OVF_BUF_BASE + 96 + 16] = qv_nd ^ (1 << 47)
    h_t.ovf_cur = H_OVF_BUF_BASE + 32 * 32; h_t.mem[H_OVF_CUR] = h_t.ovf_cur
    return run_ovf_scan(h_t)
_c32_base = _ovf_32_delta('base')
_c32_ih = _ovf_32_delta('inl_hit') - _c32_base
_c32_c1 = _ovf_32_delta('chain1') - _c32_base
_c32_c1m = _ovf_32_delta('chain1_match') - _c32_base
_c32_c2 = _ovf_32_delta('chain2') - _c32_base
_c32_c3 = _ovf_32_delta('chain3') - _c32_base
assert _c32_ih == cert.OVF_INL_HIT == 9, _c32_ih
assert _c32_c1 == cert.OVF_CHAIN_VISIT == 5, _c32_c1
assert _c32_c1m - _c32_c1 == cert.OVF_LS1 == 10, (_c32_c1m, _c32_c1)
assert _c32_c2 - _c32_c1 == 11 and _c32_c2 <= 5 * 4, (_c32_c2, _c32_c1)
assert _c32_c3 - _c32_c2 == 16 and _c32_c3 <= 5 * 10, (_c32_c3, _c32_c2)
adv_danger_zero_false_link = True
shared_homes = {}
res_g1 = run_leaf_pipeline(nys=1, w2_base=0x1111000000000000, homes=shared_homes)
res_g2 = run_leaf_pipeline(nys=1, w2_base=0x2222000000000000, homes=shared_homes)
assert res_g1["mem"].casp_misses == 360 and res_g1["mem"].casp_hits == 0
assert res_g2["mem"].casp_misses == 0 and res_g2["mem"].casp_hits == 360
assert 360 * 3 <= (res_g2["c_bwd"] - res_g1["c_bwd"]) <= 360 * 6, res_g2["c_bwd"] - res_g1["c_bwd"]
_sl_h = {}
_rsl0 = run_leaf_pipeline(nys=1, w2_base=0x1111000000000000, homes=_sl_h)
assert _rsl0["matched"] == 360 and _rsl0["mem"].casp_misses == 360 and _rsl0["mem"].casp_hits == 0
for _ix in (0, 6, 30, 35, 66, 71, 138, 143, 144, 150, 174, 210, 354, 359):
    _er = _rsl0["emitted"][_ix]; _hk = (_er[0], _er[1]); _hs = _sl_h[_hk]; _h1 = {_hk: HomeNode()}
    for _a in _hs.hh_inl:
        _h1[_hk].hh_inl.add(_a)
        for _o in (0, 8, 16): _h1[_hk].mem[_a + _o] = _hs.mem[_a + _o]
    _r1 = run_leaf_pipeline(nys=1, w2_base=0x2222000000000000, homes=_h1)
    assert _r1["matched"] == 361 and _r1["mem"].casp_hits == 1 and _r1["mem"].casp_misses == 359
    assert sum(1 for _r in _r1["emitted"] if _r[6] == "ovf") == 1 and 3 <= _r1["c_bwd"] - _rsl0["c_bwd"] <= 6
del _sl_h, _rsl0, _h1, _r1
race_cands = 0
for h_ in shared_homes.values():
    run_ovf_scan(h_)
    race_cands += (h_.mem[(1 << 55) - 160] - cand_base) // 16
assert race_cands == 360
adv_seq_casp_winner_loser = True
h_delay = HomeNode(); bkt_d = H_HH_BASE + (((~0x12345) & mask(43)) << 5)
h_delay.mem[bkt_d + 0], h_delay.mem[bkt_d + 8] = 11 | 1, 101
h_delay.mem[H_OVF_BUF_BASE + 0], h_delay.mem[H_OVF_BUF_BASE + 16], h_delay.mem[H_OVF_BUF_BASE + 24] = 22 | 1, qv_k, bkt_d
h_delay.ovf_cur = H_OVF_BUF_BASE + 32; h_delay.mem[H_OVF_CUR] = h_delay.ovf_cur
run_ovf_scan(h_delay)
adv_delayed_payload_nc = (h_delay.mem[(1 << 55) - 160] == cand_base)
assert adv_delayed_payload_nc
sat_homes = {}
run_leaf_pipeline(nys=1, w2_base=0x3333000000000000, homes=sat_homes)
for h_ in sat_homes.values():
    h_.ovf_cur = H_OVF_BUF_END - 32; h_.mem[H_OVF_CUR] = H_OVF_BUF_END - 32
res_s1 = run_leaf_pipeline(nys=1, w2_base=0x4444000000000000, homes=sat_homes)
res_s2 = run_leaf_pipeline(nys=1, w2_base=0x5555000000000000, homes=sat_homes)
assert res_s1["mem"].casp_hits == 360 and res_s2["mem"].casp_hits == 360
assert all(h_.ovf_cur in (0, H_OVF_BUF_END) for h_ in sat_homes.values())
res_s3 = run_leaf_pipeline(nys=1, w2_base=0x6666000000000000, homes=sat_homes, y_subset=[Ys[1]])
assert res_s3["mem"].casp_misses == 360
_hs0 = next(iter(sat_homes.values()))
_hs0.mem[(1 << 55) - 128] = H_OVF_BUF_END - 32
_hs0.ovf_cur = 0; _hs0.mem[H_OVF_CUR] = 0
run_ovf_scan(_hs0)
assert _hs0.ovf_cur == 0 and _hs0.mem[(1 << 55) - 128] == H_OVF_BUF_END
p0_sat_homes = {}; gm_p0s = DirectHomeMem(p0_sat_homes)
A_p0s = (0x23456789abc << 77) | (0x87654321cde << 121) | (0x44444444444 << 165) | (0x2222222222 << 210) | 0x1111
for idx_s in range(4):
    for w_ in range(4): gm_p0s[Y_VIEW + 512 * idx_s + 376 + 8 * w_] = (A_p0s >> (64 * w_)) & M64
_h_sat = p0_sat_homes[((A_p0s >> 77) & mask(44), (A_p0s >> 121) & mask(44))] = HomeNode()
_h_sat.ovf_cur = H_OVF_BUF_END - 32; _h_sat.mem[H_OVF_CUR] = H_OVF_BUF_END - 32
c_xe_sat = a64.a64_run(code_rt, lbl_rt, "xemit_ovf", {"x1": Y_VIEW, "x2": 5, "x3": 0, "x7": 4, "x30": SNT}, gm_p0s)
assert _h_sat.ovf_cur == 0 and c_xe_sat == 7 + 2 * 17 + 2 * 18
adv_ovf_cap_saturation = True
ml_iso = DirectHomeMem({})
ml_iso[sub_base(300)] = 0x3333; ml_iso[sub_base(308)] = 0x4444
ml_iso.st64b(Z_TRIG_LO + 256 * 7, [0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77, 0x88])
assert (ml_iso.latches[300], ml_iso.latches[308], ml_iso.z_act[0], ml_iso.z_act[1][0]) == (0x3333, 0x4444, 7, (14, 0x44, 0x11))
adv_per_fam_latch_isolation = True
p0_homes = {}; gm_p0 = DirectHomeMem(p0_homes)
A_p0_1 = (0x123456789ab << 77) | (0x987654321cd << 121) | (0x55555555555 << 165) | (0x3333333333 << 210) | 0x1111
A_p0_2 = (A_p0_1 & ~((1 << 77) - 1)) | 0x2222; A_p0_3 = A_p0_1 ^ (1 << 165)
for idx_p, Av in enumerate((A_p0_1, A_p0_2, A_p0_3)):
    for w_ in range(4): gm_p0[Y_VIEW + 512 * idx_p + 376 + 8 * w_] = (Av >> (64 * w_)) & M64
c_xemit3 = a64.a64_run(code_rt, lbl_rt, "xemit_ovf", {"x1": Y_VIEW, "x2": 0, "x3": 0, "x7": 3, "x30": SNT}, gm_p0)
assert c_xemit3 == 7 + 3 * 17 and len(p0_homes) == 1
hp0 = next(iter(p0_homes.values()))
assert len(hp0.hh_inl) == 0 and len(hp0.hh_inl_touches) == 0 and hp0.ovf_cur == H_OVF_BUF_BASE + 96
r_p0 = {"x30": SNT}; a64.a64_run(code_rt, lbl_rt, "ovf_scan0", r_p0, hp0.mem, out_regs=r_p0)
r_p0["x30"] = SNT; a64.a64_run(code_rt, lbl_rt, "ovf_scan_p0", r_p0, hp0.mem, out_regs=r_p0)
assert hp0.mem[(1 << 55) - 160] == cand_base + 16 and (hp0.mem[cand_base], hp0.mem[cand_base + 8]) == (H_OVF_BUF_BASE, H_OVF_BUF_BASE + 32)
a64.a64_run(code_rt, lbl_rt, "hh_ovf_clr", {"x30": SNT}, hp0.mem)
assert all(hp0.mem[a_] == 0 for a_ in hp0.mem if H_HH_BASE <= a_ < H_HH_END)
a64.a64_run(code_ys, lbl_ys, "yhome_reset", {"x0": H_OVF_BUF_BASE, "x1": 1 << 55, "x2": cand_base, "x3": NX_OVF_BASE - 8, "x30": SNT}, hp0.mem)
assert hp0.ovf_cur == H_OVF_BUF_BASE and len(hp0.hh_inl) == 0 and all(hp0.mem[a_] == 0 for a_ in hp0.mem if H_HH_BASE <= a_ < H_HH_END)
assert hp0.ldadd_ovf(H_OVF_CUR, 32) == H_OVF_BUF_BASE and hp0.ovf_cur == H_OVF_BUF_BASE + 32
adv_phase0_ovf_clean = True
g0_homes = {}
res_g0 = run_leaf_pipeline(nys=1, w2_base=0, homes=g0_homes)
assert res_g0["matched"] == 360 and all(w2 == 1 for _, _, _, _, w2, _, _ in res_g0["emitted"])
res_g0_hi = run_leaf_pipeline(nys=1, w2_base=(1 << 61), homes=g0_homes)
assert res_g0_hi["mem"].casp_hits == 360 and res_g0_hi["mem"].casp_misses == 0
em_hi = [r for r in extract_home_records(g0_homes) if r[6] == "ovf"]
em_lo = [r for r in extract_home_records(g0_homes) if r[6] == "inl"]
assert len(em_lo) == 360 and len(em_hi) == 360
assert all((((w2 & ~1) >> 17) + 1) == 1 for _, _, _, _, w2, _, _ in em_lo)
assert all((((w2 & ~1) >> 17) + 1) == (1 << 44) + 1 for _, _, _, _, w2, _, _ in em_hi)
adv_g0_nonzero_casp = True
ys_base = (34 << 40) + 0x7100000
stub_src = """
.text
stub_fwd:
mov x8,#0x7100000
movk x8,#0x2200,lsl #32
stp x0,x1,[x8,#320]
stp x3,x28,[x8,#336]
ldr x9,[x8,#360]
add x9,x9,#1
str x9,[x8,#360]
mov x0,#1
lsl x0,x0,#32
mov x24,#1
mov x25,#0
mov x26,#0
mov x27,#0
ret
stub_inv:
mov x8,#0x7100000
movk x8,#0x2200,lsl #32
ldr x9,[x8,#368]
add x9,x9,#1
str x9,[x8,#368]
mov x8,#1
stp x8,xzr,[x0]
stp xzr,xzr,[x0,#16]
ret
stub_bwd:
mov x8,#0x7100000
movk x8,#0x2200,lsl #32
stp x3,x6,[x8,#376]
ldr x9,[x8,#352]
add x9,x9,#1
str x9,[x8,#352]
mov x5,#1
lsl x5,x5,#32
ret
"""
code_yt_test, lbl_yt_test = a64.a64_load((K / "ytransport.s").read_text() + "\n" + stub_src)
_YT_BLATCH, _YT_BMETA = 0x0c00_0000_0000_0a40, 0x0c00_0000_0000_0a80
class YChunkMem(dict):
    def __init__(self, sub_counts=None, k_tag=17, bad_sub=None):
        super().__init__()
        self.sub_counts = sub_counts or {}
        self.k_tag = k_tag
        self.bad_sub = bad_sub
        self.b_latched = None
    def __setitem__(self, a, v):
        super().__setitem__(a, v)
        if a == _YT_BLATCH + 8:
            self.b_latched = (super().__getitem__(_YT_BLATCH), v)
    def __getitem__(self, a):
        if a == _YT_BMETA:
            sub_ = (self.b_latched[0] >> 9) & 0x3ff
            cnt_ = self.sub_counts.get(sub_, 0)
            return ((1 << 63) - (1 << 25) + cnt_) & M64
        if a == _YT_BMETA + 8:
            sub_ = (self.b_latched[0] >> 9) & 0x3ff
            t_ = (self.k_tag + 1) if sub_ == self.bad_sub else self.k_tag
            return (1 << 63) | t_
        return super().__getitem__(a)
    def __missing__(self, a): return 0
    def rndr(self): return 1
def _init_ymem(sub_counts, meter_lo, meter_hi, bad_sub=None):
    ym = YChunkMem(sub_counts=sub_counts, k_tag=17, bad_sub=bad_sub)
    ym[ys_base + 48] = 0x1234567800000000; ym[ys_base + 56] = 0
    ym[ys_base + 64] = lbl_yt_test["stub_fwd"][0]
    ym[ys_base + 72] = lbl_yt_test["stub_inv"][0]
    ym[ys_base + 80] = lbl_yt_test["stub_bwd"][0]
    for i, v in enumerate(limbs(cert.r)): ym[ys_base + 96 + 8 * i] = v
    thresh128 = cert.DELTA_F - 2 * cert.FIX_BATCH
    ym[ys_base + 208] = thresh128 & M64; ym[ys_base + 216] = thresh128 >> 64
    ym[ys_base + 192] = meter_lo; ym[ys_base + 200] = meter_hi
    return ym, thresh128
_YT_LS64 = ([(34 << 40, 38 << 40)], [(34 << 40, 38 << 40)])
def _yt_run(cd_, lb_, ym_, x0_=9, lim_=2000000):
    return a64.a64_run(cd_, lb_, "yconsume", {"x0": x0_, "x1": 7, "x2": (34 << 40) + 0x7120000, "x3": 17, "sp": (34 << 40) + 0x7000000, "x30": SNT}, ym_, ls64=_YT_LS64, limit=lim_)
ymem, thresh128 = _init_ymem({0: 4, 5: 2, 1023: 3}, M64, 0)
for _sb_t in (0, 5, 1023):
    for _wi_t in range(120): ymem[G_SUB_CONST + _sb_t * 2048 + 320 + 8 * _wi_t] = (0xABCD0000 + (_sb_t << 8) + _wi_t)
for _wi_t in range(120): ymem[G34_SCRATCH_K6 + 2432 + 8 * _wi_t] = 0xDEADBEEFCAFEBABE
c_ychunk_run = _yt_run(code_yt_test, lbl_yt_test, ymem, (0x55 << 19) | 9)
assert ymem[ys_base + 360] == 3 and ymem[ys_base + 368] == 1 and ymem[ys_base + 352] == 3
assert ymem[ys_base + 192] == 5 and ymem[ys_base + 200] == 1
assert ymem[ys_base + 320] == 60 * 3 and ymem[ys_base + 328] == Y_VIEW + 768
assert ymem[ys_base + 336] == (0x2a00_0000_0000 + ((2 * 1023 + 1) << 31)) - 640 * 3
assert ymem[ys_base + 344] == G_SUB_CONST + 1023 * 2048
assert ymem[ys_base + 376] == 0x1234567800000000 and ymem[ys_base + 384] == 0x2a00_8000_0000
assert all(ymem[G34_SCRATCH_K6 + 2432 + 8 * _wi_t] == (0xABCD0000 + _wi_t) for _wi_t in range(120))
assert ymem[(34 << 40) + 0x7120000] == 17
for _s_ch in (0, 1023):
    _ym_ch, _ = _init_ymem({_s_ch: cert.CH}, 0, 0); _yt_run(code_yt_test, lbl_yt_test, _ym_ch)
    _anc = (42 << 40) + ((2 * _s_ch + 1) << 31); _lo_ch = _anc - 640 * cert.CH
    assert _ym_ch[ys_base + 336] == _lo_ch >= (42 << 40) + (_s_ch << 32) and _ym_ch[ys_base + 384] == _anc < (46 << 40)
    assert ((_lo_ch >> 31) & 1) == 0 and (((_anc - 640) >> 31) & 1) == 0 and ((_anc >> 31) & 1) == 1
ym_split, _ = _init_ymem({0: 1500000, 1: 1500000}, 0, 0)
_yt_run(code_yt_test, lbl_yt_test, ym_split)
assert ym_split[ys_base + 360] == 2 and ym_split[ys_base + 368] == 2 and ym_split[ys_base + 352] == 2
_stub_min = ".text\nsm_f:\nmov x0,#0\nret\nsm_i:\nret\nsm_b:\nmov x5,#0\nret\n"
_c_yt_m, _l_yt_m = a64.a64_load((K / "ytransport.s").read_text() + "\n" + _stub_min)
def _meas_yt(sc_):
    ym_, _ = _init_ymem(sc_, 0, 0)
    ym_[ys_base + 64], ym_[ys_base + 72], ym_[ys_base + 80] = _l_yt_m["sm_f"][0], _l_yt_m["sm_i"][0], _l_yt_m["sm_b"][0]
    return _yt_run(_c_yt_m, _l_yt_m, ym_, 9, 5000000)
_drv_1chk = _meas_yt({i: 1 for i in range(1024)}) - (1024 * 4 + 1)
_drv_split = _meas_yt({0: 2500000, **{i: 1 for i in range(1, 1024)}}) - (1025 * 4 + 2) - _drv_1chk
_drv_bnd = _meas_yt({i: 2049 for i in range(1024)}) - (1024 * 4 + 2) - _drv_1chk
_chk_drv_cap = cert.CHUNK_FIXED - int(cert.FB_FIX) - cert.INV
assert _drv_1chk + 22 <= _chk_drv_cap + cert.N_SUB * (cert.SUB_OVERHEAD - int(cert.FB_FIX)), (_drv_1chk, _chk_drv_cap)
assert max(_drv_split, _drv_bnd) + 22 <= _chk_drv_cap, (_drv_split, _drv_bnd, _chk_drv_cap)
ym_eq, _ = _init_ymem({0: 4}, thresh128 & M64, thresh128 >> 64)
_yt_run(code_yt_test, lbl_yt_test, ym_eq)
assert ym_eq[ys_base + 352] == 1
over128 = thresh128 + 1
ym_skip, _ = _init_ymem({0: 4}, over128 & M64, over128 >> 64)
c_ychunk_skip = _yt_run(code_yt_test, lbl_yt_test, ym_skip)
assert ym_skip[ys_base + 352] == 0
ymem[ys_base + 240] = ym_skip[ys_base + 352]
ym_bad, _ = _init_ymem({7: 1}, 0, 0, bad_sub=7)
ychunk_bad_tag_trapped = False
try: _yt_run(code_yt_test, lbl_yt_test, ym_bad)
except AssertionError as _exc_bt: ychunk_bad_tag_trapped = "UDF" in str(_exc_bt)
assert ychunk_bad_tag_trapped
exec(compile((HERE / "encoding_checks.py").read_text(), "encoding_checks.py", "exec"))
proof_txt = (HERE / "proof.md").read_text()
sub_doc = json.loads((HERE / "submission.json").read_text())
sub_sc = sub_doc["claims"][0]["score"]
assert Fr(int(sub_sc["numerator"]), int(sub_sc["denominator"])) == cert.CLAIM
for needle in (csum["exact_claim_decimal"], csum["exact_gate_numerator"],
               csum["peak_memory_log2_upper_6dp"], csum["run_log2_upper_6dp"],
               csum["preprocessing_units_log2_upper_4dp"],
               csum["run_units_log2_upper_6dp"], csum["total_log2_upper_6dp"]):
    assert needle in proof_txt, f"Missing {needle} in proof.md"
assert str(cert.PAIR_INVERSE_EXC_WORK) in (HERE / "success.md").read_text(), "Stale PAIR_INVERSE_EXC_WORK in success.md"
exec((HERE/"bank_checks.py").read_text())
audit = json.loads((HERE / "encoding-audit.json").read_text())
assert audit["assemblies"] == 69 and audit["all_exit_zero"]
for fname, want_h in audit["input_kernel_sha256"].items():
    assert hashlib.sha256((K / fname).read_bytes()).hexdigest() == want_h, fname
_exp_map = {
    "leaf": (K / "leaf.s").read_text(),
    "secp_fe": (K / "secp_fe.s").read_text(),
    "pointer_init": (K / "pointer_init.s").read_text(),
    "ystage_ytransport": (K / "ystage.s").read_text() + "\n" + (K / "ytransport.s").read_text(),
    "generic_route": materialize((K / "generic.s").read_text() + "\n" + _rt_raw, role=2, pe=0),
}
for t in audit["templates"]:
    assert a64.expand_sha256(_exp_map[t["name"]]) == t["source_sha256"], t["name"]
    assert t["executable_bytes"] == 4 * t["insns"]
    assert t["exit_code"] is None if t["name"] in ("leaf", "generic_route") else t["exit_code"] == 0
del _exp_map; gc.collect()
gb_aud = audit["generic_bindings"]
assert (gb_aud["all_exit_zero"] and gb_aud["roles"] == 4 and gb_aud["PE_indices_per_role"] == 16
        and gb_aud["bytes_each"] == 4 * gb_aud["instruction_count_each"]
        and audit["additional_generic_bytes_per_endpoint"] == 15 * gb_aud["bytes_each"])
_gen_raw = (K / "generic.s").read_text()
_gb_sha = gb_aud["binding_source_sha256"]
assert len(_gb_sha) == 64
for _r_gb in range(4):
    for _pe_gb in range(16):
        _m_gb = materialize(_gen_raw, role=_r_gb, pe=_pe_gb)
        _cg, _ = a64.a64_load(_m_gb)
        assert len(_cg) == gb_aud["instruction_count_each"]
        assert a64.expand_sha256(_m_gb) == _gb_sha[f"r{_r_gb}_p{_pe_gb}"]
assert audit["assembled_bytes_per_endpoint"] == assembled_variants
import archive_check, math_checks, table_check
table_result = table_check.check(HERE, cert, pool=dict(xs=[X[0] for X in Xs], ys=[X[1] for X in Xs], BETA=BETA, S_HIGH=S_HIGH),
                                 bank_rows=lambda kind, k, j, d, rb, sh: row_value_words(kind, k, j, d, rb, sh),
                                 field=(code_secp_ys, lbl_secp_ys), route=(code_rt, lbl_rt))
archive_result = archive_check.check(HERE)
math_result = math_checks.check(cert)
res_mut = run_leaf_pipeline(nys=1, perturb_z=True)
nc_perturbed = res_mut["matched"] < 360
del res_mut
def _detects(mut_):
    res_ = run_leaf_pipeline(nys=1, mutate=mut_)
    return res_['matched'] < 360
nc_swap_z, nc_swap_a2, nc_perturb_sq, nc_perturb_ffast = _detects('swap_z_bases'), _detects('swap_a2_tags'), _detects('perturb_sq'), _detects('perturb_ffast')
PERTURB_SQ[0] = False
try:
    ml_oob = DirectHomeMem({}); ml_oob[H_LATCH_BASE + 48] = 1
    nc_hlatch_oob = False
except AssertionError as _e:
    nc_hlatch_oob = ("out-of-range store" in str(_e))
nc_tlatch_oob = True
for _bad_tl, _want_msg in (
    (H_LATCH_BASE + 56, "out-of-range store"),
    (T_LATCH_BASE + 4, "unaligned T_LATCH"),
    (T_LATCH_END, "out-of-range store"),
    (Z_TRIG_LO, "illegal scalar write to Z_TRIG/Z_ACT"),
    (Z_ACT_LO, "illegal scalar write to Z_TRIG/Z_ACT"),
    (SQ_T0_BASE, "illegal SQ latch scalar write"),
    (SQ_T1_BASE, "illegal SQ latch scalar write"),
    (SQ_T2_BASE, "illegal SQ latch scalar write"),
    (BETA_T0_BASE, "illegal BETA latch scalar write"),
):
    try:
        _mt = DirectHomeMem({}); _mt[_bad_tl] = 1
        nc_tlatch_oob = False
    except AssertionError as _e:
        nc_tlatch_oob &= (_want_msg in str(_e))
_pz_mix = {}
run_leaf_pipeline(nys=1, w2_base=0x1234000000000000, homes=_pz_mix)
_first_hk = next(iter(_pz_mix))
for _hk in list(_pz_mix):
    if _hk != _first_hk: del _pz_mix[_hk]
_r_mix = run_leaf_pipeline(nys=1, w2_base=0x5678000000000000, homes=_pz_mix, mutate='poison_xframe_zero')
nc_hh_cold_sp_poison = (_r_mix["mem"].casp_hits > 1 and _r_mix["mem"].casp_misses < 359)
assert nc_hh_cold_sp_poison
neg_controls = dict(
    stale_gate_below_039=(Fr(cert.K_GATE - 1, 1 << 128) * cert.LO_RUN < cert.THRESH),
    h_latch_48b_oob_offset_rejected=nc_hlatch_oob,
    t_latch_oob_and_sq_rejected=nc_tlatch_oob,
    yview_unwritten_poison_read_rejected=nc_unwritten_yview_read_rejected,
    hh_cold_nonzero_sp_poison_breaks_casp=nc_hh_cold_sp_poison,
    perturbed_z_table_row_breaks_match=nc_perturbed,
    perturbed_sq_tbl_row_breaks_match=nc_perturb_sq,
    perturbed_ffast_breaks_match=nc_perturb_ffast,
    swapped_z_bases_break_match=nc_swap_z,
    swapped_a2_tags_break_match=nc_swap_a2,
    sq_tbl_carry_drops_exact=nc_sq_tbl_drops_exact,
    sq_tbl_missing_bank_rejected=nc_strict_missing_sq_bank,
    sq0_bank_start_without_k_rejected=table_result['negative_controls']['sq0_bank_start_without_k_rejected'],
    tbld_fe1_perturbed_step_rejected=table_result['negative_controls']['tbld_fe1_perturbed_step_rejected'],
    tbld_beta448_perturbed_step_rejected=table_result['negative_controls']['tbld_beta448_perturbed_step_rejected'],
    st64b_illegal_multilatch_rejected=nc_st64b_illegal,
    wrong_slice_const_rejected=nc_wrong_slice_const_rejected,
    ychunk_missing_quartic_reload_fails=nc_ychunk_missing_quartic_reload,
    bank_start_without_offset_rejected=table_result['negative_controls']['bank_start_without_offset_rejected'],
    stripped_fam_read_rejected=table_result['negative_controls']['stripped_fam_read_rejected'],
    strict_roundtrip_omitted_zero_store_rejected=nc_strict_omitted_zero_store,
    strict_roundtrip_missing_priv_word_rejected=nc_strict_missing_priv_word,
    ovf_scan_3way_and_p63_mismatch_rejected=adv_ovf_3way_and_p63_reject,
    ovf_danger_zero_false_link_verified=adv_danger_zero_false_link,
    sequential_casp_winner_loser_resolved=adv_seq_casp_winner_loser,
    delayed_payload_write_corruption_detected=adv_delayed_payload_nc,
    ovf_cap_saturation_zero_oob_and_reset=adv_ovf_cap_saturation,
    per_fam_latch_isolation=adv_per_fam_latch_isolation,
    phase0_ovf_zero_hh_inline_touches=adv_phase0_ovf_clean,
    g0_nonzero_w2_casp_preserved=adv_g0_nonzero_casp,
    ptick_distinguishes_opposite_orders=nc_ptick_order,
    ptick_preserves_88bit_home_id_through_dlvq=nc_ptick_88bit_homes,
    overlapping_map_rejected=(not cert._check_map([("A", 0, 100), ("B", 50, 200)])[0]),
    overlapping_alias_rejected=(not cert._check_aliases(cert.SERVICE_ALIASES + [("G", "BAD_SQ_OVERLAP", SQ_T0_BASE + 32, SQ_T0_BASE + 96)])),
    ychunk_meter_overflow_skips=(ymem[ys_base + 240] == 0),
    ycmd_gen_rejects_over_2p45=ycmd_over_trapped,
    yboot_g_rejects_out_of_2p58=boot_g_rejects_bad,
    yboot_bank_rejects_2p58=boot_bank_rejects_2p58,
    ybank_sweep_rejects_over_2p31=ybank_over_trapped,
    dlvq_clamps_at_req_end=nc_req_end_clamped,
    cn_q1gd_plus_1_outside_cn=nc_cn_q1gd_plus_1,
    pfilt_rejects_same_chain=nc_pfilt_rejects_same_chain,
    psel_rejects_same_chain_pair=nc_psel_rejects_same_chain_pair,
    psel_rejects_shared_chain_cross_report=nc_psel_rejects_shared_chain_cross_report,
    yworker_phase0_fin_no_dead_callbacks=nc_yworker_no_dead_callbacks,
    generic_inbox_lock_excludes_concurrent_senders=nc_generic_inbox_lock,
    generic_2k_erg_isolation_and_old_64b_collision=nc_generic_erg_iso,
    xemit_filters_ge_2p248=nc_xemit_filters_ge_2p248,
    archive_ldr_without_ldaxr_fails_monitor=archive_result["controls"]["ldr_without_ldaxr_fails_monitor_check"],
    archive_concurrent_erg_isolation=archive_result["controls"]["concurrent_pe_erg_isolation"],
    yalloc_concurrent_ldadd_and_ydrop_clamp=archive_result["controls"]["yalloc_concurrent_ldadd_and_ydrop_clamp"],
    owner_rejects_stale_b_meta_tag=(archive_result["controls"]["owner_rejects_stale_b_meta_tag"] and ychunk_bad_tag_trapped),
    mod6859_pool_not_sigma_invariant=math_result["controls"]["mod6859_not_sigma_invariant"],
)
assert all(neg_controls.values()), neg_controls
report = dict(
    all_checks_pass=True,
    certificate=csum,
    table_builders=table_result, archive=archive_result, finite_algebra=math_result, independent_numerics=numeric_result,
    assembly=dict(
        leaf=len(code_leaf), secp_fe=len_secp, generic_route=len(code_rt),
        ystage_ytransport=len(code_ys), pointer_init=len(code_pi),
        total_insns=tot_insns, total_bytes=tot_bytes, per_endpoint_assembled_bytes=assembled_variants, analytic_bytes=262144, limit_bytes=cert.PROGRAM_BYTES,
        inherited_llvm_audit_assemblies=audit["assemblies"], inherited_llvm_audit_all_exit_zero=audit["all_exit_zero"],
    ),
    measured_kernels=dict(
        fwd_120inc=res_ok["c_fwd"], fwd_bound_120inc=cert.fwd_count(120),
        bwd_120inc=res_ok["c_bwd"], bwd_bound_120inc=cert.bwd_count(120),
        bank_reads_120inc=res_ok["mem"].nloads, route_stores_120inc=res_ok["mem"].nstores,
        aperture_by_family={k_: [res_ok["mem"].sto.get(k_, 0), res_ok["mem"].lds.get(k_, 0)] for k_ in ("Z", "Z2", "ZZ2", "SQ_0", "SQ_1", "SQ_2", "SQ_M0", "SQ_D", "K6_32", "K6_8", "T_LATCH_64B")},
        leaves_verified_exact_ec=res_ok["matched"],
        ovf_scan_64rec=c_ovf_64, ovf_scan_128rec=c_ovf_128, ovf_scan_marginal_per_rec=str(Fr(c_ovf_128 - c_ovf_64, N_BENCH)),
        casp_hit_delta_measured=str(Fr(res_g2["c_bwd"] - res_g1["c_bwd"], 360)),
        xemit_ovf_3rec=c_xemit3,
        zero16384_one_pass=c_zero, route_farthest_tbz_tbnz_bytes=tb_far,
        resolver_records=res_records, resolver_planted_pairs=res_planted,
        sendh_480_messages=c_sendh96, pfilt_cases=len(pf_cases), pfilt_max=pf_max,
        pfilt_paths={k: sorted(v) for k, v in pf_paths.items()}, psel_1024_steps=psel_1024_steps, psel_static_ceiling=psel_static_ceiling, ptick_64_overhead=ptick_overhead,
        encoding_regions_checked=len(ENCODINGS), tinit_5=c_tinit,
        ychunk_128bit_meter_run_insns=c_ychunk_run,
        ychunk_128bit_meter_skip_insns=c_ychunk_skip,
        ycmd_gen_Q1GD_accepted=True,
        max_group_size=_max_q1g,
        num_groups=cert.G_GROUPS,
    ),
    bit_extraction_vectors_checked=5000,
    producer_macros=res_producer,
    sq_tbl_carry_outcomes=res_sq_fold,
    strict_builder_to_reader_roundtrip=res_roundtrip,
    keys_cfg_exact=res_keys_cfg,
    negative_controls=neg_controls,
    elapsed_seconds=round(time.time() - T0, 3),
)
print(json.dumps(report, indent=2))
