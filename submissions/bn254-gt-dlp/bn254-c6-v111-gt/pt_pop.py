AG='rows_slow'
AH='rows_fast'
AI='pair_init'
AJ='accounting'
AK='bound_ok'
AL='glue_executed'
AM='fallback'
AN='nodes_with_N_lt_E'
AO='kernel_gate'
AP='caught'
AQ='build_mean'
AR='excess_mean'
AS='pt_mb_build'
AT='pt_m3x_build'
AU='pt_wheel_static'
AV='CHK_K1'
AW='pt_e3_build'
AX='pt_p2_build'
AY='pt_rec_build'
AZ='pt_orbit_build'
Aa='.Lpp_rt'
Ab='old_price_mismatch'
AE='cert_ops'
A1='cert'
A2='EBITS'
A3='ret'
A4='global_init'
A5='pt_tb_build'
A6='empty_init'
A7='orbit_check'
A8='pt_build_dir'
A9='pt_bms_build'
AA='row_ok'
AB='row_check'
AC='excess_ok'
AD='isqrt'
A0='cmp'
z=isinstance
AF=sorted
w='entry_m2'
v='entry'
u='PBITS'
k='build_dir'
s='gate_fail'
r='NF'
o='stress'
p='div'
q='mul'
n='neg'
m='_x'
l='p_lat'
t=all
y=int
h='entry_m0'
g='entry_m1'
d='shift'
f='bands'
e='overall'
c=abs
b=min
a='entry_go'
W='bound'
S=enumerate
T=zip
R='add'
V='pin_regs'
L='ok'
K=1.
U='orbit_build'
Q=None
J=bool
A=.0
G=max
F=range
E=sum
D=len
C=dict
B=round
import random,lzma,base64
from math import isqrt,log,log2,exp,sqrt,erfc,ceil
import v20_lat_b2 as I,pt_verify as P
Z=3.78
Ak=b'\'wdz+tQ4GG|EjS)er.xTmd_!!!i{^dfPB^(j>omu)@Ytu\'#^+$J8zBmHKDS#p~a^#Sp7?%Z8_|L-YR<US5K"\'F>R<QOG\\@OmoyhCbCSPfP\\{Xfft\\ks",[#9y8\'lS0QAi&>v$%bF"_fa.(|O8]~\'E98O0MlEH&~;lL<z+3I*e/!?yh+2i]2gIlTMz6`Eetn/!lOgJ\'Df`OwQo)J\'6$:KFJv|dozZ*n.*nAlL{uK7.#uMa~^+|+b%q0\'omaJr{J[E;%tF\'z0~>]1ZiDd>O]qD*CnUrU|\\Dl3pD[?iNk5e++bVQf55u,nT.Fp[mG+Q_P71KW,]bTO5H8enpF*B3A+3"^4%,Gn;h_veP.6/iZqqG`,Gq3M$P+Ks#rDd.ZK!Vf71<]SjGaBa3<fxa2n<oQuM:Z9B1@o,H:e.12Ho>4cz&3wkz5O|s>F~beI=M_8>E^;Zy\'Sqeu&\':N]F/mX$[Q<mgQtl*6PL5@WJ]f?Z#h)?(7jM9j(Sm&QIfl7zCSZ8KVhY%Z%YD[[\'$\'*2F.Sy6#LW\'SBoLl496-(61*>gRLi"yyYUW{|o:8l>;6Nq9oJH\\c2!.s~ddJiXv\'R4w|xTi*y0"e.,*5]aLX-u2[\\5SI7%oUTAwIp|DZB<W\'#4,_6<`DNoIZv2$-]Y%u1Fy~*0G-K~Qert{yh|f~b/)Iu<6X"*_rq/l)<(eW#Z@94h\\f$\\Iu>(<\\#l%<.\\\\d~=LMO,3/P"Ld3]nFlg0"xEzpUp]Gaf<V2hRn5r9E@zRy>c;(M+VU]>k:y\\W+],BY6+.)a5+v{/PcOK:p)p{I5qrXzS1u~!}T>X1KyG*_|1moG1W*`HC+,pZAx@XH507JgBrlnUHKnc3ZWO}oSOR>1BiEB%-ZBl6.ry2#Q,l)I-y0[J]LPe(0c1kfYy2:dk;sx(&kxN<zwfwk~da?a9_:j6B&>at&)sGR3/8CLUovy6L{!\',X3MVk*@CP:IkT>`XtJjZ+\\5vMd;Hp7.8LB7jzQUf{U"J{;Bk2Np,na;ILa*B*}9rz[M@38-jY(k-;u\'|<4W&8ayD^JxCm;x\\sjH.n|@825[0@WXJH8N\'1A`H{UW]&_P_>uKY:y7S|_%Pj`2R8*>z,B&YL)lyKq8`a056?$I{9|=5sDGSzh/\'Hps?nR2q&Z`m#](H9M?^meeU%i&jTF/mjvDN$OzkXNLk,\\4V6?y]@o]`[W7Lr4(7E#^\\Mlr\'Y%&S[p/:,CZW,&h`tIp5`i5L`d$s/d`d(8zB=#,+?Ux\\`wYC#`bmCT1nb>|u:\'p.wf>GsAT4;FTPu^+@+J!f\\zQ,Wr5x<L0VH^AGC/Rkp%A,4=I5#+62r~J|JwdbIq6#n^fa}L3[w>p-8#;l)iVnkje!_,`.|y3r^l\'aO8ja`[?fVGD[@Q0W,7hK`{oe1o~0{be=-JK[m&/w\'7C4V=pO;-8CGcT4NImU4N\'NcSV,p>.3M2%;Kc%F&f(DQQ7,5Ux7s`0skxCJj?ZEqoR%L%"+QV{:G&|+27e"(RT7/Pw=XQRs%A.\\%ys?O~4JJNjY<u/K%Qlosu7PC@$Zt$F<xB&HE=ki66k3Vi?o+Z]5Ce<<KUfWnflsu$<pu|,qO[!Wvi4\'T0%mubsiRPrGn@za-/6IYDm}OCud+xMU^U7wIXWUr8e!yJWNq9^n<d#l4urY_)8.4J(\'is;`"98v%RjywYG%+y=fcA"OsA*Wd*$.6fSt3!,g.%<StM|+6$DVl\'c5Ol3~QlY+N7|Y>q6*IG\'?64xMx^V[eSN>!-}N1L\\r2@iCH)npV!Ny/NAg+?"G6c+<y4OSOG5X,r\\@R"0VApwI\'~0/87CHI`RWKd&eu?,W`jy@[^cX=\\VwUW"f/Rol6/kYx)xNX9%IA"o]!5vYL&8k{#bLtvz*tGT<@tPqODV`?lb^JWJHUgL1R;ckmx!u\'WAIRNlIKu)6X;/V~i#Mtgkhff$E3aA8kO?>eU{?=Zqs}A@?pF:r\'p))GxJOe<XTeD=2yF({bhWaYlEgp=(6!]9\\,EngQgVQ%]bEKmH5Q|e8ji#9~0&(?\'*dVcBAWZfL{^k:oDFRaw7z-!PX9LQoJKH+2(N1kEj/lMiEV-h\'-,aW`TeP@:ntHU@3p0~r?UEU*AdC@I9y#h6RN8?xP1AaLZ|UcOq[x#9hpwHQjz5aj"@K3wCWTAf3;k:_P![v<tE$FSm$.[X/:egVAUeU3Rp7ppxLD}`v3Vn!GY[lQ_QS6a\\tnvdn+VS+M0.M~cXTELDiE+7&M,WJ4NDrKMgX;hZ*r6hGp:/mqKKiGo#H^?DmIC2?Tk37-\'%vWLq9i]9!~~fHN?~T37,lH`.uYsD@\'i>kh`!>-}/,1nXeJm0`\\V<j8ynuA4d3u1q_G<t$,eRis&@RWXJS<\\"%oe\'@GS1awmpd!94}*#4-$ls)!<+8G;J?%(=L:BX/Mv\'t"vkp\\uvF"&#EB>Q7`l3Ee)SxlE6>kd3S>-OcNHUj2zhAJ`N.bh6_")H]p9uy3)k,5=Qjv$97p{JKk6nWkSDu|0fj(e|GiP),])teUL(,/1q%bAyqh#iLe&|/^SBdE8.ejeR;4*s|_}B.vJD2<:!3~h0uM~MM*DD]&2bc(Q1bWE2\\Z"B~`d&pRnyi,Wv4?3(/we2Oe~1rXVSt_,aj^-GYvH+h]ywwnl~QZ/S@jlE,0s({R{)F]36`v@vPU9q\\ZrSVEE%{}Acj3JwB{1Rba1GVX8MPkm"w\\Vgs2xGk[V}Y4{7Ue@|J}Iisdti{QFJaL2luvQSx=:L,G"l=*v}S]S,Nbeubfow2L8Dp1WY?)3CCIH}-NnJJ,i|b*-+4Ui+=&xpNA<(j`B#`YJmT1>EFK"e95Dv|BKW"_fD<RgX-8II-R[mQae:"#QfMhF(@25D_[\\`"Jtr0)_=})WTQmZ(@J]O!gGBSI),6E0mb1;tpl.$\\GFww&F}Q~o=]6::--=Y,"L/Y\';W#e*<Ks:ZlQE:#W)+|;6Y3,^C0+[Z(An~wdym7Ms`[)WFwH@r<X=abvfSe_XLwY@Fw)]HMv+WcW&cs1W=[!oAkf,.gK:h++>6he{:1Qp9>b6(EZbn*S]Wm37i=E1^vGiAN,9?]N)[^c4cL{1%vdD%-r[,zPr\\Ed4NLYC38PDbVkT>!!%NLU77B6fb7daAtLJ3|r2Y;5I=hI&X`wv%!S-&_dI>4AStU+-wPR:bj/7K,BvT[&&,}AVgs)vk!ra3]uUTup\\%v,3)wHVu-R(cI\'\'#f^(2D]v10"\'-A}wtN}RlaMqSe\\pXf}D3#+:V\\9cNEeyP:S}T,{+y!w\';qLoq$iovgEqu1)K\\z.@1fbT*E-b8>4Y=}h,biVFbBO1cX3lN]??ATt{W6r=v~_PHp`I}\'EL`DpXsC7xp@t-c]]nZF"%hd)t,T@~Q9HJ-%vAs3>pu`*ks+eFqH:AUO&8!8,P6>`K\'ku"<5(%84\'jx`UfKi"dj-;9R]91qQ,:lafE6?,q:R[=;YG8Z+.WN-E8uY\\Q8awIdkx7NPu*kM[GA$k\'q\'}O{{9r-_c+jKw&Ic;)0g6aj>ES:.>\\-SiN=`ZTt8Jo_Qx##;UPARV}-/u%cA-_jL1w"KKd_)$Fc%#g<fACyyk=ycKQnVI{5@uNihN})MQOH=s~WYy/j\\@C<*i\'\'\\YcUO&LZxe@\\]b-=E@>p/MiuLcp_N@p"Tno#XoqcL5(4!02R/d]f)8[8;!t+?|1=IPJZz7b(GIi`I}CrUZpm4mOk$F*\'V\\#h(Vg,n"qGKB"]m0xut%8?{1On-\'SXlmOV\\]kFO(34Ai@t8)ZmynKYG>Uge\'Kx>j^5]Bnum&;ChxfCY^VkvCEU.i%bjwEom6ge_%>m6cg7N6jfC4B(XyaEUg#}h@{5|]@R5tmI@jhcn(|Q<Is0n8RvK,W6c|<|)c}M4]uplwjP\\Oh<^b.y~}mC!I82Xp\\LwN2j;cYOPe(%eH)H(/.$~+/hD*5n-o)K<TxZ~@Mm)N"E[\'zyw;25`bt&7f28g#e6H|}t-r,as@vvxlDKV|go\\\'-WJvGH(\':je^aGm2z">\'vqpNTaUPzfk,14@dwKpvUBH#3]:>)2.fC[&{)bZ0zegC5|5uBh(QgD0Z=8@^/XcPoIKXEA\'*ZFk1@D_sP)o2&\'E/JYS^le8g)i-s4,TRwyutM\\X;!}yv\'|6=>Wf75.7&0`C(sUZRRVm;|S:.5/\\=9\\mc}p+[LL093xxP8p?nn*9XMj6M><r-km\'`[Xvt|FkSc3aTJKV"2/KYM#Zd5.R\\#6_+7Oe%Gq,"@kL/U[X=-&$B);]ta_IrGl^#nc9j}b@idh3)vj2ihjm#(8X6_sj4gz)!nM!!a)4ng7u%y!,?I?Z=bch*bmxUHeRQ)e\'kMATkAzUKf4p$\'G+2v<tRLQW@&qq1D,vPN3S`9oeYcA0hu.6Z\'$:;f4!7/=$"ZM,@UWrp*X0b[Nu;Or|7L{=1B#YoGJpZ"g.?ZQnPEQ*d}|,>&a^J[bgXeH#cqe68TG,=Q&}VaI=nA&Ec6|X<B$l^X9\\Fq]j4*:7IQ:WI:x8i,Ud(RkK]!C=39fD:BnJj}%M2K30S;g@FXa$jkVSOHyf)ZCsW?.n]J(A/P=g2IH}[dl}g!(}nKk*fddx"QMX[}r7U+{~ltPmYFSl-{3PmH}8:\')Qw-_vhTJt)W<mp_*O|(NGnI\\"}&Gk)g}Zw84Qjh(u^,."Dv*A1g3@7QW4pzd^3C?+||{0p++-pP;NCQR5tIBxM/iE-H"8COkRU+pSPA77\\$W2W"5G2s5x/xrx1O8OOrsH-A&va<KV.HhE=;F(]2|O3T1;RB^sX~FI(T@b,snpEOCe]^2Iop-dQ59+HWlGee,KF1L%x%2\'WL/zb(R8q3g_QgHsTQA&<.q(Kzt-rRn50\\oa6S[upUz=t+RJ-dt,pl1QWFMwjfhsfr1HgQ[O"(,{L8{)BkmqZDuTw55Q:QWw&=ORRK?]S%9r`F2QO9D9ll>lQE!3<7Km|9{^T5(9\\=Dzip*TV&LEYvu(HY}F6=An1vv>kt+&-tk}L`@eM.V<zN`2"]3JTwy7"!{e\\z*2uhDzc8*AR1Si%2g9X^]Pz3pvF6@>>+g5=;K\\7v_5GT{1)<P-_9`LpaR;^kqomv*>DsfQO[@tc+IA6@})/7gSJ>a}bHRIZxtz&WU,uv~59/YGS4M?{7MiT4h}_^Om*/}Ta.nBKMJY@l{xY=lcS#/d]$7>Hf_g6=r4kK"7JS*}euvv.I[l1)=aB=lzl\\\',t$ePf|^HdN5}blVWc,J1Z)F](1^Lt\'*!c8mBC4.*[(J()gjw(\')&_VANN6%w-TO.-5@%XN%J~[O(=^zl*:2fos;1$~pg17*\'I%w#tO2QWctds>|]!adH@1"\\!r_~mmII#TNfE-d-pD8|)@+~0h1C&(c~rh9&JQ^Y2~?V5@)t<#SkEU8`RcK$\\d"HQKG`]cOsS[m?|&^stA9ij`U{_oclW]O\\a#fw~>w^Q<Az:GbeR86Hl!@;b)Vm%JlZ0jBW)f[\\nxy-7DX8~cx<O0b|\'UN`j07{.Ic\\0a:7(x"%db?MH|v6bcza)26E*|{bpH;>`*Ru}aI,YG_xYCgi*~W+9[<:)^49/&BS(;tTav+aw`L;DQL[_8!/\'XivBx+n6~Z9o5)SB3@KsDRI{a\'b6.bmgE-Xd,vrWznC>F_odG|$d~$"R&U-&(COw>0\\nqk3zsbjR/Vo5}6qZGG\'y3LG-#O)Y`R?r`z~TI/1-Ww^xquD/j;4MHd$)H,FPi7!G|FBCZFh3$UE$O"EEb+!Lkj##h.OBF<28`B8rKeSopvd>7dB|aZ\\vzuieR#4`h76A\\GW|?$pL.A)mf#?XP#:{(jX/9B@4C#33&*C`x?1nW\\fB~,LC:ga%F\\;<MD(^M[3\'_,XX6x@Rp%\')7mdzsMc_E<A`NZ4d!wnq]P2<sZTX|o;M=*.|`0tT7.5^4$Ye>joXXOW@C,CnRx%gO];X$dJ$WS!+m|-*xNN_sLPHgw<i=oefb61.x\\4M`L@K5?WZF1uf}j\\GKb\'%HZCR&O[jnI\\^S8k@M%i`KMx6,ax<Bkgp<TOI.\\_.lAsGWHu5i]M;hQBgD}oo*[kgmA[~y+T/r[fsnO~|V6G`LRO6;MP&@8dE>SH[D*hu~szPR{p0<T/]G(s~\'4,d3cv,{Aw9]M4k7xDz/j2xj|tsBufpD/y)Xg2F&#%kNnlu6:qdKFE"OS8q%wS~DcgIX]|__:dWnq_{<3TD,b.|-?V\\"YTL#Xfaz_c#F)ThCy^+e#-IBE*!9i_L\'_@LxlNu=]A!dRzc\\f95_/u9&jsLf&cS?}4t<NuO>D&~E*NM-">10v@EJDhGnz}\'_D:As,7n8~)=Tb3\'jZl7lU?h?<QSY05]aF&hbcB/!!0$d]e.s/mwP(ZQ5\\?O;STmtdoEoX*^hkR,M7Yxij;>E!Li/Yf[jLGbf+Gm7&O7rK_<Q)W-"JKqO]=;&p)EwL;f[NXCY~FRu]:OkuO\\lOy&p]3Q|@-j}%c[ByauEbxO)9Hnn%Xp#fd6fGti,.];|W5*x=<}cYJp\'mvrV^xo_6+0RNONdMn3~8!:[g$4/?S~IFc$YJgl`%\\zqXuVqj;E,H`8-mDBGQ-6$aL)b#~{p4KHW(X/2E!N8*u!5X?JvO/Rg_7a+1\'@Z5&Az1,!@8\'.Ehq54eNc~\'}^fXy/W]S3\'|G@p$F[mXo5t%ycFSVj)u~+?nhAGG8MA7O`PmR\\n)fXkgLRX"*b](U(J0+=&BUr4*?Xefm0O6G1Z3R?En;o/<6q_f]<\\J[Q6wY_?lR&EQ?V9g\\>7%l*(O^?=|9BHo4*0XGqlgkSI<l.uupOXMr{xpVcr2XYLGP`~$36AxCUAPCMiV@M1ZGd`)y$p,KMM5X7MVYi(f6DIp6DoGGuOHMngC#(f_Dev^p\'1$vv|PJz[ts>.V7vhT}eoHAE%\\B!mYw5+}?)e*#\\aB=N%\\/Vuk_:d\\+0crm*FaisCH;_-n$G{gEol2AC,!FEUqcQ9X+_Pu_KD27<c]MEArFV=0NAoT|C?6ikS3uXeH-E]3?Yl*+/{e)VP08mz|~9J&PHnQZ6dK>ik>NP#i`v|TsFC7\'Sg&7?[m/DIi!|?1Wz,jhjDAd#h^{Z*fi_eN$Z<Bj<Q-E&Ae2o#K<L*Q(~8G9zb;V\'4,1i/6nt^Ea-E<;4Jdf.e{8B}NskROR?+2STMVvU!Up8wkRB01|vb9*,d~y4Hx0R(C~.sr&n2$5,Vvq$GWYU\'R5t=fAi`JO7P<;Wmw0`Mm+[*%OQyrB#!;uBUIcIQw@z0WonA7HJ".b]s{6EPu\\Hy-"O""#~)w=EI'
def Ac(st,dr):return Ad(st,[[(A*B,A)for(A,B)in A]for A in dr])
def Ad(st,dr):
	I=G=A;J=[]
	for((P,Q),F)in T(st,dr):B=D(F);C=P*(B-K)/(Q-K);J.append(C);I+=C*E(A for(A,B)in F)/B;G+=C*E(A for(B,A)in F)/B
	if G<=0:return A,A
	L=I/G;M=A
	for(C,F)in T(J,dr):B=D(F);N=[A-L*B for(A,B)in F];H=E(N)/B;O=C*C/(B-2.);M+=(C*C+O)*(E((A-H)**2 for A in N)/(B-1)/B)+O*H*H
	return L,sqrt(M)/G
def N(p):return y((log2(p)-I.M.OP[l])//1.5)
def Al(O,rg):
	D=[0]*12;G=1<<38;J=A
	for H in F(11,2,-1):
		B=P.pt_ch(O,D,H,G)
		if not B:return
		I=[(A+K)**((H-3)/2.)for(B,A)in B];L=E(I);N=rg.random()*L;M=A;C=0
		for(C,Q)in S(I):
			M+=Q
			if N<M:break
		J+=log(I[C]/L);D[H]=B[C][0];G=B[C][1]
	return P.pt_node_data(O,D,G),J
def An(O,x):
	C,A,Z=O['d'],O['lam'],O['T'];D,G,B=C[1],C[2],C[3];H=(P.Fr(Z)-E(P.Fr((C[B+1]*x[B]+E(A[C][B]*x[C]for C in F(B+1,12)))**2,C[B]*C[B+1])for B in F(3,12)))*(D*G*B)//1
	if H<0:return 0,0,0
	H=y(H);I=E(A[B][2]*x[B]for B in F(3,12));M=isqrt(H//D);N=Q=R=0
	for J in F(-((I+M)//B),(M-I)//B+1):
		K=H-(B*J+I)**2*D
		if K<0:continue
		L=A[2][1]*J+E(A[B][1]*x[B]for B in F(3,12));S=isqrt(K//B);T=0
		for U in F(-((L+S)//G),(S-L)//G+1):
			V=K-(G*U+L)**2*B
			if V<0:continue
			W=A[1][0]*U+A[2][0]*J+E(A[B][0]*x[B]for B in F(3,12));X=isqrt(V//(G*B));Y=(X-W)//D+1+(W+X)//D
			if Y>0:N+=Y;Q+=1;T=1
		R+=T
	return N,Q,R
def Ao(O,nd,kv):
	A=P.pt_cands(O,nd);B=C=0
	for(H,I,J,K,F)in A:C+=G(1,D(P.pt_pieces(F,kv)));B+=E(B-A+1 for(C,A,B)in F)
	return D(A),C,B
def Ap(o,n,seed,kv):
	D=P.pt_orb(o,0);L=random.Random(seed);B=[A]*6;G=H=0
	for T in F(n):
		I=Al(D,L)
		if I is Q:continue
		J,M=I;E,N,O=An(D,J['x']);R,S,K=Ao(D,J,kv);C=exp(-M)/n;G+=1;H+=K<E;B[0]+=C*S;B[1]+=C*N;B[2]+=C*R;B[3]+=C*O;B[4]+=C*(K-E);B[5]+=C*E
	return B,G,H
x=('rows','PT_ROWS',K),('cands','PT_CANDS',K),('extra','PT_EXTRA',A)
def Aq(st,orbs,hb,kv,n=6):
	v=I.HT_NEW;o=[(A,B)for(A,B,C)in st];G=[];W=X=0;p=I.M.C_LAT_APPLY
	for(Y,a)in S(orbs):H,J=divmod(Y,I.HT_K);T,U=st[H][2][J][0],st[H][2][J][1];assert T==a[0];K,q,r=Ap(a,n,hb*10007+Y*31+1,kv);W+=q;X+=r;G.append((N(T),K,(U,U,U*((8.+I.EMIT8_FLUSH_AMORT if T>=I.EMIT8_P_MIN else 9.015)+p))))
	L=C(n_per_orbit=n,nodes=W,nodes_with_N_lt_E=X,z=Z,bands={},overall={},zero_total_draws=E(1 for(B,A,B)in G if b(A[1],A[3],A[5])<=0));s=AF({A for(A,B,B)in G})
	for(M,(V,w,y))in S(x):
		for O in[Q]+s:
			c=[];d=0
			for H in F(D(st)):
				g=[]
				for J in F(I.HT_K):t,K,h=G[H*I.HT_K+J];u,i=K[2*M],K[2*M+1];j=O is Q or t==O;g.append((h[M]*u,h[M]*i)if j else(A,A));d+=j and i>0
				c.append(g)
			P,R=Ad(o,c);k=C(n=d,mean=B(P,5),se=B(R,5),bound=B(P+Z*R,5),bound_z3=B(P+3.*R,5))
			if O is Q:L[e][V]=k;L[e][V][m]=P,R
			else:L[f].setdefault(B(I.M.OP[l]+1.5*O,1),{})[V]=k
	return L
def Ae(pop,H=Q):
	H=H or I.HT_NEW;A={}
	for(D,E,M)in x:G,K=pop[e][D][m];F=G+Z*K;A[D]=C(declared=H[E],bound=B(F,5),ok=J(H[E]>=F))
	return t(A[L]for A in A.values()),A
Af=1.25
def Ag(v):return G(1,c(v).bit_length()+63>>6)
def j(op,x,y):
	A,B=Ag(x),Ag(y)
	if op in(R,n,A0,d):return 4*G(A,B)+(3 if op==n else 2)
	if op==q:return 8*A*B+4*(A+B)+4
	if op==p:return 6*A+8 if B==1 else(A-B+1)*(12*B+14)+4*(A+B)+8 if A>=B else 6
	C=(A+1)//2;return 4*C+8+(ceil(log2(64*C))+1)*(j(p,x,1<<64*C-1)+j(R,x,x)+j(d,x,0)+j(A0,x,x))
class H:
	__slots__='v',;T={}
	def __init__(A,v):A.v=v
def M(op,f):
	A=op
	def B(a,b,rev=0):
		B=a.v if z(a,H)else a;C=b.v if z(b,H)else b
		if rev:B,C=C,B
		if not(A==R and(type(b)is y and b==0 or type(a)is y and a==0)):H.T[A]=H.T.get(A,0)+j(A,B,C if A!=d else 0)
		return f(B,C)
	return B
def X(op,f,res):A=M(op,f);return lambda a,b:res(A(a,b))
Y=lambda r:H(r)
H.__add__=X(R,lambda x,y:x+y,Y)
H.__radd__=lambda a,b:H(M(R,lambda x,y:x+y)(a,b,1))if 0 else H(M(R,lambda x,y:y+x)(a,b))
H.__sub__=X(R,lambda x,y:x-y,Y)
H.__rsub__=lambda a,b:H(M(R,lambda x,y:y-x)(a,b))
H.__mul__=X(q,lambda x,y:x*y,Y)
H.__rmul__=lambda a,b:H(M(q,lambda x,y:y*x)(a,b))
H.__floordiv__=X(p,lambda x,y:x//y,Y)
H.__rfloordiv__=lambda a,b:H(M(p,lambda x,y:y//x)(a,b))
H.__lshift__=X(d,lambda x,y:x<<y,Y)
H.__rshift__=X(d,lambda x,y:x>>y,Y)
H.__pow__=lambda a,e:H(M(q,lambda x,y:x*x)(a,a))
H.__neg__=lambda a:H(M(n,lambda x,y:-x)(a,a))
H.__abs__=lambda a:H(M(n,lambda x,y:c(x))(a,a))
for(Ar,Am)in(('lt',lambda x,y:x<y),('le',lambda x,y:x<=y),('gt',lambda x,y:x>y),('ge',lambda x,y:x>=y)):setattr(H,'__%s__'%Ar,M(A0,Am))
def As(a):H.T[AD]=H.T.get(AD,0)+j(AD,a.v,0);return H(isqrt(a.v))
def At(d,lam,T):H.T={};D=1<<64;F=P.pt_cert([H(A)for A in d],[[H(A)for A in A]for A in lam],H(T),gate=D,isq=As);G,(A,K),I=F;B=C(H.T);return ceil(E(B.values())*Af),B,(J(G),A.v if z(A,H)else A,{A:J(B)for(A,B)in I.items()})
def Au(o,chk):A=P.pt_orb(o,0);return J(A['GX'][1]<=chk and A['EK'][1]>=1<<39 and A['EK'][2]>=1<<39 and A['GW'][0]<1<<63)
def Ah(cert,orbs,chk):return[(J(A)and Au(C,chk),B)for((A,B),C)in T(cert,orbs)]
Av=100,115,120,125,127,130,140,150
O=125
def Aw():A=lzma.decompress(__import__('model_bn254_v6').b94d(Ak));return A[:4096],A[4096:]
def Ax(neff):return-log(.5*erfc(Z/sqrt(2.)))/neff
def Ay(n):A=n+K;return A*(K-K/(9.*A)+Z/(3.*sqrt(A)))**3
def Ai(d,live=Q,full=1):
	import v25_verify as A8;t,u=Aw();v=A8._ht_load(open(d+'/ht_pool.b85','rb').read());w,e=v['L'],v['runs'];A9=D(e);x=D(w);y=[(e[0][A][0],E(B[A][1]for B in e))for A in F(x)];L=[[(w[A]+2*D,E,t[256*B+8*A+C],u[256*B+8*A+C],F/1e6)for B in F(A9)for(C,(D,E,F))in S(e[B][A][2])]for A in F(x)];k=[]
	for((U,AD),z)in T(y,L):A0=D(z);AE=U*(A0-K)/(AD-K);k+=[AE*B/A/A0 for(A,B,C,D,E)in z]
	A1=E(k)**2/E(A*A for A in k);V=P.PT_GATES[P.PT_G];H=C(draws=E(D(A)for A in L),n_eff=B(A1,1),gates={},bands={},z=Z)
	def M(val,dom=Q,valx=Q):return Ac(y,[[(E/C if dom is Q or dom(C,B)else A,valx(B,D,F)if valx else val(B,D))for(C,E,B,D,F)in B]for B in L])
	AG=P.PT_GATES[P.PT_G];U=I.M;AT=U.C_LAT_LEAF
	for g in Av if full else(AG,):m=E(B>g for A in L for(C,D,B,E,F)in A);h,n=M(lambda e,o,g=g:K if e>g else A);X=Ax(A1)if m==0 else h+Z*n;R,Y=M(Q,Q,lambda e,o,u,g=g:G(o/8.-u,A)if e>g else A);H['gates'][B(g*.01,3)]=C(events=m,weighted_fraction=B(h,5),se=B(n,5),bound=B(X,5),zero_event_bound=m==0,excess_mean=B(R,5),excess_se=B(Y,5))
	AU=H['gates'][B(V*.01,3)]
	for X in AF({N(C)for B in L for(C,A,A,A,A)in B})if full else[N(2.**(I.M.OP['lx2']-1e-09))]:i=[A for B in L for A in B if N(A[0])==X];h,n=M(lambda e,o:K if e>V else A,lambda p,e,b=X:N(p)==b);H[f][B(I.M.OP[l]+1.5*X,1)]=C(draws=D(i),events=E(A[2]>V for A in i),eps_max_pct=B(G(A[2]for A in i)*.01,4),weighted_fraction=B(h,5),old_price_max=B(G(A[3]for A in i)/8.,3))
	AH=N(2.**G(H[f]));A2,A3=M(lambda e,o:o/8.,lambda p,e:N(p)>=AH);AI,AJ=M(lambda e,o:o/8.);H['old_price']=C(top_band_from_log2p=G(H[f]),top_wmean=B(A2,3),top_se=B(A3,3),top_bound=B(A2+Z*A3,3),all_wmean=B(AI,4),all_se=B(AJ,4),max_orbit=B(G(B[3]for A in L for B in A)/8.,3));A4=[C/8. for A in L for(D,E,B,C,F)in A if B>O];A5=[C for A in L for(D,E,B,F,C)in A if B>O];a=D(A4);AK,AL=M(lambda e,o:K if e>O else A);AM,AN=M(lambda e,o:o/8.,lambda p,e:e>O);R,Y=M(Q,Q,lambda e,o,u:G(o/8.-u,A)if e>O else A);AO,AP=M(Q,lambda p,e:e>O,lambda e,o,u:u);p=Ay(a)/a if a else A;H[o]=C(gate_pct=B(O*.01,3),events=a,weighted_fraction=B(AK,5),se=B(AL,5),cond_price=B(AM,3),cond_se=B(AN,3),max_price=B(G(A4 or[A]),3),own_price=B(AO,3),own_se=B(AP,3),own_min=B(b(A5 or[A]),3),own_max=B(G(A5 or[A]),3),excess_mean=B(R,5),excess_se=B(Y,5),excess_bound=B(R+Z*Y,5),poisson_factor=B(p,3),excess_poisson=B(R*p,5),bound=B(G(R+Z*Y,R*p),5));H['declared']=C(PT_FB_EXC=U.PT_FB_EXC,gate_pct=B(V*.01,2),stress_gate_pct=B(O*.01,3));H[AC]=J(a>=5 and H[o][W]<=U.PT_FB_EXC);H['PT_FB_EXC_over_bound']=B(U.PT_FB_EXC/G(H[o][W],1e-12),2);H['statement']='F_S = weighted mean (%d draws) of (P_old-x)+ 1[e>%.2f%%] bounding %.2f%% fallback excess; bound=max(est+3.78SE, est*Poisson_UB); 16-run stat'%(H['draws'],O*.01,V*.01)
	if live:
		q,r,A6=live;s=0;j=D(r)//32
		for(A7,(AQ,AR))in S(r):AS=256*(q-1)+8*(A7//j)+A7%j;s+=(255 if not AQ else-(-AR*10000>>64))!=t[AS]
		H[AB]=C(hb=q,orbits=D(r),eps_mismatch=s)
		if A6:H[AB][Ab]=E(c(ceil(8*B-1e-09)-u[256*(q-1)+8*(A//j)+A%j])>1 for(A,B)in S(A6))
		H[AA]=J(s==0 and not H[AB].get(Ab))
	return H
def i(A,start,stubs,x0=0,x1=0):
	E=stubs;B=P.R
	for I in F(D(B)):B[I]=0
	B[28]=P.ORBA;B[30]=P.STOPA;B[32]=P.STKB+4096;B[0]=x0;B[1]=x1;G=[];H=start;A.clear()
	while 1:
		C=A.run(H,stops=tuple(E))
		if C not in E:break
		G.append((C,B[0],B[1]));A.lab[Aa]=B[30]-P.CODEB>>2;H=Aa
	J=A.counts();A.use();return C,G,J
def Az(O,A,fl=8):
	K=A.sym;M=1<<K[r];B={};P.pt_bmem(O,A,fl);H,E,G=i(A,AZ,(A9,AY,AX,AW,A8));B[U]=C(end=H,calls=[A[0]for A in E],order_ok=[A[0]for A in E]==[A9,AY,AX,AW,A8],orbit_build=G.get(U),orbit_check=G.get(A7),empty_init=G.get(A6),x0=P.R[0]);P.pt_bmem(O,A,fl);P.MEM.wr(P.ORBA+K['O_K1'],8,K[AV]+1);H,E,Q=i(A,AZ,(A9,));B[s]=C(end=H,calls=D(E),orbit_build=Q.get(U),code=P.R[0]);I=[]
	for N in(1,2):P.pt_bmem(O,A,fl,bins=(5,5+N));H,E,G=i(A,A8,('pt_pair',));I.append((N,G.get(k),[(A[1],A[2])for A in E]==[(5+A,B)for A in F(N)for B in F(M)]))
	B[k]=C(points=[(A,B)for(A,B,C)in I],args_ok=t(A[2]for A in I),affine=I[1][1]-I[0][1]==8+8*M and I[0][1]==15+8*M);P.MEM.reg=[];P.MEM.add(P.GCA-4096,P.GCA+4096);P.MEM.add(P.STKB,P.STKB+8192);H,E,G=i(A,'pt_global_init',(AU,AT,AS,A5),x0=P.GCA);B[A4]=C(end=H,calls=[(A[0],A[2])for A in E],count=G.get(A4));B[L]=J(B[U]['order_ok']and B[U][U]==14 and B[U][A7]==20 and B[U][A6]==21+3*(K['S_BPL']//16)and B[U]['end']==A3 and B[U]['x0']==0 and B[s]['calls']==0 and B[s]['code']==1 and B[s][U]==7 and B[k]['args_ok']and B[k]['affine']and[A[0]for A in E]==[AU,AT,AS,A5,A5]and[A[2]for A in E][-2:]==[0,1]and B[A4]['count']==17);return B
def Aj(O,A,SEG):B=SEG;C=A.sym;F=(1<<C[u])-1;I=E(P.pt_pair_cost(O,A,0,F).values());J=D(P.pt_geo(O,0,F));H=P.pt_e3(O,0,1<<C[A2]);K=G(0,1-H[0])if H else 0;return 16+5*K+B[V]+2*(B[a]+B[V]+I+14+17*J)+B[g]+B[h]
def A_(O,A,rg,npairs=16,nbins=16):
	G=A.sym;S,T,U,I=G[r],G[u],G['NF3'],G[A2];L=[E(P.pt_pair_cost(O,A,rg.randrange(1<<S),rg.randrange(1<<T)).values())for B in F(npairs)];M=rg.randrange(1<<U);H=[]
	for V in[rg.randrange(1<<I)for A in F(nbins)]:
		B=P.pt_e3(O,M,V);N=D(B[1])if B else 0
		if not N:H.append(8)
		else:Q,J=divmod(N,8);H.append(18+(1 if Q else 0)+10*Q+(4 if J&4 else 0)+(3 if J&2 else 0)+(5 if J&1 else 1))
	B=P.pt_e3(O,M,1<<I);C=D(B[1])if B else 0;K=max(0,min(0,B[0]+C-1)-B[0]+1)if B and B[0]<=0 else 0;R=C-K;W=63+28*K+(9 if K<121 else 2)+28*R+(9 if R<120 else 2)+29*(C+1)+5*C+13+(19+9*C if C else 6);return E(L)/D(L),W+(1<<I)*E(H)/D(H)
DESC=1024
def B1(st,orbs,A,hb,consts,ops,SEG,gok,npairs=24,nbins=16):
	k=nbins;m=npairs;d=orbs;O=ops;e=A.sym;n,o,A5=e[r],e[u],e['NF3'];p=1<<n+o;q=1<<A5;s=1<<o;H=I.M;Q=C(consts);Q['descriptor_fill']=DESC;Q['dir_driver']=7+s*(8+8*(1<<n));Q['e3_call']=7;t=E(Q.values());A6=random.Random(hb*7919+1);M=C(entry=[],pairs=[],e3=[])
	for A7 in d:x=P.pt_orb(A7,0);A8,A9=A_(x,A,A6,m,k);M[v].append(Aj(x,A,SEG));M['pairs'].append(p*A8);M['e3'].append(q*A9)
	AA=[(A,B)for(A,B,C)in st]
	def f(v):return Ac(AA,[[(st[A][2][B][1],v[A*I.HT_K+B])for B in F(I.HT_K)]for A in F(D(st))])
	X=[t+A+B+C for(A,B,C)in T(M[v],M['pairs'],M['e3'])];K,Y=f(X);y={}
	for z in AF({N(A[0])for A in d}):R=[X[A]for(A,B)in S(d)if N(B[0])==z];y[B(I.M.OP[l]+1.5*z,1)]=C(n=D(R),mean=B(E(R)/D(R)),log2=B(log2(E(R)/D(R)),2))
	i={A:C(instr=B)for(A,B)in Q.items()};A0={}
	for(A2,AB)in M.items():A3,AC=f(AB);A0[A2]=A3;i[A2]=C(weighted_mean=B(A3),se=B(AC))
	U,AD=f(O);i[A1]=C(weighted_mean=B(U),se=B(AD),max=G(O));j=t+E(A0.values());A4=E(not A for A in gok);W=C(identity='W(o) = CERT(o) + (1-phi_o) B(o);  B(o) = DESC + CHK + DRV + EMPTY + WHEEL + FRAME + PIN + ENTRY(o) + DIR + PAIRS(o) + E3(o);  phi_o = 1 iff certificate or in-kernel gate fails',terms=i,pairs=p,cells=q,bins=s,per_orbit_sample=C(pairs=m,cells=1,bins=k),build_mean=B(K),build_se=B(Y),build_bound=B(K+Z*Y),build_bound_log2=B(log2(K+Z*Y),3),sum_of_term_means=B(j),identity_deviation=B(c(j-K),3),min_orbit=B(b(X)),max_orbit=B(G(X)),bands=y,declared_PT_BUILD_IR=H.PT_BUILD_IR,declared_PT_GLOBAL_IR=H.PT_GLOBAL_IR,declared_log2=B(log2(H.PT_BUILD_IR),3),fallback_orbits_in_run=A4);W[L]=J(K+Z*Y<=H.PT_BUILD_IR and c(j-K)<=1e-06*K and A4==0);W[A1]=C(max=G(O),mean=B(E(O)/D(O),1),weighted_mean=B(U),declared_PT_CERT_IR=H.PT_CERT_IR,ok=J(G(O)<=H.PT_CERT_IR));W['entry_glue']=C(min=B(b(M[v])),max=B(G(M[v])),segments={A:SEG[A]for A in(a,g,h,w,V)});W['per_orbit']=C(expected=B(U+K),charged=B(H.PT_CERT_IR+H.PT_BUILD_IR),expected_all_build=B(U+K),lat_lll_orbit_charged=B(H.C_LAT_LLL+H.C_LAT_EXC+H.PT_CERT_IR+H.PT_BUILD_IR),lat_lll_orbit_expected=B(H.C_LAT_LLL+H.C_LAT_EXC+U+K),note='charged=PT_CERT_IR+PT_BUILD_IR per orbit (conservative on fallbacks); n_orb_lat*per-orbit=lat_lll');return W
def B3(pop,fb,acct):
	G=acct;B=[];L=C(I.HT_NEW)
	for(M,H,N)in x:
		O,P=pop[e][M][m];Q=O+Z*P
		for(R,J)in(('just below the derived bound',Q-.0001),('removed',N)):K=C(L);K[H]=J;B.append(C(name='declared %s lowered to %.5f (%s)'%(H,J,R),caught=not Ae(pop,K)[0]))
	F=fb[o];B.append(C(name='PT_FB_EXC removed (0)',caught=not F[W]<=A));B.append(C(name='PT_FB_EXC lowered to 0.0161 (below the derived bound)',caught=not F[W]<=.0161));B.append(C(name='PT_FB_EXC lowered to the estimate without margin %.4f'%F[AR],caught=not F[W]<=F[AR]));B.append(C(name='PT_BUILD_IR lowered to half of the derived mean',caught=not G[AQ]+Z*G['build_se']<=G[AQ]/2));B.append(C(name='PT_CERT_IR lowered to 4096 (the former declared value)',caught=not G[A1]['max']<=4096));return C(mutants=B,n=D(B),n_caught=E(A[AP]for A in B),all_caught=t(A[AP]for A in B))
def pp_part(d,st,orbs,hb,A,kv,wheel,SEG,As,n=6):
	X=SEG;N=orbs;import time as H;K=H.time();S={};F=C(hb=hb,orbits=D(N),z=Z);k=A.sym[AV];l=Ah(P.CERT,N,k);o=[A for(A,B)in l];F[AO]=C(CHK_K1=k,host_cert_ok_but_gate_fails=E(1 for((A,C),B)in T(P.CERT,o)if A and not B));O=[];c=0;g={}
	for(h,(Y,s))in T(N,P.CERT):
		t,u,(v,w,A1)=At(h[2],h[3],h[4]);O.append(t);c+=v!=J(Y)or w!=s
		for(p,x)in u.items():g[p]=g.get(p,0)+x
	S[AE]=H.time()-K;K=H.time();F[AE]=C(count_min=b(O),count_mean=B(E(O)/D(O),1),count_max=G(O),per_op_mean={A:B(C/D(O))for(A,C)in g.items()},ctrl_factor=Af,result_mismatch=c,declared_PT_CERT_IR=I.M.PT_CERT_IR,ok=J(c==0 and G(O)<=I.M.PT_CERT_IR),cost_table='pt_pop.COST (64b limbs): add/sub/cmp/sh 4n+2, mul 8xy+4(x+y)+4, div (x-y+1)(12y+14)+4(x+y)+8 (1-limb 6x+8), isqrt Newton, x1.25 ctrl');R=Aq(st,N,hb,kv,n);S['pop']=H.time()-K;K=H.time();Y,y=Ae(R);F['population']=C(nodes_per_orbit=n,nodes=R['nodes'],nodes_with_N_lt_E=R[AN],zero_total_draws=R['zero_total_draws'],overall={A:{A:B for(A,B)in B.items()if A!=m}for(A,B)in R[e].items()},bands=R[f],declared=y,ok=Y);F[AM]=i=Ai(d,(hb,l,Q));S[AM]=H.time()-K;K=H.time();z=P.pt_orb(N[D(N)//2]);F['drivers']=a=Az(z,A);j=P.pt_orb(N[-1]);F['entries']=M=B5(j,As);M[W]=Aj(j,A,X);M[AL]=E(A['glue']for A in M['slices']);M[AK]=J(M[AL]<=M[W]);M['orbit_log2p']=B(log2(j['p']),2);S['drivers_entries']=H.time()-K;K=H.time();A0=C(orbit_check=a[U][A7],orbit_build_driver=a[U][U],empty_init=a[U][A6],wheel_tables=E(wheel.get(A,0)for A in('ladd','bms_build','rec_build','p2_build')),frame_init=X['frame_init'],pin_regs=X[V]);F[AJ]=q=B1(st,N,A,hb,A0,O,X,o);S[AJ]=H.time()-K;F['not_executed_in_package']=['pt_global_init full size (charged PT_GLOBAL_IR; driver+sampled rows checked)','unsampled pairs/E3 cells (closed forms, 0 dev)','b pt_handoff3 splice (in PRICE_HAND)','ORB fill (DESC)','nop (PT_TEST)'];r=B3(R,i,q);F['mutants']=r;F['seconds']={A:B(C,3)for(A,C)in S.items()};F[L]=J(F[AE][L]and Y and i[AC]and i.get(AA,1)and a[L]and M[L]and M[AK]and q[L]and r['all_caught']and R[AN]==0 and F[AO]['host_cert_ok_but_gate_fails']==0);return F
def pp_light(d,chk):
	B=Ah(P.CERT,I.PT_ORB,chk);E=list(I.PT_OLD)
	if D(B)not in(128,256)or D(E)!=D(B):return C(ok=False,error='no replayed run')
	A=Ai(d,(I.HT_SEED_BASE,B,E),0);A[L]=J(A[AC]and A[AA]);return A
def B4(O,A,m,fl=8):
	W=A.sym;A0=P.pt_kv(A);X=W[r];K=(1<<W[u])-1;B=P.R;Y=P.MEM;P.pt_mem(O,A,fl);P.pt_bmem(O,A,fl,add=1)
	if m!=2:Y.reg.insert(0,(P.DIRB+8*(K<<X),P.DIRB+8*(K+1<<X),Q))
	P.EM.clear();A.clear()
	def Z(lab,x0=0):
		for C in F(D(B)):B[C]=0
		B[28]=P.ORBA;B[30]=P.STOPA;B[32]=P.SPB;B[0]=x0;return A.run(lab,mx=4*10**6)
	k=Z('pt_empty_init');l=Z('pt_frame_init');Y.wr(P.PTB,8,P.EBB);M=A.counts()
	for n in F(D(B)):B[n]=0
	B[30]=P.STOPA;B[32]=P.SPB;B[0]=P.ORBA
	try:N=A.run('pt_entry_m%d'%m,mx=4*10**6);b=''
	except P.Fault as o:N='fault';b=str(o)
	R=A.counts();I={};p=a,g,h,w,V,AI,'gen_neg','gn_to_gp','gen_pos','pair_post','bp_scan','pair_arr_init','pair_arr','pair_inc_init','pair_inc_bp','pair_empty',AH,AG,'rows_post'
	for c in P.EM:I[c]=I.get(c,0)+1
	q=P.pt_node_data(O,[0]*12,1<<38);s=[0]*12;G=[]
	if m==2:
		for(d,A1,t,v,x)in P.pt_cands(O,q):
			if d>=1:G+=[(d,v+A,t+D)for(A,B,C)in x for D in F(B,C+1)]
	else:
		for(S,y,e)in P.pt_rows(O,0,0,K):
			if m==1 and S>=1:G+=[(0,S,A)for A in F(y,e+1)]
			if m==0 and S==0:G+=[(0,0,A)for A in F(1,e+1)]
	H={}
	for T in G:
		U=P.pt_pk(O,s,T[0],T[1],T[2])
		if U:H[U]=H.get(U,0)+1
	z=P.pt_ball(O,[0]*12);f={A for A in z if(A[0]>=1 if m==2 else A[0]==0 and(A[1]>=1 if m==1 else A[1]==0 and A[2]>=1))};i=[A for A in f if A not in set(G)];j=C(m=m,end=N,fault=b,glue=E(R.get(A,0)-M.get(A,0)for A in p),leaves=D(P.EM),spec_leaves=D(G),records=E(H.values()),multiset_equal=I==H,ball_slice=D(f),ball_missing=D(i),seg={A:R.get(A,0)-M.get(A,0)for A in(a,g,h,w,V,AI,AH,AG)if R.get(A,0)-M.get(A,0)});A.use();j[L]=J(k==A3 and l==A3 and N=='pt_l3_next'and I==H and not i and D(G)>0);return j
def B5(O,A,fl=8):D=[B4(O,A,B,fl)for B in(2,1,0)];E=P.pt_e3(O,0,1<<A.sym[A2]);F=G(0,1-E[0])if E else 0;B=lambda m,k:D[[2,1,0].index(m)]['seg'].get(k,0);H=t(A[L]for A in D)and B(2,w)==16+5*F and B(1,a)==10 and B(0,a)==10 and B(1,V)==6 and B(0,V)==6 and B(2,V)==6 and 0<B(1,g)<=23 and 0<B(0,h)<=27;return C(slices=D,sk=F,ok=J(H))
