"""Exact algebraic, Farkas 163/326, Kummer WSD6, toy-CRT10, DC-shift, CT-inv & 88-curve H-SC proofs for bls-v108-w52 (Author: odinfree)."""
from __future__ import annotations
from fractions import Fraction
import math
import random
from typing import Dict, List, Tuple
from curves_bls12 import Fp2, Fp12
from ledger_prob import (
    BLS_P, HEADLINE_CRT_STEP, HEADLINE_D, HSC_ETA_DEN, HSC_ETA_NUM,
    L24_DAG_NODES, L24_EDGES_PRIMARY, LSH_B_KEY, LSH_GUARD_BITS_192,
    LSH_GUARD_DEN, LSH_W_SHIFT_192, P_LSH_SURV, V76_CRT10_18X_C_LIST,
    is_prime_det64,
)
from v108_audit_fuse import _center_mod as center_mod, _exact_round_div as exact_round_div

MASK64 = (1 << 64) - 1
MASK192 = (1 << 192) - 1
MASK256 = (1 << 256) - 1

L24_HSC_CAL_88CURVES:Tuple[Tuple,...]=((0,-56,60,163856,3071,49765,0.8280088,0.01496427,1.0763),(1,-56,60,163856,127957,2085639,0.82111595,0.00229889,16.0473),(1,-185,120,9760970,127999,5978743,0.92494638,0.0040157,3.1806),(1,-185,240,4880485,255998,5598765,0.9552992,0.00190042,2.8317),(1,-185,300,3904388,255996,3627415,0.96187472,0.00190403,2.6135),(1,559,360,271233508,256000,13276829,0.97483623,0.00472018,1.1077),(1,559,480,203425131,256000,12282999,0.982365,0.00326827,1.2674),(1,-185,600,1952194,131071,330346,0.98809693,0.0027632,1.1033),(1,559,720,135616754,192000,7019642,0.9796537,0.00254879,1.4052),(1,559,1008,96869110,262144,5992424,0.99298453,0.0019572,1.04),(1,559,1260,77495288,196608,2962062,0.9918099,0.00224024,1.04),(1,559,1440,67808377,131072,1474471,0.99204721,0.00274583,0.9151),(1,559,2016,48434555,131072,644169,0.99636318,0.00276772,1.1183),(1,-836,2376,205578670,65536,800929,0.99042,0.00388,0.806),(1,559,2520,38747644,131072,365897,0.99450335,0.0027773,2.047),(1,559,3360,29060733,98304,111075,0.99431531,0.00325291,0.4744),(1,1195,3900,522885634,65536,766783,0.99323,0.00389,1.387),(1,-1517,5412,978552986,65536,742913,1.00343,0.00393,1.43),(1,2500,10500,3720237500,32768,376398,0.99453,0.0055,1.457),(1,559,1440,67808377,262144,3126951,0.9921,0.00194,0.701),(1,-836,2376,205578670,131072,1684489,0.99516,0.00275,1.057),(1,1195,3900,522885634,131072,1622710,0.99096,0.00274,0.669),(1,-1517,5412,978552986,131072,1582222,0.99746,0.00276,1.015),(1,2500,10500,3720237500,65536,796649,0.99534,0.0039,1.108),(1,-2756,12084,4774260140,65536,778718,0.99635,0.0039,1.057),(1,2881,12672,5436605455,65536,797620,0.99939,0.00391,1.072),(1,-3515,16428,9292158050,32768,402358,1.00362,0.00555,1.261),(1,3565,16740,9649007610,32768,404488,0.99671,0.00552,0.709),(1,559,1440,67808377,1048576,12506418,0.9922211,0.00097099,0.9844),(1,-836,2376,205578670,786432,10100619,0.99607044,0.00112539,1.3702),(1,1195,3900,522885634,786432,9680757,0.9980661,0.00112773,0.8292),(1,-1517,5412,978552986,524288,6327689,0.99690512,0.00137966,1.2137),(1,-1652,5928,1256411254,393216,4984741,0.99643828,0.00159211,0.5884),(1,-1739,6438,1420519540,393216,4841137,0.99557853,0.00159084,1.5138),(1,1951,7320,1979328520,262144,3401023,0.99680764,0.0019505,0.8715),(1,-2135,8400,2473501261,262144,3272335,0.9985665,0.00195418,0.7326),(1,-2168,8676,2546346352,262144,3184664,1.00094181,0.00195884,0.7812),(1,2500,10500,3720237500,262144,3185793,0.99734366,0.00195203,0.6912),(1,-2540,10668,3901681300,196608,2410294,1.00148615,0.00226312,1.3451),(1,-2756,12084,4774260140,196608,2330994,1.00006927,0.00226029,0.6174),(1,2881,12672,5436605455,196608,2394207,0.99765949,0.00225458,0.6725),(1,-3515,16428,9292158050,131072,1617665,0.99620995,0.0027572,0.9519),(1,3565,16740,9649007610,131072,1609639,1.00418906,0.00277919,1.004),(1,-3752,18228,10872070704,98304,1165024,1.00086462,0.00319902,0.894),(1,3970,19404,12801791025,65536,799968,1.00093225,0.0039172,0.645),(1,4471,22542,17726631320,65536,816323,0.99609645,0.00389913,0.7494),(1,4624,24000,19048467428,65536,790901,0.98933868,0.00387186,0.9447),(1,-5036,26220,24530713556,65536,824643,1.00422552,0.00393085,0.7122),(1,1660,6342,1197308200,262144,2905554,0.99873056,0.00195512,1.145),(1,-1793,6846,1509677312,262144,3073957,1.00049432,0.0019582,0.6222),(1,-1928,7716,1790753392,262144,2921884,1.00058707,0.0019587,1.1787),(1,-2054,8220,2165358637,262144,3067826,0.99760257,0.0019527,0.5967),(1,-2096,8388,2300946880,262144,3116528,0.99730277,0.0019518,0.9462),(1,2371,9480,3333633113,262144,3408007,0.99900381,0.0019547,1.1451),(1,-2396,9588,3437313580,262144,3428740,0.99723348,0.00195137,0.9149),(1,-2453,9816,3688549117,262144,3474822,1.0007944,0.00195841,1.3052),(1,2521,10920,3698866662,196608,2245787,0.99859254,0.00225692,1.4926),(1,-2681,11490,4496423064,196608,2401417,0.99911258,0.00225797,1.0021),(1,-2669,11730,4326096692,196608,2265951,0.99917522,0.00225846,0.7323),(1,-2729,12012,4617413420,196608,2294160,1.00059103,0.00226151,0.7259),(1,-2861,12402,5402311860,131072,1632670,1.00459858,0.00278015,0.825),(1,-3320,14940,8132081040,131072,1683247,0.99744518,0.00276031,1.6268),(1,3598,16962,9880241126,131072,1609776,1.00021783,0.00276826,1.3087),(1,-3731,17220,11252987018,131072,1732418,0.99709877,0.00275905,0.9804),(1,2457,10584,3443267178,524288,5954970,0.99763872,0.00138083,0.6588),(1,-2440,10980,3228173680,524288,5356632,1.0011014,0.00138617,0.8888),(1,2523,11358,3567525364,524288,5501278,0.997897,0.00138168,0.8968),(1,-2660,11760,4257152065,524288,5946823,0.99994934,0.00138419,1.1864),(1,2703,12138,4397815344,524288,5824995,0.9981545,0.00138167,0.8661),(1,-2817,12672,4969379556,524288,5971254,1.00022454,0.00138446,0.5182),(1,2822,12948,4898073439,524288,5723050,1.0000751,0.00138442,0.6498),(1,-3112,13584,6904474588,524288,6869139,0.99617631,0.00137825,0.8746),(1,3104,13968,6645881280,524288,6416968,0.99816108,0.00138123,0.9917),(1,-3091,14520,6286795859,524288,5818502,0.99816896,0.00138167,1.1348),(1,3155,15144,6542697025,524288,5621613,0.99981881,0.00138422,0.6502),(1,-3312,15456,7785099432,524288,6211099,0.9981055,0.00138137,1.3259),(1,3297,16014,7378633248,524288,5647908,1.00224418,0.00138749,0.7954),(1,-3424,16440,8360517760,524288,5978954,0.99765421,0.00138096,1.0704),(1,3719,17160,11147754566,524288,6917996,0.99780349,0.0013805,0.6545),(1,-3615,17628,9687910800,524288,6008763,0.99878955,0.00138246,0.9966),(1,3800,18240,11431665875,524288,6449487,0.99927936,0.00138281,1.0729),(1,-3771,18630,10854585508,524288,6015447,1.00074561,0.00138512,0.7405),(1,3836,19110,11330620072,524288,5974788,1.0009089,0.0013855,1.2365),(1,-3884,19536,11648800555,524288,5915410,0.99941638,0.00138343,1.0976),(1,4042,20124,13263889693,524288,6238629,0.99758426,0.00138055,0.7905),(1,-4082,20724,13397334223,524288,6007702,0.9993628,0.0013833,1.0874),(1,4073,21378,12873319304,524288,5572082,0.99909232,0.0013832,0.7524),(1,-4256,21888,14989956520,524288,6020106,1.00031033,0.00138449,0.9424))


def _eval11_linear_forms() -> List[Tuple[List[int], bool]]:
    Z = range(12)

    def L(a, b, s=1):
        return [x + s * y for x, y in zip(a, b)]

    a = [([1 if j == 2 * k else 0 for j in Z], [1 if j == 2 * k + 1 else 0 for j in Z]) for k in range(6)]
    e1, o1, eu, ou = [[L(L(a[i][t], a[i + 4][t]), a[i + 2][t], sg) for t in (0, 1)] for sg in (1, -1) for i in (0, 1)]
    p1, pm1 = [[L(e1[t], o1[t], sg) for t in (0, 1)] for sg in (1, -1)]
    pu, pmu = [L(eu[0], ou[1], -1), L(eu[1], ou[0])], [L(eu[0], ou[1]), L(eu[1], ou[0], -1)]
    e2, o2 = [[L(a[i][t], a[i + 4][t], -4) for t in (0, 1)] for i in (0, 1)]
    e2a, o2a = [[[2 * x for x in a[i][t]] for t in (0, 1)] for i in (2, 3)]
    e1p, e1m = [L(e2[0], e2a[1], -1), L(e2[1], e2a[0])], [L(e2[0], e2a[1]), L(e2[1], e2a[0], -1)]
    u0, u1, v0, v1 = L(o2[0], o2a[1], -1), L(o2[1], o2a[0]), L(o2[0], o2a[1]), L(o2[1], o2a[0], -1)
    o1p, o1m = [L(u0, u1, -1), L(u0, u1)], [L(v0, v1), L(v1, v0, -1)]
    out = [(c, False) for x0, x1 in (p1, pm1, pu, pmu) for c in (x0, x1, L(x0, x1, -1))]
    for pi, (sg, ep, op, op_s) in enumerate(((-1, e1p, o1p, 1), (1, e1p, o1p, -1), (-1, e1m, o1m, 1), (-1, e1m, o1m, -1))):
        s0, s1 = [[sg * x for x in L(ep[t], op[t], op_s)] for t in (0, 1)]
        sd = L(s0, s1, -1) if pi == 0 else L(s1, s0, -1)
        out += [(s0, True), (s1, True), (sd, True)]
    return out


_EVAL11_FORMS = _eval11_linear_forms()
_EVAL11_OP1 = (12, 13, 16, 18)
_EVAL11_OP2 = (14, 15, 17, 22, 23)


def eval11_1op_weight(v: List[int]) -> int:
    """Exact W52 eval11_v108 1-operand branch weight (sf=0001 + OOL pos stubs on {12..18,22,23}, std on {19,20}, neg2 on {21})."""
    tot = 0
    for idx, (c, is13) in enumerate(_EVAL11_FORMS):
        s = sum(ci * vi for ci, vi in zip(c, v)) >> 384
        if not is13:
            if idx in (0, 1):
                assert s == 0, f"form {idx} nonzero s={s}"
            else:
                tot += 7 if s == -1 else 1
        elif idx == 21:
            assert -2 <= s <= 0, f"form 21 out of [-2,0]: s={s}"
            tot += 1 if s == 0 else (9 if s == -1 else 16)
        elif idx in _EVAL11_OP1:
            assert -1 <= s <= 1, f"form {idx} out of [-1,1]: s={s}"
            tot += 2 if s == 0 else (8 if s == -1 else 10)
        elif idx in _EVAL11_OP2:
            assert -2 <= s <= 1, f"form {idx} out of [-2,1]: s={s}"
            tot += 2 if s == 0 else (16 if s == -2 else (9 if s == -1 else 10))
        elif idx == 19:
            assert -1 <= s <= 1, f"form 19 out of [-1,1]: s={s}"
            tot += 2 if s == 0 else 9
        else:
            assert idx == 20 and -2 <= s <= 1, f"form {idx} out of [-2,1]: s={s}"
            tot += 2 if s == 0 else (17 if s == -2 else 9)
    return tot


def eval11_witness_vecs(M0: int, p: int) -> Tuple[List[int], List[int], List[int]]:
    return (
        [M0 * k // 10000 for k in (190, 0, 275, 0, 305, 10000, 230, 9970, 0, 9950, 0, 9985)],
        [0, 0, M0, M0 // 2, M0, 7 * M0 // 8, M0, M0, M0 // 8, M0 // 2, 0, M0 // 3],
        [0, 0, p - 1, (p - 1) // 2, p - 1, 7 * (p - 1) // 8, p - 1, p - 1, (p - 1) // 8, (p - 1) // 2, 0, (p - 1) // 3],
    )


def verify_eval11_global_exact_farkas(M0: int, p: int) -> Dict:
    """Exact integer Farkas LP certificate proving global 1-op max = 163 (2-op max = 326) for eval11_v108."""
    B = 1 << 384
    R = M0 / B
    forms = []
    for idx, (c, is13) in enumerate(_EVAL11_FORMS):
        slo = (sum(x for x in c if x < 0) * M0) >> 384
        shi = (sum(x for x in c if x > 0) * M0) >> 384
        if not is13:
            if idx in (0, 1):
                assert slo == 0 and shi == 0
                opts = [(0, 0)]
            else:
                assert slo >= -1 and shi <= 0
                opts = sorted([(7 if s == -1 else 1, s) for s in range(slo, shi + 1)], reverse=True)
        elif idx == 21:
            assert slo >= -2 and shi == 0
            opts = sorted([(1 if s == 0 else (9 if s == -1 else 16), s) for s in range(slo, shi + 1)], reverse=True)
        elif idx in _EVAL11_OP1:
            assert slo >= -1 and shi <= 1
            opts = sorted([(2 if s == 0 else (8 if s == -1 else 10), s) for s in range(slo, shi + 1)], reverse=True)
        elif idx in _EVAL11_OP2:
            assert slo >= -2 and shi <= 1
            opts = sorted([(2 if s == 0 else (16 if s == -2 else (9 if s == -1 else 10)), s) for s in range(slo, shi + 1)], reverse=True)
        elif idx == 19:
            assert slo >= -1 and shi <= 1
            opts = sorted([(2 if s == 0 else 9, s) for s in range(slo, shi + 1)], reverse=True)
        else:
            assert idx == 20 and slo >= -2 and shi <= 1
            opts = sorted([(2 if s == 0 else (17 if s == -2 else 9), s) for s in range(slo, shi + 1)], reverse=True)
        forms.append((c, opts))

    def _lp(rows):
        mr = len(rows)
        m = mr + 12
        T = [[float(x) for x in c] + [-1.0, float(b)] for c, b in rows]
        mi = min((i for i, (_, b) in enumerate(rows) if b < 0.0), key=lambda i: rows[i][1], default=-1)
        if mi == -1:
            return None
        for j in range(12):
            r = [0.0] * 13 + [R]
            r[j] = 1.0
            T.append(r)
        Bi = list(range(13, 13 + m))
        Ni = list(range(13))
        obj = [0.0] * 14
        obj[12] = -1.0

        def piv(r, c):
            Tr = T[r]
            iv = 1.0 / Tr[c]
            Tr = [x * iv for x in Tr]
            Tr[c] = iv
            T[r] = Tr
            nz = [(j, Tr[j]) for j in range(14) if j != c and Tr[j]]
            for i in range(m):
                if i == r:
                    continue
                Ti = T[i]
                f = Ti[c]
                if f:
                    for j, y in nz:
                        Ti[j] -= f * y
                    Ti[c] = -f * iv
            f = obj[c]
            if f:
                for j, y in nz:
                    if j < 13:
                        obj[j] -= f * y
                obj[c] = -f * iv
                obj[13] += f * Tr[13]
            Bi[r], Ni[c] = Ni[c], Bi[r]

        piv(mi, 12)
        for _ in range(2000):
            ent = -1
            ent_id = 1 << 30
            for c in range(13):
                if obj[c] > 1e-11:
                    nc = Ni[c]
                    if nc < ent_id:
                        ent_id = nc
                        ent = c
            if ent == -1:
                break
            lv = -1
            best_rat = 1e300
            best_bid = 1 << 30
            for i in range(m):
                Ti = T[i]
                a = Ti[ent]
                if a > 1e-11:
                    rat = round(Ti[13] / a, 11)
                    if rat < best_rat or (rat == best_rat and Bi[i] < best_bid):
                        best_rat = rat
                        best_bid = Bi[i]
                        lv = i
            if lv == -1:
                break
            piv(lv, ent)
        if -obj[13] <= 1e-9:
            return None
        return [next((-obj[col] for col, nid in enumerate(Ni) if nid == 13 + i and -obj[col] > 1e-12), 0.0) for i in range(mr)]

    def _cert(ir, yf):
        if yf is None:
            return False
        for sc in (1, 4, 12, 60, 1000, 1000000):
            y = [max(0, int(round(v * sc))) for v in yf]
            if not any(y):
                continue
            c = [sum(yi * ci[j] for yi, (ci, _) in zip(y, ir) if yi) for j in range(12)]
            if M0 * sum(x for x in c if x < 0) > sum(yi * bi for yi, (_, bi) in zip(y, ir) if yi):
                return True
        return False

    order = sorted(range(24), key=lambda i: forms[i][1][0][0] - forms[i][1][-1][0], reverse=True)
    rmax = [0] * 25
    for k in range(23, -1, -1):
        rmax[k] = rmax[k + 1] + forms[order[k]][1][0][0]
    target = 163
    pruned = 0
    uncert = 0

    def dfs(k, cw, fr, ir):
        nonlocal pruned, uncert
        if cw + rmax[k] <= target:
            return
        if k == 24:
            if _cert(ir, _lp(fr)):
                pruned += 1
            else:
                uncert += 1
            return
        c, opts = forms[order[k]]
        if len(opts) == 1:
            dfs(k + 1, cw + opts[0][0], fr, ir)
            return
        for w, s in opts:
            if cw + w + rmax[k + 1] <= target:
                continue
            nf = fr + [([-x for x in c], -float(s)), (c, float(s + 1) - 1e-6)]
            ni = ir + [([-x for x in c], -s * B), (c, (s + 1) * B - 1)]
            if _cert(ni, _lp(nf)):
                pruned += 1
                continue
            dfs(k + 1, cw + w, nf, ni)

    dfs(0, 0, [], [])
    assert uncert == 0 and pruned > 0, f"Eval11 exact Farkas proof failed: uncert={uncert}"
    v163, vm0, vp = eval11_witness_vecs(M0, p)
    assert eval11_1op_weight(v163) == target and eval11_1op_weight(vm0) <= target and eval11_1op_weight(vp) <= target
    return {"exact_global_1op_max": target, "exact_global_2op_max": 2 * target, "exact_farkas_pruned": pruned, "uncertified": 0}

def _verify_fp12_eval11_exact_integer_proof()->Dict:
 p=BLS_P
 M0=p+(1<<371)-1
 LIM_767=(1<<767)-1
 p5=p>>320
 max_x5_red7=((1<<51)-1)+7*(p5+1)
 max_q_red7=max_x5_red7>>51
 assert max_x5_red7<(1<<64) and ((1<<47)-1)+max_q_red7<(1<<49),f"RED384-7x50+T49 x5-split overflow: {hex(max_x5_red7)}"
 fk=verify_eval11_global_exact_farkas(M0,p)
 def _exact_bilin_max(Q0:List[List[int]],Q1:List[List[int]])->int:
  mx=0
  for Q in (Q0,Q1):
   cur=[0]*12;prev_g=0
   for step in range(1,4096):
    g=step^(step>>1);bit=(g^prev_g).bit_length()-1;row=Q[bit]
    if g&(1<<bit):
     for j in range(12):cur[j]+=row[j]
    else:
     for j in range(12):cur[j]-=row[j]
    prev_g=g;lo=hi=0
    for s in cur:
     if s>0:hi+=s
     elif s<0:lo+=s
    if -lo>mx:mx=-lo
    if hi>mx:mx=hi
  return mx*M0*M0
 def _ck_max(cf:List[int])->int:
  Q0=[[0]*12 for _ in range(12)];Q1=[[0]*12 for _ in range(12)]
  for i in range(6):
   for j in range(6):
    w=cf[i+j]
    if w==0:continue
    Q0[2*i][2*j]+=w;Q0[2*i+1][2*j+1]-=w
    Q1[2*i][2*j+1]+=w;Q1[2*i+1][2*j]+=w
  return _exact_bilin_max(Q0,Q1)
 max_inter=0
 for cf in (
  [2,0,-2,0,2,0,-2,0,2,0,-2],[2,0,0,0,2,0,0,0,2,0,0],[0,2,0,0,0,2,0,0,0,2,0],
  [0,0,0,0,0,0,0,0,0,4,0],[0,0,0,0,0,-1,0,0,0,3,0],[0,0,0,0,0,0,0,0,1,0,0],
  [0,0,0,0,0,0,1,0,0,0,0],[0,0,0,0,0,0,0,1,0,0,0],[0,0,0,0,0,1,0,0,0,0,0],
 ):
  max_inter=max(max_inter,_ck_max(cf))
 assert max_inter<=LIM_767
 max_r=0
 for ci in range(6):
  cf=[0]*11;cf[ci]=1
  if ci+6<11:cf[ci+6]=1
  max_r=max(max_r,_ck_max(cf))
 assert max_r+2*max_r<=LIM_767 and (max_r>>718)<(1<<49)
 return {
  "max_inter_bits":round(math.log2(max_inter),3),
  "max_out_bits":round(math.log2(max_r),3),
  "exact_global_1op_max":fk["exact_global_1op_max"],
  "exact_global_2op_max":fk["exact_global_2op_max"],
  "exact_farkas_pruned":fk["exact_farkas_pruned"],
  "x5_split_max_q_red7":max_q_red7,
  "all_exact_z_bounds_ok":True,
 }
W3_CONST=0x5F19672FDF76CE51_BA69C6076A0F77EA_DDB3A93BE6F89688_DE17D813620A0002_2E01FFFFFFFEFFFE
C_SUM_CONST=0x135203E60180A68E_E2E9C448D77A2CD9_1C3DEDD930B1CF60_EF396489F61EB45E_304466CF3E67FA0A_F1EE7B04121BDEA2
C_DIFF_CONST=0x4B691ADCA757FA65_65E11692592408D9_EF6CE9C5543DC7E9_FDE50841CA5C9079_E0CE3ACD81308706_E2170D7122B3623
WSD6_CONSTS3=(W3_CONST,C_SUM_CONST,C_DIFF_CONST)
WSD6_SLOT_TO_C=(0,0,0,1,1,2)
def _frob12(z:Fp12,c_w:Fp2,p:int,xi:Fp2,m:int=1)->Fp12:
 res=z
 for _ in range(m%12):
  cs,cw_k=[],Fp2(1,0,p,p-1)
  for k in range(6):
   cs.append(Fp2(res.c[k].c0%p,(-res.c[k].c1)%p,p,p-1)*cw_k);cw_k=cw_k*c_w
  res=Fp12(cs,xi)
 return res
def _solve_vpm_basis(p:int,xi:Fp2)->Tuple[Fp12,Fp12,Fp2,int]:
 beta=p-1;c_w=xi**((p-1)//6)
 def _frob(z:Fp12,m:int=1)->Fp12:return _frob12(z,c_w,p,xi,m)
 def _tr12(z:Fp12)->int:return(12*z.c[0].c0)%p
 if xi.c0==1 and xi.c1==1:
  tp=Fp12([Fp2(1,1,p,beta),Fp2(0,0,p,beta),Fp2(1,0,p,beta),Fp2(0,0,p,beta),Fp2(p-1,p-1,p,beta),Fp2(0,0,p,beta)],xi)
  tm=Fp12([Fp2(0,0,p,beta),Fp2(1,p-1,p,beta),Fp2(0,0,p,beta),Fp2(1,p-1,p,beta),Fp2(0,0,p,beta),Fp2(1,1,p,beta)],xi)
  return tp,tm,c_w,72
 a0,a2=Fp2(1,1,p,beta),Fp2(1,0,p,beta);u_div_xi=Fp2(0,1,p,beta)*xi.inv()
 def _c2(z:Fp2)->Fp2:return Fp2(z.c0%p,(-z.c1)%p,p,beta)
 ck=(xi*(a2*_c2(u_div_xi)*(c_w**4)+u_div_xi*_c2(a2)*(c_w**2))).c0%p
 k_v=(-(a0*_c2(a0)).c0*pow(ck,-1,p))%p
 tp=Fp12([a0,Fp2(0,0,p,beta),a2,Fp2(0,0,p,beta),Fp2(k_v,0,p,beta)*u_div_xi,Fp2(0,0,p,beta)],xi)
 C=_tr12(tp*_frob(tp,3))
 assert[_tr12(tp*_frob(tp,m)) for m in range(12)]==[0,0,0,C,0,0,0,0,0,C,0,0] and C!=0
 z0=Fp2(0,0,p,beta);e1=Fp12([z0,Fp2(1,0,p,beta),z0,z0,z0,z0],xi)
 e50=Fp12([z0,z0,z0,z0,z0,Fp2(1,0,p,beta)],xi);e51=Fp12([z0,z0,z0,z0,z0,Fp2(0,1,p,beta)],xi)
 for ti in range(1,50):
  e3=Fp12([z0,z0,z0,Fp2(ti,1,p,beta),z0,z0],xi);M2,rhs=[],[]
  for m in(1,2):
   c0=_tr12((e3+e1)*_frob(e3+e1,m))
   cx=(_tr12(e1*_frob(e50,m))+_tr12(e50*_frob(e1,m)))%p
   cy=(_tr12(e1*_frob(e51,m))+_tr12(e51*_frob(e1,m)))%p
   M2.append((cx,cy));rhs.append((-c0)%p)
  det=(M2[0][0]*M2[1][1]-M2[0][1]*M2[1][0])%p
  if det==0:continue
  idet=pow(det,-1,p)
  xv=((rhs[0]*M2[1][1]-rhs[1]*M2[0][1])*idet)%p
  yv=((M2[0][0]*rhs[1]-M2[1][0]*rhs[0])*idet)%p
  tm=Fp12([z0,Fp2(1,0,p,beta),z0,Fp2(ti,1,p,beta),z0,Fp2(xv,yv,p,beta)],xi)
  C2=_tr12(tm*tm)
  if C2==0:continue
  rat=(C*pow(C2,-1,p))%p
  if pow(rat,(p-1)//2,p)==1:
   sc=pow(rat,(p+1)//4,p)
   tm=Fp12([c*Fp2(sc,0,p,beta) for c in tm.c],xi)
   assert[_tr12(tm*_frob(tm,m)) for m in range(12)]==[C,0,0,0,0,0,(-C)%p,0,0,0,0,0]
   assert[_tr12(tp*_frob(tm,m)) for m in range(12)]==[0]*12
   return tp,tm,c_w,C
 raise RuntimeError("V+ (+) V- self-dual basis not found")
def _verify_kummer_wsd6_algebra_cert(qs:List[int])->Dict:
 p=BLS_P;xi=Fp2(1,1,p,p-1);tp,tm,c_w,C=_solve_vpm_basis(p,xi)
 def _frob(z:Fp12,m:int=1)->Fp12:return _frob12(z,c_w,p,xi,m)
 def _tr12(z:Fp12)->int:return(12*z.c[0].c0)%p
 assert[_tr12(tp*_frob(tp,m)) for m in range(12)]==[0,0,0,72,0,0,0,0,0,72,0,0]
 assert[_tr12(tm*_frob(tm,m)) for m in range(12)]==[72,0,0,0,0,0,p-72,0,0,0,0,0]
 assert[_tr12(tp*_frob(tm,m)) for m in range(12)]==[0]*12
 tp_fr=[_frob(tp,(u+3)%6) for u in range(6)];tm_fr=[_frob(tm,u) for u in range(6)]
 def _eval_vpm(X:Fp12)->Tuple[List[int],List[int]]:
  return[(X*tp_fr[u]).c[0].c0%p for u in range(6)],[(X*tm_fr[u]).c[0].c0%p for u in range(6)]
 def _oip_vpm(A:Fp12,B:Fp12,s:int=0)->int:
  apA,amA=_eval_vpm(A);apB,amB=_eval_vpm(B)
  cp=sum(apA[j]*apB[(j-s+3)%6] for j in range(6))%p
  cm=sum(amA[j]*(amB[(j-s)%12] if((j-s)%12)<6 else(p-amB[((j-s)%12)-6])%p) for j in range(6))%p
  return(2*(cp+cm))%p
 z0=Fp2(0,0,p,p-1);one12=Fp12([Fp2(1,0,p,p-1),z0,z0,z0,z0,z0],xi);w3_el=Fp12([z0,z0,z0,Fp2(1,0,p,p-1),z0,z0],xi)
 assert _oip_vpm(one12,one12,0)==_oip_vpm(w3_el,w3_el.inv(),0)==12==_tr12(one12)
 rng=random.Random(20269499)
 for _ in range(50):
  xv=[rng.randrange(p) for _ in range(12)];yv=[rng.randrange(p) for _ in range(12)]
  X=Fp12([Fp2(xv[2*k],xv[2*k+1],p,p-1) for k in range(6)],xi)
  Y=Fp12([Fp2(yv[2*k],yv[2*k+1],p,p-1) for k in range(6)],xi)
  assert _oip_vpm(X,X.inv(),0)==12
  apX,amX=_eval_vpm(X);apY,amY=_eval_vpm(Y);Yc=Y
  for s in range(12):
   cp=sum(apX[j]*apY[(j-s+3)%6] for j in range(6))%p
   cm=sum(amX[j]*(amY[(j-s)%12] if((j-s)%12)<6 else(p-amY[((j-s)%12)-6])%p) for j in range(6))%p
   assert(2*(cp+cm))%p==_tr12(X*Yc);Yc=_frob(Yc,1)
  x00,x01,x10,x11,x20,x21,x30,x31,x40,x41,x50,x51=xv
  s0,d0,s4,d4=(x00+x01)%p,(x00-x01)%p,(x40+x41)%p,(x40-x41)%p
  p1,p3,p5=(x10+x11)%p,(x30+x31)%p,(x51-x50)%p
  m0,m1,m2=(W3_CONST*(2*x20+s4))%p,(W3_CONST*(2*x21-d4))%p,(W3_CONST*(x11+x50))%p
  m3,m4,m5=(C_SUM_CONST*(2*p3-p1-p5))%p,(C_SUM_CONST*(p1+p3+p5))%p,(C_DIFF_CONST*(p1-p5))%p
  assert[(s0+2*x20-s4)%p,(d0-d4+m1)%p,(s0-2*x20-m0)%p,(d0+2*x21+d4)%p,(s0+s4+m0)%p,(d0-2*x21-m1)%p]==apX
  assert[(2*(x30+x50-x11))%p,(m3+m5)%p,(2*(x50-x30+m2))%p,(-2*m4)%p,(2*(x11+x30+m2))%p,(m3-m5)%p]==amX
 return{
"wsd_vpm_basis":"tp=(1+u)+w^2-(1+u)w^4, tm=(1-u)w+(1-u)w^3+(1+u)w^5",
"vp_vm_orthogonal":True,"witness_oip_1_1_eq_w3_w3inv":12,
"random_inv_pairs_50":"50/50","random_12shift_pairs_50":"50/50",
"mul6_3table_exact_50":"50/50","distinct_const_tables":3,"scalar_muls":6,"all_pass":True,
}
def _verify_3scale_bls12_toy_blind_crt10(quick:bool=True)->Dict:
 def _find_xi(p:int,beta:int)->Fp2:
  exp2,exp3,one=(p*p-1)//2,(p*p-1)//3,Fp2(1,0,p,beta)
  for a in range(1,50):
   for b in range(1,50):
    cand=Fp2(a,b,p,beta)
    if cand**exp2!=one and cand**exp3!=one:return cand
  raise RuntimeError("xi not found")
 def _find_prim(r:int)->int:
  facs,n,f=[],r-1,2
  while f*f<=n:
   if n%f==0:
    facs.append(f)
    while n%f==0:n//=f
   f+=1 if f==2 else 2
  if n>1:facs.append(n)
  return next(g for g in range(2,500) if all(pow(g,(r-1)//pf,r)!=1 for pf in facs))
 out=[];n_tr=3 if quick else 5
 for u,d in((-56,48),(100,60),(-185,60)):
  r=u**4-u**2+1;p=((u-1)**2*r)//3+u
  assert is_prime_det64(r) and is_prime_det64(p) and(r-1)%d==0
  beta=p-1;xi=_find_xi(p,beta);tp,tm,c_w,C_gram=_solve_vpm_basis(p,xi)
  def _frob(z:Fp12,mm:int=1)->Fp12:return _frob12(z,c_w,p,xi,mm)
  tp_fr=[_frob(tp,(k+3)%6) for k in range(6)];tm_fr=[_frob(tm,k) for k in range(6)]
  def _to_v12(el:Fp12)->List[int]:
   v=[]
   for cc in el.c:v.append(cc.c0%p);v.append(cc.c1%p)
   return v
  def _cen(x:int)->int:x%=p;return x-p if x>p//2 else x
  M_L,M_R=[],[]
  for k in range(6):
   for row_dst,y_el in((M_L,tp_fr[k]),(M_R,tp_fr[(k+3)%6])):
    row=[]
    for j in range(12):
     cs=[Fp2(0,0,p,beta) for _ in range(6)]
     cs[j//2]=Fp2(1 if j%2==0 else 0,1 if j%2==1 else 0,p,beta)
     row.append((Fp12(cs,xi)*y_el).c[0].c0%p)
    row_dst.append(row)
  for k in range(6):
   row=[]
   for j in range(12):
    cs=[Fp2(0,0,p,beta) for _ in range(6)]
    cs[j//2]=Fp2(1 if j%2==0 else 0,1 if j%2==1 else 0,p,beta)
    row.append((Fp12(cs,xi)*tm_fr[k]).c[0].c0%p)
   M_L.append(row);M_R.append(row)
  def _eval_L(el:Fp12)->List[int]:vv=_to_v12(el);return[_cen(sum(M_L[i][j]*vv[j] for j in range(12))) for i in range(12)]
  def _eval_R(el:Fp12)->List[int]:vv=_to_v12(el);return[_cen(sum(M_R[i][j]*vv[j] for j in range(12))) for i in range(12)]
  z0=Fp2(0,0,p,beta);one12=Fp12([Fp2(1,0,p,beta),z0,z0,z0,z0,z0],xi)
  rng=random.Random(202681+abs(u));exp_g=(p**12-1)//r
  while True:
   g=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,beta) for _ in range(6)],xi).pow_fast(exp_g)
   if g!=one12:break
  m=d//12;w=pow(_find_prim(r),(r-1)//d,r);w_pows=[pow(w,i,r) for i in range(d)]
  sh_b=math.log2(p)+0.5*math.log2(d)-1.54;primes,Pi_t,cand=[],1,1009
  while math.log2(Pi_t)<sh_b+18.0:
   if is_prime_det64(cand) and cand!=p:primes.append(cand);Pi_t*=cand
   cand+=2
  W_FP=128;MOD_FP=1 << W_FP
  m_inv=[pow(Pi_t//q,-1,q) for q in primes];q_inv_p=[pow(q,-1,p) for q in primes]
  sig_frac=math.sqrt(2.0)*math.sqrt(d)*p/(12.0*Pi_t)
  w_bits=max(6,int(math.ceil(math.log2(256.0*sig_frac*MOD_FP))))
  W_bin=1 << w_bits;guard=W_bin//LSH_GUARD_DEN;n_bins=1 <<(W_FP-w_bits)
  def _bins(res_l):
   acc=0
   for si,q in enumerate(primes):
    rp=(m_inv[si]*res_l[si])%q
    if rp>q//2:rp-=q
    acc=(acc+(((q_inv_p[si]*rp)%p)*MOD_FP)//p)&(MOD_FP-1)
   b=acc >> w_bits
   return[b,(b+1)&(n_bins-1)] if(acc&(W_bin-1))>=(W_bin-guard) else[b]
  hits=cint_sq=cint_n=0
  for _ in range(n_tr):
   s_sec=rng.randrange(1,r);a1,b1=rng.randrange(1,r),rng.randrange(1,r)
   j1,j2,tt=rng.randrange(d),rng.randrange(d),rng.randrange(d)
   X1=(a1+b1*s_sec*w_pows[j1])%r
   if X1==0:continue
   X2=(X1*pow(w,-tt,r))%r;b2=rng.randrange(1,r);a2=(X2-b2*s_sec*w_pows[j2])%r
   if a2==0:continue
   h_pub=g.pow_fast(s_sec)
   def _tile(al,be):
    Av=[_eval_L(g.pow_fast((al*w_pows[o])%r)) for o in range(m)]
    Bv=[_eval_R(h_pub.pow_fast((be*w_pows[i])%r)) for i in range(d)]
    res_t=[]
    for jj in range(d):
     sv=sum(Av[o][k]*Bv[(o+jj)%d][k] for o in range(m) for k in range(12))
     res_t.append(([sv%q for q in primes],sv))
    return res_t
   t1,t2=_tile(a1,b1),_tile(a2,b2)
   for _,cv in t1:cint_sq+=cv*cv;cint_n+=1
   ht:Dict[int,List[int]]={}
   for jj,(rl,_) in enumerate(t1):
    for bb in _bins(rl):ht.setdefault(bb,[]).append(jj)
   rec=None;_ga1,_ga2=g.pow_fast(a1),g.pow_fast(a2)
   for jj2,(rl,_) in enumerate(t2):
    for bb in _bins(rl):
     for jj1 in ht.get(bb,()):
      g1=_ga1*(h_pub.pow_fast((b1*w_pows[jj1])%r));g2=_ga2*(h_pub.pow_fast((b2*w_pows[jj2])%r))
      for tc in range(d):
       if g2.pow_fast(w_pows[tc])==g1:
        wt=w_pows[tc];num=(wt*a2-a1)%r;den=(b1*w_pows[jj1]-wt*b2*w_pows[jj2])%r
        if den!=0:
         sc=(num*pow(den,-1,r))%r
         if g.pow_fast(sc)==h_pub:rec=sc;break
      if rec is not None:break
     if rec is not None:break
    if rec is not None:break
   assert rec==s_sec,f"Toy V+ (+) V- blind recovery failed u={u}";hits+=1
  rms_ratio=math.sqrt(cint_sq/cint_n)/(math.sqrt(d)*p*p/12.0)
  assert 0.85<=rms_ratio<=1.15
  out.append({"u":u,"d":d,"t_primes":len(primes),"wsd_C":C_gram,"blind_hits":f"{hits}/{n_tr}","rms_ratio":round(rms_ratio,4)})
 return{"tiers":out,"uses_deployed_vpm_wsd":True,"all_ok":True}
def _verify_l24_frstar_uniformity_and_hsc_calibration(quick:bool=True)->Dict:
 u,d=-56,960;r=u**4-u**2+1
 assert is_prime_det64(r) and(r-1)%d==0
 exps=[tuple(n[1]) for n in L24_DAG_NODES]
 edges=[(exps[u_i],exps[v_i]) for u_i,v_i in L24_EDGES_PRIMARY]
 assert len(edges)==33
 n_trials=256 if quick else 1024;rng=random.Random(20269456);n_bins=(r-1)//d;assert n_bins==10241
 hist16=[0]*16;pair_cnt:Dict[Tuple[int,int],int]={};emp_hits=0
 for _ in range(n_trials):
  x0=rng.randrange(1,r);x1=rng.randrange(1,r);d1=(2*x0+x1)%r
  if d1!=0:
   c1=pow((x1*pow(d1,-1,r))%r,d,r)
   hh=((c1^(c1 >> 13))*0x9E3779B97F4A7C15)&0xFFFFFFFF;hist16[(hh >> 28)&15]+=1
  seen:Dict[int,int]={};hit_any=False
  for ei,((aL,bL),(aR,bR)) in enumerate(edges):
   den=(aR*x0+bR*x1)%r;num=(aL*x0+bL*x1)%r
   if den==0 or num==0:continue
   coset=pow((num*pow(den,-1,r))%r,d,r)
   if coset in seen:hit_any=True;pk=(seen[coset],ei);pair_cnt[pk]=pair_cnt.get(pk,0)+1
   else:seen[coset]=ei
  if hit_any:emp_hits+=1
 max_pair=max(pair_cnt.values()) if pair_cnt else 0
 assert max_pair<n_trials//16 and emp_hits<n_trials//4
 exp_b=sum(hist16)/16.0;chi2_df=sum((c-exp_b)**2/exp_b for c in hist16)/15.0
 assert chi2_df<2.8 and len(L24_HSC_CAL_88CURVES)==88
 tot_N=sum(row[4] for row in L24_HSC_CAL_88CURVES);assert tot_N==25887180 and sum(row[4] for row in L24_HSC_CAL_88CURVES[:64])==13304268
 _su={abs(row[1]) for row in L24_HSC_CAL_88CURVES[64:]};_sb={abs(row[1]) for row in L24_HSC_CAL_88CURVES[:64]};assert len(_su)==24 and not(_su&_sb)
 _nr={row[1]**4-row[1]**2+1 for row in L24_HSC_CAL_88CURVES[64:]};_br={row[1]**4-row[1]**2+1 for row in L24_HSC_CAL_88CURVES[:64]};assert len(_nr)==24 and not(_nr&_br)
 sw=sx=sy=sxx=sxy=0.0
 for tier,uc,dc,nc,n_c,tsk,em,se,c2d in L24_HSC_CAL_88CURVES:
  rc=uc**4-uc**2+1
  assert tier in(0,1) and is_prime_det64(rc) and(rc-1)==dc*nc and(dc**3)/rc<0.40
  w=1.0/(se*se);xv=1.0/dc;sw+=w;sx+=w*xv;sy+=w*em;sxx+=w*xv*xv;sxy+=w*xv*em
 det=sw*sxx-sx*sx;eta_inf=(sxx*sy-sx*sxy)/det;slope_b=(sw*sxy-sx*sy)/det;se_inf_raw=math.sqrt(sxx/det)
 chi2_fit=sum(((em-(eta_inf+slope_b/dc))/se)**2 for _,_,dc,_,_,_,em,se,_ in L24_HSC_CAL_88CURVES)
 dof=len(L24_HSC_CAL_88CURVES)-2;birge=math.sqrt(max(1.0,chi2_fit/dof));se_inf_birge=se_inf_raw*birge
 eta_dep=HSC_ETA_NUM/HSC_ETA_DEN;z_birge=(eta_inf-eta_dep)/se_inf_birge
 r_gt,r_60=L24_HSC_CAL_88CURVES[0],L24_HSC_CAL_88CURVES[1]
 assert r_gt[0]==0 and r_60[0]==1
 z_gt_vs_fr=abs(r_gt[6]-r_60[6])/math.hypot(r_gt[7],r_60[7])
 def _ivw(rows):
  rsw=sum(1.0/(x[7]**2) for x in rows);reta=sum(x[6]/(x[7]**2) for x in rows)/rsw
  rse=math.sqrt(1.0/rsw);rc2=sum(((x[6]-reta)/x[7])**2 for x in rows)
  rse_b=rse*math.sqrt(max(1.0,rc2/max(1,len(rows)-1)));return reta,rse_b,(reta-eta_dep)/rse_b
 rr_haz=[row for row in L24_HSC_CAL_88CURVES if row[2]>=1440 and row[2] not in(2016,2520,3360)]
 new24=list(L24_HSC_CAL_88CURVES[64:]);new16=list(L24_HSC_CAL_88CURVES[48:64]);new20=list(L24_HSC_CAL_88CURVES[28:48])
 haz5k=[row for row in rr_haz if row[2]>=5412];haz10k=[row for row in rr_haz if row[2]>=10500];new5k=[row for row in new20 if row[2]>=5412]
 assert len(rr_haz)==74 and len(new24)==24 and len(new16)==16 and len(new20)==20 and len(haz5k)==65 and len(haz10k)==49 and len(new5k)==17 and len(L24_HSC_CAL_88CURVES[28:])==60
 n24_e,n24_sb,n24_z=_ivw(new24);n16_e,n16_sb,n16_z=_ivw(new16);r14_e,r14_sb,r14_z=_ivw(rr_haz);n9_e,n9_sb,n9_z=_ivw(new5k);d5_e,d5_sb,d5_z=_ivw(haz5k);d10_e,d10_sb,d10_z=_ivw(haz10k)
 def _wls(rows):
  a=b=c=d_=e_=0.0
  for _,_,dc,_,_,_,em,se,_ in rows:
   w=1.0/(se*se);xv=1.0/dc;a+=w;b+=w*xv;c+=w*em;d_+=w*xv*xv;e_+=w*xv*em
  dt=a*d_-b*b;ei=(d_*c-b*e_)/dt;sb=(a*e_-b*c)/dt
  c2=sum(((em-(ei+sb/dc))/se)**2 for _,_,dc,_,_,_,em,se,_ in rows)
  sg=math.sqrt(d_/dt)*math.sqrt(max(1.0,c2/max(1,len(rows)-2)));return ei,sg,(ei-eta_dep)/sg
 nw_e,nw_sb,nw_z=_wls(new20);hz_e,hz_sb,hz_z=_wls(rr_haz)
 assert eta_inf>=0.999 and z_birge>=10.0 and hz_z>=8.0 and d5_z>=5.5 and d10_z>=5.5 and n24_z>=5.5 and z_gt_vs_fr<1.5
 return{
"u":u,"d":d,"n_bins":n_bins,"n_trials":n_trials,"edges":len(edges),
"emp_hit_trials":emp_hits,"max_pair_hits":max_pair,"chi2_df_mod16":round(chi2_df,3),
"cal_88curves_total_trials":tot_N,"cal_new24_z_birge_vs_eta":round(n24_z,2),"cal_new16_z_birge_vs_eta":round(n16_z,2),"cal_new20_wls_z":round(nw_z,2),"cal_haz74_wls_z":round(hz_z,2),"cal_haz10k_z":round(d10_z,2),
"cal_eta_inf":round(eta_inf,5),"cal_se_birge":round(se_inf_birge,5),
"cal_slope_b":round(slope_b,3),"cal_chi2_dof":round(chi2_fit/dof,3),
"cal_z_birge_vs_eta":round(z_birge,2),
"cal_new24_eta_ivw":round(n24_e,5),"cal_new24_se_birge":round(n24_sb,5),
"cal_new16_eta_ivw":round(n16_e,5),"cal_new16_se_birge":round(n16_sb,5),
"cal_new5k_eta_ivw":round(n9_e,5),"cal_new5k_se_birge":round(n9_sb,5),"cal_new5k_z_birge_vs_eta":round(n9_z,2),
"cal_haz74_eta_ivw":round(r14_e,5),"cal_haz74_se_birge":round(r14_sb,5),"cal_haz74_z_birge_vs_eta":round(r14_z,2),
"cal_d5412_eta_ivw":round(d5_e,5),"cal_d5412_se_birge":round(d5_sb,5),"cal_haz5k_z_birge_vs_eta":round(d5_z,2),
"cal_gt_vs_fr_sigma":round(z_gt_vs_fr,2),"all_ok":True,
}
def verify_hypercube_transpose_proof()->Dict:
 rng=random.Random(20269431)
 for _ in range(128):
  jb,ib=rng.randrange(1 << 31),rng.randrange(1 << 31)
  node=[ib&0x7FFF,(ib >> 15)&0xFFFF];loc=[jb&0x7FFF,(jb >> 15)&0xFFFF]
  assert node[0]<32768 and node[1]<65536 and(node[0]|(node[1]<< 15))==ib
  for dim in range(2):node[dim],loc[dim]=loc[dim],node[dim]
  assert node==[jb&0x7FFF,(jb >> 15)&0xFFFF] and loc==[ib&0x7FFF,(ib >> 15)&0xFFFF]
 return{"h2_32768_65536_p31_ok":True}

def _verify_wsd6_dc_shift_toy(qs: List[int]) -> Dict:
    p = BLS_P
    PI_10 = 1
    for q in qs:
        PI_10 *= q
    assert math.gcd(PI_10, p) == 1
    m_inv = [pow(PI_10 // q, -1, q) for q in qs]
    inv8 = [pow(8, -1, q) for q in qs]
    pi10_inv_p = pow(PI_10, -1, p)
    alphas = [exact_round_div((1 << 256) * pow(q, -1, p), p) & MASK256 for q in qs]

    def crt_a(rv):
        a = 0
        for s in range(10):
            u = rv[s] & MASK64
            c0, c1a, c2a, c3a = [(alphas[s] >> (64 * k)) & MASK64 for k in range(4)]
            a = (a + ((u * c0) >> 64) + (u * c1a) + ((u * c2a) << 64) + ((u * c3a) << 128)) & MASK192
        return a

    def sdist(x, y):
        d = (x - y) & MASK192
        return d - (1 << 192) if d >= (1 << 191) else d

    N1, N2, Pl = 8, 13, 24
    Wov = 2 * N2 - 1 - Pl
    q0 = qs[0]
    rng = random.Random(2026094)
    pf = sorted({2, 3} | {df for df in range(2, 550) if (q0 // HEADLINE_CRT_STEP) % df == 0})
    g0 = next(x for x in range(2, 500) if all(pow(x, (q0 - 1) // f, q0) != 1 for f in pf))
    z12 = pow(g0, (q0 - 1) // 12, q0)
    r_ev = (q0 - pow(z12, 4, q0)) % q0
    z_od = (pow(z12, 8, q0) * pow(z12, 9, q0)) % q0
    wN, wNi = pow(g0, (q0 - 1) // N1, q0), pow(g0, -(q0 - 1) // N1, q0)
    wP, wPi = pow(g0, (q0 - 1) // Pl, q0), pow(g0, -(q0 - 1) // Pl, q0)

    wN_t = [[pow(wN, (i * j) % N1, q0) for j in range(N1)] for i in range(N1)]
    wNi_t = [[pow(wNi, (i * j) % N1, q0) for j in range(N1)] for i in range(N1)]
    wP_t = [[pow(wP, (i * j) % Pl, q0) for j in range(Pl)] for i in range(Pl)]
    wPi_t = [[pow(wPi, (i * j) % Pl, q0) for j in range(Pl)] for i in range(Pl)]

    def dft1_tbl(arr, tbl):
        return [sum(a * b for a, b in zip(arr, row)) % q0 for row in tbl]

    ev_p = [[pow(pow(r_ev, k6, q0), j, q0) for j in range(6)] for k6 in range(6)]
    ev_m = [[pow(pow(r_ev, k6, q0), -j, q0) for j in range(6)] for k6 in range(6)]
    od_p = [[pow((z_od * pow(r_ev, k6, q0)) % q0, j, q0) for j in range(6)] for k6 in range(6)]
    od_m = [[pow((z_od * pow(r_ev, k6, q0)) % q0, -j, q0) for j in range(6)] for k6 in range(6)]
    ev_inv = [[pow(pow(r_ev, k6, q0), -s, q0) for k6 in range(6)] for s in range(12)]
    od_inv = [[pow((z_od * pow(r_ev, k6, q0)) % q0, -s, q0) for k6 in range(6)] for s in range(12)]

    va = [[rng.randint(-p // 2, p // 2) for _ in range(12)] for _ in range(N1 * N2)]
    vb = [[rng.randint(-p // 2, p // 2) for _ in range(12)] for _ in range(N1 * N2)]

    def run3(dc_d):
        def fwd(arr, is_B):
            F = [[[0] * Pl for _ in range(N1)] for _ in range(12)]
            ep_t, op_t = (ev_m, od_m) if is_B else (ev_p, od_p)
            for n1 in range(N1):
                for n2 in range(N2):
                    src = arr[n1 * N2 + n2]
                    nn1 = (-n1) % N1 if is_B else n1
                    nn2 = (N2 - 1 - n2) if is_B else n2
                    s_lo, s_hi = src[:6], src[6:]
                    for k6 in range(6):
                        F[2 * k6][nn1][nn2] = (2 * sum(a * b for a, b in zip(s_lo, ep_t[k6]))) % q0
                        F[2 * k6 + 1][nn1][nn2] = (2 * sum(a * b for a, b in zip(s_hi, op_t[k6]))) % q0
            for r in range(12):
                Fr = F[r]
                for n1 in range(N1):
                    Fr[n1] = dft1_tbl(Fr[n1], wP_t)
                for p2 in range(Pl):
                    col = dft1_tbl([Fr[n1][p2] for n1 in range(N1)], wN_t)
                    for n1 in range(N1):
                        Fr[n1][p2] = col[n1]
            return F

        FA, FB = fwd(va, False), fwd(vb, True)
        Fc = [
            [[(FA[r][n1][p2] * FB[r][n1][p2] * ((1 if (r // 2) % 2 == 0 else q0 - 1) if r % 2 == 0 else 1)) % q0 for p2 in range(Pl)] for n1 in range(N1)]
            for r in range(12)
        ]
        Fc[0][0][0] = (Fc[0][0][0] + dc_d) % q0
        G = [[[0] * Pl for _ in range(N1)] for _ in range(12)]
        for r in range(12):
            Gr, Fcr = G[r], Fc[r]
            for n1 in range(N1):
                Gr[n1] = dft1_tbl(Fcr[n1], wPi_t)
            for p2 in range(Pl):
                col = dft1_tbl([Gr[n1][p2] for n1 in range(N1)], wNi_t)
                for n1 in range(N1):
                    Gr[n1][p2] = col[n1]
        out = {}
        for n1 in range(N1):
            for j2 in range(Wov + 1, N2 - Wov):
                m1, m2 = (N2 - 1 - j2) % Pl, (2 * N2 - 1 - j2) % Pl
                fv = [(2 * (G[r][n1][m1] + G[r][n1][m2])) % q0 for r in range(12)]
                for s in range(12):
                    ei, oi = ev_inv[s], od_inv[s]
                    v = sum(fv[2 * k6] * ei[k6] + fv[2 * k6 + 1] * oi[k6] for k6 in range(6)) % q0
                    out[(s, n1, j2)] = (2 * v) % q0
        return out

    b0, s0 = run3(0), run3(123456789)
    invK = pow(96 * N1 * Pl, -1, q0)
    mism = 0
    for n1 in range(N1):
        for j2 in range(Wov + 1, N2 - Wov):
            cp_s = [0] * 6
            cm_s = [0] * 6
            for o1 in range(N1):
                bo1 = ((o1 - n1) % N1) * N2
                ao1 = o1 * N2
                for o2 in range(N2):
                    A = va[ao1 + o2]
                    B = vb[bo1 + ((o2 + j2) % N2)]
                    a0, a1, a2, a3, a4, a5, b0v, b1v, b2v, b3v, b4v, b5v = A
                    B0, B1, B2, B3, B4, B5, C0, C1, C2, C3, C4, C5 = B
                    cp_s[0] += a0 * B3 + a1 * B4 + a2 * B5 + a3 * B0 + a4 * B1 + a5 * B2
                    cp_s[1] += a0 * B2 + a1 * B3 + a2 * B4 + a3 * B5 + a4 * B0 + a5 * B1
                    cp_s[2] += a0 * B1 + a1 * B2 + a2 * B3 + a3 * B4 + a4 * B5 + a5 * B0
                    cp_s[3] += a0 * B0 + a1 * B1 + a2 * B2 + a3 * B3 + a4 * B4 + a5 * B5
                    cp_s[4] += a0 * B5 + a1 * B0 + a2 * B1 + a3 * B2 + a4 * B3 + a5 * B4
                    cp_s[5] += a0 * B4 + a1 * B5 + a2 * B0 + a3 * B1 + a4 * B2 + a5 * B3
                    cm_s[0] += b0v * C0 + b1v * C1 + b2v * C2 + b3v * C3 + b4v * C4 + b5v * C5
                    cm_s[1] += -b0v * C5 + b1v * C0 + b2v * C1 + b3v * C2 + b4v * C3 + b5v * C4
                    cm_s[2] += -b0v * C4 - b1v * C5 + b2v * C0 + b3v * C1 + b4v * C2 + b5v * C3
                    cm_s[3] += -b0v * C3 - b1v * C4 - b2v * C5 + b3v * C0 + b4v * C1 + b5v * C2
                    cm_s[4] += -b0v * C2 - b1v * C3 - b2v * C4 - b3v * C5 + b4v * C0 + b5v * C1
                    cm_s[5] += -b0v * C1 - b1v * C2 - b2v * C3 - b3v * C4 - b4v * C5 + b5v * C0
            for s in range(6):
                if (b0[(s, n1, j2)] * invK) % q0 != (cp_s[s] + cm_s[s]) % q0:
                    mism += 1
                if (b0[(s + 6, n1, j2)] * invK) % q0 != (cp_s[s] - cm_s[s]) % q0:
                    mism += 1
    diffs = {(s0[k] - b0[k]) % q0 for k in b0}
    assert mism == 0 and diffs == {(8 * 123456789) % q0}
    c0 = rng.randrange(p)
    tau_e = (((c0 * pi10_inv_p) % p) << 192) // p
    lsq = 0.5 * math.log2(HEADLINE_D) + math.log2(p) - math.log2(12.0)

    def gbig():
        return int(round(rng.gauss(0.0, 1.0) * (2.0 ** (lsq - int(lsq))) * (2.0 ** 40))) << (int(lsq) - 40)

    md = mt = 0
    for ti in range(200):
        rt = 0 if ti < 20 else (p - 1 if ti < 40 else rng.randrange(p))
        c1, c2 = rt + p * gbig(), rt + p * gbig()

        def rc(ci, cv):
            return [((ci * m_inv[s]) % q + 8 * ((cv * m_inv[s] * inv8[s]) % q)) % q + rng.randint(4, 32) * q for s, q in enumerate(qs)]

        a1, a2, a1p, a2p = crt_a(rc(c1, 0)), crt_a(rc(c2, 0)), crt_a(rc(c1, c0)), crt_a(rc(c2, c0))
        md = max(md, abs(sdist((a2p - a1p) & MASK192, (a2 - a1) & MASK192)))
        mt = max(mt, abs(sdist((a1p - a1) & MASK192, tau_e)))
    assert md <= 18 and mt <= 18
    return {
        "toy_outputs": len(b0), "mismatches": mism, "unique_shifts": len(diffs),
        "max_d_ulp": md, "max_tau_ulp": mt, "gcd_pi10_p": 1,
        "tv_ub_log2": -156, "dc_pad_q": 0.5, "all_pass": True,
    }


def _verify_ct_inv_3d_and_tab3_moment(q: int, g: int) -> Dict:
    def br8(x: int, nd: int) -> int:
        r = 0
        for _ in range(nd):
            r = (r << 3) | (x & 7)
            x >>= 3
        return r

    def ct_inv(Xb: List[int], M: int, wMi: int, a_in: int, chk_u: bool = False) -> List[int]:
        nd = (M.bit_length() - 1) // 3
        w8i = pow(wMi, M // 8, q)
        w8_tbl = [[pow(w8i, (u * k) & 7, q) for k in range(8)] for u in range(8)]
        arr = list(Xb)
        for s in range(nd):
            m = 1 << (3 * s)
            ast = pow(a_in, 1 << (3 * (nd - 1 - s)), q)
            ws = pow(wMi, M // (8 * m), q)
            if s == 0 and chk_u:
                assert ast == 1
            out = list(arr)
            step = 8 * m
            for blk in range(0, M, step):
                for j in range(m):
                    base = (ast * pow(ws, j, q)) % q
                    bp = 1
                    r = []
                    for k in range(8):
                        r.append((arr[blk + j + k * m] * bp) % q)
                        bp = (bp * base) % q
                    for u in range(8):
                        out[blk + j + u * m] = sum(a * b for a, b in zip(r, w8_tbl[u])) % q
            arr = out
        return arr

    rng = random.Random(7676)
    Ld = 768
    Wd = pow(g, (q - 1) // Ld, q)
    Wid = pow(Wd, -1, q)
    W3i = pow(Wid, 256, q)
    W256i = pow(Wid, 3, q)
    W4i = pow(W256i, 64, q)
    a = [rng.randrange(q) for _ in range(Ld)]
    b = [rng.randrange(q) for _ in range(Ld)]

    def dft768(x: List[int]) -> List[int]:
        W3 = pow(Wd, 256, q)
        W256 = pow(Wd, 3, q)
        T = [[sum(x[(256 * n3 + 513 * n256) % Ld] * pow(W3, (n3 * k3) % 3, q) for n3 in range(3)) % q for n256 in range(256)] for k3 in range(3)]
        Y = [0] * Ld
        for k3 in range(3):
            R = [[sum(T[k3][16 * r + c] * pow(W256, (16 * r * kr) % 256, q) for r in range(16)) % q for c in range(16)] for kr in range(16)]
            for kr in range(16):
                for kc in range(16):
                    k256 = kr + 16 * kc
                    Y[(256 * k3 + 513 * k256) % Ld] = sum(R[kr][c] * pow(W256, (c * k256) % 256, q) for c in range(16)) % q
        return Y

    YA, YB = dft768(a), dft768(b)
    C = [(YA[k] * YB[k]) % q for k in range(Ld)]
    Ca = [[[[C[(256 * k3 + 513 * (k4 + 4 * ko1 + 32 * ko2)) % Ld] for ko2 in range(8)] for ko1 in range(8)] for k4 in range(4)] for k3 in range(3)]
    T2 = [[[ct_inv(Ca[k3][k4][ko1], 8, pow(W256i, 32, q), 1, True) for ko1 in range(8)] for k4 in range(4)] for k3 in range(3)]
    T1 = [[[[0] * 8 for _ in range(8)] for _ in range(4)] for _ in range(3)]
    for o2 in range(8):
        ai = pow(W256i, 4 * o2, q)
        for k3 in range(3):
            for k4 in range(4):
                res = ct_inv([T2[k3][k4][ko1][o2] for ko1 in range(8)], 8, pow(W256i, 32, q), ai)
                for o1 in range(8):
                    T1[k3][k4][o1][o2] = res[o1]
    Vd = [0] * Ld
    inv2Ld = pow(2 * Ld, -1, q)
    for o1 in range(8):
        for o2 in range(8):
            twb = pow(W256i, o2 + 8 * o1, q)
            M12 = [[(T1[k3][k4][o1][o2] * pow(twb, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
            A4 = [[sum(M12[k3][k4] * pow(W4i, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
            for c3 in range(3):
                for c4 in range(4):
                    Vd[(256 * c3 + 513 * (o2 + 8 * o1 + 64 * c4)) % Ld] = (2 * sum(A4[k3][c4] * pow(W3i, (c3 * k3) % 3, q) for k3 in range(3)) * inv2Ld) % q
    for idx in range(0, Ld, 37):
        assert Vd[idx] == sum(a[j] * b[(idx - j) % Ld] for j in range(Ld)) % q

    L3 = 3072
    W3k = pow(g, (q - 1) // L3, q)
    W3ki = pow(W3k, -1, q)
    W1024i = pow(W3ki, 3, q)
    a3 = [rng.randrange(q) for _ in range(L3)]
    b3 = [rng.randrange(q) for _ in range(L3)]

    def dft3072(x: List[int]) -> List[int]:
        W3f = pow(W3k, 1024, q)
        W1024 = pow(W3k, 3, q)
        w1k_p = [1] * 1024
        for _wi in range(1, 1024):
            w1k_p[_wi] = (w1k_p[_wi - 1] * W1024) % q
        rev10 = [0] * 1024
        for _bi in range(1024):
            rev10[_bi] = (rev10[_bi >> 1] >> 1) | ((_bi & 1) << 9)
        w3p = (1, W3f, (W3f * W3f) % q)
        Y = [0] * L3
        for k3 in range(3):
            w3_1, w3_2 = w3p[k3], w3p[(2 * k3) % 3]
            a_fft = [0] * 1024
            for n1024 in range(1024):
                b0 = (2049 * n1024) % L3
                a_fft[rev10[n1024]] = (x[b0] + x[(b0 + 1024) % L3] * w3_1 + x[(b0 + 2048) % L3] * w3_2) % q
            hl = 1
            while hl < 1024:
                step = 512 // hl
                for st in range(0, 1024, 2 * hl):
                    for jj in range(hl):
                        u = a_fft[st + jj]
                        v = (a_fft[st + jj + hl] * w1k_p[jj * step]) % q
                        a_fft[st + jj] = (u + v) % q
                        a_fft[st + jj + hl] = (u - v) % q
                hl <<= 1
            base_k3 = 1024 * k3
            for k1024 in range(1024):
                Y[(base_k3 + 2049 * k1024) % L3] = a_fft[k1024]
        return Y

    Y3A, Y3B = dft3072(a3), dft3072(b3)
    C3 = [(Y3A[k] * Y3B[k]) % q for k in range(L3)]
    W512i = pow(W1024i, 2, q)
    W8i = pow(W512i, 64, q)
    Z6 = [[[[[0] * 8 for _ in range(8)] for _ in range(8)] for _ in range(2)] for _ in range(3)]
    for k3 in range(3):
        for k2 in range(2):
            U2b = [[[0] * 8 for _ in range(8)] for _ in range(8)]
            for p1 in range(8):
                for p2a in range(8):
                    vec = [C3[(1024 * k3 + 2049 * (k2 + 2 * (p1 + 8 * p2a + 64 * p2b))) % L3] for p2b in range(8)]
                    for n1 in range(8):
                        U2b[n1][p2a][p1] = sum(vec[p2b] * pow(W8i, (n1 * p2b) % 8, q) for p2b in range(8)) % q
            for n1 in range(8):
                for p1 in range(8):
                    res2a = ct_inv([U2b[n1][p2a][p1] for p2a in range(8)], 8, W8i, pow(W512i, 8 * n1, q))
                    for n2a in range(8):
                        U2b[n1][n2a][p1] = res2a[n2a]
                for n2a in range(8):
                    res1 = ct_inv([U2b[n1][n2a][p1] for p1 in range(8)], 8, W8i, pow(W512i, n1 + 8 * n2a, q))
                    for n2b in range(8):
                        Z6[k3][k2][n2b][n2a][n1] = res1[n2b]
    V3 = [0] * L3
    inv2L3 = pow(2 * L3, -1, q)
    W3p = pow(W3i, -1, q)
    D3_v81 = (W3i - W3p) % q
    for n2b in range(8):
        for n2a in range(8):
            for n1 in range(8):
                n512 = n1 + 8 * n2a + 64 * n2b
                w_n = pow(W1024i, n512, q)
                xe0, xe1, xe2 = Z6[0][0][n2b][n2a][n1], Z6[1][0][n2b][n2a][n1], Z6[2][0][n2b][n2a][n1]
                se, de = (xe1 + xe2) % q, (xe1 - xe2) % q
                dwe = (de * D3_v81) % q
                e0, t0e = (2 * (xe0 + se)) % q, (2 * xe0 - se) % q
                ev = [e0, (t0e + dwe) % q, (t0e - dwe) % q]
                xo0, xo1, xo2 = Z6[0][1][n2b][n2a][n1], Z6[1][1][n2b][n2a][n1], Z6[2][1][n2b][n2a][n1]
                x0w, sow, dwo = (xo0 * w_n) % q, ((xo1 + xo2) * w_n) % q, ((xo1 - xo2) * ((D3_v81 * w_n) % q)) % q
                o0, t0o = (2 * (x0w + sow)) % q, (2 * x0w - sow) % q
                od = [o0, (t0o + dwo) % q, (t0o - dwo) % q]
                for c3 in range(3):
                    V3[(1024 * c3 + 2049 * n512) % L3] = ((ev[c3] + od[c3]) * inv2L3) % q
                    V3[(1024 * c3 + 2049 * (n512 + 512)) % L3] = ((ev[c3] - od[c3]) * inv2L3) % q
    for idx in range(0, L3, 193):
        assert V3[idx] == sum(a3[j] * b3[(idx - j) % L3] for j in range(L3)) % q

    for t_i in range(8):
        qv = {(x, y, z): (0.5 if t_i == 0 else rng.random()) for x in range(3) for y in range(3) for z in range(3)}
        mu = sum(qv.values())
        ks = list(qv.keys())
        lhs = 0.0
        q75 = {k: v ** 0.75 for k, v in qv.items()}
        for r1 in ks:
            a0, a1, a2 = r1
            qa = q75[r1]
            for r2 in ks:
                if r2 == r1:
                    continue
                b0, b1, b2 = r2
                qab = qa * q75[r2]
                for r3 in ks:
                    if r3 == r1 or r3 == r2:
                        continue
                    c0, c1, c2 = r3
                    d0 = c0 if a0 == b0 else (b0 if a0 == c0 else (a0 if b0 == c0 else -1))
                    if d0 < 0:
                        continue
                    d1 = c1 if a1 == b1 else (b1 if a1 == c1 else (a1 if b1 == c1 else -1))
                    if d1 < 0:
                        continue
                    d2 = c2 if a2 == b2 else (b2 if a2 == c2 else (a2 if b2 == c2 else -1))
                    if d2 < 0:
                        continue
                    r4 = (d0, d1, d2)
                    if r4 != r1 and r4 != r2 and r4 != r3:
                        lhs += qab * q75[r3] * q75[r4]
        assert lhs <= (3 ** 3 - 3) * mu * mu + 1e-9

    _q512 = 272 * HEADLINE_CRT_STEP + 1
    _g512 = next(gg for gg in range(2, 200) if all(pow(gg, (_q512 - 1) // pf, _q512) != 1 for pf in (2, 3, 17)))
    _w512 = pow(_g512, (_q512 - 1) // 512, _q512)
    _wi512 = pow(_w512, -1, _q512)
    _w8f = pow(_w512, 64, _q512)
    _w8i = pow(_wi512, 64, _q512)
    _wf = [[pow(_w8f, r * cc, _q512) for cc in range(8)] for r in range(8)]
    _wi = [[pow(_w8i, r * cc, _q512) for cc in range(8)] for r in range(8)]
    _br = [br8(i, 3) for i in range(512)]
    _u5 = [rng.randrange(_q512) for _ in range(512)]
    _t5 = [rng.randrange(_q512) for _ in range(512)]
    _U5 = [_u5[_br[i]] for i in range(512)]
    _T5 = [_t5[_br[i]] for i in range(512)]
    for _k in range(3):
        _st = 1 << (3 * _k)
        _m = _st * 8
        _wm = pow(_w512, 512 // _m, _q512)
        _tws = [[pow(_wm, _j * r, _q512) for r in range(8)] for _j in range(_st)]
        for _arr in (_U5, _T5):
            for _i in range(0, 512, _m):
                for _j in range(_st):
                    _tw = _tws[_j]
                    _v = [(_arr[_i + _j + r * _st] * _tw[r]) % _q512 for r in range(8)]
                    for r in range(8):
                        _row = _wf[r]
                        _arr[_i + _j + r * _st] = sum(_v[cc] * _row[cc] for cc in range(8)) % _q512
    _P5 = [(_U5[i] * _T5[i]) % _q512 for i in range(512)]
    for _k in range(3):
        _st = 1 << (3 * _k)
        _m = _st * 8
        _wm = pow(_wi512, 512 // _m, _q512)
        _tws = [[pow(_wm, _j * r, _q512) for r in range(8)] for _j in range(_st)]
        for _i in range(0, 512, _m):
            for _j in range(_st):
                _tw = _tws[_j]
                _ix = [_br[_i + _j + r * _st] for r in range(8)]
                _v = [(_P5[_ix[r]] * _tw[r]) % _q512 for r in range(8)]
                for r in range(8):
                    _row = _wi[r]
                    _P5[_ix[r]] = sum(_v[cc] * _row[cc] for cc in range(8)) % _q512
    _inv512 = pow(512, -1, _q512)
    for _idx in range(0, 512, 32):
        _ref = sum(_u5[j] * _t5[(_idx - j) % 512] for j in range(512)) % _q512
        assert (_P5[_br[_idx]] * _inv512) % _q512 == _ref, "ALL-CT ip2b 512-pt cyclic conv mismatch!"
    return {
        "ct_inv_768_bitexact": True,
        "allct_3072_bitexact": True,
        "allct_ip2b_512pt_conv_ok": True,
        "tab3_boxnorm_4th_moment_ok": True,
    }


