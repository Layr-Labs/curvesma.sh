"""BLS12-381 powers Cheon v22-cheon check (stdlib, seed-deterministic). Input {"seed": int} stdin; routing_check.py+routing_check_b.py+score_check.py embedded LZMA, SHA-256 asserted, siblings must match."""
import json,math,random,statistics,sys;from collections import Counter
_EMBEDDED_SHA256=['f835df776bd7e8cfffa6ac07ea5951b4857e5c8ffc9141b8edb8321784d7326b', '0925d3609f5c72e372e05155be7ec5d2247ea848bd68734fe03977fc05494177', 'a619a979e440b900af0d0bb9e68df5aa378f7d9f14f5ac713f0e4d693b997a5b']
_EMBEDDED_B85=(
 "{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;k!+GpIrbEXb_F(Q?+UvN{Dr!KxXQdYLv}j=VT;#AtB($)OuUWR*c-BcCQCu_;u(Ve>uR+73&=}?{jzj`Q+95DT^3NkE`(3>ex;$HvofIe(htXLjL&<!v=69pp*qana*Y*Tryt{8ZkW}oZmIy!C(w~BLr3a;Qypt_i(Ah#HRUX7LBxuUtfq;eU8|AACR4~dzQmOn4#W&mdoi-<nZ2}ITN|27W>mL!6qY+PyZHYx~C%uQX{m8hEveZ_=eo?1TFvB-WV+gZ>b~5lG!WZ?NF$jg}4E3;|%k=$~&43Px5OTuRq#Al26gz?rrk{BIZT#w7`T!e?$HNJfzt`*J!^cVAkWMJ0iz~8kMphRRJ4Gfp9tXhy)kFXxB{5OVO|NYory~N^zTZtwW5J?`se(4?&Fl$GKUf0e?-*OVbWn;3OCB=w%uyw)MFk1y1roYNYa1h+P;N{Tc;k;9PVM_J45XY2x+c@0R^Eg#b{W%RJT|-Y-WfETpUk){GStdz<URx>EW;M?p1E<am#6KHcvmlEVsYRVD=3f;aQ288Bcb<Gm`Kj52Gk;h#|sG>b|#W^2>xxt>Y=PHBYyU!TYHc2%@pmhM{Am;xqpaJ^h8)_`z?-&PPl%v3xZE%VFAdB{l&pkK^$gN7^7>_ehit&?TFsIgd{XZbbogWGb!Qvv1tp1FPbq9kwn`0lcv32ZSFs}FIut4>w^xfR9kJ~i`S&A<K1+UO~^{EX*O3Zb@0JugEx@8Q}(xO)1-B6FVHGj)F3r3c>-u)!@)NpEzo{;%B`8CP#7OSdvG_-7?$5G5I<t2O!bPEBlH=V}c8tPAq8gP3gK2}$r|I5RGRj%d5%Hapcx-92dQh`%f6W2)e4eIr4(#h*q*J-;Y~mRZjFKdY=w4ly~)n$T-XQaB`=k2lJ7?MA*G!EV{U<1uxJmp^4QBwVLO&1R{f-k2Os3t9*T<lc;ynCEEUfBm)bO3E7Q`d{WUWeVl7wnad3"
 "mg$VwQkA!zb@rJO!jg&*5-8-0@KD<e8i+U!LXh#e7E$FE*V#kQ7SZ3fv<)Dbx1Dpfd5_QK9{!uF00VwsHogh!)~R&~LM7q)!-;P~VA(7KSeY)Pr>^Ll$483-SgH)9r8}*$MU=~QyxT_r;t<$a3^tk^>V%gqVPXT$)IQXlL5DgN-4q$A@4uVd`f#ZZ?Xp#YGlKoBXOTGp^dSU}_TLGu$3M8xJNP<#JTV4`qWjtk8;c%yr?Cs;zD7poq!}Azv-iQ{TX^i+uTduojiS`oo!!gmohChA^iPPecls6+>!QnSAgNC^shwZC$9FTG#>q4*Nr;Hu4vLRimSn)fg!BBfxhs?3&^6K(7q^qov)d6XF`y~vxnpTbsb|g|o5m_We{V>;#1AxUF5ltiSlCF2C%1_mQC$*#?$R;$>iStatefMJVp@S>e<7cS>W2FTZ>)a1tRxN~s@f|QA`oA1(s{Iba@`vCXCaJB@pxgOO^84n_6!@Af*4z{!bl5P#;d}JR=Sh=WH%x+Q@yd-`$6EGicfe6Boa=efa@v_xR>d;POuXO!ZXf%sH!>a&m;GxALj_uliz<a9bj-cj{R?osv>bE8qf1v%UthJ8m>sg5E_gz&Lf2X6yLv3`T8>%ED=lD6LH@BV0R~n3$Adc(UK?>sUc|89F6umPMtmua2teme|7^}6BEaAvXFcfVb~Fm1u_9nfc>%3xxjrrmr=t<F5sF9iwYd7mqijvKCvsrfv3?!dOudzmGXk>+~48Lhf`6e71kJEC@wl>!*72H0m%Q{=!w}7m_SLE@jmlc$r36Kw4Z)?8+0u8CpnVan$$GSWBY_9%^Vo@T}AoKArTCY=#AWbW)phvWg9rUvpCCzU3TYlf8mD}k}hUHOwLxY4}c%DBrF(x=+G4_H)`n%!MM|6>brhFFc~Rk7JT0?xq!p*7=a|Nk9zfbhmUJz+Mi!G(-%p?2pdJmRQ(gEyA_7xI*zG%Te=-!-xLs3&SKJnn`|3o@#p}FD<uxjg9;Qj1y(gV"
 "P=i!U<xzpcFtD}X@n#mJc0s4k&d(5l*e-yQ7nLJ8o=Mh^Xy%7%2R&+jA+U1B&OOPywfn&aZJ5G9a0em5wSxKBl?Z+>-V2tQ$h?}DKlen)kW<G>!FINk-VaT(#bFbbx%O%2LVtUQOa4Y89RCB2C6>O?siW`}H1`@sh99F;I<AsWA}8&rDON?zZTL;*)`4i+G;7>^@#I>dn9nH3h`-QG0K`r3ky)!dU|ST^w|HF93oc1s_x4C}a;u{!639mZdUqiWx5{M(X&;zegg6l3teP6+V@0#Y`OZmk*G&8<o*Zl_uQ<)T?iKXGe2*Wax#pG~Rf+8>&^uOa)KcMu3-C@5PJt=oq?yd|W1uQXtkSJR&lPw@yL$EF0c@IE&7dU$XD@8#46vadyCntbc$_mLgm>nzX!##&&MRqolAmkFgk!muJfvc{khyHiTDepo^2T?oPFc59Cq%ocRLq#NEKs!IO8jwpU*|P=_QDfbWYo1*Kjz2+g1)SbBm^|lHP(8YU~)jsh7g_<F`$oCPjT<`7>(w_<2S$B=_@wrVW~ovTc(fUx#+pz^+d2Y3x)6cuRysXLq6j&xfHev0_l9$Lf2eOg00muZE%fxn!^wLmT#&yz2(utm@r%)(9*6e;|z1U-kuIKNJ3aAmLjL)IIXuTZ@EBX*pNQYLzt@yp23xqEvx`P7zHY{v5FF59`afdK#w12kR!tHu_Owe{~lF*1xZ&)|2SAX{w4)xdm;>2jAc<Ej?O)49BxF3li+EA!N^qKKCNpXMrUy>&k676CSKzAL@@-yAWu+ubmzN;Is=On-gH({-8z)nPM|CT2t%g!fN#y?o_R7ROv9ScCPMfuC@pav*jfz(ne4pA!Y*NwlRTvD-xGaVz6T?Mu$qWo=SZJBWPW@(1h3d{&9Sb6kNvOq++qtgrOa_aI;}z(I!73~gVeXUd@C}6hEt!E@_jJ|w61;6Q{gk%Yc$hYJS(O#uEJF9Y`=$IirTM&ydF%3eAF9S{1UWCS36Z%2Tnv-Ap~ga"
 ")~ZjkhBLP_3)Y<<Yu1)PtrI|H1XI})scjn|Gvy!WCM6`)?U!Qo%B%KtwxjWCOFJ6riQMl<f!p_>YQF(1e612)5*cuK^(cj^yeM54_+NP1NW$|jNscoppkG}GmAC0Xc2PA>fOs^VpJ9mv6WTYQN$OLx2u}pFa!M^jlH$*;Y{q(*=?WXxyuz0%ruoxV^?d`^co^LP7pq)*$Mf>=J2LNU<wX~@id5e9h*$M_qmX`vc+6jN<?wg%|CiB?A0u|xy$<YRMgK1l{Imnifno9??TcnBbxT(Ouf}KkGvF>kHn)dab*c6|YNG~=n=ZXOV)e$xb(J$?w|V3z!kA@=TSUz2CyHt8;o0_W*keQFQ0lpkXqkcmp&I>-Rk;3FihIo0++=}%N;JAmi@2u2@2G@tk{Cc^8%@)}UF0;nO7?mTReu+6SrAk>Xr1PO$f+0oi$Krr_oA*mf+W@*XnF@MhSrfnbM^x^gTmfc7U4tQHk^fdCzYfq|4R!;(a1PTzgqG#-?)Y4841YPLn~*2U{}oY_#GEi=<uIO5I@J?m-o25;oZ^D*X?kv*+1I(a-|~$8@D(hKu#R;;`n3Q1U*ILmFgslPS4f6f8@Wu9~Nu__hJ38RS`(nB<@)3r-yD)V1C~aJO1~K4e~mivK>72b7FMDC4%Hy0n3`8dP#Pb2oqqexgHhb@1V<*yQao$GVrvdr*(k=?Jcx|$}ln4n894*#-5W0PfQIi8Sx{&zgib+f*@E-C$2y>NIj}Kf&I#B%H!aO;cFGvlHPX`{+L}btAGLmx-xc1y?hJ%T)+341DVPcv|xmn(UO52bn9+vccLr2LhP|c*;O#U_R;9D4HV=qqoispQ)cEG1?YHsK9bZKH{lFqeD=BE4*Nf4;tXCW{e?j!kbzT?nIt&;kn@K{%-R)Ty$$dOdsUlAQ}{5WEKn{pGUIv|&d8vRbQ#3I8A4@1o^h?>1Y^d9lw>B4V>AyKJA$W21{I{v>wF%!R~|=-$Y%*tECnpn*lu}RkgN^h49u<E"
 "+zUeL9M+xW(Sz`6TawHowZ=n7SO#f1nJ+uFq+7KGFU9_Q-+~(t$zr6~)ze^;Kyx;-2)T(Dn5U?+-G?HRR(#{LF-XbpZ|#|dDeNvB^cd2DUV__qea5EEJiK@R<%{9V!R$m^w+=j*ltgOF!)ek@YC~u=Ki@!4SGw5mh|TSpNOanEYXTgjGx42&h&L6IsZJErd`cbyKTT}jVQ(>y;-G-Hj(x-PX_n<SYFl*g;yPUc%)V-@b7HdH*azGH;z0p4I|Iaf5o;F7l$}Cp8qJF|2xP#X<O&S`8u{ZR`jBs@U>?cS)w&HDFgegVoQwPj)g4!Hr~N(be;vSQ0-a3ilG!+vJq;C}FbrH1@H=xrs+0PhnhK%`&_pYh@zSSR;=I_jj<7lQb-B)0DWtFwe&Lq?V-G?a@@SHTfLkYBM*3#e`RLtymLYrC=(pr$Z7r-}z2l!Brb@%i!#Y=DDDoc_nuiYG7SH-)sFIB}d{VnPp@=qR!^27fj@G(?O`=+fD~=kiP;Lte<jTtfHiuw;hqAqs7qIP420i6^o371TJ}yVU^cNO&X;0?4{1?5anZAOJp+6o@Wh%Sr$g%VSnUn#V1Kiu{<J@tr^?&0-%qnpm6vPBc1*KvMd#nHJoIVVGNJ`me2pqUqh(~=e%+{W2U@?x{O;we^0KAipGp==h3aNwFbc50c+_EYt*No)L`Efl%R}N2ObVY^Fi!Kg2INV`^XB{VJ1LKOn2@HSys~L${Q?g5kR?-PNuh{37M22CU)@i2c$T{Nee1tEhs7rc(FcL1RhLvj*gfC#$ks~6Pz<c56?B9UpvC&5H-$`ni*8lzb{8Wb(aUPL*s$GXS33+-5u3<QDfX&}d<iK(R8ekFw_*jH-P?=?L$2oPu?}L1y^Vpj_suSKn3^xHFyD%qnLplsj89f#7Q(_s^(^Fa+&G;$Ov~gzpZFL&s!7+$Su!%|KjP<q>2*z#x;X!Y{kKoH_8oC+h&3ZGrsA0$|7NtwmUtY_TMph!`0x{iwVsU$0UBgc}"
 "v(`1hr|Rx@@nFG{U1AGIP8{I@l%h&&cGu`hzto1dBlM~;Pks)Ih&9jB-nqDixNGNYO0%Hw4<Y<yuJ_&IBu=TFF?U`#aQbxf@j2u9p;wNVycT{lyu9)sUDS5mTdodra<_20e&`A?#45{9>v_!hVL70m&|HW2I5a_>jQwg+Sr2YAHs!QixLxbk<26cG<7=80GTmeL0{>A#h<MqlM45*;vN>kPwp^E-xP(HIR2eg=8MmJY9CXg7n}uCF;YR$?hY&%mk!`v@uLm$t&qUFM@tT~d0@MbUG-_U`aG)f@TAaYq;qNzZGa&8CfY)D#^5|%7-4KtVw;Rh4&TCv;ZsaO((AkE*S~yi94h3NrB{$Wi=_{u13)e-dg&YrZ&mtycc+9tihEdYtiIS$L&gMfZIOt*)I;7m>ZH+8#Kt>5K-2^)7WY1oBKD$0kw1ZaMB1bD0%!$ESS&JnHVDxl1|Mah$b3D1|`k3;{A*ZyW@rVi2*!|qbY<*_FtDa%DhfEp<83F<!3cCB%Pe*$v5w5fvjD{3gQ)bAqM!|H@Q(4p-yiXmBrKL!+dbJ`XRk#L&fj3;P&kG<nw4T;Xfl~AGTPyy4Q)zd=Q0|jmrv(EilpMHcoP(pHG^O`OO;uKejTef&#o)nij#2#};xnte9vnVkVB`=&GRZ#FZtI?p0o8KvZs$;PNtN%xB7hk^C^{-|1U3VX)f)LKVYrVroV8N$F$<;*=w`LBtC0f@;WU8)nxPlGxSuQ+hoy^+wV0RHb#JUM@XR?!8HR9n;7#m~w|wA+Kob|i#@o9Xe2V`_ah?fNnCmxpPST}a9Nr|c5IZfYh1wL#ew)L*M#y^_Ul~M~0bQ-IWxMq-G@pj2<`7Wdj{=o|Em=HTQsijotm+%<h*OBqv?>B7eA10D(p8)PN`9$S<e?3+RGF#KR$jF5<aYji-QqJ@{dtG>sD+qxwlsDZx*Ta$1r%<ic|gN7ApO`^@hDB-z80Z-5!Oi|_BCV2j`@0@IHY?X5l#HnJcj!%+#Sxw"
 "Df_lQp7l7rzub<a2EzPkuA^oj!zS^6pF_i3KaYOX+j?^9?vyCI)SZhSWQ;G1vC1r2{_W)phP7pXLiW$27#9ae{RO9MWl6maL%_cMY1=l;P&5Gc-Q-ex88$@sC`X!rB}(IYvcNyr``JgZ;Ju>0n>zAQ_W(eEmw_fI1G4TC5q4^5WF<3!C)RJx5LJnxu6lY&1`=O$ue|edc=g%8h!`2*&S;sTmf<Jl2fA{XpDnea7jsP%;7&~vB>5tkZj~Xb(QN|Z`f&a>Gci7T1)qB3Ew~RdEBwITY~%pI_lcKZYxq11)Zd^wg8g!THZ9A1F_##mC{3)ddwR%1h%j?NsQ1xjG2xB}H1$DrpU%vX4<5~~kqREcBN01MT3V6Y@qh?M+Jpl|wRr8M%G^PAj~6lW;O*=tTIH;?3ZTUaGy9@DIskL;U8P;Di<qO{Huh1Wu?n>b3TToO^4)d@w(uk@w;Hnn&_5-|M(%@9Z{CuB9^_ciyvRN;I?(RT%Xo1v8f<qoKH~pvr>Npg1cgYgG^|;3vKHvFzZi3!_2R7RR~!14puf6x-Be@EVKQ0a5%JifcDp#I3JOt|0=UrQ*QqjwlIV%GXOR|0pAfMuV5e8kyL%^umVqxo6V6kJNH0%Y#sovhD+~uusRaDfP&g|MJ@xD?LnODS{csf{iBTTyKB^q)pf$P=(@#ki-_8&^+arUfEpygk5V+1bTpnjF@=oR}O!WE}cf#o4Jrr7H0WlzfEk$BEwI$t73Qm|<kM(~-M<i~Y`GNYqH*{2{^10PX5=#LgJi@>X6^kBZ8^F?wP%dn6_gQVO`+eRD^?O~htlZBrKEt}Bgj>+4PwpP6g)opSEk&Q!KDsJH@|!gbOCE;~F`e+}1EniVW8isP9q+h<bIg5fKseRwS{Az@uu^uNp~KxIAs&meN!wcznc6~*uyy$vfEcG!221ei3ogaZEFPpEQNHgMj1u5aac@mM%FBGSsB^ApbS_q168N6GQ(~ov4myy#6AX#TDX2MI;{Ci}d6_(?"
 "hJCVdbx^aMR<ytSWBub3Ot`{ty&<&tT-|~u^r{q|2W0~WR1W6#M!c-ekwkV4dtqHSr%ysiQyq?LwklQ)(?}gUT=0BP+u<utCUpP@%aG4@)Yy&s-U(>rs8DE)9e+$>x48beadq~dKL07LQ=1$4UeE&7d9Y)MeR_WMPY-{=wIJf3yd4QbL#k|jTBAMd?bD#DV=tQ8y{_+hk90M^Z{V$I6Vy*9-wg?xdqsxy(f+0+Bg`hB6o%PMy3pQc{YD8YVx@9o%bJ>i*I86?jXgYLe$DS0yGNTF%K;HudKwswHgN@Jr9{cUX7rZKb-hpK{j-%ykuJruh2};7y45dN?lG$Q9z}!SIBZdElj}gt(5S5g4f>6tpS(3VWuV@=SreXrNsRUoM7Gg1g@e{Qsm8;K9m^6+CQc7*s$H}8=pAeag|wG7B-TZ{_z(dQ21lF?%#CMtEI9bk5%Dbyy<c1)U!K&5UQ#$9?SmPsvhN7ke!?+kDQMH3@tGssFdkDOOx!o5HW3SF8o`R^$Ele8Ahv?;u&44)7LJqoph9T7>@m?F7k60pqEN8qBk^i={PhfgZ6op(%{}qs+de4#_EQFJlJG0#vgxa^R=bhw3h<xv04NdR5@gt+1Lyes5pY>eAWUQ<v{OR4P(bKtZxO05B%3gVR(gx_kgz-n@TIl$wI^%?V*OjH7_7!I5yK?2@{fC^;Cx3uw|5Xye@dulOSrLTPe;oj%l$gl#o0-4YykCiZMR=YUMhoBy)Sy<&mk5ukkW@Fa(9FzCr@V%jn;>WoGdA9nj}E5c2v#T8{#_YBsKgG!KXt`U^z$LyVCw8?`{$nw`_gxX*Wi<n$Dz*Ku2<WDhp47BXW1D=2-BDkZG?M7u&Sf(QU5N9VB|^niamoaDpY9$5XQA3=T9t85EQl=9XDO%&8i#q-Q(wWk{b34#0KRe5zRAluN%+gHCRwhD^+(Ere(}rP{>q3!^E}m22Zjn1`Dg_;|OuD^lRB*_3`!zPk6Eo>&pa`2O{vZcr07uos=#"
 "L2r){#%_j5KOy?>KV~i1j&S4a>06&tH|=os+;MfDIGdL9Hcm)nutKET=}yE1eQ2F94MS>#ysrrX^lGJbpsY(f5AOc)zfA<(3f@CyRCoOFRx6HVgIyKx1H_mqK$zl&DKOt7R66{nAj);TKqY#aT_cX)Ui==B2zO&tkK-<xBTI=1MDc9VyRJ9w(0J$<BZ;N%x;zV7$qt_a0tQ~>H#$cc=*0|!hqv*Wv8Cm=BxR73GtvQ5@DfkZ=ZbuTz3^&Qd73$YDaio(#@TNA$LC_j7`98jV@G&jFBMvO$mKN$=RjqG$PCvB^vP1G<JPYg!s+Mx+0BdtO_8oByQ^ia`;h4|?*Y9;*CeJV5K=A5W||F~6}gRJk>s26F>5kk&b)6H2|D*@Cox*BqG|U-%+{pFcO{%OZ56IO6g3swNc$Y+eE((4uoGJS2LXm!knU3B&>7?acK%l?`HqCa;%3?04Q}SL0fywsL64I<$?RqE%~*U(u%nPiCSx_vY@TKRnZE-Mj9wxh)EuUoqMsOzSvr|CtvC@AIGlu&dPstdP%JhJc(4#=S#Y2=>Rt`=z{z~$LZ#&k-%8NFoURuEXf9K*qs;5N#&P0YR_>X(&#JXk^^n{Q?yPJ@?LdS&Ux<-s!ibe{MzY)gAB94wOO5K!s~!kmSc>Q1B7IT=A%R@@gt9Yslp{gZ9ba$<m#O$J)L(-!(g!@OpHYOLtOT2?aQGg@gFI?*+YGVJuTCGBO2er<pXFdd2nZLfnJ(6u*yc<-^`Ewps2?4XLb`0XIZULkjJ6jUyP)XbwG{lQV5L67CY`>@{9Z}0l!Zbl10MdlVp4Q1A-JqUU6`j+ye(|T2uElhWhs0)7kb~9^E?h|d=6`tqlE8SMH=2iwNhAHZo5!35Rh~$@w|0Mst952n5j%y?~HC<X$*Q&5(Zqw0c(eEa*#Gmu68un2+|svNCXED9Mt<0yLF$_*cK!O?m8y&ZS;t<I%eFSM!?W_5&6!|ib{udXw`6Gsrj*<6BmY*g%?yZvEUNf"
 "4-9M^p_MK8vxdGYgCmthUR^Vm3x(z5nhm?$&5t($aJg+JShUq_@Eot`yIf}B<2bsl`vP~WI0gp@%etG0D`+Hchlm#Kdv)c)_XtR<zhD216G{#&#0x?MVPf+e`oU7ccBh6trV15TD`-+5rKs$}xiP$_z(9z05_tnbTtoN|C2HE$RA6nG^KS)Nd*2&rZzSPvTp*6Zy)@(JJ(D7bG~iZIC@0MC+KdE#r7_6w+`_=}iH+b8Bgbf+OHuD0xerA$+<iX4xi8u~*?SUI8yh|&&Km5Uz|!4HE;mVuu^VI(UyIo2E90#Vsr}D?UOnYctl^4q+rzskQVrgLyD(cm5yFTL-kU2#FLslYZ~YQeDp!m7_e!mONfP!Jly^pUYUg$6BBx|)2+;UW_ZBfON-Gu6o<-G^frI7?&!1F@z0^-6fS%=RACS=CTlnq-;vs8Fln)AIjEf)VU+GAIE*M5G1{X9S(TKPBP3=S%vo(Qc?;t=5;KEz>8v*LT>Ktn3xlo2o>me((-Yt3U0XTlOp#OK3_Fw;*+}i|&BJi{}D^(O#hlYp@S6cNR&<1a&>$xH?-p%#vV9urUt~BY3wSSWdWSt#ITH05s#xe$!F9E7zPmYUM5Iy46(qI#(Z$FVCqm9`?SgsTdVu^-Ynp=M(lnqIdG-*|3JD(MCo{Gkt?<vsc|9G>Wb9V1}*dZQ^i*f-;w8Z?T@4xhu;_z%KRuJXrWu2p#QwyWmVW-$c4S4tZeMYUdA!)mb*uS*(NbT!k>;!E?dxzPP&$Z#S&iH~3I_?|;7Ba!jQ4;()RAqq26xyQ;ajZDe4E#5S5q$LKe|C2MYLqWpD@+e0gQhOFLE|ykJ@Mkl$17sMMDqXlRu@sa2_XdlQ+$|@`Jo%eS<d=NhBfbBPCcH@Jap_CCK12S3~-UL-CX_QW_FWB*v>xG!a+{nq!?m6CoxInTS6!fFe-|7Wr`ZB$<a)nS|5qD{o}XTGY?6ryw%P9jWsHGA%X!mNoll0x5I?t_~lktX^avIE73mE"
 "o1H6Giy^vk=JyQFlHnE{0!*+b9DRY7B%k4Jyf~~#sYH!oWhb>NEOKsfiT$7V&F`K66v3itawHDGH2;ZebLS3dEDuPS23Kw&3K@%w9gq;GGOH0mg(lDOR<))dN`ki<WQj(=)FvcKW(1xN^a3$~L^+Nyg?QLZlTnf%(;pXO480R4cBPDxl<gy+zd!3nIq+Ln2=jsetb))ivFLQ+FVivN*uC!ZY3Ov@Qf`ypn)b#C1TyGYCd)eS>s=DmET_VCNXDkHrd*crT7M1Ia95A4-;O>Fl{101baHC70<TlY*eD+C_=3ISA=5ym%vS(rd-o6Kc9NUDEfcOb&5=yeEHk!4_*0}p|4Ip|TfMAOj?Kp?s8y)Unrf)BWFfIgJ7dR_zA#Rnf|EAFarJ<Phl{NbV@`zWT$yGb^JnN!QMRxg5>4^H2W&0KV?pIHNy2b7Y4|C5+6azyKm(}N)Qfg$ikrg+$RSfopciZ}0WxMn(LK!-)NIN2&riFlFmvrr17o?=7RTZ_240%^ee6F0L$VGS9rQj;B1buLN!VVVNG<W-6}fw@Kwjo6fuN?ByMjK#8tDpqf%mFe@-9CD&|04ksw(dTBFyeDKii?8%qf<gPX?Ds$JkI;bXbm4UY(NvVt>>RF{;OU_xwAvvTog@1Q$71_ge!3MrOE>iDiXLL>zzZZ;d^1rn9-i;i*v2lg%9M)LOyiP~O`7uv>#4vVzbg=;#*CL*{mT`X}$VNxXAw!YEKg#Y0-_qcS##=4`y$mwx{l{1d4nno`e?$+njle`nS4G>pA<oM!UhF%uQwme_KsDOQ}^=WjCtdsYS-9o{|$komR-q??Cdybd#T4N32WI_zI-g1-951JsRx(bEGpGod@%N3MB=%oH0N8&uum$N@VF{UHS4I%BHXR^I>26OcL$L|rZZ%>O1I19)^{$)23Fzflkxm5nb;%fD~DF|!rzjX9nwq}=q}o~&#@L!6clr5mk!<0jS7F*6(%Uj4Sa+q+F)uFLLpL!dny7*R73w72|i"
 "a}?|uqU#TfsO5IhE$_(SV}ZrEhY6x+cU@d_4x<ZcYZ!u|rmykpS!NDIC@HWz9aBk+C#T4QR=bO{yX+-y8%3Onf;@5NXS1OTzTavIbR7sDds>@l(FCvg)?Z`KO0@SZujkZU9xanBJ$fj0s;>O+X`jgb^CLupj&AV3W=)_zC4AWRL9y+%c2C{ZKpQYb4EdJnD!XI5VA=ARY9C}{qd!|v^QoQ1mY*5SXZ`h5lZ>|KZEERq#h_GCx&=*824*fsSl8_xm4lz{mBdFQ-=G3F*WwF7Pc|`KXY}0h^^3|^qKsns{>ic88}A%38N^)09t70rBr(mVMgPv-tI$Zk-4|SzbuMi?HOklOhM8;6W614Fz!Nx`*}tN+blX-nz6Y81&<DVjTo_Dxnd!UaRSn!C!~5+xvWh-^thm81nULytNSnT}_TK_|f9bKrSE_?O5ADG5LS|PW*I2Y2Z#=dv6)PU?NK}0S!YPt&1Q0mYPL%tKdxeD~F`<r>j`%FwzWw$?@K(8ZEi$N_oxeuIy&8V;1p&n?Ths<f;g>XwGydoYrfz+7DeF3#bSAg}sG_#RffS|3HW;gP1(JFAs>4y6fnY=po^|6llXmgKP9(RZBcDbjM{D|Z&_lk$oygnKUVOYj)>1~}wTjVp{c=a`Phxsu6`s{BWxWq>r~LWC!H7@lY6&tsY6gXkA5a#==o3T&hkgh9%Y;5Va%Ecf6BIs^zSDM9%3U&@|GSJ1SP_ln$^cGSBPw0aOgeX!#aKEmeYU6X<dJf3Sv{iM@JxrW6aRl|iHEU@<WMlJbv}bnD~8Ph5}lgcXbrrWS?y5{@t2jEhg~jc9p*InZ58VE?Y_iQ*_Zf2D?4Hey2lG9w4pdedA-y_HFw79+xCW}gpmLh8pob)6n!x~aX1jd4M<KgthMp!8-$WFuJcgzYd8;Wnly^$EV*>Up-{-w=1S`B6KNIUjI>aRXmln+e*Co&d$mIKoe<VK9&7*P%)m6Mbu)U2UQc42J-iXspB9B@v<u7pBb(zP"
 "o`7Qw2ei(dp|O41_Q4~~xf7ZC0AZ2_os>VRn)?6w$>*F!b-Bh9*A%QNveCMqZN;mt!PLJu!4)zTlgbvJMBnGl9)Ppcq%8iK)=-5XFBK{x;jGWYx1odL7K<HDF9)!v%TAovh3S?X&VkQB2up;5(Q`?9e(Y6gLGvXbkrEmkxBi4v_#jD~F_WWh`Blvu8IUKmi<*sSJvtq|{Ae{V{N^r}T$@O!X;CS1$8l<HHc;pk*p`V*_OZ=N#4&IA<1;?*6{CzlNhz`u5qx*3N01fXOFLW|xBW_%X`g+ry!)%>f_XO<Dlj4z@q_*Ar{hBw5-%{tW~EN?@6|q39OUIyRm0vDXkS)LA)LeT*z2cMkzrim`0+y*%d0mGFB31^)1y?e<C^;**Gi9`Gkqd(Z!%Z(o69}XP$7pvH`t}^+p9-ef`Q{xo<tlVam|n4R0tRhl&s{dB0$Cl`rHZ==kBYE1QdipSFMG1l;gF=eNp~B9rNXZPT8NG)l6v6XG@PBuz(TYU+t?nelK_}#o4YDy~{ORFab=l&mAfs7K%0zS-927ogXIq_5&jNS}_kfZz$tvdT55<)5jH9feQ-+t?5yvk|d0Ax)6`pZdr)*WRu;_>qDax-Os>z`hGI^3XQXdaiXSPBt~)&L&!V(eeq7GxdYz!bB_|V&iAB)v7~fM<RWMXXr4qyp;Av`wk^`fTHJY9SO(JOMDZf1#c9Esy`+=3PbWYm^p##%M9x9xAdp0~9n{FJq_RVT8Ip_)8TW%--06jkjFGUCDkR;UW6r*#voQ{d$=bMJ?Hj*6NAuwaCkhdi!#Clhe*k!v(vpScxq`H?SC%kpVqx*2?1jk;X~Kf*%(S|%wS#f2XuJQv!Mx)&9xh4`cV)obq@3?N!3yjARO+;Q13YrR5R75|DkX85yk6Ix3S5Dl=Q@9J4K~rut~Yx<cRJb%Q|PVwhHmZgwQSm2)o8%Uvk*#Z@VSNV`6+i5eD*_A=X!+1ggXlaYr*WG8_|;WTsNU30QEnm^SK!DzahLG"
 "e{Rgg?PR+r&kbljxTD-vB;y2nrX%_F27d#MpUWrp7+PH#NlK>nItCSOglix%Bo5k?!eKM@E`Iu<o@H=PkaCRR#<fFQwB6=5^kA`h!<679fJL&Gkt4X5wm6YzmWQNVIA6jQ0@%O?0R5@q%3{{hi-;TFACLt&Bl6nQlC*G_C8uPL*$XI_z(!AkXN4BxZPTTbLDV}EnMF;|Hyy={#JBwSG4=q2PT@BGRUCKf`@$!hG|T+aX@A3Z&+@x>*4}nAJ`oYZIM)}A7UODT07i`{pj%2_`3C#SB^cxuArtNDzI5t*pE8D89TJ8^GagoWHsy6$$FftUVck7?hK|?=67a&zz2gxoR}A)up<eyl24dGu!TswX$0gK@{_zk!bD%jGstVHL$RdNzsT2=o$LB40?kh9Mboa%1L?Y|x5%Rt4sc>cV(2r5whKo~1`VhD}$L@gTq`oH2QAH|$O&y0$J$ig%`#*_BtSpP}QZiLih7C#usaDxx_|fkn0%Qy5{*C1o=g@qp#Yy7<)jyzKl6dpY2FtefJs|jnwAC#g2%<FU-`0)!f*}t?@olty2IByr`!h{M^*QFW)>QjqV^+1}HOnT%i1%&9Ew7RKdtA7x)cHU-Lo#o`QNYZx<<NH?C{0@O%N}B-u8qUA{o?kKTEusxjQb9C^V@I@aTs*wZ-2GTKi`~ey-J+D82JuSI(jDnGv-Tnv~-$tYz5**zf4!#J(8<g<RRZ*KVxv#=~MDhCpl4Q))q%_g1pOz<?MYWz{mK7`p1ei93R#@V-l9_JJT<K!N%C~Xigo|jfpmFXMzdvE$-IAl$9PtdsVcFk{Eh`lGJS9`mO;#;W^!C7|-jtpvUewzKAC)0CxicVi8bJTv{A`^@M9_Q){}9xFM>e>YV>W{$&&SxxCWkAV7ji)1+|3YZnvQ$jL&8d20Q&^`wIaWSihtFYJW9)<$gp^tJH6xs(q(btBYAfhlMWp^eTWtbk>)vJf)bcM)4ph+9!3HcIrL1(Tx65z6Db`Z5TR$up#;"
 "-mjx>#aE>1Qfy*dtC&9t(^-&=EE>To!YQX-pQ`kU3=qF!(MghpAuk1UMWQ#ctSvdyMb1<=3o_}bbYrRC8Ah_=Esn|Aae@Pbn{(x7E%_%_@y`tT+~Zjd5PgxUzj9V#!)FhayC|N2L#ePwTS&CFgp$lO<jIL??L^4GhtX21%Bq2Ge1vJEfx@EM0GZ&6lvCY(O8_?Wi}MS#wlQ9V=_9J$OwTOv_m$4Bm<gzUCA1o%B4w`i;6&_5QCoYW6kFKBOP=;gB0U0_XwOV3iS~Vip-2r?%~MKXk~TiX#8w>B9Yp`T%Lwn}IU`$&kCldy7@{TR)c%fvPCAR-c#<xwEd$kCzv*4exDe4wtn?rg#cTc0-Y<@m9-0~#?6~Gf@O67<d`V*_i2gtye;pD21|^&X1=>^#b8GWuit6>%WtJ~oLy8x_aU$vd81p>5AodZMRbYv7YgIUFvi=#a2o0SjS_w>sfOs>oOA13d-+pQsyFt)==|FPqDEk|rCk_PD{3Ye9sCV<(Ol+`PXF1S-Zt41Ut3dI}*_-Vdt(;US7p#OTA>b0`j&Y^xqlx^2w2NplYV+bmHxqqX8|8ZE9Ao9r<^IU~Z{aBCy=_7=mhsrp?-p2GlhuKjce>d}NGef@M?L!y-onMp77Fu2JEJZDc_iM^1!{q0W2VsZDD5yBDNJkR?`4{yarek17{s_2gUc$xQrb2IalD#cXu(ipL%x-}_CwNO2t%PG=d&UBJEaZn1zc7LEmr;G(;czXYh84aPM&b}5^=`E5dJ9;5tdn+)AIFD1k{v-Lg!@3t^AUY3Qsa`!i%6*gyPAz;8I;ht>gjf;A6X&94u;EmQ+X#QS7jTMG0L%Rl$BNr1kg4@Lna&+Z|0|9T&F#x8itls*caMTUPPh=59tFY+?t|J*h3wYW5)3NdBYblWABxUe|OO)o)F6$%DE=>=A>u_jmYLJDujw7POX7AlKIjd)aZ7nAY}`<iqU_xVEpXBtp2z{qu%0*dbxwC?K0IY6S${>@}H};Ad!4"
 "JYYq(_{g%PZK`VL?^S4pLNUqVb7KKXng{$1q$1TiC!bt1Y7!yD!~J1VzZOzXMFuL3;c*PZ&Oy`h-;^hAiCgbOL+dmtlX<fAQ>Fph`E%9ZT|3o2dYt%m-`s@%<~7Gac;OFo>iz0I(j&iSovQ|g!+<1d=%JR%VD_M?x&juaN<m<%`Jx)a;oTvM0e1wQ{?rHg(zn~kJ&=DuceN^a>qWHBl-HnTEg;s*>AY^&OTeCm6FJ}!gZaH8I;)&rzDy&YxZFm@`vshdf)HO6I~ZIRL*X39jfl~wbv)#{c=Bh3BJD)4^FV;IR7fEoXvU0^jU@3p;KgdeSS<nH&F2DsV2dH0c@B?Y^97<`4}LUT|M*>0EfUcgM*Ya{Vn?0JU|e~hM~v{hOkzNR_Ykn84=1VbO@eonbBWX3s?SrmsQXgd(qv*xxUC)qbILMcPqa?KL!VJL*$+vgQJ7QieL~%cJ9Uxk=_PhH<uzkC_PCE2zXwjLc=6j3N@yd$eq^M{GKBe(NT*?cF#SMPr*M>*)V=zGOdOCqo-Y{}PyEe#VikMt81i<!*P@5}$`6#Am_mNs6Uj8xxzX7^4lRUm@VFi4q*^vK)iLQVJi5{~LmG<ia|gOO^@wgA5MEaYTO(3e*7(Fzj1Td}2Jpa)aBTA`P0@&XWVOF33eP}viI?v5s0Ie~V5H$-qH$n%_Q!0ZHB9Sl6h0)LP&jJK?{LJPv^+-0Gzp%MN4M1fW&mhgT_AXY?0mgIjJPj9nDA`9GIyr9WS+jmn9orEA)0>9^8=?FRcQflH=zSJrfjp$XT*W@hf(FWUZp*hT|p%m2atsDZ+Sg9GDULHbQ`*Vu5T51d|qeYn8^4iOivEtBj21={j<RYfwPAo<t%G%dSeMum9<8LH$;dbz|*WOVvI2Op~>_%Y-gDd;i#oC4htd+)MnF$0S8f>8OHD{V{L9MO_1Oen!tPnj}Ms(pV5(8cZXmzCtybIJ<Fb)>%=x}=sL3e*vr4U|DOJE4)75VCmq|4IFHEWxe#25"
 "<nX^LSl%1!W*G2X9H(c{<WSBi*joJXIwO&-Ag`fHsJA5I!Dr0Za_M;Ix35k!B5BL^uXjZDaVApVx)Z7R&zh%;@Gn|WzSzFs#+F-ZV7s*s)g$tJYezw(LGDisLOaA)N@ahs@8cq7{d*et(XWV}f`8HJ-u;U^xW-9p9Qt`id2hcm@tF)K*3DuH53Bs)8D;GanU+FHO49tH;^0$}5WIQ<h;x#p<*@2L2FMSWMQ^z1S)=NlhHodb<}g@}HscJ$YMlayDvP!p?xIB(7I*8vcV0lZDyoW`S*Kg7r+ip0Y(tbc6P?>0!mKTLm*=`qMf)&{wEV!)lC_q8$Alu4$O*2Vw!e`+)WmgheFZ0%Qx5v4*g;kGTTP-Rkf%^>xUx#w$@4&f^P+XSEu>k9Q7)cXF=V1@He|e4Gs%!8M#(@KSCxdJPda~5`hzFj`n&Xr{eS=Xa@P3!EFNFUv1VHqdbV@9`i2r*9pO<_#t2(T)HH_%S%>g~(EsaH9*h>bz3fv^Z0OWnKoCBXQ1!f9%C;#3_?b?SS0dL|PPyUbC_focYh_P8!%_TZ-o5o-W{*4g8%CdR6n~4^Fq5l<&Ocmi@W$J*RriMRz7=lJI*%$C?&$2_C*@Sp)|5j0W~0A}*a3eB;(678d|`i}i_oO1@1qme7h8Rtlqj_bi$>)&a~8wS&K*REjF+B8RB)NLb9Vy4)-9W1O+slD{#YbWRfIO&z?MH$%~xL$J()7u2HPpOgWDZ&h{LfhhYl7o(Y(7g(UH}8s#CsN)WS$UalDwD4%HlOjaU1`_SOkG;`l0opo-vP=(IxILdBW=>4gf^VBvro1oej|1c_c5u*l}`rBnUq4*QI82iK5Wu3)M##d|9WcLBL2HiG~t8$bDuPCHZuia$utOwl7r8h*Ng0Sk$ypg$?@T98<ex09)SBVF@dZLPCA*31l(q(!=^+PjC)A1wLk?-WE0&_Hu>r5d`#Wa!wcymnkdu$YI24za~iO7S_U*}rIbfx222EXy^Dvsc$VBiQx0"
 "bV#Q$3n&jqIbzuGgFBU_b24*YiYROcYPp5HCWvMA$rJ7ero^L+A^w###RXA`il1PLcm>oBIa`5$X1;<qX}1RpKq&Y&0>BL-2H|s&wXk+9wGh-_5`fquVAxg%JYcU22tz!^mtHPxP*Wnrp$-{O4dm8!DX`tEY#+*AwMS}&&mH4Fw-ndHeO9labqpHW+<5}1gt8Vlz>q88;)bPH`ZsXFfq+}szuc{nrkI(+RG}TEyuGPyQZf>p?ht!teV?&uFq=g;IfTg(zZCP#K)e_=F(-vja~v8@5B~7{X(KJ|3dM9)cR>l=KvD3qe6>aN+DBe%Str?(yPKF}ovrtgw50lvkH*o#2a#qZg@FDgl<vg~i>gssMvB(eqyDvYuaBym4-y}JBSEmRBdvO+f#op;xX>l5IrH7QXa0kbME0pY)74$Iwj^~gE1fa(((qJ7xEOK!UqyL#FYpQ>r{7g66arc>1ze1djGj$7VW0~qU?@%!XD0emtB1-#oV)DcR>ju*<P2<sw#-UA{a>c)bENv;*hPOvMi45-XI|raTIdG#3OE+hx_KeibGFD7k5LcZ(Hs~a>gW<>)MKVObp2Rs^D4ZZlw{7I+b`+&&zhBb2$9q|oWI~0{&|2Wf<bM7jAWHOVLAqf7LAh8y*qIu;;v#n^uKp~d89)UL>7ro8ZtJ3tg;Wq;|nt5Tb?fNR=%I>>{X2>wz*S%TZ?nTd(vA5@!%rj*mmhHb`?pk->HD>;HXu;nlGclrkYP=s1B88Slcl@z~8AyVXE-4zf;Xy2y&x*Ho*WxZa$JJU7;D@ylVxcPi?$7-TH@D4G@iwlb@dVvh823I-M|@vN1|)4>az#GHc-IDT+;pQlkY?8MT8e`kPc$D^<-f@<hyn?&y9|`;eS|dH<6Yd=5G%jYlq#U0K2&Q(6KMF|6;>rc464FvwGUfG&`AX+!xGz2A1#$N9VI;4}Qf<T1#-1g_e-?)9sBZ2Nq=1X75cSXItV7ftdE6t&Ch2AJ0G;slOwUej2f0*ZaU"
 "J_++LwLL-BpTD*Z;P^h%`7X{Td^t0bPby}pkr9iqv_m`aM`<4+9mCCl--s7soZ8F$r<vaYb;g-xM<|P|hl|aA)pQUr;$o)AvdI`KDzh{41KLOG$8)z*6Euv#=@VY~f4(Xcpp||kYE@}qy8j5NwU@h=m>{9+Hj5cZ|94{j+t=hbu|N`O2zJ2~an$TM$TNRbuH!xILj#(S7_RjOOm-Trg_uy{I2EqN6#DB<ZJsG4Tx67|h5YPe|C5ly@|ggif~V(Jeq=v5$LtiiRoOZcL<X_F0NSD6mX1>OGBVb(YUJ_6v1Qy(25r|p_;V$QiHQi`6E{-Su6rY~C6SBpYrn}hIg9f8{A>?M_&|5!G+>6BHcYmiAB%%Sp{{yDSjun?{o40Yoe}6vPVed<O_t~J+q*^mJ$~}ECAFtn3~McmFL_tin2}QuvjdAnsd!Y*G7&zsF$l{U(SIALohL;6IhxelJ<z9xp(_+Wk0*Y_g3U%1DccGcsSf(vxA=w;gPGV$+Hb*idJc&`OTL-~fil$QjtWsyU*^UtLt-(^-`{2N20OMtQYabM7y}j$(){f1cyW_#rVc8}B#4DVFlE|r+fC}KNrpzW)%;zxAiQo;N<eM)crebibAv4W2j_aam9#CAl6uf0F3S6yGL)9;ym%%^OjU*7mL0%;QCm45D5^6Lc~WMp$PK)ZJwWp<I)yO<#S;n~PGv}Xgr9^aaD+TNJJ?Y!vInc#-7FkJtM<d?hp45_xK9OS1eygu92vw6*Q_|A)7MuF0hNh+)2TE5%=vneVNdh)e&y-tY>wExjH+Q^zcG~>Kek6@)v8-TbU1Cr;Zt!M)Wt+Cqn5yfas#^Emw;=7il1l_*&RFEa&70C0W%pHttfVVCxHu(gscgP$NvZh+aD$x6hRuy7J)@i&;StbOrj7J4QZN-$et8{TeFqy8XmqGh`k8@Xqtr?wslUsIa@}>2E24dcqaDzqi`W?g5Xz=zDYN=;FGah&~S_DpT*02=<G(7Pg;4=p6y{3#bfLr"
 ")(!6eR_zSZMCk?IuU$q*bsQ06J!ShKIt5CjEFYYHGciB@)rahrNeDUR5?K<P&v_W~u*-_@$N%Ta^skdD4o|Psi*Z7<5c(q=S9wQnaMv_t?{bLMGpI=$Z@a2{ekwOvT%RP5OvB|?_;eERX7=zO+2eH;V++L%HWNR-&PyUzYKshl9g&Zm+EC6e>WCxDtC_54+;B1Z-&q9Cej&6q&#EJ|bQ7=zaCz|2kng1oRi5@dL@EL+!O$n)K~IBCDiHD7AS+Hk5P6FilWq)JY-4+C$+_<8fppYC?IMiSNp5BE#AJVwp0zy3E1zN6t(#zSEr0G%naFg%f?e{FdI44q?OVZPu-++<+m``DS{q?FH#z}Hk7LcE`6&^G18TPGD4>A98)#dCq!)Jxh4(D5CquSyR>%I|g}E21-DTHX9<<623CrFHJM%q;QA_*w)IK?)O_#0JG1RmI^oDTtu%;5Yb~J_IFmM^Ftu*~Nq-%NsEu>g80Fb@9k8^Anabqo&%HqW`7{}xEkS<7Ty8q7UQ?!9?05e*cAZ+voGfPBu`8TUwu;z^?W7&zuqJ3$ynZ`pwKZ#57pyVb&&W8X?s+JZ;Z@hDfg_;YFUGgv{b?-cH6ExCfxI?Ifm}=g)yOahn$5~NK!1yNlH_=<$yu+QxPq9^Os)#lIB#3l-Uf_Ux3>Qi3pt!pPWqFMf$DHI$!;ETcYDMbRq`5kIfCinHMX5G$7N{WPaHa`pH-;KLj*zC+zJ4pgZr#$ZHCGjKuMJ?<GpdoivZIFIX57kLt?QNDnvV;n<s;~B$GMg_w~9huolLNA+e1Z^>d2p3I}kk5<v;`t`O{Z(kYV@)Al8NYCqH-hkJga$<)m=#vJFoizTHC&yEPHRTELko!prtp22iuZNH7g!p6rZt%#S`y^1qoldZe??bCth(Sx&dkk0)y`4<JyLp;v*|8GOFGX&8GuB&~O6_PrC+>s0G<ei{@$S0d&d9_Ij*b?ZUBuuZh$u#hl3GBxm;)&k>wJ%124kPFkBy44C$"
 "n(#k+o*;KY1yX0sSp53~s^K1rBF7#?oi4$%L9VvCdg9->Q%l4cjVl==M50&e4q((J29lX$t@$_G<wE5z1OLOEZK~%!X<ea{EPngF1(_P+!v2(9Bia4JA&Y^}PBBevUpaaYI^BZ?P!=ezwDQGOoDFeEUs|irQJCcgNVH3d{SAw8E{QZw>>!vi&!Nfj?lp1?x0?);UXr4QCU!3*>j+R_?nH_+h2f;;kJp7KL4+nK<{rHZ@=~5zEV)4tR;Uo-C78jyA>hiLWk6;b8W_E3Ht5cD2WWviYVwwtylIMG!8F{dw1sFDRMsvNmU=WMcGqa!=*aU=00RO+KTo`6@sn$UX`J|UHeAXKW!gU|XO{N<G>uCRE0|SlfVmSgXueHVC#Y_$)+p<>{Hm#$NozE_p^A!A?c(9h8mPELQwR%}PlXa#|B|u=ure<UAH3CEI7vm6q-b>{nhle|E&#Fsk{1_6>8Ps1Y3$Gw$+5%@?!<o4i+h?es&e(1lJX2);*X<0!zXp>5|c#>&a5Xs=<l_U6SXBh6PV`O*cb~uMS|G@{7%5&%>uTzH}Xj{=wj=cX@q~fcT@xycTy!7j`rSvXG@TZ;-n6J02qI?BKI7Z;3C#^LsdeYK$Zv(;p{3=@AnnO=%v{9a>Ohk1i%XAmP~%f#MD1>OOzM}_=39hN~FF-7U7&AKuge2h`kzm&M89g_xBBpX@0V;*)-M*;;1QSCzdruyKtyyz}=WPyt}ITl-%-bqhU@Z!8(iUze(q!=zQl#nwNE;kdW+nAjNrqrnnsmUGpZGfKJY%-cZl<U6g3NNaxfhrN-bPE2k=gguw94)&8gFM2a0VeVu6>ye=}yLn~$rwH`hBDsMbLHzImBH{;-c(rputY49L*I&HD{h6zWKLMY>VUyB>iH4E+X(d4ME4ug*;%mZ4A^9<PU1U^i38^p95nkXrpIvh;aVnwKGyFQsP;0NW+?-~Cf_OL+oo^O?q->1H;Y`*2Vp?s|D_~?Rc|2n=afBlJJ-BC*Ghfy7f"
 "5gDW-9+Hv&HlxPJ)lVndl)34klJ7c=V!4&%Nz0jsQ_nAJ*CTRG<rRF^v%pMQ3W+tfZL)p6F4)1n6uZlw8txYC$&J;qUOj)1wCWIEi3OB&_$J>2J(u*Y@#{n>wU)*UEB1xY0v(kvnH_@bhCwPzHC|k4^c5~m=4pJ#O5F?ovXET|*ogjtQ7l2&mU&Y$urh16aUE3Ue`-@7Nfn+WU79!hEvpwas_jZNdshC)pON8W^)pq%#5fzI=3kZ!aY`j*eik1^JY4HvSy}qbvf>~D2yk=g`)AjwP&KZ@M*}6rN-AgOM!5y<Chu<WjJ<8DX~hM1O5HUHgtVG&tya+{q=AqOqv8+(V?KvA9X+(|d}N52HA*3i+LU@Td3W+OP42B?SMHEM6$Pa#|LHXNZ$u30iOqO3)x;U+N8h@bMuNnMm~$qhw%!aTmMfy({3u9&4`aG$OBaSYH<&Rlfx;%mA@JhWzY8U*uU9L31Cx8nX4Q3PTNpG#^wv@^_T|2A!aU$e0bYkHn1M_&E=wye=bARfG>d-C4Ku_JBjK?R3dsxZ4n>iwGk=}X_iV~5%8Y`PfHU!F<fEoj@R4mt&A^VBPrO4#{I);|xhT$Sn=eGxE8Bnyu*yIXF%V<-i{T4mNOo}=<4ue2`|jf?!95tuG4YAk5W=8F1Oj?9qsP>dE{+vH;?-4>Lv&hyBX|jE8WN9*#lW0zKIah%%t>yOr3S^GMA}8PATM)irP0XSXNnurnJg+Mv}Hhpwz}`iCb>&1I;R`N{I&a89Ga~*NFO15ME68%Z;aLzk8+;Hst^Q{h>oyJ$nPx~2$tf?{}&YZR_LVizIP{yyPYMQa|XG&a2F4(`-Nd%Vyq)k5|RenH0F3DX)?7$4&{cWs*Qe!8Z@?$I$Ya4w`u66d@dkqz|ESSF4X9@IU9Kd_a7DcLT)Yz&))b==kDiV!oco7gzMZy3pJN_QMM_)qD<Rd%8JUsvpa9ul-LTxvdzUk+Q)7nKs{nn<ceiO;?qVXn?Zbd)jWW)z3F78"
 "v{l%cz+m@oyE%-$p#>)Q<xCXUyT{jQNXsixdB?`I@84nS<T=D6mWuDzc?%%lcb8q;a97xL8nejzS}Xis1Hro<#E^l15r_@~S8#&FJN(>en0R4nLZ}ieV*;~kogpYuBtW|Iuqqeqc%$nize0xeSZ=z6ApDDr38_j;Kn~%j*BYcB+Z>h==dn*>gIuE{+97oB-6=;W3pr%aFhAtgMrazJzZVlaH5rctrl=lEV)`%eTJ(i6MI{$1{8=hcL~Wt!DI5K<rbq0*>)-b9|5x7&qh&t>=zf;J#eI0Yny;0a!7amqRhwM3@q&7Mqs#>hCY>96NT#=5*etn}-tF0%TvR$3K$Pq<?Crk2s`eYe&En%tLf5ChswC4L97{FQ5K#PFe$Z^RefH}$(z_*d^J+LVa$A!nv@0c{<*+l@_2NUnxRaV$5$E;vdD1SiE%Z2*bx(rRBo>Zam9gdmtw%Ptv>zWfj8EEK_&qdG)1*f<JTFO@@QY=sUojAqTFpi#pHB+0ZOY;U@gS!oCojmO8d80n?xVIX|E)8CZLBl4H5=-dBHjFYk%ncLr{e!a3EAk-%g!iIxsqF@egmxWEI*vTeyfT#u0I@g2Rvcc{8_UYN~J13QdwIF_@+wLeRZ%3Bj_e^PLXk_v$4oBysXQlffeKCIeqvN3WWtunC9_3DHDyJ#hwE4U=w_B1i`x$rHMT_7P^r>iP|eiKA1UXtCj?Y8ZtwT1IjWg`gLTZ|5Ht<C^jd-E)dLi{8V&MQ#HiAZ@)-RClx@T;<IV$jqKhv3p}rZ-Fa#uH`KolubKHeyL_dt8^i=9|3*>!6HF}V*feE*CEgFZXsV}$sv_rKWN-#zjEXO@?$Yi~tE&WVO4?{hMvAgeQeOBNlU{~ecJVYA8r|+^2)x&0VL_EXE&>6`xO-Xf%$BY^URFBB%wJf9ONPrc&+Pyr=a`<|Fw2sPHIXIzgkl!*A==u5Kx+1oZWyC}3qZePAN{X;_MH+m$?5`cRDVR(PA8Zt-rN&#0XnBE6e|aX"
 "1M(@o$3|)UmMV%1;!LmH+;1l(anbYRnSSUW1HJU;)L$(!7$`L6!omnCB(pa(6#@;h^u}nYLB48`J+Siwe>FBc;7n@;#4yaTSc{@@B_$-ChLH)nXtrYhkwIq(MkD2i&fBrlzH@1|Y^8#-Sgy8PU@)L>dDH+IaZlyv#O7>0fU;L1Bj9B=qRaNT?`g)>Km;?~)CFK4buT6Dg0wYw^DbzEB%7PJTHA^5T^*61e^urI-w6}*J_p5ybH0z?XYhD#z4Q>h1{|w_=Fvd-7!1{9lt67_`uq4|=BkIJZTaN!0C>XZ(I!%9p}SHtsoG198)ws1tz4M`Ls1@H4G;tW#hIpJ1I6!Cm0a5e+Qyd%zbM71j#KyzGng9xWpGIhwwTeMZW%&3D+@ltIcG&X5+}!ASJmMx98a^M-HMw`nva8c@Gbf%crW$u#I3?0hR!n+-ia$^I~4b~Xs$jJ4n@)h;Xy7;8H%+QWEH<Cm#DTiD=X0p(y<2Jta4I7Tn)lOe?DA5OGH5*`aj{TcU9LWK~d_ZTz+%Ckm7me+U?Jdp`D)`L-C0)0%USqU*q}UyoIed%1Ts~wpdmCmurm{UfDHw%@xW`9nkVH71~ojhp<apxfkFv0o3#QH`-S)&OZ8?l)?+tESDQEm$$R@e%yvIlQXupV)mMmi0T?f#SQt!m24e(fmKjsJJ>HnFeZ@>$YGwO6f4Wv!SAZl^g#xiyB?IzP7fEg!ENWDyUdP5!oeMBlFD^AoD-GCb^N)E)ig_djEZ!^Ba&0L4R6EkR79$3X|9KbD9)=&WfUUq*lw&8Xtc;dW_tq;fhDBx-A|67aM!rOywH`WA=)l&(~4P~R#VK3aqTKwRY03C{OR*to++YUthQ_4<!(s)?Wb89L1>8JH#R)<r1mz+(cGakPfqP;FS;l$0@2bx#Oh_B%v~V6)L?XJo9hGr7M$u>vlYXK;3(!!2bAXkHHzp6Fm!BW0A08nCwJrHRzm!N<wc~0dUt%XJi#{+T_AdLvhFs3*34)dcxL#+"
 "B!n~{Fy3xd*9$@u6S1g5MJNgorkF9}cumxD*4I-HWO1R%a#sq&?0nCpS%1QkZAzz^5sH0cjQu_^&*NZ3=AVq2<VA1Ns(Pxv7i^ODo+3fw{eg5}sd^Ag{B8#Rr;KvW#p42dlt+bgX?p?eQHna)MjFUb*i=M++=Xh5i3wARK6!ihmguYvppIN1?p}a((`!!wy2gGv*4Nk1Gc5kluB(68GbLFO2uBI%qoNbFCkB0+>s)T2to~3LcOMt({X4q5-60l2yv|+tt$|Mz2etvi)w`{6Q4H~6!F}{H=&)@!PAZJWO$HT=we}FT=){WHOL%lTQjs1ztpmjyLA)*u<Ff=!%Hw%s;!EV)pNAgqZi!pkN0#POD|>@JK1EwD-{%$+(XFATPk&f}_~blr-f!s%8n(3R$?dj8rvd=_36cnZVolJ?lY!$R{xDemx=rM#v)6L0YCU`kOm21=;0aR5lyheXN!F}aU6T;iI}i<5_j6?PRC4u7SY;bpe05(RjPg$Mf9D^b>GC(Jg;xw8N*UUFb*YCFRCxs%)`OW~sQIV>#Q#}z35Y9{+QnAMy+gvLkmtN#+Xqk=H(%e`zH`fvo|(Xf8q<B^uUvC;M#hfQl3Upb_+lU=il}b$Zj~e6>xNTV09>d!8I$r^;Ib#jgM>kUG}=Q}w!JMPV|G-!39fP*)yvgfHp4;mbEJK8IJdReppWc~R5vu%g?Lr^6nO2w!>hvZSLn(}DJklljBRbVhGm!ru1&D{kUY0om`Z%&$C9_pN5`0^YGNdRx@NMA$V7|ZkUaSKnSwsaUkSktYi3Z&uRotFvt&?n95uQOx$B=pBGxJ&aHUn<)nZcuZt}4SQSz76HUoLdOkZ<DFtJQ@aJ7>{DVKKET}WhRI$a8SPnz6gjN)$kl~%?55gmPLQkF(0P+TL`Y)G7g(A8&q)eWxac5(V&Jh=R!V-!pAh_^NL==@vV$P96;DyUV?*x*7QFRL{aLfr)pwgmt0aDYUa2v(KrxHE`*r?<OU%424oQR?H3"
 "p9@-_fxyuMdMTh<WJTrXs(E?FSwAQzlUOSRo0Q9aB7VMuTC&IkvxG|-)agioR&S>PaIp{EJwPnwv^W2Y7P0J7#*>CYX@J>pQ_Q+&?W}$U*|EAHH0pPeiKQCL@Wk}CDT6>dd`Z_}L3hbE6<hkAqv<_1f8nPQC`#gqCbx$+A51NmGc3DcvPaTAv=?WXn<6IyPvCIzeKbEzE{L%M90YzMc6_O&JU?b1j)_&K`St*xcVQq6A7kyMpu6_Ft=Y&N3ux$oJGwp?9HS%Jp-_$xBLkw?%Tc9nS^mQheo1>=|4*(xlb%vN%;Z530~vS<&1YJu;RQ`TKXfpVC(WpSW~UZsat|jLZs-XT>>6&0gGGmNjJV{ZJ94`C9}WELc5;+<Ekl*p=ce%1sp{0a=`%C$4FZec?>k802wk<s?&&jB3_furO+Y>E74yM*_x@f6SBt+Y6OOV(ex&5q>AhNIP1h{Wm3-R6cjTFs7AsE~2PvqvG*phxyxrc5`j2OtcgrRm5HQAySkBG^Pu8wqPUKONaL&e^-y+`}M(zClNAY`A@I}9e`2$}k9f-xfFWhO$nRx-{f_JI%26YL05~S$8N48l#FcnQ+24B_@f^K;G*{Fa)hWf%+s9zInkN2VUbG9gjRQlQOiK^3|hem$RMC4)xYay~W(yZ0@sbSze*PQA5?qyXLxmON2(`Xt`X#vC7Wy|U**<;LJD#U~UrXy3yr<UsUgy+zx_kF^7p@gS9OOwwPefK>av&bJ77z0{^?idT9pue3w!Vh9fj|xKaMfYxA9aB=hlRT8_-y}QEy?U4%H#J6semdC(2{3_n;M>{n2Ki;7kIgardxN8ws6jP=)hMG4Hfw`j3-j{6-LgN9TM8UN*t+e`tx;&qZtv=;2kJ>v+_1v8Xi?h8m=DqRZPJu5TcmfO@9Tum0Mo+m&s;!pO+1n4lrsuk%5Vx1rWt4!;GL^np&_Hz#q3c?l$ij%vC4(SQH*>EPsY6r;H3K1R9fdi)LKF{tQuj~r+vB4g^P0k"
 "HH;-+nk_FYRrwvxe$}Be^_N+EFiR<tgm<xk0GXW7N6BU9T+-J1j>V}qajoU?wvIjNM~YD4o!#J<<624fUpj6@o-93Go-`_)WO>;SUlF7SU{;3_&=vdeB`-v`#W~x2WUhLCdd*dz_7{$>jed2y{of`v7lhtbM*ETfvV?|Fmm*2XnSx^{I$ngZip9e|p@LT2K5jYmAQCB{_2)Ur-p3!JaU=7ItF&Q)=6*fLE!pFzHNHcI$CN1$&yra&Lm(K}r71p*M1pil3!c3)=Rb|&PRSSr4D{sR%Wr!LLX>3oEZR~}Hv1(@C4+|HQWpVq)OU(!0sRj5yANA0uHwWBo9+n}E~?u5oK|c{bI3cxB3w_dJ9y-=d9({uZsB>hNhOPLR#%uU1TW1YhkgLpCoS4FY`r~`%{8bMmNgndOrS>0K`9t5aN+CBtPBu)q4Bk6i(<Ub#xzzSfa@oaIzy2l7k#=3h*0+IbWXX^@pWr<1`pPg%~~14lt}eIzl2CQb|wEVhG3c3)-o8@NvQ4z=3(Fs-+3worJ$e|uPC#T|Df>55&QMS0Oalautssq#qv`1^@STGr~!Dy#KvL#wvki=_J8c`41BW{nOCta%U^2q6lLW1kpDzkz35B}E+e&Sq}4QpzO@~5v@6D_?{8@iI4<?;DoW@MKZbv;u^cWZ3rSTG`;R!k;q6+JOG$TX2hH5V490%;Yn{l#-JhM0;@}z(B(AW$l?v?StSJbNRO%W>iS?Q46KIuR4P@^{x#N_G{6fwAahG56;x;Sss!!5gA`r>xn^qQlm>_;`v&hp2Kzo=cGI!{)&A4J@vWlOob#djgPChwCRhc&2xoQ~gDFn?yXeAj04;YV9Qp82#K#BR=+bHC998T1>)HAH!{a=RA>_28X#`)?!%;P{?gZ{&GDnmT|oV0*^{qs6mdz4ykZoJ9qQNf<n_@^3J*NSWjxP~ISB*;IdM)Gr|gQ>H-CHI`KiY2?{=UNYH3-g_QQ$%$Ucq{j3HEGheZJ!qeD-ea(-KlaJ"
 "<6D9D5C~_tK^Axtar%MAEGQS0=&3v-Fqf8MB96x9$05vVelN2Mf_Xh}^kHsANv)DhT<RhGkKH{?Cni-U(DKF`mwiE`LYTFLY>Qch&vTt~j-Ib5o!!(DRn6P%Zb>y9sG5h1a-H_vg%{PhcdbLXHyj|hKVr*}BN&f4-Phl9$~RQPfx%?|=-+gm4T(t__6(1rOGxU*E&cF)&N*n(pyXE1LT7ED&RWp!IT7;k)&9&_Vz<pO1?=QCKnGsVlA60>29@he+ZCqx?H;3DrJ32hN~&3xWC6zpy~{Ki@{^7Pp$ED&b3Wch$=3*;XGavm%Cj+uS$%W`46QRM1z-pj_L6R7N3V5`(oQ*w;iUYy>CUO-b@6P5^861(Ep44$t%8g;2IJvdT<lU&p#9A2jtDYkJHr?%n2ZNO3I#^T@Cv*E+Zk@j9HXu25|JhFU~0lRjOu@Xne6rVOzY3-CoLDW5C^B-_2g9;ux1)S!$7m8uZz~>AF7a{TyeTPAfmn2*Nc~>xiZY`a&nH&IGQ)NzR!BL7F&jJB|YrqxgSdN@7ot67&aUeT!3qLnX?{R2fm6S31p<$#i`)FX|9zODX1^EcE9&%6*xGindDIXzv{9isKoj(krDR?sHml4{H^8>Mpc+=G?d@nptW5{S+(Ti?e1%AM%k0RLO&w>)SmC8>+r}VHKRhw;KO87RE{|qH;4x^B5^{5tjJ#E)ujZF-U~B=W%y8e04|bXC*R8l7$!l$pvSZ=vw`l!Mn@ntsDnA0u4}`0%0vL6Y`TI-)^gVCV9qIlJgi1wG=IMutwA{yV|WpY(wZ5sQU_txB!S5K&#9~3&(_|%OB-4c&iW~I2CkLW^_JNA-5*CRwoQ<pG|&RG99_AGz~pW|BS=rK6$EQPGBpagRiruJIt!G3<!7hBCHo=GEmWLxf+qpRkA6ngf}ysJz$d{d+m%Bycj3nu#EI3MEh4$QKMr;@sCq8+;StKv-=P>}Vsn6qkt8R$r!ebi=w7HJ0JPR37j$8(832^q&p2S;"
 "^s=wmp<;tD=c1>LPC4Wr9`cx&63HHNY==_QnKYOzw6vBX7*1bk%oq{e#oCv|ZwdBUNhqh&xDdx2Mol(D9c9@Kwc+B~cw%ImtE(AyE4s)P5<<(EX)2)b7@mS~UbG^k%oX`LGI<WZW+WRielh|={(E3y0&g=hGx24ARwg1AUq-x2t@I34fQ0G*-WI_&pb^}Lsc<PFm1zZ4dvrZRgIaHLK4S^SR%twKEl(Ta`NWQvnU*C`3k<m#FP0=@)fmXp0^2QxZ{)G^Z%>g~4bsOF;M}6KhZS+SlM$YvTzWSlp@Hv1i~8pHBFMZMe3~@YlDG3E;2RI#V$&SD%yy_ytQuT&HuMt4>%z1xnnjnWvPyLX<feX9PCcXKBd4I#ZF4AKHU6}4M={WuhYCxvYV@Zs`c`$A33|CjOzS8dGaTfkWZe9rU&ItzlX*o2&!tv_-XzUkEyRk0*PLtL)0@=?@qRlJfXDsDu8d{5T3DAS*m40mG{Wf?oB@}NgtBhvy@5}bhi(5hOIC@5Z`cxP?8k|KQNCu)TRrmEzN-yhzYAU3Ya3;2a2|ZoF>Z2M2u|-+p^MM6vfg=!`9Nu}&B;1!QzTrwhLO|aFjy*_wEG2zfS~>Yq)oHm+4KU_nI`J38QW8kV9^bOC`}TH0{cV4>9qZWiO5<Otkkk1p6xVq2*?FcFq@6(a7h;a7`q$Hi3(flFsCP;SQP17{b^l_Sv<og&cWHvGA>&w>)rDz7hXRN8ilucICj5324U&D%J2=tK@-1~c|za7OA?q)UYDk8Q1k(&2|Yw9ndnDdb+4ta;wc%vp8P;2Uft}tJ`5DoDnt-p&)0&nti^U-pdHePPp#nMCrcG606-P5@=Z>V+&1HZnt+@I#ileT5yaTYZE+-9Y;GZC&ZOcTlhMR%z}SO`v~0cF_Y-Q?^<eB_X{aE@R{kE0X~km+YZ#6ayQKsWJGF_hBIk<FxU!+1p3Oy0d7^FB_!D?24cHGY2x4>;`zB>&<V=w2AF?S_0L=|k`N=C71<mu6"
 "wc#J1s#(WeON&6%iF`Fe&rwv$!p5t+$~9-FB6@XLyhFKR%9qNqq^z_L$Dbpv`g^rI-)JH&l5!53514$cI{}_~A{nx|)Wcx_^5~VHH^C$#9|1=4^E#?`U8v96KGBDtuC?jBw|Anoe5|dN9qig<<B<K#YmQ3)UG)*Ac>F!(j@4G!ywp(x^}eif<PPrDENcY66@c1Qr6b4INDWddN+>)iJ;vLQ^2Kn+8T4(gnhSP}oWX<(O8(WxY5~xIs+%5Bw{4?vtt*q$axz<D<FRGxw;J~+r73KmT{HP#r1A)temaP6{3#L}E>U5-%iDfQYh$%=byHx7Gj%lpF2e-Sp>7w(f?#D3XcNY{Kd2&3wn;}g)3Q`IEK)VKV!1E}y+k(QchvI@R=;jEAYqk#MdQ!#X`8w3bP#c=N&>+f)VGvNEo$F^LG`X;ZY9E}4fKxxG4O~Y#~!V_lkz(bo{iTX`?)b#*^KOLA-JB$zFgYaAKb+`j@pJ`7m+t|8Mq$g;Nalab;%(m29a~)`e-=oY}oqF=3)+7bY1B~0l>kkr+m2As&9RVB}u#c=+$oOX*qyJ$GD-h86D0|L!1S_M21j~{*ixhn^r(&BYG4#cmC8;n9FzES8y5zA_<Ba79}7lCp$KFVHsNz+_(YBDrDw^I?n1gV-^tUr;g1AMm6;T$5m3|GTuVcW``wh!dM(uA2bO6AH<bk<H`MkU{7>84fi=@lxGgo0ftiFYqk;!WR10SYPVD0(o--mUw-{=#iECKKfsb*n3DP1y;<HB%ny?k7JVEFTv{Ma08+;a?d5<5@<?vBgBm1eYbrKh5lJM`3CT(?N6HzVA`S{_mAN3)!DpSo6(ql%mWuBSk9k#!_J3Y>HMmLin%a>-t3@=F!WKRx)=@tm{RJdrarx@u6|-ZLL+uHaFy;~bb3;3kQ%$f1uo<#=_MXxhm&PedzmQ~_v-I3BZx-rjg6XNGFP1Xri34o8FkV04=Veii&){AfXAhkMsNQ$v+~XVM&sXhBHonn<2)<I>"
 "?cCNR=DLePS7mMUyrid*A_(n*!d{ng0oh)j*$Se#3+>Ji`gyTTlhL1L_b^Zm(cZM+q!;>jOm@DH1VtLDq|$q->d;@|@cIuzc>A2@*r$rso)IP(725;Q)2S*EOV_`s6Hy&&A?f;O<6KWca<T4+PkCUokouRD)lJeDTi*z{&p2K1<~%qFpa=p^Z=seq@PGP&S}qW2twh8;sD5&&>H<%iZ9vP4LGlqorYQ(PYPL{_5ed%f*QT|BAhDKb?j5IgV<WCKBa*wBq%bxMA8D+@zMR3mvA6sqsQhC_ruk6c)0wAaNU31!cTPSO9c<+P=CT=Zk3S{1Z@?vj;3Z>3QqRVAvdbqsRwr>%(}RW!={#WYL-gwS#A1ApJ23hzp>;g@7(H`yX|_#Y)uD<_<qFOs^)IoY#sN~*w-63~#+T%Cq@-S=&oGV^E7aSpt#tbT;;&OUxT0QBqlfJ(hxD6s;ziq+(1zw&Ki;6XYP5H0wc59%8f*`lvsvb^Lc8p45|i#s?li4`Nv79f%P`gJL8v(n*c<On@CQ$m#+KJ}Dpt4gtnTiP4a_=YyGhR?$EO*x7p$-nKE7jOvLNQ_ANMP?h#kkH^P@fNAOOlovZ$nDX`R8X1DWP4ono!c&`s*xfhlR_u+(UTnSRzNO~2S<xXB7ybllw2BTPRaQHPO(en+0zJj*>e`A2=T;3RX?J!R`7nk1)vh6l6TyO_n`Qnux?KXG%eZCqBth^CE-*dueLZpSMwCe~+2u*M+^UF@BmagpzIO6W)mm?_%Qfv2TF?jLN^Uvo`cN2IS)^+dj0>0wgp0LoDsZG9W|iPtZz&OnR&TYMQRjdDmXYvgITdF3n79OFJ#eKTl6S!HVb)xYBd5rtgg#J@#xd<XpCJZGu%E||^24@@@mjbbdX-0sg_Q$i4f{x9}IfC#q6YxXJJP6LyB@m!Q`)dwSrC%m?v*#OnwD2+hU7+p0XO`yLZuLrp>WI${9Hh2+T(o|;#WVVZ_a=snP(n@yvX;C<+sr8uHi@-|A"
 "{|E0gwN(wx@T5{J>*9`quIa~i2Xnk)7UCspT%-k2#2fVLbx&5!!Q-|Hh82i_xAI2fy?FmLx!pjj*AOg0tiwVA8(E^B1U@YqMmVGnB~DcyD`^thq)ICPVS0<mN{rx5CK*y(REJvuOY4U&U*s8rq~%93EWcl2+w4`F5UkmPaW3(6It}@j`>q#uK!A_QTVsS_!|x5PH`6;%Y^2EeYk}I;Ff@0XZ}`>AQZB9S>QT;;T5}Q!L>2rQvsLp<|NPjHVfl7Pa!Z=0Ud20?JshG8H|gY-n~eVxzQ)XM;Er&cc&?OkC)=wp>^XN#AAB7HKRqCm{^y&yErK+y#jzG7cOCstzw~MZi<WO=BY#8$w!thwHh0o@+z;M7NiIuXRgCc3g{DNj^WuZD80I)JDr(7Bv+fX`q7*rr?22MI`=G$Cs>lI>r!yqmG+qC7mA-ge(G*~d`PF9T-x`EmKD3xTC+bNW5H%S}>Jx3}1)s!=dM=+yEfe4^5Ka40r2Q*7o=Uc-dCyJ=+g4G2AeI#}Kl^+=!X5VD^QCL3aZI)PR}Z>s^y#oEJXf9n!0MI7r<eh;CP4C)D4FdC5$E4(W9DU}a@cG0x*n?#uXJz8fE1)Bg*STy{GcH_&LTTte{tMgh9O4nREe>!0+9PH1nx@EJk_RI&-vE;qsbfaTZ)()T6WGLn49v-Xz7d8K*-b3Na&`)YTcT?Tzr6J8`s?_dLsm$VzVLe>DR1oZV0h<#cT}`An(Np><7C_xMkEu>s(}M&xp)Xzo1-m+=5I(Ai!Te1e#Ynn&odgWi{2B1baRLy;1_y7N`w32`5QZeG8700u{@F3PVpVW_J2GwWu`BFqHYRye9&@OP93+FL>djL*3h(MeL`Gxf@;uct3B6@SG~>OzD|Pf{bbC0KiN=se0(1kOY>RCy{RKWPsI9aOD+Wk5t-RVz%tU@nYlAJeG#910v_7=ASqBzZP*rs6L(j92l`fe{j&2SygSImkDy(XO?Xn$Q$T{I<JtUn+>ld0_tMo7Snv8"
 "bt$GFMWoj#b6pmv@R)7Epp>KiQ}ePAqGbz>&+2^(7T;^4tRBpT_1ktn3kjw^DU*I;H*R>aXb9w>WC?SfMH`ee7S+5ha1%#z%ieC~0x53mO(qn?!lyP!N=Gv%20G*@c11F?jhL^|rWLMx6Ql=)4c5(e^Q%kM`?|k6T>Sa#kGAc6kR19boNs)d%X^GiMr*QyB6ln}g4+TNOPFeE!|IuHA+of<?K1tS)crfa(Ib1gug^Vcfo7|ML#H+FE^R$GM-Rw^4rnjvlZ6ceY=>Q2(3!h1Nhl2`VFWVoE>vW1Vx{K+no<RK?7Mdy9aX0^fYlk9x_CYXNfA~8geGeU;z17*(FlDjg12T{?D0$WeO&s|B}e<S_a^vTOIP;3`gnWe)Q4MJ>!7Fu89H2$C0yE4xlHL19iCEHue9iG4E!ZmA$xNH7*q)S(%GYH_I7<943YGi++X}RNVK^CMpr!9-;p3D&3T_9HDcdPV8qhDR-gFgFA}_(``EjtdOz{J<_cL=ZM9fLaWMkZFe1rUZgj%3dB$kh=I8Alh&%4HY-Iq;1mJ+HJ``HC2PPtYWMbD53&)pk+U`-$wZh+D@)}X%&9@^Oxh;iVfW6;btPSLg11-j==X<Ev1le|*SNlvoOO*M){CMqee;%*o`_56Xu~x=XvZizn2?=bzlkx!%TXcv$Ym2n%QljC2DB@nR^ya9T8ce8qwZSf@;od}rx*U@Rn=)3nedE7p8G$A9_A=CsB0|fQsAt4zw&D5NMPUIu%(PO#U^xTK5}Dm_Z!ppWwnWze+eE>d>9IkHcq!~F8O$9uHg_?)a}E1QCM!`_mq^~n2ZU42ic>^1tl=;Lvz`E85jrV^$R%-9t^Jblx|2k!)tW<V0K8>VWbZrP1Ly3&lNB-4?;%$!LQ@GuSsV*Dl*1VATSftBESq);o=5h-vm1et>{w=1Tcf+JUba11-Od`4DoU*If@WWIe(YzL7I0C^!#*L5u1el_5m>#c7px`G+T>2NENb6Ii6}|rBF(I@SxFo<"
 "2^v<hfKB+f?^zB4?twK*4u8IoZiR$$#F;Mw4#bvm3)U|F;W?l|lvIc)E8baTXakn*rLGU815#FZA<kvCV`)1u++sTTh<Y{Ryx6oKy+b%cH-(XHq*{esMeAQYrcpo=abD)7NIsnOtCXoe)rq#4_!8JCSlk$%sH<BSmBE`py@{MZ?M5j3;IC!BqlOSUxF`Alna96u^VmVHAn{IaoMA2HRe)?*mI3FkoFXw8hED91#v;j~>@*n_JzbcRcwL?9XykVJQ{hQQd=MLbU(b7eM}X1DDah#tN~eY4r#fk`UaHZinZ>IJgJY*e?;{!+dBgX^<G0oT*{_aXA3gYDPf?=arzg@P$n5#;0CoA+M5S6)YRhh%A~X+nbl|)=@rDx)3Ul=>C`TE<PQm4AX-(U{BpR<}>5fi!W4srqSX#oTQ;kAb(+`K4L>$;<Yr-_%8-v7^vnS{X9P94Nt)ZOcI*1g#-gd~SmKG=c%WkOP>VzjxiRza{`S~nGKvXpiOr@?8s7>5>Ov~v0scR$*?O!p*={_Vi!TgXNj2>;O4VdJld#?Q)M;cHg2ft}oCh?mVB7@$k`b#1EWZp3~BT3ud5}o7%%0FDF2crWbkbsA%gf!6Go{~scRwm96<R+zQWyC0Xk2~GvhS?HU^b!?wS!i<VyU)RY;BM^`O+Wg_w3xZ$>^NCkHOza4F=1y%Z-RE{4+&+2*#OC`=m{x;=H{D#XG4Kg%4WY@w6?(u1|&T2y8*eXqIBV=yN)^WvM>L!+aeFPuD5agy!gX<bVgW~mSfIc&$@2d=(+t{#@cS8#HU3x#w#TEK6hLT6lGdcfOP|?PuT)SYLNfpCdwj>rOJ9U&=u7^?#8Tinb#Q3ZB|T~l`q!iE_O--l(RdNa6M$s)27{f6s~nmx=(kgG?6+im(fkaK7U@vGI@2i;|&zZ=$wK#Laf}?(-z_oO{^N5mgGuVi_8nyG(jsKlOJ}%%MORg6;4t<Uk{#!hiUA@%Y6fXJ01ok0_W9gQGbbc|8cbbtU3g)"
 "H{au2l=Do{5}qiHd;NrvC55T$HT_UejPMLIajQsv+>R#NH+|k96dt^(XdZ&D#qp1fW1G*1Hc651Tf}735Rp<$hO7mUl%|O~;&`t-GP~#LzJX-ZOyux+myKFwcm0gmd9wgNC@djE{hr1a;NpTM>_O>5cp2&&yqf7J+BPKH$qrNe>TU!=VJF<$v`H630Gw~w&P<N`0$L#V00@4l5qg0eHJ%%yV0ec_2x&`($+01Z#`G>$D5fwbSm{(pcj&p%wh=&~3ompzi>19(u-7UJwtV~9vOs(z!CF>G;6t#?qMF-DhQ1gFIoQZY=+K|<@Y#D<t)ot%5Ufz6a`#J$pM3sxjN!WCog`785ZQBt2qV_wzJqLozIr22gE%uG$m6FmoqAringVztYR>Ev(Mjr~#h3Vp4bEy*EU8_bAa7&M>pF{pg7~m=i@Ba}i~bwMb%h-oMeG12(%5k@wko#BH7j3?Ysf!o>Zhpo895uq#S|O4k}u_3QKEgzMC#H!@k#Et3Py`PL=V-u>Wn4VVp-}ZBj0NtuAxOq(B0L8!DR0w*DvaXcDZY9#e;^XKx2s6OT7IS;N6F$Z(ZOm!`@=)xjj@l2X4l%Q)g4UekrR%MPlF@FZF}nmD>WR4Y}$0^K%W^QgGl44d+$fT0hb}nBneBt)Q)`f`fgURgTmOSIr1E!r*wHy1%A{U#Ls{$ACiM-b`wmng>K4^~X(%sQHg~z19@4Afe075|sW7Spl7S_BC59KYb_doJRtYvw|{umLMbUIOfIb9ed`TEcu%7QLPPk;?AEQE=)31TNp+;*zSJprPjM4T@AngDz@~=YpR?Gp&fDY<@KEU#3@}?5@5vV9iMygcqcO*Hcl_mh2wE{l7>nOtv}*sO%TZ+=C}M#Ol(70-S;tJj=s5)m*uVlJlqFp$#GkC(XlHqtemPlTm5zhrdJ5#cLx~Gs?qByC5TtB2UpI&>G43tJEX~K!&EJYgN!TjjwCy9omW^ZA@UMQNpKyT8}lAjtlm9>hgusha+Q{v"
 "Lc=(RNZiE)7?={LJc2d+EV`_BydKsPiqWL_9IGJ8^d^l4pt`z0S77d;cQ3>Baz#bJWH<HBC+vz2FvjBo!M{C{OBq3(OVpr&M?!euc|VZ#>6dNAeRI;YDK~=H?d*h9XQqBK&_n}-GkM?SQ>D#%;<!6L8GX#NQlt{F8dtsvNxV2o#HYMJ>olz|qQZzN-rtV3gxvwc4vX@Ui6#*G5JXzqAZQR6Hd#!idQv0STL3v|+sCm)hEOgUSx?n(+uDv*511_F!yMDm*M)C?*!OFHSB}Rm=A7z;p1UYpC>r6LNrIbW?ZT4(`cwQPr8_TTd%e?Xs9p>lf2T~HR+a^jKjoU~3*hEFcj>C?zGWQO*7%<4A1A8a&7PAE89;>yNDd4pU*I6csF8+}B}?&Z&9ViF^ojaUM*L2`-VaCICAPwmdSiv=7Mwueu18xKH{9feF6Lr<Ch)nzV;&Z8I9qleu4~bX{jwM|yPHedSOr`4>cC+SnDUiAFlSSUQUBx91$c8RE>Q&;Sr!h;kz87-&DF7h_-J&>4Na_VjS&ZWqp+~=&8dwfzvFI(mDAyC9UT|h@xVkVSPZ0nvXIjcw3>&QSGL3kiB!WQ{$Atkb~sU9f*~IdLaGD?`32A!DFV@_NMm1lVo6_wRI^-ZA=dNd{Cb!m8C1aem0pHQd62w+H&5bU?NgVQAFYic;JoJ|n%WqQl70SY@0o{K23NS8gy`9WQW=?HIA-jvPf|1B_Vee4s;A;KJ39o?BfBJ!&yHiXlB8m0Rkyea@)-dyl8ESHM7e(5tiw1W3Yw(pNBMGo@x=a74LOvIi@~3)W0<fUMfvo9ty>|N9B}Ha%t%}Nq_|nThiO~%^PP6FnGwg^<Wu8#r5r4x>S)Q><FWmz-f3|1XO7|`y>VLaM?^^)u+VMp*?fy@UwU%6_f;)h>KF0u;-Bx~*z>wjN=<DKK^KzPi~Ug06WT|op`z80B|k{+Zj>Gxz9vV$h^TZbXA(ir3^P46RLTn*^<!zN6Mar%ce6jhWGV}n"
 "_a&fJ4IfWMUk7f01vXp&(lld%qCB=cf>?~X0<Zru&2(o+Nty%F$cIT!Q+u$Vm-P2;FG!Ya$~%Y@e$ig3EKCZ*sTSJlh4bN2n6`K}j_a`}+3Dcj7el-5s7W_8v$<*0!~-je*AOh(efLzv_w4x@)s~l8zG%8NX!qvmp!XV5+5b%>as9e_Te`xTmM<4bazM~3F*|ySHS;VAsIr%3-+W4M25P)2DH>u^zU#N*_Qrv$_t*t5Wbt$q+ENKj;nWpAFGo+_(QO_+Z8W=Kzo2rGvOLadAY()Wo(D_wbI-MHdAQPHz6WB-l-vS^7Eb8S%BvRn8d$hZz*~myql?Vx^@7Q)JUILx|H8+XO<$<kc;}yFCek(BR@A{>&_oMmJWY=7AWm#!J6Pd{E*)s@S6Bfsecv9G<fIq3c0ZX*aQuJuAk0k{;ZZ!jAGQ*}YXrN;Jd2cfw|-0m(`LdK=j$A?P~lJe*i3~8agv@H-1NQ3rDRsyBle+bqX0Z1s@ce<I_Y?IcNUS;njLp}5dvLM4RNXbil<|XWTPXERB%{gQc-(?8Xd@@3QWB)BUq>T&Q<11z&tf)M9Up#;V_apC!6nFqRRg-T>k<Qx|wcnGpN4n)jRZ>!(YIFK&)37vb$HqB3o*x%VqxmyqwO<Z`RVpUQ8tPK{OG-?`~W$b!X*0?~bxSM=&hMTKJ7ph!=!>k^b-~g0+Uvo4Wus@M7OJhbWfJwO9lomh8FpS5GDzByI`|_^4+uKA_C6Q@NX}^mW;!@#d6-AxpM8P_>d}REFw|usQx&VkEEfQpusrYQd;|IiM2ANO<3t-Sz4AP=Z$yU*ZVb=p&pVuYsRxYEF0Iidq4~Nv!NTE(0>~dcc*v&3UbHt*IeKgEKe#L6X5h&7<w9vud<@br1>x##|}@*I)SjI;fB)@X>B(+NBJ>zv94m5JGICULUIMYI~*`%2=xHju6X^6%4HP#<m538LcA5GBL|>o3$&>j6(iNr2%X-VSwmRWG~_*mB1VV#e{S%pqdM*;sUC)"
 "bRBp~Yj)(0-GO~j>~uX`aMuXx<@ycnb0v+|BT#IOMpPt5+pr{`j|kqTeOx5+K|(cAvB+<Cqa*seleWglj0Bebm9gEb5N6%W+@aBL9^9{9)?X&z>?fA&@tjApb1q3zGQ5q|8+7i}VJ}FmN$sm^7&f+aZZ+=e9i3&P9Hqmvc6)FSiY23_r~@hQi1>VH&%}WAqz&3$E9=Mv)R!58-93O=bMWannHnGz4*fYcnwXfGCZG$g<`0O?B%@j`ct22gew|L&h4$C>)<1V#cFF3I&vBhFOJ^ahqOEr3a@lWSZ<s@)d02@Jg#x*DNhdi%<1g`{`a+bn<qI%OYef3;6e4S5M}9uA$M?~MWOd=`wIg{)VHQ)|kU~q(^_;x!>-v60!#BiK7&kyeY}HEwR*;to0Bb{=Oi<Cj3lm1aDItBX(5h0RD!5Wr8!A0a#iYp7_wG0+9O=fauf~HUkjk$L=CJo{m*QMEs|G9vy~oUqc|~FxKURspjE^%JZ*UkOYF$(OkU}4EeuLDtLxlR$zA6##TXwal2a$T4>%^9T6Ny~rSG*oTUev;quO3SZ9gM#7O%3FS>KrFg`9src%2x=Q@}DV>hDbNzyl?XBC;|=~@^+v^rCj#TqiQ1?h`^zbjZWE?9=sfkway0lp_-(<w|dVfal~^OLY%jLIua_HeZjUtHoKF}0rKv+Gu)7POYPZtO2C=ag6(1cT`TIMPs_sZ=XYX?-jrwWaT#peQn(UQDQdOn{^N=ePIKYsMRqEDN3WgS>98qe>F1LaJP5X<v0l;8%5Lry_U2bN#~FQf!r|thak<D__Az-UHE0g9#RPY=@W-QVFs{73ws<g)b8y50DcWsWA%T$#i_>%VSD<~gl(wPY6j2hN-DzGqJ?Dm*>qgpgVl7pHKn)nP*?^uBp=>c)(dQ<M3MPG0=@hWPP6d&%Vgk#$9d^G8737!aHORkgTz?=}M(HFVT7?aQ^@ny_$e?;^km9LJvb#sM!c>R`HdyhAJ%-SsZqeb&x=iZ0A2ltE"
 "fAD2VDnGtr=4-NU52TSW(TXwVqpUoro&yHFg68$sg}H|6;oN~#D9WwBzf7JGuE>Wz>u7%qejNAmNVD2(m=18=BMa<RZUg>3-<?{Dm)`a*{Hc+)eE^hP;-xqMCoB0?OA@UlD08-}T*XRH2o(yU7PEw{Rg{DH-N7Svp(@8otZhkSOuV%~jZU>8_1APN>SL5&IFXA-Er6iEV=4_MD+0199}1mPp*5`_a>pot!%%2SQrsbwV+FU%nTt4c8h&|@r4TdrtAY~C7nPB87r<VA!-f-a=Cp^9r4f%v**#&^CCWeBbM3+#P!x2xknb8CEn&x3nSBqoqgdaxMWu+ls}Q2$Kx(a=O{diZ(5JNP-mm%j*Su^IM1O9mtV)8>5Z>o~&~K2Mn3dqj+9*IOW^=J#30}_rns-CrDVsEMUFUe=B<5UhpmS@pBXoucs3hCkioKKV_7sBg3UbF(`nxyG3)^7!A8-0sCh~8vNz++Bi+LNjJulT<GgB7_UcZP{UOsK{O>GsebJ1m@xT!U6cf;sMF3^uZ1=T~5_vDs*!Pm>5WrD;WUoP@qBwoD7Y;zY7SR!aPMMBHtP`FKXl@bYh?k%gBJGeU-*s=8%g<$>0B3k8U)3-FC<=4bVHZV-OM6l=1j4)V8wm~onX;-57a$t`3)(oIc+O7@ZdrO4HY19(Om-@C+#UwhVcS-hq#`u^c%1h<~MHl!on{EyHSr=IxX`?4^x#}<8E9AAn@&oVzI-6$`jlz(^1$WvY139c<Ltl`BAgameqe4%*Wd1IL^fN)EX*(rHdDRKJhBirTtxFG7uZ<y>_ezx*v^iA0lK1G8GuJSs_h0Q+9quRt)eP;@(!VG3-ZwqU1eK?(kaYaDuxGwZFQgSONV~E=RE`z1YlQ$OLykRmf2a1i6Jp9(@11QQD((M1abq(LH9X)yR~~GY&CQxw!FYlL{L_gYwEUPalMjxW!KbO9>{I>>9N9zx<<}!bNXl#eV>CAy`xOJ5=TvFYP`f$L9x|wfuF(o0blVo^"
 "6@DNd&aO(s{F&4OZh0Je^&{~8q)t+%g3j8+b@4s1A4DKAfQGP9kGKBt)0mil!fGa3zGzE&Afqxml8dF*L2mwj_j2ZsHoJuY0)7<(iSoo2WDB@RhCZF)S_z{V;b4!lPOZZEAQY0bw5Mv<$oq^nW4INC_N`h4ys5ai4;>g;#4rfT5%M$?p{qjp1h1{dHo@<!;{}ANK)_G{DjFAuYMwy?N{6#WIOwB_Y&>o(530p*Jj0hB1rxF&@$H$;c6lAj^%1nd2v?;DtLBM_Zrjyd9;BsfcbEVGk8$eaw4A%100F!80nYXYXV-+gvBYQl0ssI200dcD")
def _load_embedded():
 import base64,hashlib,lzma,os
 raw=lzma.decompress(base64.b85decode(_EMBEDDED_B85));parts=raw.split(b"\0")
 assert len(parts)==3
 for part,want in zip(parts,_EMBEDDED_SHA256):
  assert hashlib.sha256(part).hexdigest()==want
 here=os.path.dirname(os.path.abspath(__file__))
 for name,want in zip(("routing_check.py","routing_check_b.py","score_check.py"),_EMBEDDED_SHA256):
  sibling=os.path.join(here,name)
  if os.path.exists(sibling):
   sib=hashlib.sha256(open(sibling,"rb").read()).hexdigest();assert sib==want,("sibling "+name+" differs from embedded copy",sib,want)
 ns={"__file__":os.path.join(here,"routing_check.py"),"_B_SRC":parts[1].decode()}
 exec(compile(parts[0].decode(),"routing_check.py","exec"),ns)
 sns={};exec(compile(parts[2].decode(),"score_check.py","exec"),sns)
 return ns,sns
_rc,_sc=_load_embedded();pack_priority=_rc["pack_priority"];unpack_priority=_rc["unpack_priority"];pack_pending=_rc["pack_pending"];unpack_pending=_rc["unpack_pending"]
routing_protocol_check=_rc["routing_protocol_check"];score_check=_sc["score_check"];R_ORDER=0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
P_FIELD=0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab;BETA=0x5f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe
def is_prime(n):
 if n<2:
  return False
 small=[2,3,5,7,11,13,17,19,23,29,31,37]
 for p in small:
  if n%p==0:
   return n==p
 d,s=n-1,0
 while d%2==0:
  s+=1;d//=2
 bases=small if n<1<<64 else small+[41,43,47,53,59,61,67,71,73,79,83,89,97]
 for a in bases:
  x=pow(a,d,n)
  if x in(1,n-1):
   continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:
    break
  else:
   return False
 return True
def factorisation_check():
 fac={2:32,3:1,11:1,19:1,10177:1,125527:1,859267:1,906349:2,2508409:1,2529403:1,52437899:1,254760293:2};prod=1
 for p,e in fac.items():
  assert is_prime(p),p;prod*=p**e
 assert prod==R_ORDER-1;divs={1}
 for p,e in fac.items():
  divs={d*p**k for d in divs for k in range(e+1)if d*p**k<=1<<20}
 assert max(divs)==1<<20;assert sorted(divs)[-2]==1004216;d=1<<20;m=(R_ORDER-1)//d;assert d*m==R_ORDER-1 and m%6==0
 for z in range(2,8):
  prim=all(pow(z,(R_ORDER-1)//p,R_ORDER)!=1 for p in fac);assert prim==(z==7),z
 a=pow(7,d,R_ORDER);assert pow(a,m,R_ORDER)==1;assert pow(a,m//2,R_ORDER)==R_ORDER-1;lam=pow(7,(R_ORDER-1)//3,R_ORDER);assert pow(a,m//3,R_ORDER)==lam;beta=pow(7,m,R_ORDER)
 assert pow(beta,d,R_ORDER)==1 and pow(beta,d//2,R_ORDER)!=1
 return{"largest_divisor_le_2^20":max(divs),"log2_m":math.log2(m),"log2_N_H":math.log2(m/6)}
def find_toy_params():
 d=1<<13;t=(1<<27)//(6*d)
 if t%2==0:
  t+=1
 while True:
  r=6*d*t+1
  if is_prime(r)and is_prime(4*r+1):
   return r,4*r+1,d
  t+=2
def primitive_root(r):
 fac=Counter();n=r-1;p=2
 while p*p<=n:
  while n%p==0:
   fac[p]+=1;n//=p
  p+=1 if p==2 else 2
 if n>1:
  fac[n]+=1
 for z in range(2,1000):
  if all(pow(z,(r-1)//q,r)!=1 for q in fac):
   return z
 raise RuntimeError
def cheon_recover(r,Q,d,g,T,A_d,zeta):
 m=(r-1)//d;a=pow(zeta,d,r);B=math.isqrt(m)+1;baby,delta={},1
 for j in range(B):
  baby.setdefault(pow(g,delta,Q),j);delta=delta*a%r
 step=pow(a,-B,r);delta,k0=1,None
 for t in range(m//B+2):
  pt=pow(A_d,delta,Q)
  if pt in baby:
   k0=(baby[pt]+B*t)%m
   break
  delta=delta*step%r
 assert k0 is not None
 return k0,stage2(r,Q,d,g,T,zeta,k0)
def stage2(r,Q,d,g,T,zeta,k0):
 m=(r-1)//d;beta=pow(zeta,m,r);B2=math.isqrt(d)+1;baby,delta={},pow(zeta,k0,r)
 for j in range(B2):
  baby.setdefault(pow(g,delta,Q),j);delta=delta*beta%r
 step=pow(beta,-B2,r);delta=1
 for t in range(d//B2+2):
  pt=pow(T,delta,Q)
  if pt in baby:
   k2=(baby[pt]+B2*t)%d
   return pow(zeta,k0,r)*pow(beta,k2,r)%r
  delta=delta*step%r
 return None
def toy_recovery(seed):
 r,Q,d=find_toy_params();m=(r-1)//d;assert m%6==0;zeta=primitive_root(r);g=next(pow(h,4,Q)for h in range(2,100)if pow(h,4,Q)!=1);assert pow(g,r,Q)==1;rng=random.Random(seed^0xC0FFEE);trials=0
 for s in[rng.randrange(1,r)for _ in range(12)]+[1,r-1]:
  T=pow(g,s,Q);A_d=pow(g,pow(s,d,r),Q);k0,s_rec=cheon_recover(r,Q,d,g,T,A_d,zeta);assert s_rec==s and pow(g,s_rec,Q)==T;trials+=1
 # s^d=1 edge (production step 1): A_d=[1]P0=P0 (toy: g), not
 # identity; k mod m=0, stage 2 directly with k0=0. s=0: T=A_d=1.
 beta_r=pow(zeta,m,r);edge=0
 for s in[beta_r,pow(beta_r,2,r),pow(beta_r,12345,r)]:
  assert pow(s,d,r)==1 and s!=1;T=pow(g,s,Q);A_d=pow(g,pow(s,d,r),Q);assert A_d==g and A_d!=1
  s_rec=stage2(r,Q,d,g,T,zeta,0);assert s_rec==s and pow(g,s_rec,Q)==T;edge+=1
 assert pow(g,0,Q)==1 and pow(g,pow(0,d,r),Q)==1;edge+=1
 NH=m//6;M=64;delta_b=[rng.randrange(m)for _ in range(M)];delta_g=[rng.randrange(m)for _ in range(M)];class_checks=0
 for _ in range(6):
  s=rng.randrange(1,r);k=rng.randrange(r-1);s=pow(zeta,k,r);T=pow(g,s,Q);baby={};found=None
  for block in range(400):
   mid=rng.randrange(m)
   if block%2==0:
    for j,dj in enumerate(delta_b):
     c=(mid+dj)%NH
     if c in baby.get('g',{}):
      found=(mid,dj,baby['g'][c])
      break
     baby.setdefault('b',{})[c]=(mid,dj)
   else:
    for j,dj in enumerate(delta_g):
     c=(k-mid-dj)%NH
     if c in baby.get('b',{}):
      found=(baby['b'][c][0],baby['b'][c][1],(mid,dj))
      break
     baby.setdefault('g',{})[c]=(mid,dj)
   if found:
    break
  assert found is not None;kb,db,(kg,dg)=found;base=(kb+kg+db+dg)%m;cands=[(base+t*NH)%m for t in range(6)];assert k%m in cands;recovered=[stage2(r,Q,d,g,T,zeta,c)for c in cands];assert s in recovered;class_checks+=1
 return{"toy_r_bits":round(math.log2(r),2),"toy_d":d,"recovery_trials":trials,"sd1_edge_trials":edge,"class_collision_checks":class_checks}
def block_simulation(seed):
 NH=14400;m=6*NH;M=12;cap=720;trials=4000;rng=random.Random(seed^0xB10C);delta_b=[rng.randrange(m)for _ in range(M)];delta_g=[rng.randrange(m)for _ in range(M)];D=len({(u+v)%NH for u in delta_b for v in delta_g})
 stops=[]
 for _ in range(trials):
  k=rng.randrange(m);baby,giant=set(),set();L,T=0,None
  for block in range(cap//M):
   mid=rng.randrange(m)
   if block%2==0:
    for dj in delta_b:
     L+=1;c=(mid+dj)%NH
     if c in giant:
      T=L
      break
     baby.add(c)
   else:
    for dj in delta_g:
     L+=1;c=(k-mid-dj)%NH
     if c in baby:
      T=L
      break
     giant.add(c)
   if T is not None:
    break
  stops.append(T if T is not None else cap+1)
 rows=[]
 for L in(120,240,360,480,720):
  B_side=L//(2*M);mu=B_side*B_side*D/NH;model=1-math.exp(-mu);emp=sum(t<=L for t in stops)/trials;sigma=math.sqrt(model*(1-model)/trials);assert abs(emp-model)<=5*sigma+0.005,(L,emp,model)
  rows.append({"L":L,"empirical":round(emp,4),"model":round(model,4),"z":round((emp-model)/sigma,2)})
 emp240=rows[1]["empirical"];alt={c:1-math.exp(-c*240*240/NH)for c in(0.25,5/12,0.5)};assert abs(emp240-alt[0.25])<abs(emp240-alt[5/12]);assert abs(emp240-alt[0.25])<abs(emp240-alt[0.5])
 mean_stop=sum(min(t,cap)for t in stops)/trials;model_mean=math.sqrt(math.pi*NH*M*M/D)*math.erf(3);sd_mean=statistics.pstdev([min(t,cap)for t in stops])/math.sqrt(trials)
 assert abs(mean_stop-model_mean)<=5*sd_mean+2.0,(mean_stop,model_mean)
 return{"N_H":NH,"M":M,"cap":cap,"trials":trials,"sumset_size":D,"M_squared":M*M,"rows":rows,"mean_stop":round(mean_stop,2),"model_mean_stop":round(model_mean,2)}
def beta_checks(seed):
 p=P_FIELD;assert pow(BETA,3,p)==1 and BETA!=1;widths=[48]*7+[45];offsets=[48*i for i in range(8)];rng=random.Random(seed^0xBE7A);cases=[0,1,2,p-2,p-1]+[rng.randrange(p)for _ in range(2000)]
 for x in cases:
  S=sum((BETA*((x>>off)&((1<<w)-1))*(1<<off))%p for w,off in zip(widths,offsets));assert S<8*p and S%p==BETA*x%p;q0=((((S>>368)+1)<<368)-1)//p;out=S-q0*p
  if out<0:
   out+=p
  assert out==BETA*x%p and out<p;bx=BETA*x%p;s=x+bx;t=(p-s)%(1<<384);out2=(t+p)%(1<<384)if s>p else t
  if x==0:
   assert out2==p and min(x,bx,out2)==0
  else:
   assert out2==BETA*BETA%p*x%p and out2<p
 return{"beta_cases":len(cases)}
G_POINT=(0x17F1D3A73197D7942695638C4FA9AC0FC3688C4F9774B905A14E3A3F171BAC586C55E83FF97A1AEFFB3AF00ADB22C6BB,0x08B3F481E3AAA0F1A09E30ED741D8AE4FCF5E095D5D00AF600DB18CB2C04B3EDD03CC744A2888AE40CAA232946C5E7E1)
def comb_construction_check(seed):
 p=P_FIELD;rng=random.Random(seed^0xC04B)
 def add_affine(P,Q):
  if P is None:
   return Q
  if Q is None:
   return P
  if P[0]==Q[0]and(P[1]+Q[1])%p==0:
   return None
  lam=((Q[1]-P[1])*pow(Q[0]-P[0],p-2,p)%p if P!=Q else 3*P[0]*P[0]*pow(2*P[1],p-2,p)%p);x=(lam*lam-P[0]-Q[0])%p
  return x,(lam*(P[0]-x)-P[1])%p
 def mul(k,P):
  out=None
  while k:
   if k&1:
    out=add_affine(out,P)
   P=add_affine(P,P);k>>=1
  return out
 step_scalar=rng.randrange(2,1<<40);S=mul(step_scalar,G_POINT);assert S[1]%p!=0;triples=[(0,1,0),(S[0],S[1],1)];xx,yy=S;a_=3*xx*xx%p;yy2=yy*yy%p;s_=4*xx*yy2%p;X=(a_*a_-2*s_)%p;Y=(a_*(s_-X)-8*yy2*yy2)%p;Z=2*yy%p
 assert(X*pow(Z,-2,p)%p,Y*pow(Z,-3,p)%p)==mul(2,S);triples.append((X,Y,Z))
 for _x in range(3,66):
  z1z1=Z*Z%p;u2=S[0]*z1z1%p;s2=S[1]*Z%p*z1z1%p;h=(u2-X)%p;hh=h*h%p;i_=4*hh%p;j_=h*i_%p;rr=2*(s2-Y)%p;v=X*i_%p;X,Y,Z=((rr*rr-j_-2*v)%p,(rr*(v-(rr*rr-j_-2*v)%p)-2*Y*j_)%p,((Z+h)**2-z1z1-hh)%p);triples.append((X,Y,Z))
 assert all(t[2]!=0 for t in triples[1:]);zs=[t[2]if t[2]else 1 for t in triples];pref,acc=[],1
 for z in zs:
  acc=acc*z%p;pref.append(acc)
 assert acc!=0;inv=pow(acc,p-2,p);zinvs=[0]*len(zs)
 for i in range(len(zs)-1,-1,-1):
  zinvs[i]=inv*(pref[i-1]if i else 1)%p;inv=inv*zs[i]%p
 for x in range(1,66):
  X,Y,Z=triples[x];zi2=zinvs[x]*zinvs[x]%p;affine=(X*zi2%p,Y*zi2%p*zinvs[x]%p);assert affine==mul(x,S),x
 dens=[rng.randrange(1,p)for _ in range(50)];dens[7]=0;batch=[d if d else 1 for d in dens];prod=1
 for d in batch:
  prod=prod*d%p
 assert prod!=0
 return{"comb_entries_checked":65,"step_scalar_bits":40}
def packed_record_checks(seed):
 import struct;rng=random.Random(seed^0x9AC3);assert 1+95+160==256 and 63+32==95 and 28+192==220
 for _ in range(2000):
  key=rng.randrange(1<<381);index=key&((1<<121)-1);fp=(key>>121)&((1<<95)-1);prefix=key&((1<<216)-1);assert prefix==index|(fp<<121);side=rng.randrange(2);block=rng.randrange(1<<98);offset=rng.randrange(1<<20)
  leaf_id=side|(block<<1)|(offset<<99);assert leaf_id<(1<<119);slot=struct.pack("<QI20s",(1<<63)|(fp&((1<<63)-1)),(fp>>63)&0xFFFFFFFF,leaf_id.to_bytes(20,"little"))
  gw0,gfp,gid=struct.unpack("<QI20s",slot);assert len(slot)==32;assert gw0>>63==1 and(gw0&((1<<63)-1))|(gfp<<63)==fp;assert int.from_bytes(gid,"little")==leaf_id
  w=[index&((1<<64)-1),((index>>64)&((1<<57)-1))|((fp&0x7F)<<57),(fp>>7)&((1<<64)-1),((fp>>71)&((1<<24)-1))|((leaf_id&((1<<40)-1))<<24),(leaf_id>>40)&((1<<64)-1),(leaf_id>>104)&((1<<15)-1)]
  gw=struct.unpack("<QQQQQQ",struct.pack("<QQQQQQ",*w));assert gw[0]|((gw[1]&((1<<57)-1))<<64)==index;assert(gw[1]>>57)|(gw[2]<<7)|((gw[3]&((1<<24)-1))<<71)==fp;assert(gw[3]>>24)|(gw[4]<<40)|(gw[5]<<104)==leaf_id
  dest=index>>58;assert dest<(1<<63);assert(gw[1]>>56)&1==dest>>62;assert(gw[1]>>25)&((1<<31)-1)==(dest>>31)&((1<<31)-1);assert((gw[0]>>58)|((gw[1]&((1<<25)-1))<<6))&((1<<31)-1)==dest&((1<<31)-1)
  digit=rng.randrange(1<<85);table=rng.randrange(6);gen=rng.randrange(1<<20);pipe=rng.choice(list(range(16))+[16]);didx=rng.randrange(3);prio=rng.randrange(2)
  cw1=((digit>>64)|(table<<21)|(gen<<24)|(pipe<<44)|(didx<<49)|(side<<51)|(prio<<52));rq=struct.unpack("<QQQ",struct.pack("<QQQ",digit&((1<<64)-1),cw1,offset));assert rq[0]|((rq[1]&((1<<21)-1))<<64)==digit
  assert(rq[1]>>21)&7==table and(rq[1]>>24)&((1<<20)-1)==gen;assert(rq[1]>>44)&31==pipe and(rq[1]>>49)&3==didx;assert(rq[1]>>51)&1==side and(rq[1]>>52)&1==prio and rq[1]>>53==0
  tag_word=(gen|(pipe<<20)|(didx<<25)|(side<<27)|(offset<<28)|(prio<<48));assert(((rq[1]>>24)&((1<<28)-1))|(offset<<28)|(((rq[1]>>52)&1)<<48))==tag_word;tag=rng.randrange(1<<10)|(rng.randrange(1<<22)<<10)
  home=rng.randrange(1<<63);gen_leaf=rng.randrange(1<<20);a=unpack_priority(pack_priority(gen_leaf,home,0,0,tag,leaf_id));assert a=={"dest":gen_leaf,"src":home,"type":0,"part":0,"tag":tag,"payload":leaf_id};parts=[]
  asm_idx=rng.randrange(1024);asm_gen=rng.randrange(1<<16)
  grant=unpack_priority(pack_priority(home,gen_leaf,2,0,tag,asm_idx|(asm_gen<<10)))
  assert grant["payload"]&1023==asm_idx and(grant["payload"]>>10)&0xFFFF==asm_gen and grant["payload"]>>26==0
  for part in(0,1):
   pl=(prefix>>(108*part))&((1<<108)-1);pay=pl|(asm_idx<<108)|(asm_gen<<118);g=unpack_priority(pack_priority(gen_leaf,home,1,part,tag,pay));assert(g["src"],g["dest"],g["type"],g["part"],g["tag"],g["payload"])==(home,gen_leaf,1,part,tag,pay);assert g["payload"]&((1<<108)-1)==pl and(g["payload"]>>108)&1023==asm_idx and(g["payload"]>>118)&0xFFFF==asm_gen and g["payload"]>>134==0;parts.append(pl)
  assert parts[0]|(parts[1]<<108)==prefix
  for typ,pl in((3,1),(4,12345),(5,leaf_id),(6,leaf_id),(7,0),(8,999),(9,7)):
   g=unpack_priority(pack_priority((1<<63)-1,home,typ,0,tag,pl));assert g["type"]==typ and g["payload"]==pl and g["src"]==home
  resume=rng.randrange(1<<58);flags=rng.randrange(16);parity=rng.randrange(2);assert unpack_pending(pack_pending(tag,2,4096,side,resume,prefix,leaf_id,flags,parity,asm_idx,asm_gen))=={"tag":tag,"state":2,"probe_count":4096,"side":side,"flags":flags,"resume_index":resume,"parity":parity,"prefix":prefix,"leaf_id":leaf_id,"asm_idx":asm_idx,"asm_gen":asm_gen}
 return{"packed_cases":2000,"priority_payload_bits":220,"prefix_bits":216,"pending_slot_bytes":64}
def flag_sequence_checks(seed):
 p=P_FIELD;rng=random.Random(seed^0xF1A6);M64=(1<<64)-1
 def limbs(x):
  return[(x>>(64*i))&M64 for i in range(6)]
 def add_chain(a,b):
  carry,out=0,[]
  for i in range(6):
   t=a[i]+b[i]+carry;out.append(t&M64);carry=t>>64
  return out,carry
 def sub_chain(a,b):
  borrow,out=0,[]
  for i in range(6):
   t=a[i]-b[i]-borrow;out.append(t&M64);borrow=1 if t<0 else 0
  return out,borrow
 def unlimb(v):
  return sum(v[i]<<(64*i)for i in range(6))
 pl=limbs(p);cases=[0,1,2,p-2,p-1]+[rng.randrange(p)for _ in range(2000)]
 for a in cases:
  for b in(0,1,p-1,a,rng.randrange(p)):
   t,borrow=sub_chain(limbs(a),limbs(b));u,carry=add_chain(t,pl);assert carry==borrow,(a,b);out=unlimb(u)if carry else unlimb(t);assert out==(a-b)%p and out<p;s_,_=add_chain(limbs(a),limbs(b));t2,borrow2=sub_chain(s_,pl)
   out2=unlimb(s_)if borrow2 else unlimb(t2);assert out2==(a+b)%p and out2<p
  bx=BETA*a%p;s_,_=add_chain(limbs(a),limbs(bx));t,borrow=sub_chain(pl,s_);u,carry=add_chain(t,pl);assert carry==borrow,a;out=unlimb(u)if carry else unlimb(t)
  if a==0:
   assert out==p
  else:
   assert out==BETA*BETA%p*a%p and out<p
  S=sum((BETA*((a>>off)&((1<<w)-1))*(1<<off))%p for w,off in zip([48]*7+[45],[48*i for i in range(8)]));q0=((((S>>368)+1)<<368)-1)//p;d,borrow=sub_chain(limbs(S),limbs(q0*p));u,carry=add_chain(d,pl)
  assert carry==borrow,a;out=unlimb(u)if carry else unlimb(d);assert out==bx and out<p;assert q0<=8 and(S>>368)<=53256
 return{"flag_cases":len(cases)}
KERNEL_SHA256={"fp_mont.c":"179430eaeece6e983a1f8d8afa5a84a73620adc56091f15fc5ff77a8700a7bbe","fr_mont.c":"ca804408560796668caa21c0a76e04a8f69b838a19a53acc60215e754bf585cd",}
CAPTURED_VERIFY_OUTPUT=("beta chunk-table check ok: 5005 cases, exact beta*x mod p, output < p\n" "beta^2 x flag-safe sequence ok: 5005 cases incl x=0 (returns p, min=0)\n" "all ok: 40100 cases via compiled-and-run exact C (fp_mont.c); exact " "equality r == a*b*R^-1 mod p and r < p asserted; pre-subtraction " "t in [p,2p) in 2590 cases\n" "comb-digit identity ok: 5000 cases\n" "all ok: 40100 cases via compiled-and-run exact C (fr_mont.c); exact " "equality out == a*b*R^-1 mod r and out < r asserted; pre-subtraction " "t in [r,2r) in 11504 cases")
CAPTURED_VERIFY_SHA256="7f8e517ffaee4307fe092187fe6c7a270d1ce2d15f8f3010e4926736efc871c4";CAPTURED_MANIFEST_SHA256="f83226f1fcdbab8450d14714b97cfb84e04dd7f19e25ca9b706048cbb351a976"
def kernel_verification_check(seed):
 import hashlib;import os;import shutil;import subprocess;import tempfile;here=os.path.dirname(os.path.abspath(__file__));result={"captured_output_compared":False,"hashes_asserted":[],"exact_c_executed":[]}
 captured_digest=hashlib.sha256(CAPTURED_VERIFY_OUTPUT.encode()).hexdigest();assert captured_digest==CAPTURED_VERIFY_SHA256,(captured_digest,CAPTURED_VERIFY_SHA256);result["captured_output_digest_checked"]=True
 manifest=("fp_mont.c sha256 "+KERNEL_SHA256["fp_mont.c"]+"\nfr_mont.c sha256 "+KERNEL_SHA256["fr_mont.c"]+"\n"+CAPTURED_VERIFY_OUTPUT);assert hashlib.sha256(manifest.encode()).hexdigest()==CAPTURED_MANIFEST_SHA256
 result["captured_output_source_hashes_asserted"]=sorted(KERNEL_SHA256);result["verification_mode"]="hash-tied-captured-output";rng=random.Random(seed^0xCE11)
 specs=[("fp_mont.c","fe","fe_montmul",6,P_FIELD,384),("fr_mont.c","fr","fr_montmul",4,R_ORDER,256)]
 for fname,typ,func,nlimb,mod,rbits in specs:
  path=os.path.join(here,fname)
  if not os.path.exists(path):
   result.setdefault("sources_absent",[]).append(fname)
   continue
  digest=hashlib.sha256(open(path,"rb").read()).hexdigest();assert digest==KERNEL_SHA256[fname],(fname,digest);result["hashes_asserted"].append(fname);cc=shutil.which("cc")or shutil.which("gcc")or shutil.which("clang")
  if not cc:
   raise RuntimeError(f"{fname} present but no C compiler available: " "kernel verification must not silently skip")
  harness=("#include <stdio.h>\n#include <stdlib.h>\n" f'#include "{path}"\n ' "int main(void){char la[1024],lb[1024],le[1024];" f"{typ} a,b,out;" 'while(scanf("%1023s %1023s %1023s",la,lb,le)==3){' f"  for (int i=0;i<{nlimb};i++) a.v[i]=b.v[i]=0;" "  for (int i=0; la[i]; i++) { unsigned long c=0;" "    for (int j=0;j<"+str(nlimb)+";j++){" "      unsigned __int128 t=((unsigned __int128)a.v[j])*16+c;" "      a.v[j]=(unsigned long)t; c=(unsigned long)(t>>64);} " "    a.v[0]+= (la[i]>='a'? la[i]-'a'+10 : la[i]-'0'); }" "  for (int i=0; lb[i]; i++) { unsigned long c=0;" "    for (int j=0;j<"+str(nlimb)+";j++){" "      unsigned __int128 t=((unsigned __int128)b.v[j])*16+c;" "      b.v[j]=(unsigned long)t; c=(unsigned long)(t>>64);} " "    b.v[0]+= (lb[i]>='a'? lb[i]-'a'+10 : lb[i]-'0'); }" f"  {func}(&out, &a, &b);" "  char got[1024]; int pos=0;" f'  for (int i={nlimb}-1;i>=0;i--) pos+=sprintf(got+pos,"%016lx",out.v[i]);' "  char exp2[1024]; int el=0; while(le[el]) el++;" "  int off=pos-el; if (off<0) return 2;" "  for (int i=0;i<off;i++) if (got[i]!='0') return 3;" "  for (int i=0;i<el;i++) if (got[off+i]!=le[i]) return 4;" " } return 0; }\n")
  cases=[(0,0),(0,1),(1,1),(mod-1,mod-1),(mod-1,mod-2),(mod-2,mod-2)];cases+=[(rng.randrange(mod),rng.randrange(mod))for _ in range(2000)];rinv=pow(1<<rbits,-1,mod)
  inp="".join(f"{a:x} {b:x} {a*b%mod*rinv%mod:x}\n " for a,b in cases)
  with tempfile.TemporaryDirectory()as td:
   src=os.path.join(td,"harness.c");exe=os.path.join(td,"harness");open(src,"w").write(harness);subprocess.run([cc,"-O2","-o",exe,src],check=True,capture_output=True,timeout=120)
   subprocess.run([exe],input=inp.encode(),check=True,capture_output=True,timeout=120)
  result["exact_c_executed"].append(fname)
 if len(result["hashes_asserted"])==2:
  import sys as _sys;outputs=[]
  for vname in("verify_fp.py","verify_fr.py"):
   vpath=os.path.join(here,vname);assert os.path.exists(vpath),vname;proc=subprocess.run([_sys.executable,vpath],check=True,capture_output=True,text=True,timeout=600,cwd=here);outputs.append(proc.stdout.strip())
  combined="\n".join(outputs);assert combined==CAPTURED_VERIFY_OUTPUT.strip(),(combined,CAPTURED_VERIFY_OUTPUT);result["captured_output_compared"]=True;result["verification_mode"]="exact-C-executed"
 return result
def main():
 data=json.load(sys.stdin);assert type(data)is dict and set(data)=={"seed"},data;seed=data["seed"];assert type(seed)is int,"seed must be an integer, not bool/float/str";assert 0<=seed<=2147483647
 out={"factorisation":factorisation_check(),"toy_cheon":toy_recovery(seed),"block_simulation":block_simulation(seed),"beta":beta_checks(seed),"flag_sequences":flag_sequence_checks(seed),"comb_construction":comb_construction_check(seed),"packed_records":packed_record_checks(seed),"routing_protocol":routing_protocol_check(seed),"kernel_verification":kernel_verification_check(seed),"score":score_check(R_ORDER),}
 print(json.dumps(out,indent=1))
if __name__=="__main__":
 main()
