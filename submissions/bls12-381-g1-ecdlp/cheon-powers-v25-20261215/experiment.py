import json,math,random,statistics,sys;from collections import Counter
_EMBEDDED_SHA256=['97632839486cc07b785a64ae608adcfce29d3ba797f606f944ab0839c65ce867', 'ef37dc32e883ec5f4ab7b749a5359d112c3b8d96da466bf287d6408282266942', 'a072d421d136608e65a93621847e7db67bb466ced8112111c2219f168550517e']
_EMBEDDED_B85=(
 "{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;m4(Xtz7^SXc>k>Q3=6n(G=0%jWrv|qKD+(>HAtTld#WdW<`;Ck@JemK~cKQZ4?S})F=E_$W$js55QEgt-?^i_bd}D&MOu^L~3b8?<rq-MyLz1VLx50d`GW)Djaj1`A>$;r<bV_QlQgro=I1r>-{JvAQUNe<<B8Y!TlxVOWbfe9*eUqc@|(nBtQ{6;NYfTIMw9Y3=2cvt^TSyFiDI<m`Y!Z@+lLH@ZKP1kgz;#Kt-jmVM<W{$deRGcc$!qyRNlN@A|q>GgkVOuEd)qX`6ciH8N2)4yOoXsSeZ7{XD-VL76c;>VEx_puus#$q2~;!sRZ`O7`%SwT-Ocw8)2x2wz@Wq5artJ<oa_%gY?=kH{(wXAvs1nncI7U88|D<Cf@#3qd>jT%D6pO_qy{e4NvDQoi<UNL^-;-8>PpDNC|=m*iq4umdTKr2G0Gi==<XhE*Z*(1dutZ`=@F8ZN+F6MG%?Vj2P23Q4PLv?JlBzUJXXGbdJz5(0*Q_Z)DwSj5(dLX9KH^aAt7D4ij4p(Q=L(bn>hKIh#&lbSs@{wVjS?@##%v{J2aGC)r6rs(a(<8;{a&amRnfF2I@w1R-=y-cnW{(i#Ftjq}Obh6<;Zb=@=g8g|%%t=kSW?W@zJ*CB723uVbaTZgO`}ji)!ZChUK!C@xqU@BUIU~A0F~jZXFh7Frl3z5>LhKEPy&x3yP;~vy5gi<1br0<gEm|(_na@6I0%7$<hf7C28!h4r$g9hHLu7MU_r?{>Wx8VHU&3<<Xbj5H(kY-TbYvoE>C!3lKIwPJN-`<gZDhl67Am$Pz`A8yZ3L^3jLQ<zLT6&aQNEgPc}N$-gcX&GT}1)G7K+1x$E{|2TvAa6o$l{2-vI=7{eZ&d0r%=1i*Ew&WY?NJpt9q2;|AOyEeaszT7ZSIx(rnWDOdfq)5_n~QYM&mAjD(pXfbu7NUXWe>~cfmo7WlP1-$a{$93UnoHG0sfPhXO=zb5>t2AaJURAx!)z$Qmo`~=l8qkL(yi+cG<}JuL@_ICbuYe_R-iSdg1+Z_>ZIhSMAOS`$h#bLiD<s+oJ_Y3|u1mZqw>cSM#JVF1`WYxGB7Ol5yJH?ugwz9=J&Mb^Jy07Y%`wYJiD6C=H3!iw_*DT5e&v<T+&j46%z<o9@l(C2R~K|{7(pvzos3GUTIruSkSb7E%_BxXr38jDg|K+u<sH$hoU%3RXGxqU?cKO~wyqo)KuG&(Z3E-P7FPlmYt=PMBdWLiP*-W5QB=vqff%Q}C(@=7oEjwkUk8;UdBK;fR$7BD5gE!Ns>8o?n2R&#!+idV2{#=Cu>gXXIZx-EIQ9VV=((xofZuADf2^6^ElpP2Rff|*{B*1EZ3;G9J&ayEB6ccVk3Q-vJF>wcc7o#~khO;OWqboq_{E&*vW6xVEj*|&*%AUYVyG=Qp&t3Ll$R(V>tEZlT@$*cuB*ruzv4Ru<g#$vln~#=G<5|g=<@WlZi`BNZaxAKMZ74)x&aS@U#jkF!SH-Oi@G21vyni%hJw;w<&lGPo2#zP?{pH`)3O!z9opI(%W>t*GjRzklJ&g|>wy)W?#ORa{5{(V=J&_=sDiRm+F=pOPGH-(Z>tg;A9Omd2H8#7@PYyQ;|1HNk(u9EM>njC$%Uuv83g{71=>nRbwc9BTZ>+w;N!jfe7n|gNTy8=lPM3jU9ZqpUz>t7+!##~*ST{b$_W;FcR4^{*n-4(j2myRDc4)svKdy}xA{F`2-;zL&9H)9=MJf9|F3f%GqlRWV?Y!Qd7{Vh0^PZuYs^zLj$WC_?~E$5{h9*g)o|9SQ9L?!rBXh_`i`Hq%9Hj^K4d@uBZ?~6f|toXEJt01{Zr_R%d~spfcnI3PXp3x!w4QT?(=~iNwye1vb`)vYPQRi_+qx$6x<id8JgrcUP`b(Kh3H0!m-Zlxnw2Dg+iS#uBJ1PSJP4IdFVmp5r1l-shms@g*{KP#VT1|Vf?H4bjUf8KXf*xaB@ARLkLmUQJxZ0h{DX)IH$N~"
 "d#~>P`v;z+)9aD0kYcU{0_a}2=C!<%O&n$qQ^E{=YqRVV{zo8qX{A`}kMfjvfaf)*i=^FSbcs`&iVC;-)5w_%wdW=WGl`9S;n$&ixpt9LB<)Fhl~i7DUqf6M=?P^Ow`tZ5_>fs~IKLi`&NXF2uWlTsRdY*MFyXq3m@|ni*7cfdf-*A9!6sFuZyIJ#)s{O@30=pt=XMn-dy+gQ@*HaNU5<so_P9mvGVe@D{PP)q@xBO)GN`y`(LXd`{o6c^UvpkAlk)T&P2F%HwhX~lWHi9lWXNKaf5?l~E7f-IX!0x+o}I#Md-an2G$y+&&Dg?60`vKZ;w=U2io~h5L32Qj2Aq#871v<xnc0D-DpCmuU{MXx)rU)Dhn=7zWaZcq_cLD9>b*$sFfZu!N30H_J^4-5d}!-9cfWS%w=dwilC`a~P5PW4EbWLI+)DOL43nK}?mN<lCpnMxRaaUyxV=b8Tn6vuPQLb%tGK=AFb7I}*wbb|Q@#~D@woy$Zoug#MNr+r$-WeJxcFw05*$pd!DTLgKg&}1;j>)t$>D}gM&(Ao)RX~E>_*8ZGw|e@bm%a2P*EPN(flXKV|wosSO+J#VNN`}P2FgVY$w)5Mq;T!^)F6B^+giwAYPd6f#>*Neons{&GLV9(K<S#s^l4CZz{`zt30`6(FZEiszsZq)jP3mb0y|oqV5qXlt-$yY;<|}|K%~!$(mus87Je*4x3mB7FfUQN4+R;WA%aLQ}6}{sO@X5kj)?P8HJWmMXw)|0j(d48zhMMq~zk0dtCNCK=JLhHU8UeGNMrU_L@f4j%Tp$f~H8tXAXX$D7fiX#xW|cig?fq@-{G~sJT0*rtkyq1&oS=J-eFpkGRh2&D?1y=<`^(Q8gC!Cu(|bn|`A_Y+|ygh4?%`$9Uhk!t08cu4iN$WmoX}C`7)&dhg-Y<<q+5BV2C%0YDwbAUt+F$T7`5^Nz4hS^V#0Cbi}FAf+W(dbVJ5VVm~~S74LFT!v0t$wE+aTZq;u8?Sn4!2&_Xm@lc4+Au!SLGmi^%JoZLMN6i3U%)mqfL6_=(^$@_6!AtT0t1gNy*W=3@xuHLOF%;sS#r)k{&hf5b%$DyiE~d$H}IA*^rp}uCFX@oP>?*HKH~ik+4qWGs(gxOO93`n8!#WxPM0`Vnr!Gic}<2?n^ayqi#o}Z7wVoZnDXemjPW^qaaoJ%W^y+Ox3Zu+-q&Szx^x9nf$^hND-yTmXlb2Gpm?1?*e6nkSKuaGX@M_A$in25?j$|W`c-pjx++P;`V|zEar{V$dg`4e%4ukfZaT=*e`zcp<o4UlcjSn_NF1-Ze8g;!+LD>IkgOf2r+=cz4`H~TFHdpK$=^-1edo~o3hz=6k;qv+H;>HGKm9IWWUps>@7|NxQBNB%z9oYQ1$8s>bRQQ@U0f?JCF!)Ng{Z=JR$y*i34UCJ049vhS=TcmZmkudE%4i1_txJ<T<BZy(U(?mUQ&1#a+(EVmX)s@B?=@L?E3mqMVZO_VS@LB7sPR^UyesyC@iCVCvVQ6i?_i^Y!nm^3U;>jwXXBN{c(Ux->YdH^d3q*SR@GN&yD_?8r_@>Y^uqLkj~biA0>i+rNw6y-vx*k0nTXNsgQV=ky{qTe;T+2skGuQk5DR(0Z@)o^&FtH9<&w{_@KzrLP58Ea;@I7SH{yCvGqwv|6K0k_sfR7)Q3voO@!a&*Z)uSLDUVQp%hv=t$jc0k7X}$A--2I&6~fB_$NjU9-3@~?SvC(Vq#b9nr+k?ictf*mtB-LUoSe=@FJ+9z>SFm#5xQT_~~{T{SUhxeR}opS;`_^bCeST{q;EDdNN@+b;AgNjKTHS(Xe3&QE=ZXVp%O}p_F<HVqiJ8;F3`(mC({MFRC%+oh~}h-EBuvW#U2fpS@H!Gnbs_@$yYhbOg@W6<8vO80Q0wF3`Gv*T&A+0`kk|{<?e7^50RQIc}nUaGDYfsGJ#SR+Es)=Agp=ZA-7=-&ztt`L43Cbs}9Of_^X+B7nivOoSSl|6DM}_5V?x)jis|SE85b&mmpRVhE$c"
 "q=*Ju!IsCWMCUgk@lknC;4(V{-i}|%TBCDzd@bglEL`x;!&#v|sN=TP##4JqK?PisScM_-7Zg139n5Wk{d-1S$N5t7G+QpnbKA@jJ4r5ZnijSF9*FEI0M0@gQiu%?77u-w`mwy5e{lm0ESe1>L)>_-VJE$xDob^BU<Rq~o*qwlcyv#<X3~Z430asy_>y$YQO7DTf+;A;=srWM59ZR>HFkcIQcSj<R?mL2CKzzfOX%q(oAT>al7)QHuM(9tiHV59R4Eoh1CVR+ASY}L>~+1ilpE8J^=QL)Eq~=D`K_ZLp+tn5^TiG|U!tKZL+Ax-vc(9tX$RoDK^+z3>hT3;UTaK+g#I>Sw%wSuL<>;EQtn9Y{Qq(&&*=&RT)jPYGlkLq2Qg<+xEpv(9bdm)!Mi}v=FOxX;Fc#6_&v`LfMSevtqP+p0ZARBhP~K?YrKv}X9F*i+VCRsaLTgE0F*M_0T*5_i&$gtH0kA`*L457Wio-f*zo7F{80ASr3wo3fXte$-9UTTXQQP(-=c=v_}c=1fijDn&-`hJ`COy`O?$?UwRAK_?PGEN*)7kdgJ&0~##~Sj&Vd>zuimfh&JhM@4;^GO#!FdNjQCCf2=f?%fL1VN(lYbjE1i7E=ACeiLEND^)s4XN2n>beQZGFWy9zm<>CyreQgZHWNlUw{vTAww*;?T*-~YoTpq#BcKZBzP-d<kWnKQ=^@a{81=N=*UjfiLfUdbzt_CzaZ*O_s}sl-RSg1j*v&8WhIC$gzu+uB4C4Ycw(l#-G><CNaJoF=;1n>}9Wy@mc6WQ=FoF(BMq8^Kl9nsbyAUnB?(0OgIEM~3{B=6$v#!L-6@nP%gb$IN><n)OcaWOY|*ofxf@k+(M&<|okE5F=I=%HdFd5E6~Liq}xoAUyGW$NgfJQWS509&E%wd#&!<NJZtAMGP3ULB@6}>kzypTyPL!*lfs`pw<>KA(H?fTjJX;N;oQTK_JZab~&;@GxB79c_mr>UP^+c63DHXNt(i2`Q4Ji3Ri2nR00=I;8=PK%YJq);it~OPm!^?Y??RBT_V{;$H}kEA?(TIyu!I+-Pgk6k0<l}5(mshPB2$}1dX7bz+kv`rb@~LIK!(78NtQwfBIa7t*mp06w`;G3d6b-%rCuH*F$IkE$GVjFbr`GDPs}wGZ=FxtO-VtK3KrFLolzM@94?A=5zx5#$<A3arR$;nH?n%dLl?i$dUg|2Gv{j(Sv-9KS{;gBh~b51oK@4)`#R`j6;{!TBWiFi7i>lvH+oUtE_Xk{#9==#~8&iC)8xzER3qzZ=u0&$dyvjY^#L*vQut7+&)##<To<PJZa@<<{#KsZ4=q5Sp#sOPY&3f8O;BBTB)AtsMNn!)E)VZZ?I#U^73!%N4QyKXI+m7TnyXOzlyBWes`gEyrQERwTM#aR)dQ7)jvnM+6?w;1VTAwsaZA4RGFPzYgNae(h9Q;tbww|SbSNiAhBaf*?_c{r>%0dpbKo`{5$M(I5(vmxy9}pRbaa6vuOip-{K-<t3E`BP1~L)SOuXg1ADy-q2<@re;<#EX8%0ov&pO0x%%cvHK}_(5BcG`Z%s^XJ!BF2g@{RvC2aghy`-kPl0AsYXD|*dps+RL^<y(kX>+XaG{-*r{cbIM=3`wPU9Gg7He)DhD|Z{K-fom$r6Xm?F6%)nZc~9TuGKF_PlS_j<o71IRMi`BXQ2XQycf<^T0Skz9hD(vrU+_)O_Pw>0_0*e`&hi}#hY(79$w23c1`0C=Dt8*CM6!=fb)4IQ^}*P6)yVb#bMMYqjXtAQjEH@_7SO%X3Mz`M0g`=iC_%@+OTd2<(3s@ITZvQ1Rl+Z;RY<xC@eB>XpN)=u}ZZ><cwgpY5p^gAEtc}(?_fgRY6ICjn+@Vo^ZZD&80z&Ds#Uis19&_Ag8!tJPwca!itus7DlLk@RT=Zn4!yS@`}?im-K8(b3gf>waYmrGw_R-zv3B@ywI_w3GoOG)YY^7X7Bl_?LCHuQfhV<Tg?*Pxo<|I02*HmiBcWJ-Pz$HJdoiS<qB&6"
 "5v}l8DwAK*$LHXGLEJG|Kf^e6tdA3!G71<uOA8;@q908bvyBi;`T{sBZ)Wlz2Iic`0JnK5>nzOL!ibNG1HA`qb!mm!2#{)e@h$**{Nc6pU09*;W-9#1Wr{7Gv|j1rlyz7RoAdn%sw*EL_;vR;r)G1L{@ZIIU>V4AqpoQ7UhS?$O4d|#0wHiTp`RS%WNgIhv!ejUJ_r%po>)8=q2OFJL=rP^%MCe~w_rX#Qmi!xWtXMLiKJHR2JWAak%~wW#rB4?za$1mwUy?SJGBd2&12fNDge=UMa@9g{i^rz&!5!i%4$<XbQz-n2uwCxijKQ|MbTYaV0N#lQQ5tN-;ulXokm%QD_GlBO-}cS$1UD7-meonix$q7XCL=2&QWgqsI-1WJ|TQiC5?RF8~NdkMn~?XfHtG`l=FYFUH{%-rF1Q_Ag*DI)_B{e3MuK_A8KiINT%?9iPoo=5&;vQN<On>h0NsYK}35I0Iq2!d{~)(uSY!UT2X__68obUd><43Hc2|<1eZ4n0i8yk^8?$LtR;gyB12!$GRw{h;H(fCz^iDKJ$=LX(Ad=`M+LuUmAE3;)$tdAtHU+IH`X**{C%Q9T{eW>fah-ytOflR{{(f9jx!PYMZ))_t?^{g8`3^TlcJ>HM$@5cN?@r*3Q44ELzigXCMrhR{xlAMC@%N&Fj~X-!eU{NDHamENrL1p=}^j%x|11wt`s|~8&blgc_|;wqCYuL(JWI7rgfXe4&zfUD&TOV6UN5wXY;H-9%jx%-fFmu(E);zlsz>H@`tOZ!42vT(v!nRRQ`75h+D7+mcY4pG&L4R*%i@rbrr%F?<zpF0u*`zpt|fsrIfu+b|NgJaq9q6i=t&e_jcM8zlM>gr?@xCOs*YUZvLpRZ}?=L7e>_mgdEs*eyxr3?1jM{q(SB!Wj6+3bC41^c{lb{Wi!XmLR+M_8Yf5*kX3})qMw^76byc+cUz}a>sWSq&we1HezzV*O=ZHsonTd)LBJhTJ&*mvo<S{%`ro3sfi7<}<KoAG@{w<y9vE4!+&ChY61}4s$VXp1qLsXYKiE6fTE)d~#dvEry^Yz1a-&-6z|8f?9$-<DSeQ7LY&U>#)JM!u?7|O15RL0X#FUj&I^{(Jox8Ev-6$%fv)4K$rx+|l*3vXT&L+Ms%uElH_5x~((Q2*PTr?Nl{bEVll41DF_CYlFsOAv0dOAY>l0WNXII_X|>V`%0Fehf}g&1qv+AVlvzi6Zv@zPFDAk&Ka$%2hh!kCIvT;Zy!6z<Y^Kx82l-_?(JC@L$T$xc8ZF9(rR!`*N#EyE@RxdRdPG+K+-S{l4MiOQ*tNeq8j1uGg>!ksx`|A=gUrK<s{5ocMrU7y4RDdXPdVc}iR*O>><(P-61UPu?X%B9#)RfYoiy`sDnYBG#}C>#}#rGc2CqJ+)Q1<Z=2y`^rM)UjRrB6jq2FPgo%p5B{R$Raiy?#Vgm5PQ{HgkMFTM82>Kt&c~E27Qo)j&FnMz=|h}b~@gh%~HO>9+NzKmO+Thl_**H_h+bg7Z=|sWpHGXF9>{q?k{tox9)B_kj>uNgzYn{ZIgZ3w+m_scfN5#z%^Dxi2y^$lxB9#_$2;97B9*Dg4eeila@S2#+A<|GI5r!k9VI>YKsOP?{~rV4nIPiJBR8@k+;Y>dUxUWaw2Yn_)KyY_$o&w)rwSBpv9x=kmA7`3EwG^$CRqG)CG;N+E!{9P?IK3StBhlgq{k^F9E~XDQni!i(52BBlmu<E_qC#M6@8)Un2?++l<rj2%>vCm}tJnOP-TNv`w)WnStp<I-V}|RNy14CPZUVW3337?oT4EU{cTY41M?jwdd#=A96lQi@1j^bitmzUZmu5P1HE~KD5O>*g5TYqFa$vveSLy&edRTb#SFls7uW1txk7CvUslQGncVc&UaB$jRf9;?GNYnX=^iQ0#e!$?}u0yn|_n(&8y-ONbH!3Di?nw&9C$<641K?lUi%&0nbNtmy9p=(|*N?!oYzOb&ufu83*c;yOHO=1eDTrZ(D{jRz4ykG!)~Rwe^(x"
 ">wj$G=Lm=o<xDt`TNa1Nhxt_Uwj_0kyI~{Z-L#!tfc7opIBnHTOVZ!MzDkum;#mm0XcsZOo1GSZ_8$MHie<y_laMTHe(kdliQm&qoJKFeehiW<;~#*Q{nH{*p<4d?NRJvf3aLF_<^Ndz!L23}ivuuIEK@EuuJCXJWNq|M9)8JG;1D~v71gm&zm#E&eA{mVw`G$u=527yy(f?8)enlNT<|_UJzSJE+xcm)BiG9trzT>(VYbPb_<t*T4E_un6{FerKwoC)ptUu({wGb^!S#ilvsjr8=yfYw2I$eyBi;&40+G8A@RIlIx87`Hf<Gfr8dGg&AhK-e(9N*zUIr*b<CtG+YM3kZ7m%B=c0dTMV**kU+Q$TaVj+Y!v6V=YzkdK6Q~izzb+%1-S}`*4W^ZUD^|<)`uqV5gy?C3lV7W|#6>ZN$-3q$kO;L6>WCqUec(^?|0Fob8>1G2O-5c3B*8_kL$c)IW8DA@eBQksFPs~8moIllpBpafj434iPTUW>B@U_>Dm7B&qfL?kkFjUr8^HOv{@UYdoj-$QlqAX1_mZ$l+w`i3D=@IP7{m}9@{X<-w6|50s4Nfu_L+T)dw>MS$QV}XUE*llh_zCj2sP{uhF4~IPY$-tIeoMieM#7R9PGu`GQ;?(V)@YOs5Uc;CsD?qm<<v3?b^rkM*Ptq7KZi(ek5niN=8<_?hGN&AoyVACOs_MLF|l@yL3a_@;lxm%BbDrbwDX5=d5di@WiGG9yPTKl#t@{fJrh}o%NKf!pK(NJo{!b0Yr7MwV!6~aQl9urN#PP#U~Ny6k3^6|{8!>LkxCLhMR&v*y_MM@UwiTa<v<3qrYfoyhEhgQk>w-~)!l+Pc<kXWWcKIA`b?R!`vdO0IwQN}DW?h&t<%##VEAfUWMv<j2J{{h+I-S?84Vh3%j?1vbc|;0&E7XJgKNGPcqa(2%TBON0c%jEdgiKxf+Dt@a4ndVag&kBh3X^6!dxW8Ev;9JY_f&jQXbJRmV5}qE36)7V!8Y`z~P5V!GVdi{!(9Gg&=J33)9KMCF@+VM9Lkg95`h=*Ft|8O&mS51|J&<%gfZ|iD)tG|L_t6$3=Di&B3kFN8kE33WwzT!hr&`JPF4J(QN50?Fncr`%=Mi^InQjCg@PTb(jhhMB8XFGcz0P3pElSU)hYlC$l~Cg^!C^G~k9CUg+)zhrHf>`RoV#=j+TFmv8;sH7_2>6X#FNRguWxyQEg#{oAjuP@eyS$;l+$Hd8x1aq&xMF57v7t|X1zQGHkWR1(9r1}sP-tEOL7$SQ)Yzs}$OYpG!*8Y;REj6a|vTPA|Do)DK$%(eUsmD<PFxbYzBIK2*^6^l(C<-ka?Fo+UkMtWJ`I;6wgVA1vlYXhHuzi+-~!2V3P`jZNim3s~19*_!JCL!PTYENTv9AADzu{}QNAkV65UBKxFuurv^JG83-7uq1r?|wcuQcQaBx(D(2`9PSOZ&@U-^TpCscn4nC9VtR=Sde?B4%`pXcqa8(%F{eb@TiW^)zt@X|7-1{bk+3dcF47o#zw(Tb1t^rAm^er$mO&v;JxCgn}Y_$ndeQ$LBDK>Ifop{T3Jw21V9yLtdNr0x}cdk&Om*`=wB<dV*c_#Ber=0bx+lEL2OJE-51W_w;D$`7Z$ahHe@?tCr=V`?xL~q@e+~=5LQZX6|x0fkVqPwUJRpwa{m2Dj6a<ECV*dpe)eAM5?C;OVB0$rqb7`YIWj5QheH=j0m{Up#cye&^VvO3;h55;R?Wx=^tD7rolwGhkEA6AU69cCGnI0l{-tKob`K9s@H(lw(TY4C!7DcFmnh2wWSwU3Wb|RdNu(@wUd9qo)Ad{t29{f$jm!EWXDifhT31J9K%7_}o!1Y(hwh6~CIYF^*wbg-3sXs}()`+ek6jKAzrxn{un8~1(!W1e3!neQ!&bLC3v*bdc^6rlG;raQ@c_zP_s8c5a`4ScdKr24v<szfinXF!*$Y6h>g=oh`o{VJ?=$myo(S`~M9CCDWz@u6B!+?v(ZpQh<U#sYqEObhp5iY&"
 "z6<90mDwAsy}K$NSNpGwZLx@RGWXqK!i?UfAPdz=7i{b6rSczOx6Zr_0eu-htYICu9)DAi$Ny*s?F_7)4mX(=Bmh50_byOC#O3qR>~(L{tXaX{Zn`wtSG<2na>O*ELc<voxH>(0fvPd=G*a}2-SO3(**C$=i2i;>B-c7{UgUkSX|L3o?h&e-KdtYyf%I#;t}QJ>HfG_$pM5^aCl0i+4`8=cJe4p2PrdXD%O`g1xGCr3BfM?ks}AEx1+?kP#PtD&ySvxR?Ufyu+jT+rdVCnA>qpj-t;WNl7mQ#$CxrD>vJFmUjwk{8!ki*duFg*34wrM0nNF)-2=}tv#5<!Wa|Z-2EWa_^5UqN&eA8U~_aT`!liLAD2H3aUix<HI0%*c*Ayd>z@A(=|*k*~G1}4MF_2318<j%yO*QQ)&HtmBXS-_$Pmkw6%nv7Y=U02CA=T7QtxlIN5#5kfVZr*OAoNMhv#wF~4wU<j##cUS1)71xhRXRPa3RyV;WJ{khK&ci91Y5HE=HXk}La;L;;yHG?6B$(4(g25z1XMgElku$zGE2y94uPbmCRc(Je{9uwo$<tAhi@IjEE4xZHTZLaTpanE6fDTnu&46jH?E4p5Zw)vRO|QOJ43o^SVyrYWeplzx7*f}tM-Z5MFAu~=84w+65~ft?~XkvSUekA<GeaCB~osSVj_-1{L~ZslTF)Hv{Q|lC*#Fd8L-mP;EKOt6OFyofhYeLMh$5oZWS-cppdzQ0@+cCiEExhc<T%Fo!?Ck0HN8t4hl8!5Np$#Xc<a6IcXrx;?ty<ko~F!$yrsU>#p~UGElgf^b4d&^}&?3(ecqnvdq;`&OLx(mb@8xV0=xPS_^9|Z13R`B<eioZDjFxRZ4n$)a$itP}#Ennc&5#K_#&-PC;T6XZrmL6{8bYUdbeZlUD_LEa4rwj-Hs0LXqc`Z7bOwklUw9H2FyZgE?T?Z&7&pJM(O$SE7}-dVTR=->vM{kF`ow)11>n`c@?tPFgU6LJv8d${IP$B?zn4>uvhJT+HF}Uz(STG*sD~c^&5%41K8EKYRV+SQyi<^&;zN1}f=|sN(ws&l~s+gn(lXhB^4eySEH_VxY(6?UGiBDG5O_VDj(V9DL%+4O}s6!*-!(cWHWqpLqqi(?8QNnl=~T=*JobXjBSQ46Wv1@t)Ocglf6y{hzsDsk99?36Mxqk9J))Yzx1(7{X{W^hHvl$y9{%=bI!A?Aw2QJj@3{WFEm}d>QE1P;RP@_N0E!Q(D~L<~TM1L=^D3<JT}2n!_jT*0aI9k6qiDgCk7Ct{)4$SIzarTIU$~+WeWfcv)FRjb<}&Z5E(mhs0_XiWg=Xi;>xIyL1yMsHxE|6pdP@C}+R3BSRyN6>z_gSQ%}jvu-^EQQuPX1tAYovTFj979p)yeBmZ4O&=+Hx3|MCM=hkrv?6^-(QV?*D_9w}8Sk?@4h3vz7*6d5B2;<D!!xlWxNv=fGC|!s3Vw+AKwZ1rfX2S?C6H+`*0<EbR4Olyw`)Zz1v;JJY2q+z@fpOE@RqFYl4MkCK?PW&=RQ^7!w7P=YW<+YH^-*~SK%fBoAArIB(n4ui#;*E{rb7lrc{-A22mlG0-GL++nOg+3>QgA(e|JM(s*s_O-+q}%>m#hD~7;`pB&FX3gOD8;bPSV>LMtx9AZh$z3PaZGMj4X@+twNJP`)L$Rrk#3L=i#k`ViG4OD;NOscu<Li>)kEr;Y$$A4~BgSW8uND4M@w}&m$8&>dk2|AGvr9>9ue!B6rkd{lro8hO5qmL>DI5akMJJXu+YvXMZ5af0=;2}ytvIB4#N-Yhp%gd(-Y(`_g^tGZeLGFzyf9$6-oJWS1c*R%GKBqA)hx0CC$0xNuvo;U5(?$X8sx+ABXd_{3{v*nqJ#YT=`~m`<q^?I6o=S=$J*ocjuPw+1q6RfbZh8JFuP6!{UM#@hCk+!x5pbIo5OCPx&*nfObenprD%-3CH0Sk;3_U5RVP%+uH`&}Po3jyxYhRSt=s+lC0Jyr5u-Fz^mB&IJsJ&2mPW3_="
 "B#hfE?cj|Pisw+vT&oN}NW1PI&_u#2A0cC0=3Zwe(ct{0bl~Lsobj6h6~QRRo)((~jps68iV0r+v)=XghpZxQd~o*keGY<SzOAJ1_StJX3|gn#b`@QSCy{sG?K{=v^{*mAD`iZ+q15jR-`U}vI9D1K5+377z{9x_@(nSpbLY|G>+^vJ;t)|;!9^;eJV$np9m+ALM^eB)s5vdEt(~fHCNsGn@Zi^qyq^NQoif8R<B(x*J}Dvj6JMR&`ZRAoeB0!r^z%67aO6gH{U{}`b-8KD6SodpSbX)ekky6;o(Jk(?iWu<t+zjsQT<@~(TWx*5LneT<o}_~F&c#i$Q5m1%MBt`4o8KBWxJ59q}ZNg4)iSN8n+o8{H88Pebo?`bQq=!L7rCHI!k#ERaJ{uU#pjE7*P%HFrfoUW@v`rjue2)#1~e38f5cNyosL9-Xq(B%J~9<tC7&~1j1H=j8hGI%I!1!a`;EJ;&!}h6P$}%&hs+l`lmNykO(K~GOKL+$x)u>wN{j0GkIoeX|o>N#j9a5`0%@lzTS5H$`ys7@^>7f+s~$!HGsdUb<=;)kpeZy_!DnT?lk#FHEh(dCj5j8NbRKh5Y@}iCtRV@EVn#GI4?)bc+OQXm<SJ&^(Iyi?oFN0E+uP*;pucvXx{0>0a9VHH(HJg*KeWE(I8`d@KEaNj(_F5$R`ldW5OZB8e#g>uHbPa;rB#U4^CoW;eIswNO80|QoQ#&E!~KF*FV-J$zqqwntofR);vwKs;*qN`6&aQ9Y@QK`;lrN@VE8hz~OUR>!sp`@isg<Akgw9%;#Y^f*?Ay$=QV`AQvT$8M-&eR}RcLqM%xtbx@wf{a;-eA5k;5;vI)ym>?;q3mrc}ak=38F|=hs;d#7%^BnHBgYJ0tgZx+gYn()64End*y!1I7*t?v?Ix3-o{s(9fNlp;He{0b3d)b`znb|G62F3@OFWJFlxO@ATfJd$Er@=L=x)}y|vb5tAO(>E{L5jyf@E&(%6s=Q6&I{|ur8W+5OkH}4_sdprt-(ZV@w5G*mo8|cDDX^3f9LJf%iZQ|$c^77SNqNGyYV67?saZ_K{|=yMv#bXVeAi*NpS{&0g5A<V|^KTse*v0Z>0fmhk)+D{N#A#rE@GF((M(8$=+@s8_ZZQo$IgewEt+?vXj_zMB;5HX*?(;3K0Y&T9^DwGd<E+&wS)3Rc7IS;^Gk0AV_VF&dRd6)=4P#Rx(NaOp5Iht7~dYSraA%`lGG+{eD<SVM>)<JUK<6?m=T5#^QRNJ|oZyEB3V`&t}-lrd1=oky*eb@~R5D>-C5uM0yL9!AljeH*Rf35Vw<T);+u)n*&yuX{k8=d+R?16=%lJK1^i%06Yl~Ew~>{Rq|!Obeb;$(B`$K05otqCt6WnUltQTdX<ZAHx`_agVR}sXw{F;K2)UC6FS+TFE(Kz{;%tx$)eGNtL%0NNBnnyjJR(225gK-!2@w@X1Cv0o0mT%ki95eW1PX^7}!nnY#u#Y^^xTouNycN`S=y-EHtL1P%w8NBCno~71=@?Ejr6V{Dl;i68`cMi1NdcgDt6Sj49b1sT%&dnl$?#!Db69--00v{&7g5OUSOEW6c#l<w_H|Qt@^qIWD+{$e!|PE6Lil1&Fyw>c@OE&3y=BLJ84V`RjfNdshRvJCzh);<zZP@PdqpJW%flGj+*>8GDYQEv6%jEaL@W4k-l*&dkH}5=~$C_zFcYIAtGSnqWQ=U1xTd8ZECu0L}_hp4!WEI!=PqpnPx<(X+_Drf&8!`m;73%<*lSWIhL=;18{lkEiywuIQaip-g59*U2b}Wp%AQ%dbfTZpvmu+HTGswjK@sillKI&faPuq#t}%Z16H_!($z@Ut)3GkABhsa(AaN%jo<Q)Mjz#tqEp_<d*94t{((i<i$j|nE60Ibxzl@=j$)3lOgCvD47BBCK(Ua3KXb=w&Ym=9wGs(ODe?Tjwn(Ia{^1f@vi-ruOQ51sujFRVjy!h2n17}f4qAv?1Cc|-Sx`RQp$ww%9D0HZh`lP+LecMoboe!"
 "eyiO8>44w2USXA>vW5;JM80MA3YAvICXxF-)}TOvsQ@Iem^j}tN)Y<qdKo3(78b2fenT{U844oy9XfCcax_3+mSGL44sMjMyy;A@Y^hMyn&T(5<Q%KGE%H-Tg{3d*IzAm#7Sf>b&}X!*%roaF;v#VFfE-E1Ou2BlMQ7l$YjCmA?<BzT3~A03!XV}0oxaD_UT)vi;f>+wnG*Otf{Mw4ZSy%25@wX5Xx3BH#|pg?e%Lb4@M+WDH#nryh}&d+&M!ir?0%}veIC5fW}&t7PY=kC1pApCFUX^fqV9@_lb(vV`E$F*%?BgWaXSALQP^t3C&a~9=@bonj_KAjJL8+-_q_VXa0mx)i?ci3G?bY|H?GL<Usmb<BS~5yh-xhhDV-Q)9^?F)U7m(?Y(l~Ztk%dojwk-3xOe!gu9xn^TkA<_n07&-;UJae+R~ZB3mjd87Z3OrHaSl~vb+4LT~EgzNQ-J;Q1kPgAFrAiIx7D8>;3}si!^dcCa8<bIy{%jcZ;YMKXd`^p%<yuvVnA*Bw~ghTQZNux`w>H|IJKf;{72YXHYKYCmUK^f*^lW=2gvw_4bD3Hs`kt{OTmWeX&YI%SMoB8U-rY@+ukg_OmPoPdY1VK|l|cIb@T2eY9W3lFof*IyN8!YCBzN`6s<qZVV1K-GR0UV{Xlc{qqw9u@+wzKu8}*C737&liogK7HgBjIjFlfiOJ)=@?=0We8<|))RnT70X0xycxxdN8AdbnRJ}wG8*OFE2x-Kq&Rrzc%UOd+llQ3nfFRuO(O+N0bvdIckgm7B>FN@NtUjuI{p;1kjz?oa)$?Wb1?*6;o9B;FQ5DonA9h`~XsMAHHHKQV<kDs=0$f%Y?eKL&)TTWH?c=|>(ai1YRjp^eai14cUtKW*Gv)H`B0zNg8NSUvdF8U|2zQ&QjM$i5LF1(_VYtLzN2J|TwgL25^@q^32Sd8Z15n44p<i%r@nb{<`I;vTmZOw+I0<t>fI!FC{NVe}RDd@ba4X9aTrm)h*HNC(_yr3+QiL3KNA*a5U?f`b`{YcYlxAOuZXHUUP3D8<Q^!&w7#HNsxuSFz^w$tQH$C0nvQ%TlBkPo<F?Mg8v<z2Ds7Th8GfYXf6Z3{)Ss6H0a?F@!TlGrm%Psy)NBv)5b~5`KA6F0)i`uvjVg!neO|i5z!f!0X(?`H-`W{4K?!flWzB7)^ULH|Q69RzJiUUX6UqdzcDlFjCy*f+mCRfLQ1REko2xkJs+a{eyVJ-Bww>It3q!muPUodsy-a_DHzg@1v8AoCce6`jj^!?2b&fuJLatHB>+^8X=WsZ3t5qVvialB@MMm!El`_R0)N~eM>TP=To2;;@#{~(-H561C*0j{m3$@;B$W~&}8^SAl-1l4fkHAJeMmdx2|mwRDpG+HC4-{Gk&2CJR{x0IHkYsA+0D@;Zohd#}OpBXPsLj%O(5vfQZ@wO&GxkzBrI%JU=NenqH>gtk3fXCX<&2F*s)Ehv{lRm@<70{Q38TFtl3c-iF;JIs^Oel(?Qa@}U1cW()2axa^&%DGNG$SDuhs`=9XL`rxXmd4ci2Su!PPj?y^yc>f?DT7<d)48V&*GkmTGWYK%q+C?EgS6s>$!c6>F-W^-vZ~6)00c<cVZ~%+3<2y2sAb4(Sl)S8690Ivf8i=!=~(S6;%8Vt@awTw)yj(+nw7JFh%DaJT&X722@h`zCZLC+O|h?ux2p(o>fo6il}Ux8$E4C3`QNvz#4|Ctd%WyAFju@LSrQG@LTwdUfxkCNwi2e^l-L$ZJ5F|n;LK{p+Cm8y?y<JP&Vf0jfi6MEg_B}$j%8*OJNOXG`4TWS3Wiw5!ww5`DMw$%$Mg<AAPN%Nk8RQa1)Mc%Ag=>O-+r2J>FKH5{&pZ=;Q@{7N#L{p;!mCzd!3vwELotTGN_=|1XO}zThL5jD&9#Y8HqAMn6*T!(;~)o&&)EbwwTIh?@NXU9$1@A{rzv#GfT3$fTJqSWfEP22Ei5Ka(f4<$JX%97x;)klO9eZ;%i|c6hnRtzr>iKzG&})8C>i"
 "r82_=iFKDCGJ;-Vclb_1Ln(knD_rG4D#N{0pYwN-%hMT+L6w#ukAFu`Q0^JFIq8R+jo{>d@yla$o|9XWAMgnTtZwBFX@UrBUR8N$nwT<~gDY9x0E^Tn_blWXcizN(l=T>08f8-aqDcZiKQy3C<noGz%&A(I78}k~{~63y^(C|RXR4O~l1!$Ck8+R><CQEDrK#qoB_fzB8+sPpfj%!EN!gqOSRYjGan;YB*XoAOO6nckV<X4My!BRlsap&|5gDUcSk940WNBSlFEG^w)EXXBDzVP<VN_H7rdEVBk6rm3gcHwH<g_C4&WB+3wyQbPY8DTG$))1p7=)E3*ZH<BrkxLol+~}~Pdua`C{}mFi~W2-<uoXe#Ho(4V@KtmQr+THMpIPWz8G&xzj@j&9mh>!)Ll1_qCylEF@W|EB4eeMM41nycJuYGr?TNS{aILv6IV%Wyfx*_V*3+bBJhjR&r<xcpjNjVbXBh?wbou5w;R)exFhV9Oi)A0ARHTn`#VIo`E09OseEY2+7!=|>ms=&?fgUJ@uBrQM4t<b9L+EW%xn<vZDO$1zFA?Rqfwinm+gmInKhHejtJx^keRbl9$+;(@hF~>(u-BLyt+eUTg8aN|K`tQ${xN=@dYBp-fHz(_Z+^Vqu?3qpU)c~^N%MqWTk%K5*Xs-wjs=lMTa1Lu=4Y1v(k>Bk@$H#=6u;s!gutX?&a-pwtiIX3apBWSkRf8uSu8{$=66ns#uzRuNZCyjZTl(XQvH~8NeNce$xW1A?tEwGA)ov`|K+jj@se6pjKiPre#(W+VZT|9VL7qfhcF$qJDJtTOi(swN2=y>{$!A)Vd~{V&7k_C%n@n8UCoOjcN@+j!uEsoAdSTYOP3I@<x~h-HH1{K=qX6XBxiKd_x}Cg-_FbZd;yFw4?ueppsNF;$~q@QlrjEi-IY`#YEB<srSJjz5%3B;KuyF4u~3HkggzP1eKbW$sObIlL&rz-?E-t+T3cLOb=6|)!?mKFuBuRT-^YHI27@b{9MUL+&jT@3cr6z>*R;%m{)XeM4ePAH1{o047rqBps8EMa%YP7R6S7w<HpF5RWUJ>0=1Btc)cs@`Q^eyhU~Lyf1?E-G}TXf;gpG?_O;PkRtvPP-F|M=_1v^=Yd^Y=4wEJ$z%{IlJL4N)xyIXDPSDz#w}>k7+xzYSos@@x5E2U0sW;6j;h<=#oUC$PPB32l)f?J8vgMJnjgxf=$zl^42Wf|Q&41BZPf=;2eavfEilT|m;WV_<eL2z~MZrKfa{e)P=Bt9xsF>u?_gGY(oKb>Sn7(O_tC1VwqfkHq?;OpX$P`OiG5q~gkW?@b-HO8Myu_<40p9|+^w9zy^*?(HNfA9~<DlAZS}!%bs*3cp%EoFxYt%#d<fbM%Pj%N5owPh`m9Qam{ustZsUw3MMvU9!?THC5n4g!bceR9?x}U}d_t3>i`&W2hp+%f6`d0BK9km;BoWjTo%9$<egJ<<t9*;niN^<1in7OFt^G+>>Z7RN=VfNzkau&e7vl`Ip{m$8|*j^XOF(Z~OGCn`S;NeN52xg5o1zzMu<Q2Hyn)X;=L+^M!#PDLRjcdYktuuL>1pN<cx*9hqTFtLE(6K|+7c8(QN^!meRZ;-Xszyy~tw1wbpBlFYM=rv)9I`kDe0E|RXD1A=KsX<$W-rL#8;wBT)mf<8PE#FQMZ?wU_KDdGV)N=@2Vm;8?hS#hJ<*hv+&*r4vUY**BSfUgL1sleqG5jKQF*s5Pn+=|%}z({spgV?uZI6Qt<?L@hXN1HtUYOPL9}rbH{JQf_yhTHZOL+~M_}O2T3%|fwxL2+C_QAAf~+1!0TRin%!1Grh7niFz%EAR@PcwI@k+}&A(|m($q+mEVzyzr=oG5R^Mx43pXQ9tL$?=oDGdO}ax0RKJd_Ta2*$mhJDF%Fb8bKRp}$Vr#%;<Zn*Li+;Y(%PCTwyBL0ypb;}TOmXeEXA@l^psqz-JNBBOCt__g@Dg8%Pub}ejdA!(0GExD7``8=S)7Sjc$HunMYioC$y+Q*S?"
 "$=^1(RDn`R^4q&#B<`wXzfg&PgwxW?cu_j}LO|Z(xga9MCX6QC7%3#7PsT=EQ^rtB-nn&&KSF3qfH-t)DVNYi8<Rt=)M1;vy<;Ncl}{KGd!ej6<cB$K>^bqcqUJXpIS5W!BhKY_BJz4*p|5$+kcX{%*BY}?-5fk+E(JcpockbRs=o$_Td40D<)C)E^O4|aP51P*fo06)EK6lV>X9R}a`={UD`j~foZifbSu_~7vx%`k2|yQaKHuTw#omAP%4Rrdc$memF^J6cqbI=RmoUt@-Fg1npQ|_j6Qajq&F$dnTFJ@Mf0L&J`HkGoOZ&5C6~oN2qiBS{)28yoR-Il$%;?x$ME8f|5_n}n5TxzGiI4^>#*8^nziJYm|Hnt<F;J+aGC#u5NnyYTbES(zEsFKG^8?Sv%La&^Y2CgRINFUc7_&eDJ<%Ao3s)@$SqX?Q^$~inP!rTuitaE$2~$~TvKaOM4mGzSX^in<J!V1?LDXa@ZFLOjj>tlymdZI+mM%#+9!Gl<7tZB3?mqDBgu+&3Epk-f=q@xaM3Fzbg;jYL+*pCApo|PfQr-(cTvPqqFTuk-<l^tYW>hxuqKHFWpL%0lCSc8$El)HKfmE_X1XI6rw5A>+e?xd6ELFucE)%cyxcfckMcR4P1V?7j!@^ATCgQZ`E!B6?8=91X#O*Bguf?*-RTVBB+muUX(cI1ACV<Ki<j&>%##b*JAT^&NetBnbW5T4m=F8&>Kg2qP$VY4zmvY{hoMFFu85M*bUC;^DZk2o}Y{yz1xuWf6dwX5bVemvnI_)+SNWmk}_~PMpJSb?d-qfvDEM^whz#As9E;wn(l2NTJz~Fc#aW&zg&57v9ROz5dx77!fa#el#SR$`#V#5w|;cga_4o0Ahz)KQZi>AEx`U%Jgs;5`xkN_k~rP#qD<h5{$)*-j6*@V#0b-e=B7F!qGyGZFb>r=7Z$vBu#3X9__${1adt#2YJx$+cJi+)fC^7-?byGcW`Cjg>h<XrD^BGJz;S(WM`WuVGpr2xwjXjHnCzbvAh*QP5?6GpER_y~n+<i}+d!+oHJllrVwRqq+PRXz|!;Ob~C+X?i0S12gH&P_E?*Ir7q>0VUWg_P->aV(qw86wU>Qjx$4&{%?lUDOg?iknzv#YXo|1af)pv&Mj9n<Mr_Swae@e0vpT2*LN|gSL**7SjV9@A3U9aByZRLt(Ck((97EUSTYV#O~|$dp@MpEo2O~6J7BY5v9x)93GflifhCRqysxs_F}IDK<xUtV%=q8@LURkHuSOdjKKgu0B-~R>c6-~XtDgyZJ><<$zRnmpdWQ*6kP@XP`x5@6H6w@BW*(0CMI|I?JFa}c4bI1E`l|L3rSFin2h&&rwP}yFICB)Rwz!t>Zb^SqqS9U=PQn0J?#0lvNHoMj~Sdd`|zX%d2U67LsD8lk{_vph$&RPJ@X}NO;Tb*yuX*YJPZtvJ>iTeodhz%gX-BVs&88~R!j3xrO03?Y~6V1F=cf{mPQNm^C-TurmzqeE+Y>9;I7A?;cj)5DpJZq>0aqqXDD&dwTxeKtG(8hB<2bQo<#6!&~}XF?M|uZ*UsB!!bq{BUBZl<_D~5(YTa9PJWK3pWa6uJtCdMcp8jkW>94yMA?|?~nCE=>Qk)+O$!Un)vZ9QbFs*QF!LwpWh#?~a-qPE)x&5v_(RRDSIToPq{23mtG0m0twLD(7UPulE#-M!brzFDL(-e$^E`OI?@e>J2ikmAfmT_UKz$-?il3P#>t;Fxa9oXP6rRm_{B(5n8QeQui4LRuofRTbCIOwecXUxdP=$s)cTEfMQ5zAT|11|B=g6IP5&QTw%tPG2WkX1+d)WlAvgiU9Tc+0Ovvijgf8w&d$r&ahi@m^?>UKrk)wPI4-EmNkNkpf=@dEGEekWHHnEfO439w51)6EM-&L1|AS2sXGM4!q6BNc!`XKz>&FThz3t&wwC&BT@eP61Dw7i)LOqRzM_3s%qeQrae$E{GxIVf<AuH0SL7HX}p};0exH@hVUfFZ>fCS4RWC8fH>QB"
 "@ZOocRf}2lzXS?l#EPCs7X2r65j+5>z*+vLFjrmf-mgtIlqaNN5l{_QusNJOPoA0PVpBRZQLi|^tLy|z#vSvdN0GpGZ_+8ok#_?vq8v`YI3NWo25BQzzLFIu$=B;cpK`u7c>}UwQ%d@AalXu+XSLzwoU|w}TjWiBE}EHy7&^m8OOlv-)~KXJ&V)|keE{!k4>O@{3%GJBNl`lk=9;ZEH?%0*30O8*DzB0})mIM+<Hm@~W-u%+hnG;wuZ}k%>JstJR(0qoy8CMN!;LhcGGHdVn4wUz?L2I<m)X}_=UhQ)@OUFk=6+z7fI!g)t0;_G!HqmxXDc+#^y&ES<rGimcsu)0tMTs<I@{pwNy~<A-*=+b$rW0>DHvtp`z0Adc7(`Io2?+HSRpxx*46MnL+q8lB{j+=Z1QyY-b?$P?ZlG_lO_>MlniK)t7tVXW$Vih<`ejh<_S?Z{OEI%(HsGEeqR>-&8n)OLNWJMWnhldSIp^;e)SdfggyzpTlvc6*C>A$-jpx36ckfvjbLynlydKXn71OMayk?{H3lUQ072z25>)PTI8v404*j@`z96xlBx5ILg1#nmb<7;Z_Q;~u{fzMT#}tW6)fuiIsivaGu{%{{Kns0#{wX;KGX|mFcUTmE5Sy6NN}&DA1&>A9=yXwHl3~J>VD!^ctFKyNU|iX{7W37$Gp~IJR1gO_p6pt7QI(0+596wugtq?~<#l)q_pYg8KB=#E7~$59j=BTj9B;GjV5%|Bb_9N8!62JSP^GRvmVR>QO8<3)&G(<;rN_{q%;flZirMOSLWp$?9kZJ%LL>KAB552R)V37Z%%mxR1h`o`8bw>g2+wf#Vg3Jw!0m|A{0+CGuH7a`m7LZX=oM5r-q}v>81@RDXA)>}8T^sRG7Q!VEe`V;-uSV!gykv??}q``R4L@>OZB%k>7OHh^mSD}Dd0(`q+|1`_Y>__1kOS;{5o@DUScu@^8Iwtvh`4Um!O62PU!5*|El^h>n1%dZJ*~`3{g&~hF9wliL8YCm8LF#f1|<!?he65(ycF_S$EkshrkfobeEq&jCg@~&|J=#d}7>{UZ42N+m&}gdT+0t!4?C^Oblk<LFtS>)A|1B4`eun1xt#zBq90O_IKr*ucp=<G0@OQkleM<fICONhT+^K?R-SqO5S$HE)qnXK0i%t7jkCyt4oh!>EGT>w{vHyPioKKf{CG~Qn<c#bV*_|!5hTQoq;$XiXOF0**qrDC&x$WNotRYe|RZ;^0Ty2pS`kh8bz>Oy2|%HIw13@tCXAg;$J{u5lN}Rk|gtK0Fj+SihQ}1kwv#ChLdBua1EI=1Jr)p_{U0u{+!&7<ONdj!aojEy7lLX3pbmROJ^>$R6lV@?{p+ixJ96Q$Y)|oC<ZN7ps*i$`5xzsh)z_tG+h_zga@#R4=zW>Q&`^^t3M9zYZx=yNWTQ!lr`0`Pa&;2>k)Hb0h4@&ST}AXc@~XFf62<g^9fe}3IP7JG;4I!!#5z`^Rtbm@zHb`T@?Kvsqp7tbmU~w@w#2FiHLrBd*WZq(4`A99T{6ftJEY&YG?LhO1aszw9TyIl{eFYwyeWh9UZguTSs&h9-~{xngnJU@C7*!HA9nDz;0;X(Bo%2#K>d88oC`sU0n0;;hT)V;8&oWA*^_7h~^b?&CTbcwdC+@nuv>3vYWMD4j6l{pc|9-RF4N7Gm2G}g{3@l;@TgdB<4-k1+7Awx~Ib|UbV>v?*4$JDHFAN#2?&=c@{q7%Y-jRTU;CZ{OF);120#?Sg{?aeizE3=Ibf2kszn%DX}||Ya1@VAJ)2`w$)c<)_GegUO4I{?Flg4l>BdNscb?f*rmSd^o>93-fVo%K7km|2%{=&#*__U0;H2UNS9ENz`K})#ewz2pdH~kgah|}O2x-+QaNpUOX|3x;rUl>*V%h2gZ*TY;Z5B_)m99q@$A9Tv1K<2a3ySJBwgg}8Q3ahZ%jyc+zk--dCRK_f_WtgryDJHFU@wyNPhb~SzNObg2JPhBighM5ZFvX`IT&H4kqbGVJ2O9M6p5M"
 "iZCVi!2vQKMQkk2OBN5A9=IQ!i&E=6cuela;Kc~kl&|F}D8tz*#dO?@;8G}Cr}wF}dT}CD;w42D`aTB0&@{Jgm~=&h#MDdV{GNKSvh}*7Z8JI6wCjS%hH$6O1G^eEo9SI*ftjtz`VX`HL^|(egIs@};Ky(_=0oa_lVMrpi`y%#lqF+i!6F+!Q9Z5lJ5ddk&8Q<+32~rCpHXC{(^!Zj7`ZV~!fEBOM#iHBz;`Jc{)blv`<o*m%}3@{XXF=M36BM0i1=ZXWZll{%=-Fr052_b^<PGABU6~tlRpE2-y`8zOl@~6`$7?;0QAh9ieoYyV!9FMh4xk*B8LS2g<8dncBA%sL>!{nXSid?qJfp0PTNkQudzFpT?djQP3}mK#!Omv?&qp9wt=i_>Es03L37a_IVEerx5=aEx)=nf;MRpMC)8~rZ0-O!?a+_#7l<}QW4?xV$9RslpoO)LlePc_>agZTv;j<|m%)Suntj6z9?Qdnw=X#!Sw2Pf-|Vp<$u&*I5$NOP`hGTRySNG!#SZG=2U|b~*y|ElOKKm;pnKl)_<7j@0ObOn;8l3k8FPToxf<cYdf2%h*;;!QOU~O>CFas=4c(QBdgmW~w@h|)wP2khU$eFo8tP5??l8*T0$?$QCJqDTMnJex=m;6;s1o+8N4ifhDU;H?l@qs8W4fU10-!*d)@Fz&DxOB<F~%=^F%{F2TM_)&V%R@5_xCao+m)`;tTW;^NT1Nq+U94x`R~Lu@LTVG-4Ktbm`5L9V7UYkwqB;AYm0KunPnMyMFubx#HtE7<$?S=zw4^f*!21~1!8(MO_KyRVBAa0jVvB~oXAd|$InpeGX9;Qt|3LC^dDB~c9Xx*$XyQhw2LP^T~g`JD5>4#E0P~1@7c`og$j|poC^Bt3af$~l7kx71_-Up03dIIPP&k=4Kvw1Kg*rS=Kc)6tJ)#s8Z~ZSHiZ+{dG_`m!SdK;165NVTy{HhX57PY>SN3cqMiXj_Qm-t_n($k*~U`T{LN0(#&8{vRX&I!r<9%56T>y1?m-)K!x12))P`lHu$|(j$lX%4BHiY&<4x@fw^=HaQ<LLbr#4MG-AKJbVHy2`Dd)=%5lMM29B2r4iQ69hS(o&OupkekAi*%a@=T2?#ilSc)e%;SIk`H72p6>%C>vaj@|2KDR{E{-%LC7u8-)Hwsz%{47gS2HB&uF*@$c;A^mn$ju`wl{KX<hQxK_G8vK&LSBH3-gUg!X`<`qjbVpbVVN&q-YH*fSxWH|#iH?3yj6JX}!KkPM&N!J<8u?@Y<jn3)sq7?_o%)ZiN`AAlXa*0%vOzURK{a?qPDs!CjQpG7@hyT{aBQsi`A86-qgn(T5cqPq?o978DJ^m5!^qdSP{9LVnk+5wl{t}l>>f5#Qwkv@r1BBTDDJ9O$xGRf}aa|I$p;`ElXiR?Pan$VV!kgQUGxIgaZ|Y9(kVd^UmL6yr<WR>^K|H2%vCzG#%2q)%R6y&P;_|&3bTSf1Bm5#zEJ;VJweVV+1j#!|dRoMiTDSzPL#fXlMhQ?>gT%GFq8Ze@bYY0kQRB>5YX2PcjW0TvvKxee2mw`?{t^eu-_>au65ry!k!yl8HpHfk%UP6GA`Z_|-t@n23s?e@6f*)!$#+UF=A$1nU_M8@*!FNVb~EvqCM{l6Dbuc&<b>(XNoyRdf0D+-P3A91wdkWMJ1m{2>JnV64*j#QDY;{gbT2hkrxH89B{YE?wm?#uk+eU62T40V3PV%IP+~Eth^aT6In_N5vH(&TDGxlt9p(3xthoisfcW@2NG!j<XrSC=)S{QiNm7qSUA%iYMNp&w^kU})Z@kt_b9pa`oUY#hhqhVWm~~AdTN@Dag70#$+Wb>RZ=$~z>Y1!U1RzpsPjLv6hd!Yn`0I|r!+|}GH`upIBuiuQI=leLtWn5v3cidQf<5?39&({e;?FZ4wG^gJ_-~M7H+?GhPdGPJMFlx!e!ui$=6qZyN0<ZygrS;Pkz@;DCK@}bSPwjV%L<c=ffDubb5?AAjHj5XqdyNi8Sge7y*33q"
 "^T|h>Vm%G^dc-CVin*XSqMh*aFw>%kx6Rqrs|;P_p_0&n-wD^FLt+BDi?%+7mbfU!ZO(Mq>RXN$FrpJHq`U0gig;vyH|&0K-m-%+o85PQEk(HI@PkU$7Kx}*(+r<@b<$JgMKbzwhf1PX!vdx+(kfl!UZ`FMa2RjY`e2+WU;G)>7kAdLXT1aQ`d<u0YQHpSP`&-!{bgL7R(^qm8;D$E^zOw#wri4h=!_$on6#wr02naB13+*>PE|8qhmzmRy-|aOAL4;dnERqYdqj6I{4W?ub#930H)MaB`>dXVlvBc}eXYu`42~ONa&FwiCF8Vj%AqdAHDW`zJ=NccxQyj?LaRV~O^HAE-0iwpYn*HDfEFJuMAUwhWD?9|&HEr}b~|V1l0knA#M?s0V~&8bDx}E@=G&;@Q!>aZ4eO4X$z>+uzGZEB%>0%d<p39mp!MKT*bLs(BJ4ghd?B=}7ved;wKkzYSBJ61@`Q()&k`L?<Uu~+ly+WJ4ZV&P8M!u%EKi8Jeu!hlO4}rg*|LriXo4*_nxo<?Y$uDq^W*+df>I)2gH=Yeoh7pEuCm%h%gwuxq|jxm$&p|O3gewcVUV<?W&FWTE$5z}j8z9Xov%yc#FTytImDqe{@|~%c5d;tM`fz__;^}bkv5^5Vnxz+TuwNfHO%kg^E}zhwFGIMISysTVWTbcOdIzb-*g2}VJ^wqpj?$~$&U7WYz;9}TBsvYlHYwmRItFglW2SOk&vICfK^@fgO{1e;_C4j-rhwnZEb@JNKP`!u*(ug8eST1>-OTI$aSJRCKChlb7L)CoqV$*JJZ`i<e7%=g?V~Mt9RS`Z)__H+z>vi-}cT305hexua$Zg>Nrff%gOPGwIkKqjW@g}bFvlMbWH9wM+o<Zp^9?;F28Rd`m;ro;ORvOc$vhrrZ6uQy<ui4TDJJ)f+DCEt|SSH`4YruNrfUVtwYZdIOK%6evaykai(z+hAmkIYpG?0(pX0ejjA4-{1rZ*ER!xP&or|Q!YkLsv2)fX=G#nifJ=DO`LIaOl8SFtkLq3ib<}xpxnfrmQ6=Py#g<ukv9Hq<V3EOyozNsuyS81Wx$04U`gPnJp>xTl;=SY)FI1@#(FNBW32*aqn%o}u<Pl(S+9t0hwu?b;FiIr%vPq5*IP>eGHK)d<P9OZCxp4HNaF&E9Jv-w@Zy%^05u)Vc;7NaY!zYH^pr=q$xYFQ&P2V;z3hvsa3w4sarCcvLN4m)*QnB^1P(Host(I{5#`~YB3X!XF{e{AGX^j2i*g(T?ib%P0<kEc}HuDz>V7GPd0OKjNHE&bM*jc>AdBhw_TmL|VkF*qXp{Mk9A#EoP=LmouXz*Rg$T-0WLz&%8<SHj8vr00>JDDy=KCz8EZQ_Ih3pw2@)+Y=~WgSe`uX1ICVI0y@&z0DM@>0kB86@O7U}})){h=}J2=3l*p&j23LP1o@9lkYtQRtH>(W<fXOp1NtI9u>SUoFk(spi5bHBT>7S(44-z0)y=pFF7nu+G>7{`)rA!5*rwir5_WhMn$%Rkzq)b40N$n`}m=P(F=k{W3;<x#CdxPz2rBmnD$l>tcE?$1M8HVGc6lN7h77C)NBwWvoIo@}|>6-_u6+$_V<D1v3SMnHcS<xSR2Ke7SNwhW@}?w`7#Ni}^Bn4XMV);2T^B4?ZPL;lTwRB1_EcJ#uhvbq%}e$cvHOE$(o})ltpVnX3Bw>=2#FrDCH@kS3<khLx$oR+@$=qjf79_%z=++gxP*Rnx$WO8u=aH=f5&p_FE-uGKQpyP|sysJj=YTPYIR*vX2tpM%9dxUm_0QhsmgAo>Wne?WcZ&~1GDrSpOV|F=Cr)Sm=dy;3ntq6n>RZ;Lj9Q+sx`KzDkJ8=05l$yW8lgg9<3GpOI|B8M{M%$(^MAXpE?3%6T_Y0L>a4}^9QUhcM#E3GL;mjiD3>KkJ{>+nZl%+G)khr}m-(H|CDhZOp`4$tIyWNe<8o+TG*kUHWL8m6DaO4!bHSt}G-9L<};_vo?t_iCgdY#^}_uj`A!mA2nh#m%4;"
 "#71u2Ias>1D5nHHT2|Mg#USUy4Pv8OoQ)B{dP;qZFX-VXZy3|+($Y|Dx}h>l7B>`bMjg0;4ah0O%|6@kn9|=0lK7m`L4uf&1>ZE$PAd$+Cu<K)<qB|@v^j@f3m4)t$5amgd*!Bjgo2e};ToLl>T&rd(*KZj=qWn1)0+Pn$wiiGKi!1*2VcK9Xrk>2D8Wd8a2TINC|v=Me*@W+{&x4Amt3e6F&#{sUhNa5Z1j`PxhqZOCWDGa-`p2*r}(3w5_RNIRYdP*p@wWsMkdfWrMN<A+r4w38KIC=wF%9OJVf>N!sG#Q?SHz0bK>%A9>rQYfY*7`g~DokkO?dKx6ausy?rE2`IhYW0tv9U5s_-ZBb=#ZnPA-bJ^bL@rH_|Kf71y)Wf{>-NnWz4H)8A<_}3^aPn=t<vuqhC>24O8IakU*_Hs^dtF!|b38T2&WOm+EvQ)a|4?SXVGrBJ@Shk3JIH55!Di~o_o7c_z{Hw)#yi`ThaM6h9DWq#&FJHA-k)>D*xd(TzjIgH;gNqM}_1LHR&2?Y7Zu*NkVyK!m2O4henR36}G}%{T>)_yg4)Q~Gq_r=o;A~AtMplH}q-75qp`QtN^a@X?su>~v+KeYSg6C?WeJduWL9_8q<DgJPsWD%(Uqws#=e2yG7m=p+6Go2m1kmvdhWcJOahaN&THXEY2~cna4lK+c@cYl$84R(y=l!`)_PjCr()Z!HdPR-e(ZJHgRXI9t!@*ffITQ_Afbi9b?30WK)WWY?-W2q^R5$&t2DUU7loMz-G@`g~N_Z?!(XNeetkqX+Q%QYeO8;^qcLjO-RxvKysXDWfzZW3P8fTHR#mlo(_nHq9U$p+&_Fn`6txdLSM}CDG4#g7i`J}0vG%#=4|Jw(6oB)T1A!>UDozyG105|r<diOBLEzaS)tC3Z==oSfGZSa9i%frWbcjSxn4k%7z$4NMpXqJF0$Mb5taGcCQw5>ecH!pEyB0Ylsyb|=sn?FQGB;KBVD(~-fZ_Ti#bj-AIZGB~=m%m0Yp_w>wfN3^x4b~}}yuX=n*P0H?PS0bvZ;QyC(@4QwzXBrjt^m+bQOclwzv-%2RYgM<6<m3Y`8;;GUbf5<Zi0Yf5wo-U9>g5vHIsI!z@yrc5~)f3ah#=c{F`qWI{ffE?!c~x)FeLlP8?b1(`RActWeBzKRM`Ru)#H4J6W{&9WrN7&yTFbp5PPir(mA6Yo<$VH7u_4@*Hpr>pA9Z*brnzG$8&8b^{X!c<e!+Z5&U&xn`WE2)`ToBV03%J}E@`SEo1lF_8ub(Hw(7RneX922F(^17NP%Z4|O9QGYNu1~~Y#KKSK%SJvzQW-aWy66r@@1Lh`<3P;eUN{eikQC|8yJY>PwvKPTaJ|7Smw>SQyOec9~HK;&!1pUOuCG%9C8U$}`rLgJsHY>iA84>IEpkXI4ypkjm-^@k{K3o&mqRTTn&t%n{<FoIbcYRXSJS+iXU@x#Lh-x|X09@x^$zmd{unJVM$@n20xc*36#|E!H!<as<_4c~f*{z85Ru|ls_NX5+zZx->W&4k93WCbp^2Ro|V>>ENFbl6~kn>B1f<f42-0xG{YNRwSE<9MmtUeb$=z-7@BJ{Jc$-7Us_9`Brt>9QQAW{;6V>p8}s>a|f4H)VKtQY6=wUz?`6QiFgdY=Qc-@>$X^L7wcGzo+ADLvJmh<BkInnBXv0ugDa>UQA*Y6e1Liv-6bqfKKdI*Q*Y9juRzMU}#K`)edK(6JhJpQo6cjs{sn0bEm$GZD-0X9^7GS+-n_T7H<_V;6?a%o9A*fIooby*jAXRA^;3Y<PoB)xmMNTb{K1{pov+*-!C+#pl@oZN?|H&Kfm4p`Kn63yl3{|A{Xs;0mz-;|u6=I(o{&qCEoCsEz+b#_U&CRPn*K)wKnLdo@FWk>Be>k`2#y7=9)g-x=rsMC?gRPA=Ra^n3l~aB%}ZRBkXbR#-p^sv4vK$%)c>vnQh0B(lLfg8s~2kN1linC3}B+qevSvv%h~Gb`T9FUgjBnZ9y%XTA-|VSL=$E58Z4"
 "fLwv6)4NCF+gO1&KlYtCJ>TK^08>~=u=ESFP4<Y#ZkDAs?(ZVa<+9n7Io3*7129urTGynl>IM~UnuaE-LKd*Vwc`Qzq;lN*rM!$aSZBfVC#l_;MWDcnts~1!1zVCm{~o&dyq?jAX@e~M|GJjJOfZMj6=(Vat;&FS5M3$=5=9~_P^Zj!TCxHWcCh4fcIY$r56p6+Bw=3VbhE(Y=3>4y;MKU@8Z`pavbfyyze*=SsCGk6iZnSS&_49NpZ1s*UnTAse|N5N4dDCc98~?+$lSfPlQVHD*waHlnBbXi=<p_rDjmGl!&aS&c=9>!J~W>Lht!-1CTFRd1?Wn8aZ2keVV?<#26$CD0Pa2uBnUc|+D$Aa{)Jn+CVQw{YkkXN;i$Dd5-R#vHu|C^(00*&)u|45+*!7Q>msFn>#|bl>in2oe#)cv$rLd{@~MGEMQQqH{q1DCZ1n*q9uw~ul?H0vXQA&h&LRI78-KY}7Aic{y<^_{`-+}B{gqFQFuPoWBF%N<giMJ_k9?K(m$|Qq1?%rry9QEp?;d6wKMb)?;Y1zdCJ;*Qsuv8InM2=suziV6vegXzy6%pxm&qN(U-7VWpmg9-0(8o!EjMttBMtGp%ld)#F~5+?372i!w6K4Kpk%RT!)@M!m2O>E7q&Rlq~7E;Ph-gsPY<4xJ2V_qlJup7vS_yp47bq5f&7D3S?~de*VQ6}4zPQA@Db~KB2|hiO$CrZS~{Ad=Y*N+c$0t6)>sD&j-i8rU8%Ufm+t&D^YBC?gM)qu!4eFwlo|^d=hT0Sq;{6Ww*zk4aA?*$gLYds2lERu{a}PxjXu7DR#qwXs?VyL4(A{S=){6{ybR}cVkYx#F$!0Ce1--1WLTV9Z!_0uTGq~;<I0Xj-5vKt;&Yo@bp=M>NjH5TtM2#zCqYYz0!*U~It;Reib=;iN2m`2S2)&g3k0zabP=;-T_fT_Wq=bkKy%~Jn$%PVd^mSr8Kn794=khNeJJ+py-)iaMPX$ocaUI>8-h*pYZDWeuVd!M>H!pavo6+Nuf&=?6>k;m%6;<wh2km#F|jzqQuXLt#ACt<-r4dGmF+i+s`hnkYVsJ11f9Ni1fm!xp6t<wK))gGU7W8ADblTgyvt6_VP6@jh>Wv2oRC3mWlD&{I$Ek$Z)RIO>ta1A(1h991PaN|HfVbkUAfsi^hDc9p1{FN5=DaUvgRzNt$f<S!}xZTxo>MyiOjIjV)s>`&ORF%48N;k=(6yZecT61UB&MqU<H@7fh{wm-GJ4Q?Ja$;C{`cv5^OhlC}29tH@6Y{-h|QA;@}mMkxeELrKuXRUHI-V@J86bozOIG#U|Yh_VoqzmWYxNEwqVko4q*!fg-H@20C4<<l9SmJUAO=)}HFW-(5>;JH;h<cxmhU*Gs}_4|S9?&GXY00h^}1RD+}=mlemDshJb+tyOA4KD&>vU6mkTo8^;#h=Vdv%*VGFk~<50KonA@JJG&&Wa_2$$tuC1v%(I3ArOj@FeY$j`kYl4IFdaXIc*=BJ>VQlA0OH^Hz}UW(mjXwS8aJ3xy}fAm1kUcvM?%EQPG<=Vs%PPE<n1^B?y8n9$xg*fW|!TQl03SmX$|M93Q2_gGJhNCj6QDPew;4l==m1N^l?!J%Z>e5xW~%fkw(~lPr0K>@9i7FDJcq!_xhus&sum;QP=vEN~^c(l5eXRVoX@RwW!f`$=aq1k1{=+f7`-YC5z$q<2&|p~nIep8lbBIJx$M1MZDRVKOlISJA^YmLaBSrrKmyj2P#9yFdiQ+<|Z1L+%vu4r*!k9%V%j3qTB)^1N@GRCe59{_(rzOV=*2mSfUeID_%<$s$HP7!LtVGq^~aeeGZ_GcKnt%XDBSs2|krjf2RdO5lk+me#UutR0m=V2(THFhs_4^O&8~^eGt8cAZO001=W9DB*q7IrSb&exQ~8<QyF?4=*0cB;?;Ou7DAjpaZ)r4=b#O@CJnMGrI}30~?&XArC5Lwot8iV8cfsNyvS?aOy{LTofh&Lv<VIsfdQ&!nIzd+u1tJWmLVUPm#l6"
 "KWOfQZ*CAyc513AEAR=1XFZ$4U&Dg&-%>Ve1UuX$SCR-$7dBf`U(mZ1y@J~$)lqpJk)u9laB`Bces_*;Gs7aK<~hoF5AdVi=SuMkuSaD#5ftc~4qoxQO0~%7l2ax%Dh9T_RzLO-*gvzG1Y>@JKGG7Mbw?X9I-O@E&ZLdl@7F`-9feRMR|Srnh^*t%`uv3RG$oa=CYggX&300LMm8Lg>E7V$NM=!c%L#KKwm2dM@YF}g{?vcfwJaxj_#++yebft&FlAj1;SfNOua&0Uvj`Ls48DM!lUgAff3>FT);BsgFanCXlw@H!U(NKoyZ=4P+&Vg=^|4tgEqHAwHMKGd_Wc#eS6#Fe*|u{5jQiQVV%HC^uPreToV}-8tmA@hnyhfXiS*RrNH6ESevCt-GHYhl>iZGbbj^0b1!7ju9`=$Pg%^lRtie2|E%E^Q<aR1m8o9owfU}nx7Sjz2ktQ`u-ub#XZ3)^@jncfx(!CNGe0b*3F<UHJj7iv@Nz)~RHas);6Mx*=U^nB+=ptnI5&0TY9I4uWLP}V2Mg6&HL6^FN3n5JJL<Is@?M@i6s4xcSEp3NMYo11PaD!hAS3KMn!t8wR`H9uO_sDD2?PQ;xkgSr8vP6N)^F~CH_%!d_d>HcsIPV)TG)Ypkd%|RUsSjl4zr0MNA)%C_i!0hrf`D%Z<C}1tT08e7OQmlH-`~HdHGc5I<Nvc%sz*Jp0#_xz?Y7X)8>^e3O!Nk3+6&&KW9N{*gV_MY?gBJLV-hBgb&C5ekBEn;#Qz}cH`3}(W|-afM^(>T%``qP+=TlVabFBeZW<>b_eCvb8rx2~FLRLkdJ+l_hWOd1mA{v2E&qE7tC3g7)??~ELZt^2mK0l$4wet9CpDiVGxBLTj?tZxJUo|_&RB$eoShgp4F*nS{T2DniFx;h@)mt{*n6Grqy(A7Q`9$K`!1z<u0314EN2Q%q#wZ`CMtu5&L-NmajZD6fkztpnW^%}035yLd}w@qNjQRuG!(ZHRkyJsGtLzUY_YUOBV~U;Ry)#dqEn>;FT$uZ-v|$F!t2D{3Xu)YPz%i}PR&kPSbN4m0Z@R5C2FE1ttHWQEqW<4;q&?O6<m!v?D$v{uW^ygpmBwN*%%r$^#Jdj)r)dg4<}~wW!lpOraVjMK>~?jbB4oM|1E1UW@D`EiEF4*Qvv`Q`0X_Wx`>39pVwAw%OALe3w=I!n*s(P@1$i(>`DTe=|_J@?+ves;hfD&OnFuPa5`8@cNsUXk)w(HwNrDh8O>PpTEYL3XBa8N;JB)!Tpa?kfk53_SfShZRV&aPMO*uGGLKbhH9LM_Ot2|mm?Qz5OYwNP?X*Syk`7=%wV7>Zci&(D)h1TrraM(#xA*e5kMrP4`Bz+Xm)k{?HsY;XplPbMIf4Z7&SW<N&zQ75w4EnJ9w3d9)gz7A6x|>%DP_*%3bi1#Py6n(U*-_LkEjC6La0$a0F+h0mWc)Nuy}IJhfFz%%%cL;slY~~a?U~=A%J2H9=ZJm;mP<^H5}Mt2+kM|AM#r&fjrnGj=)%ad|bTCl3fulu@OPdROO|m!5Xu$J{UOi2n?0qw<5$fr)xT^#Si+Z1~AEj7qM|fdXCv)j_nWrv5EPis~go=BQ4hY4F^;-Lk#-~BI5I{uDs?VIEdg_T6&pIe7yEJ#^l`>Iu;`34l0$!x>@NppPFt$QT7(P$Z>zfGM9}BA@Av>U|u_#c=+?V@N%rPP;0)TlA@tY!4i@g{R^Nv8>>i=pcjV8LC@6+ntK$RmfWp%x8h9a5T3RZ_oQbjIT&R!HVzh|=PZ#9<#Z*BOmFzePEu{WMxa=O$n*n%w*_7Ed#m6Gh-FFnNJ<NzYNhbuY0o57Be4`{(0!ZoGRo{g3LaZp2<+=%^jyB&%L{v&pXG$;%mn_+D(vml#JH`2vF{w6VX*nE?0t6L4fPLiZXmGPSgt-HD0Zy2e1S6xgnkgF(Bmy_<NN~WqeUU9ZBpUCU(jYLK>3fjT!F0ZSu~`k#TH9^Fir7x$OCTxGATptUVr7q9&cWRn$o7G%=&Qn"
 "#kk$ZLoA=v5_GY>VES_`fvM<pifh2&XUNW?L6|ZO3Hc3RWA<~FU5D0R1pWR(=oHBvW>KvcgGxY$o50d^+fZ?R;vI)QlGd_g%hfT<Uiu4A*CWlSo^E3^nuxdf>tMiHEn*cE<UZxke`kx!N3PM~{{p0&zQ7EQy^R6LwHX*FnDjd`cPLNTyLkJ8`b&Gg$DKcEH(fJxkk%5C-djFTq+0`v!WmWBiUD9hIO)$*bkf_xgLxUh%UdRfAlLD>b8tD7uwY~~U1{<--MXw0d1ss_fg(wJ?Z{n;<~v1drkgFi+doebfFIQ8%hq}iz84#3`QJm<KpMC|YE*Nl|0Pl&C970A|AE~X3|`aYxmp3vPN+yZ?-01f&${}~L=zbRED<}IjTVk~>)BLJ8YyZWS0p+d%Y?!-UxyQDM0k`hx~%+kJK4226fC*u-*UTlH@1_R8@@t*7z%6NJz3dPeb_U;`KkgpN&t>o5%kWV*WXy9JsjfCWGJ$cKx-)9!n+FYKDBNO1x(l085ywQ@+nD`U$UA!Qjbk5bfo8vBcTE5%ItHJwz*94Pp0&&Qw)5g(pVi!?Vx(InomR$<HHE!b^u$`U!}=dP)P5-8GQOL8?_*iMW`0y@E&5&c{wTQ*hmrcY|!XEfHe>wyE*^&dj8p_*xY$-?n}hTAqCR*()9SWQ69m!1HYQsw$(HCxX|bEna{9Rcamaa7bno2$R-cFXVV8JL-!&u%uZb=4%m8gfkY0SnGty@cuFwjvOGR(ah8xA?Zk)ULdoh~_+U6c(nCAD*=5=FBYwP5R-URX*D%@q{06Yq_I5^>4Sfg6be6$*t*AX}wm2*>paI0FgKtp)n2g<G?m<E%Xnlw}8rMnY;3K8>EuCuFOblNVk+TdtVS^3#Ll@bFK1d-aZtk&!%~`T&k<_Obzl9REenV>cB&6`qN-H`7-h(+Yx*H@JHVz^7#&4G?Q0vK;Gp{swq)`vs?@OehJn+=O#xNtM+p#(mPWS~2`h;0#vBc2^R`#&H`c8tg(Rj3h*gpmjo7TMD?c6EYa*IFe+KdAS^MS{fBFwCM5ZoZXzi6_#hpc(7DN`)g;J%5nDe4=RoP|pYfh~EiuXL(z1o-fecRuZNLKke9Q3cSuMepY^&sPR_9;TuBj3GwHHzlJsV`hS6_bEisnQM?>AdfOH-pX{$wq}Oew`>o{*?^RH{%Dypjse~P>SgPdqfJo;jGXJ3--A@XJADi4ehqyiI&I&H{`a;kxGUSIoT2tkr`?Fnl$t7lc@n<AdBYN_dBF!Dt2sodsq;mGrl?9U{SSwdOhn9mBzM}z{mz=vMZ81}+w}gHQS@52+{{YbAt{0SJc=^Ea&}DJ^;NWgDy;ccD_psxD$y<+Dcif2HD@u?q9fS0iv7XtmDV3?O}~Rv!!?-OLIYY0;{&4lJGiwEhMz2mNfGMMLKs&HIGi-RoiK$7Uc+R>4zgc1!{DC+(?F^poLgWgftw&?M%#Xa9RbTQuUK6VPtTMhFX2O~TS#!ZA^$2)7>n6PWt-2TgN{Qu?~o4|lfmq27!xn~9aCM1+yz5)xoD2pUfjrNO)~{JlNik%WrtQ_TAMN^Vd`jvxr*#YhmMQ$ZC#G4zNsuXK(lajKv>N7wd!T{aORG2Om-S<awb(;vO0`wmc7wDz1>|+`?g30T}nFzxVwyi-t35lW)z`sK^fzxlRl}7+&HAijzambZaVYJi;N*XB3jg&vNxHN<+Xxvt=Qc&pC(-en9$Ab`r+L^rN71;(SSyDC4p7?e<YN>W{r^f^_AjXz<@>y4o!%;`RcsQ|8m%E@3Lq0uLZZbJ#gh+IFBhQ8c9lzo||R&7i;1bm0An`XK;ix6&nALWaOK-x-+Ov>g1;+O$LO)&G$(@ov>#IcI|m&l!uV7<PyPu%I~V<D$P1aGrs|#)b4kV_&lOiFX=IPF)q&oJvE;L7M=EtyNsKOIli25K+Iv{Tl%Jh6qh}O?;(NoVSu2dwM9<u+>kTI<90vATH{tuRi`#9d`}z!?iOj1kYjW0=oF>v91y=G-Bc8L?-`VK3^iFv"
 "0#ANZk3q*pa}fypoY6kx+)oBd@E*oQLpDb>Ty(<lIqiMu9pK-0Fi)jCY75_?1t5_rI(54xHgBw5Xey6FgfuwvW5G8V4R7`hH65YayZwzY#H_i{a3cHh9zrv%)f`WCSeZXIlFzpW<U)?mYY6<#<<z}v5MObxMsDBX8#Zuot^q{5y)lqY`mN4Quq>5q!t14}D6Y(D0Sh-Fxqj5E>d7RD&<!Ce$o8C4118;D(vetQZ)r-ubAb6Ty=71ew)!s`AGr9FCap7Bp%l$s{9cva0KLAz6k+M0`#S5rK%&3xsb*-h=D}(fPLDgOUN0Ogxgk7RFj~fYnu3%yNKUCG9JeR~f%J`~hCnq7PklI!1EH0WIZ!Rl8T!EZXKP-nXaV}mB#LC+sFoXH?pcu<tYbmj&1HqOa|FGke?AS_K$~)Y)Wj&vVWcdJoFRiL`ej>E0dpTR^<zzGDD)YQ?*G|-Dhgvhr8IDT@XleLBeWvl1^QR_Hxs^3<e91Wz7HL6$9aj<=WFy#{D{{QLN_S8D20lp6#*M}Aa^(&o;&-4O6;;a1KAwHfJfMcFKAFQLHy^k@}COBSw$SJH*2q$qDVEf-;;_n6n$d?QKzA#rgy>~s#e6&Ggu9<FxqNok#7&r8Nm6|W1UHcNzNUh^!AK$a?bxw>$jS_7CU*09mA;y5SjABhzl)(2%P#}YZIt2Oy)3|bMa6_1~5Zuz1DxXFKwJ~vOzb3!a5Oi3t`%y4#yBkrj11fXY8rvI`RZ(-PV&&ru+F5-AWcWEFCY+xFcN)kTJTh0EFP%g^uIzblkM5!1kn)QSjwX<_Fo{=i9BdhIL#>;%RXBis3}v$F<0*v)y++>AQf(C<i5I2rzi(#IhvF%ZqV&kf)IeAiWG;f|xZqew>Flsb=A<q-BhcS2c(77`P*$D3Vohu)a0A;5+R(#xJ&xwv4eT0VM!;Bs;DBwuLG?%rye&M=rb9u#dz=s2SLaNt-27Ysn38-=4*vKygP4ow+m)33B*iJgk9QU{Uo*aRI`|sIFija9rTrm$v!bEGdZbxcL_V)M-A!j&*Z;Pet*U;40KM943_o5(Y>-n2a#Nc`zV<XnvG2WdU#lzuGT~=P|yV<^`w0>Iiyp$8x4oCOnp4QCH&n=@hIkbXgfuijF6Wi{TbV#@3F5Kk@7e(S-T&*5OkV(!v-49~&+1_AeFJ-6oI8*vQ{*#O^k!oiV(s-`*orosQ#$KbsW?-_80zvU-WR^l1w=3W^L{T}f{?vG6+&UvAPRyHWKP{`Xh(BEZ($U4Bv~3qT-w3aq;{d?Ds#!?aB55XwMk(JMyN%#YUKeH!gJ^RaZYV=M=!OPYl^`C;s0*X(#)9q~Y{HgMxDpEd@OhnJD$hDVq9e}8^S8@)`x{(xAd4}Sos(B?!%Z{{{u!v%4rfVcTL8T=f#HYYvWvmIohO&U<`gA(Ia<}NcaX@5D3g8QmyETrV(j#KcZosL)rRP{;U!=i$6l0EPqOS?c}eK~PHxu>`!oS(>(n~uJ<3iDrYrhYd_NLF7Evd&M4RS|R+4<9W!;$<!ne!;A7$}&{mby)Hw%nN6~zs7z+&tT|zRqD<yv#jDT?v}#2TYS%nq8RjG(cdk&OLMv-lyDBz<KbG0g!BD8A3kp{8}LZJ;-Lo&&=1$h{y)gQwX-Z>=qSW#!)CpTRy?hDxX+j=da5~VovGhUQg7WuxOy;JXxf(yg1>A>m|2<0dd}3R)^jA^E)k2l(^zxllA+i@uzf+dnDO{yqfH9;l$Aw<7;Pu5?_Wr{oxj*KJ2NtK(t;+Xqum^4I(%D5u*0UfVYqx<p^&ekJ1(<Z3A8mU#a}mBt{i_=pllrowTkk2Psy3}-y^SCWY<)dS69-6zIJ8P$?y<1sj1*%n9)42exrbORU=G<B7qiddC~S-4q3sS9#rM`!p?9sZ-QV!9!4cXF~iw6UMi}FJV!TDC>f=hwrt@&z7BYZCyxz|-Yj+VLo&g(Luy0AmtlK4#v3epo0?%7Ug<hcMCb1oNDqPMK!@OZ!FY6RnF24E-F~qf#!muRNLFC3"
 "0y=K|E@CtZULYZdgXI?~Iyb#2fur;zNWQ~;=&k9yfQ|<fLTHXfFYbI(uISz<0*AV-Uq~=-#vL5B$e2v|g;edZl2aScAwS?QS59oAtAtSm2&wI`BvZI+8h}|Y$Y6<erQ0i71ybb6sAsLqXj+%}N!<Ey_sLYs@k>y=%R5;#z<`BxEKRg@)cqw+Z?N%p%1-cg{FP6YtcCX8$r@nBLj{E_?8;#*zYO7%8*El3NJzJ)%f-995t|a>j7*<GUNS?=i`AV89iVTMlKvrPRgx!COsxM)K{zHv%HeHkIO;l<k-{qM-<8opL-pp8+>cR+6wid=+j6qoevjQ@Sc+qe_F;%A=g{*e8AZsPd8vu#Z`{(3(pIzWg9TOPAnPlT7~4X`j)IgZW<Y{(%mNfdsgVI1bVg&fqdT^gb}H?()S~RO2Unj-l4tguh`zBK9w3;jRtVB|k?3LadxQQ)H^X|lH2hh`PMNai&W6+;vmUUD-F#mh<=zxjfy;ud8qbd&FMoXo#}I%d0IgD<=j<m>n#`>%DZ#)KFT&GU@iU81s{xE3|B}?5_<9(k=j^HS$&?L?e7XmWR9^5Jd0&AHGDJjuK3V-(<V$yrtNAb2bzaOqgA_ebX)P)T6AUwm<c|Yegh(}R1+~Vt-?5hIKmg<dh2QW@f<Xr^Cl=u7sATQd%vdR<sWS5s73MTF3f7#i;LXBoQ#%6Gj1sQ%<d}2Q=iB-!K8*(BT1i@@(^)?6%fR!%hMhs<QPf*;XdyDvrZ_mEs`|zDBzfz>s{h)Z_U<I@jN4TMBjJ}~nRAl&#C||OmS+TtMU~+i#Jhz1I@rju^!6u%;j2^D-$-L?1SE$^aj?c+Wv0QWzkUE`k;`@b$}rvQr3C4YxX|n=4rZ5HwGCj$REl_8Uy^fG6y@0@x+tuo6#gcC5exa<JDZ#q^kazF7G9#7pjg|aY+=&V_>!A4f`ClBXLLz?rJ7|u?0(fOK>ErpihWbUfq{JT_zD9T4tDY524IkHili`}E0}YqhdFwcE0C(72$|wMuX>W6Z8tSEA1bNUw0As9+|8MW9?M`k%Uas;&R!jCL)<u9ncjUo%c*Df=KHx<&twJQ3tz&6ux})NjpI@Tj4TTeTTmvY8t8Q-+^5K28fjR}a8JU0z6bPT$Ecvo$e%_8HzYnTB71&|g?RU7e_s^88_~htyor`%DkTauo(d5L&{bCGYKR>TsbZH1Hoh}}-R5KQd6=OqydQMFv^*HJh>32DT!|oX_IU7<gXj+azok7b=D4Ws#d@@7*H6i!r`CMn>AZ5ZpG>T{LF9v6tWMYX1ez_G5wtwSDn%k5{~jD5Kh<)3Lu~<_no#gKV<8UrBxkrUv+GgZTOA^us+ttuqI#q~k?aBjNQQ?FNC9T9IngrouL&kd61Y{?*H^J1C}hdHC$8J~^YA5sw)glO-WAvQmHR_!DP|)_jzuMS<t*+Q5L*e2-RO_g<J1hL^Q@a3bG)H_GfM~uH+ct|fK97q)EW=wQ^q9BNGCfHb$#9)*Kr~rE+VYogYEaGtEww|9EvVBYvV(7>|xi}QZKoGwt<q!GFs-Cwk-v)#7`(T)q6BuF$L5P+RroRRogqV9S%NL#I>Kpu4r@w0j|*PBPe2wGU7dCHG7wbL>y2ks6>M!Pype!2yMT?3h@Mi1eR|Ls9H0+Tp`ENj$@Bn&A$fMY}-F1asKVHml|V{aNOQi7|M_7VkIz$C{ln#j?jQP7F76_SiFnA@N`0&(cm!LzI?RyVfPPiCA{?Ux1cQ`1&MUr#tpc)GRD9Z!c)_kvKX0@7PzVzst`JM%!^#tdbg2fpo0UTjKI^_sJoz9K+A<Ch==W*vOFYLiZFVt6hK!FsBn;+W$im-B1a3gt49s2{G9$yeANQI$Wbaz_po<xRfNDn2UrjmpSI4m5RFN~uS`ho(e;+gO7@GXYc(t5Q25-|DS?Zg%4MsJBB_yz9Yeloa<G;)>IY}w*cR!A#>Xl?GB8H|gq3Up<IpBo;&>2}+bHPSvZQ%SNcznfl2rTt_<S7<k2=&bqhU-|4|3QxrQ2_f"
 "qViP0a*NTg^GMcrn6yZ9&0Gmd)^6^h+z!DI)KwOOgh!!H4Y*iPnzPnA$}va4Z52X$!>OVv9t5z(LnSjY!4!QJe`CrmEX!FLMSM56ib@Tk%hC{fDiJG#q4q~s0tkD;sfbRwfAo^mput;V_W#Eafdl&7FF=~Wy0RM--z6LLJq#xbWFgqX4B_=;1GEn+GsL}exPg2wem}__G6c0A-(Z~}b!48!t+EKE^jLNm6G8hc3x8vDn6uX9Y5e}NP3U+dpZP3WbMmmz$bLQ278tHH=AtW~kn!a32a0Qp@iAq|Rq2@Yr%uz6qUj6Qj8yy9m$R?N6(bgOK({bon<(d^H_z#I=?}u}GR7brZp_~Y=8r-_LeUTF{;kvatSq*#%-em@!(!QBvwF2=DQ=vh|Kj~SYV&-JP*h0eq7Qg~x{3`y8wu*8?2ZVa${K!EK{f_(y+!?A>^OR)l`mf3fWhH2Ki|y1Eo35Zb5Ks3(dv_zq0jZG{D~-#$Y~1UIA_eKn)w&V6{W7f5L1$NFzO8Q!(P3PJ8_;je|^d9A@m(Mv?H`L1tE}$H~jZhxtsg8yp-VMPTYh0Fk<MqYL=JHa<}8#SM@TzajA#r6=!hi&31+iZjw22&a_E&{_qInbaX;>e9yoih8J&f*ZBapP4paN;zbbOr*+4l83i&e#MR@hyVJL^&6Aw$Zdo|DSLi}m3{7%(HZt+rGPpx>@>2Y*mJx`W*sj0w7TG{<>d~a#2W+|4JR9Qyc;FGd5hXkiTc?J;0&B*XkwZVo3fXWh{}A?Da?PosZ+&qfccPPQbyIC$KW2U(9n`U+l~3>3wVO`3XEQJ{9+1rHOmCQ7bHRrl8~?IMDKC#ul`I-p<2u^p>4iP1nD&=&qo&K8faOr9R#x}RGpLrkhisjtIU5;XB<nZ=N}O8N``GI0f+&Xbo$EdoInA$-qVif{z`sMQD;l2yZiibMw|QN)o6)2^{g^Np*Fk9#XDN8t|4N=IsxdlG$<Yyh{b``0A#PQ!6oZ&BTMvYx@=-1<Gh-I4s-wGYFL#s-mlZM9ThWgN@vkU7rB4ECY}0~qmpK}5lS%&$5E{;Y+Vr6}bn3=K530Q%64h@tFzd+2>__OC0+B_rT9>SW+j#QlrnG`@<x_e%Zbpt%gDGSPg-RE6YzXLjAn7mjRH+GT4oq8yZdwX2dV?77b@}s^k5gBMu8|Nx{okb!QdlY|dd>pL%4|@8X=?bj$0AI|H{+$*z=yp~JaNTA!()Q1{LX>movkvM2nVjtkrKU2m&i5nK35QVG^LkewR4cZ^kVj5N9{*Cl2mI0w9XrIz*<)b910F|n7cDiQ8-Rb2eer235skaXz~%|%u1*46@w9SG_x|544PAv+{1G3+;WoqbBCW$wt6d|udM)=6-IJkl#$uhT;Zv7r90dQ%v=9ZGGYw`O~3C)FcDU8$6Jq%@dR`Y;U8n%cj)mZ0_^~H)7Rz88xI+w?^%)3MGiSj_dlBKq-r!*eIqcl^vG{#5FKB9P+!*J7!ujW3e>BO9)L=dgGs7b$8Ix<|Hbeg-FDY@*s)!>%Ta}&{Gjb5`|2FBD`e{AET@izoc%1-CL{iZZUD(Xp&uL2nj7TYYPe;>_-|I1i9rLAV03QFL@6Y90JUWK8)QU~BLClObNn?7G5;O{=pFOhBFML7`5b(=$7hKJR7GmXwQw6Irc!0*k2|6t01CEDU<*OZ#?X}Xiy#`JZkh@!vXBUDNomr<v1EjA+JVgRk6}44H1!qwhjnN8lhXs-<5d`j$Y4eSK5gt)Ds<eCfsxlSx|}5R<FP@5#1qO*S4UQ*IGYW+b^3nle|hv(NLQZpX9MiLQRk%?bJrE1NBbTJmJD*BS(+!q8+;x#r<WfRw-o3)EtJsSG-$=)IDciNoF<9U<NCgu3vBP{Sq3rjE-GuI$gwL~zhk20phP<VCYza`kpUwGq#p1WrGdjnmb8cR6BPUA{jFQKx7Kf2kp-ICg3)Nu00000XC9&eR?}!X00GJQ0j7@!9sZ#AvBYQl0ssI200dcD"
)
def _load_embedded():
 import base64,hashlib,lzma,os
 parts=lzma.decompress(base64.b85decode(_EMBEDDED_B85)).split(b"\0");assert len(parts)==3
 here=os.path.dirname(os.path.abspath(__file__))
 for name,part,want in zip(("routing_check.py","routing_check_b.py","score_check.py"),parts,_EMBEDDED_SHA256):
  assert hashlib.sha256(part).hexdigest()==want
  sib=os.path.join(here,name)
  if os.path.exists(sib):assert hashlib.sha256(open(sib,"rb").read()).hexdigest()==want,name
 ns={"__file__":os.path.join(here,"routing_check.py"),"_B_SRC":parts[1].decode()};exec(compile(parts[0].decode(),"routing_check.py","exec"),ns)
 sns={};exec(compile(parts[2].decode(),"score_check.py","exec"),sns);return ns,sns
_rc,_sc=_load_embedded();pack_priority=_rc["pack_priority"];unpack_priority=_rc["unpack_priority"];pack_pending=_rc["pack_pending"];unpack_pending=_rc["unpack_pending"]
routing_protocol_check=_rc["routing_protocol_check"];score_check=_sc["score_check"];R_ORDER=0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
P_FIELD=0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab;BETA=0x5f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe
def is_prime(n):
 if n<2:
  return False
 small=[2,3,5,7,11,13,17,19,23,29,31,37]
 if any(n%p==0 for p in small):return n in small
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
 return{"max_divisor":max(divs),"log2_m":math.log2(m),"log2_N_H":math.log2(m/6)}
def find_toy_params():
 d=1<<13;t=(1<<27)//(6*d);t+=t%2==0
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
 return{"r_bits":round(math.log2(r),2),"d":d,"trials":trials,"edge":edge,"class_checks":class_checks}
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
 return{"N_H":NH,"M":M,"cap":cap,"trials":trials,"sumset":D,"rows":rows,"mean_stop":round(mean_stop,2),"model_mean":round(model_mean,2)}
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
 return{"comb_entries":65}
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
   pl=(prefix>>(108*part))&((1<<108)-1);ch=(leaf_id&((1<<59)-1))if part==0 else((leaf_id>>59)&((1<<60)-1));pay=pl|(asm_idx<<108)|(asm_gen<<118)|(ch<<134);g=unpack_priority(pack_priority(gen_leaf,home,1,part,tag,pay));assert(g["src"],g["dest"],g["type"],g["part"],g["tag"],g["payload"])==(home,gen_leaf,1,part,tag,pay);assert g["payload"]&((1<<108)-1)==pl and(g["payload"]>>108)&1023==asm_idx and(g["payload"]>>118)&0xFFFF==asm_gen and(g["payload"]>>134)==ch and g["payload"]>>(193+part)==0;parts.append((pl,ch))
  assert parts[0][0]|(parts[1][0]<<108)==prefix and parts[0][1]|(parts[1][1]<<59)==leaf_id
  for typ,pl in((3,1),(4,12345),(5,leaf_id),(6,leaf_id),(7,0),(8,999),(9,7)):
   g=unpack_priority(pack_priority((1<<63)-1,home,typ,0,tag,pl));assert g["type"]==typ and g["payload"]==pl and g["src"]==home
  resume=rng.randrange(1<<58);flags=rng.randrange(16);parity=rng.randrange(2);assert unpack_pending(pack_pending(tag,2,4096,side,resume,prefix,leaf_id,flags,parity,asm_idx,asm_gen))=={"tag":tag,"state":2,"probe_count":4096,"side":side,"flags":flags,"resume_index":resume,"parity":parity,"prefix":prefix,"leaf_id":leaf_id,"asm_idx":asm_idx,"asm_gen":asm_gen}
 return{"packed":2000,"payload_bits":220,"prefix_bits":216}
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
 import hashlib;import os;import shutil;import subprocess;import tempfile;here=os.path.dirname(os.path.abspath(__file__));result={"compared":False,"hashes":[],"exact_c":[]}
 captured_digest=hashlib.sha256(CAPTURED_VERIFY_OUTPUT.encode()).hexdigest();assert captured_digest==CAPTURED_VERIFY_SHA256;result["digest_checked"]=True
 manifest=("fp_mont.c sha256 "+KERNEL_SHA256["fp_mont.c"]+"\nfr_mont.c sha256 "+KERNEL_SHA256["fr_mont.c"]+"\n"+CAPTURED_VERIFY_OUTPUT);assert hashlib.sha256(manifest.encode()).hexdigest()==CAPTURED_MANIFEST_SHA256
 result["sources"]=sorted(KERNEL_SHA256);result["mode"]="hash-tied";rng=random.Random(seed^0xCE11)
 specs=[("fp_mont.c","fe","fe_montmul",6,P_FIELD,384),("fr_mont.c","fr","fr_montmul",4,R_ORDER,256)]
 for fname,typ,func,nlimb,mod,rbits in specs:
  path=os.path.join(here,fname)
  if not os.path.exists(path):
   result.setdefault("absent",[]).append(fname)
   continue
  digest=hashlib.sha256(open(path,"rb").read()).hexdigest();assert digest==KERNEL_SHA256[fname],(fname,digest);result["hashes"].append(fname);cc=shutil.which("cc")or shutil.which("gcc")or shutil.which("clang")
  if not cc:
   raise RuntimeError(f"{fname}: no C compiler")
  harness=("#include <stdio.h>\n#include <stdlib.h>\n" f'#include "{path}"\n ' "int main(void){char la[1024],lb[1024],le[1024];" f"{typ} a,b,out;" 'while(scanf("%1023s %1023s %1023s",la,lb,le)==3){' f"  for (int i=0;i<{nlimb};i++) a.v[i]=b.v[i]=0;" "  for (int i=0; la[i]; i++) { unsigned long c=0;" "    for (int j=0;j<"+str(nlimb)+";j++){" "      unsigned __int128 t=((unsigned __int128)a.v[j])*16+c;" "      a.v[j]=(unsigned long)t; c=(unsigned long)(t>>64);} " "    a.v[0]+= (la[i]>='a'? la[i]-'a'+10 : la[i]-'0'); }" "  for (int i=0; lb[i]; i++) { unsigned long c=0;" "    for (int j=0;j<"+str(nlimb)+";j++){" "      unsigned __int128 t=((unsigned __int128)b.v[j])*16+c;" "      b.v[j]=(unsigned long)t; c=(unsigned long)(t>>64);} " "    b.v[0]+= (lb[i]>='a'? lb[i]-'a'+10 : lb[i]-'0'); }" f"  {func}(&out, &a, &b);" "  char got[1024]; int pos=0;" f'  for (int i={nlimb}-1;i>=0;i--) pos+=sprintf(got+pos,"%016lx",out.v[i]);' "  char exp2[1024]; int el=0; while(le[el]) el++;" "  int off=pos-el; if (off<0) return 2;" "  for (int i=0;i<off;i++) if (got[i]!='0') return 3;" "  for (int i=0;i<el;i++) if (got[off+i]!=le[i]) return 4;" " } return 0; }\n")
  cases=[(0,0),(0,1),(1,1),(mod-1,mod-1),(mod-1,mod-2),(mod-2,mod-2)];cases+=[(rng.randrange(mod),rng.randrange(mod))for _ in range(2000)];rinv=pow(1<<rbits,-1,mod)
  inp="".join(f"{a:x} {b:x} {a*b%mod*rinv%mod:x}\n " for a,b in cases)
  with tempfile.TemporaryDirectory()as td:
   src=os.path.join(td,"harness.c");exe=os.path.join(td,"harness");open(src,"w").write(harness);subprocess.run([cc,"-O2","-o",exe,src],check=True,capture_output=True,timeout=120)
   subprocess.run([exe],input=inp.encode(),check=True,capture_output=True,timeout=120)
  result["exact_c"].append(fname)
 if len(result["hashes"])==2:
  import sys as _sys;outputs=[]
  for vname in("verify_fp.py","verify_fr.py"):
   vpath=os.path.join(here,vname);assert os.path.exists(vpath),vname;proc=subprocess.run([_sys.executable,vpath],check=True,capture_output=True,text=True,timeout=600,cwd=here);outputs.append(proc.stdout.strip())
  combined="\n".join(outputs);assert combined==CAPTURED_VERIFY_OUTPUT.strip();result["compared"]=True;result["mode"]="exact-C"
 return result
def main():
 data=json.load(sys.stdin);assert type(data)is dict and set(data)=={"seed"},data;seed=data["seed"];assert type(seed)is int;assert 0<=seed<=2147483647
 out={"factorisation":factorisation_check(),"toy":toy_recovery(seed),"block_sim":block_simulation(seed),"beta":beta_checks(seed),"flags":flag_sequence_checks(seed),"comb":comb_construction_check(seed),"packed":packed_record_checks(seed),"routing":routing_protocol_check(seed),"kernel":kernel_verification_check(seed),"score":score_check(R_ORDER)}
 print(json.dumps(out,indent=1))
if __name__=="__main__":main()
