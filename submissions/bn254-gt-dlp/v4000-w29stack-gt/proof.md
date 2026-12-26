# BN254 GT-DLP: 70.996290689
Problem: given g_T, z in G_T of BN254 (r=254b, k=12, u=4965661367192848881), find k mod r with g_T^k = z. Claim=70.996290689 (num=70996290689/1000000000, reduced=70996290689/1000000000, exp_run=72.354741774, gate_K=7194244577235879602, FIX-U=0.999998).
Automorphism: h_0(t)=t^6-2t^5+t^4+2t^3-4t+3 non-Galois (6-cyc mod 5, 1^3.3 mod 41); |Aut(K)|=3 (rational SMAT). /6 is C_3 x {-I}, not Gal(h_0)=S_3.
Smoothness: thm_a1_lb M=6000, P0=P1=10540000, nb=8, 29b/64b Kron conv (live overflow & 32-idx math.fsum asserts), Buthe [1423,10^19] (1.95, 151.3); sens: plain_dickman_rho, cz_minus_gamma.
Stack: W29-ELL4D [40.5,47.5] (e7373417d1213b81, u3<=2.6930/3.1136/4.7426, 63.8638<64, sum_d3=509016864, Ra=309.25, _w29_o4_fastpush_asm); W29-PKT7D [47.5,66.25] (u3<=4.4100, 168 w9_polx_7d_get_stub_ptr stubs, 0 shifts); W29-JB96; W29-BOOT-TAU (tau1=1295.5); W29-SLACK87; 3-op K_DH (_aj=7.85); 14/14 true primes (di[13]=187*3*2^51+1).
Witnesses: w23_clat (4160r, aI=84.24, caps 4.2085/4.1980/4.1585/4.2810); slab8d (3.0550/3.5035/5.1685); Fv 6/6 PASS.
Rows: collection=72.225829556 chi_setup=35.712287621 la=61.932018946 gen=55.795462948 lists=66.486961734 two_logs=68.378257045 canon=49.868776031 sm=60.248586051 misc=62.166617428 fb=61.018961780 split=63.671603791 gtree=59.931720687 log_reconstruct=45.960873672 cert=50.000001000 verify=11.000001000 wrapper=53.712288000
Per-cell: total=4.512989 rep_lo=0.899953 lat_b2=2.880006 lat_lll=0.101256 scan_zero=0.194760 cof=0.437015
