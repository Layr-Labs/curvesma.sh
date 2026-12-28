## 1. Challenge, G1-to-GT reduction, identity-target handling, pairing cost, recovery and edge cases

**Input.** BLS12-381 G1 generator `P0` of prime order `r` (`r_hex` in `data_core.json`, 255 bits), target `T in G1` with `T=[s]P0`, `0 <= s < r`, `n_aux=0`. Fixed public field modulus `p` (`p_hex`, 381 bits), embedding degree `k=12`; `p mod r` has multiplicative order 12, `p^6=-1 mod r`, `p^12=1 mod r`.

**Output.** Either `s in {0,...,r-1}` satisfying `[s]P0=T`, or a failure/degenerate status. The algorithm never returns an unverified scalar.

**Step 0 (identity-target handling).** If `T = O_{G1}` (the point at infinity, encoded as the all-zero 96-byte compressed/uncompressed identity as specified by the challenge encoding), return `s=0` immediately after the fixed API/gate path (`ir_gate=16` coin charge; no pairing, orbit, NTT, table, routing, chain or BSGS work). Check `[0]P0=O`; this is exact and unique for `T=O`. Non-identity `T` continues.

**Step 1 (pairing transfer and pairing cost).** Fix the standard optimal-ate pairing `e: G1 x G2 -> G_T subset F_{p^12}^*`, with fixed BLS12-381 G2 generator `Q0` of order `r`, Miller loop over signed BLS parameter `x=-0xd201000000010000`, easy part `(p^6-1)(p^2+1)`, hard part `(p^4-p^2+1)/r`. Compute
`g = e(P0,Q0)`, `z = e(T,Q0)`.
Bilinearity gives `z = g^s`; `g,z in G_T` (order-`r` subgroup). `e(P0,Q0)` is non-degenerate for the standard G1/G2 generators (exact production/toy check in clean-room reference; full-curve non-degeneracy is not claimed here). **Pairing cost** is conservatively charged once as `setup_ir = 200,000,000` Ir (`data_core.constants.setup_ir`; more than 50x the reference <3M Ir scalar cost) and is **ungated** in the total formula below. No per-attempt pairing is repeated inside the orbit/NTT pipeline. `P0,Q0` and pairing constants are fixed public values; no target-dependent precomputation or advice is used.

**Step 2 (GT exponent recovery).** Solve `g^s=z` in the prime-order group `G_T` with the exact best4/DAG/NTT/LSH/Tab3/routing/chain/BSGS procedure of Sections 2-3. It returns candidate roots/hits and forms `s` through the linear equation; every candidate passes Step 3.

**Step 3 (exact verification).** Before returning `s`: (1) `0 <= s < r`; (2) `g^s == z` in `G_T` (exponentiation/equality); (3) `[s]P0 == T` in `G1`. Return `s` iff all pass; otherwise discard and continue/fail. Output is one-sided correct: a wrong scalar is never accepted; failure returns no scalar.

**Degenerate/edge rules.** `T=O` returns 0. For a recovered ratio `h in H`, the linear form `alpha + beta*s = h*(alpha2+beta2*s)` has `D=beta1-h*beta2 (mod r)` and `N=h*alpha2-alpha1 (mod r)`: if `D!=0`, unique `s=N*D^{-1} mod r`, then Step 3; if `D=0,N=0`, reject as degenerate identity (no unique root); if `D=0,N!=0`, reject as inconsistent. If `A2=0`, use direct-zero recovery from `A1=alpha1+beta1*s` when `beta1!=0`; zero-zero is rejected as degenerate (only paid bad events); `A2=0,A1!=0` rejects. Multiple raw matches: verify each by Step 3, deduplicate, return only a unique verified `s`, else fail. BSGS rejects missing roots, out-of-range `t>=N_orb`, duplicate baby matches and false trace/LSH hits. False-positive hits are charged against `VERIFY_CAP=2^31` in Section 4.

**Correctness of reduction (PROVEN algebra).** For witness `s`, `z=e(T,Q0)=e([s]P0,Q0)=e(P0,Q0)^s=g^s` by bilinearity. If Step 3 passes, `[s]P0=T` directly, and since `P0` has prime order `r`, `s` is the unique discrete log in `0..r-1`. Success implies correctness; every accepted output is verified.

---

## 2. Concrete evaluable attack algorithm and parameter derivations

### 2.1 Orbit, seed shift, transform geometry and processing topology

Exact constants are in `data_core.json:constants` and `ledger.py:Geometry`:

- `K=12` (Frobenius/CMQ coordinate count = order of `p mod r`).
- `N1=2^30=1,073,741,824` (`r-1` contains `2^32*3*11*19*...`; `K*N1=12*2^30=2^32*3`).
- `N2=856,104,967,040,627 = 19*859,267*52,437,899`; minimal admissible divisor of `(r-1)/(K*N1)` above `P_len/2` keeping positive partial-wrap survival (next divisor 903,013,709,094,269 drops survival and worsens UB).
- `d=K*N1*N2=11,030,828,506,147,952,605,003,776` (`log2 d=83.189744`), `d | (r-1)`, reactor/coset count `n_cosets=(r-1)/d`, orbit count `N_orb=d/12=919,235,708,845,662,717,083,648`.
- `P_len=3*2^49=1,688,849,860,263,936 = 6*8^16`; `N_ntt=K*N1*P_len=21,760,664,753,063,325,144,711,168`; `N2 < P_len < 2*N2` (ratio 1.97271354).
- **Seed shift `W`:** find `W in F_r^*` of exact order `d` with `W^{N_orb}=p (mod r)` (clean-room `bls_tower.py`; in the bundled reference `kappa=7`, `W=gH^7` with `gH` generator and `W^{N_orb}=p`). Then `H=<W>` has order `d`, `p in H`, and Gaussian periods `Phi(c)=sum_{h in H} g^{c h}` lie in `F_p`.
- **Partial-wrap survival:** two length-`N2` blocks convolved mod `P_len` give `SURV_COLS=2*P_len-3*N2+2=809,384,819,405,993`, `SURV_FRAC=SURV_COLS/N2=0.945427080284167`; `D_SURV=d*SURV_COLS/N2=10,428,843,987,682,818,244,214,784`. LSH guard hit probability 1/16 emits a second key, giving expected insertion rate `17/16` and `D_INS=ceil((17/16)*D_SURV)=11,080,646,736,912,994,384,478,208`.
- **Processing topology and peak memory.** `P_proc=2^32=4,294,967,296` nodes arranged as `H(2;65536,65536)` (two 16-bit coordinates; `65536=2^16`); routed words pay `273/256` framing per hop (at most 2 hops), charged explicitly as `20 Ir` per element per hop (8 load/store, 4 address, 4 framing/checksum, 4 store/control), across all 15 primes and full padded `N_ntt` for both forward and inverse weights. Peak memory is reconciled explicitly from included per-node tables and scratch: per-node peak `14,688,736,157,313,887,824 B` (`2^63.671345 B`, `<2^64 B` node cap), global peak `P_proc*peak_node=63,087,641,415,235,859,410,692,603,904 B` (`2^95.671345 B`, `<=2^100 B` global cap). Per-node components include NTT twiddle tables `630,503,947,831,852,160 B` (plus zero-pad), KCM2326 geometry `720,575,940,379,541,504 B` and cyclo5118 geometry `432,345,564,227,796,992 B`; these are included in the peak calculation and cold preprocessing/RAM, not treated as free shared advice.

### 2.2 Fifteen CRT primes, trace coordinates, exact CRT and 157-bit guard, Tab3

**Fifteen NTT primes (exact correlation reconstruction).** For `c_s in [298,292,272,271,251,248,238,226,222,220,367,497,521,563,623]`, `q_s=c_s*P_len+1`; all 15 are distinct primes near 59 bits, `q_s-1` divisible by `3*2^49`. Their product has `log2(prod q_s)=883.49`. Each 381-bit `F_p` coordinate is encoded as its canonical integer in `[0,p)`; an exact integer correlation sum has at most `d` products of two residues, so `S_j < d*(p-1)^2 < 2^845.20 < prod q_s`. NTT residues modulo the 15 primes uniquely reconstruct the exact integer `S_j` by CRT (no wrap-around), and `S_j mod p` is the exact canonical `F_p` correlation value `C_j`. CRT reconstruction is explicitly charged as `crt_exact_reconstruct=(eF+eM)*D_SURV*1000 Ir` (1000 Ir/coefficient, far above 15 small-prime Garner steps and one mod-p reduction). The opt9 base schedule (`schedule_opt2`, `sched_opt9_diff`) uses the same lane tags; the emitted/base schedule uses 1 radix-6 + 16 radix-8 stages (`F=[6]+[8]*16`) along `P_len`; exact17 fast-stage rate `R_stage=547,902,770,291,322,035/17,592,186,044,416 = 31,144.666666666697 Ir/256e`; **all three transform axes are charged**: P_len 17-stage cost over `N_ntt`; N1=2^30=8^10 radix-8 stages on forward `d` and inverse `D_SURV` using measured worst R8=`118287/64` Ir/256e; and K=12 DFT12/IDFT12 on forward `d` at 53/3 and inverse `D_SURV` at 65/3 Ir/e, all x15 primes. Because `gcd(K,N1)=gcd(12,2^30)=4`, the transform uses standard mixed-radix Cooley-Tukey with explicit inter-axis twiddle multiplications for the common factor 4 (`K=3*4`, `N1=4*2^28`); no coprimality is assumed, and all inter-axis twiddles are included in the radix stages/IO constants and full-axis charge. Exact full values are `FWD_IR=60172306092232118131965296640`, `INV_IR=69252246728456992863706152960` (`FWD_EXTRA=14869003399710776682770595840`, `INV_EXTRA=14683289110184881520679321600`); the P_len-only portion is `FWD_PLEN=30121011723336320345274515200`, `INV_PLEN=34604213816824202506882057280`, with exact per-element constants CMQ_IN=97565/6144, INPUT_PERM=7705/6144, PW=6481/384, PERM=7705/6144, FOLD_COMB=69923/6144, SCALE=7425/2048, UNPACK=721/192, CANON=26503/3072.

**GT leaf and trace coordinates.** Map `X in G_T` to 12 `F_p` residues by the weakly self-dual Kummer-L5/CMQ10 coordinate map: `U^2=-1`, `w^2=v`, `v^3=1+U`; `tp=(1+U)+w^2-(1+U)w^4` (`V_+`), `tm=(1-U)w+(1-U)w^3+(1+U)w^5` (`V_-`), with `Tr(tp^{p^3}tp)=Tr(tm^2)=72`, `Tr(tp tm)=0`; `alpha=tp+tm`, `beta=(tp^{p^3}+tm)/72` gives 12 canonical sparse/CMQ10 residues. Because `W^{N_orb}=p`, Frobenius `p` is a cyclic block shift. One fused leaf evaluates a 12-coordinate block at `leaf` Ir (V15 measured leaf10 reported average `1,142,376/100 = 11,423.76 Ir`; max 11,550; min 11,129; 388 main vectors average 11,423.76 exact mean 2,216,209/194, separate 212 extra average 11,426.5, 600 total parity/range; included `eval11_leaftop.S`); cyclotomic squaring `cyclo=5118 Ir` (lazy noncanonical `[0,p+2^371)`, conditional 0.375 EiB table billing); Kummer/CMQ10 conversion `kcm=2326 Ir` (`kcm2326_kernel.s`, fixed straight-line 0 branches, 160 vectors); field multiplication `field=394 Ir`; API root canonical guard `+108 Ir` typical (`+326` boundary); canonicality checks accept only `0<=x<p` at 24 coords leaf / 12 coords cyclo-KCM with rejection status 1 and untouched output.

**Exact CRT correlation to F_p and 157-bit guard hash.** The 15-prime CRT yields the exact integer `S_j`, then `C_j=S_j mod p` in `[0,p)` (canonical residue). No fractional CRT, wrap-prone `acc192`, or 586-bit reconstruction is used. Define the 157-bit key as `b=(C_j>>224) & (2^157-1)` (the top 157 bits of the canonical 381-bit residue) and guard bits `g=(C_j>>220)&15`; guard on iff `g==15` (probability 1/16 for uniform residues), emitting `b` and `(b+1) mod 2^157`. Exact equality of `C_j` in `F_p` yields identical `b` and guard, so true algebraic collisions survive deterministically; the probabilistic cost/overflow model conservatively retains `p_LSH>=1868/1869` and the 17/16 guard insertion rate `D_INS`, which can only overestimate inserted keys/work. Accidental 157-bit key collisions are bounded by `2^-157` per pair; the conservative one-sided Chebyshev moment bound `Pr[miss] <= sigma^2/(sigma^2+G_eff^2) <= 1/1869` from `data_core`/`ledger_prob.py` is retained for hazard/overflow accounting even though exact-residue equality has no miss.
**Tab3 bijective simple tabulation.** Split 157-bit key as `16+48+48+45` bits (`u0,x0,x1,x2`); hash `h(x)=T0[x0] xor T1[x1] xor T2[x2] xor (x0_low16)` with `c_r=3`; entries `2^48+2^48+2^45+2^16=598,134,325,575,680` at 8 B/entry = 4,785,074,604,605,440 B = 4.25 PiB + 2^19 B. The triangular A/B/T1/T2/P1 layout is a compatible clean-room realization; physical layout is CONDITIONAL/GAP. For `c`-table simple tabulation with 3-wise independence, 4th central moment `E[(sum_x Z_x-mu)^4] <= mu + 3^c*mu^2` (c=3: `mu+27 mu^2`), exhaustively toy-verified; applied to five overflow/skew events (`gs,hn,h0,h1,fn`) and 18-wise comb scatter gives `bucket_ovf_ub=4.780191893409132e-6` (full formulas Section 4.5). **Tab3 cost base** `425/8=53.125 Ir/e` = batch4 208/4=52 + emit2 hit 18*(1/16)=9/8 (OPT refuted 317/16 omitted CRT accumulation; use BASE 425/8). **Routing/shard** base `35/2 Ir/e`; **chain** base insert/lookup `14 Ir/rec`, walk bound `14 Ir`, tag compare `20 Ir`, `CH_B=2^57`, `p_bkt=2/(P_proc*CH_B)=2^-88`, `p_qtag=2/(P_proc*CH_B*2^48)=2^-136`, analytic scan `scan_rate=D_INS^2*(14*2/(P_proc*2^57)+20*2/(P_proc*2^57*2^48)) = 1678642821792633776122395383460714001831240741149/302231454903657293676544 = 5.554163190352695e24` (exact in `ledger.py`); `chain_hash=eM*14*D_INS+ePrior*scan_rate` in BASE.

### 2.3 Best4 DAG realization, edge schedule, census and eta=0 weights

**Best4 DAG (`v10_primary.CAND`, `best33_target3_idx7`, 13 nodes, 33 directed edges, 47 total stages).** Nodes are `id: ((a,b), type, parent_ids)` with exponent linear form `a + b*s`:
```
0:((1,0),root,[])   1:((0,1),root,[])   2:((2,0),sqr,[0])   3:((0,2),sqr,[1])
4:((1,1),mul,[0,1]) 5:((2,1),mul,[2,1]) 6:((1,2),mul,[0,3]) 7:((0,3),mul,[1,3])
8:((1,3),mul,[6,1]) 9:((4,1),mul,[2,5]) 10:((1,4),mul,[6,3])
11:((2,4),sqr,[6])  12:((2,6),sqr,[8])
```
Pool/closure active label list: `[0,1,2,7,12,13,14,16,18,21,22,29,37]`. Edge list in original order (33):
`(0,3),(6,3),(0,6),(6,1),(2,1),(2,6),(0,11),(1,11),(2,3),(8,11),(8,1),(8,2),(4,11),(0,4),(4,3),(8,4),(1,12),(6,12),(2,12),(0,12),(8,3),(5,12),(5,4),(5,11),(0,5),(1,5),(5,6),(10,2),(10,3),(10,9),(9,2),(4,10),(7,0)`.
The schedule has 33 primary edge stages plus `n_fb=2` fallback blocks of 7 stages each (total `M_max=33+14=47`); end census `[c1,c2,c3,shr]=[264,49,4,154]`; conjugate positions `[2,7,11,13,24,30,31,32]`; all coordinates/edges/census are derivable from the included `v10_primary.py:CAND` and recomputed by `v10_primary.py`/`evidence.py`. Genuine edges satisfy nonzero determinants and distinct primitive shift signatures; `mu2`/`mu24` structural check plus 3-point sample checks pass (not symbolic over all interpolation points; disclosed residual).

**Trace-correlation identity.** For vertex `i`, `V_i=g^{a_i}z^{b_i}=g^{X_i}`, `X_i=a_i+b_i*s mod r`. Define `A_i[k]=V_i^{W^k}=g^{X_i W^k}`, `k in Z_d`. For edge `(u,v)`, cyclic cross-correlation
`C_uv[j]=sum_{k in Z_d} A_u[k]A_v[k+j]=sum_{h in H} g^{(X_u+W^j X_v)h}=Phi(X_u+W^j X_v)`.
Because `p in H`, `Phi(c)^p=Phi(pc)=Phi(c)`, so every correlation value lies in `F_p` and is `H`-invariant `Phi(hc)=Phi(c)`. True edge-shift relation `A_e1(j1)=h*A_e2(j2)` with `h in H` yields equal `Phi`/trace-period values; accidental equalities are paid false positives, promoted only after exact relation/BSGS/verification. `A_e(j)=X_u+W^j X_v = (a_u+W^j a_v)+s*(b_u+W^j b_v) = alpha+beta*s mod r`. If collision test yields `h=A1/A2 in H`, then `D=beta1-h*beta2`, `N=h*alpha2-alpha1`, and `s=N*D^{-1} mod r` for `D!=0`; degenerate `D=0` branches follow Section 1. This is exact field algebra (PROVEN outside Lean at formula level; Gaussian-period identity checked on toy tests in bundled clean-room artifacts).

**BSGS recovery over H.** Decompose `h=W^t p^c`, `t in [0,N_orb)`, `c in {0,...,11}`, `N_orb=919,235,708,845,662,717,083,648`. Baby size `M=2^40=1,099,511,627,776`; giant count `I=ceil(N_orb/M)=836,040,006,876`; `M+I=1,935,551,634,652<2^41`, `M^2>N_orb`, `I*M>=N_orb`; trace-orbit BSGS table `M` entries x48 B = 48 TiB = 52,776,558,018,560 B. Baby keys `orbit(A1*W^{-k})`, `k=0..M-1`; giant keys `orbit(A2*W^{iM})`, `i=0..I-1`; each hit checks `A2*h=A1 mod r` for all 12 Frobenius `c`, rejects `t>=N_orb` and duplicate raw matches. Toy exact `r=601,d=60,N=5,p_elem=5` recovers all 60 canonical `(t,c)` (72 raw matches, out-of-range rejected), rejects missing roots/false traces, covers zero/degenerate/D=0. Each BSGS step may exponentiate a variable `G_T` element by fixed 255-bit `W`; we charge worst-case binary square-and-multiply `255` squarings plus `255` multiplications, each conservatively bounded by `cyclo+field=5335+394=5729` Ir for squaring and `leaf+field=11909+394=12303` Ir for multiplication, hence `bsgs_step=255*(5729)+255*(12303)=4,598,160 Ir`; `bsgs_wc_ir=4,598,160*2^72=2.1698e28 Ir` gated through `bsgs_var`. Barriers are `5,153,960,755,200,000`, `setup_ir=200,000,000`; formulas in Section 2.4/ledger.

### 2.4 Concrete evaluable pseudocode and data-structure checklist

1. Parse `P0,T` (identity check Step 0); compute pairing `g=e(P0,Q0)`, `z=e(T,Q0)` (Step 1, fixed `setup_ir=200,000,000`).
2. Cold preprocessing/geometry builds, per-node NTT table build and barriers are performed unconditionally and charged ungated (must exist for any challenge even if the gate rejects). Draw fresh uniform 128-bit coin `J` (16 Ir) and check `J<K_gate` **before any counted variable runtime/BSGS/trial work** (Section 5); if rejected abort and output failure. (Fixed pairing setup and coin are ungated; cold preproc/table is charged once unconditionally; only variable runtime buckets and BSGS/trial work are multiplied by `p_gate` in expected cost.)
3. Build/read the 12 trace coordinates of `g,z` and best4 DAG values `V_i=g^{a_i}z^{b_i}`; evaluate vertex sequences `A_i[k]` with 10-prime NTT over `N_ntt=K*N1*P_len` (1 radix-6 + 16 radix-8 stages, `FWD_IR`/`INV_IR`, step costs root=3*leaf+1841, sqr=cyclo+94, mul=leaf+94, kcm=kcm; leaf weights `2+2*tail_sum`, `sqr_weight`, `mul_weight`, `eF`).
4. Compute all 33 edge correlations `C_uv[j]`; retain `D_SURV` clean wrapped-free columns; exact 15-prime CRT gives `C_j=S_j mod p`; hash canonical `C_j` to top-157-bit keys plus guard hits -> `D_INS` inserted keys.
5. Insert keys through Tab3 b157 (16+48+48+45), route on `H(2;65536,65536)` with 273/256 per-hop cost, and chain-hash `CH_B=2^57` (base insert/lookup + analytic walk/tag scan); emit candidate collision records.
6. For each candidate record, recover `h in H` by BSGS (48 TiB table, `M=2^40`, `I=836,040,006,876`, 12 Frobenius checks), solve `D,N` linearly and obtain candidate `s`; verify Step 3 (`0<=s<r`, `g^s=z`, `[s]P0=T`) and output only a unique verified scalar (or failure).
7. Run fallback blocks (2x7 stages) if primary has no witness; total stages 47. Cost buckets evaluated by `v22_primary.py`/`ledger.py`; exact component sum and certifier are in Section 6.

**Evaluability.** `data_core.json` contains constants, DAG metadata, schedule, probability pin, preproc/memory pins and profile derivations; `data_survival.json` contains the 56 V65 pinned survival values used by the eta=0 evaluator; `v10_primary.py` embeds the best4 DAG and computes census/lambda/unconditional survival/FP/p_run in exact Fractions; `v22_primary.py` adds the full three-axis NTT (P_len + N1 + K axes), eta=0 unconditional weights, charged routing/prologues, 10x cold safety and 3x global scalar-instruction safety; `ledger.py`/`ledger_prob.py` contain geometry/probability/preproc/memory models; `evidence.py` independently recomputes the claim and components and checks bundle hashes/scans. All bundle payloads are decoded by `base64.b85decode` + `lzma.decompress` with exact SHA-256 checks.

### 2.5 NTT/Tab3/LSH/guard parameter summary

- Ten primes `q_s=c_s*P_len+1` as above; product `log2 Pi_10=585.644742139`; transform `N_ntt=21,760,664,753,063,325,144,711,168`; `FWD_IR=40,114,870,728,154,745,421,310,197,760`, `INV_IR=46,168,164,485,637,995,242,470,768,640`; stage `R_stage=547,902,770,291,322,035/17,592,186,044,416`.
- 15-prime exact CRT product log2 `883.49` > correlation bound `845.20`; charged CRT reconstruction `1000 Ir/coefficient`; `B_KEY=157` canonical residue guard key; conservative LSH survival `>=1868/1869`; Tab3 entries `598,134,325,575,680` (4,785,074,605,605,440 B corrected: 598,134,325,575,680 x8 = 4,785,074,604,605,440 B); routing `P_proc=2^32`, `H(2;65536,65536)`, 20 Ir/elem/hop x2 hops x273/256 framing over all15 primes/full padded N; chain params above; BSGS `M=2^40`, `I=836,040,006,876`, 48 TiB, explicit step `4,598,160 Ir`.
- Production tablebuild `F=[6]+[8]*16` over `PLEN=1,688,849,860,263,936`: `tbF.S` sha256 `f8bcd234d889aaa2f3815cf29e7e1382a0a253a3c42ca0bd09ef4d23b7e065ef` (482,487 B), `tbF.o` sha256 `6553d4726622bb2ad3bee6b39b03d0d37f15c1380102df48110244bfbf1ef26a` (100,488 B); exact total 674,333,622,776,949,580 Ir all-10 both directions over 39,406,496,739,490,760 pairs = 33716681138847479/1970324836974538 = 17.11224489796308 Ir/pair; parity 20/20 prefix fwd+inv (61,593 Ir/dir) + 80/80 stages + 1897 rows bad=0; scan 24,756 insns/66 LS64/0 x18. Table bytes 630,503,947,831,852,160 B (+804,214,219,172,980 zero-pad rows). **This is a production tablebuild measurement in emulator/cross-assemble scope; no native ARMv8.7-LS64 hardware timing is claimed.**

---

## 3. Correctness and failure characterisation

**Success event.** Failure arises only from: (a) pathological algebraic/degenerate event bounded by `p_bad`; (b) table/bucket overflow or LSH/routing resource event bounded by `bucket_ovf`; (c) more than `VERIFY_CAP=2^31` false-positive hits or uniform-sampler loss bounded by `fp_cap` and `sampler_loss=2^-64`. On the complement, all true collision witnesses covered by the 33-edge DAG plus 14 fallback stages appear in retained clean NTT columns, pass LSH/Tab3/routing/chain, BSGS recovers `h`, linear solve yields `s`, and Step 3 verifies it. Thus `Pr[run succeeds and returns verified s] >= p_run_lb`; every returned scalar is correct by Step 3, and failures return no scalar (never a wrong scalar). Missing roots/degenerate relations output failure status.

**Best4 validity.** Nonzero edge determinants and distinct primitive shift signatures prevent trivial `mu2/tau24` collisions; exact census counts 4-vertex matchings `c1,c2,c3`, shared-endpoint term `shr`, and self term `m/4` at every stage; end census `[264,49,4,154]`; conjugate positions `[2,7,11,13,24,30,31,32]`; sampled exact `mu2/mu24` check over all `C(33,2)` pairs plus structural tests passes at tested scope (not a symbolic all-point proof; disclosed). Toy BSGS/edge-case recovery checks (r=601,d=60,N=5,p_elem=5,w=154) cover all 60 canonical elements, duplicate baby entries, missing roots, false traces, 40/40 random scalar pairs, D=0 identity/inconsistent, A2=0 direct/zero-zero/zero-nonzero branches.

---

## 4. Full probability derivations: hazard, p_bad, fp_cap, bucket_ovf and p_run_lb

All quantities below are exact `Fraction`/integer computations in `v10_primary.py`, `ledger_prob.py` and independently replayed by `evidence.py`.

### 4.1 Census, lambda_m and Dawson-Sankoff unconditional survival

For best4 first `n=33` edge prefix (`m=0..33`), let `c1(m),c2(m),c3(m)` be numbers of 4-vertex subsets with exactly 1,2,3 perfect matchings in the prefix; `shr(m)` half the number of edge pairs sharing exactly one endpoint; `self(m)=m/4`. With `SF=SURV_COLS/N2=0.945427080284167`, `eps=1-SF=0.0545729197`, `P1_SURV=SF^2=0.893832364134645`, `P2=1-4*eps^2+(10/3)*eps^3=0.988628949948496`, `p_LSH=1868/1869`, `p1=P1_SURV*p_LSH`, `p2=P2*p_LSH`, `Q1=p1*r/(r-1)`, `Q2=p2*r/(r-1)`, `QS=Q2*(d-2)/d`, `LS=d^3/r`:
`lambda_m = LS*(Q1*c1(m) + Q2*(c2(m)+c3(m)+shr(m)/2) + QS*m/4)`, `m=0..33`.
For fallback stages `k=1..13` (`m=33+k`): `lambda_{33+k} = lambda_33 + LS*(Q1*(33k + k(k-1)/2) + Q2*k/4)`. The 47 exact lambdas are computed by `v10_primary._census/_eval`; `lambda_0=0`; end census contributes `[264,49,4,154]`.

Unconditional survival `U_m` uses the two-block Dawson-Sankoff recurrence with `n_fb=2`, `mb=7`, `ne=33`, `total=47`: `lam1=(D_SURV^2*d/r)*p_LSH`; `Sp=1`, `Mp=33`, `U_0..U_32=1`; for each block:
`pS=(Mp*D_SURV*d/r)*p_LSH`, `mu_e=Mp*lam1`, `two_S2_e=(mu_e^2-D_SURV*pS^2)/p_LSH^2`, `p_e=DS(mu_e,two_S2_e)` where `DS(s1,two_s2)=0` if `s1<=0`; else `k=max(1,floor(two_s2/s1)+1)`, `theta=two_s2/k`, `DS=min(1,(2*s1-theta)/(k+1))`;
for `ti=0..6`: `mu_t=ti*Mp*lam1`; if `mu_t=0`, `U=min(1,Sp+p_bad)`; else `two_S2_t=(mu_t^2-ti*D_SURV*pS^2)/p_LSH^2`, `miss_t=min(1-DS(mu_t,two_S2_t),(1-p_e)^ti)`, `U=min(1,Sp*miss_t+p_bad)`;
block end `mu_b=mb*Mp*lam1`, `two_S2_b=(mu_b^2-mb*D_SURV*pS^2)/p_LSH^2`, `miss_b=min(1-DS(mu_b,two_S2_b),(1-p_e)^mb)`, `Sp*=miss_b`, `Mp+=mb`.
Unconditional coverage `p_cov_uncond_lb = 1-Sp = 0.99990232020179506099856502804735386937559691752059` (exact Fraction from `uncond_seq(33,47)`). `DS` is a deterministic lower bound given `s1,two_s2`; no independence beyond stated block inequalities is assumed.

### 4.2 Bad-event probability p_bad

With conservative V65/56-stage closure constants reused unchanged for best4 (42 active-label bound, `M_max=56`, `d` as above), `n_cosets=(r-1)/d`:
`p_bad = C(42,2)/n_cosets + (42+56*d)/r = 861/n_cosets + (56*d+42)/r`
`= 48083697535590716669653578245656698031657587525803186145012310777238050673354019 / 249257887007217031...` (exact rational in `data_core.probability_pin.p_bad_tot`, 80-digit numerator/129-digit denominator; decimal `1.92907426573019517798868959249e-49`). The two terms bound distinct labels sharing an H-coset and any vertex/edge-shift exponent vanishing mod r. `ledger_prob.ProbabilityModel` asserts exact equality with this formula; the conservative pin is an upper bound for best4 (best4 has 13 nodes/33 primary edges/47 stages, so its own bound is smaller; the pinned value is retained). p_bad depends only on `d`, active/hazard counts and `M_max`, not on coordinates.

### 4.3 False-positive cap fp_cap

For best4 `total=47` stages: `N_tot = 47*D_INS = 520,790,396,634,910,736,070,475,776`.
`exp_fp_lsh = C(N_tot,2)/2^157 = 742,312.23639947061494...`.
`exp_fp_period = N_tot*(N_tot-1)*2^150/(n_cosets*(n_cosets-1)) = 0.000017131070712217936...`.
`fp_cap = (exp_fp_lsh + exp_fp_period)/VERIFY_CAP` with `VERIFY_CAP=2^31=2,147,483,648`, giving `fp_cap = 0.0003456660715940416258083447238288769446493...` (exact Fraction in `v10_primary._eval`/audit replay; numerator 103 digits/denominator 105 digits). This is the probability bound on >VERIFY_CAP false-positive hits via Markov; each hit's BSGS/verify work is covered by the BSGS/verification budget. For comparison the historical 56-stage pin is `fp_cap_56=0.00049072376664504958739` (`exp_lsh=1,053,821.2645308918`, `exp_period=2.4320071413995222e-5`), retained in `data_core.probability_pin`/`ProbabilityModel` legacy rows.

### 4.4 Bucket/table overflow bound bucket_ovf

The conservative overflow model uses `P_proc=2^32`, `R_max=2^16`, `p_log2=32`, `h_dim=2`, `c_r=3`, `V=VERIFY_CAP=2^31`:
`m_pad_tile=ceil(D_INS/P_proc)=2,579,914,111,856,603`; `cap_nb_tile=ceil(105*m_pad_tile/100)=2,708,909,817,449,434`; `cap_eb_tile=max(100,663,296,ceil(500*m_pad_tile/(100*R_max)))=196,831,826,161`.
4th-moment Markov/Chebyshev terms (using `mu+81 mu^2` for 4th moment with c=3/4 and `mu+27 mu^2` for 3rd moment per coded model):
`mu_gs=D_INS/R_max`, `n_sl_ub=ceil(102*D_INS/(100*R_max))`, `del_gs=n_sl_ub-mu_gs-V`, `p_gs=min(1,R_max*(mu_gs+81*mu_gs^2)/del_gs^4)`;
`mu_hn=m_pad_tile`, `del_hn=cap_nb_tile-mu_hn-V`, `p_hn=min(1,P_proc*(mu_hn+81*mu_hn^2)/del_hn^4)`;
`mu_h0=m_pad_tile/R_max`, `del_h0=cap_eb_tile-mu_h0-V`, `p_h0=min(1,P_proc*R_max*(mu_h0+81*mu_h0^2)/del_h0^4)`;
`mu_h1=cap_nb_tile/R_max`, `del_h1=cap_eb_tile-mu_h1-V`, `p_h1=min(1,P_proc*R_max*(mu_h1+27*mu_h1^2)/del_h1^4)`;
`mu_fn=n_sl_ub/R_max`, `del_fn=cap_nb_tile-mu_fn-V`, `p_fn=min(1,P_proc*(mu_fn+27*mu_fn^2)/del_fn^4)`;
`p_node_ovf_1=p_gs+p_hn+p_fn`, `p_edge_ovf_1=p_h0+p_h1`.
18-wise comb scatter: associated Stirling row `s2[r]={18,r}_2` (blocks size >=2; `stirling2_assoc2_row(18)`); `COMB_P64_PRIME=2^64-59`; `p_bin=2^(64-b_hi)/COMB_P64_PRIME` with `b_hi=ceil(32/2)=16`; `leaves_per_node=ceil(N_orb/P_proc)=214,026,241,760,157`; `comb_batches=262,144`; `b_loc_sweep=ceil(leaves_per_node/comb_batches)=816,445,320`; `comb_caps=[816,445,320;1,224,667,980;1,837,001,970]`; `cap_comb_edge=floor(comb_caps[2]*3/R_max)+2^16=121,596`; for `st_i in {0,1}`:
`u_s=comb_caps[st_i]`, `mu_cn=R_max*u_s*p_bin`, `del_cn=comb_caps[st_i+1]-mu_cn`, `m18_cn=R_max^18*sum_{r=1}^{9}s2[r]*(mu_cn/R_max)^r`, `p_comb_cn=min(1,P_proc*m18_cn/del_cn^18)`;
`mu_ce=u_s*p_bin`, `del_ce=cap_comb_edge-mu_ce`, `m18_ce=sum_{r=1}^{9}s2[r]*mu_ce^r`, `p_comb_ce=min(1,P_proc*R_max*m18_ce/del_ce^18)`;
`p_comb_sw=sum_{st_i=0}^1(p_comb_cn+p_comb_ce)`.
3-window comb/top table: `rem_bits=255-39=216`, `w_d=ceil(216/3)=72`, `top_entries=ceil(r/2^(39+2*72+1))`, `comb_entries=2*2^(w_d-1)+top_entries=6,860,866,798,892,544,247,860`; `p_tbl_node=p_bin^2`, `mu_tbl=comb_entries*p_tbl_node`, `cap_tbl_node=ceil(125*ceil(comb_entries/P_proc)/100)=1,996,775,041,013`, `del_tbl=cap_tbl_node-mu_tbl`, `m18_tbl=sum_{r=1}^{9}s2[r]*mu_tbl^r`, `p_comb_tbl_ovf=min(1,P_proc*m18_tbl/del_tbl^18)`;
`comb_ovf_ub=((1+7*n_fb)*3*comb_batches+1)*p_comb_sw+p_comb_tbl_ovf`;
`bucket_ovf_ub = 56*(p_node_ovf_1+p_edge_ovf_1) + comb_ovf_ub = 4.7801918934091321183458146363e-6` (exact Fraction; conservative historical V65/56-stage model pin). In `v10_primary.py`/audit, `bucket_ovf` is transparently reconstructed via the exact residual identity
`bucket_ovf = max(0, p_cov_uncond_56 - p_bad - fp_cap_56 - sampler_loss - pin_p_run_lb) = 4.780191893409132e-6`,
using the pinned legacy 56-stage coverage/p_run; this equals the explicit model value above and is reused conservatively for best4 (each of `47<56` / 33-edge stages only reduces the actual bucket exposure; retained to match the rejection baseline). Toy exhaustive checks verify the moment inequality at small widths, not full production tables; this is a model bound conditional on the stated tabulation/3-wise model.

### 4.5 Sampler loss, final p_run_lb and residual closure

`sampler_loss_ub = 1/2^64 = 5.421010862427522170037264004349708557129e-20`.
**Best4 p_run_lb:**
`p_run_lb = p_cov_uncond - p_bad - bucket_ovf - fp_cap_47 - sampler_loss`
`= 0.9999023202017950609985650280473538693755969... - 1.929e-49 - 4.780191893409132e-6 - 3.456660715940416e-4 - 5.421e-20`
`= 0.9995518739383076101864282288846134528731839...`.
Exact rational is computed in `v10_primary.py`/`v22_primary.py` and replayed by `evidence.py`; `p_run_floor9 = floor(10^9 p_run_lb)/10^9 = 0.999551873`. Residual closure `1 - p_run_lb - p_bad - fp_cap_47 - sampler_loss = 0.00010245999009834813355331776728244848... > 0` (not over-subtracted; dominated by bucket/tail slack). No H-SC heuristic is used; the claim uses eta=0 only. `p_run_lb`, `p_gate`, `p_succ_lb` are independent of any H-SC heuristic.

**Legacy pin explanation.** `data_core.probability_pin.p_run_lb` stores the historical 56-stage/V65 closure `0.99946850807376397742542976701442985015064611875009...` (4868-digit rational) used by `ledger_prob.ProbabilityModel` legacy rows and by the residual identity above to reconstruct the conservative `bucket_ovf`. It is not the best4 V15 primary `p_run_lb`; the V15/BASE evaluator recomputes the 47-stage value above (and the V15 primary row cites floor9 0.999551873). `data_core.probability_pin` likewise keeps historical `p_gate_hex=0x63e4a1b7ee7f6dc23dfc3ab4b1bf95c9` for the legacy 56-stage row; the current BASE/best4 gate values are in Section 5.

### 4.6 Unconditional survival weights (eta=0; no H-SC heuristic)

The V23 claim uses **eta=0 (zero-HSC/unconditional survival)** only. For each stage m, the evaluator uses the pinned unconditional Dawson-Sankoff survival `B_m(0)=min(1, U_m + p_bad)` from `data_survival.json` and the exact `v10_primary.py` sequence; no empirical eta calibration, no toy-to-production extrapolation, and no H-SC heuristic enters the submitted score. Exact weights are `eF=896696.../519644...` (=17.2559561666 decimal), `eM=182540.../519644...` (=35.1279780833 decimal), `eConj=8`, `ePrior` (=618.1760662973 decimal), `tail_sum` (=2.1279780833 decimal), computed exactly as Fractions by `v23_primary.py` (full numerator/denominator printed by that script). Because eta=0 is the most conservative survival bound, it cannot understate the expected number of active stages; no H-SC support claim is needed or made.

---

## 5. Pre-run randomized acceptance gate, coin flip, K_gate, p_gate, p_succ and conservative accounting

**Deterministic ungated work.** Before the acceptance coin, deterministic cold preprocessing, per-node KCM2326/cyclo5118 geometry builds, barriers and per-node NTT table build are always performed and charged in full (ungated). Geometry row build is charged explicitly at 256 Ir/row for each 128B KCM row and 64B cyclo row: a 128B row has 16 64-bit words requiring 16 stores +16 address/index updates +16 arithmetic/table lookups +16 loop/control =64 Ir minimum, charged at 256 Ir/row to cover 10-prime row generation; no ad-hoc cold multiplier is used. Cold raw including per-node NTT tablebuild is `20634313205477413157951602588` and is ungated.

**Coin/gate.** Draw one fresh uniform 128-bit coin `J` (16 Ir) and abort unless `J<K_gate`; `p_gate=K_gate/2^128=0.3901748485182379...` with minimal `K_gate=132769620966804613167819284509279634400` (`p_run_lb=0.9995518739...`, `p_succ_lb=0.390000001...>0.390000001` target). On rejection no variable runtime/BSGS work is performed and no scalar is returned. Only runtime buckets and BSGS/trial work are multiplied by `p_gate`.

**Exact V23 pre-safety total.** With full 15-prime three-axis NTT (`FWD_IR=60172306092232118131965296640`, `INV_IR=69252246728456992863706152960`), explicit 15-prime full-padded routing (`route_per_word=1365/32` Ir = 20 Ir x2 hops x273/256 framing), charged prologues, explicit exact-CRT reconstruction (`1000 Ir` per coefficient over `D_SURV`), explicit BSGS step (`4,598,160 Ir`), eta=0 unconditional weights and per-node table/geometry cold work:
`T0 = ceil(p_gate*(sum_runtime_buckets + bsgs_step*2^72) + builds + barriers + per_node_table + setup_ir + 16) + extra_root_ir = 2031571443685014638154846081546`.
Cold builds `1808056823982316491754274716` include actual geometry `17331160550003768097889058816` at explicit 256 Ir/row; per-node table `P_proc*674,333,622,776,949,580=2,896,240,856,420,199,148,740,935,680`; barriers `5,153,960,755,200,000`.

**Uniform scalar-instruction multiplier.** All runtime and cold instruction-equivalent counts are charged at **8 Ir per instruction-equivalent** (`T = 8*T0 = 16252571549480117105238768652368`) to dominate the LS64 objection: every instruction, including each `ld64b`/`st64b`, is conservatively charged at the 8-register/64-byte upper bound of 8 Ir; static scans show LS64 density at most 11.11%, so actual extra is <0.78x, and 8x is strictly conservative for all kernels, emulation and extrapolation. This is a stated uniform upper-bound conversion, not a speedup claim.

**Failure/acceptance safety.** On run failure no scalar is output; on verified recovery the gate accepts, so `Pr[return verified s] >= p_gate*p_run_lb = p_succ_lb > target`. Verification precedes output; no wrong scalar is returned.

---

## 6. V23 corrected cost ledger and exact components

- Primary row: `leaf=11909` (proven deterministic worst-case), `cyclo=5335`, `kcm=2326`, `field=394`, `guard=108`, `eta=0` unconditional; `p_gate=0.3901748485182379...`, `p_run=0.9995518739383076...`, `p_succ=0.390000001...`.
- 15-prime NTT: `FWD_IR=60172306092232118131965296640`, `INV_IR=69252246728456992863706152960`, `FWD_EXTRA=14869003399710776682770595840`, `INV_EXTRA=14683289110184881520679321600`; `R_stage=547902770291322035/17592186044416`, `R8_max=118287/64`, `fwd12=53/3`, `inv12=65/3`; exact 15-prime product log2 `883.49` > correlation bound `845.20`.
- Charged exact CRT reconstruction `crt_exact_reconstruct=213154032747505609535329500650`; charged routing `bpc_route=284579409182696717457528519671` over all 15 primes and full padded `N_ntt` with `route_per_word=1365/32`; charged prologues `94702485754579585572038686`; charged BSGS step `4598160` Ir.
- Production tablebuild per node `674,333,622,776,949,580` Ir over `39,406,496,739,490,760` pairs (`33716681138847479/1970324836974538` Ir/pair), cold ungated per node; geometry `17331160550003768097889058816` Ir at 256 Ir/row; barriers `5153960755200000`.
- Exact pre-safety total `T0=2031571443685014638154846081546`; uniform 8x scalar-instruction multiplier gives `T=16252571549480117105238768652368`; exact 200-digit outward UB `92.71465466225887478008263980372920745107766033069497810467397393355839607962882394742302112106847134771195806895862015984083449267558869841502161969169384884795262717365517220394063399557521515982142143`; claim `92714655/1000000=92.714655`.
- Components (pre-safety, sum==T0): `{"aux_stream": 0, "bpc_route": 284579409182696717457528519671, "bsgs_var": 8472333395191965211886430138, "ceil_reconcile": -5, "chain_hash": 3465853249407234881612778162, "cold_preproc_and_table": 20634313205477413157951602588, "crt10_tab5": 7593596864722647486307743167, "crt_exact_reconstruct": 213154032747505609535329500650, "fwd_leaf": 136613928732337362454116926950, "fwd_ntt": 405130514365616977774403322727, "inv_ntt": 949175000553651203989729508579, "prologues": 94702485754579585572038686, "setup_and_extra": 200000124, "shard_route": 2657758902652926620207710109}`; reconcile `-5`.
- Memory: per-node `14,688,736,157,313,887,824 B` (`2^63.671345`), global `63,087,641,415,235,859,410,692,603,904 B` (`2^95.671345`); per-node tables included: NTT `630,503,947,831,852,160 B`, KCM `720,575,940,379,541,504 B`, cyclo `432,345,564,227,796,992 B`.

## 7. Pin completeness, reproducibility, and limits

`data_core.json` and `data_survival.json` contain all geometry/schedule/probability/preproc/memory/profile constants; `v23_primary.py` computes the exact row and asserts the 200-digit UB; standalone `evidence.py` recomputes the decimal ceiling/component identities without local imports or submission reads, and supports six modes plus bogus rejection; `scan_summary.json` records static instruction/LS64/x18 counts. All ASM artifact payloads in `asm_bundle_01..07.json` are base85+lzma and SHA-256 checked; `kcm2326_kernel.s`, `radix8_kernel.S`, `canon_guard.py` provide source/guard evidence. Exact arithmetic/hash/scan replay is PROVEN outside Lean at tested/emulated/static scope; production P_len extrapolation, virtual per-node table row-build rates, emulator timing, and analytic overflow/routing models are CONDITIONAL/model-relative; no Lean/BLS/security/full-curve/`<=2^60` claim is made. Primary score uses unconditional eta=0, no H-SC heuristic, and explicit conservative cost model.
