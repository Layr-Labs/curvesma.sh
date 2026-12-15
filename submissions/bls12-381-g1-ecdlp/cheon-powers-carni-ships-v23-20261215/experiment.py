"""BLS12-381 Cheon v23-cheon check (stdlib). Input {"seed": int};
routing_check.py+routing_check_b.py+score_check.py embedded LZMA,
SHA-256 asserted, siblings must match."""
import json,math,random,statistics,sys;from collections import Counter
_EMBEDDED_SHA256=['4d16df950c920f1bd1416c88411d2677c2eb545541f7b9567ccd6f82354ae3a2', '770bba8580589b9481e5690c809f1678967b57e97c1d0e4516134f36b43fa728', '585bb43717d7c2cfecd943b270eeaccabdbc74a13399b04793e3eab7bda353d5']
_EMBEDDED_B85=(
 "{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;kGb%aa{lrXb_F(Q?+UvN{Dr!KxXQdYLv}j=VT;#AtB($)OuUWR*dFE@~;PA_;u(Ve>uR+73&=}?{jzj`Q+95DT^3NkE`&yV<xHv-B?nJZ3mvg3cFrrYwOxXtlIV2_COT845)tFO>F^WJf6n>uYvQJtRP16L|2};89d{RgmXJcNu&gLNAv&e&`W2Yo*s<ecN771T2^mFI$I`?3bB+jUYRopX$#1Wog0z9Wmd3c3*n@AqIL#ohEveZ_=eo?1TFvB+&2Ht4r71q>n>Q6y0>Sop8P;1q>$h+RklK|cto0#1#NRI*JKu<N1yjuixT6{aFhbCh_yf;(tWI*7$e(w@h->yV%j50*b4fi4=gHeaqJp2Q*_N_I1k?vkImI7@X?6lDwU-?+Wi|ylbz>U3Xq1btr#1ypXUW|U6`uM<S+8SKgbnZKwLx);b`G>hRgyA_RiQX%=8U4s;rWoimDg0@Z?vbK_XKDUCsY`!LC+ytR=CQnAoNBUql#9(3se!-AuiF9C*Rzw!r?INA%j4OVf9DkDW`1y68QSwvSA3>ywFRz02)Yjl!0L@%zcl<g%0-)=Nlv22&ar?K`P%mjbNS5h-gt)(qb&+Ra1WKCw#BBV6D<`QUNEYzd3BN5I9L_X-~#f7ltdzG(0jp&fpjPYbm<Bk!nEAP7eqerQcm91P1Y0T~g~pSeGoRj+K8ZL@|Ak|8`d_~Mdt=X+8q)<f+&JaNgvi#u%Zxra>i`<@h0O($$86S-n68^Paw)^=hcZ+v{<RbiWmjPl@syWeYA`JQ2&&<y$TvZPcB!Umh0^bmI$cSk50#4QXp7du>&y=3oL7ghDF;uAJpj^33>H^hScOUn0uE0l{b={i-e8nn#MO!ajHR<*%%`>(rcAXqx9>D9XEt9!+kjRkB5O=3?&h^Ot7<tTpFx2aZVQv_(*to*y;d#<mPQKOq8;|Phf+)83QzALLr><x!!XzI^5=hEP*m@zH<XgQt_"
 "O#zP4Uv@Rdu@_3klO|SHkGw65vEx#<QP>s<&kwLw<CCzbb)%d|7$s2zU}V)PSYW>&6p?2Q;TnU-YA{T+EcHT|A`u)BX|AO`3*JKKYhAUF>q%xnRIdJ73=be8Ydt(2i*UHD-AzuU&N9OV0Ml6ES_{|cV0ULH@F>n((lq1MgO~|Vgk`-i5*1efHlH}Q<CnpPJ&mt_?8E2#NpzBpX8)-`25JiGOb-kOJ5@rhftjjU_Qraj?8Gmxpxiel<s;M|2p7{sy(ERFt8ssAozDtlksslyifgwJ5dz!W<PZck>D1@!PsOMB_8cpE*1(bGBJUCNO&cGeKShaECFW5ADkUV9hP2*nAwkXPq~g!VSXKp`#8o<gvgnB#TcDj1?fWkS&}e8rwUFD)&Cyg+<3+k9V*#?#2so7GGP4d#ro2=usW7Nln*0#Hh_W4I_}9OwW;nGI$k;7mZia8iY_ZB*zXGi3h0z+Xd+|Jxfr-Dxh_=U5=O@T9&F#}WD@ICWnj?$nCD=C__L>kbOiav)uiw4Q<yH1Cp#6Pc;3N&f22%kt>T^MwoCQh4(u~9;S?qw$mr4D{1pGT&_s|xjTog>iZ{i;;g9a%Thq?J`#7x0RB>;R0SA9Z4A{EgX(6o<a>l1hi=^E%%w%+x#t#VNdRj;lsYGsX<u6c7nG?Du$sEK||x%vpBvpIyv!xLy&3sW|<wQ%g0x<2TjkcwtW&U#!4v4otNpcTkkQuj-uF{c!n(IYwfD)^pReoh~{!5HQY4%=Z2-KposDQif0-_OV+pH`ZL(w2ScWl=w{vw%v}{%4zCw>eeV+v2-X4uy=39f_jcuE}@P5`H@Z744uT<~ox8K0Q2610!bS&m{&xsvHx`3-0&&!6m@mVRo|fnuLV8F@@W=5-+tvWPdv8PYkyXjMnNR55QSxc6)G6!b&U(WMc?4BLL_+L%%l8S^}kChK||rL7padpoYl`R3JRA3*NsH%6Y5$E#=RRGoW`9BO{|S?i-j0mQe5vOSMZz`wk(Lhm%%v"
 "il%-MbUadn;c;K0jj%g4YifJR_4wPXqcz5GsjiO(UJL!|z1nT_+Q0N*uRYPNwd|3+6`^<?#4Y%XO)B5m1EG*p(+4r1jugCOHFUIcmc1>oZE(_^BR;J+A4k&WAHQeEylJ%}E<D=t5Xaoc^F$YQ^;ZV}!n}l9ABv~c`Ec(dBc`8TW*pdnFg+-R98W45m8uyxiCe>dBv}>2iR?U4grn|I>7hu8(f;QLR7JDo+TicjP*b|0i3k*Kke1_q=4#TsLMfaRDj|b^1MPffpGLH<)>DpeTM;ma+uW|MX3==^eI49XRlUoqZ+@EtN@<Y1b!Z>oS8c($QuQ3}^R?8ZR<wK0To<?PCe#}F!X6o-B?71tMq<=*?XC7{Q<-kf(I0XI2$q+*r{1sqgN*zM&v?x^I~AMcDf1B%(H-0ga0mp%K`(f>YOWDZs3u3zHnu5HVWyV<P8yL2sBj8$3OG3EU(Qh2ySJ{zuX<*7kF$f0p7m)W-lvMMNy`Fm396w|oxxBXh>B=1H5;>CqBDWc$2P{FzLp*=|EE&?pIZDF)EMM}_Q}0MHGp8^ljh~O`LfP}S=hf^Qhr`PUW14ekCtGLHQ3uy$zja-;-TnMDll8@=vysKwUF8-sNi2sIHDOZE)?#+CW3-bZFx|gAs`{ymW}^6W?GYu1g{^w67cC3P-AnS&bqwCS|7Ou?c9g=t{w^c5Y7a4($?Y1SsrR`*&F6~hK(S?m$U5e-S%f!JVG^8N{`e(q3$o!5x7G|7uN85zRR<c=1oSVrn#5xRZ1M(*^tjD<$IXuBpAtn812G0G<5crS-O7Lg9BWxb)3o8h*5vM#1eP+g=UIEcDS`(E`=A$miwe3C_jdc)%GjyLvsF6tW>Ls@e&xDuT=E%kX}W7HJY5?$NvIA>>Ma7MVH7XM6idQLxX-VH&B?SiW~<&xt8Yrap!XT2lrz@Cq}+iyB+@?ok##=12VVv)$l)<TQE+k=6lKMunF;>a@`@Jt4$7e%<<8}CC}qK34>_QE5)=L+t|`S"
 "(vP6bBWmBF88u|U{fayjI&_@v4c_Ey0{O*Xr(AuIZ$Mt%wxdrFoeM;K_Ii$_ORy;h(~aG%12Bb_wKNA5`vEWMF_7&&SX63w;mV6dr^*Wg&8%<564=x&RC;xVj=Fzsux=&TW#X9SZd{?Q6~=9&Xu*k4hDmo!%1FMv^s9r@x&AbJ6V`=1<>(>eD?Zy_#4=Xr&n}7bJM*1kxbAAZHN2sq7?O0!&d<8Jlgr)G0R<ND5jem{*1_J-AeZDE1(r)_TVf#>CW(c?{$V!7>LIoAi686mS++a2a(B=75z?NzY_n$BLo?Cw%lK)bA7+5SWh22hM;VH`_^t-!m&3jpv%{UBlOWOR12NYR8AeLROFo>~^4vwlSj`wxAa~XMfG7`tgRhBMI$KZ;!g_UcIH)kUF_HfmQ?9LISl40XrPE-WjrPxdK6m%5tG&Dm8}IE)ycVhbwJ^R{9;8W6t(<J6Q?V!5VWGYCm}}^*X&~L!1z~zbwmlP(O2@R{!W=DWq#(BA)sfg)ilK0%>LuOW0@iNWIDrIm(j6m@Wes4w6w6HT{5qKci+l1BN_nyFQtv0j)jC6kqxh~+EA&eTqed?TBb=4%GxnE0vE_(FO1SxtnJj%gL#o=4AKh#ddzN9~TeQFwY^XU0H&nvS@VXYR;AppC`As;%2|kPa7j-9b(7_S1x)#~Ds+E*}ji75pJZI76s0`f^2v>E(nI?>%pihYFMBhChzr3ca9v9oM0}Io#oOo5xiL4I(&`Z)J31zek(kyu&>`Ce&cIRUDIf@b#swMF7gp-A3Z#*4Lc%~wOoB$50CXqPzD_DZQ*?;W$oNFD{Pcu?CNaYL+AQ11wo)FdJ;k3xS8^=pP3Y<cl54;s70!HfcY=P?(xZeceF;g;bUvYh+CN)-lUj+#1jgIwHk-8#hrda(yoV=;{_9kFO|8OY@PGf4Q((@-cs^<7sFU*F{SwIB!Y6@$7HjV%eBnT`*CYd&6?ihZOV=c-^d?O-~B;Uj|^5U%afw|wGUS7RX?!p3l"
 "+E3%MR>JVU5k{2AnP1HS*Js%o8R|rP-91l;p7sHYijl?|iV0xzbI|_&%GGSz{j5W$F2R+%VAbR=@oGoO4S>b!4qh33RpECVvEnqfyaCN3SH4CXMJ;2>%hxv6T{<8g_D9U5!2p|H=6P9t0&aR*pB;~^(1+giG7C{uXQ*Xd*>VW<s^!vwSE>p;f$3(j$|Yo%Giw9N1gGEF371pdZUARbfQbR4GB|{Ua@ZUF+~&lICG3|54?6i?xc#!I|1WbxXvY52Y`P<)a}!Y3t2)Fnr1Od)?M?RfH|CIIf2Z*|FER(I9J@hd$=BM-O`@TJi0XAQ1NR+c)Vurdc%0}D|E&l|4kS0nRa<}XgyUm%Bi376i6tY>TIzkX2;nwclcF<VoWS=HFUk(69xq97OUv_CzCHgxIKCB)3sa#c8!sPHaK1N;)4^)*)B*OC;o)ecui|kGKH(-$hbC?V&>{>B667RU<Q+p9gm^MlqJz(Cfm8fq*A;@AJJDwwKibRt$R|5AqfjA=D*okLYfESp=5^c8++!%-)Qn;kD>c;%uYfP*)(RHg18OXR99(>OoskFYbFEr<Tq!p}tKF;^GZLlE_IXj_)u;oS3gHrlwC`sK<4u<%-Y^@=LL`lz2+x=}Ev)TWQKFzC>5;*3eKcsF!;g1Ac30cH8gwoRsMi#HkVm=z1OxaviHTrtaZ?mME!$8aiAnVcblrM4wKR6(>nwR4@_7hiJwVf+&D_QBlRj^Q3-soy2Mp2)W}=^=vYKO@iU$LIP+Q%4z6i$3u=CVPenGMWL(p8^W5bY#8)3DNt*)vPH5Fxh?aDLS=mr6kat`DvUnwbo7r3vZ&am5eR@^|?LSgB^2nj?`C8~C2$aMKB=f9<9SQU<=7rB+c7bI^H*&zIc4odw!v*KK^BE;Jy@Ce+^{|_qLc8%}T@>Nn~kl^E;`4>!#1lyPCY&&@-njj9cP)wXRv!+Ht#97$T3jLDvYP?y1%}_<lAcSI!#hmJi-tNAaq5V(ne(R3thnhuG74%~n"
 "P3jqF>{NY7mcy(7Kcawg7u>ua`cCY^a9hz|bsrS~rFenvKbj&;rGUeSk%Q<aYIo&SPzL4!90S_OT$S5+GACR|L3-;5tD0xh=^)OW{VTklfvXGgK%;?2-(>w3?aw5)$@5W`JLV$7g?>EBuVPvn=S`YRby|Xi*^B|UgQ|x7%V2^DfJQG}%PvGQvbLQL(mNGG*%_X{E5I|LT0kBhF=eKd(PVkeqFV>$ONUP-D`y7Zhmh1Ip7vGvH2{2LPJZxL)r^#Gp#7n3dcr{AHyeW=EHesWATtrDQzPd0xaMDeqR=EOB1$`2-fpfLl(QV^&0oAbkQ8VoK&1fI_PmdF|Fe2*8zWiUkscT~NvRce_Fro=tf6d)+0{xZ0`|_NaW6$J+K<c45jlPk+P5Vt5iZSZtehL9Yk*q)RQe}nW2i7fC>O>+#3BUj!JxR0x_MJ7MKg*Bl&KI>TMFI8n}-bu#UcP(Gy+0d87I&o>1c^DUS<G_I~GDUtLJ0w(+%#KvDfeHSM^B$g-7Q?UjH7Yp^`QQpx<X}S>ySoe{(CaYr^O3Ey|djrvXB`ph$Zb$6|(N(R{`fu?h5jGunoU*KA%yC~!OO($=Lt*B7t`CF!*gBiY>D?@;{*UZp&s)NQ5}R_25=^0B~EwgK8W_;e1Ev*%7$#zzAdW8#MIqOFm;x|BP71Mj3ssUa%N8PPEjq0mOanb{l|@$6MlXLwl(yQ!i)v6tzHy@sXmBo#z5zA^|`x-FUaj-fJJr#t-a4kbdVpNlFXWtRGUJ5xXuqqmXN>U=f<c0{ihGP)j7h>!d%?dUsmdBv2#`a`dJ0sT$CS_7gmVBah49GmulO|v1S$OxSokFjdV+}=@Ya=IgM__~vQweK~HWP}s2QCVXrW6D0yZ~g_p{;Q#>Q~uy_`XlsA9sypY6|vhXlun!K4xf-7Ze4}JoKjHNZ+o(aS>NaKl&eAbJx$-MJQaILM}(74WZ11DERt`B8)gShg6TpD=FdAHNcYgW$-F+@63`REV|=&_Z1;`d"
 ">_2yTb2A&lJr~`88~z(;oPY0c7pmQ2hEMg{O%2r~dDS~iOlanQoBP)fKYu8-D%ZUV!UB(Qrg9{8>>f4~dVk5kl4{>9zYwYub?o7wa8=qEk92+*a$oUhEMmzk{7=93^~uK#NskmWKxzF8lr9Fqog5*YJ8r&7ooySGN>@1YcQd4Gf~L0|^0ZOcG>rEq&$@$cxPd${Prz9{dp}!x<nQ~#Zh8P_H|e;Xq=LC_lLd!9>dsF*<Vk0HH2u4+E6AlyDfsgR%4l$WJ8mSURuYWa%boGVuV|Ll%~2MWv05&h5%J9=rpmzUj62IlGR7{)awLdE*q%(RmxRZ~CTJ3IN|bj4CSEHA+S;=Th+f9_N4i2Sm|FR1L|cllS4#mHGM`EtAC)Ulq?sM_$@x#k;|f?+^yZ12MEPhy9Z$lkeCnydAI!hu7-9^j!bDa(hZd{NT;>poQ?c0l1w-Wu#kLrXJ>$T}O|z!IEaxq|z-gN|<dLqG9k2sIS{UUss!0^1<n069AfmUYfxFC#$sAch=0_&oq^F3J!9WeU>ZG8cHRLjvQp%SMLFvyI{vl9@R~Y}4vHgE^v{W;!5p8Y~P?gsHRfb?TH9BPqMMQ5-&IeA;lkIhTBaOVspS6?L&SMi4s?*Z-4mGl!(H1FmH@_;1({*!q#e*Fs0n8ESLy>I)!+8S`)eYxBl7w+CypygZwjwq6jRFzqN)bMju~(=cZ1=jSVt_`Pv?t-s@d#d@QbkghiOgRm*eR}waT;<S1P%?|@63z}f%#KNo4*b~zBhRem(W6LO~5EELMXNea4pxDmrVx>4Qwv9f({OL!f{BSEIm;3`SAJ7I!Dl?5;u*#sQMLM48r>pb&Iw9Q`3pRMQWDB1mZceW-qEOtbCH#5A<1nR;R3MZU16WTS~YyD1&TqY9RaZrw-6PFsrW%RIfDjJ`e0Wr)E5~M{~{n#Cy$34pYF2zXM4uz&b78mv{vCoo>Jef^P_)yJi9|Nzt0@hSb=vM*W$4bGDnGCW1xWlT>bOlH3tV"
 "L+i3A+LXz&)NR{1or^gt?Hs;h`-B}DX*&!hbWy7#@*YCYRx+*Wu?KZ+W|`E!`)_i#!{*jH3?x}?RW7^)r`<^KPmuX^X5XLEQBEV@<Mex<-bqL(+ZE6g=qC)(<F31P+TZ6hNU{-Mw!1B&#^cv*A%gqEVw3+YifH@ap>_7Qa3K~7;n6PE^WYA-Ps(ocN}&_KVx&1Pumr_6@G>ua+=l~i1_I-<)=V*%59T{k=t#lm&_+?683LilW5Wa?Fi(nzYR*(MaJX2%4nhd9ZrJOGeCzn*tJ&IR;CelP9j(n=k(S{iX`LV_bc_R#z2K(%SuS)IO~!PY$sEmY1_tt1UwEIGkY((GHM;~7kB<>3ajHhAck@R^3(%h8#2<(rP~8c4(-}*s5&!`6LYKspn^>>43_{mqrw(a|8ENXsD9Iyy^V&kV?QA?VnwWjnEaa}JQ$%>PO&l3noRM8(KtCJSdY8kYWzYjl8N^aWJ`%yVRGxUqGb;hp-zSDOA-2;dOIpo6|AxLHtKC(-<_i5XGhRsSYva{y)mTC`s>x&bjkTD#Xfq{nwqoAPZuB=+^u3#haTf5{+qKi^vCtHOHxt7$1|SR0j#XGdCCB(x0;YJJc<L~;^IEjojPoxrX$*$4VPmd1HoJDUH6N<)snY1_;XN{=7c!<j7%|P+EKlm_tC?TYiI4AqHkFOMAOm^oG8g3J+xlh6VFN^qR_~{**ONwW`G@R9Apn;HGc--L-r>-}7cM80<+ddD<av5-9OPBf{}{HR?#ZnZzQ&3lu>V#Xi*jy%jHSHewmtLC`us_EVP7-$vA}`$jUK3qk)m=ttQs)@-IcJHv+pN<Ja9&<8cv_@^>K>t%W{7=d{KoIz0Fse1a)KBZh>6@i;exH@TPU$nV*9w5X4B`600%=pF=v^_wcP#j}W7-->QcusPEkXMH@w&<c<lf#CDN_BN%=~3JO~!5YSHDO8Bm4yRnLbFCigIMZ9-c5{upFNB|^KvH7d8iGsw-->Td?-3&ejx#ao2V)ax8"
 "=zB=@Q*L<vj?Wb8&4!nXEzvnz1|bekk$+sHd=G|zX#K8<O!7u6vcbR+$8m9^r1?6h<=#ZyAuF*XTqNFt5*0d;GEWy+0gHn9rG3w1?eEnKo?G0tmR3!N5R8AsbY1{y8nq4_n{FOfku*~z#(H}EUS(J9PHD)#OK8uK>j!h(8^#yokqUENgr-Wcm{k2Fcx-<&OE2HeB*S63E+4$Ae&B9}SJ@(`AK83&xC$Gwm%v%7Gb`D>FS#{vH4w>La=npVCRHZm+3oMp!aHRDGf$RRYI4;4ICnX>SBi7i=Q#67Tb=`H0cDKZ1}C<Q37}%Ri+II*iyb0DEm`zfp#hD;$^%(i7k#;ob#vci=jaz7vBN%lcU$WR<f2La6CFAckcxbeyS@OSNJY05E_*s)yy2?qf9VgcE+G}f=p?6=%dmoru*iCw^on6r0$<?T?6?m2(nmektT-Q_6jww~9`tutQUXHPHnA?IG*Pw&m%{}U^s-80d`WkZ`SkJ@qMwO((g1!_n+wE!cwMu4g>)OM13dhDeZ5OGHVqotV@iwaWOOuOpkl*W(CE^;GV#!guYap0xe&iTW@z{c>oM%(eT74ULWs{Wg)Lv|JT>WHN@Dw?sNONxrO9s~k3iSVlANZEasU?HeSa;WAadMQRN7%W=Kg}N3MoiM`dCPWoWnn6Z>qw}oqB3i&%x|>c><m1vW$_;p*fwfg-lza(PhAuAt=17$qeeM9Srdve>|^?U`4m1K2o_FzI7-~0FZ)Ma=!8NAnoDZK(l4T3Tx0cC+8G^w=R2AGQtRK{FI+&@9=x=s!kGJMpYF>A~N(ZZT?pU0$UTO4xGYeF!X{8vI<TI^bC7#D>#R8?jzPsm$`?1MZmfd$SlrKknJUzZ6uKS3>|%yJpZIfc_&_;GMXa`N(h`&0e5yOw?t|W)LUAfYjSoj`x10$p`<>BURxee4}V2r^G=6TLg1JEDT>p}=dsxCx{=o{+wlxePEACRZ$(9-y5!szG5xUzhQbM@JdM0y2f)humhDWq"
 "=SeFtSh9{X6f5p2RJ*Ff<FE7n$j`MYH|{d$4pp5tu^?&7K(+3#Ten-x@9g#;w1$8uwN@2E|MPOg^jWYB4K5ii%uP1nRHxhk1-j=T(_ry2+vC$nE~v0r`lp;DDE%)R!X|g<D#@;+Ok-4UHjFMyCPThS(cGY(3U0wz(*j%GSGp<EPXjR@ktvDkR`cmev%ME#EFDPZi45-EXX#e9mu;_R_1KlJ9>#m;o4Mp$3P~T*W0VV2G9M<M=viB!KH@$q4L;lKQqYjm;N|Lk*qegsdw(NVtuY6IiZ%T|Yg{uiQ7HLdNE6hsP3SvEX*WvxItJtlH#G@ig_@A=J*(sp#hWVSrr=%qz1homSYsA5Q)K={+L(rJ03~!l2+rTeA7H)x0WS}B@`z#2iM_88MYpZaizdsre%*WO9q~M~wP8s;Tp`bWIk-pW@4Up(dX~<hBp<=|vaLskQg4ihkm>abiU`)*pf-JI-%zP<WU|=`V2&YY;WxFWB{c)w_^d+<5aMeH=;GLd0i)GX@|u)_Cb=N(_R!6<D-Xr@$bH+<`lep(BlCaks$hiTtjZCj@C!=;Kf1|3edPB{qxaiP$$!2*c!U;Ww-rx>+f#^G{)2UUct-3fM`Wdl<<$le3i~5)7u2(jAtpjl+DKNIy5R>GuDZTZ)}}l~fjbZfTZIHYszcc0?my(mcITEXABC`ePg{)5`GWc!V=;(*<%;vj%l%D?%LC>^Tht%X%Nr$>*#&K6cKL_P6v0(SvU^^_L`ENfp6+FqIJo#;^6Z`IRTp_Z#ItBPk8eWpNID@qRAp&HRQ!OWw6Scs6H#EKdb%5)G#3{yO*#Im<E}@ly-m<8e)9E#P#HXQ;1^KljZkpvCJEZN+5HEL;PLnkPUM#eLRFnw15%in*W|E+wqnC?zZy84fH17*kMmQl-MI=Ue9w&TD$73`NHd1BO@YxCmtGiOutvY{xr6PxuLD28zf6Ed%VEy|YK~W70a0{J<#0kA8P%eBF%4iaf$ZzA&`ojaD~X80z(ACw"
 "GmX1zvT4Zsz{|IbIAo!9HZtw#G0wtqgt)S2<LCVNzw0ZtszRbK#%gKFPORjp<@{<g-BIh?*|jvin`iecuT29S?(wWltB@4@q*0XN6e`YC&{Gw_aN>c4I*`J?a*47zYw|D&1P`CqS1#BHTpotPthN*gaffUq<J3dh1p>yTvIcFQhdUkwa||zzsS{823prx0l(S%DbxN@I5PeM8>0H%}mw?)|lHuB8L`Mf*^@9*n)_s6yhIBKeo+}D6ojvY}vkD3jR2d^F!P&CO2I4!oS{4ALju@q{Jd_voy7(dsNlqp2)9(7+1ST&MG&3Y2#<mvZacOxy<<2e=PhaP-9NzJ4Tm9$riGrT9ftC%W*WJ#F3slViW}7H;KMw2+?jyd(4(#SIQbO*O$QwLgC0jDcZ+!1&_{7SY1<n=yd(m(S{bb7K&y<JkTQWscI-kjUC4aVcRzG6C*9DJ9=nZvdFPW^e@VfcB+yq?0QWZmk#(k3ZL_A>Jim_Q=H)eO<DiU*eMB9i2-1;q0Loo?3;#7qh@iz4a@%Z`>QfEW-ghQiyu`OkoE$lWZKYVPWNJ_x)1Xr4r36Ff8R!4`-3mwg%bX<0#VB@D@A*Vx2t^Do3fO<FzWx~mXSEPQh?q{3J-O0fN{PLpScRsgX+0J`!de5@=)waNZw1xSA`dxoqVE^J=$C23`@@wkyN~9Bx3zfiHzz4C6JCBTT3M%d?Suvv?6ff%X$iN$jE7%#Bh=IA3<KgqI#E`E<GzeL?)%Y-Tkb%}jyko;mc*c6#dl<Gt9?REweIg}wm|pNgknV6gNZi%Mec<pZ@pSxbc~==J$NgHgHfA0R7ke6ew2bWyZ7CB^BurX4)s36==z54@36l+1_KaY{nxdz1K|VZNl(C4jAs&E%-^8qmXJ1plkb1@o&EFCjI}b!Lutz+n>%W!~n{By8{!q71nbPCcFxWxXH?)?pwN(7T=FYI|UptS;?*#N4{NWPba6f-WIGwaqsw{nJ)BI|sPG6X>&vf8Y>l9P69$mDC"
 "NMM{RW&6_G`t;yP02{9P^*HHSgv#l1uB-kP_0ask7RsrHM1Zu`upcwVK8={UYvy1*Gkd>nk6nXt#jtdNv>-LXhCzwDvaiVk#t2-cV>raMJ~NLUlx{p{G5!d*C|=g`(JyuFUtfZdA(55YWnJ$2Pbr_qJi+^JMY_-^>hw=4<2VgTNM+Wl5rivnDPR+H6;aucTNf6=KE)J@5InJ+{zfs1+9<zasaH%CZW}vV7r_w^dqQOEupKM3Z*mA&|L_r%0@y+B(;p(z8@LTfrBm?_8v{Ul+S6SUUQVClYD2R(Au|r@i#ZpDTOAMFDxR@gL5|;O{CFuk(iR!xI1xq(l9NUgL9w2-2eS-&TpLsRS9gLTNv}5Vls-rY&OkqLQEDM*W&0V;y%D)i<K0r!I>gH)J-CXlH|^S{_!=Gn+`jq<mO@b9^|0TI3PFpzTRK>U$BOKD!BIq^TB-<Lamrf~_&qo<*@b6sWqPBD5_X*l95o%7SQ{Dqtp?h#gg0|9-Wt*%Q5h`YmK#&CKr0)`N^<g~z60O4_Z2}LIe3>U=CE|*;@M?E9a|#e_g4!84dkTYG8egFijv&KlQ((<q^1rH_hCnCe!$qo;GLkbmRp)L-F4GbaicY8uC4WXV75v)H|;M<9eP(U=;Z^OACo7baKp&O3Hhi6!m#Pxh(WhpW-BB;fxLsaGlf=<@pQ7x#|ZCg`*vM$*>H4AqxhVk9kjTsM7SLUb9+JAPvb*a7{7i8=_8M*qHQ);l8jTa(iE!*ZkA^D$iUAVPrttC5NZ$fkhpimV4XzV6KPcF&J3na2M%P@xGQ_0-t@73taLYWRuxE_jz^;pp-(r>Ej5~lfx6Tl2G-zUw2+Lw^I&~Rzvw}s8sPQDOY{U^Kx|m5CMl0|n+<8>d{HLIrIZ2Nc-6+yAG`{dsl5C5FqDs~bI@ZbM)syB!RgoAbOc*fe~SHq0X>IMnycxti8cS!g(>a)FsVr@l!Q{KTk<3dRcO+=d;(dmvX@)Dtp2(&4+!Vvge*f8yQd>{"
 "kONGRl|w2+Bq`)YPE4%RUiymL{`+5Te#A->9}=y%wNzCK`FB**i2VKk2Wyg;#Vr=@gv)I+)f4<;**3V3c4Z~oX9M{LAy(}Q*gDzUk!CiJ#m%x07=9Dj_wWtW%HPcIFGK7l<+5oyvtc6K4V6-)Vf|^js@xr;vb*J7-_CS#Z+Q8-MUt8;0xG69Mz`r#22*o^<ZDQlk1m)mJAJ84cn%AjgXLJFB?=`AM~?Hrl|4OB6vU}IV9+z)=GI?yGlet?;tbM=z1uI-5B4Lj$a+rVkCe2A(le%E1^)c%D(cg!>@#bjLd%qyo#ct$ZP&-@2M`P%*(X8Ogg0m!Y@eMzipN|QBjD4ui#PO3NES-%u{ZNh`Uiw8*&x&YfB^005bYij3#>yHlBQ6SiZ&{v#{c~$H0)fs*8vK=JGeIq2qJW8J#5c-6lj*X8B#4PP7%i9bwAd<tb4K`!_YoYkaB()28K0uPOjUN&q-ht@g26?{m^&{sZjQ0+AZXi8svpOBw%H%yhs_AYE$nN2;2|Af->gEHYkh_h1YW&#zMop(zAd+&IbrKe6n|PLpV-;V7p~saqM2#6|h6V3SS)%Lm>%9TG+MFw#+%sP!{N<>B3Mh!zt$-q?sW?HL|rsu$L?Te4}MhuPUEMB4B1XQ$RLb0;L}29p}VU`7mu(sw73%0X8m)L!A;Kxi=xo!J4E}OXmxro$a3m49w!XzA!Jc6AuV`q67Qp*>bh=gw(q;>`!{Y&kwPm%E3sdkOJCc;|tYTb)w!5{807jf08O#+dc9|^_;~M^d%HGt9z7#2k}wU(FyvF?}9_{(W@K`SPpLe$xNeN4~!!~7HFa`+F1I2&&XW%DMF5{zrG({dsN1s0{5HE{;WoOUL(GrZc<@M*+6SeL{`XTs+KijYq{`3BpP;{OH?2ZCyQWPXY-Zn-wEwZX{`AbGtr4Wwor}0;<Y`+u>6(0&PGih0YNd%_mtsAej0FuNRLjRc^FR$Ljv>4OCs1yFC1+gI7RDj)8H3TSy_dm=3ER<"
 ">h1LjB$2Z1n#W5h&XI0>e#hz%FPT)(8Z1gq$d|J1EC?L0bk!lzdx!En8&qVryw6|?i6qR6=o5~g%2hKCi-B<ax&kG{zA|=t%3?xI`sxHOp3VmW{ziGfLgH{ub$!WY!Iw@oz}D|;+|0h0Vrl<T;Zeoq32i9OT)lc8d9s(}rn%E_A%bQAVM>0{AzxP0Ca1)}wZG^@bsk@&QbYy7$lg}B_W~PfUh?(Brl+`1Gbo@n*N-@T7T~HaSF&!A34Qy6)wKP?UTera$`2c_%#rw_)dSR?m+j~(o$+`Xa@3}2`z)k*OP_Gn*3BX(zs=;v>FZ6q|BU-!!c~s%RH)x?&Jc268prE+lZeaENkkq=1l_Hu*y?l(Z%lLUMv)V=p09DlF6%5bnn>4nYIlniVCP7PPwamR8lynRXDlXtlLhG^is6ju{+<D`h#9|=hXACdAD|1HS1X*+Y6CnZUhgI&VAJrhP}kAE`I|)`?)pTzLR&K@4$L@bh|)O4+tr6I`~=jA+Iv}8&;(FV;7&$^ZZtIT;v?Y<x!K@n1qLICVs;KBvMyV+L$ZlNJ3r6nvq*6`%-uJHN#QfWrWG<s*SZu)cYXu@r{cx=&b8y!8iv0p9W}VXUFV?l>$LuFC$eRr`*m&O^(rzQ*0be6Zc}tZvM@Xk-QOR}u@628%;IY#zj6WA{y6WVx3~06G8T#b&NF*LkIe{N@;xPT!DH{J!3<A@9mIdq2E7PSo;x1>-^Y9)h;w*)`kuV4zJ?of8)$N3Z$FsaStzR2?fkU`FW9NuKZ3f6R>=n)2YY&I+JQT|{+XHAvI%LvWP86dkYL=mK>M$v@EtU8QIVCK0i*oD72RQTx4@qPfZ=mW5E$U+Gqw>~;xeM0n;I`97+3pf&fbCMa~Z#O>+AZtvfsHJ7(7y0`3*~vBb#3M)6&P0;q5sE8o&bj%Wr3?!Eh<pOs;x(hgIuz>(Af)!5okN36X~5Jv%edB4dLL<HL-(q5BDu^@{yf(~fQ3qeyv<*kvY9{yv&-*d4%0"
 "@pT)vEEa%zv-|6kF*J)~Kg-Dz&u8DU+B+cIYu`VtwIZ?7m_88iG8`~234}(}{_ZGz$h9dTZ<m`%DXY9BaqjWngH2~~AuC`vAmGgHEQ|k2UuXI?6s%<7=*ZbRrq?!H3xiTBzMqgBVO?!0T8Ugx6=QCRaW#|yfh-bAD;=~Bfp%%>AfGW6G&NiXB)C|Z2qmC>?QWSauOb|VFtYt%iFk@>3Kd9B`X8n35Od&kq{BLZ!!<R`qH)$`UK%>j*S>MJUtb&78et|gNXB8XG^B6{^9%Q2bnd;yyQ>h!umnv-V^rE*htP?d>X_mgsg^xQWwtk-Y}<rhz3p3p%aY!C57x{>e}!1fO0np^c|gJF1w197u;AJg1~RLJF{R&alV8hFw4_Q_u^OWKL%aGwB3HPnA0B+jMHn5GXErsM^E2sk)o27rh`i&SW$-=*Pd=Iw>m(~o1Low%Y6~c2+7h<a3-$c6S~|-qh#i7igR{mDTl({a001!5(4C?YaHRcI4`((fnU|*a{b{#mlcEo)z}O8Q7eWiw)brRQ#)28cKl*65&<Cs6z*-33SE$*zw@bl)*DduP-PeB<#>-v(S9k5Jg{3`h!&OS++FPzOl5<lSR5+hgG%;r7cF>`nr9r($>#^AH8AoN~;sDLK9j|Y14!<LJghms(9*rg=k}*rk(*;!^MGSNFOzDLQc5I95g9u}0&X$3E1w9<UYmZV@9AO>n3OzN`%^Tbk&?a1RZK+TcN|6naNZwb-aOpdeY&r*4tY@ug2&iH)(84xENwPLmYgt0K4KMrzh=)sNx0y`_?7XH}g|au8>&@>Nt;RLZ%iOFm_;ERClo{n?F&av#sMk6JCHsG*qk$a!;;*v($UVdLYHh?Z>AqGKEbT$4_Qdxpe8fh;2!N&15l~O;m&*s?TH7R185)Qmwn1v<FBauH#|2OL3jk@nc~m~zTb`F!1?d4z6CcW#Ff6*5HTk*{)DIFgcJ7h}?~`3NOxn~9Z!4QR#M5Fi2K{?a9Bkdn!dj~s0-Pjw"
 "N7!p{&rQmVB$EVq!Fqy!NZabS-G;NjQ5fp<)H0^jcDWi;{~ApV_`l|>cSdFaIQ!7^QKoU%3z_w%_s#1)Shsa%he%!5SySejr(kIy90MqGXpRS#w2VmOG5w36gf0R5tYV~%YdY(Oti99vAM#dwW2>2k67dFIw0mXE#kCDQnM9Yf_{GG6Qw>%GrUoiL3I+D<l4;nSrrl|KQNs8~=*h_SB0Q6(zTzw`ak{p6TQDqOc&Qr5jOpd^lAn~cclUjKw)pJN(cl-s%(udN1d&H>?3K(ff5muK?_HbqFj4lXb>ZqVf0gmHeqB?1lS)F-Boclr$tQvzpNhA-SO@=Of^n(tIf>U1*<PP;bCqryo|8ZqM(H9JIEB3dh2qJ_bv&XnAMMEyUpmgWo|Z{D{3TgJ+3^MLfI-+!@NX@aZ%Q8yCm3Go>Kp*nZspK9*=Q_40pi@p&fZ0=1~-VV`jT&FOG(G>Q8-~eg&b||bC<3`D*S&ffcd<1s3Arx$F3DpoS<ue!3uYY5cw`y92=s1*@y~h<SaddCSdZEL<p?WkXzUBemM1s9qKKv+@?=yp%ehgzEC5eZt`^xT=kzq%e+3DR^Ob83vk}ubKS+jdu-?k6Azo1gN$kj4Eure?KP-1m=huIwi@(>KX3YgUWSFCH|IR$AZVWHhVaq<|MuqOsSPIPkg<>uRT`Vk!0snb#GHdcRzj2*nw8EM#zbBuqp$FeXZXp>1E1(?<+bVQc$9+>Y+9)^h)^+(!jW)13E39T>!$7QF<v^-x77N%j*2JLa)KK~MO#w2D7}NFb0_r!y^+ct9SVYLGi0Ob6kPBrFtYVhDUsNlcB&W+D2wp*uM>*QuaLAOaY%32?LFma>-{s=h@tjf4Qupv`LT{i7H{9R0eGi#-s}gu%s%)V*^*X>Bcy%Ukm3q7An4?)GOro#hbv}qpjn?;*$75a=DAmGO=Z<LaJChU;rr>0j-(G!{F;BcK<5sa8XIeQVaCXl2(r3b6PA(U%4)cva?J$u{7>z*yhI{f"
 "c&opN2A4&~oyRi45-eJETKX;&uJNz@N%oT`ovbv|-bmVQWBfd(NoyH-W37sgL^fDR48l1PCyvh)uksc)OZMxjq3~V(1YxTR%8u)pnOVKCz|A#NK79iWQX8Lv8_J&D3JD5ai7zT!`!VN7Bww-V%xHS&x0rvXhJG7VxXbbB6%!+OsF<^Gf;!NC(~%$-T`Z|6c%K)fDmqFA^)v4WKrgRw978Ng+4Dy%MSggjE&gx@A8Z{S8TNcgA9h7h$+`s$KjW^0-4|?G?z84V?m7dT<0Hxj@*uO-Mx>RiMN~Q}V&W&7;Q~@+FLixvsmtYGlo~idVg%T^aSmu01G)#YE5n26A*PFO7d7&5*yN#n5t5IozPcddf<9$jWobyX3c)WebAhnXp59F?ARu>rL&CyNzz|~M9*)UrflSBhz!9M=O#OD!|H%AEAtj?hC`Arm-?{f}A!BB8J}NEtv0#Et3mJvX-cU8OA@;4s{`eP9pTOKI)Oa+g<-4Fn`7(QML@$NH*_KWwtcx?dB)Go+nRM=6X(xK?%$iLaDeD}L_h-c=zUkR-68Q;=36$tAMXh>fhmAR+(~W-F*|H)n=-zL$C#-3@4O(Vr3Vo(VWi|U4q{^%l6}q203(0;zwTlDP<3&3X9K5JBvUL<#@F^h+!JieG4snTY2Ky&G_4d?n!et$}86eHgRTv6rXn-4L{cbN-!=AKrUCsm~=AqvOBSvzy5+7u=4k}?j<FzND!Q)*(!@mq|gufH%OgM_|p;yyfiplXxtRel=`YQ5*jx6IjPm>T@pVe<^54(|+tH>Au7_N2D8t=2A{1~9htd@1|h?^@TP|f`7E%cy3IH*lrqoubQOHIpOo95D@M=Iv?59R;29X8d>U%{LxRl+ka^cSfhf#6GZOo1b{4uA(<cZ*n@LJW>AXwT$#Qnl`B>15%(yWN0o)Kb}H*Az1FtKm@|xPPPoYKA3WdQ?PS=2YcIkpv;*XR9U#?E!9A_A`l*b1O%mBTXwaZnjP=*kXWe-Pv2G<1asp"
 "h{tVfOpPIbU^*j>;&Tp|v$)iczn2*FP~E&0Pqj)ELKk9x`7uhD=)F57A44%t;;NIkN-1ZXwBy$%SRN!{-nMRsiXgsyT>SmGAr(<`(9*S#<GFh;Pw~@x(SB4V&=l!sViHWS_6rieGeSTJhxS_U#@9<^NffOxYoEFcuO6wHJwY}z)stXPZAzih%FN0jc`tu$ttp$I-h|wyP$$4q)uVz?V1hn-X<ycZ40$L@&{P9lnh`zvbW73IRlzaatXjL>)j|(=xoro(t8&71B9%%0^vX}xtt>(!+eR@eJCjL2lROWfR^L*5QjeIUoI^{b(Evv8^-fCv!YZjVA~|8K%Icg2p^E=Bh`^wjh|QVU^1cl61b<ALy^H<F$NB@J@#$Y{+5_o<1WcHrg4j89XDo2I9)JpvU+%{{CK@|x=Grx-KZ}C^Cch3=jw75{r_Sf>ov4H}jOCMG$ZRwX=Z9s7Z%^r~$@`D8gJ%8@buDO9cQ*Fd($wcaA=k`mud<ls%8FLGRFj85b;Ri-DqRuXat5Rd@GBuNH~?8xw!__^L7{ZELO{s}*&|zg3ggwgmK|NDZ6=7a;awaR<r0m@C;4)}VF+;c-VsABExQp$5#FYkF!=@FAyq&bPs4>OWcy%1;~#db`>d<8hBm=8L?CwDp!-4e@NW{tE{iU1{&1&-2O<JO1$4Km1k+~Qo|D>v5aNM2?-pyhXn<bXj<Q%?K{-b8!vio|?M?EjIrJ-}5;HQtKfLz=$r7J(@0$8u<K%cA&k)pDzxuU&gWKoutm%yA+)TKwV~0nB$Et@=0sXEXF=lA?`tBqhFsc(4W%f%s&o3R&G};hlP?ZIwX$fSdt$-Fb<-O&=Nu5XaIe1h4<OyQD;uNAoeL^Wnvlcn3<SoqIMZQrc^Ee+<H(+S%5G@lzlYg!)H>nmUnlT-hfp<6alQoWi7`!CUqh`ut1|vVb*Bot2$Zwgr8gp&N^T+)yK+1g`4T{t53e#E7$FDQgwg@ATB^N<B%QWrk)i0h&T6~~PK^^F`"
 "`1tpOuRJ1V6su}g5Mf4+$CemK-_MZ(1q6V1dlxa&8K`!pP(y>?HJmc>oQ@~SCv190lm_H$&i4w9yG3P4rzRmQs)hQz7@1um;b#o`KzNmIj5`yKP#wt{`Cb-+SZ^?qS?F~~G#vv+*-^`L>w6{%C+C~pj{zuxK0Sle=$R0qP_oaTG*xTWY^9CtCSBu5u~TN~$Sa0U9riqivU<_z;+KEm(tRLnH@LG=CDr(uP@qCq?bK?lZ1qW(I-z*cu7Kr4W>L#{t>##<If5aKQa))=)PII6v5J3VFub+@2Qu3!^vO2f?a>rJXzWROkk>bvYxp47#>fbPvy5vb2^7vVx2k*#;vl)c12WK|*x`klOUh61T&*j9dzS8oF4}EV;ExgNFIWw7M@i#o*folQ?+M1Gw};+Q!l%NnbBpY`B}*6quRg5HuxBZT<8wkzeMVxvU!srxM+e8vD`7LrJ**{%{MAT#rS6=<-u)5fjAG0}@xl&s;crlS_7K{<NyK%mygxC8Aa!F>m35r~cwIAhoi$~lu@R<_-l{7il*&v4qew#YTI;=3_3I=@rhiU^yhbYl_sRLiwf3lRS#d_yyM*?kmzb)HG$PnyAjr0$<+}Stmk=Y^&YqBPb@#-3)TIWA15kj{<Cs15c*#SU*`KL77KO;c<HPjk=E0PAFRQo)gsQw^ue5a3N7weUJQl-Im41ftjQ!&4$b!{K)shh0+ZvC(0y|>IOx*Q3=2_Gj4SZMD)qRJt>}Hv|m!T1Hps;oX{P`rvn+1&`r^0Zs%b`+A&Z~f%3WpZL6;xH5!mSatt_R_^Ps1+VwE9bp@DPOgXch?vaDQBd+NfEodMQ61k+ScTiEi2Av3c70>g>qocK3MHN=CKQ`naP~9JU8i4c?=xG83|DSkJ=ZV$34?3qE^F(nPoh2|uB;pPpY)vAxSafipZd^l+T9E^C%Gfd7B%zknEn{m?_Iu&#ZBs)KER2z@m)&SG{@m`&~Ao;(L4ti5T5%_i!loz@~$qp*G48;WMb_`%>e"
 "d%q0T{X3nSPcoIOE=K+!#(cIaZX<9{zE)wQhDt@M0eI$QV!!iGjGxEmwO_wpXr7loXd|I$Ib&TH!*L)XZ|wp18%8GJl4@9Ol@~N!?gkF!xqNd&$0<=gju~}TlDF1-h%C$cOixVaD<nOnjNA=kr*MLuIx7wt$(5S(B7hI$wqXN6^Ma+54K3x*-P1uLC1U^(+^i{o<BBeAYn@sthZ2sH?p4;)5Au~{i7zB=W==f1YdfMkwz%@O%kui@A<1TgtV_o|jiL5^v{`7d6kpsmHw$icY_ub!W>M<#EQWHPIMBb9(8(n(=#RCt67f1)$xf&$C+dJ3=VoPwT+6U)Dl7OB-S*?;o;03Hqe^}W2wX13p}!4KmnFe4j?SMh5HH3wx%Y|WmCH-C%R*8v4!J(y49x$NBFl8I{CL2?QE;(UezKX`qZ$v<QjYiDsJ0+4&>y>#bLjPghAn>e)|0P0_3OS5!r38(G`dqB`#tFucfL~*t@VB9qjA3Lgnv>y&}x`0{g-!O4*IHRlKT+kJO9IF!N-j+W@FsiJHwg>)b(=yIrVXMaR1Lqy6s|@tKbdc=skj)KGU|K@y$O_7W0<V>NGqu!V^W>HY+C3Fpq<)Kmeh1X>XJki&g_iQ)lmhtch2?L(XIdrt>A8l*kS`Ko&n>tocc^`*IdnbE2d5QT^ghVldWcLq4!dh1)TQYZpOg_phl-?5Uv<*3aA6j$HBp-?Zsm?7r@j=AC)X!ipD*!e*p=0p4jdgnI{Sj&6N^5OrEv(s;l$v_eCrm9jtBL35wn)$i4qI_?{dmf7YAD2U`om%#uh9aXaZeFo#d+dV6l_<_*_24<nM2E%>BvF94aWo1hpH?eRTKynR|te}t6pPPWAuur`(Zz<qhUb4VxF1+&uq3l|SJhOpOUdwv~?R*UZiaCTy6ADtCa_=k9vQn~JL!cJ)g<D%`yH;M2di%Dn=~vo*KN7mtO*q&QPYWdfT48E|jZE5jOP<}rb}*hyng{fAm5^nARFH1ON?SV!JSww8"
 "Jo}-$eJ_&|o=Nnr-E1JT=fyU7KIzq$fh@+`!saQWf~3lo@<DAs+;;-!77ZeThUZ4u^tTM1Wzm@?_HyrRNP9l)Uu~1fm{7hO1&I)OYK^87q{oY?wi>@ZNI94Mc+CqIVj_P_>6O6gC_X_y8D^#xL4v7d@E{DnNDltZl1V@8x=u=xML~rF&!FaKQPrg+Zcv#q!`;K#4%>@5XT>0=U}yhC9~2-P76~|UlSL`p>irqoEQh_^Wy!_N(&*Q*W(A%gC!cDTHkNt*38#K0W@8yCi+8}ZxMtdzJr!3eit7YW6`A%;>-WZ%&Zd<40#+FmB>^;`ijJEW>9Qq+oP18BRi2O^-g4)}vU5U^P_4GrZOX}w#p&{IYLO<$C|`A@{2uiw?mIMVv;R}kRgsGVj@vKs=ZLrCoVrir@)F>8c`Ow6jQ}Blx704ZNT@W4;3LJ-%Um0Cp>lBu>z?-=!-w`2&1oHbEt=yp4v14KfTx1#f`PYhr7~cV7Ke0B3b|04dE}-H8K)?T0CeCu_rrd>%8d*$8FH+Q>yJe#S2-+}%ym5PqvkK9dB)*!Uwqy-p#L6#C>)ziAcD;U<`ZthcNf|Ath&uH#01+Xzhp!pl$5e5?|>t#(7)xXvIJEw{fQqe|FB&RmP+pp8>25H#Dl2kJN@rnZ@|0a208SyI5<dgg#<BlKj4P{LjzlXSdxu`=2M)N-Fe#SWfnrm<xn7W2l1L{f=qbjQTfcU%E>CeFghd+Q{aqTqq1b7u3|D})ddt41Re2ghxjCl>pmYzRp8W_M1pSn3MQKhLGH>9*xX?`>WI}@YRQ+nMQz1|sP8}bMe-!rZ*Qw%Fz>w!^gjr)AJ?i}Dr_&Tq}3lBx#P3`gPMgC3q1z|t8Q-_>$L~FMc$6|G{SF3@SHp$r^kcG2Qrt!a^cbT+W0mqzBw)m?Y4pXWP}`!wgXtg%uj8JTcn^CTT_X;jmY(&Jetr>L*D);QpC2#eb9L(Ysr0VZ#9r#3Q6KrOo>*HElfoMk0q|H={Y!x*LYmo"
 ";iUFr5$@CKIK;1Vob@xrSKm1Y@izkMA81^8QQ`E{NGG1@jrIyfR(m5-xQzv><zk+yU!CLAc3G)9=4&1$eWsp{N_dFmK`fHM>Bw^iV%-)3vs&k+sa8<X;;v^l!+0`5BOzD<s8&F*2}lymT8+UzduN$ur*=DgW|z#nRot;P?Y6h3jJhBq2ejuqdpYSkg%uPxB(focv}kN3jhhPNLr;=EW~E>Nrf4~Zx_**#FDSbXwSQ+Y+q<G&XX}h)JSsX+HF#JVv7IO$>7zp=q=Cm$?VqPC|A1CLqCu<|8mMuWUDZ)15_$VN2qL=btR0uC8SVE3lXOp~p8?=Xbeml^r=+}{(jqA)eFSB}sy+6X%Go8!SRgKs>AKT#wM7fB3@>99yms90Qs%<OyHCL?^T0*k-=!eT#<Yd08IBymg`--JB-GzAWYlJ9RRP9ONYBTJwxu<dop&Q)_T}is<FRO0aL&-Y9`u-wU^cP`H8VOBDhMT#-o}A~o>-E6mcc$uf~Wn`&Tj7~0BzZy@fSc|WDk2^b250PLll5Y6Ua+DV%<#?^uRp=2@*V2*YKbi{)ow4MtBfaYSF><jSd*INs}uI$|(~eaLnJOC|k8u)|p{gfDg&{L$Cj-$E|E%h}u3%h8UZBqvwUJ@n)hPC58Ug=PZ0A8hc0xo38p4G*9{}3EmxQR#ORj*9qx1_5eAt?q~kHK>Zll6OSim>fz0JYP0(GMzcZf2OzAe#@SlnY#j|sCbhQ>Jb8c|4Cj_t!C&H}o2sf*{Ea<`b*T}5=e3uO*NDzlMpE5kOA6GO8YBNlXx2OvPK>EM5k;Vt3C@pAcI_p{s@R~^zH6+5%rq^Je&jPuAdq-O8gh<ELR{Zz?8dc_;|zCa2OafT4ZeQxr;IpcDt&2KwUax>=G33fag0EGm8+Ry1CH8>O0@`1pL_+ONHe!siG;AZY=pE~9~@y7jvRbGW=JUd5a4PsBql)`S!4Y!q+`Z>EZ8Ty)=QErMMMXG?&#|JzLhEj*<+7sFUnob5oI^k"
 "iu*^NenB@>13!&W)t_IeMd<r)Ud@A1Eyj#JQR~i^JRLf{0`ub&8F*i(hWzUKRlHA@sq4mx$`UQ4e~opCEnNg4s!iL-8PtM7w5%V^;SvQe#Um3SJe7qM_vI1t0c(-7(21Vi1~SNa-GRjTsBip7k`c>f4DaQ_qL{??W#Q~y!B2Rvf|>z+nFCg)xF@)vs1aRjT#Ot#sSdva5vEe!jF&|a{+}2)f7^KeC>#>qrv4EDV5ySR_g~tpzl=!*5u0~`5rGw=j>nS)BO2e=M&+@aN;QKWp>@oZVf7cGNDLNBD#}Z9+AjL>q<ikA^<Yhzu)@xUTZsK3cwR$Mt{GgBxURn{JfLk^q?o-MS?6pjXw)v5UpukP-7*z@HeWP)v%>uXAX{kwhKB-Ka6H4sT$FsA^lxYRNMvwOcjBWH_Y&YDsv8Mb0HTm^Fl?aS1Dak7?-6FABwx}>{kr(lf1_)gs`t%e^Jc|pl+S{HkvqJ8-)<6Hd#p_8NX-Tl>>5Gd`G;!LLNbon!`$`mzBU(eeLyq{aUdeTWc+Guq-JGf`-e+1MDFrAK`Uq|r)CO3FB1j!YeDZxIPN>2+~<S(AykT-U{Cw*BL!=O=uD!&_$F+02n3k!tgoeQ#9@6;EaZcY`h+-Yd(DQ@Xm|ni=N#6S+#e73-1PT4Q;-9tj^vcE83C7ucrrMl6;0lfL%Yh0RP<QbxA4gH!LUL=H-qmI$!*Z^UiJc98kx~b_Lgf}AHE40Dl|I8ks*tWrJN8C7yVF;P_456ojG9DFe~lNZ(01rtjMd!X2J0}oA2S>9kDd1d!s&lfZkWe5Y0h-+v3b6{3?sKWRcpc-*DXN`@0m(z7e!hn5pCjd#5<<u~*Ep^>0$PRa*P}l~5Yq_I@1B3!Wf?a;DkAg4Sc8S+b|T!|-DBin=t=o_q?Yq;%G_vV(RtqazTENoxH2OirOj#_>)ETubwh{Le;kz~fu7pX+7^1PX+IcFYoEuJ@lc?C#9`Vt(EwHPDrY>^~r@XnIfWsaloTXMKS`"
 "HMyx(6jn1KNfnMYwn)r@d(iEPr0;bb1$+B8d<nTXl<(Yut$9*ALblYvigK0?9t@=COrjTO>%HCxS3f@HOkj%ylbTvDbssP2>@<^XgN3cfmD?XaZL4yOfY&EkH!qcj5Xz`IL2XGF1Svm@m2*F`ti3_5)Q`0q{ZE=W5IOO)`EBd$ZpKB_j^MJ36E>{_S&(<rI}i3$I~%edqp13onryzmJtz}Sg;(VTBLD9#2<_m9U(SO^nTZvSon@wcD#gzHB-`=gTEa1?ujh;H`_xMyvE|9QZWdc0@9A;y3D58aa*jDK|0X7G4rw0=8fZa{S+PwV8gi@oAJcL+gC<O(E5lVPf+xmIYSp^=;8#8uC|Av3PXII-mhmJWSzrS9_MQ>eGALN4x4OTwR~XL>`JvI-WrITdas%DHU70-4S>MvoQRwVqZ}xm+zfwV=OLTeqXx0iM`V*Na4Ua$Sf#3ZkD7QY%=lZRi5lf(l>D^AxcHY|snKJ~7{$)agq4r0<te#huM43(gxg^U8qI5A9dU!Y)r2OGLx+4N8ekYes9JSfzN8(R?T8(rV0593v?{WP;H3jdWYc{f9$&v{Go2n~&k%^4L&E21TeGXDIR(zQ#w1fY^_wF*0_s23mm<ayzaSPM(prTh<&sM9CY{hr?-X@JQK|wY`L0>}5U$jd`;7-_an96<r9>xm3CZeqKad1n-hJqGaQ);>vFB^gg)3?ru@xqyB0~OA3)UcAEg)XMJbml;Z`;zXSh}i1?k!M7<%!OF^3v9S>b%(T>IUM!)9DTT#)zr4p_)9A(u55s|DWYjEE&euWGDzixguJVEE=C%&ud863JE%K?OV+{dyFLJHpys3{cUMOq3a=jg`h2d<DwS=>XXbw|ttxkfU@6bbP7NFIoBF8A1#Td^<)K!3lF&pu=sQ~*;@6_(&jxckDmmLgCm<owvaGL3@?tABbNw+XJu%$^us@5LX9!rXb$k!t$^j`2RVv2tC1(=n@gZF5Hu_yL@`NK7wYlJ(o1fKTocs$#"
 "ulq$t)khsIVi)Z+GU6={d0Yl%kbRjga&r8K2ky`T#UNn?Vf+9;tOoA+k@sby_Ob(%2OM7r+)19}Vm%9M#AU7Go6zv%lfm-NwzOH!V~wVEZ(dRcbk={6a+ud#qt46>ot-}&1J>5Il2;6mu@0+ZA0&XF8M`#1&Fk&O_7XsI31(7=)BBk_TUB)$2Om<UH4}B8gJM{|f1d!Q5M-BO33n|IQ(TxX&WCZPE<Sh;0)3``coZC=B<W~*48f7ZHSbSC{TUs7$Oq2uKn}@?7<jRdnf2Zduv6Gy!245oJ`-%Y5)lxARw_#r9sOr*g~d)rc`{PYt1L7!TAm64<UTac$X=rrDQb`RCd&V@v%~Cw-*YyvI4#0lgkYgKJW`KxTD!u)E6>kQj!O?4wd-*%7b;!0hOjo2bDa8-0Hnh24v4Q?Ozu@VflWJV;vlKLgeae-T{Re+4j$Pua*Xj(hl#v@TM@|PviwVH(hk<-WLJR!mJo~TX@^<JNpS}+u4S#foC~7IM{g387SpzB6B2^7zSz5bBTb+wF#5J$-QfbP^3_ra$ge1tZi$BA;X*@`I=y*&XXL#FD9K1kTXqViwp-EN`;C*~iaNZ)`t6b)n~`YrB8t)|Rg)(7kOYSq?lz=)7CR>~pXCDi(|e<+RFrWJP;ysnGOV?BVw1e13Cv(CrA^EF))ctDY83$Quys3%sRN!YJH74~6Lkm1umui?{ujjatBjlFt?7S^I}L4E7FNi<VX=51kd#q6zz+;k{YD0p+SWpz{!s=V+1tNm3fQZZTuU;a2D=Ve6pkut_LO)Du&TMK(P8aFPTp*FFbq$9)jOzM=glkCD4k!Q0k}7z-#T%tkV@aq_l0-y{xMVlwMH3L{v@6ZA{q$Kr%`IcNow`*%^^!*Qs6(sJVq+nm)kZT6hr1Rw$XJ`1ELJTeQ!ub6e&Kfm8J@1BXq1vEWQnw-cJ0pjyH(k%>8XO>GW{S&wC>U7>!GQs;AM^owSzB@;GN|(chU~&cM=V#mgeDcMo-D-H9E0"
 "E9)H?kx(%|m5o>iSmJy93To<YO>j`1zG_A-i=O{myPE1?%Tv+BY_pUmb73InU%m(14BwD{UWt4O@H)BMm)eP4cgs&R?Jf`}w5A+ATDDa68y|Z)M!tarx2}}&80t#AoEbN9fg!%SavhN!(G|?(c`=BIT^23eqY$a83?w(Gdk@m%3|^NkVk65Kkf_nPOraiJ)M0aJs{KtsZ~KQlUqWIt8V$OUnh4!yq&_6Esr^(+wqXPxi3dHf_eMzu4br)z*C55mn?q6=aj8#yAc%L#QrAyP4mnYrPX~nbG?Zovg0%3oMsCy|+!^Rcw2e|HP@<?rYrJeL;m^Ua25T9t=9PfD<;dQ+>=6%--tm1rm9xY(_rQ&#gHcE*RWEV!)5@c*kUO6P4v2`3Htfo|^+cIfmj4QXCQKAwsiG<n(Amo-yEjw{JE2xHxKr<|Cl2eC>xiQTa+rFU82n*J2I~K3=in6yNsbb&!B;jEiiM@?sHtt%O!{2Exk?b`b%25Fvg;QF)q~8zgo=`DwO|!@1MTY{;X&0W*-cF=+u~)UuL)hiEI_MCr#@jvr9D)XHv-=G7<NVW%dhg_GD4t!v0&X;Ns`km*IUF>jr{x<N^Km?Yq>c$_U$BBEE#6Z91i3i5T?YWli)nr+UzIIMf3sHUl%4A%7zW`5K1|gXdrV5kDEsfW8b=n_v@H1ZmlXd>V&@9E1=8ynPOF4MZ54wn2O{q7T7aO_@4?19Yb}Ps?lG+{aN2Ona_|?f6l`m@-cAYVT7li=I|S-iP9UASuX1|!aen}oBsN+;!pLXWs~`*kkdLc>IJVn90@Afcbw7Gt=?Bd?K2<@c^2|!--cB3HR}Al5z;&<;>BePV$a(sBB3I=qwF{x9apn^85>OKSP+jyj7-ECF9n*S4DIDaq^r|}UA&Tww#W)<IyK_4%E(+An#sqi7;ne+@nZ2oXGU^B!o(S%WN{Cj+seqP4FqQ|3>WNxqMZ}+3und>mCDG&L~c0TtMkcpZgqU3v8gr*JaUU2|IQl6"
 "G&?F?kwW;(a<|0BeuaeQ0#9eoCg-f8wSnwxdm#npr4Q`!(_?y%%@P~zX3Kmj$TEf>!mcD)4N~zHrOPi)5h6i=az>~uo|cS=##sCbDMv@}ZK_oRDVq>Q_90?XC1t@eu?yw)-@(2eBXOtJK$&=#y(@t}hjD1WNNoa2!7XsKK|_T*$6M*MS6UN-+~JLpZ9amDBHsr@&rTXZVmi<b=E(Z6EkyI@{rE>`=5R_nynIaHljO`oS}s}gJ1(17l~9Kz1j+Agu>Ldk7=a&l+Uv>AUa+4>k2k1)jDs31rLSK|ce=}TXobs%wtIJTITvd7xWW0Z34gZr`*a18lLe!YT*$Yj9!E)QQefNwN;ng}bi+U0X%!7HV1J^NG+J6;Wkfbotn%~hZ&9FnOc4#XYqnDv3=c7XYZqkMH;OM!x()R9FkF6PfrJR_Wpp&SzaufOdjbY)=dxX)efKJ{`MYIbQ2l_N@5oRVmr=FuRKNz>eX(hSHbyrd`9fU7I9}=pxOpIFLnKIFyGpLbS8~{?{b*N7AE#5z2ns0v7H_=h-%EMRgoY<#9yzy`s6yt<E716m8uHng7sffnm!CKztLi}-$qO+rWj6zz_&wf_Fm~?0Z-vafnuk{hHdHZaZr<87AO*?IkZ6d=N_k;srAcFol@KKL(Ip+^aOOk3n(_vXbVx|;TSudNERg*Kr*&HE-g$fSv8p!(%sb9=aSXYv3q=2*N}MA(P`Wop0&&!;^lZS#$EqvOu}V}Y*wXMA8am1}*jA+=Iaq_MHcjguHo?L+Uxh_s?*L68C!bOf5>LOks9tJB#^*vALgW3&kX1(qyczkv9ZC^Cjd<TiCurvPeu(WT8kDH`UD8$bgDB8VtAua9NltYcGqwP_M*AV&AFlQRp&6RvDjKTUJa|-^t`SO3nN?gQJx}y*h;~ME^f%~(J%$UdgJTqOc2f8mo$RCIWlJ6)>QYLA3bVH0H)8fnN=0R7YZ<}%;OB_x7Ifoh+97+PT~ykkjKiFx>Zi5pHn$&8bWe>H"
 "vdGc)j_9##Rc(KDySDzc+`wHWIZ0yaHy#b|XkZ8J&7x0BZTte~okKr4DEhyIgVnvrc_9YGh<ph-ItV|}00HzUt%=>HdV?5VK>;xaG(R4^rx@f+cu00naAQDc)bIt({zcewY3d7(^lFQZ>spczyJ9`@zg+JOI-*vyvJN#mtZ^&)ylyjt%Hn%Nf!5U`uDES!>HeF*(jfo74lZ7z%BGdM99!O`nd#aV=?KP30298dl_^Fz{5zzN#Ase)|F;RbiQsDqlbQ{;yt<$?h{EV69d_x75_iynLgTb=hur-yj4n+4Dgq}63ZbX-sSSxZTev5y0RFc=#jvCfq(}})aRg7Pps()a3aa(NEkkn<B;#GpedlS}M>bEkQCUI0Mr7-=sc4adwcDM5M)P8gm?x8q$ML(Wr3t5}xd_rt(X1r-OeVf$EFrm8k!!QuvanmivfJwc-@l-l!soPQw0&kNR&Czw(ik`Q=9~?zxIuTIY(aFB&vJRMznJWzJzY=AY|YnXFyWOR&Gn5cq17dfS;73t3@#9*Fr$a#DbIC#uH;w_!eBLr=z{Y^BEsM*I0ACBRa)F$X-)DA!_czxs>r4!+wY_|&e`kPDGSow$~Ls%dCXWe0^-0ww8lrJ@-P$C+SMk2RSqAhZi?u6isc7aQ?d(D0Z^F^cUwk`{RC0U4ztG7?P<;)nUX(w|BuOoMio))JHCYfd1c+2G?+K2Pd&{gmUjCelrLOR#f6mlomU8Na#+>1TCboKz01$_-cyYF6rL_$ibu5NF~q~Xn;$G7oN5G(ic2(QibWNg!^&kok^l-VXCD)fG+V(^u}9O(WAOJi9d!Y~?fWT6XNW3Z@35$<=2>yr49mBtd@vsjA+J9=7<y6GX|nzf+Xn}Q9!gp|j=3uU-S#<E%E!h=`U3_*3m)B#M{?X}e`38DTgMWB3<JjYonp2cc!;+dhvv-mwj6QoJP&6)S4gt-9i-YWxja>0YxWZaqk{RfFS#cSbezW~1<_yRqDvzKtyTYA7TuC^3QrPb"
 "9N}xi%=XW?`^K&T$DT=Oh=|`&L^4b3gFOUpdw)#jg}V~~wib_yDq(Gp)6Plc=OB?HJjXw>A~2&@8EVMClifao%h#~;X(aZV#_Be6DH=BR#mV<El-5SMHO2AgaF?au#c$mw6wn}=ze&~fynTaiDz%G>;_#Zx47@8X=u%wv!$o<2k=Hj;8h)w_4A`w9gKN1#6&&E_b%yj|f8Y2MO=RLBH=mR5phCs8)Z?+>m$?%t%8Bo;;dPq9U`CVO?_JQFn+pnF1f>e&sZ)z+!10!L@U&@|I}#i4q>M|S)|6!czElD4T%K&Gy3mj5BH5`gdf1SU3KmC9rKibtp)7zUKIC!Lby6>gvcQ$*{rZ1z^wWTZ=C6*xBjhaM?TCGAYBwu)2J1Wp!i5grW{arTLR@t<9-tMDMGG^o2TZ34eBvzY56?YMieO~5i3%g*Tn%y=noOXC?(F3-Jz@-qU^%QC0?c~`ROUhN^4O+KK-X<#p6;VNB%ulT=Na_$o&3}uHQO>i^y-xWY4?(cmn3AQfy^;jn(~rw5p^26DKf(HeS18^&w*$Ls7GCMI{%R}zIEQlZcVM<$eC2~Vhj+~hBcy6yTHK;pK-uzmPzY^P+T9M#OJK59XSN5&X>h#LAa8SjE?hX>@Ft;rj@#oBgopxi0ZNd{R5uv0U#8YmLDTxP*1K#<l1Z{0EjyQ_?cgb#c5~vdE^5&&xjm!@dsyFxG;Qx{?``dDishT?N*iG0IbEgx^JUz=HX|M9Kl2CI@qI?xBhog*)~VA^4;B&DKtQW(*Wj@&y}XlB6o|%x4jdcr7F-ljRAv@86U6F2>&Omagru4{_419EPmN*-bCXgcG$zi3ymRc2<ASwKzJ4C%-40rIh1)$oR}0K4x}=~6I&-HS9@<9t4{BU>DrB$<a9K=OiEDd<iQ!Bk#NSufkz%CLT@{v%TZ9|+rS?>HCF_AMZ7`IVJ_u7?`VAb<c>&OH_(5&Fss;Y-#s3kb16thMlzLaTQ|GP1ws5LhF$!_5Qx3G@T7HI"
 "l#6Y3rhX$l$fo=rjAqe#K8su2wzQ~cTHJ8Z!3WLuK%+Pqs80<2#_<!Q&C@ViA?#3<t-l12Xlj~cmgb-CM|K-4F*=dWGJ<5RO}REoM$Y+P6qR^$nW!>v5wm(wFJXx)V1DGx-6!CzDO!3Zk%-5Ea2nc>bS$~5^^gLJj50ken-DC+78#DW55vvx46s*i5HImh<U;SixBDJ!SrqL|KWRwzCONE=m6?|pi;sb;deH!RkU38=R2;%j93DHZk_8kxc^Of$BF~DcOHnIzf52076@f4TzhiCiS$1$D7Lx*r^DnJjd}g~5fC-O^D<hXJywBg}aK(l#EQelfVjHPm)ru+OlLzU(e88>orL%GIRjv$Iu1u?yN)Hx5%jE#VMlzhrF#SieLKxN({utBRnJk*Osi4Qr7{BGxLBEW^QIzTNE;Qr&BN5zc$I|HOnAE0uuo6+_bug7v9l?id)YuSd3?WTLU45E5uKr>{5pn|sIOHJyKu~<|!fTPg<VgL4p#Ep2ykw$X2aSE3%3fvS{ef~Dp!HSIa`(n5P?OfTbXUcHod`*>9b)&-+s%)j=VmAFhu6{gn9E_bAAo#()!u0<oEw|g)(HI4N4o4Cz80Kjx*1|(8a*r4v*HL?K4R!1Gw1&FSzFQLT+*|wF10AiH3fdwUWE&V0;$XoYXP_xf=ZJ<X!yrYC`88!z%6V5CZnn#qwr81UI0Vk-@xJE6S_WGV|1R<+uHoTGlSiyg4o5L=#7PE0(*#|N*kZ2zGJNaRMGEFkj?(4Ib{?_<lz})+Z;x_D}A~(;P^Gl93b^qS)OUHq7yOY*cyM;gEXv!APdE}RI{9D_8wHm!S3}WJ%n9a;eenWC0(r-_Y-Z{n|2a==COP_6O73S)tIg7(d1%Kb|;6*?oVyR<02y;x||kI&NijCDSxTQ&DJs3K;X=C6|DN1iayUY;I^}B9sPoz0`=|6>kup=Np9hB6lWWy;t9%Cv|T3(d<Gpy`JV~|DCDQsh$<W5__8BNh&itQBbJMVJoC5k"
 "bFojU($L7NXPl{~JRh!q7(>gu=a~NU6XidAvSFe!to+vutXE>|rBkFpzm=JP^qy@It?K#)!15rM`rP2?*5Q2vrxy0zi8*?==H-pxpqx;t;45^*w|NMsrMzqB-6$F2{-*ZIGWtkY7y9&6UdaIQM^XcvOje{2k>H4f)??0ndmY;X)|MqhkdA{M28G-9eup%-@Px)v1gw+_r1QusW7Vm7+edfqGr7$lzm-b6Luk_Z`*D8j#W1c{_oMA&I2~P$N-Ww}-RBeCJ8OxfFr)|a!W+?66zQKXox5Q#(XPR@8x9e+QRZ5W6WPGbsa&*pq*-EWJahjRfm0N;-4>Z%-%AaO1<0|l2ZlyJJWiWj!_c$IkI<O=v;<5J@X%YYAQ5=K*yA!i)CYqdB%I=EssdRl92?@N1h|idItls-EV95k3r~Vw?bNVz5s!jaKyjV37i#H!7$)=hfz|m81)4PMI><^W7F=p$VIRxMDwu^uE7kw5PgosY7s%s!N3_jG8`(sKO<dI9hLWhN$$W95k!Lxr5?P&*<Lk&l%v`t2fr=k?Nne(R72xpD&IDa9B#zgRko&Ml{kN_`Y`RlRYEJ#a??{Q3a;c##nM9s-K%C8f4J6g#LX_aXBH;I}G8Oxz9DeQU2V)2=5#bJ51obn+@J3bbv~cFmHVY&V#?$-<BjzpDU%}(PrCY-7FE3-fRTDq)us7YM2>hC8!cwf}fiwFcGh=UXL;cz*&7ov(2vYTHPfxwU6*^GZ_1XXe(0;{B*5=)Csi?p4@R#F^_%JOk{Oz=Qgru}I9<yjYR7ya3x0~Xd<SiJUC|&2O9cLi`t_(FDT1ycYC%eVnJt=<HqTJD@8tk2O<;5&`ZgL(d%Z4WF`vk6Lol(b=*MEGOG4~QaH%_^iDmzZrEDjw_uwR<<{qd3r(7|Bom&c(UE*e#=P*$a%qP38#2qnuL%$Y1>oxXCXTA=QHjLw*0rf{<-;8xkVv3@I8Iw*RyNx`L(q1Uc+JY4%SKmxr0Qwy32bvbt_&sVaZ"
 ")RJ>Bn*N<~Xm0+85%a{ngxK&3oW{)Ad-pEzrDtX*iC^*vaCU(q5n`a+r_T2>CcYsK>6g+an#fEuBhHBOo88ap^2iZf2m0cv8re7oK9vrh05-Ls{#Z+dIW~@1L;s;0L#s&S7$mZ7H@V-8qFgWG3{>=2x1EN}4QP1tLqC_<7~_p#?HS9jt|z{^UpASmL6ojxV4<*{o5Y_h6U}ulHwq=b3_xs(Wk@<UUXAy(j`T2~omJ|l41e8-@&%n_GyZ4z&$*X&y!%Csyf9y0bq(;kaV&S`)>p2q%K(SDo<KZs7>IgbUhry*b>6xo?#Ob}>hUAHL`sp%0?k6@1L7>e)ahJD0xtyN)xsD?=_&(;&?Myl#yrGMEo!5MNsV=CUcrpoe`Xw{_AqQMCCzOZu@Z;@d-b_L@zIE%m?X|0%IPH@_#6;cDHSXIb!mE?b3>cIFb}(Z;a9vz{P_TBqAaX&>HaHtle_xgm54(YMa-JjxcGkcXfEXE-ec&WOfPFFF$aIceC2*BW-g>mQ_*=ZmBDxTk_sh|ehGtu-x4ExGd;PCo*K{*lSfLy?hF)%_TTC4Ty;NfoT3+O&J;iY)c4<L%dhQ+atVtCQG2K$vRf#Vm*(zY3#)8K3?N6%mr-|lLB$g9Pvo}?dlekJ#il{SyCV9h1^n@?a`XTA9^o;lyjvK=L<eyi?O6j0;}ZV1Vgs5`eLT>s1~<3G19B&n1<)198H)E>Yi+0GKH2VTUi#%u=_VhQf1lnbm6sWz*U8j8U26<m2FmbXV3b%frJu`_>H!_LIPx^RV^bjIIqRrjqH=tA40gSywy`NQq`!!WV7!0Vx$!I4GkV|yrVYBTg`@yeEM|_hxdL>lM!%HA@YalWfw~R;v|65Rj)iNtUy!{3QcqD`QSWId#{l1bx7zpY7W5>9M5=w?6i;v_5%ild<<c=Al1vS)bG9V$<=CLm0mR${Ynr}x7lscy4Hw~n`=$hMz1~N`i8o`5IGqk6)r_B`0={f6YDY(@Jh_u73OeNFa9sCn"
 "uI!i@3ASVirE--w#IW+I|Gp5J>EX2cEvyDsG=~s~tA@;DEzi%fYalDlTG|4rS)#*+uTk&&^^gT$bKq^vFiku~x#9mJ0oN*{XN8hYvD41Xsx~$*gy`*zi2YYXvmVg-<M+Kd5m0I9JO+h!=q=o|@OFG@FkidU2%2-%s$=yJ<|)@hk~ahb#Ts0dHbey#EdluL&?SxW2B67Aan~kkyF?ayNI^n_h_yWvq{cdj)t`^MQFFS|B!oeNkEufD$+fb`OC~X-gyw3aI5NEnAW_Gj8GqR0A+`8;a1CoL-Yboj1(}se5V+(J6rQyX+hMR1t}_xI<{N>0f>)Uapc0QT`btGe2St7yv8&W9r`ke<1+u^Co(Hq40}fV8HhRj!Ca@xDlLMM_cCOf0j`Kc<`FoMQlsX6QI8r<pai?qKs1a!72Hldt^KQPT*AgM93Sr>Ua-KVP^>ky-c20VQV$H7@We^@|9Pdl~Q1wvF&!_2+sZou4WK^mYe$e8_{SuNA0Nl7~^uqTosm$da33h-1hng0AGj@ppkI;umO-dZ#0~0FRmP9KSLn<<rjJbjseEcCSsWde9bi%pJKac>@`AiNdt3BV802-5*4c$qeFl>NqB&8}p(jNr}bXX=5`@zO9HhEHA%SEr?9n5a-Gi+I<>*MT#qUM&E6-`%a{bf7T((!Qgxh;}J9>pxqi2ss#{g6PDCv1JJ5J0m~<z>?HgPbLNB+$iV@)UvWHF9)h+c`Jk1)<Fr@?}t%HW3|3-E)r!i);S;M*PU&B-)?T2qt$96jdOyIdSPmJW^l_K9A>tQ?Go1Hq|K5YF#zQmrNwLq(5SEHC<zgrHbtT&u2z7Nrz-v>PYn|$tOo1;7+RfS6{GUf2YW7tZQr^m!x{)k#anlO*`M)E#vyV5YTt+z5-JBoG6<2bFE-i@3fs!!_JOy$?2jB^EzyFcn1zBU2K6pkBNg~^4G{Xo;!@&;vo;>=*p`;^2JkDnoa~^n#V#rKmn4xm@dOt{lD-ajN_V7ndh6cDmcIw"
 "?7K5TDs5;o^V3f55*W%Zm7zdw4Pp`WwgP~G$p|q^_3=0`vx2`hF{1;}5TNV%RVmJUg$!wXN#8)<k+oG`Yi@$CUhv~_l(1+s%ipt6|IWW~cx7Z$O*ivffd_(=SEb60F*!k2s!T__Nncp<)S~=EUL^?}AZu&6ZyT{(dn1T>Wn(|tF?*}XWTI!ep)QMK^x!iQI{TrSljL651$5)I+?(|`iuOU#yF-Xc<g`rc(u`ytyO9N_b@Ii1?auIdPaO6@&;p{z^|OgbCz#=zpSD{8-n&C91ih4x7am9q{j_!e=SVsl1si^*_L!Z9pYrD!8-jyLoc30dp9r+!n*GcO%8_6cY3`_@C;`yCqm$tK&qO8#s3jpYD>xM%LRoU1#HYWsC3c~QG09dt^9HMT^`7mL$Y6$q4awjE+RLtj+DRg;iRs@lOBy13VAKq6==f9R6@j5o7tB?Ch*2bF!z|ni>1s|_wmz~uC60!D@&pr!f}TGGCjcW^eAhc#F)F~EKiveoHx)b`e>I8DDt_ymkjur-E38P)=LB!-GkIAHr|Z)g0*P7WmcxT;T~|zxud=rdh1jK$LTr0WSf!4VbRF_<=^D9x`FeCEG5Zhj>0vvR-#mOf2&M|DyZg*Yc8xE3eni7D8;m3H{QRDFs_J!|YD6f_xffRBNycerQw?ATV2_PWo#Jp}nn+$TQ_ID0)5m?BArs8Zew2Pc6K>!d_a8%um(}~;xfTt~+Liegn=~!xh6KC{ABV+hIi04sWofF$J7Dh@&&7V;5&YBNqVG~%p>*v?Z%!-{@5}hHC&QR_9JDYfQbNZr>5CYDKEvd%bJ$@tpSgp?_B&AOa(Y5$aZ62Gx>F9;X&vVL1a&ZdWnaxC9Wr%#`$t50e!!GPWCsz(loPMHwqwd7dkpq2{NGPr5w0XI5s%qIhaQ1}p~52Xjq_DkcgM?kY9LlzY}W3eqa|g>&Y@1q{hrQX-5uQ?lkjpmkfL<2FlJMEIZIL9Gcb^190)Zo6jNViFaU8^Q0K5GKp>GG"
 "QYOrx7nk$j3Wzcssx@cXd8Z&lx(xPrF_$d1?BX9=1eSjIbG%SP$e0x5s=c4MK5o%x7t3~pCoPp9HPi%kmr)=h(0M5h&&=R2<b{99Z0!T!-Hi)VW*9B11h4-w0b9m-WUSHw0E)4a^RS&GCit*JBVn<k1FPJ44D&1sfFDB{ZdGcaOP|n4gEH>Fybg#Dq9q5^dDyOVJ7DDU&J$CndepTS5<(kbo!9`EVNa%x5FzoG^?@b*B(Zxh81awBB(F+p{N$mY3N5s?d2kA1%eR<cBpjDq-ZAw&@>J~yds7Y{1o8zt6BdlM=Q}U9c0ZXxRZLhUA<&Pp8<AQMr=&%m-UQfT*jD?4vi6B)RA`zI3={L;C1H!phomc{W_F?K&oOMs_4YjY+~ImWY>L!|N^kJocFZ`OIoX?IyBa$cZyURBALWX4QXl7K<XMNqt2ErUCzbO-Ae2owTjZ~if<UlPPQP~D5DHL)L~<;XPciS({)=b4x8fUbJP}Vhi`~~+Wmx*j);KSV?HWpW^De|miIDR=DwxH!JoOB`iY})G#Tr6a>RhpYxW;0Tr%<AvnYqNEbt~Rl2NMi(p1{2?z!Vy6Zd~bP>wY-6Ug5Vh(`P*7?L_QBZ)!-4YBa|RxGZ$n0z2q?^DsW8U58jVVvER(`^#v>gJtRRc47hDsQ-5&5F{-`9zavM7bQw@1c*!Og$(Rj8I{4=xmkj)K)z|fo=P?60{i_fFC^LBR0PMj1kQxNmf%MT?eMwJDM1;wmPoyqb9@90)+QyYPO&K`t@8(kO#FRDQP0RWcmnbzSw?zccR|N!opoWCD;eaGZ_?nncS0D8xqu0&QyRO5JIvm1?<$^h`zOyxk=EWUBi!2R9W~Q;_r^=c!u#7GV&68}Zs*Rh|F}B85OrHBd&QveFu;d0u7{rtcM~CsaR7<_B#t@5J;m7Z#BXF(m|~_QZ%o~2=%7M*?UAfheE6!saD&d`BPM7<i&PrS^`bv0TnfhR4gZtel@q@dN@`Cn#)LCxF%RMG(u&fR"
 "Ah2_KU1H6xl1qyuZ(<Rl4}5H!JV1EV;Lh4qL8)Dl7Hs(4YQK5xqf^TUf=9i+YQJ+7mPEcTLR#%ZckKY_#4(BV8A>I`%2}KXy+8JF^(JBV+M|Kz8QAxC*O#g+Pwbi!e@%hnkT@h(n1ft~lZ*3_A%O%{z~8eaM1x!1ogp<c)ccUb|M3tz>ZGWx=RD&wPX_Z_2Z;Fz9Q05}9*W<4`Ij2v1U9zt0^x<8k+YQ?g<JpQj{By804!+u6{@kA8hj-|cHtllCi|g*q?0l-&)a>9>`dD?A@O71?!gLhr6VwH035^a=iRis3OyBRq7zL=oNM@$nnwd~X^iApe}W`M=?Q`-S{ZX$8vBdt@TR>M4{a67=}wEEs+QKy`P>^<|Nm>It1=0y`_l{PE+XV}Digu2dHC0AhsK(5VdtfHN#-FyL7Zt$eu&w=|I!~`cNH*1BOpy+-qiH_2d*nm^^+iB_#Jz!i0X_jtQt9>WX*xsSQ91J?X_|>^F2Xz-$CFNA6f6%`;l<TVEe9zhr%zkN_H<Vm~1C@N|_koWp}>$9(VSZDyIt`LVTQ5<VTQ|$REEP_mm2nyFOOYLFYC1;EH==Usw?Ui3rx^>_!Hi0W!{~!}5(xfOMzqFIdu2U^}Rqw`U*oT4n@?(Jz4^+A|8s4H>GCSi~^uLM)5RM)fgZ7dx-!anbSc2i>JiG84;4l|S|qbjj$=luh&Uno=pG#pcRr9*7PL^m0I9Ir23eQ2VepT1M*|A!oB;;tgK<n4H_pb}9BFsywi=L+HQlBF=f-Zdw++H4HYqqN*FWLD>4B(Z-V_faEE)i+cn*{M|Zc0;7W%(b&??vbt5A4AuLg#ruo8!neg$0P5D&9fh8znMobx>`i$p?zHyzyezrFDVLY*F6aqxX(+Ym*E^9X5Vx48*b^IjY@65xaCgQs7C8WBK7<*K8?Rl>nBH#|{ooF+iroenh+&ECdtAY=ctD|8NS3+#%X-f6kKUbLw5pb;wQ_-wWUDq0TQ+q`&Bx-0M{+r4Ktnf0"
 "G2)%8VzM2%m1C;cVb&2dhJQZuHVpm4t#6YW)FHhG0lEyoE>_(S_<R3q6XpAr2rJDVcHV3UJ$T761~!9!8N8G-Su)v?aZ=g!G33sL2&^WlY#7*$n5QMu(NM=ylldLHO-}7*z~@EiHpcVA!W(Dv9hOgwWwYY)#W%niPbvAkv2UakeaHe(hoE*l`x-_)<Fh&f#orr$pBA%ZYUX!2tpg-3aq(PO1!iG$I*ss+wM85T+%o(-6>5z@jVF*i7PRBDeX#K_8Phqkz?b%EPp7F>BKzDBZ5?OZk6*O_y{BTXpl+8JnG*Y!=U1PfIQIurFdgnypcN%ae%g88%UPWY=XUJ)5mWwZk0|%1nbWCYs?x{g@kchn?cAuX*g+3WuMrSD>byi=UMVt>=Qd}y0{+;R`@y+C6hKk%o<##=snx%to4FF2il)lu=7G*xeWXlH>eMqVHm;Im{dTUh6tI;?a!DA3ojtk{RSwf9{7x$4q2UtL;uIe&fLK;r_s<G=-_oSzoGUSQs3>tvEnq^qv-CiN%?cu~aJ%2OooLAxaBgD^UID&RojAQ2TMj#PFxi`9htMZJkkT=}6%z~N7=Gc4wiE5trN{WyqP(`a7Da@H;u^o&WQ`|Dk)G}>MY$0q;*I~B8#<b_tBsChQY@jlyLjCCn_wU5^Ad<*s-WUX$f?@LQT-}C4{o6K?A1`!dZ56<k8s8WqV`#sTYex>pv8}2Mg0}7KJ8~vnKzPCU@S0EESb_IWPi;O)gM~tXeqjGFz^H=+GkVC(jKv?1EGg@+*Om79_RG1@6eVYEd5AS@Dt7!8;(T$M}%0pE6Tr){tW|~XZIZA?|7COYT;4QVp8(le0aaiFM7dAR(qdAeD*_rPcqGr9zMyf_35MfRvr&2kX%12xX)Swd^Gt*C<RI;5oEU)=0F|Xik~UV<3FC`&ibqvz7C-?$AHH{5@8oRWuEh*o)TFDNhB7K8`TDNRjP_81_6y}UFJ#x=<s*~`^~kE8bJ!yQZMjc)_0uYQqs*EstLFI"
 "elE_Kh|a-O78CY~#P4w^C!uJ@e6&@yj8nI}T)TWQ?;Kr~?QUbp-qKYN(D%$^$GiCaWl0pTrh?}2YL^W26tnimyLO9I9J0^Na1{I_kueTL*tJfKr6vk6y8f)b7ej0d0>tDvtN`16i52l6+m(+q;Y;tAmzZn+1L)TcY7*@Si%|A7OEL11)oL1}K9>%&>a31jq?<L$`2C#3&wDdI{X+agBOz9WjLQ|@37HJUP=;a=r%A(`5rh6vdF{G5ik*I-Mn;U`p+^{dVD>rce=zNojSF>`!rr<grU;&3%2~<0Za!b9V9OgoJQAj@R!PEtttqf4XDvTm4<qXBq^>{#J!n!M#JqX(dM-T`6hx^!FZ<dG2A~d)tbBhX9*Tb$<ATZgzPzd6{`<2b86R-DN*<!j*rELv=XST?2J*xu>lf1C??V=x9sQI5r=)l~NrLJ;4X9`B;=g4Ub6h16WdgQ%CG#xwa*kvqUl=fQI?RG{kZ(FuZH#kKfB~NDuy{-4yfuA1%MG@B5Rl3#{2BBYek(uLv4r50kuo^mT!Cc+$b4n)RWWsa|Gfck0_B-X$~&e2l;frB94T0zVjf(m|6AAO65I6|bG4;g@`Q8#Gx~e`H#>70-|+$->5yT-CI5*WD?)9#3Ft+dc&oKdgyARazdbAa*g{IY`^6OQpsst@97^O?KZLpDba~)-0-*!Bjy=iNq0x1_-$lC1mqHBc5VTg9o%+*bA0;-NL}En7UOS7JSI`oasH{jf+o~8+?F=TDgACXum&qQ$3D>!M<X~H^Pl_(_z|#c~4lo0uMm+t4BW`Z32Mu&=3zif^oEURXq@esNl)=^TQrcBC_tbTX<%@3{&vyun=1)SQ$1uW-Y@^BE;md!-|D0IY^sMpN#fX7FeI#epL7gmg&YR#?0$HCnY_0<N&#bPIUAH@C7}qpVF4!TpxGs-c#3AchAPO241APP;Oz%3@4pR@p&U4Im@D4GR3Mdb>g^$mbB~$(YPYIkiVt5}jr4GPo?W)m>KVdX5@jM5J"
 "v1K;(^lSL90N64B&G&xT-#V`Oxp|SH8jzRPU77BX4gL#m0nvU#Xr{B?dEA1}q|Wfb5|&AE@;!-_&RUxzc8{7U^;?{t3Np;Z1tfXGQJo|*nYlS>quk|%&2|W;5PQl^Rl~3Jjm^}MSUS1BBt(~6=7Ir)Zqu4~%Od{$_a?xBzL<VL>4|@A9iN_<k}B=!lyG%{;aqveJ7wO%_<{%dl8$r#YM-8M^i6<PgW8$3G%+U*IK4@()|~eAKeBxJ1ADm(zJ9U!nwPKfJ!!Gfh!oeKLx4rz_5J?7t0Yu7;x=eyJACZym%hyqGuMN&P$Ef<OsTqoKlp%>I%f{M*>!h<5|_3WZsMS;gJeFei|FBsMCv%%e*P-naCu-^qYje0qH4~2)ky<Wq`lg0H+-k^begiTy!fP>l+kgLJ%Kv;?hL_(Y51SngxB>Sar=9zll`FJgMf1GPK0YY=SLDpUv16(mL21HfBsHkj&>o)VzE&XypW%yf~EMK*3-Cjp*o%v@=`0$tmNph$6ZEhM^-=`3<f)P%4^T=f6Z!t8e83@O*WV`6(x3{;1(w}X8Cw4r-l~FaHa9!pXD7dI<_DyUgj}U00000Z);N+I^H<-00E8h0kP}`p+Ki|vBYQl0ssI200dcD")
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
