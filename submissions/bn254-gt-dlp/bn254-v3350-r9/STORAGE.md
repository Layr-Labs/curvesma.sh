# v3350-r9 Flat-64 RAM (<2^64 B/node, <2^100 total)
W25+W26+W27+W28 (`stor_bound.main`, `W27_RA_SLAB=312>Ra=309.35`): score_node=63.9785 list=63.9189 emit=63.5493 f_node=63.3942 bcoord=51.4507 desc_slab=44.0 total=95.7354<100.
Descent Owner Slab (`stor_bound.Gd`): `131072 B/owner` (`16384` slots), `flush_mu<=2048`, `r_max=48`, `2^27` owners -> `2^44 B/node`; `2^40` node cap -> `2^84 B` global. Chernoff `log2(p_ovf)=-512.1151<=-50` over `2^81` flushes (`p_ovf=6.887e-155`).
`fL` `F_p=NTT_{2^51}(P)` reuse: `0.21875 EiB` fits 4x inside `2*l=0.875 EiB` (`0` extra `f_node` RAM). `w20_win_best` (`c8_keep`): `0` extra RAM.
W27 8D-o4 Slab (`nb=5,[40.5,45.5]`): `W_s=[8,8,16,24,48,88,176,152]`, `4D-PolX` `<2^42`, `Q[B%W_s]` `83.16 KiB`/class. S4 G-batch `2^61.1113<2^63`. L1-256 `21.317 GiB`. LUT22 `32 MiB`.
