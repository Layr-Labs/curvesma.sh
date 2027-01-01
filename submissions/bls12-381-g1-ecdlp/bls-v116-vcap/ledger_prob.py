"""Exact-rational probability and algebraic certifier for bls-v116-vcap (exact verify-cap retune of bls-v115-eval22-comb by odinfree)."""
from __future__ import annotations
from fractions import Fraction
from functools import lru_cache
import math
from typing import Dict,List,Optional,Tuple
BLS_P=0x1a0111ea397fe69a_4b1ba7b6434bacd7_64774b84f38512bf_6730d2a0f6b0f624_1eabfffeb153ffff_b9feffffffffaaab
BLS_R=0x73eda753299d7d48_3339d80809a1d805_53bda402fffe5bfe_ffffffff00000001
BLS_U=-0xd201000000010000
BLS_U_ABS=0xd201000000010000
RELEASE_MODE="track_a"
RELEASE_NAME="bls-v116-vcap"
TRACK_ID="bls12-381-g1-ecdlp"
C_REF=2000
SCORING_N=1048576
IR_STREAM_SCAN_PER_ENTRY=20000
BLS_R_MINUS_1_FACS:Dict[int,int]={
2:32,3:1,11:1,19:1,10177:1,125527:1,859267:1,
906349:2,2508409:1,2529403:1,52437899:1,254760293:2,
}
HEADLINE_K=12
HEADLINE_N1=1 << 30
HEADLINE_N2=856104967040627
HEADLINE_D=HEADLINE_K*HEADLINE_N1*HEADLINE_N2
HEADLINE_P_LEN=3*(1 << 49)
HEADLINE_N=HEADLINE_K*HEADLINE_N1*HEADLINE_P_LEN
HEADLINE_CRT_STEP=3*(1 << 49)
HEADLINE_T_CRT=10
HEADLINE_VERIFY_CAP=2211301204
HEADLINE_BSGS_MBABY_LOG2=40
HFP_K_MAX=1 << 150
SURV_COLS=2*HEADLINE_P_LEN-3*HEADLINE_N2+2
D_SURV=HEADLINE_K*HEADLINE_N1*SURV_COLS
SURV_FRAC=Fraction(SURV_COLS,HEADLINE_N2)
EPS_WRAP=Fraction(1)-SURV_FRAC
LSH_B_KEY=156
LSH_W_SHIFT_192=192-LSH_B_KEY
LSH_GUARD_DEN=32
LSH_GUARD_BITS_192=LSH_W_SHIFT_192-5
LSH_INS_NUM=33
LSH_INS_DEN=32
D_INS=(D_SURV*LSH_INS_NUM+LSH_INS_DEN-1)//LSH_INS_DEN
P_LSH_SURV=Fraction(529,530)
P1_SURV=SURV_FRAC*SURV_FRAC
P2_TWIN=Fraction(1)-4*(EPS_WRAP**2)+Fraction(10,3)*(EPS_WRAP**3)
P3_TRIPLE=P2_TWIN
P1_SURV_EFF=P1_SURV*P_LSH_SURV
P2_TWIN_EFF=P2_TWIN*P_LSH_SURV
P3_TRIPLE_EFF=P3_TRIPLE*P_LSH_SURV
V76_CRT10_18X_C_LIST:Tuple[int,...]=(238,226,222,220,187,180,177,166,165,163)
V65_CRT10_16X_C_LIST:Tuple[int,...]=(335,326,318,310,298,292,272,271,251,248)
V65_CRT10_105X_C_LIST:Tuple[int,...]=(510,508,497,482,446,441,426,417,412,367)
V65_CRT10_6X_C_LIST:Tuple[int,...]=(885,858,843,823,815,805,748,746,738,737)
V65_CRT10_C_LIST=V76_CRT10_18X_C_LIST
_ST_MAP={"U":"ct_untw","P":"ct_nb_p","M":"ct_nb_m","B":"ct_bar"}
_BOT_MAP={"b":"bp2b","n":"bp2b_nobar","m":"bp2b_nobar_m"}
_IO1_BOT_MAP={"b":"r8_ct_bar","n":"r8_ct_nobar","m":"r8_ct_nobar_m"}
_BO_BOT_MAP={"p":"r8_ct_nobar","m":"r8_ct_nobar_m","b":"r8_ct_bar","n":"r8_ct_nobar"}
_M32_BOT_MAP={"p":"r8_m32_p","m":"r8_m32_m","b":"r8_m32_b"}
_V76_18X_SCHED_ROWS=(
(238, 0, 'UPPP', 'b', 'PPPP', 'b', 'BPPP', 'p', 'BPPP', 'b', 'UBPPP', 'p', 'BPPP', 'p', 'BPPP', 'b', 'BPPPP', 'b', 'PPPP', 'b', 'PPPP', 'b', 'BPP', 'n', 'BPPP', 'p', 'BPPPP', 'b', 'UBPP', 'p', 'BPPP', 'p', ((5, 0), (5, 5), (7, 5), (5, 5))),
(226, 0, 'UPPP', 'b', 'PPPP', 'b', 'BPPP', 'p', 'BPPP', 'b', 'UPPPB', 'p', 'PPPB', 'p', 'PPPP', 'b', 'BPPPP', 'b', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPP', 'b', 'UPPP', 'b', 'PPPP', 'p', ((5, 0), (5, 0), (7, 0), (5, 0))),
(222, 0, 'UPPP', 'b', 'PPPP', 'b', 'BPPP', 'p', 'BPPP', 'b', 'UPPPB', 'p', 'PPPB', 'p', 'PPPP', 'b', 'BPPPP', 'b', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPP', 'b', 'UPPP', 'b', 'PPPP', 'p', ((5, 7), (5, 0), (7, 0), (5, 7))),
(220, 1, 'UPPP', 'b', 'PPPP', 'b', 'BPPP', 'p', 'BPPP', 'b', 'UPPPB', 'p', 'PPPB', 'p', 'PPPP', 'b', 'BPPPP', 'b', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPB', 'b', 'UPPP', 'b', 'PPPP', 'p', ((5, 0), (5, 0), (7, 0), (5, 0))),
(187, 1, 'UPPP', 'p', 'BPPP', 'b', 'PBPP', 'p', 'PPPB', 'b', 'UPBPP', 'p', 'PPBP', 'p', 'PPPP', 'b', 'PPBPP', 'p', 'PPPB', 'p', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'p', 'BPPPP', 'b', 'UPPP', 'b', 'PPPP', 'p', ((5, 7), (5, 7), (7, 7), (5, 7))),
(180, 1, 'UPBP', 'p', 'PPPP', 'b', 'PPBP', 'p', 'PPPP', 'b', 'UBPPP', 'p', 'PPBP', 'p', 'PPPP', 'b', 'PPBPP', 'p', 'PPPB', 'p', 'PPPP', 'b', 'BPP', 'm', 'PPPB', 'p', 'PPPPP', 'b', 'UPBP', 'p', 'PPPP', 'p', ((5, 7), (5, 5), (7, 5), (5, 7))),
(177, 1, 'UPBP', 'p', 'PPPP', 'b', 'PPBP', 'p', 'PPPP', 'b', 'UBPPP', 'p', 'PPBP', 'p', 'PPPP', 'b', 'PPBPP', 'p', 'PPPB', 'p', 'PPPP', 'b', 'BPP', 'm', 'PPPB', 'p', 'PPPPP', 'b', 'UPBP', 'p', 'PPPP', 'p', ((5, 7), (5, 5), (7, 5), (5, 7))),
(166, 1, 'UBPP', 'p', 'PPPP', 'b', 'PPBP', 'p', 'PPPP', 'b', 'UPBPP', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPBPP', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'm', 'PPBP', 'p', 'PPPPP', 'b', 'UPBP', 'p', 'PPPP', 'p', ((5, 5), (5, 7), (5, 7), (5, 7))),
(165, 1, 'UBPP', 'p', 'PPPP', 'b', 'PPBP', 'p', 'PPPP', 'b', 'UBPPP', 'p', 'PPPB', 'p', 'PPPP', 'b', 'PPBPP', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'm', 'PPBP', 'p', 'PPPPP', 'b', 'UPBP', 'p', 'PPPP', 'p', ((5, 5), (5, 5), (5, 7), (5, 7))),
(163, 1, 'UBPP', 'p', 'PPPP', 'b', 'PPPB', 'p', 'PPPP', 'b', 'UPPPP', 'p', 'PBPP', 'p', 'PPPP', 'b', 'PPPBP', 'p', 'PPPP', 'p', 'BPPP', 'b', 'PPP', 'm', 'PPBP', 'p', 'PPPPP', 'b', 'UBPP', 'p', 'PPPP', 'p', ((5, 5), (5, 7), (5, 7), (5, 5))),
)
_SCHED_KEYS=('id6_nb','bo1_u','bo1_u_bot','bo2_u','bo2_u_bot','bo1_t','bo1_t_bot','bo2_t','bo2_t_bot','bp1_u','bp1_u_bot','bp2a_u','bp2a_u_bot','bp2b_u','bp2b_u_bot','bp1_t','bp1_t_bot','bp2a_t','bp2a_t_bot','bp2b_t','bp2b_t_bot','ip2b','ip2b_bot','ip2a_ct','ip2a_ct_bot','ip1_ct','ip1_ct_bot','io2','io2_bot','io1','io1_bot','j0_modes')
V76_18X_PRIME_SCHEDS:Tuple[Dict,...]=tuple(
{
"c":row[0],
**{
k:(
v if k=="id6_nb"
else({"bo1_u":v[0],"bp1_u":v[1],"ip2b":v[2],"io2":v[3]} if k=="j0_modes"
else(_BO_BOT_MAP[v] if k in("bo1_u_bot","bo2_u_bot","bo1_t_bot","bo2_t_bot","io2_bot","io1_bot")
else(_M32_BOT_MAP[v] if k in("bp1_u_bot","bp2a_u_bot","bp1_t_bot","bp2a_t_bot","ip2a_ct_bot")
else(_BOT_MAP[v] if k.endswith("_bot") else tuple(_ST_MAP[ch] for ch in v)))))
)
for k,v in zip(_SCHED_KEYS,row[1:])
},
}
for row in _V76_18X_SCHED_ROWS
)
_V103_18X_HYBRID_ROWS=(
(238,1,'UPPPPPBPPPPPPB','BPPPPPPPBPPPPB','UBPPPPPPBPPPPPPBPPPPBP','PBPPPPPPPBPPPPPPBPPPPBP','PPPPPBPPPPPPPBPPPPPPPB','UPPPPPBPPPPPPP',((3,3),(3,3),(3,0),(3,3))),
(226,1,'UPPPPPBPPPPPPB','BPPPPPPPBPPPPB','UBPPPPPPBPPPPPPBPPPPPB','PPBPPPPPPBPPPPPPBPPPPPB','PPPPPPBPPPPPPPBPPPPPPB','UPPPPPBPPPPPPP',((3,3),(3,3),(3,3),(3,3))),
(222,1,'UPPPPPPBPPPPPB','BPPPPPPPBPPPPB','UBPPPPPPBPPPPPPBPPPPPB','PPBPPPPPPBPPPPPPBPPPPPB','PPPPPPBPPPPPPPBPPPPPPB','UPPPPPPBPPPPPP',((3,3),(3,3),(3,3),(3,3))),
(220,1,'UPPPPPPBPPPPPB','BPPPPPPPPBPPPB','UBPPPPPBPPPPPPPBPPPPPB','PPBPPPPPPBPPPPPPBPPPPPB','PPPPPPBPPPPPPPPBPPPPPB','UPPPPPPBPPPPPP',((3,3),(3,3),(3,3),(3,3))),
(187,1,'UPBPPPPPPPPPPB','PPPBPPPPPPPPPB','UPPPPPPBPPPPPPPBPPPPPB','PPPBPPPPPPPPPPBPPPPPPPB','PPPPPPPPPBPPPPPPPPPPBP','UPPPPPPPBPPPPP',((3,3),(3,3),(3,3),(3,3))),
(180,1,'UPBPPPPPPPPPPB','PPPBPPPPPPPPPB','UPPPPPPBPPPPPPPBPPPPBP','PPPPBPPPPPPPPPBPPPPPPBP','PPPPPPPPBPPPPPPPPPPPBP','UPBPPPPPPPPPPP',((3,3),(3,3),(3,3),(3,3))),
(177,1,'UPBPPPPPPPPPPB','PPPPBPPPPPPPPB','UPPPPPPBPPPPPPPBPPPPBP','PPPPBPPPPPPPPPBPPPPPPBP','PPPPPPPPBPPPPPPPPPPPBP','UPBPPPPPPPPPPP',((3,3),(3,3),(3,3),(3,3))),
(166,1,'UBPPPPPPPPPPPB','PPPPBPPPPPPPPB','UPPPPPPPBPPPPPPPPPPPBP','PPPPPBPPPPPPPPPPBPPPPBP','PPPPPPPPPBPPPPPPPPPPBP','UBPPPPPPPPPPPP',((3,3),(3,3),(3,3),(3,3))),
(165,1,'UBPPPPPPPPPPPB','PPPPPBPPPPPPPB','UPPPPPPPBPPPPPPPPPPPBP','PPPPPBPPPPPPPPPPBPPPPBP','PPPPPPPPPBPPPPPPPPPPBP','UBPPPPPPPPPPPP',((3,3),(3,3),(3,3),(3,3))),
(163,1,'UBPPPPPPPPPPPB','PPPPPBPPPPPPPB','UPPPPPPPBPPPPPPPPPPPBP','PPPPPPBPPPPPPPPPBPPPPBP','PPPPPPPPPPBPPPPPPPPPBP','UBPPPPPPPPPPPP',((3,3),(3,3),(3,3),(3,3))),
)
V103_18X_HYBRID_SCHEDS:Tuple[Dict,...]=tuple(
{
"c":r[0],"id6_nb":r[1],
"bo_u":r[2],"bo_t":r[3],"bp_u":r[4],"bp_t":r[5],"ip":r[6],"io":r[7],
"j0_modes":{"bo1_u":r[8][0],"bp1_u":r[8][1],"ip2b":r[8][2],"io2":r[8][3]},
}
for r in _V103_18X_HYBRID_ROWS
)
_V104_18X_HYBRID_ROWS=(
(238,1,'UPPPBPPPPB','BPPPPBPPPB','UBPPPPBPPPPBPPPPB','BPPPPBPPPPBPPPPPB','PPPPPBPPPPBPPPPPB','UBPPPPBPPP',((5,0),(5,5),(7,0),(5,5))),
(226,1,'UPPPBPPPPB','BPPPPBPPPB','UPPPBPPPPBPPPPPBP','PBPPPPBPPPPBPPPBP','BPPPPPBPPPPBPPPPB','UPPPBPPPPP',((5,0),(5,0),(7,0),(5,0))),
(222,1,'UPPPBPPPPB','BPPPPPBPPB','UPPPBPPPPPBPPPBPP','PBPPPPPBPPPPPBBPP','PPBPPPPPPBPPPPPPB','UPPPBPPPPP',((5,7),(5,0),(0,0),(5,7))),
(220,1,'UPPPBPPPPB','PBPPPPPBPB','UPPPBPPPPPBPPPPPB','PBPPPPPBPPPPPBPPB','PPPPPBPPPPPBPPPPB','UPPPBPPPPP',((5,0),(5,0),(5,0),(5,0))),
(187,1,'UPBPPPPPPB','PPBPPPPPPB','UPPPPPBPPPPPPBPPP','PPBPPPPPPBPPPBPPP','PBPPPPPPPBPPPPPBP','UPPPPBPPPP',((5,7),(5,7),(0,0),(5,7))),
(180,1,'UPBPPPPPPB','PPBPPPPPPB','UPPPPPBPPPPPPBPPP','PPBPPPPPPBPPPBPPP','PBPPPPPPPBPPPPPBP','UPBPPPPPPP',((5,7),(5,7),(0,0),(5,7))),
(177,1,'UPBPPPPPPB','PPBPPPPPPB','UPPPPPBPPPPPPBPPP','PPPBPPPPPPBPPBPPP','PBPPPPPPPBPPPPPBP','UPBPPPPPPP',((5,7),(5,7),(0,0),(5,7))),
(166,1,'UPPPPPPBPB','PPPBPPPPBB','UPPPPPPBPPPPPBPPP','PPPPBPPPPPPPBPPPP','BPPPPPPPPBPPPPPBP','UPBPPPPPPP',((5,7),(5,7),(0,0),(5,7))),
(165,1,'UPPPPPPBPB','PPPBPPPPBB','UPPPPPPBPPPPPBPPP','PPPPBPPPPPPPBPPPP','BPPPPPPPPBPPPPPBP','UPBPPPPPPP',((5,7),(5,7),(0,0),(5,7))),
(163,1,'UPBPPPPPPB','PPPBPPPPPB','UPPPPPPBPPPPPBPPP','PPPPBPPPPPPPBPPPP','BPPPPPPPPBPPPPPBP','UBPPPPPPPP',((5,7),(5,7),(0,0),(5,5))),
)
V104_18X_HYBRID_SCHEDS:Tuple[Dict,...]=tuple(
{
"c":r[0],"id6_nb":r[1],
"bo_u":r[2],"bo_t":r[3],"bp_u":r[4],"bp_t":r[5],"ip":r[6],"io":r[7],
"j0_modes":{"bo1_u":r[8][0],"bp1_u":r[8][1],"ip2b":r[8][2],"io2":r[8][3]},
}
for r in _V104_18X_HYBRID_ROWS
)
_V105_18X_HYBRID_ROWS=(
(238,1,'UPPPBPPPPB','BPPPPBPPPB','UBPPPPBPPPPBPPPPB','BPPPPBPPPPBPPPPPB','PPPPPBPPPPBPPPPPB','UBPPPPBPPP',((5,0),(5,5),(5,5),(5,4))),
(226,1,'UPPPBPPPPB','BPPPPBPPPB','UBPPPPBPPPPBPPPPB','BPPPPBPPPPBPPPPPB','PPPPPBPPPPBPPPPPB','UPPPBPPPPP',((5,0),(5,5),(5,5),(5,0))),
(222,1,'UPPPBPPPPB','BPPPPPBPPB','UPPPBPPPPPBPPPPPB','BPPPPPBPPPPPBPPPB','PPPPPBPPPPPBPPPPB','UPPPBPPPPP',((5,5),(5,0),(4,5),(5,5))),
(220,1,'UPPPBPPPPB','PBPPPPPBPB','UPPPBPPPPPBPPPPPB','BPPPPPBPPPPPBPPPB','PPPPPBPPPPPBPPPPB','UPPPBPPPPP',((5,0),(5,0),(4,5),(5,0))),
(187,1,'UPBPPPPPPB','PPBPPPPPPB','UPBPPPPPPBPPPPPPB','PBPPPPPPBPPPPPPPB','BPPPPPPPBPPPPPPPB','UPPPPBPPPP',((5,5),(5,5),(4,4),(5,5))),
(180,1,'UPBPPPPPPB','PPBPPPPPPB','UBPPPPPPBPPPPPPPB','PPBPPPPPPBPPPPPPB','PPPPPPPBPPPPPPPBP','UPBPPPPPPP',((5,5),(5,4),(4,5),(5,5))),
(177,1,'UBPPPPPPPB','PPBPPPPPPB','UBPPPPPPBPPPPPPPB','PPBPPPPPPBPPPPPPB','PPPPPPPBPPPPPPPBP','UPBPPPPPPP',((5,4),(5,4),(4,5),(5,5))),
(166,1,'UBPPPPPPPB','PPPBPPPPPB','UPPPPPPBPPPPPPPPB','PPPBPPPPPPPBPPPPB','PPPPPPPPBPPPPPPPB','UPBPPPPPPP',((5,4),(5,5),(4,5),(5,5))),
(165,1,'UBPPPPPPPB','PPPBPPPPPB','UPPPPPPBPPPPPPPPB','PPPBPPPPPPPBPPPPB','PPPPPPPPBPPPPPPPB','UBPPPPPPPP',((5,4),(5,5),(4,5),(5,4))),
(163,1,'UBPPPPPPPB','PPPBPPPPPB','UPPPPPPBPPPPPPPPB','PPPBPPPPPPPBPPPPB','PPPPPPPPBPPPPPPPB','UBPPPPPPPP',((4,4),(5,5),(4,5),(4,4))),
)
V105_18X_HYBRID_SCHEDS:Tuple[Dict,...]=tuple(
{
"c":r[0],"id6_nb":r[1],
"bo_u":r[2],"bo_t":r[3],"bp_u":r[4],"bp_t":r[5],"ip":r[6],"io":r[7],
"j0_modes":{"bo1_u":r[8][0],"bp1_u":r[8][1],"ip2b":r[8][2],"io2":r[8][3]},
}
for r in _V105_18X_HYBRID_ROWS
)
_V106_18X_HYBRID_ROWS=(
(238,1,'UPPPBPPPPB','BPPPPBPPPB','UPPPBPPPPBPPPPBP','BPPPPBPPPPBPPPBP','PBPPPPBPPPPBPPB','UBPPPPBPPP',((5,0),(5,0),(0,0),(5,4))),
(226,1,'UPPPBPPPPB','BPPPPBPPPB','UBPPPPBPPPPBPPPB','BPPPPBPPPPBPPBPB','PPPPBPPPPBPPPPB','UPPPBPPPPP',((5,0),(5,4),(5,5),(5,0))),
(222,1,'UPPPBPPPPB','BPPPPPBPPB','UPPPBPPPPPBPPPPB','BPPPPPBPPPPPBPPB','PPPPBPPPPPBPPPB','UPPPBPPPPP',((5,5),(5,0),(5,5),(5,5))),
(220,1,'UPPPBPPPPB','PBPPPPPBPB','UPPPBPPPPPBPPPPB','BPPPPPBPPPPPBPPB','PPPPBPPPPPBPPPB','UPPPBPPPPP',((5,0),(5,0),(5,5),(5,0))),
(187,1,'UPBPPPPPPB','PPBPPPPPPB','UBPPPPPPBPPPPPBP','PBPPPPPPBPPPPPBP','BPPPPPPBPPPPPPB','UPPPPBPPPP',((5,5),(5,4),(5,4),(5,5))),
(180,1,'UPBPPPPPPB','PPBPPPPPPB','UBPPPPPPBPPPPPPB','PPBPPPPPPBPPPPPB','BPPPPPPBPPPPPPB','UPBPPPPPPP',((5,5),(5,4),(4,4),(5,5))),
(177,1,'UBPPPPPPPB','PPBPPPPPPB','UBPPPPPPPBPPPPPB','PPBPPPPPPBPPPPPB','BPPPPPPPBPPPPPB','UPBPPPPPPP',((5,4),(5,4),(4,4),(5,5))),
(166,1,'UBPPPPPPPB','PPPBPPPPPB','UPPPPPPBPPPPPPPB','PPPBPPPPPPPBPPPB','PPPPPPBPPPPPPPB','UPBPPPPPPP',((5,4),(5,5),(4,5),(5,5))),
(165,1,'UBPPPPPPPB','PPPBPPPPPB','UPPPPPPBPPPPPPPB','PPPBPPPPPPPBPPPB','PPPPPPBPPPPPPPB','UBPPPPPPPP',((5,4),(5,5),(4,5),(5,4))),
(163,1,'UBPPPPPPPB','PPPBPPPPPB','UPPPPPPBPPPPPPPB','PPPBPPPPPPPBPPPB','PPPPPPPBPPPPPPB','UBPPPPPPPP',((4,4),(5,5),(4,5),(4,4))),
)
V106_18X_HYBRID_SCHEDS:Tuple[Dict,...]=tuple(
{
"c":r[0],"id6_nb":r[1],
"bo_u":r[2],"bo_t":r[3],"bp_u":r[4],"bp_t":r[5],"ip":r[6],"io":r[7],
"j0_modes":{"bo1_u":r[8][0],"bp1_u":r[8][1],"ip2b":r[8][2],"io2":r[8][3]},
}
for r in _V106_18X_HYBRID_ROWS
)
_V110_18X_HYBRID_ROWS=(
(238,1,1,1,'3PPPBPPPPB','BPPPPBPPPB','5PPPPBPPPPBPPPPB','BPPPPBPPPPBPPPPB','PPBPPPPBPPPPBPB','UPPPBPPPPB',((5,0),(4,5),(5,0),(6,0))),
(226,1,1,0,'3PPPBPPPPB','BPPPPBPPPB','5PBPPPPBPPPPBPPB','BPPPPBPPPPBPPBPB','PPPPBPPPPBPPPPB','UPPPBPPPPP',((5,0),(2,0),(5,0),(6,0))),
(222,1,1,0,'2PPBPPPPPB','BPPPPPBPPB','5PPPPBPPPPPBPPPB','BPPPPPBPPPPPBPPB','PPBPPPPPBPPPPPB','UPPPBPPPPP',((0,0),(3,5),(6,0),(5,5))),
(220,1,1,0,'2PPBPPPPPB','PBPPPPPBPB','5PPPPBPPPPPBPPPB','BPPPPPBPPPPPBPPB','PPBPPPPPBPPPPPB','UPPPBPPPPP',((0,0),(3,5),(6,0),(6,0))),
(187,1,2,3,'3PPPPPBPPB','PPBPPPPBPB','5PPPPPPBPPPPPPBP','PBPPPPPPBPPPPPBP','BPPPPPPBPPPPPPB','UPPPPBPPPB',((5,5),(4,5),(5,0),(6,5))),
(180,1,2,3,'2PPPBPPPPB','PPBPPPPPPB','5PPPPPPBPPPPPPBP','BPPPPPPBPPPPPPBP','BPPPPPPBPPPPPPB','UPPPPPBPPB',((5,0),(4,5),(5,0),(6,5))),
(177,1,2,3,'2PPPBPPPPB','PPBPPPPPPB','5PPPPPPBPPPPPPBP','PBPPPPPPBPPPPPBP','BPPPPPPBPPPPPPB','UPPBPPPPPB',((5,0),(4,5),(5,0),(6,6))),
(166,1,2,3,'2BPPPPPPPB','PPPBPPPPPB','5PPPPPPBPPPPPPPB','PBPPPPPPPBPPPPPB','PPPPPPBPPPPPPPB','UPBPPPPPPB',((5,4),(3,5),(4,0),(6,5))),
(165,1,2,3,'2BPPPPPPPB','PPPBPPPPPB','5PPPPPPBPPPPPPPB','PBPPPPPPPBPPPPPB','PPPPPPBPPPPPPPB','UPBPPPPPPB',((5,4),(3,5),(4,0),(6,5))),
(163,1,2,2,'2BPPPPPPPB','PPPBPPPPPB','5PPPPPPBPPPPPPPB','PBPPPPPPPBPPPPPB','PPPPPPPBPPPPPPB','UPPPPPPBPP',((5,3),(3,5),(4,0),(3,5))),
)
V110_18X_HYBRID_SCHEDS:Tuple[Dict,...]=tuple(
{
"c":r[0],"id6_nb":r[1],"d3_nb":r[2],"i12_nb":r[3],
"bo_u":r[4],"bo_t":r[5],"bp_u":r[6],"bp_t":r[7],"ip":r[8],"io":r[9],
"j0_modes":{"bo1_u":r[10][0],"bp1_u":r[10][1],"ip2b":r[10][2],"io2":r[10][3]},
}
for r in _V110_18X_HYBRID_ROWS
)
W43_LEGACY_REF={
"r8_nb_ex":Fraction(30101,16),"r8_b_ex":Fraction(31189,16),"p_nb_ex":41,"p_b_ex":43,
"r8_ub5":Fraction(421427,256),"r8_ub7":Fraction(454195,256),"p_ub":51,
"bp2b_b":Fraction(494,1),"bp2b_sa_b":Fraction(485,1),"bp2b_nb":470,"bp2b_nb_m":470,"p_bp2b_b":29,"p_bp2b_nb":26,
}
W42_R4_REF={
"r4_nb":Fraction(18721,16),"r4_n32_nb":Fraction(4693,4),"r4_n8_nb":Fraction(9427,8),"r4_n2_nb":Fraction(2417,8),
"r4_b":Fraction(5193,4),"r4_n32_b":Fraction(1302,1),"r4_n8_b":Fraction(10475,8),"r4_n2_b":Fraction(2697,8),
"r4_ub3":Fraction(1170,1),"nn":Fraction(574,1),"bn":Fraction(608,1),"nb":Fraction(614,1),
"bn_pos":Fraction(640,1),"nb_pos":Fraction(646,1),"p_nb":59,"p_b":64,"p_ub3":40,"p_bot":27,
}
_W45_AUX_KW=dict(ir_tab3_emit2_extra=25,ir_cyclo_sqr_red8=4773,ir_part31_1pass_8e=Fraction(97,2),ir_ch_base_4e=Fraction(61,1),ir_ch_walk=5,ir_ch_zero64_8b=Fraction(33,2),ir_part_comb_resp1152=78,ir_radix16_pass_4e=46,ir_tbld_cmq10=38,ir_tbld_modp6=Fraction(109,8),pro_inv12=40)
LEGACY_ABL_KW={
"w45_ref":dict(**_W45_AUX_KW,use_w48_v106_kernels=False,ir_fp12_mul_red8=10819,ir_fp12_mul_red12=11881,ir_crt10_tab3_4e=Fraction(1805,3),ir_pw_mont_tr8_64e=Fraction(2661,4),ir_idft6_v95_s4_96e=Fraction(3059,4),ir_idft6_v95_s1_48e=283,ir_idft6_v95_s2_48e=335,ir_idft6_v95_s3_48e=382,ir_idft6_v95_s5_48e=408,ir_idft6_v95_nb_s4_96e=Fraction(2915,4),ir_idft6_v95_nb_s1_48e=266,ir_idft6_v95_nb_s2_48e=318,ir_idft6_v95_nb_s3_48e=365,ir_idft6_v95_nb_s5_48e=391,ir_dft6_3in_144e=Fraction(2395,4),ir_fwd12_96e=Fraction(2565,4),ir_inv12_crt10_96e=Fraction(7097,8),ir_r8_ct_bar_256e=Fraction(58275,32),ir_r8_ct_bar_nv8_256e=Fraction(3659,2),ir_r8_ct_nobar_p_256e=Fraction(56099,32),ir_r8_ct_nobar_p_nv8_256e=Fraction(3523,2),ir_r8_ct_nobar_m_256e=Fraction(56099,32),ir_r8_ct_nobar_m_nv8_256e=Fraction(3523,2),ir_r8_ct_nobar_nv64_256e=Fraction(1754,1),ir_r8_ct_bar_nv64_256e=Fraction(1822,1),ir_r8_ct_nobar_m32_256e=Fraction(56143,32),ir_r8_ct_bar_m32_256e=Fraction(58319,32),ir_r8_ct_nobar_neg_256e=Fraction(14025,8),ir_r8_ct_bar_neg_256e=Fraction(14569,8),ir_r8_ct_untw_128e=Fraction(5155,8),ir_r8_ct_untw_b4_256e=Fraction(6195,4),ir_r8_ct_untw_b5_256e=Fraction(6451,4),pro_r8_ct_bar=43,pro_r8_ct_nobar=41,pro_idft6=41),
"w43_ref":dict(**{k:v for k,v in _W45_AUX_KW.items() if k!="ir_cyclo_sqr_red8"},use_w48_v106_kernels=False,use_w45_v105_kernels=False,ir_crt10_tab3_4e=Fraction(1805,3),ir_fp12_mul_red8=10935,ir_fp12_mul_red12=11991,ir_cyclo_sqr_red8=4789,ir_cyclo_sqr_red12=5816,ir_pw_mont_tr8_64e=673,ir_idft6_v95_s4_96e=773,ir_idft6_v95_s1_48e=283,ir_idft6_v95_s2_48e=335,ir_idft6_v95_s3_48e=382,ir_idft6_v95_s5_48e=408,ir_idft6_v95_nb_s4_96e=739,ir_idft6_v95_nb_s1_48e=266,ir_idft6_v95_nb_s2_48e=318,ir_idft6_v95_nb_s3_48e=365,ir_idft6_v95_nb_s5_48e=391,ir_dft6_3in_144e=601,ir_fwd12_96e=643,ir_inv12_crt10_96e=Fraction(1775,2),ir_r8_ct_bar_256e=Fraction(58281,32),ir_r8_ct_bar_nv8_256e=Fraction(7319,4),ir_r8_ct_nobar_p_256e=Fraction(56105,32),ir_r8_ct_nobar_p_nv8_256e=Fraction(7047,4),ir_r8_ct_nobar_m_256e=Fraction(56105,32),ir_r8_ct_nobar_m_nv8_256e=Fraction(7047,4),ir_r8_ct_nobar_nv64_256e=Fraction(28067,16),ir_r8_ct_bar_nv64_256e=Fraction(29155,16),ir_r8_ct_nobar_m32_256e=Fraction(56143,32),ir_r8_ct_bar_m32_256e=Fraction(58319,32),ir_r8_ct_nobar_neg_256e=Fraction(28053,16),ir_r8_ct_bar_neg_256e=Fraction(29141,16),ir_r8_ct_untw_128e=Fraction(5283,8),ir_r4x4x4_bot_ppp_64e=Fraction(1727,2),ir_r4x4x4_bot_bpp_64e=Fraction(3583,4),ir_r4x4x4_bot_pbp_64e=Fraction(1795,2),ir_r4x4x4_bot_ppb_64e=Fraction(1807,2),ir_r4x4x4_bot_bpp_pos_64e=Fraction(3711,4),ir_r4x4x4_bot_pbp_pos_64e=Fraction(1859,2),ir_r4x4x4_bot_ppb_pos_64e=Fraction(1871,2),pro_r8_ct_bar=43,pro_r8_ct_nobar=41,pro_r8_ct_untw_bar=51,pro_r4x4x4_bot=29,pro_fwd12=30,pro_dft6_3in=30,pro_idft6=46),
"w42_ref":dict(use_w48_v106_kernels=False,use_w45_v105_kernels=False,use_w43_r8_12bf_r444=False,ir_crt10_tab3_4e=Fraction(1805,3),ir_fp12_mul_red8=11092,ir_fp12_mul_red12=12108,ir_cyclo_sqr_red8=4856,ir_cyclo_sqr_red12=5839,ir_pw_mont_tr8_64e=673,ir_idft6_v95_s4_96e=773,ir_idft6_v95_s1_48e=283,ir_idft6_v95_s2_48e=335,ir_idft6_v95_s3_48e=382,ir_idft6_v95_s5_48e=408,ir_idft6_v95_nb_s4_96e=739,ir_idft6_v95_nb_s1_48e=266,ir_idft6_v95_nb_s2_48e=318,ir_idft6_v95_nb_s3_48e=365,ir_idft6_v95_nb_s5_48e=391,ir_dft6_3in_144e=601,ir_fwd12_96e=643,ir_inv12_crt10_96e=919,pro_inv12=32,ir_r8_ct_bar_256e=Fraction(241799,128),ir_r8_ct_bar_nv8_256e=Fraction(30415,16),ir_r8_ct_nobar_p_256e=Fraction(233113,128),ir_r8_ct_nobar_p_nv8_256e=Fraction(29399,16),ir_r8_ct_nobar_m_256e=Fraction(233113,128),ir_r8_ct_nobar_m_nv8_256e=Fraction(29399,16),ir_r8_ct_nobar_nv64_256e=Fraction(58321,32),ir_r8_ct_bar_nv64_256e=Fraction(60479,32),ir_r8_ct_nobar_m32_256e=Fraction(29189,16),ir_r8_ct_bar_m32_256e=Fraction(30259,16),ir_r8_ct_nobar_neg_256e=Fraction(116557,64),ir_r8_ct_bar_neg_256e=Fraction(120901,64),ir_r8_ct_untw_128e=Fraction(5283,8),pro_r8_ct_bar=59,pro_r8_ct_nobar=68),
"w40_r8":dict(use_w48_v106_kernels=False,use_w45_v105_kernels=False,use_w43_r8_12bf_r444=False,use_w42_hybrid_r4=False,ir_crt10_tab3_4e=Fraction(1805,3),ir_fp12_mul_red8=11092,ir_fp12_mul_red12=12108,ir_cyclo_sqr_red8=4856,ir_cyclo_sqr_red12=5839,ir_pw_mont_tr8_64e=673,ir_idft6_v95_s4_96e=773,ir_idft6_v95_s1_48e=283,ir_idft6_v95_s2_48e=335,ir_idft6_v95_s3_48e=382,ir_idft6_v95_s5_48e=408,ir_idft6_v95_nb_s4_96e=739,ir_idft6_v95_nb_s1_48e=266,ir_idft6_v95_nb_s2_48e=318,ir_idft6_v95_nb_s3_48e=365,ir_idft6_v95_nb_s5_48e=391,ir_dft6_3in_144e=601,ir_fwd12_96e=643,ir_inv12_crt10_96e=919,pro_inv12=32,ip2a_ct_stage0_neg_frac=Fraction(1,8),ir_r8_ct_bar_256e=Fraction(484363,256),ir_r8_ct_bar_nv8_256e=Fraction(15209,8),ir_r8_ct_nobar_p_256e=Fraction(466993,256),ir_r8_ct_nobar_p_nv8_256e=Fraction(14703,8),ir_r8_ct_nobar_m_256e=Fraction(466993,256),ir_r8_ct_nobar_m_nv8_256e=Fraction(14703,8),ir_r8_ct_nobar_nv64_256e=Fraction(116833,64),ir_r8_ct_bar_nv64_256e=Fraction(121147,64),ir_r8_ct_nobar_m32_256e=Fraction(58473,32),ir_r8_ct_bar_m32_256e=Fraction(60611,32),ir_r8_ct_nobar_neg_256e=Fraction(29223,16),ir_r8_ct_bar_neg_256e=Fraction(30309,16),ir_r8_ct_untw_128e=Fraction(1323,2),pro_r8_ct_untw=55,pro_r8_ct_untw_bar=47),
"w40_leaf":dict(ir_fp12_mul_red8=11119,ir_fp12_mul_red12=12134,ir_kummer_cmq10_48b=2292,ir_idft6_v95_s4_96e=784,ir_idft6_v95_s1_48e=306,ir_idft6_v95_s2_48e=358,ir_idft6_v95_s3_48e=379,ir_idft6_v95_s5_48e=405,ir_idft6_v95_nb_s4_96e=750,ir_idft6_v95_nb_s1_48e=289,ir_idft6_v95_nb_s2_48e=341,ir_idft6_v95_nb_s3_48e=362,ir_idft6_v95_nb_s5_48e=388),
"w38_ntt":dict(use_w48_v106_kernels=False,use_w45_v105_kernels=False,use_w43_r8_12bf_r444=False,use_w42_hybrid_r4=False,ir_crt10_tab3_4e=Fraction(1805,3),ir_fp12_mul_red8=11174,ir_cyclo_sqr_red8=4881,ir_pw_mont_tr8_64e=673,ir_idft6_v95_s4_96e=773,ir_idft6_v95_nb_s4_96e=739,ir_dft6_3in_144e=605,ir_dft6_4in_48e=324,ir_fwd12_96e=643,ir_r8_ct_untw_128e=Fraction(663,1),ir_r8_ct_nobar_p_256e=Fraction(934593,512),ir_r8_ct_nobar_m_256e=Fraction(934593,512),ir_r8_ct_nobar_nv64_256e=Fraction(934593,512),ir_r8_ct_nobar_p_nv8_256e=Fraction(117805,64),ir_r8_ct_nobar_m_nv8_256e=Fraction(117805,64),ir_r8_ct_nobar_m32_256e=Fraction(58527,32),ir_r8_ct_nobar_neg_256e=Fraction(469027,256),ir_r8_ct_bar_256e=Fraction(485275,256),ir_r8_ct_bar_nv64_256e=Fraction(485275,256),ir_r8_ct_bar_nv8_256e=Fraction(30499,16),ir_r8_ct_bar_m32_256e=Fraction(60737,32),ir_r8_ct_bar_neg_256e=Fraction(972861,512),ir_inv12_crt10_96e=919),
"w36_9f":dict(use_w48_v106_kernels=False,use_w45_v105_kernels=False,use_w43_r8_12bf_r444=False,use_w42_hybrid_r4=False,ir_crt10_tab3_4e=Fraction(1805,3),ir_r8_ct_bar_256e=Fraction(1001007,512),ir_r8_ct_bar_nv64_256e=Fraction(1001007,512),ir_r8_ct_bar_nv8_256e=Fraction(125601,64),ir_r8_ct_nobar_p_256e=Fraction(483101,256),ir_r8_ct_nobar_nv64_256e=Fraction(483101,256),ir_r8_ct_nobar_p_nv8_256e=Fraction(60785,32),ir_r8_ct_nobar_m_256e=Fraction(483101,256),ir_r8_ct_nobar_m_nv8_256e=Fraction(60785,32),ir_r8_ct_nobar_m32_256e=Fraction(1890,1),ir_r8_ct_bar_m32_256e=Fraction(7827,4),ir_r8_ct_nobar_neg_256e=Fraction(483101,256),ir_r8_ct_bar_neg_256e=Fraction(1001007,512),ir_r8_ct_untw_128e=Fraction(1355,2),ir_pw_mont_tr8_64e=681,ir_idft6_v95_s4_96e=804,ir_idft6_v95_s1_48e=316,ir_idft6_v95_s2_48e=368,ir_idft6_v95_s3_48e=389,ir_idft6_v95_s5_48e=415,ir_idft6_v95_nb_s4_96e=770,ir_idft6_v95_nb_s1_48e=299,ir_idft6_v95_nb_s2_48e=351,ir_idft6_v95_nb_s3_48e=372,ir_idft6_v95_nb_s5_48e=398,ir_fwd12_96e=691,ir_inv12_crt10_96e=919),
"w35_sh":dict(use_w48_v106_kernels=False,use_w45_v105_kernels=False,use_w43_r8_12bf_r444=False,use_w42_hybrid_r4=False,ir_crt10_tab3_4e=Fraction(1805,3),ir_r8_ct_bar_256e=Fraction(1115695,512),ir_r8_ct_bar_nv64_256e=Fraction(1115695,512),ir_r8_ct_bar_nv8_256e=Fraction(139937,64),ir_r8_ct_nobar_p_256e=Fraction(540445,256),ir_r8_ct_nobar_nv64_256e=Fraction(540445,256),ir_r8_ct_nobar_p_nv8_256e=Fraction(67953,32),ir_r8_ct_nobar_m_256e=Fraction(540445,256),ir_r8_ct_nobar_m_nv8_256e=Fraction(67953,32),ir_r8_ct_nobar_m32_256e=Fraction(2114,1),ir_r8_ct_bar_m32_256e=Fraction(8723,4),ir_r8_ct_nobar_neg_256e=Fraction(540445,256),ir_r8_ct_bar_neg_256e=Fraction(1115695,512),ir_r8_ct_untw_128e=Fraction(1419,2),ir_pw_mont_tr8_64e=697,ir_idft6_v95_s4_96e=819,ir_idft6_v95_s1_48e=324,ir_idft6_v95_s2_48e=376,ir_idft6_v95_s3_48e=397,ir_idft6_v95_s5_48e=423,ir_idft6_v95_nb_s4_96e=785,ir_idft6_v95_nb_s1_48e=307,ir_idft6_v95_nb_s2_48e=359,ir_idft6_v95_nb_s3_48e=380,ir_idft6_v95_nb_s5_48e=406,ir_inv12_crt10_96e=966,ir_fwd12_96e=691),
"w48_idft6_edge":dict(ir_idft6_v95_s4_96e=Fraction(3059,4),ir_idft6_v95_s1_48e=283,ir_idft6_v95_s2_48e=335,ir_idft6_v95_s3_48e=382,ir_idft6_v95_s5_48e=408,ir_idft6_v95_nb_s4_96e=Fraction(2915,4),ir_idft6_v95_nb_s1_48e=266,ir_idft6_v95_nb_s2_48e=318,ir_idft6_v95_nb_s3_48e=365,ir_idft6_v95_nb_s5_48e=391),
"v80_wsd":dict(p_log2=32,use_l24_dag=False,use_red7x50=False,use_cmq0hp=False,use_zero_f2_io=False,use_allct_ip2b=False,use_v95_nolsl_fold=False,use_w42_hybrid_r4=False,use_w43_r8_12bf_r444=False,use_w45_v105_kernels=False,use_w48_v106_kernels=False,lsh_b_key=157,lsh_ins_num=17,lsh_ins_den=16,verify_cap=1 << 31,ir_kummer_cmq10_48b=3065,ir_idft6_48e=327,ir_ch_base_4e=50,ir_ch_walk=8,ir_tbld_cmq10=53,ir_tbld_modp6=22,ir_tbld_tab3_8e=14,ir_tw_gen_pair=32,ir_r8_gs_256e=2191,ir_r8_gs_nv8_256e=2191,ir_r8_ct_bar_256e=2195,ir_r8_ct_bar_nv8_256e=2195,ir_r8_ct_nobar_p_256e=2127,ir_r8_ct_nobar_p_nv8_256e=2127,ir_r8_ct_nobar_m_256e=2127,ir_r8_ct_nobar_m_nv8_256e=2127,ir_r8_ct_untw_128e=711,ir_ct_tr8_nobar_64e=562,ir_bo2_3in_tr8_64e=578,ir_bo2_4in_tr8_64e=636,ir_pw_mont_tr8_64e=922,ir_bp2b_bar_64e=546,ir_bp2b_sa_bar_64e=546,ir_bp2b_nobar_64e=530,ir_dft6_3in_144e=635,ir_dft6_4in_48e=358,ir_fold_surv_32e=122,ir_fwd12_96e=637,ir_inv12_crt10_96e=1017,ir_crt10_tab3_4e=622,ir_part31_1pass_8e=50,ir_part_comb_req_1pass_8e=38,ir_ch_zero64_8b=18,ir_part_comb_resp1152=78,ir_radix16_pass_4e=48,ir_coalesce16_dedup=10),
}
_LEGACY_OFF_FLAGS=dict(use_18x_stratified_r8=False,use_16x_zerobar_r8=False,use_v75_ct_inv=False,use_v75_fwd_untw=False,use_allct_inv=False,use_allct_ip2b=False,use_v95_nolsl_fold=False,use_zero_f2_io=False,use_pure_r8_m32=False,use_zero_tr_bo2=False,use_j0_untw_bar=False,use_idft6_nobar_x0=False,use_f26o_sched=False,use_w42_hybrid_r4=False,use_w43_r8_12bf_r444=False,use_w45_v105_kernels=False,use_w48_v106_kernels=False,use_w50_v107_kernels=False,use_w54_v109_kernels=False,use_w56_v110_kernels=False)
LEGACY_SENS_KW={
"10p5x":dict(**_LEGACY_OFF_FLAGS,p_log2=32,prime_tier="10.5x",ir_pw_mont_tr8_64e=919,lsh_ins_num=17,lsh_ins_den=16,p_lsh_surv_num=1961,p_lsh_surv_den=1962,verify_cap=1 << 31,ir_inv12_crt10_96e=970,ir_idft6_48e=286,ir_dft6_3in_144e=557,ir_dft6_4in_48e=324,ir_fwd12_96e=638),
"6x":dict(**_LEGACY_OFF_FLAGS,p_log2=32,prime_tier="6x",ir_pw_mont_tr8_64e=919,lsh_ins_num=65,lsh_ins_den=64,p_lsh_surv_num=1961,p_lsh_surv_den=1962,verify_cap=1 << 31,ir_inv12_crt10_96e=970,ir_idft6_48e=286,ir_dft6_3in_144e=557,ir_dft6_4in_48e=324,ir_fwd12_96e=638),
"track_b":dict(**{k:v for k,v in _LEGACY_OFF_FLAGS.items() if k!="use_16x_zerobar_r8"},p_log2=48,h_dim=3,va_limit_bits=48,use_red7x50=False,use_cmq0hp=False,use_v61_flat64_tables=False,use_aosoa8_crt=False,use_v61_loc_comb=False,use_direct_h2_scatter=False,lsh_b_key=156,lsh_ins_num=33,lsh_ins_den=32,ir_tb_extra_hash_rec=185,ir_idft6_48e=286,ir_dft6_3in_144e=557,ir_dft6_4in_48e=324,ir_fwd12_96e=638,ir_inv12_crt10_96e=812),
}
M127_PRIME=(1 << 127)-1
FEISTEL_T2_GLOB=1 << 62
FEISTEL_T2_SLICE=1 << 46
FEISTEL_T2_NODE=1 << 30
COMB_P64_PRIME=(1 << 64)-59
COMB_HASH_K_WISE=18
CAP_NODE_PCT=105
CAP_EDGE_PCT=500
TAB3_C_R=3
TAB5_C_R=5
TAB5_CHAR_BITS=25
CLAIM_RESERVE_NUM=0
CAP_EDGE_FLOOR=100_663_296
COMB_BATCHES_PER_VERT=1 << 5
COMB_STAGE_GROWTH_PCT=150
COMB_TBL_NODE_PCT=125
HSC_ETA_NUM=399
HSC_ETA_DEN=400
IR_GATE=16
P_SUCC_TARGET_NUM=390000001
P_SUCC_TARGET_DEN=1000000000
CLAIM_SCORE_NUM=86816116855266
CLAIM_SCORE_DEN=1000000000000
CLAIM_SCORE=CLAIM_SCORE_NUM/CLAIM_SCORE_DEN
DECLARED_RAM_CEIL6_NUM=94992359
DECLARED_NODE_RAM_CEIL6_NUM=63992359
DECLARED_PREPROC_CEIL6_NUM=78225078
DECLARED_PROB_FLOOR6_NUM=390000
DECLARED_PRUN_FLOOR6_NUM=999266600
L24_DAG_NODES=[
[0,[1,0],"root",[]],
[1,[0,1],"root",[]],
[2,[2,0],"sqr",[0]],
[3,[0,2],"sqr",[1]],
[4,[1,1],"mul",[0,1]],
[5,[2,2],"sqr",[4]],
[6,[2,1],"mul",[2,1]],
[7,[1,2],"mul",[0,3]],
[8,[4,2],"sqr",[6]],
[9,[4,0],"sqr",[2]],
[10,[0,4],"sqr",[3]],
[11,[8,0],"sqr",[9]],
[12,[0,8],"sqr",[10]],
[13,[3,0],"mul",[2,0]],
]
L24_EDGES_PRIMARY=[
[1,2],[1,4],[4,2],[4,0],[3,0],[3,4],[1,5],[5,0],[3,2],
[6,5],[6,0],[3,6],[1,7],[5,7],[6,7],[2,7],[4,8],[1,8],
[0,8],[3,8],[2,6],[11,8],[11,7],[11,1],[11,5],[11,6],
[7,3],[13,1],[13,4],[13,5],[8,13],[13,12],[7,12],
]
L24_N_FB_BLOCKS=2
L24_TRIV_MU2_COLLS=41
L24_TRIV_MU6_COLLS=55
L24_TRIV_MU6_PAIRS=48
V65_DAG_NODES=[
[0,[1,0],"root",[]],
[1,[0,1],"root",[]],
[2,[2,0],"sqr",[0]],
[3,[4,0],"sqr",[2]],
[4,[8,0],"sqr",[3]],
[5,[16,0],"sqr",[4]],
[6,[0,2],"sqr",[1]],
[7,[0,4],"sqr",[6]],
[8,[0,8],"sqr",[7]],
[9,[9,0],"mul",[0,4]],
[10,[0,9],"mul",[1,8]],
[11,[1,2],"mul",[0,6]],
[12,[2,4],"sqr",[11]],
[13,[4,8],"sqr",[12]],
[14,[2,1],"mul",[2,1]],
[15,[4,2],"sqr",[14]],
]
V65_EDGES_PRIMARY=[
[1,3],[1,14],[14,3],[1,0],[15,0],[15,3],
[7,0],[7,15],[14,4],[7,4],[1,4],[8,3],
[8,15],[8,14],[8,0],[7,11],[4,11],[15,11],
[8,11],[4,12],[1,12],[14,12],[3,12],[15,12],
[13,0],[1,13],[7,13],[14,13],[9,11],[9,13],
[9,14],[8,9],[7,9],[15,9],[9,12],[10,4],
[10,11],[10,0],[10,12],[10,15],[5,11],[1,5],
]
V65_N_FB_BLOCKS=2
def ceil_div(a:int,b:int)->int:
 return(a+b-1)//b
def is_prime_det64(n:int)->bool:
 if n<2:
  return False
 for p in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
  if n==p:
   return True
  if n%p==0:
   return False
 d,s=n-1,0
 while(d&1)==0:
  d >>= 1
  s+=1
 for a in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
  if a>=n:
   break
  x=pow(a,d,n)
  if x==1 or x==n-1:
   continue
  for _ in range(s-1):
   x=(x*x)%n
   if x==n-1:
    break
  else:
   return False
 return True
def _factor_small(n:int)->List[int]:
 out:List[int]=[]
 f=2
 while f*f<=n:
  if n%f==0:
   out.append(f)
   while n%f==0:
    n//=f
  f+=1 if f==2 else 2
 if n>1:
  out.append(n)
 return out
def log2_upper_frac(num:int,den:int,prec_bits:int=48,scale_bits:int=160)->Fraction:
 assert num>0 and den>0
 k=num.bit_length()-den.bit_length()
 if k>=0:
  if num<(den << k):
   k-=1
  a,b=num,den << k
 else:
  if(num <<(-k))<den:
   k-=1
  a,b=num <<(-k),den
 frac_num=0
 S=1 << scale_bits
 for _ in range(prec_bits):
  a2,b2=a*a,b*b
  frac_num <<= 1
  if a2>=2*b2:
   frac_num|=1
   a,b=a2,2*b2
  else:
   a,b=a2,b2
  if b.bit_length()>scale_bits:
   a=ceil_div(a*S,b)
   b=S
 return Fraction(k)+Fraction(frac_num+1,1 << prec_bits)
def certify_ratio_pow_le_pow2(num:int,den:int,sc_d:int,sc_n:int,prec_bits:int=256)->bool:
 ub=log2_upper_frac(num,den,prec_bits=prec_bits,scale_bits=prec_bits+64)
 return ub<=Fraction(sc_n,sc_d)
@lru_cache(maxsize=2048)
def exact_exp_neg_ub(lam:Fraction,n_even_terms:int=26)->Fraction:
 if lam<0:
  raise ValueError("lam must be non-negative")
 if lam==0:
  return Fraction(1)
 q_int=int(lam//2)
 r_rem=lam-2*q_int
 m_lo=(r_rem.numerator << 96)//r_rem.denominator
 def _small_ub_int(num_x:int,den_x:int,terms:int)->Fraction:
  # Exact sum_{j=0..terms} (-num_x / den_x)^j / j! via integer Horner (0 intermediate gcds!)
  a_n,a_d=1,1
  for j in range(terms,0,-1):
   a_n=j*den_x*a_d-num_x*a_n
   a_d=j*den_x*a_d
  s=Fraction(a_n,a_d)
  if not(Fraction(0)<s<=Fraction(1)):
   raise ValueError("Taylor bound out of (0, 1]")
  return s
 out=_small_ub_int(m_lo,1 << 96,n_even_terms)
 if q_int>0:
  out*=_small_ub_int(2,1,n_even_terms)**q_int
 return out
def _dawson_sankoff_hit_lb_exact(s1:Fraction,two_s2:Fraction)->Fraction:
 if s1<=0:
  return Fraction(0)
 if two_s2<=0:
  return min(Fraction(1),s1)
 r_ratio=two_s2/s1
 k_int=int(r_ratio)+1
 if k_int<1:
  k_int=1
 theta=two_s2/Fraction(k_int)
 lb1=(Fraction(2)*s1-theta)/Fraction(k_int+1)
 return min(Fraction(1),lb1)
def _stirling2_assoc2_row(k:int)->List[int]:
 dp=[[0]*(k+1) for _ in range(k+1)]
 dp[0][0]=1
 for n in range(1,k+1):
  for r in range(1,n//2+1):
   dp[n][r]=r*dp[n-1][r]+(n-1)*dp[n-2][r-1]
 return dp[k]
@ lru_cache(maxsize=8)
def verify_v76_primes(tier:str="18x")->Dict:
 if tier=="18x":
  c_list,min_h_req=V76_CRT10_18X_C_LIST,18.32
 elif tier=="16x":
  c_list,min_h_req=V65_CRT10_16X_C_LIST,16.30
 elif tier=="10.5x":
  c_list,min_h_req=V65_CRT10_105X_C_LIST,10.50
 elif tier=="6x":
  c_list,min_h_req=V65_CRT10_6X_C_LIST,6.15
 else:
  raise ValueError(f"Unknown tier {tier!r}")
 pi_prod=1
 min_h=1e9
 step_facs={2,3}
 specs=[]
 for c_s in c_list:
  q_s=c_s*HEADLINE_CRT_STEP+1
  if not is_prime_det64(q_s):
   raise ValueError(f"Non-prime q_s for c={c_s}")
  if math.gcd(q_s,BLS_P)!=1:
   raise ValueError(f"q_s not coprime to BLS_P for c={c_s}")
  h_s=((1 << 63)-1)/q_s
  if h_s<min_h_req:
   raise ValueError(f"Headroom violation c={c_s}: {h_s:.4f}x < {min_h_req}x")
  min_h=min(min_h,h_s)
  pfacs=sorted(step_facs|set(_factor_small(c_s)))
  g_s=next(cg for cg in range(2,500) if all(pow(cg,(q_s-1)//pf,q_s)!=1 for pf in pfacs))
  specs.append((c_s,q_s,g_s))
  pi_prod*=q_s
 assert len(specs)==HEADLINE_T_CRT==10
 quot_ident_b=math.log2(BLS_P)+0.5*math.log2(HEADLINE_D)-1.54
 pi_b=math.log2(pi_prod)
 return{
"tier":tier,
"specs":specs,
"c_list":list(c_list),
"pi_10_bits":round(pi_b,4),
"quotient_identifiability_floor_bits":round(quot_ident_b,4),
"zero_fp_birthday_floor_bits":592.4,
"excess_vs_quot_ident_bits":round(pi_b-quot_ident_b,4),
"min_H":round(min_h,4),
}
verify_v65_primes=verify_v76_primes
CRT10_PRIME_SPECS:List[Tuple[int,int,int]]=list(verify_v76_primes("18x")["specs"])
@ lru_cache(maxsize=4)
def verify_r_minus_1_and_p3x49()->Dict:
 prod=1
 for pr,ex in BLS_R_MINUS_1_FACS.items():
  if not is_prime_det64(pr):
   raise ValueError(f"Non-prime factor {pr}")
  prod*=pr**ex
 if prod!=BLS_R-1:
  raise ValueError("BLS_R - 1 factorization mismatch")
 if(BLS_R-1)%HEADLINE_D!=0:
  raise ValueError("HEADLINE_D does not divide r - 1")
 if math.gcd(HEADLINE_K*HEADLINE_N1,HEADLINE_N2)!=1:
  raise ValueError("gcd(12*2^30, N2) != 1")
 if not(HEADLINE_N2<HEADLINE_P_LEN<2*HEADLINE_N2-1):
  raise ValueError("P_len must be partial-wrap in (N2, 2*N2-1)")
 assert SURV_COLS==809384819405993
 return{
"d":HEADLINE_D,
"d_log2":round(math.log2(HEADLINE_D),6),
"d_over_12_log2":round(math.log2(HEADLINE_D//12),6),
"N":HEADLINE_N,
"P_len":HEADLINE_P_LEN,
"pad_ratio":round(HEADLINE_P_LEN/float(HEADLINE_N2),6),
"n2":HEADLINE_N2,
"surv_cols":SURV_COLS,
"d_surv":D_SURV,
"d_ins":D_INS,
"surv_frac":round(float(SURV_FRAC),6),
}
_CEN_CACHE={}
def exact_4set_census(nodes:List,edges:List[List[int]])->Dict:
 _ck=repr((nodes,edges))
 if _ck in _CEN_CACHE:return _CEN_CACHE[_ck]
 _r=_exact_4set_census_uncached(nodes,edges);_CEN_CACHE[_ck]=_r;return _r
def _exact_4set_census_uncached(nodes:List,edges:List[List[int]])->Dict:
 n_nodes=len(nodes)
 four_mult:Dict[int,int]={}
 deg=[0]*n_nodes
 p2_cum=0
 step_c1,step_c2,step_c3,step_shr,step_self=[],[],[],[],[]
 for m,(u,v) in enumerate(edges):
  c1=sum(1 for k in four_mult.values() if k==1)
  c2=sum(1 for k in four_mult.values() if k==2)
  c3=sum(1 for k in four_mult.values() if k==3)
  step_c1.append(c1);step_c2.append(c2);step_c3.append(c3)
  step_shr.append(Fraction(p2_cum,2))
  step_self.append(Fraction(m*(HEADLINE_D-2),4*HEADLINE_D))
  p2_cum+=deg[u]+deg[v]
  deg[u]+=1;deg[v]+=1
  edge_set=set((min(a,b),max(a,b)) for a,b in edges[:m+1])
  uvm=(1 << u)|(1 << v)
  for i in range(m):
   u2,v2=edges[i]
   if not(uvm&((1 << u2)|(1 << v2))):
    f4=uvm|(1 << u2)|(1 << v2)
    a0,a1,a2,a3=[b for b in range(n_nodes) if(f4 >> b)&1]
    mc=sum(
1 for pA,pB in(((a0,a1),(a2,a3)),((a0,a2),(a1,a3)),((a0,a3),(a1,a2)))
if pA in edge_set and pB in edge_set
)
    four_mult[f4]=mc
 c1_e=sum(1 for k in four_mult.values() if k==1)
 c2_e=sum(1 for k in four_mult.values() if k==2)
 c3_e=sum(1 for k in four_mult.values() if k==3)
 k4_list=sorted([[b for b in range(n_nodes) if(f4 >> b)&1] for f4,mc in four_mult.items() if mc==3])
 step_c1.append(c1_e);step_c2.append(c2_e);step_c3.append(c3_e)
 step_shr.append(Fraction(p2_cum,2))
 step_self.append(Fraction(len(edges)*(HEADLINE_D-2),4*HEADLINE_D))
 _p4s,_p3s,s4_d,s3_d=set(),set(),0,0
 _r4,_r3=set(),set()
 for _m,(_u,_v) in enumerate(edges):
  for _i in range(_m):
   _u2,_v2=edges[_i];_ss={_u,_v,_u2,_v2}
   if len(_ss)==4:
    _f4=tuple(sorted(_ss))
    if _f4 not in _r4:
     _r4.add(_f4);_pts=[nodes[_x][1] for _x in _f4];_g=0
     for _a,_b in _pts:_g=math.gcd(_g,math.gcd(abs(_a),abs(_b)))
     _pf=tuple(sorted((_a//_g,_b//_g) for _a,_b in _pts))
     if _pf in _p4s:s4_d+=1
     else:_p4s.add(_pf)
   elif len(_ss)==3:
    _f3=tuple(sorted(_ss))
    if _f3 not in _r3:
     _r3.add(_f3);_pts=[nodes[_x][1] for _x in _f3];_g=0
     for _a,_b in _pts:_g=math.gcd(_g,math.gcd(abs(_a),abs(_b)))
     _pf=tuple(sorted((_a//_g,_b//_g) for _a,_b in _pts))
     if _pf in _p3s:s3_d+=1
     else:_p3s.add(_pf)
 if len(nodes)==14:assert s4_d==0 and s3_d==0,f"Projective scaled-set dup: s4={s4_d}, s3={s3_d}"
 return{
"step_c1":step_c1,"step_c2":step_c2,"step_c3":step_c3,
"step_shr":step_shr,"step_self":step_self,
"end_c1_c2_c3":[c1_e,c2_e,c3_e],
"k4_3matching_4sets":k4_list,"scaled_4set_dups":s4_d,"scaled_3set_dups":s3_d,
}
_DAG_CERT_CACHE:Dict={}
def verify_dag_algebra_cert(
edges_dir:Optional[List[List[int]]]=None,
nodes_arg:Optional[List]=None,
dag_name:str="L24_SZD1_M33_1MUL_CORE",
)->Dict:
 nodes=L24_DAG_NODES if nodes_arg is None else nodes_arg
 edges=L24_EDGES_PRIMARY if edges_dir is None else edges_dir
 _ck=(dag_name,tuple(tuple(e) for e in edges),tuple((n[0],tuple(n[1]),n[2],tuple(n[3])) for n in nodes))
 if _ck in _DAG_CERT_CACHE:
  return _DAG_CERT_CACHE[_ck]
 for nid,pt,ct,pars in nodes:
  if ct=="sqr":
   p0=nodes[pars[0]][1]
   if pt!=[2*p0[0],2*p0[1]]:
    raise ValueError(f"Bad sqr parentage on node {nid}")
  elif ct=="mul":
   p0,p1=nodes[pars[0]][1],nodes[pars[1]][1]
   if pt!=[p0[0]+p1[0],p0[1]+p1[1]]:
    raise ValueError(f"Bad mul parentage on node {nid}")
 sigs=set()
 for u,v in edges:
  u1,v1=nodes[u][1]
  u2,v2=nodes[v][1]
  det=u1*v2-u2*v1
  if det==0:
   raise ValueError(f"Zero determinant edge {(u, v)}")
  g=math.gcd(math.gcd(abs(u1),abs(v1)),math.gcd(abs(u2),abs(v2)))
  s=(u1//g,v1//g,u2//g,v2//g)
  s_rev=(u2//g,v2//g,u1//g,v1//g)
  sig=min(s,s_rev)
  if sig in sigs:
   raise ValueError(f"Parallel shift ratio collision on edge {(u, v)}")
  sigs.add(sig)
 def _is_1param_od_trivial(p1,q1,p2,q2):
  for s0 in(1,-1):
   for s1 in(1,-1):
    for(a1,b1),(c1,d1) in((p1,q1),(q1,p1)):
     a2,b2=p2
     c2,d2=q2
     if(a1*c2==s0*a2*c1) and(b1*d2==s0*b2*d1) and(a1*d2+b1*c2==s0*(a2*d1+b2*c1)):
      return True
    for(a1,b1),(c1,d1) in((p1,q1),(q1,p1)):
     a2,b2=p2
     c2,d2=q2
     if(a1*c2==s0*a2*c1) and(b1*d2==s0*b2*d1) and(a1*d2+b1*c2==s0*s1*(a2*d1+b2*c1)):
      return True
  r_chk=97644062881
  g24=pow(7,(r_chk-1)//24,r_chk)
  w24s={pow(g24,k,r_chk) for k in range(24)}
  for a_s in(1234567,89101112,31415926):
   v1=((p1[0]+p1[1]*a_s)*pow((q1[0]+q1[1]*a_s)%r_chk,-1,r_chk))%r_chk
   v2=((p2[0]+p2[1]*a_s)*pow((q2[0]+q2[1]*a_s)%r_chk,-1,r_chk))%r_chk
   if v2==0 or(v1*pow(v2,-1,r_chk))%r_chk not in w24s:
    return False
  return True
 for i_e in range(len(edges)):
  u1_i,v1_i=edges[i_e]
  p1,q1=nodes[u1_i][1],nodes[v1_i][1]
  for j_e in range(i_e+1,len(edges)):
   u2_i,v2_i=edges[j_e]
   p2,q2=nodes[u2_i][1],nodes[v2_i][1]
   if _is_1param_od_trivial(p1,q1,p2,q2):
    raise ValueError(f"1-param O(d) trivial ratio collision between edges {i_e}:{edges[i_e]} and {j_e}:{edges[j_e]}")
 r_tr=144955146241
 assert is_prime_det64(r_tr) and(r_tr-1)%120==0
 g_tr=2
 while True:
  w120=pow(g_tr,(r_tr-1)//120,r_tr)
  if pow(w120,60,r_tr)==r_tr-1 and pow(w120,40,r_tr)!=1 and pow(w120,24,r_tr)!=1:
   break
  g_tr+=1
 triv_counts:Dict[int,Tuple[int,int]]={}
 for k_ord in(2,6,12,24,60):
  wk=pow(w120,120//k_ord,r_tr)
  ws=[pow(wk,j,r_tr) for j in range(k_ord)]
  by_rep:Dict[Tuple[int,int],List[Tuple[int,int]]]={}
  for ei,(eu,ev) in enumerate(edges):
   (au,bu),(av,bv)=nodes[eu][1],nodes[ev][1]
   for jw,wv in enumerate(ws):
    av_r,bv_r=(wv*au+av)%r_tr,(wv*bu+bv)%r_tr
    if av_r==0 and bv_r==0:
     continue
    rep=min(((cv*av_r)%r_tr,(cv*bv_r)%r_tr) for cv in ws)
    by_rep.setdefault(rep,[]).append((ei,jw))
  n_col,pset=0,set()
  for lst in by_rep.values():
   for a_i in range(len(lst)):
    e1=lst[a_i][0]
    for b_i in range(a_i+1,len(lst)):
     e2=lst[b_i][0]
     if e1!=e2:
      n_col+=1
      pset.add((min(e1,e2),max(e1,e2)))
  triv_counts[k_ord]=(n_col,len(pset))
 cen=exact_4set_census(nodes,edges)
 if dag_name=="L24_SZD1_M33_1MUL_CORE":
  assert cen["end_c1_c2_c3"]==[243,56,5],f"Unexpected L24 4-set census: {cen['end_c1_c2_c3']}"
  assert triv_counts[2]==(L24_TRIV_MU2_COLLS,L24_TRIV_MU2_COLLS)
  assert triv_counts[6]==triv_counts[12]==triv_counts[24]==triv_counts[60]==(L24_TRIV_MU6_COLLS,L24_TRIV_MU6_PAIRS)
 elif dag_name=="V65_CRT10_DEEP_V15":
  assert cen["end_c1_c2_c3"]==[437,94,4],f"Unexpected V65 4-set census: {cen['end_c1_c2_c3']}"
  assert triv_counts[2]==triv_counts[6]==triv_counts[24]==triv_counts[60]==(0,0)
 both=sorted({u for u,_ in edges}&{v for _,v in edges})
 _res={
"dag_name":dag_name,
"n_edges_g1":len(edges),
"n_verts_active":len({x for e in edges for x in e}),
"n_verts_anc":len(nodes),
"both_set":both,
"n_both":len(both),
"end_c1_c2_c3":cen["end_c1_c2_c3"],
"k4_3matching_4sets":cen["k4_3matching_4sets"],
"p3_triple_conservative":str(P3_TRIPLE),
"p_lsh_surv_exact":str(P_LSH_SURV),
"all_nonzero_det":True,
"zero_parallel_shift_collisions":True,
"all_dag_parentages_exact":True,
"zero_1param_od_collisions":True,"zero_scaled_4set_and_3set_dups":True,"scaled_4set_dups":cen["scaled_4set_dups"],"scaled_3set_dups":cen["scaled_3set_dups"],
"mu2_pointwise_triv_colls":triv_counts[2][0],
"mu6_mu60_pointwise_triv_colls":triv_counts[60][0],
"mu6_mu60_pointwise_triv_pairs":triv_counts[60][1],
}
 _DAG_CERT_CACHE[_ck]=_res
 return _res
def verify_zero_kc_v55_jensen_and_seq_ds()->Dict:
 q_vals=[Fraction(1,3),Fraction(2,3),Fraction(2,3)]
 eq=sum(q_vals)/len(q_vals)
 eq2=sum(q*q for q in q_vals)/len(q_vals)
 assert eq*eq==Fraction(25,81) and eq2==Fraction(27,81) and eq2>eq*eq
 lam1=Fraction(D_SURV*D_SURV*HEADLINE_D,BLS_R)*P_LSH_SURV
 seq_miss=Fraction(1)
 k_max=16
 for i in range(1,k_max):
  p_Si=Fraction(i*D_SURV*HEADLINE_D,BLS_R)*P_LSH_SURV
  mu_i=Fraction(i)*lam1
  p_hit_i=_dawson_sankoff_hit_lb_exact(mu_i,(mu_i*mu_i-Fraction(D_SURV)*p_Si*p_Si)/(P_LSH_SURV*P_LSH_SURV))
  seq_miss*=(Fraction(1)-p_hit_i)
 mu_tot=float(Fraction(k_max*(k_max-1)//2)*lam1)
 eta_rig_k16=-math.log(float(seq_miss))/mu_tot
 assert eta_rig_k16>=0.98
 assert P_LSH_SURV>=Fraction(489,490)
 return{
"kc_v55_jensen_refuted":True,
"jensen_gap":"27/81 > 25/81",
"seq_disjoint_ds_eta_rig_k16":round(eta_rig_k16,4),
"cheb_1d_p_lsh_surv_lb":str(P_LSH_SURV),
}
def certify_aux_power_negative_bounds(n_aux:int,claim_score:float)->Dict:
 r_minus_1_best_d=1 << 20
 cheon_rm1_bits=math.log2(math.sqrt(BLS_R/r_minus_1_best_d)+math.sqrt(r_minus_1_best_d))
 assert(BLS_R+1)%(2*242243)==0
 cheon_rp1_bits=math.log2(math.sqrt(BLS_R/484486)+math.sqrt(484486))
 assert cheon_rm1_bits>claim_score+29.0 and cheon_rp1_bits>claim_score+29.0
 return{
"n_aux":n_aux,
"cheon_r_minus_1_lb_bits":round(cheon_rm1_bits,4),
"cheon_r_plus_1_lb_bits":round(cheon_rp1_bits,4),
"margin_vs_claim_bits":round(min(cheon_rm1_bits,cheon_rp1_bits)-claim_score,4),
}
def _assert_cheb_exact()->None:
 _step=HEADLINE_CRT_STEP
 _pi10=1
 for _c in V76_CRT10_18X_C_LIST:
  _pi10*=(_c*_step+1)
 _sig2_cs_num=4*HEADLINE_D*((BLS_P+(1 << 336))**2)*(1 << 384)
 _sig2_cs_den=144*(_pi10**2)
 _W=1 <<(192-LSH_B_KEY)
 _g_eff=(1 << LSH_GUARD_BITS_192)-18
 _miss_net=Fraction(1)-P_LSH_SURV-Fraction(1,1 << 156)
 assert _g_eff>0 and _miss_net>0,"Invalid Hinge-Q2 params!"
 assert _miss_net.denominator*_sig2_cs_num<_miss_net.numerator*_sig2_cs_den*(4*_W*_g_eff),"Exact 2x-sig2 Hinge-Q2 bound failed!"
 assert P_LSH_SURV>=Fraction(489,490),"P_LSH_SURV < 489/490!"
_assert_cheb_exact()
