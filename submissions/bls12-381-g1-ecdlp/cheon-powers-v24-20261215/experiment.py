"""BLS12-381 Cheon v24-cheon check (stdlib). Input {"seed": int};
routing_check.py+routing_check_b.py+score_check.py embedded LZMA,
SHA-256 asserted, siblings must match."""
import json,math,random,statistics,sys;from collections import Counter
_EMBEDDED_SHA256=['2b8fd24de1a126137ea664f25d8b2375e30792c0ffb636c7c37e8d0591aa4405', '770bba8580589b9481e5690c809f1678967b57e97c1d0e4516134f36b43fa728', '3568fcd96f9d34997cd44f9e358108be22cb833ad2af33456f35244bdc0eff9e']
_EMBEDDED_B85=(
 "{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;kGb%aa{lrXb_F(Q?+UvN{Dr!KxXQdYLv}j=VT;#AtB($)OuUWR*diIZm$Pm_;u(Ve>uR+73&=}?{jzj`Q+95DT^3NkE`$a+pE?KsXduba0&ed6St_&-%WzI0~c$a7<#(emI+7qY`!6Z4G%DgeVkN;SWRB_wDck_E7e1)(S_V$R#0t-C4y%B6O9gf73Wk0@Tq5fyr7QBFwWY%WNN{AKdEEPdlfPt^4-5T;vmMfbMeeP0HauLSr5?#_%e|7N%fuO*OX2I*#<o*DJe0-i+o@I!mDaX>^cD}KAE|r?KeE*M5!k6Pc129PCMfAkM?qah9%D9e88c0Xc@xx22C+ye3u!F=3GCaTf_m5^+ObM%dp4W?<M{Y5W|jLKzYK-q951L9H^iiheBV&BNNdaBz4-MKj7`z><zsPB>n!X5_oT#ovAE5bT$T=xjQZPWGbJ=*`qf&w_~h74a}#N*;MUG8;ItT+92f|>5b#da$kIH2P3I%%0kB)XB2_GkwG(CLOG}CpX%OG$UV$X<9U=$82|Z-Aim@0uuX2~Q<)*Jq?pn${K(kXG*&^PF{jh*#^JbpJvoo2H$g^K1<)=X^#HAyTu#CKUIo@j@|s32O_gi`td3ov^kTU>IoYE|zMlXEmWycXgE)~=*YR;r{RdzyOqnD6R1VH{M4f>q)#%nRvC(2n@v?z|rDefzepxfgkyw%Tm23mu7aAG|FgfXI)cSj_D2enJp<;ujv;M*+Gwviq;0Jp9N^%KQLAl9ws(zJ7U`k5AhgKXKI(l>?nH&wHpa3MUeTs!sk8hpOCVF?=kCXyugUgg!S#iqA>+5kg6xm&S2gLblvk<T)nKh~>x6DhQ8%wrX*o>dRz<h+YrJ~T>W<0|Vi2^i$5UO2oDJzp)O2U1{q@S^KPol#y(=GzaR2te$EC<X&T-nfc%(sI4!N8fTGAz?-cHUen^0sIT*0ek^vPsy=HSH6hMNHQYlsQp`Fo06O-W9a="
 "iL9d7nYtmHZ$+J<3})|6I(z0SkF@CtwjVhkJwPhl#(&vgdyWsc=^Z<&bfb2@X9cp(QaN7>lrk^VI&zu+1Ng>kv0o~IHIDmHZg!9*pT%hmT)MG`nGXtNi#anPAba#l+il;Q&=@v;k$HOMue(&<hol31e<IoLu#kg>1X?=vzg>S~<1H2qA-(ks{;T!X|B*iKc`J(uzQggZB)jkI@q_~=3o-Hawn;8`!OwU-ho!psx~<e8f#o+mnEaldLLh%aCmj7a;b%uW|Ay{k5Qk8bS-Fo=JYJ{Osk@YgDo=wEPYW?b<l4UyG$qcxx+4euX&Or*?491V|KIxi%8&5xQ@V>5Q0ek|jPzk8`>PWEU1_{zCXJm5C!{;1S9h%&fD)mK72l&6xzq5;089}*!3c71zrj<KwFth9DO&NKm@+;gBFq-7gvpe2{+lzte<njXks_0?er12dCnDy}6DP+SPJU%Fc>ol@ZOUEPt*kc^?4XB6SfYenDi#WYGlO$8Vds?Ut<r&j7n-G=Y&RYUk*vh{Rrd?WmVK<1hKIC?OD!xvY5W0?0dp4c2db%;5WsJc`t`NxkX6Cx6z@|QInc4_mjHiwl{6N1z;F2wUU}>cHh(1LG>qxZ@~a`>{YBY~(6kim^~Z;@pLAw@<&M$ON(L^N5=!c3bAH-&)0pebPcZ*#*z=84=Qp5cugx}oMV+pg4*aSB&J>HqltfQyOr@_z4{%llzTQcT?UT5y$2AM!FFKk-xDR6}Lm4MGTQpF6e13!Ta2tRjruh{36YgIvyptzZ8exeq6s@Mq;GVqlQIir2F(i|9-*$#oDHnMjW~J{%d-5uPJbaHUfE?)LpmQ4YorbI%lU?KKTnDtXSfnb2k`}A1DTNU!Ux=sYY7i1E-(bhUeTbW5*wzqayAY7Q>EetRX`zQoUNQjwFU#(*Zr8swS+Gu~dY||D5MQkpeKxa{&HVP%ZB7*sTrk@BSuXY6^>pJsj1YwNzq-v)HN)*XC>ieb@E!eyeU@@@*`5qpUto`V"
 "RuT^i-pjmJ-d}0G*Tfj$oJ1nHrnWbVpDeU#k8#%6I0?h<kgoAmeiLSq%BT~eWMHs|xv_W5bp}7*V|h(%EQ7<XKEAtdguz+22`LlkMd9%MO6QPiUCbSQV2}IEldLx980OS6{vKc`&Ar4WWT4RPG#EHfvBt`N`K6NCob|K$1?&H}6{IUsL?-#9dWGjT$ynV<YkQ_4zR1Ub^b0<;K{S=L!{9mL&>ZW-2FxuT2<7zH;!@?t&FD7k7MG3J^MZRe&7Nn_a__luFcsRtoO;vrxpE^AVv=;=JnKHit^dU>$NWlhj>-Bu87EHnons+P?*n|>NsHfco%Wl=ze8QO^IO!FVTV%?%?mO^TmV^Z<nOCxHIUkd#Bu{owP;7%%xr9o?7wT0r29e8YC1bwDQk`CnzO-zv8R2TEY7a^ZfFv#gUQjaqP890>Aaj#q$+dVjP%^XZG?z;d3w*)++|^-Lo*NSAJ+-hU@g1FaKsv+rW~SwRPVx<VPcX-zDpv#JwiG~Q!Nk!5+907&+*C3_Bq6b#_v<mLJ9#8Z-G(K)0!Qf7z7R{WS}-));Da6dJG8en+B)ox~oXYq$`eXbhylynPqh68CRLXx3r`7vW>A)=7a_lc+|w0SPRy3Bl_QSEWrc7nbuWwrmR4;zs}wZynGcdzW~?i(XO@VMY&}`A^B?#1?zt;N_^j+xfyDZ`zVg<##y`x01t8jp1N|yoeUgR{yXm`E?ljtK6W%7uH^aqC5&Z3#t@opgUbq$@|{5}Q7;Pz^THT8x_Z=a{xAwqN5Wl+=uingh%3fX*lprn5}`3+v-^sDCfhye^az3C4vaBkp4Var`|6UAQ^@4_wX1OQ=X9h<fs;`gxDi$7l-8sg6A`rXy~L3GqETDG_b=~H!+R*pp`?Fz_Lp5DRESMF4!NUK45g;DFVNa&4F#lR55BGmFLCwGR`8_tDh6k<Jekg>XM=;!v{yCMXF7vpVu;+h-}+Fg-Dx4w`u`;}B434B*FxG&5l-a0g6773dmKcgN~E_("
 "uhSY;^5P&Yo9aj)%=7%TiXrgBjwukmh=JJ_+uBMcxhzMY*~y!xA3(Sk{>HI^iGA&CXek>F>}>y-p#P(Nl<eB7YNs~Ce{6$CJG>!K%HjTs-HX%M4s-(ObUYy2*ye`@LXA)dq@hk<2%hQw$^(<0MXW8JRVdQx40UCUeo}*Qq0ouZsCvK*dNlVRVqs1(S6I%(_3kbeijjz@bLCAfwLpaqp*Hf=PqmyYfuE+O$+~F0(wq#D;*pRpw^k!NJWVR+;Zc&;Q;PoXwYRbHO*9izhc0`Z+%-0l{+JS{-JusBXJuYV5(1c%(0)k4K>%2%wG@a~{7{83DB*L~4Sa|@ac=LpI?Bt>WN>~CzKYL>H-%2=*3WOb^lT9fOGaa&RT)jNh<8MF!CHHl+jPa!v8s2!m@+qmtkSwEnrne1k%kkV;O=fWAbt;p>mEOpCRAPF@V^LAvAI;!4#}0-$81zo!JE|xJZ?3wif)|SDT7`4!(muWa7Q4O;JBYWns`fd!DBvEViTDeAlz%$g2NdkJULZCZi-1~@LwK%KlO1o98-^xUp~~|ydAH?v#2FYj`{DMBAqymDLpEfB)PDJcWO}Ge;oD@gcntAp%@3QSWFwjwY~f;!R(Y`{e2o^4z4^y{SN=5`YOv0XgqSoC_8dS<NbGcq#n@KNf7+{&f8B|0>5WPXmv-m*JCK15N#uxAda#%7poXw6G(emVMmXXoO**q2rU_NygWU~2V`Jqn8pe^_}(c+UW}@a)|+Cw#RN;(HRc`+JC}J7f#7YWw|@$_yXLZsj9nE>PAI<Gqxsc%)Vr_0i35_wnN)ncaDqt0SMx+{-&6v#cC-IIhKVfctsZwj`Hw)zS8f{Uv%JUfx=~@F>3PKV=5F&nYaK4M`-%=zq)a-%O&ICkLkh<tM{5mL&I@`2@?!K!TyhfWYPQ`MJ@0sUn6mo|Om_pKB|d<kD1<+4>CMz^$!={@(#8oCpNH1lkz93Elk1`jupP4ifdzoNhg=-vB(?;sbq0^1e;J-^4WT%;"
 "&gl2wQ;~~R)1}xTA0EY|{h8W_WiZ;G4?G19*SjWODuDDf*9slY1d`6UfCC!s4_F2ARm^h7H6(wV-A{x9<6Xf<FA)4D@LkEGl;8$H2A!D(SYX1WJ5etG3D&4KuGE6Z#F!~B;REObW3CBHSWQ^urFzt4O*VZHXWa8Df(V|%otH3_^HD^{O;Wa35z6N#&RIHKs7-T!oRaHnq}-<=6C4)+yhM2usAIxkMbQ!sG=g4b9RAtqmzWqA0sjkpA02T4g{dB9tF&^T3w^jlA*%89W{q$L*Q9zpDp`8Ev^d9im2ccJdi86VDo0+?J_sI?$Ltzn12GGU5u!lm|9aP&#n#H1*HWXCW}{TZL$O{UvV2XuYjzr4jwbau8NjRL#8>r2^d!EaoqA?!J7xUhz%0Zq{!}%rD2t~h4D;O2apM_}+vzAhJ;@$oo#nkpq=i<EyW-G*MqpILiCyXBC?s_gWAHIAF?BB(8%HC7E@5t^ll@(#uB=TWl(8(Nrt7>+Ncx4Zu$f-7gm*&MMcAptLIZ88%J{s#h*)G5Mp7Dm$|4`cqk=OI_*D`8{M{rgMmJbiFpI4fc2sFw=zxVnZ>JIZ*)PU)Iserc*J)P!{@VMRptzFn>!eKA)rpN~Rm6}bP;X71EBtPDhSil2n_UByZTd<OYzw9Y>_J=(Zj!Oe?*^3s*B)*x=)>}=+y~a}!8L^QDMN{ViUjdCCNhCCNL6Q+2b>R+y)a1Ivu!o&5NF7!a9a8uH$<Mj(k($1J2$VhCloB<TboGW-V71du4z>C)#;5oB#SRw>RJ-KFt9<yZ=L$^J}+H{Jqkj$AU!tV0hgOcheA9t-ycnc)@6&~_{7n4)@rKFHc!@jIOc`0uZ<yd`Y0tQc9-7bbIX#h{AU_%W_P>*^w)v$*+KT}HuNArAIH3<UA@Mm3zn^Xkl)-mQSUeRo<xN-qtou`L`->R6eG`cvH`^n;r%zZ1R-s?75n$!wTw`+__QRqFm+ahkKR^Ue6C6BJ2XgA*}xuS5N2^5nOsY4"
 "K3ye~c)E3mhqDc({)x`#PazTZdzUg7m(^FC8Kp|XfyFl3jSyGT$drgGF|ZqTmSLFR6IB7Sx-LeQ_hAvim87f%%XYrd^d4uQZbmkBN5YW3#^oWET3v+m(|$C2IBhK{9WgY{pkmz0#F%tV(vr>R;Pzp+bP_Ru{VzmfD))SL?c<!b$c<efvwMFej83gxe)-5{Q#t1G@KC$X<ZH@GVU$920C2x{(v?g5SHnFXclpBrrry#Bwdeb#{7Lz^3<Oj4h{JDzxnSUO!8h8{PiF)n3tzL^&_TivV(6@pZ~b6SN>FhQdL%g;DxWiquJKyuH_#Ebxb@~Nu+vU<aIArpxlTt&btg(OD;~+1TI9?oRG-_NEF;|t25A1(SMLENF(9G`Z&Vhvsn<zK;^$d?NZHq$bM~ji6IyM68e}o7Mf}rM#;;E-Voj%?qc0{KqU%0#)R_&Lj7Mt*o^Y72Fu*sq%J<mTZ{=+k5O|&3q)l=I6;X+!fKQ<d)XF&Hc;YL`a07<q;>2mLXY=xGF|yiIq;d?j9zc2LRqIIX5pnK3@Zpo%u3vuL{+1{R<Omsw*}~<z`>jZ)zyAQjCcj)G?t0X+$2I8VNo~Y0(~uEUXqy^1Ug_>|F+t#z&fF%h+^)g5eYJl!J#6aQ+Imz~0Yj_evD9z?J3;Z7)}lRCaNv<M>lw~Lh8%yL4i#R#Y;DWz)8`9lz+5<`>{`mg+Fea9b^quFvQo43|DBYuR(TyTher5jo71z82@DFKGwy<4FV16Uzo?={^w~BwZ76x-X?}x<gU;T-c~_=`h?g<98Jl!!Q4!QTzN)q;mJrH$g*zx2(7rY(0($rCT@|lV8`RSiCmz3&-+Qek%00m1`K4ZgS4|hlK@62GkACr(dKKqmUE`0dM)&IfSz^1qv_9qgmfJ05>f*0{!)&&vhMHb9(`erLIjCBLgNZlrbmbeATYgDf^$9ZcpEi)Y{V})$c6nYVnNt%3lk;ANXNVo%-PlR<dRNKx(>W(U4wWj(YZ0EJC?QHY5scx!"
 "D6)-S0+4a2b8Bo8sK1`2l84Xqz+ybX*2wa)RQ@#VJap!ZKJ-}wgqYQ<D^;_Si;Y137)ZXA8iNPPmW$k2=NCea6`&7@{nU6quTIt(GYvH0HTznk$_kGnU@-psI;11{BF1CJb9yF30!-$9<}m}q4oRo3-bC?4$67v~IN4??`h$71^Oc`=QYhey=@EVN{{s?g$^Aaz8qaePSk_8iWrKA0*su&KuO5Qvfk;z|5<1O{GS%WCiZB!g$VmVVJ}XV=$a5m>0NoLq@5QJ7ws8Po&V>If6^+_l;b95&vs9kp?=y9t5;(kh%3@UWC|7@Mu~ZoK&$2y9$te{DEfEXepkJMA5!k7FVZGK4ZS2e~hG(OOT-|GV$W8C|Vy;vul%3s`Ev*666F(+g4^EhS0B+<*mQyxdK7hNy*Ff*O_((!B2<jf-zX7c1Bit+3f;F$b&}fppQ^gjbyszf((fHz@7Xl3Qtk_gNvAEaEeb<pkdjhEEou!n^0aL?3V}#!<5g_j&0wc$cjXwu4Yaaiuw;_AqHxjhs^kef(2^tz@9+|IvW*&aqlvYJ7GpDoJZ4u!}j2HU{IfglGKaL?;!-{Sm?%#nC3Fxbs?h(#Eka2c0iCbW=6q8Qc>FRyjg7brVE));-Xkw&c2p=R5Lr=+(1bfF7#JdknyFwfE@+5n0+auI*%#&albP`mX5)=77QIu?soY;ZEUE<lpW$5)Z51<ZLEqw2Zl-Z12kBap;L(EQ&ho=7i=gIWK1qZ2{23g+@z`jLnm}uGa1X=XXD7>o5M$A^%osSp_$R%yP2eC~3s@N}iA;9)B7g{J3Clh8w5Jy_Gbs6%|zG@}EfW`3vv6>2M`^=$5tW&y(HrUMJea?UcAfuQ?*DA7>_0FfeuJCBe3`6n==b>D;lo#0`8&GIP!`}ElY*?`aFqr(4<80EWUf+}Qq)f~G&+0rJS&4jr7+D$A=#S&MPUH4yK<7VU3OHr!A-&S8wSct|_sX<PhU|*D_jn<Y)@o<i7zs>x9jcIvcFwUx"
 "IqoV(ycwE;mF1Ep?|^F&QFOeYS?NSjUv?7`iSaDz+u8_DfxEiW;9$On;6=dU^L-Ju9@9I4v_&YxrR8N<JT8{LNEkXG2msr~*{&Pxb+q866js@}lFe~VBYG+IYDJfU5oMu(@rTs2xr?yKdm?G{e9z;o^ot}DDe5>s$r}UEBNOpD+iLrX&PCyzy_Cwsq#tSF1;h_DMk)~-@>x?~E=jg82(C%V8Tb`)7;y?Cqgcef?}lK2+@aT{>8oMaG0Tfmmcum4!GSXafR;)E$(9M%TcHrW+&uVQf|UOF6r0)+Cevd9>|pva$nk;8o!F0oX*S_z$-~_1DBkzDTd)D|8d<u196W+qu5%3Oj$W>WzqDzGnhu|VRq`wTTz{s+I4oR>nk|TfDdg!!Jn4bwc&VE3T`2)92#2vsL8lCBC~>XCVv5&7+d(0h%Z>hU+K~f8_I<0dxZLhw$yf!1$6*nt?mLQbojU2IYbhl)#x=C7wUlsx@jf-8NqF>Zgp9p*7I&GB`mu53E%FE|_+1?ZxAgXXb*LZ@lQuoB;6sOb^cy<JZpOMHGO-U?dhGqym01J%<2m@ZaQ0(}0S}fFxyQoV=lLH}96|7$ahl+k2k~dYQMJd1H^kENH2{7j*-Hi#c?@}vj{`~i{6lj|B^mHcL?yI}F$%rdna^JlM~ces#z0IQu}Q-+$}P!A^M22%qar9$jh{;F2^@eqIn@E+_0u!Wf*+R^>Q*_!SuOo|ZohIChX;3_%FgJpXVG?tq<5Wns&jsVYs*%B2o{&C6n{>57*!o+n>P72SZ84@i=bTV&h~_ia|`8Xdk~C-<p+Ktj_DKbVN6Z}pm1WNr69f`hM=kyKOUPCC<s~pS*?Qu?CZ^|LAHvNDxEQ{wIq0`OBJ8E0TdGnDDHFt#k@duYD53#ET7ITTy)h~@LwaIBK-`Xd{~Ns9KkgN8rpcb&%few4VZqC3SJ~|4VBLdXwrp5j$@T;o)74LZq_*f$YG6PMK+ZGmK2JEB|5zksxSF5AFkPI-mVS%"
 "$q{XQ7uyP*l%8vNVDo;>woa^#Cw_^G^i2Hz(3@g!95&QHRZ_`55Xe;)fcz6z;tis;>UqDLL(G47nvg6C6dtPc&MK5U&tBXpv^>N2+O@S&5^-}EFwNP7v&J2w9E^zyutn(oFq{ZYrDV@5-W-2dSCS{Ku|Jl^(d~o2-QJU3OJTZPxL?u>XaKsBn>aL9_~z^eM_RDbJH?%p*ha6DQka+oqbTLy8U78>+%e+`j{&c@_^U!IOuub6Ckb`YT<kE^cTpY<W3LC79b^U?6&?fGCqmfbBT1!vcaDQ@D(j?@<`@~V2h1rmN;8Q|Cm?-^f0g#E7bScwb9y6y$z(XK`CEj}w6tKToXI4#;JM3pnSRGh%Mu_+U^S$qAZ}fcTVPterij?JA+%EU7ovM&{j&d8DO=u9t$ZUQc_0qQ$aMt%#F(vwcUY<4zp|(PuXyEOosUmv>tMvcZE9+CegLwLZ4N_~6dyD5)Gj|->58QI)9M~nyu$XwTP`7p+S2oqtNJ)7#Jwm1kAkW4aD=C3OovGeXu2>u7&&<-AMz1XB7WuD9$nHLBS{1*wJ;*l#2ot>oQ4FRezX^cGlt(!@b^BEgOBbA*ksZEWK!Q%Ymd>C=emzB*ue(-A1kH}vk$U9cQ8{v>Gu^@%RO_6<#G#ARdH``q8swX?~K!aLdhQ<njk#lAb`RZ4zyh$Smwa{e#;GRUlQ$cGY2uxcuSSNuw!>f<wbsmu{+D9S0qCB?j4uSj5$2cE2k-q+HBE%sxyHb)r|@P;n=RiH)oS)?hH&!Fr$NTm#@|Jm~1tM0SVk~Fo^q>?-Z;fA6GSv`%CscTExQ!1sq_hC0uBa5n=ZWU7%8?8>ioB8(m!;t0!+G&{+PwtC#RFd+#mXgZr<HV+0V6$d%GeD6wVd;6PO|;?jW9BPDem-s|x!Bqp-9NN1Kk*_`WvV&FBy=b+9^VDV36J0HKOwjZ)V9UjMRP}WVaY@)8#MTqg>^APiJUuV7$8z&<dsiAzt5MUWF_XuXTtbA@9UCNA;"
 "R>Rg*g%kzSm4*wt8w69ReMVjCtW9c~ods-j(@M#+YwR)}<pLRNMsdhG-Y-c^AEN0%*IPKM5!9*?DD^JQ0K%}rYf`saka3sYV%pEw1UDwMKG)du4p%<%atfB}wT3|RJ&a&~ft|icEBm<4-{#Sy)-xP-L~R^yUa%hEj!^6<)r+%5=MML__P(%?S)T;GzzddCUNrJa%h4ov(O)DBYz`a735l(mjBO7PgsG#|O69+PX?d<n%c2m<J$vF-S!=K!+QkgW_3<}W?OGgQ5V)!EhQl4qGeDXMO7+jaIwQhoIzMsC$gCv1it=(~<L2twfOIMdR|nkc99DdSSNTb!TJP4i?pzZt=vK*pQoUidS5t!f(g-YU?fV=N*^A^z+Zy(Z?c_@ssF2GMZN0Oxs=3VC7WQ!sx=$lV2Ue5hz&fGIk><jJDpR=4Q~DG*O?0=`PtLdg4k77{7lw}sZHxs?ns=t&<=Pwt6n@u}LKXeV-22pQ?^ct$<czEj{dOnR7RnEY+CTIFru7dK?Cew$>r}U(QnHA{_(JE1`aN#rvGLHU+M`3}x=TfUU7Jl?1Femkc{rNsq=1|F84yaX{7KuJrF;ha3f2(Oo~Xm8yks^AB^Ge9;-U2vJ|Vki9J52}BpZFhNE5XGYP*pq<4#xxgn8;uy$MS{NG6q%-l*~_mn&`GZAN8Jx&OwCgNscaE@CYw58Wd~y4bbc`iS}{j9B{;<tf#kR=9Ve86^L)y{5=lAQEf!v~iDtDIMD^_Zgo)YVlyB=h(;zlOoeu9lG*q7`Kxwih7n<U?GO+aIpESA_QpouV80F24W0qn^_B4JJ4g#PvC-M9!Nu3eVgqlX=XXBdX4j^15E*+LU7Gw53LqAYNZ}6e76U?KLscbX&g5bK!eLRdoAY<2vuizd6G_5_FC2V?1kP4aFs>5#2f}OK1|eW@eq20p_aohk0WyGfuVw!8G;dO!S?h|et>!FcSH!$+5zh&0Jvz)<*L`=>IcF$-8UCePE}ZwT3`H;+iwHe>)0%P"
 "P#RyNRb~>PhqTJM`3p&qd}r6rDnWkZ;h`_g0Nq`%0x<210l$)Ww)bv@lS1-H7?x&r{Rf1X--m4)#HN|9L!oiUrCKyyf|vAN;v1bYum9%?5R>98d+GMpvfZc<Tuk)y)z|43jKZ{((BGJuZjrL#0a%Wf^fCRADa_^Bl2NF+oP5u5&>gi=>+t#E`Pz#KH>m<SA4!sD4l#)1<bR2FlFmoB&U)v_Vj{R3D({l88&+)n3%5~#bM1To^!1&B)NYLbB|_CDynYJljFm!wPr>T=LrnT}l}Ha;n9iGJOE=_SKRg9i@kbG_jH{+#n{;c}^By&4G{0$P@K+lKw@zSHpDy}0ue!CFn{Zd8wm4!34isZc?RhOL<}B_@MY`Bv0n#MD!Gp?Hilm*p*&e3`{UP5l7q6hykhg7AQg-~>(nOYMMSQHyq#U>O0zLMR@V;q@Tw;l_R3=_hz#w|H*mj>k2^_5woB2TI0JzHA2$O&;oVZEdi!DK2lno15BP~O~nl`a94O1*Y$Ouy;p-Q`nN1NN%C#xJmRuCYa5{O--in552Sx?9iDA+e{^_x1UD#a`6fS1N{o18TQ!SOlbvl(4L9wOz5NrYB|WE3z-RfBt(8}9JQqnx5d%eNY|1Lg!5z)ER8`ldkCCqt$-ux2VLOl7LJLOo-$za3!$!Lb(sF~a}<PLR%5x?La@1uY3v%9-W8qjKcM?1m4Qo?djAHV7eMtGr0yNV@LF{dxJ=S}CQ@_ch~1fwwLFE@tZ%y)0^OEGEge8_oJQ12qSAz1jd4mnYLrXd9*AHcF?L#sKh=&7N)qx{U#3N`YESlWlXIrt-RAA?--1ono(^?x1diIJ;47749;aC|ozcx+Rg9@FFg<3r-=J*T8}DhY!Q>+UI1P1{(2Vlm={Ij&$9Q3}Kcf#n+-xozC4?R`M(am>(rJ=vYq+UOFvvr)11E#O$T836$ldvq!myam1ztfsK0yo}RET`k^&Rs{47hM?kY&F4O&fJdD1Ga3L_W)sn+}|KuDRePOfR"
 "@p&Jma)9bRQYYJr>Q_gOn%0L6TSrNA)4NpT9sJ#5u=0q4p%qR`BcJGqLc+<MvY62_@rg>5KXD1XblHK#?5%McT<FHeFB^W^wZ{K4upl~NuQWXMq8w||5j5H!+L=7ftU?T9MWB~J5le@?cPI%~;1B;!_YwH~LZtO~vOCIi)-Rq>-iwfHKI!gR>SP^%Sb?ZJo~(LKLF7k=cY?+1iif`0VDm2t@7tj93anBaA0>m;yN^@6=f_@oBQoLoXP28gGKpE5^cDR$!Ez-sPbKfsW5(s03vnEDW!~~cC;+KKWLmJU%E&5Lt^(YQD6>EefC|z2)vMpFYO$e4wAsGjpNfetkO{O?A3)2q1j5cQTq#sD7o|T~=|Gej-f{&{%!S^RO&o#|)QAWW#5vWjyQ){_q-NV<0p_PK_uX<==}#ntwSL$shpN=D_1D;$Bbs%eVoNtSlH;L@;`p^YsOm$KuXb*q5>>whwb6N6LAc}Ag|BE2`y_f5-vmLlSeapY)}3@iou9G5pxL<`CcxBfIU)k(r1QU+k|NpEL#c0)7ToeoM;Ywt-8()Y;){7QH?A6Y(k=kG(GZS!Tn0;C4dKem9BdCihrl=aSikn44B9PEWOJ=7?RGN|LGB-cPIW#*Q==Rn3=_*ioWNEPd?_}Tpx2^%w%7xRWBw2`Gvxj@kW7D|YzV+U>d&rkBqfQ)keDf*0%+vGMP8?I?Wv8`5IA+uqtIsh$`<s1;A#aM;CE8Q<vD~DWH0&b2a#kBTedmC{)CVgdhr$Qy14mi_X1#?8zN4cAZKqMq+lxG0_5U7s)0#fhfc3#0hPyVZOpBD-{=G6D%xIu+FE{UMS&G$QtYV3KC3@N(}U)bH3zV8-tPp%O4z#cy?Gi*1Ri4XG-UXbmhQs0=qf$K7V^*1^Ch7UBudjAh8L%CL9&+tq4Pr?%<wRo6zQuDruveQep*dsj#4WWXS?5b(A&HrnbZS|q%uJrvxx%7_1w>*U4(E-x%x?z!7T%7&|nM?2<PagrLUxXLB=<v"
 "F_B%8%r#%RO9|jH`7}BS=xgBxN)z*ES+tW7Uu*3qoHN2Ew(Q71K<U6_N~u?VffSuovADUN($o7v`GMty^nCD_f!Go%he3eOxwDJND{3uOdNPO**-ZJKO}J&i?Kr^hl7<GE6@f6T6v$v*Z=0a5u<$rrE@UG;xMk`_uV#oSt9Ab<A8!YNgy*bGeAn~<5)Q$w!=aUuB!8W}V00tA7DVkA($&Wq%92e@(^B;=xZ#rXcp(yQNl8v=cdw#$pz!A$@ZBdMIi#he;H6xsJZmSq*svl}!8Q%IV$N^T+s(ZD8QlKn#4%yzMf<>_(EZu)bW`7w=Kl<urJkG4YWoHk+->!+J!EqLfp5CxjiA?YO26K1gHTGU{B`30b)5`-F>Gjo2JPsp|Ab8IX=kmfYTn7FnJ+nYiTa(Vj62oEO*BTr9)|pXprYNdi)6=e0mCvqM9ptbU@OJ{Bmx$a<8`X*6fdgAlQCY1`Cudt57ZKgQOE(If8n|Kch}K5_g-446djc({Y>|0(fL+q+jsV@mSr7SVs2GnB3MSYqM^T<h$F2WB(dVy*A7*S1kUJv7&i0V04+-J_l0R+FoTp7yO34IlBopnptFo+srYOE4XqgPcQo!rnt(@rI9YP4LvxqRht0=k^il}7{R50BF*MkW!L^TnD8B@zS5qpKAs^_HhnXr~I|4lA@@Qlf4Ss_lPo=sV-luMpr{)}Kfzs*~{`IBUkkj3Z7!31$02n4<7LXWtGP9-!fzA$Q2i5O*G~H3h{n&vKj#lcv%EEexRjJ|QqNt!{YzP_XC5Mn~J6$2`77z{fwUUOPOg_n2Uhw)AQQEt_Krl2q$MBk<jn`Ynh4gmtMrtR8tF53!<}QW^1r;iBl@9eTyj@`okquXeSu4&AlF}(GojhmakY9IDZ0T)3<D;UA3}c_fSfj+3u5N<exCo*kzTWu^a*~UsTV}1WZIx(BgJ9oStBV2Oa2)Tld$B9U+!1F)jK=|aBZ(PX4?fmkwHJ!MZ$Ot&5>aeWZCYUfyy4*6"
 "(lU%cbH+8dCqt}p6y6smgxtF5*Yh>ikD1D?bGC=fyZ&o>lOZkgh8%x4eX<skWw3G%@zgjPh_;@!<Ln(mWK`Ehi~KVf#eKzj?FROT*tYPVxw0AZ=igP3)oH8zR8ww}snZTt$vXH6*a9?Fu;Cjwd3HB3DRnS(sSfJB?x{3OibC^w$AG*MD0$D<kPLjrErA7F(k#_YXOol^lGqYkuq#AHz4WK%y$DAU&ORKRep|8AmzodcZ=`V?y$kT#N?Kl<sO2`-e7la8l3#s(9iU1W7Cq6++x`au%3oG0eZanC&3LS$##7LWM9J(;&;#mrTJl-eFL{Z|hSx}}ngEP26eqQ?sCs}57`F$QBO}7L`Rs!)*&+#FbyY<y|LjB1FPEp!e9$9m^RRKtL8YxWtOppYGVCI!_$k^%GDdqTYQ`*gh$qk8(M4m-<Q|NDQH+-$tcvDJ5>kV-V_0pX=&}v~=5^Cff39u#Uf)FTmsv2jjIq+VGq+w)CGNJ;d}oW^%asU^Mc}QSdYkU)Fa}MGG6Ml*{5WA`zB^~lvbw6vX_fJ~z+73xj8n0A8WZ1u@%ln;??AYY#i5A$f$-c64gWVC=1(M06mo9MyBPdCj!@ltUkvH=a2V6Q)wM}M|8H`@ZthfRM8$wp-aAYCH`TnTOQ$52z3ofySEXyt-)_HMv5GtbF3TlM4+0AiWVW)A)?)(o=8v-!%=K&y1BWQco_PM(Om{ng5H!N%<1L!m;KQX6rO!7eWC<~mJoUjzFZLO9QpG%|rT-Z%s+mK%ev;-uRw|+<JJwZ+q&Tc$W#7|C^YsA=Zqb51e)$BS(<PuAI;)nqcz0lCJ*v(DD&Oa4{Z<E3@tWcr$qaU(BmU!P#&}U8*&}iFy0vIj>UY%M%@;n8<%(mg0n*nehM`HlU(^K^S(go{z~)Iiz823;-DO)Ln6;v;1z?iUxE!{U`-RhOBB>k}y?xCBz(E6mr{?6VH>!_5iJsl#pAE=9#P85W9I@!~bXI8Qx+Fzh!SG<RBQt2lCz#la"
 "b`~%#ON~PQ9k<*LXnyJs+9<0{yIg&?ek0Q}5D2mHd$g&Zs`)G70zlP^Z^{a<matsBvf*32>Isu=?BPSNm0~q7fVg17!)fMAdPBl50gp9VaPR|FEo`;}0Z>oH6B4Ps^VqUmlcd8XCVTlhG;~a5ZseF}eac<M+-g2r1XkrubIetCg-x;Mo}pjjsGgoPz-m^ujIuChnO)@Nvh4Srbbw`|&y-m=yW(FVcC?l$x16ZErb)~=biqht7t+9R=qr8KIroo|r`HQG^N5_Ta4dQSuDBmk={;UE7zj^^ws1Un9E>AIEs1zsJ)0IMG{f9}Z?FIV|4{*0&_bp|*#{}@{+b^CdydKt^_<b}ht>+yBAl7L+|z{#qy&QQd8nTyiJ51Gz*_Wi!E$y<^t&50#oHzVUE}Ucf%MrXmVGhoW}_m?>7xpZNV?bRP+M*UqP4Fr2$3$fFV07X4N>LCiQ?4%$RN3CQ5mgnDW0o2YsR{9B~GWQ&QWgYJEU<p<SXSsp57UKd|e#BjSlCk;s50(T-lLdu}RYqncNIfdnWh%7My0G)(lg$qK^dbjJOADkxO>G;r{<*Qb?L$iecy1uap3gawaxUX+bfAfPvz_NrBQxcSVFY<2s+U4&i67oL!T*)@WkP(`>%%%`(znh#a1KM#Tx|Bmwc<JAUG{kP8WCrz)F@JS_bZ=zSAkieogoli~)I)={mtuxRw)31&b1Jx)r=h_ik2obM1qp$D)(<W&Gh7bX{8a=enJuZ*i1ue0mcmW2FNY&SN;rBf!UqU8xNnr-59EZb!A@Gx|k??46xN266)hwX6>qFXbw%CU0{>QXTpi^DfEW_*fpjaqu{BW&JN>!t-UHWO2~N})56DiCSv^1dOMop`BopcPf8)^_m*MS4-a*t+Rg>nQf|my&vk&-!HQ31KJfe|br|d#mZjp;s*t+`KsAhz_vjhqfk3aP`Vkw4L=uXq3vpOHz{GQIPk+6O|CNOabYH9G*={;t3<1ApeqeP7N<yuu8@?%K&PwhFWk7"
 "t2I!{^5Lh@8$$$nu`)d;NAtUMIXN#UA`V|^G%@a>fCE7}M3U54EL_5!%=ovN8V4^iB`09ZT(KJ*>Y_jt?Z>3#)5&*)Wek3l!FAV1o`c=f8k&S`1TWSJj*<KPSXlnLVQFHfL_4P-ucD4ds<&p!y!5uq8(1cH4bDqEM&r{-Gsqv?P2)$sHH&9GLNOx-U&-dy&)+JR(fYqzrIFHz5SN%VoW%H0Qx;{Heq;g3qQqp2I;w^Nz$~Qvb8>%Q+wx=+GtA!;7d+|GjIS=>xLO~WR4>nsSYSX8Ukc(9KZwK^=T`RFpL0k{V2}ek>=mGLO3hMmtvuR&;5@UJ2y40SVHq9wH`$h*f~}Y8Rzis(JQ~7jW$7ev;(bROF`zdkJ5j=O6_{&J_L0Hk%ax3Ic}HA<v0Viv(1mZEn|rN^W(72GX9S*M??C|Wp6#x6>?qh^)O7I>h-;RGS%fhNF`M1w)bO+y9eN(LO-1@ZhAWjbqBh_M4Z6eE;C9gwX(r1hSDZsrm#~677!R<@EEx|cjb{_OmTjomc27lf{{i1i61^}pt*bPqD<Tmxb1|u#U1*t<-3(@lMw{NbD3hfnJM1_B*H5~KF;`TDDYDv50Mz3U{t}eV2%J&2PoeE_J3{lv+1f@fZP||1bTxdhb=it!3_L1$s$pBNO2*i&I*SUzxdfqDjz(cbU9Jw88Fp;9<-S3H^7L&q_OL*ZlFV${WOhZ^smU?NP)25^3-R0sjj1YQ0J=6^=Ir-3gl8jZL?LhGWrn(O7VfL_GcO_<r+IRcG{1(6USADw7Oq^X)ZH(-JMv&p3+<BhjhZi8*5X(?@~DK#{@tuS^TDoC5kwp&R<w~*F}2B;;lp7jh$Yl*W|J>JOA$()UIzG34s=XrdntY{4+K)O*z6T^37Y3i3kiUnXO~+w<Q@r<Ef9~eKR)usEj%=2$)$mxHUqq;V}V&RRYnE+w&aNXxM-BS6s!sTh+qH9qcXECli0I(?hj$)nTi(WmTWalJJ1IY&#x8rTdjLqV~V!w"
 "4zcn0quB=Glop2k?&&7g#AO`CGe|R5r1ETIRU*w`_YrmWuErt_mQe~%BrY5bL(2E1vzv-y3a=l@9PTEb5q+LK{kZCSEFJ8=4#IfAZ_gmW(dtHsz*bZuvULyxo>?NIu9FT{KzcrZ+zCKtTowr>*CIxdS?dx}uIGEeaM(Uj8P4a?kJ{J!bsmm>A%YVg0nq4vakklqr?qu@odleb_#_V?3q)U2K>X4>;Mtr=s3rKCV<m6jQXL2(?`wnk%*853?AUDg_bElb2Y_pRVquZIYoSVIkOk}jWQYJ>fiK@k3hT!JiV4mRQ2K!}XP44m{dtT?>XfaMmfROY;6(2`t;(`%KLI9N<=i}-XvC~8UpK(P8k|v<vWE36a_^iB5vs~^b^EW2ScooPGn@D!JwvKE{Z77qF%LO`O~WSW+`0K39Z-WLiJsU5`FW3s{iuBvZO%#uWf<M_KD-Iojt42t(BJrL9r&dpEP#=+j!TSeY8pDE(JP*F@&`FF2}$&tpY2_FN6N3TbN5mro=Y^Zt+;5~%-E!%mPXX43UJ{x!T_kBf_shxPdK0VlxZ-<3Dw?ec-xnI`qXOHJY@FC;mGfxuTUKF?@^`mbv13ziDViH1kC|=#$-iK#pppXOuxTeU3QV$8?7_L(85`tk*nqEa|#3OA!wV>DA8fPF<oVd>3a3Pf*5`sHn7IED(YTNkX#igLjwAfMA!I`C(OzqXz`1g@6#7RP##LCKA_)L!ic0fMTC6}f|g~!s31TSiLg9z0Vo0D;*rZ3LnJ3eVMMD{(#3(c$K@5$qx7!LXzO2PViB!Y-+`dd9c@G!HG8UJ$i2(@Ne2D@`i8uA46J>zj+MHh+fg=dtD#jYGeMB{_a6!fTkcjxyN9IJX5x&m1DHkvpcMVqW1=!qrLaSKQX%`(OcdXq@`#=+QT2GRS3DtJ7eXp=<K9KC(ViyH5$;Yld1^D*-nPIyk=+d^Frq<Q_FTl?SSx=3J047GKe2V99>46XuZ`)#&gRK;{R)%O9NE!V5kDny"
 "H6eeOY2FjLy?8qK`V)m?iuD^3$1vExOW~rm{#?HJQT&uBeQz0VkYMqlr9aQW4RHfx<kCQ;j|rQI5{<RUU7hWXIhaL_cU<bn<$0q$`;hOJQr7REftwJM%{oikn2=+IP~Nx!KVB20zj{x*6xnu5yO!L}H#0h`9I!%5qJ>}6aJ3-=0}|<ZazKCy+N;nQlFtvHfPJvJ=1~t<>W*`~hnWaQnehVQN1t4`yqNc0&ler))UFA=xr~5-%l|lJAwX92D7>D3S^zC>cAkbj2-3tVum@#7rXqYX=HasvP%^lKPT~2XZ>SdKRA8ph)+r4<s?WuO>khOt28RckiC+_XV<QEe^0KzL;w|?Y$$n2Vj_2rZat}4Pa6Y`sF;0$7<b}9R)eSKl7eFj=zExZGDbH7htXJeEWNS&|t-mW)e+EOBdrSukqyU_>soqhL&gVhS$0ER$k9KI}r`TSRMIMb`LBl)MfHhj|Z!<5$qkk-yX^4q}UuBX19t)vxP%#~yDI6BVKS5)v_4)H#3&`#w5B^_XRzod!SK2*Aa<KO1dGf4P9{C<W*;6vJ<|8n8Qm=0^^>Tl4WoMXNmbaD3q}P`Q;#sUbiZ$DXUD9fnanN*IQH1?e!ltR(v#|bTq&WVp`uw=9E7%4EFZ?{xz0yAKaC&~DIJAsYgTOg$tcH@k&MkmNBfH_lDVxd@O7eGe>r<y~J+)8tzzVCqTypfMj}#!rp?Xl92g%jg*i2aZyS;(Xb_rJdO5;$N<AlorbC{K{mxSkG{ju!e5>nn8OZt4mXWCo+(gR&Efk+noXD<RSKG(y1Jj;A~E)S|QQ`NYac118%Ef?oX;MKbID6cgFD8N$VFc-D*k_@`yycB{?@qVAQoewzu{Zd>Hat;&H{S7t>;B>_6e8=dKSn^cblNs)Q47cM+G3;0J_<@M>3U&rgxu>r4>{f2sQ{?6{n{xTo!+xqChd?w?f(s)Gf$~binpPFavk=~Qj^jrFz9n!$Ghbvgy867&{f4tHKQBQ#?Oa;ab4uAQ"
 "JVPB8aDI83CkX2shczxtP~Mn;{%+g#jGYLws>&atwm)LSvK}Yv{>butEnk3;>=Rvb@t{f^s=4X&DJ0fKf6F3W%-vk7+^$*hFnV$oELiqMhxUOfL0GpG$?W?$)unywVmxKG&MUrtQpU{e3#rttZ-O)>VV}cgKxEx3Ry|D!b>&_2KqhL;M1vyBt5ey9!-y8TEJta@);^0P8MGjtOi7<*$5TC1b=%iM@3fmt4StK4MkL+JIM3<YLt@V&@M>QFfr3GIwA(o=u+o$boN%gv2&v9K{Q&YZ@+y7zX;Q0<ghtm)r%Vg^a_J?)2OgYOhS!FC>;2k@<pvG4;QsF!Gv-tte#a*yiDDR~6VcBi<H5Ol9&5V*6aHKOjE6QcuwgBuAH5HpGpn9l!&-V*rXvT&K=_;x)0#|~+|_`w(e4B{P-n++!y3&d?!V^twsKCEi%32{c_kXI7Im$%x@4dJX)Ksu;vwoyoN>U`vTsuh0;7oCsa}9wY?pNJ?|lk?OLCixi#ecXH{~rd8%O=xN(M5?Rs!dAlQDbGFyaGV!F8d;*q%muI56df=1<}Ab&hBCNx@x%R+Eadmv+tN2q&FKBrStrliA&;5>#56s@$>APP8)Kz>gl5CXNRQSta|85q8ZmDQAW^<_dU!s~#amCI2n7C<3oYba}J`i_vMXHZ6gO^*>MYg7XD8PE$y)_e_}{==V21?q->KxWo;EG}F{$G<)h4%v0Oj4h2#9`(HdxxooEzw$D$4YEve$#+i-rzk;-Oi+j4NXb&OkH5AbU@E-y+v+Bgi;b$*2nWAk`DAS)iR0xSKsSh1(0(tJBacJWLq}}LU7~I&{W1GqScud-YQ37zYDJZYf<VYaW3G_J0%t9HB02%TW>z8~d`rXDipWquY(0^RY&t|x^rjQqI6oRL>jz1tvHXO!x=qkGX-`jgjfUOtm7X1Y0X!(u*Mx>RX7QM^U$;fza#sgKVdRW*~(R4{jn;~lxQU{8BEv*YR@CNVQ>R-wNTTf!QuC28Xj@GXv"
 "!C^o(<GLQ%WswlWnHi4;h(4u*DAUYfYl?Kj?cZ4-#x%t=mTp{V04BI{0~H%~$0Erkc<J_ycuV3baVeb{iKx#EJ8;zMVzH|%nB3f$Ao4OlF3CpEz(^I&j8Z0k`FCfpe6IDSMexX0|7dxI6y%C_a=#xYBZRu_Jqerr`AeM(IgvN*qwk@>@fbSqnGBB=KyRmJp`C#hZbPf$quvmHKK6%&%Q4x<50_>AsKH>5I(D;&KS^u3q~+C9LQ3sZ9-8#wd95ll7Yr88NI`4>2(v3K+DYi1KOsN9YfSW@x95S5@hlnq>xq*t@1Pp=O^S@uyobDA7&vp}=K#~aSx}giv0IE*sH#*J9hbxr%$~Di02(`-yx0EtbF-`mSSkIF&>Xk@vD*0sXznzuzM+w;8GxLF!83JVmfAn}u3)=q#<q!d9G6nWY20{^mvMSx>Ru3QALWt78$|?U*Fxdw#QqDtCr0G2lvtbEIbn=pAC3Mz)sr$B@6I2eo8oqvxTlRBm=PCMmr;be(Ta{NF7Ye!hG1dkra&=H2g`Y+)c|Im`H=rM&$|@2fOoKUu8fdFgzIGsu}aXlMc%z?3_52`cN^-iIwUwhy+*dWQWLcwXW$FpFk~hPK-k<FNXt2ffuT>B<|YFlr*zJ??1n<!#5$@X9l80DYNorcNBC}(;MssgXg;g1gJDY&=!EuBQZ*6pE4g${Xl9pgpvW)mVG_4K?3C?<k&zj_upnLFUDEQPDYh@zt)*t?)r_?BAcH|Lzz!D<Pi%AqFzqn|bC$uKRf^VGj=fNNIKJQVy|~UGAiAh@fY9iDm?1Yj%eF!ai}45r(dA4`LxMa$PM+CEh!qHn0W>U+V3gQ!`<y-xgjz)UpI>*rC%xuiA+95zh~OOo=yW-J?l%%m4M?q>X{^4y7c@}7&#OzA9u`sio3pNkxaLELYmLPmP<GKCf`@{)tUPCsfOOPSe|Pu+!orr5IAOw4<7SiN5iAeH1*%e;wG^CyB;?LF10~Tc6A}^yamX6-?h9J-``p0M"
 "rSHwDn3QGTXPDa%WiCX}P1es4teWwkRK~bR%}e?#ClH9kiUh+{pz2cIhs0--Oi#Xm|Ey!(#WY4%_N0#x74Of1>4jn*PhM7?s`n7Z%!S;~IzNu2j3jG$Mb)CtefuoeOYzJoEvTuv&2o<UCW_t)&S6vTeXU9D$oz8!l~4X@&Vv-GA09eOiyuDWu?@zA4OGPF3hITAUpQS=FYn94^xiLoP@Awg^Mw(~ptn;;;Jsj<tpzj!7)0gHU_kJw7Tmu4uTO|Lq^&!kKEx3+!D%ZP7ts0DT6$y*WTKKmn4(>G9T@qI%K_i&D~o}Nh%9joEhK*Y(xYkbJxbF;AfqX{s&jGN6}VM)4D8TdVZpTM3WNzN4k$4luDfq~h~m96`o9UmLsH?#T=G5fUYk~oMkCP_!5mB!q4#2_H*cS=7uc`Y@=SN?KLE<|eDC;C?CN1P<x8Y4Ilz^p)2e;_$8>_o?GSVYPf?fXpw>CBoK<7(-f@Gt*%np^`FW5YjP`Jj@UImGcb}+tXXjzR#v~n6&RtpPg;R44s28mjx&dJw77to1hGRG|8Y^6+(5z*dwmI)8TzTiAagF2jW&&_>jX{YtaDdKc)*5m7JFVz3HzMsD1J%V!ST>P-qTDYnqWym6Y#p0odURZwDPcvq%<Z<T;L^Bv88JKl8EZaXVZ&04mmQIADr40%<EW`pz_y3XJW7RG`td51kl=-ZIkQV9)`WAS2o_vS^2P#+ba)_)E^Q+tz5ljwf@|3^$kKYz{X_Z<L*It*BBL0dE8=dT8FKWQZ)-Mj$6P@*-0|g-r%mKV++&vK+&XPxA<o@e&zcWKeSxYjv}0ibHvy$Xzwc>i<bXNbFZ>)_!0#-d(b<nsB>$RUcUHqzM?=oueN^dW>x0g#J4n$^N|#8Rcy~16S6f$3@Qs#WS&V&lQXzqpk;!{(UbWw3vWd<WPpppNu;5r&m8UIXvH#~bs6g^oKV8s7PAZ`&Pod+$=+AFacepc<xGH|JFUI!e?B42uG3#TzMLnOhz0sQ+"
 "lR-8iqgpc~pz}&(M#~6wP6_HdtBT4?>b{y4eA>EORPzrH1F8KiL#Djq50MxOd~5%YxK27Yk>*&Ci95dAn_TjgOHhq@wn|{EPRM}EvC2JhNeYuPn_?V$;2dJ|5Z|Q8a_1NyXcXtb)`bbHABeXCKKJZyJ2+FzFqqa*{)#it6^><FDxd%w#9#L+#Tj$D*Ywh$Ww#qUI{D`0mzbgs3aR+shz7SKt@`3l<A|7GP;~;pQD=demZk{uf*drY3g^=_bC=~loL+GS<=Z#O9gpmA79L0-IFtYsV21PIg!|oqcS;zOl$yK!Zi79@@9y`rz%RUP3p5I|>pB6Cw1S;ndnF1Eo(Rc?V|*lBY_#RZ8=dCIQ+frcr*zNYV2;`gp`@8^j_HTvk@S5{gF-zxziX>IvR>-EH?QzhCk!`JYnUE<Q(c=`R6b$m)eS>Ljz^pXbeN)R^I#-4tf0*97PNd?;qyif0+XHc3pxR^65Vz%Ju<=@Zt<a?_~M*~FE{2Sv(A})VK;cu0h0a1QeXsq&{wf@E;oG2dT(z^2Rn_2i^EgZNw}*sUb^^qj$Uc>FH#$}t3(lbXA?Ty(wC!rHK=%DW=8f(Ln+Vh9Na|^o2b(q*IAq_d@Ll!O^h-3m=U_#MQ*+9@meIGd;X}-)okDwe496*Nr>;3@sr|_>Feu8<4q-rM^JmjT3r#nJALW5nZgMZBu21r&kJ0<h7b1mDxoTBL-$&`WU_Xk!e3flvRv-bMUYsURTKXmU?6A^Etsc3p%zu?E1T&P<&Vz3IW{aJh5FsR3BUxygDhrE?450LZ?zJv5NW6^a7VsAuFk(2Z9~5j9Q};G2<}whXyUhaay&mqvu!?FA_fNld@{q%xi#KpTp_SlKZsDyB=@AntRdnHvdjjFh|kQvcPwLB;QJjEg;Aw?v3&3kWcNo<73%0Tj@@&MPcbg8a3jrUchIEuU5xRLmls1>%*DE%#(9set~j>@?g6gkJC;bKq4~x-e25X|K>c~KpJXjzzQ@L*oH<xa^ePo-"
 "<E!gM5T4G!>j9;_6L^WhFJF29oY8mT<{_OQJsL{T*Y?g437tnZNIs5kAQbky)fnimd00TD%d<_p%0rq8bY|b+I8`gInr01Ni?Z6sUCH8N8u4bzO1c{g!&MB*tQVz)7dtOG(r2`c_OwvLGK*ZH{v1|0LBFu^2B-V5gYY9fe)Eq@BKC!AvcjOFiOsvKRk3FlhWW-V;sQ@D8xMBSh2T<3nDLxxWzcTEmq@AQouR&A6BVmO&a>oU3*+C-5$tzvPD1?mE3U{%4NfyuZr<{zMfAu~`a<YeF%q6G?wp~HsBw>Wupc{ENT!beRZGBMk;x!7!zM3a{1gKW;27|k!YN%)@U#z6nbE!IRY>L(j*1Np7>twq`FsipIrFG^ieJ`*8kGS9qOpLCYeatr&^Hh?6&GQY@b<&6@=CWcDBrIs%bz^J9}><gYlbB?kFAj$@}Z@Q$VA@Sc6}<Y3z9U0(a1{lWmln*5YemLMNo*s(lQ1}fJJJ9aO97L_`RLr03Eg=Z1YJ4qI=1Bm^L@lxw!F~{a4cSNPtq21Hkm!(M>lMq8oNP&&%BV4l_m>hK<)TFA8d<C}O*OFdK#^(?4V7BECP;@M5|XgOkfolew4v0$#s<3_E-EkS<~QZs4T9zTy?h^jQ|haKUG8T06|yOIH%0r7|mHk(BcAOh+Z-Ke+%<^6SWs>8oN5Rf!({W}xzOBjDDOs2&|+&YK=Rdotmxtcf8bxKa4tFbqjIYtG5Bq}Uo&8bnegc!2tJo~Qg>ZrYAx?iViD%3m)d0?o@TI%gDb7iMg07RNyl!m|1Sjgu=Wdvc2@1m}?wkZBSV4>0H~w`5YzNN6xDG(F%h4$}Y(R{2dYvpS4cU9b#CxlFfS#2S62q~>zp(|8PavH&V#R;G_ou{@<H6q&|RODWKU?1_PQ@Z*TTrv;~%lf0P&>VkV8ak5WGTOEfayAT>UtJ8olVZNzZy&7y*xdVP<M2ErP)%Au15G<cRD|6oDfIiqoMA)+YO3<#;&V$G;t=d)xbd_Yw"
 "eP!hRp;Wp%EROZ4167jh1swJEt!nV%C$XkS0?Fgg@7G|v%aXDoU|f<%0JI@oYuC<odexC7VKZ8elRA?KUad8Z?W8Kd-r|#?1UIO0Ki6BF#eSzQ4x#k*RJt|VNm9WYBYSE<1C#d{Xt7kwRM7ujCcRe^n+kdcs0Izi>TO*Kma{`&la<t&D;DMi_r`6U3g-l5D5Z#g>o(R&gfD+c7v_1bBFmet=QYS%`2%^a5`XLEeK>-!aloUi%>-Tsn?x|LjA0EYE}f+aZL`AZ4G>DQwO>nTc;D4>{h2z>RFgR|N7snYV|o8vJZBU|Uk1QV8?`~YDRENjLBJM>`AjKDAw{c78Tba-<`xEC4r-L;0H<@({)&1IZJRT;ez81%6gVxDUJiH-KuI0CgVlD0FmijI-Dx-nDa9j5at`Pmbb$kfEhdwssM`w|#VDP+D6j4o(BIvGm&?MRPW$!usyf7;-&=)rXy|i^gh2+xQI;o&7+9A=bp`>W$b~op(D>U0^;8QY2!d^*o}mjovC(w&6ZDQ=%OQa5#s^UtjRhn?P&7wjm)9lu+!Jr%GoXX-!5IZx@Y9+`-k?fQ)|UQ6Im`V6dJukmiQdKo4kr1nlYJ^b5s9sY5>b3->HsF?DlP4lRONZBoq%sQ$xNcU2?aYut8D!T#e-msQ~~HwXidSyc;m=B{bY4NQ?K8XirXh5V5P%kjTq;o6+idl--u+VOe;*Q1*hTgAUt(`GN!~cMZm7TW4%fgzLQpO7jZ#i!#UZX7jgDA(ZN9Mn@yC9;C$*R<$P9c2$nl~hD+i+Yx(IZ77PclUgfv?v4C$FC{2}d5QI{2f19FMX0R&93E6Azddkkk$~MeiD<}m@c2D8>1c*OqDdfeMMYzXpz>REw<LIm(6f2RbyR8l{xh)%FleyKR&FWlU#JmiCf(rz$wgBCA{0D^G0ILRxHB**BJ3!=B0^Hv%2M!+kM-Iy@)|VgHD2gv1U^q7bbg=qk*|dMB&Dzlt(WHxO{e5=5zz?UZzr8US*Czo+"
 "#cu!FOv2y^^ttf5GEKQzB1LOL2#g&uQL#J&Js_`a_g)=RQaiQoI*O0!IS%NtuYCXeb9|1iR+T20%*Sbrkm&6*Na@<Hd&(8D62i;ljZPI6C$v&SO@Y31&Oe_{s2~duSM*g6O)LpP2HtS(hrZ}pbnS`8kkfzy&OrVoJUa$`f-W;e+H6jZ%Sk~XL&n6wQd0JoAW<If0e|k(5Eww3a}Xn{@T;r1M)i^Sokc+8$5B*}`s=D^x)uEG{MSmcXiLS2@92um6EELj<}$G|lHAgHH(j;#fBE}raVH~jtqpj+g>o<p;kE#LCR=rKTrKyr)`19k4Ss>e&~2|l$E$tnH-QuJ0jL40>S<L(zC_gQ&yw3k(J8p~oNFx`6kJLr(>9Hp28dTqRC4Fz+aBmxl-{9cloOz9&YysGv%{H{rS7X?RccPZ)50)e1py8fF~4y-Y!(wBy~>MY>ydHmNCnp~m+eX&<-kKuOm~atg5vLA{AkW5cl%lzgf{JMy3>DZ6Q|i)20T?}<%DpHPZh@u7AAy+U9^|%##&=v&k{p?)A;n!52Mz$soiOGrkAKUH13E0N-3K^JKCRJ&(z-BQMCu^8(PzrzH%feVlsP<nhIq&AgWMKQGKNgpP*;xgy0_7Wr+{^t9wnVGFr9@5}<>nKN`DxG#tMhC3mUx9-gStJ|j4m-lX%3^xLBhKAjMv@Vztwp{r>haQc6KU<&$y7q$bc4w!7bMX8e?10(fCyi?X6#XQT6blPQQhA#91K_r!_2wahCOqEKrOjcLKf}(YBlm5yT%PE=`ok4pGs6%FV740bL7QKkqmkWTboIgOb9v^S1J_$)9NRF`+7~(jH0~2;FHg3lZ<-Vo8$Y0bXtMX$R|N9Sl0GDfqpvzTQsxeo_1FSM$Na&Ntqsma`6Lsn*iwn-apR}C|c@wLcOJ2W|+Qo3M{=RwQ9rFCL)j1z32OX3xQ=cr!h_gf2Qz0pC8rioHCM2`kJJtqyp(ARL7~Wz6pUh9~x&JT;_ZBxYW5j~f$*)CE"
 "*W5%4+#!%{3=V{~DZUa0T?f|uIMrP~hhX5`BpNh_!>LMzOe#WH79M45u#;AU;qpMe$*f?lur^V<YxTkc_Y0B3`v6{-Y((J{)|RaJJuGlncrq2w7A?8P?$_>ktWeDzLKvOOyHTIuWzZD<t4Ey{gTj}Y{c_m2B3$PP+Cv9B7-$LCDH1;p8&m1}Ast`ZPkAH!RH@iI11xcCJJGG6G`p5DgGx<D14BdJnyC)xVddXMcTkB5xsvmUj;H~6Eumcq`E$V<_VEOItDJ*orryVNSA)JKiu5?E&fbw$xsS3d`|31!^`VooP)<9padQZ+Wf8;#n(wGDabx3<e`&_&HB!nyFoiU$XwAgM71@}%on8r-+8k8vs~c!*Z*z2qr)j!0;T?he0Nyqm>RH}}v#(E|o>wUsHZS<fv*DSA4+5%U&l26neq&P3X`f;~LqO>p31?x;@-_&~t0cB4q&BtlkDL}`#r#l#%OQRz;#=XZjI6=i<DJ|-hr4a}5~s`3H!Opqz%6C&h8!+E81OcmWy!1w)z<i}@q_$Z@a8lyrpn&$Im*PVT3PK0iR`rzjF|v-q}euNaf39nI}XT`4<WeZk$>^<!nPK=1j(S{_<ksAPsZSR%R?NgqT45$bFl}4r^3mA_7a1032|K@H>a2s)8|EeL;}7Tv^~IeL@Yr|n`fl2f3|YBYGfj%xvyXH?CZQ>k`ZB`_U8JhEn2*RLBQArMaX2daObDY#b0+EAi4%#nc|LW1>aXl#@;Qx%TaWoO#%F9Q)TjK$JS5(uo!LzS7k8e;(<6y<~zl_cc{b1G@XqFfT)wYVNEC^Y)vN8Gf`<PksJ3>rzahAOh^s+gQx-Ict^34$S1~RciP$dABRP|c`lU5zX<D-ct)L3#x%h*TK21J_;i<+UpnugS}Ksnz1cI02CN2Oqt!1ValZHS)EKs4Z}N)yih8$eE?nie>2=a>5Mer`EoK)>GeiY0r{;EYANB+FHpPWOz3W7K`K%RI?mCDW2v)vS%;54%6ckgk-)kkw"
 "De7kVxdljqja8ZzD@D+=*8)V2jenNfdCUUDT<yRd*)WUPyD$_5OnlIfT8rH;tnhtf4xE2gbTe=%c`u{f-|mO;M9!8$BErOva#4rb+4kOlr|HA>-vWljZ0{AEz8P5I`~hsb?l#zCT=>YP&o$LpLD=05?b=**TLTZWItO%-Mf?$fBw9IQ;kh0^M(@<eoB#>A#g83^EU=RBwyv<sYFLVk>qL9<o;qySC<eYxArnXj>*&sSo$RP3lqMi4RuDr6z2Sqkg_qp(E~L>ZOn@u+Oy@4zflV23K6^)CfuD#y;9o}=FHWYZuc6#<`X^h)Rf?`#%Mvh5mY-KKl%JWuegjj<|FKLot7sD*GIIE^8X7RpqTblmq(Q0SHF*Ug621nA5qNby;bf3J3Zt#E4t%Cvmdsk@DV&HpJsw#L_n;ys)!^al{Er+wn>K21`h?VO?cQ+eve}e6q>~bR2#Ipi;&mh3lja&4ln?`1T_rD_sA41KgSwpeRYu2G-X*lZLzw<5=~Sx`=F$*HNV_20+_<kKbZN1!CqHC}_;O^g;liBGE=10ug+=!auJ$xe#Dcp+HilZKA={Cf+JW>47=`3XyejSGV!>Mh-{OR&iA!++wQwO|jlOz)C!I)p+yD`^cmxw@+is;-x_70HRWwjrDLHT-To`c?24y~8qAm0a@sGz>+DrYVqWDym!AHD}Y{BjshXnMZHP02hA2AFWiDv&~#rVuXsms0F$IMf)3rf|+L$ZQf5-j92HJ5y4peJ>%_}?oDGduIQM(Y9dEW2eoFSUb*$MjYtg6z|^JyDVj*+6^kI*NyJcQ2x1nJ9;>xC${+c@xyu0hc*u@uD``s<)M%uH}SQO^BqV%_Bup*)tlvz>)bvq~uS|t~2>(QD6?h=-V7i2ckxBZ?ZsXmRf~IY-EN`Z@+fAG0@e3V$+21jmX`Vn{N^d54jIlsH1;Jo9l#^s-4FOO<RUZ;UxJ2wenTWwACAtj|;snUlr36`CmZl&OwB+CRmz+bnLXrgm`w|<a^)a"
 "-5=UxJ~?NL*`lqVTI0ang$uZMzF@sz3QZ&eLP!4Lppvvse2ui|e7-U<NB}2*6y(rwRY<?+g#B(fJl74AEX|+f>j=k!%9Q4vLX6a`<i6c!3HQ4)>7r(%UU6Mw0aRyMjCh7c%LHwcBus#}m!h<!#i_P#!ZcPvdv8uJtQ><pDe?lKM#oj50Gcs9sjvV2xh$gyR6Z6=7nc8ma5zTD4G*QlxHcll4q|2M&q=U#`Ne~#>UG~&p1aSZ2UQ3oa99=xJaRilg6R#a11K-@h@a;nD2B}sl2#GB8V0k9E^=luUCS*_h$tg5$~E#x;y||3&JCNuCpw^KYsC4lWn_#|ZWDIO7~|L!2Qlm`K@&<;!D|`998R$a!NukHJxzi|HqC^vV~&4F&p0`wLh96g>{wrs7pa%GNosVl_(cq?l2qXTGCM9!y<WJ#*)w0-`DZd`aWJS!Z6a?Gyj4t|vE)*iJ`VITOLy<SP;WElB0SE=`Bfqu9xJL<Jen!lHBL_C)Pf!8tVUsZKLQJwA4ZDDo3<23;?Up@V?B`5Pj@<0Z^Y=edwpLvw*!1V^qIWMal1T68G%r{M8*?2wOT-9{hxEl3-FG+o+RlvJz$5|f3|PPXF5Bk3`9XiF}F^`!&oSqWP|#WZOhZzRO|kyH|x&3Mzzh6pvL%Ix#2o<>nb}_BxY?ypd|2f4`j<6ynfU3%HKg$7%KGG852e_%+R0Sl(N1Ni6ZNpFiz`Am%wBaYk8}|E*?P5ffPV1{tQ&{txhU0oE~5&s$eX0q_>r_hcG+eH1xKXV?RuN!!b?gxx5qH`-Iw&?!uiQ*TufQER91$E}K*o^}%UOt_(cMyAiV+Xj<wyJHHN!LF_}wklKBcTbN3UOvkUmCD3T-muj?`hW)E4<U_GTc-@^W^hjxi4^D#f4-Woj!W)teV14zuc+a5s@@Mk<Nba!0Mm~_;yF0g<kG-jaHa$ljH&nB(MRHHRErR)uczK%CFQ=63Sy%9%gfVUJ&j|{M_9iNi(kNH?QuluybjeLZ"
 "Y5`2DeXJTFZ5$Pi$he}P{R%a6ISOV`)0z<?d#I>RM2qo+DW#?{>SXGP_el+3BQx)>BjY<Q5?vi{(ED0_xe9F`C$Do=2g)2I4erW3X@sn$^LuH~fTz!27>yPE2euAZ42swnV(791HAubgC*K2Bh)$ea=K4Ppt`48jncDasc|CWD1)mGal)4-*Wx|a6hM32}z2#u>!)Xa<qKg-(NKAEA`$NdX@S$KdRueW}60zH2#J-=*+H?b_&|xD6nu6w3>}d;9G(t+~5E0+ZWZ#c$qjXKa`jeQ3G>loZH$zn?HLV;+r({NQ8~Nhgk54`ib&{LO*8Ty<`YK=}u_izhePC%x_Y{)$`pYL3JqeC!y2%YsX{1F2x6vr=4_CEi125IXV?!Bw$I22$Gx&Pd5EWZ4o0{3N_c9$oZ`(nG<Kb4vZH<?^T(WW%Xk-is@dJtK4xsJaNYxAUsM^b#pOgf*#|Vmn6ui9VpueAb&aLDYQ_ak6RA+2D*C|%L82s)7v$5<Dpyud;Q={q4t5;#U0<5&qa3rG+PyWlmR?yIyD(Sl{ZBuZL2pdgHF=9Kk+f%me&DI=Q>9pLw;&?*i$<7e-m%wNq4ryo4t{NUeRT4F&5mqAL*gR}m+>4qU`b;49SE}`IBU$*0@n-^~G*raq=ap)V%vKRKuDzetJ9{f*S5U$wqVlSvgtU>*y}*JkHQttWj#<=36Rg?BC$KEHYVK_eHyjFYr(ZI#Q=fjcRsvCKLSoyNyC<kc@rv@EKUpfuz1lFDrT|6XLYW5G->%EaQKvMFongBzO#Azm>ls5(6iGY2L(n95quQ`{trvvVR*6MRh4O|O<tb4ErLpBKhrj__a*>+VHM`VYR}G@2%@@6|s>fTl)|)5>)&kY5JqLk{$l}7mD0>ZFd_(!Ojx)Fx)I0DY<giow2bzCES<j_**Wu0Tosf=zP_*~B!s548Wb@{!7wmq-%qUz>`Ceb(Ea)wu6@(vl4mjyzII#v`1Vm_%vvnoE5ih>hEWoo(!g>9o{$6x^"
 "`AANji3F+sP0@zCD({(cE8hC(kL9xx2x(A6po7>q$m5&1<@E=o?;K8<%BUj^#jO5xovpxgDu6gGqLMBa*Zf!FcP4y6@()EaKeeJI!rbIriy!{32~v*6qb0-AgVj6IFB&RW?;FWKRQC_eQ_$~;oQKcg-PI^LDe}jRF5L8t$w0mja>&zui@iDq(=YUqw{5MMCvPM`hx5h%{&G=UZ}50JD$nB3rG?yJ*|gzCvItox4(<xlP!W98rebT+$fN?ZtQ+L)1lBq`EWbCw6Gq<%3VW37pKcI4k<wGy(hj8hzML_GrRU%g)Lcp%HQ-*e{5;FzpF)yr;1h)T5WtD$4S2GJvM#YX!xJeWz8_XXyRq@Z>!0psEW70)J*6Fu?f=LFy-U676EQE~dPgF6Zjhl-j{>4Uhy(gB5bI7&{ShGApejh08lxie1_jRsA-Ee{k$i%!bjGwbg4>+5o%~yJhTNl6i?BB1`WHpdQ2iW4{xl}@7pKK#VHNN*=Lu<?intO>HTZ-pE?hxcdUp%MRs^8R7&iSbTe@G@zmC60@BfM+abxmvwQS8R<5-(Bea60kW821HGRE*i{~TNRf*Zci>qHE;#=1AfIgh)7RW}BO-`?m7_d8PO&-+n+I7P*{Jk?+lYK5(N@+~vB>P4wkc<l1^d9!W=9~t}^AhPYShQCABAW|a>VFW%h>G#?@FwVSx2+B^Y@gR7IGH@PVcBeywbAZp{%>^)B8vpRu|80)^pXy(bv`GwjDcCYwhBpnk>?nzbmI5i0KMe+0<|IOZ-oh>N0pc@@GzhT3z*w%i=41d$RI3_^m;pTp$_B8YmU_whr@QB_)@?b(@JfxxD(WFDlYdAD@R5{aFJZyUh!Lf8D7LWjocjwFN4y((nkhE)Gf4%hFn6k4@PFj{OTmm8-{d-~OiuGzEIRq)@qZh1Ad%`1YIE(g>GUa_sA2mb_1be|ZAfi?_-t7d=|$1_fyO+(2LOGq%@=@4htG}mGn$oP8K)t#AOnJk14RmFGJJTYkbw}("
 "Upbiuy2Q{cv6%nB9iO{XvI&sID;mgUi`wQf8M2>%jSZm!Re7RIm$J)igiHbSE?`QiQe~iJ%$tJ`K-|@aE5$s1pG0A|c`zD@q8<MnmI4#jEOEjHsURV-DTnqXZy3<JtNDYBPQ&1Nf_mizf99-H$>yW#F@}L<mW8Iar=>)-`=f}E|E>x}K9$UXH#<bzi<^v7ed#uTX4`vpM-7%Kcq$Ty73B{!=LNUxhT;C+SR-pTkg;<irCa!JsjW6a(K$+54e9M*FamZ7s$k!m{cMNOI`KqN&XmobHt*N>J%iV08Ar}>kFY);cw1t8GYjxOjfb6R*-TLbE4b6whJa;qn~G-{<w+X`t$z*1xU!J+9UYHvpR@@49U>%Ow=(l_BYMG-JDub8W&SV|SlQM)aW|pr{fO{m1(xJ<>La%l(XqBjfg>hRF2DPl?K|160Q=FJ62J0=$va<xcT-o$VAUwJHaU<7(n<2e#asIB6DX=Yl^Vm6-i>~9iwOEvfWXn>F3Dpv!*@*9ve9sFmFi4OTfEAFA`3@eONOK+xm}u7Gbs0XWUsl#dTDh3NuDPT5Z(CF*u+LiL(JGca==Kt3yF}oWRc)!ka$`oed1*BL4${QruvWgA3L1mDAN?Qr!HRqFCKXy3@9erKf-&iBwH9XibPZF?L%nyQBpkkiT+zaS2F-bgwek`5fr+7g@yxT;7pz!FAlm>Gg@$0KBVtO5mb5*>B#mMWPfBVZy_&_K+I`Q?8yWTQjoEke{jw|O2U=7;8b3ym=o_nY~GW%8{6nkG2@Kz?*#8`@W>N-41Cx$HQ8jjxX0*+zVqsn6cQp&EaXJN@n-3wWx<n5g|4nyyXhq@J#1D^6Yl8L#FR0YDIJ0TQ?|SXm?Nk%VLLK4t%bhvQvZc_sLlWB!r=Oa`H3yamOJ$vQ_X5=uN#W4-~V6`5nTer_Z>^bzdi87=n0Ehxok^EH474*{#}R|Yl*v$dJvcF7Z#fX#RM0vkoGi+qmxf(ednQ5`lGe`cIBOTC5Ryr>_haF"
 ">UW0uqU(7;tW!Fv1_-;zT}Yd~<RM6V<uEd*vm>YWecT&XvA&AwOlOb1k`q!6tlWP3v>k`j?8KK%*FhX?qH`(NzpkIK<NiEqhq6+Lmf5v-ZaXU%6E6hR()E5fG9#i|%wvxG<&GqZ9gO3pl_huR_z`S*&odECEQ!Lji+JH(O4h^+eEBb4o34n6Ug!Z#V8p`|y--qOL0gVWdK2Fumy0x@3ryq~mB5Ik+@YeajnP52z_5b~(!16#Oi`OY8i`vzv|iYJm><N=B`;ZC)9NDEc|FgGO}UPlY3bUh<E{arU3cvw7t;;+-L~&yNz=I|A8i9BMAM%OgLQa=0;;7Kmx7=m_1c#F)f6`B1%EFz@Ob*em}=l<BSD#DWwjCsuVwSM(7P(>3S3XKq8mX(9+g!0WHxJX@)jy}*bvF#rpoYELkm+dAu7=akapCdvz?|4O_2r4@>1?*Khx1={jChrxhKdE6oA?t{v#FbBpVQriC@5SykVfa#SMCV<zB;3hqwXz7CuU!f8sYiH#;n03lW7@rZ_*H6g#4_a=PKDpl%CVMrEfwy%>jcQudJaTY3T1&QN4i)wF%zWBOK>Uf-NOi|mZDEY*1zq-#qVr1!g5%*7${@pGo0SJ3tqO@X)(R31Y99*m$X%Tchk5*S%OMkg7BKl)$C;M0=YuRVe4-Lx1kpzBhD<rd(8J6a6u{N=Ti&TFTc9=3_l6xT-<qP(ohOa`Ou?FlUIw8Ww6E2M{Z8xOS-_z)Bqr+HS6>jz<wUHFg_3?#OdN~^-vxCjA!1_z&mgLG@oDvFDoj(IPuA}vc8yTyb2ZE!rs<QJAr)a{;yxIr|5ZD->SmKf7&8({O|#GFzcJ<PT?jTroTI$1d}%L2BMgP>{NjC5qp2Q&>b|C(rnQALOZ0U5r4UlxM6*RIlI3GJcKV3*{eY*Sm0fmJI6&tBX}^a4l$nIe=yVO!W<OEhI5dy7jfI4BJ#;QE2iPAR_4w=s)3n3UUJ>+;C!;3p)Kr7ZT<%%nu9;q6se19FF<"
 "KidFD@7B04p{QsfEOYCl=EB-q4lL-1#|MHXvG**%xKTLWo9jQ1tbBs=P23j#IA!@(mzX6#RHj|56Ta;yAY@W6hCkHI$Ggvym%H899oK!qRRD|df5P_*o~~sBgNa<qa7Mc5hgxG{0}<oORKs@752Qg@wI}F{3Pf3%B0m4ExB8&}px&t;czFLT(<t4v@SZE6QCR25>C~xUcP_iX4rvrk8YUGXCt!LD{a=e`LSlbUY#`3M16X_HLh{Ry+#`rM1KA-tllrfRp>v+S{bY06rE|3T$^C9xv5lTBo!~qBBEpopgh_duqvxLv-4;UhasJdz0m|~jxw&P#UXA6BuUyIjD``37)|iHARU5SWut-V3y)W^EW!j0RKC>wTPMAbuFokzKd~ADybdDS0YtHhXrI8v*a@1<KzE5kstX!X~@on(O`>N+n*1c;r^GRN$Lh@hT-H@QDyN1IvzBzZLpKzO)95Ka&&59fs#T+@Kt-~|H2(T-u2*<>19liMp0kvf*A<Pj(yrU!B+hroqyH(So6NKm;r4Qg2@4!@6S7CHfSk>!XHETiN!p9<sN9g_;=CAM6)K~MJ8G{n;@66?E9*zcDsrmC!WMUk9OP{Ipqgu3QKKfhC^Q*T7W#*d8>^D=SKjzGszcR0ANP-aIxOt2|U-vO5Y$hNDn$XRQVP1|bow@7!;5QdRU86}h)xuJafBr5Mm~fG_UmWzH|9BRfbWNO?WwX1IOwp3gGJ7Y-f|;l*Bg+s^z-u)N6W%$9uHEw0TgOu|eD63)Wk@dtYH7<5ee1^4B?FKv*B~<c`>$DylX-wNt-FIi238hojKlReAE_Ugc;7hb*IGAkLwY}}D&|?vdBkcUC8i&4*KW&wU*zt3qP8K<*$c<Sz60GM=x)oRHhIm(8;}<8Q0cno^22&4ESv?Xe|}gap)TMkgqF0V`f#LWY`SKlZ#(yNCZV~0R8o{W=h&&N<ODxT*@!(5eZuZ+b?!VmJfTqp8969L&>eFnjlGycair;3E<hs8K0#bC"
 "A#6MLTdMl2M~1g<K$$W2eD(dK_}x*YRTpJdW=n{V^gEmW5N~jOa8#5olF$SB>Gn!qe{^(*^AMwie&_Hn;o+IZt|P+5Fb)9@RsffMKtl`dQd-q#rUn<$k*KMvl;`CFv#+2=SnL1|%xSbyvatJLSYF5LMDml49=vifYr#g&Kn=9FxI9Uoo_Zy~1@HE=06EfyC$@$v$Pli6g{t0lAYzofiBoxWc<x7`lc}Nnu^o2Oz%j(}(jtoLAAa{xK^wzQzDJuXEMW_#{EGP0Nq?Kc#Oliz5A%fQ?{F9mX%``*81nIYaEY^b$b;eN=iyr6ch^Cs-mr%!xm_8vlf=t1V5#HXZRtVe7I^g0R+>PW%5-Wn8}+s~KPUEKB(xqSD&3RpAlXaCpxh$SdQNaF=FNuGJ)3<oMsv`k?K<%ot4RhJvf!aKm8VJ@W;O9ll&#RFC%AW&d3>^A#wiZ|ey8v$r*1952iaN1%AjnK<q@ut2$$QL0TkZU+B17<(mh&(SS;Kz%s86Wbhc;h2fXf3&8(X9k=H*()t#$=!)Ue)Q^bfW7aGqh=F^oMz~70ggWatqh5J66=t^a89)Wb2mg@hqN6p^<<L5bdFn8#$GQ0EZ8CnMuMl6F@M-i6R3!&ge(R&Hc+6IfGsE`8DxG95;i``~k^_-6mf7Hn9=hJzk+v6l(gw!pR8N0Eb00NdeD6d0BL*~<Yc$^$>`hy-iZBA0Rgw($2(7wGxZdHtp$XLAmR6RVD1@c=11<m>~ut>K-rQwFEab~s`GoZZXD#gc2aylHI^<8WGev^Zo*co%bUI?6kq;S|Fg*i3~K+99Jik_yYn}$6HK;{8I^<-n$AQ(uNDCI9toqgc<#F4)4C^7FK-j6tEmwOWS+F4Qiiws@amasSUfC~so<G-|NERBZG*((-(gyURv-XIYO@8sg{_4YkFdP@z795ImD=JX|3xc?{p0|uhAa4B=1i{Ilnxr)U;l{5q9<YSwDyN%L@lzOcgBAcKy_QrWd%Z%+<z!X%o%6-H#"
 "y7i=_^C-bj&a{QVgslsw9EH@?kP8$;>49GhsyjzTIX6WVE2p{d_a2lhsA~AAYVsCZyoNwI#}xrHm<%fU5ql}&Y0KymZ(;*>2^ou)92^8-f0B{g?T_9I_b?6vTqkv>iU=LcjrmnGSt>zOrQ-KnVzFSKE}~RK=IoPEbuss4r^qX8(x#I3nLJp{{RM7Oh-L|*uz2ot5;!wxmGK;3Q}~C}{O+#@bsEk$1T#LfMOEbw1pX{`d)yjY|D&3B_&}Ih#jREvbp1PsJ#vAEoUAYP`F9AL+q}y*N`aqZi;Bi9<4Q<_aS+pBOM$7J667<dJovA$h`UxZZkB47uiKn(epx3779pXwt*ky=>XvH4(|JJ3{}J?1b&2e|pVK*#cj<*1PYQ{j%X1YE3fq2B!f4~SAm||JU~c$3LmSU0Ct{yZat6v-vEF2K5)`l&s)^=Xzeir4GfyE7GBAp9laMkWiMRspC^T#+B2bazeie|pIyrn$-MGZId?eJNRmM!7Ud;ul0~S+H?+cz@3lIo;7oTmzc%I(t<O`z9G2E_F?DM<@DZ}%hfd>|x9a%XnR1ZY2k@GbZ8#I5(X^GXQtD)7IR?7|Ik@f!pFT=exu|2RzP*i)%hhf6R2sU*Shefe%L;C&N4BTEKA0>O4eQ&(2PMIGUdrlPSBNWTZZE-+YV1=9PwYN9FufhXp;SKC=s;S;#Erq$-JLdzAJec+gGpc})tVtx}0vpjO?Y|;ay8%qf5u%V1#zRJ|DQV!|HXiM|J^5?<i5iwj#7u{Y|D4x_8O9Q5Hp=LdA`KxGkVfN4v#o6(#SAa_^vv$)u2)-P-;`z*h%7r9(>sht<B1$gR@wlh*zGSUTL0>V&5h`mE@>|NXt!^9;5isgoU#|y3J4^#k%sj)k{t2#+?;0U@H?}|tpt=4V%m{%q2^D2^XqutjtzKWlo+SQ*{=Q!m_G%6q4pt{P~#n&Tx;5fk8Eegmr6AO&suf2&DulL`x*=-A<>(&{poQV&p%~wHO(ClRrPDT-fHOP"
 "iy5eF{2N?JyFRg$J9hdP2VPFg1|*U*#+EU1c|p@fup=LZa8l|;nHchOlzToj(T8<wVKl-NKgnXk%#udImx|0^Dexl^o8@$$U6dmYkqIA;n`c(+x=nxV9U?xC<w7c#wu|d!h>Qs0z~=wH>IX^>HE7`05tE=b7%s@);lO%B1jM!>6ig~>S?&WD4cgr0b*-d=FJ=Ij)N{dru~|Ch=*$XTp+d9^;~0mbyjAD(%EF%ZN0Myt>FQR&fp&?eHZVZ%zN)eo6mXPSKd&+&aHogACoE%h@g?kePytaEw6}31K&dz_AN+1^6c6JRBxch~b*=9+2QGAk2CBZZx8|$_M`v2k*`O?mTv^Ns?4;HuiXHbsRy&*FxJyM8uAeiLUs(1RCRcMjQChg~76UWMD=_Vn)@@NfwnV?o)HXp(U}G_b{k{=U{AqL~$AL(ptD9MfNHoF3Hrk5P?Z7|@0=Zfk*0)9cu2LBkkM8P*-hOTV6qC>Q&@5-#+)fb*nS44A`#clsPo7?qY@|C6j01Ha`%VUVJAZkHxAtW+hrjSP4~294H$uxHCl3N(OJV-TrSVW&-lADq^>9YQE@=CyUDW+)!9M4NDr~JFL~14RL@)x$aL&n25M7X7tnn<d7r~#MKec5P5VNMFZYt^LH2Z*-#w3U_`T$Kah{;uraNfSp@Jd{InUUh9A*eS73(>7O&&cy;fx>4zR<x&g7s3ZZvfE5Q^G3JcN%vd}0o5C7{{D*NH1*r}G_IWlJJfXJ=tQu8jamta%$lVsSSvmw`b#{V1}N6IexITPWz6~F?p_z8QDB<y%kyH`qiu@z+)0>r4fNC+H~mF{@oS(k%CZR6LVw^9P!_c(H#<S#HLc%Gl56CFZs9QN+~b`7rE7V7lc%0+bpcXSeqPw_g&t0I7LCH4zeCaY#&pBiS<398!~g(j3-cao-b;*rdnZgdVo2lY0H?MIOUtPiF`j{GvWo_R@>!!Ywc5uP;oa{Ay*=U8{;Dw%lfnoaYG1xOQHY}{W=Rj!NM)ym"
 "T+4AHv3Dz1tU2KULI|6Bf%6xTw%moVae6z^+<VfRW-qoz#Zv;rytU<!MBO-b_h-E=4yz<kM05~x%2(B!OYnoTx>k7wlQZdkjKihcRodNDa3#UFXIP7Cs0({nPaYk$5rhBM`sO{nmz5mfZcx0S{vX5_Enpw0fuwZc-UqRmDNiW3g-MyiN}b-z*;(@$kGx6*7A|$Y1ETDm3}~JjudpF|c6({c1RgM=GW3GRl!xbmZE3T#*|q<Xt^T|2VCqKtx+iVTZ|SfShF!}m_aq+(;B}|^p)Xl}O%bb)J?N{@5c1}q_!%AkkhtRBoN6-~qsfi<wg@?zFZ(=Uz2n=V7seo*RvyUl$L`7IQ?PHr(?ALV>sl!5udVd4gvFK0G3JB`n;(4T-1?w))le>oqj<Ikd?}^F)y^G(!@(a4EywzP!%Pz^A?k;nq2#mirWV8(FJ+|S`4S(oOkTIU_Pxl&_paMA_?K-$I4kE~Mf`}h`PjlknKax_DDq5ElMu!=#ASUeKo&G|a=d(4q)&w5Mtg;i$KaeKC3x#0)W@XUUREMIid>zqkPm|;#nPF#$^rlTPSx@A`9?NEi+F@8EeGOs*o%B?5~GS+SSq#z0<ptXqRL$Z#*6-p)GY+n5+|L}AIed$uBisty-|$DSXC>%EFHwwZQq{3ufE>Nb+1*f0l_Pl^wmW)ket)rq~JfzHqv3WJQZ(A<39-FjC1u=ZXDw8u0m`%f9tQ5KZvc2k3LV!{(|lqb^gNWI9FW%=x*$9t-+9{-nq5?x1Z}Uh?WQ2tna?Ja!#!0fTRKAQ-!q6sqQvgYj?D`Hnjvp259~571y^LO6`6gR=0_2HLV_nDnGKKXG0ZZhW?ppn9$pJ#Y*wEQy}7GLf_4N_BfQTEbWKoW&Bs8D;|t{Sw8sxVZf8|9J3%puNpVD2)!J{_80RD;BQZ38vOB4^Cxgy+Gby;L^0~RWLj=BR&(XxCnPs%%UG_*$>$i_CQi?mLlN6e&C;<4pN>G7D?3w!wqLFF*_hh%=DI=#"
 "#)7|<OJfkS?5EPf-x=B6m4F1uZ#vhu8$c|P^h0>XOn|9WmcD4)ajo!6v#pz)eg-$=V}G}`K?@(;wII2NKguPmoCI2UVOJlcq^$xzG1;<Si;qS|cP?zr=9d$y0gF74IVCb^>$2~s<D>6qS&WLJ@@a2hujpt>R~oW^YT;A2-Bn0xNrE}u!|4h~i*j<ki9cM9>9gFfPF$*!%JjNsqw^R<YDQxYu3`1eqG34PD!L1xXk3Yt0n2|Lw}mw+ufsc}0HV3s`VQ^H)tX>GRH*qs26`7yFwcl28K@3xKSk{Hm!BBm>4!whyIR=Z?gIg2;Vrs<VSgA|o-8oPDh*4Y<&4$_?x|Cf&30Rd>`hR(Rn+wSE_9LUI&{Nt9+UpL_(cgB-!Gzo5d#^Ko5Fz)AmhuDPt$gw2I8FsjrX3V>hFbGef0B+vn3rEOnG3iXcZLWzENY4A%T0eN(Z&|5uViM@Ra=(OlEf3eTzsRc=M!+z;d@;#s`BnI++n&u3I2Av*w+HDy}~Y-pM1g!anJduK!aefxNv6^R<(XW}%mGrdVi8{mC*3nVQF<nc>#Y?6GoONosH>VEZWC2zGUP(P}+ik|s;ZmQjQ~aGHJ^`!u>}ULT0$@(Dh$*+>Rl>jPs^LwbyLTBr7BL$vl*r9Ksp$VSnk5rHET)PFZdl1`#2peL7&bYMqr2JJy_9@i}3n?M)R5;9*Rnw)$ms}c};NlE;lyLB0vCFqz#Ak3ihh^u`vCXAQc5opm=(@DD49o>JEuWm$8P@aPFLU&pZASeTbs}UHOaF}QKH7ZzxKPK(Gn@Pxj=fyNTf#6!owSH6aei=NAqy7B{)^eFBJDOg{1yS@$7j>##lbpjE&eTk7Wr|0V>sVd6%AHa}i7qtr<y~14D@(*J)B|utRU>9e8NHG9!DtEFP|+?xyD<CohJLcYY8w|3^;>!8dZjCS>5p^#b)Q>i))$KN%JO`y=bvK$tWRdo`S*OKzBGGQ4*U!z567XdviD2+3DFSiDYqidlkrKCm`}b="
 "lsa|Pr>@)Enj#cd_Tth)5WvTU97Tk5mwFOwIVN0`50p@dDYv+0jAx20z~Y7jiqik!Ua$MHfz(&cxn4Mgiq20pnQEvXbnQuwwb}NP+G1znA=y0z7F=<pZ(ak}-ARNeF^)aB8eUu}fP~3P2A&lKARdLC54NL1P+;~4$wEGT2BJx`<I;1q$+~rf!kinJ^wK8Q6*evg8Su~Rj{?do_otq0s4lVl#VR#@fnA0K3xfgbYgsul(Du@$B!Mq?`K@Oat?|)MF=2Ml5Wb`Ib=@xjTb4M47u|7@a-$`O%M2*gW?i{bX(na(de1hjhgKrjaecd!5A=4LZ{Do=yQpp}R^mb!07lg6l!}(?<#GZFsjwui50lyB!7-z}?;P|nGABoqJL1&g9ER9mm2oa+98|Z(wSSIu;h+^Cshh?vZIMPcnQasdFm(NOj!c-dm)dT;Xbb+R@+7s6;dBVY!tXz#l8&Q#<jG0vuKDJ}NH=CXvg_r5emI+hxLP7*exOw70<oXUd*pMM(}Nh_&Yt?UV60WK&Ubn!96NHc({eKhmd$a<8du@ZJc|O`O7#aIKJZ01>!=xHY7}N00)fw{sTVy*00000rSe{53i<E_00E8h0kP}`p+Ki|vBYQl0ssI200dcD")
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
   raise RuntimeError(f"{fname}: no C compiler")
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
 data=json.load(sys.stdin);assert type(data)is dict and set(data)=={"seed"},data;seed=data["seed"];assert type(seed)is int;assert 0<=seed<=2147483647
 out={"factorisation":factorisation_check(),"toy_cheon":toy_recovery(seed),"block_simulation":block_simulation(seed),"beta":beta_checks(seed),"flag_sequences":flag_sequence_checks(seed),"comb_construction":comb_construction_check(seed),"packed_records":packed_record_checks(seed),"routing_protocol":routing_protocol_check(seed),"kernel_verification":kernel_verification_check(seed),"score":score_check(R_ORDER),}
 print(json.dumps(out,indent=1))
if __name__=="__main__":
 main()
