# v3350-r8 Flat-64 RAM (<2^64 B/node, <2^100 total)
W25+W26+W27+W28 (`stor_bound.main`, `W27_RA_SLAB=312 > Ra=309.35`): score_node=63.9785 list=63.9189 emit=63.5493 f_node=63.3942 bcoord=51.4507 desc_slab=44.0 total=95.7354 < 100.0.
Descent Owner Slab (`stor_bound.Gd`): `131072 B/owner` (`16384` 8B slots), `flush_mu<=2048`, `r_max=48`, `2^27` owners -> `2^44 B/node` (`16 TiB<<2^64`); `2^40` conservative node cap -> `2^84 B` global in `total`. Rescaled Chernoff `log2(p_ovf)=-512.1151<=-50` over `2^81` flushes (`p_ovf=6.887e-155`).
W27 8D-o4 Slab (`nb=5, [40.5,45.5]`): `det(U)=-1`, `W_s=[8,8,16,24,48,88,176,152]`, `n_strips=[40,37,18,11,5,3,2,1]`, `4D-PolX` `620,891,209,728 B<2^42`, `Q[B%W_s]` `83.16 KiB`/class.
W27 S4 G-batch: `L<=24` peak `2^61.1113 B<2^63`. W27-L1-256: `21.317 GiB`. W28-LUT22: `32 MiB` (emitter). `f_node`: Q14_P51 `1.81665 EiB`, Pack14 `0.10938 EiB`, RootNTT `0.21875 EiB`, CRT_G5_10 `1.22 TiB`, W27_N `276 GiB`.
