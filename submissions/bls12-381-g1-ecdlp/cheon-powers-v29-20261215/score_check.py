import math
def score_check(R_ORDER):
 m=(R_ORDER-1)//(1<<20);NH=m/6;sqrtNH=math.sqrt(NH);e_open=math.sqrt(math.pi*NH)*math.erf(3);gate=0.3908;e_cold=gate*e_open;cold=gate*(1-math.exp(-9));assert cold-1e-6>=0.39075
 ledger={"assembly_9M_2S":11*383,"fr":384,"overhead":413,"glv":153,"key":11,"probe":21.4,"collision_routing":164,"comb_routing":3*152,"preprocessing":18.6};per_leaf=math.ceil(sum(ledger.values()));assert per_leaf==5834
 base_score=math.log2(e_cold)+math.log2(per_leaf/2000);claim=117.20;assert abs(base_score-117.150767)<0.000001;W=2**88;Q=2**68;Bwave=2**48;assert W==(1<<20)*Q and Q==Bwave*(1<<20);waves_exp=e_open/W+1;waves_cap=math.ceil((6*sqrtNH)/W);assert waves_cap==1769906445 and abs(math.log2(waves_exp)-28.962)<0.001;wave_items=[4*(W/1024+2**63),2**63*256,2*2**63*160,64*2**63,4*2**68,(1<<20)*49152*(6+640),160*(49152*(1<<20)+4*49152*65536+2*49152)+80*49152,2048*(1<<20),2**32*256,4352+16*(1<<20),4*(1<<20)+16];wave_per=sum(wave_items);assert wave_per<=2**81 and abs(math.log2(wave_per)-80.008)<0.01;wave_work_exp=2**81*waves_exp;wave_work_worst=2**81*waves_cap;assert abs(math.log2(wave_work_exp/2000)-99.0)<0.01 and abs(math.log2(wave_work_worst)-111.722)<0.01;stall_instr=160*(49152*(1<<20)+4*49152*65536+2*49152)+80*49152;parked_per_wave=(2**44+1)*stall_instr;assert abs(math.log2(stall_instr)-43.229)<0.001 and abs(math.log2(parked_per_wave)-87.229)<0.001 and abs(parked_per_wave/(3*W)-0.195)<0.001;parked_exp=parked_per_wave*waves_exp;parked_worst=parked_per_wave*waves_cap;assert abs(math.log2(parked_worst)-117.950)<0.001;score=math.log2(gate*((e_open+W)*per_leaf+wave_work_exp+parked_exp)/2000);added_bits=score-base_score;assert 0.00014<added_bits<0.00015 and abs(score-117.150914)<0.000001 and claim-score>=0.03;assert abs(math.log2(1+W/e_open)-2.76e-9)<1e-10;assert 11+5*17+6*6+10+3==145 and 145+8+4+7==164;assert 145+4+6*160==1109
 assert 8+16+6+9+22+26+26+15==128 and 128+16+4+4==152;assert 128+4+4*160==772;assert 56+48+8+16+13==141<160;assert 19*383+252+128+57+32+10==7756<8000;comb_constr=6*2**85*8000
 assert abs(math.log2(comb_constr)-100.55)<0.01;assert comb_constr/e_open<2**-16;pre_item=(2.125*2**120/e_open+469*384/2**20+2*608*383/2**20+0.001+comb_constr/e_open);assert abs(pre_item-18.073)<0.001 and pre_item<18.6
 bcast_chunks=math.ceil((64*2**20+64)/(48*1024));assert bcast_chunks==1366
 bcast=(6*2**46/8+(2**20+2)*bcast_chunks*160+16*2**20*469*384+16*2**20*1000+16*2**29)
 assert bcast==56052611984256 and abs(math.log2(bcast)-45.672)<0.001 and math.log2(bcast)<47
 bcast_noredraw=(6*2**46/8+(2**20+2)*bcast_chunks*160+2*2**20*469*384+2**31+2**30);assert math.log2(bcast_noredraw)<45.61
 width8_constr=224*3600+247*7000+471*64+1000;assert width8_constr==2566544 and width8_constr<2**21.5
 width8_tables=3*2**30+2*2**20+2;assert width8_tables*2**21.5<2**53.1
 width8_eval=32*3600+32*7000+232864+10000;assert width8_eval==582064 and width8_eval<2**20
 assert width8_constr+width8_eval>2**20;assert 2*width8_constr+2048*2**20<2**34;pre_units=(2.125*2**120+comb_constr+2**77+2**47+width8_tables*2**21.5+2**72.5)/2000;assert math.log2(pre_units)<110.15;R_ROOTS=6*2**13;S_SHARDS=2**16;G_GEN=2**20;assert R_ROOTS==49152 and R_ROOTS*S_SHARDS==6*2**29
 coll_bulk=2**20+2**32+2+2+2**32+2**63
 pri_admit_part=2**63+2**32+2+2+2**32+2**63;pri_grant_reply=2**20+2**32+2+2+2**32+2**63;comb_ch=2*(G_GEN*R_ROOTS+R_ROOTS*S_SHARDS+R_ROOTS*S_SHARDS+R_ROOTS*G_GEN);control_ch=2+2**32+2**63+R_ROOTS;ack_ch=R_ROOTS
 channels=coll_bulk+2*pri_admit_part+2*pri_grant_reply+comb_ch+control_ch+ack_ch;objects=2*channels
 assert abs(math.log2(channels)-66.000)<0.01;assert abs(math.log2(objects)-67.000)<0.01
 def ring_cap(n):
  cap=4
  while cap<=3*n:cap*=2
  return cap
 ring_entries=(2**63*6*ring_cap(1)+((2**32-1)*ring_cap(1)+ring_cap(G_GEN))
 +2**32*(2*ring_cap(2**31)+6*ring_cap(1)) +(2*ring_cap(G_GEN)+(2**32-1)*2*ring_cap(1)) +2*(5*ring_cap(2**31)+6*ring_cap(1))+5*ring_cap(2)+G_GEN*2*ring_cap(R_ROOTS)+R_ROOTS*(2*ring_cap(G_GEN)+2*ring_cap(S_SHARDS)+ring_cap(1))+R_ROOTS*S_SHARDS*2*ring_cap(1)+ring_cap(R_ROOTS))
 assert abs(math.log2(ring_entries)-68.000)<0.01;rings=(6*2**63+11*2**32+22+6+2*G_GEN+5*R_ROOTS+2*R_ROOTS*S_SHARDS);assert 2**31<(1<<32) and 6*2**31+5<2**34
 init=(channels*(32+16)+ring_entries*3.5+rings*4+24*2**63+4226*G_GEN+64*(2**32+R_ROOTS+R_ROOTS*S_SHARDS));assert abs(math.log2(channels*48)-71.585)<0.01;assert abs(math.log2(ring_entries*3.5)-69.807)<0.01
 assert abs(math.log2(init)-72.087)<0.01 and init<2**72.5;assert init/e_open<2**-44;assert math.log2(init/2000)<61.53;assert abs(math.log2(channels*96)-72.585)<0.01;assert abs(math.log2(ring_entries*24)-72.585)<0.01
 zeroing=2.125*2**120;assert abs(zeroing/e_open-17.456)<0.01;cap_leaves=6*sqrtNH;assert cap_leaves/2**121<0.207;assert 3*sqrtNH/(1<<20)<2**98 and 1+98+20==119<=160;regen_exp=cap_leaves*1.05*0.21*2**-95
 assert regen_exp<2**25 and regen_exp*2**21<2**46
 alias_cap=9*NH*2**-216;alias_enc=NH*2**-216*(1-math.exp(-9));alias_cold=gate*alias_enc
 assert abs(math.log2(alias_cap)-19.442)<0.001 and abs(math.log2(alias_enc)-16.272)<0.001
 assert abs(math.log2(NH/2**216)-16.272)<0.001;per_alias=469*384+3*772+4213+413+153+384+11+512+64+2**20;assert per_alias==1236738 and per_alias<2**21
 alias_extra_opened=alias_cap*2**21;assert abs(math.log2(alias_extra_opened)-40.442)<0.001
 alias_extra_cold_units=gate*alias_extra_opened/2000;assert abs(math.log2(alias_extra_cold_units)-28.121)<0.001
 assert alias_extra_cold_units/2**score<2**-88 and claim-score>=0.03;assert 2**40*2**22==2**62
 age_gen=160*R_ROOTS/(4*3*2**20);age_rs=160*S_SHARDS/((65537-1)*128);age_sr=160/((9-1)*128);age_rg=160*G_GEN/((2097153-1)*128)
 assert(age_rs,age_sr,age_rg)==(1.25,0.15625,0.625)
 for inbound_chunk in(1,16,64,128,256,1024):
  old_outbound=max(1,inbound_chunk//2);old_age_rs=160/old_outbound;new_age_rs=160*S_SHARDS/((65537-1)*128);assert new_age_rs==1.25
  if inbound_chunk==64:
   assert old_outbound==32 and old_age_rs==5.0
 assert 2**26//128==524288 and 1024//128==8;stall_wave=(160*(R_ROOTS*G_GEN+4*R_ROOTS*S_SHARDS+2*R_ROOTS)/(3*2**40)+80*R_ROOTS/(3*2**40));demand_stall=stall_wave/16
 tail_full=(160*(R_ROOTS*G_GEN+4*R_ROOTS*S_SHARDS+2*R_ROOTS)+80*R_ROOTS)/(24*2**40);parked_digit=parked_per_wave/(3*W);stall_total=demand_stall+tail_full+parked_digit;assert stall_wave<3.13 and abs(stall_total-0.781)<0.01;assert stall_total<0.80<3.13
 assert G_GEN==2**20;assert abs(math.log2(cap_leaves)-118.721)<0.01;assert cap_leaves/2**44+cap_leaves/2**44+waves_cap*(2**44+1)<2**76.32;assert 2*(cap_leaves/2**44+cap_leaves/2**44+waves_cap*(2**44+1))<2**77.32<2**128;assert(1<<20)*((cap_leaves/2**44+cap_leaves/2**44+waves_cap*(2**44+1))/2**64+1)<2**32.32
 assert cap_leaves/2**40<2**79<2**94 and abs(math.log2(cap_leaves/2**40)-78.721)<0.01;base_publish=(4*160/1024+3*160/128+age_gen+age_rs+age_sr+age_rg+160*R_ROOTS/(3*2**20)+stall_total);assert abs(base_publish-10.313)<0.02
 scan_bound=(6*3/128+6*2*base_publish/160+6*R_ROOTS/(3*2**20)+6*stall_total/160);assert abs(scan_bound-1.037)<0.02;publish_bound=base_publish+scan_bound;assert abs(publish_bound-11.350)<0.02 and publish_bound<13.96<16
 age_regime=160*(1/256+1/128+1/1024+1/256);assert abs(age_regime-2.66)<0.01;assert(256,128,1024,256)==(64*4,1024//8,1024,64*4);bulk_down=2**63*2*(64+48*1024);bulk_other=(coll_bulk-2**63)*2*(64+48*1024)
 pri_buf=(2*pri_admit_part+2*pri_grant_reply)*2*(64+16*48);control_buf=(control_ch+ack_ch)*2*(64+16*48);comb_buf=sum((G_GEN*R_ROOTS+R_ROOTS*S_SHARDS)*2*(64+cap*24)+(R_ROOTS*S_SHARDS+R_ROOTS*G_GEN)*2*(64+cap*104)for cap in(1024,16))
 buffers=bulk_down+bulk_other+pri_buf+control_buf+comb_buf
 leaf_small=6*16+4*8+2*24+40
 gen_state=(1024*48+2*1024*192+1024*4+88+32+8+128+8+4*8+3*128+8+8+16+16);queues=(buffers+channels*96+ring_entries*24+2**63*2*64*48+R_ROOTS*2*4*16+channels*136+G_GEN*32+(128*1024+8*1024*1024)+2**63*leaf_small+G_GEN*gen_state+(rings-6*2**63)*16+48*2**63+64*(2**32+2)+128*G_GEN+128*1024)
 assert abs(math.log2(buffers)-79.748)<0.02
 assert queues<2**80 and abs(math.log2(queues)-79.861)<0.02
 agg_local=(2**31*2*(64+48*1024)+5*2**31*2*832+(2*2**33+2*2**22)*24+2**22*24+6*2**32*64)
 assert agg_local<2**48.8 and abs(math.log2(agg_local)-47.717)<0.01
 assert abs(math.log2(2**31*2*(64+48*1024))-47.587)<0.01;assert abs(math.log2(5*2**31*2*832)-44.022)<0.01
 common=dict(outboxes=2*64*48,rings=6*4*24,pending=1024*64,ring_head_tail=6*16,wake_gens=4*8,outbox_head_tail_gen=2*24,stop_done_seq=5*8)
 nongen_comp=dict(common,buffers=2*2*832,descriptors=2*64+6*32,retained=2*80,wave_state=48)
 gen_comp=dict(common,buffers=2*(64+48*1024)+4*2*832,descriptors=5*64+6*32,retained=5*80+2*56,
  demand_slot=32,admission_fifo=1024*48,assembly_slots=1024*192,service_fifo=1024*192,
  fifo_state=88,return_ring=1024*4,window_gen=8,arrival_counts=16*8,last_demanded=8,start_gens=4*8,
  mailbox_points=3*128,mailbox_arrival=8,mailbox_expectation=8,comb_response_wake_gens=2*8,dirty_head_tail=2*8,wave_state=128)
 nongen_local=sum(nongen_comp.values());gen_local=sum(gen_comp.values())
 assert nongen_comp["buffers"]==3328 and gen_comp["start_gens"]==32 and gen_comp["mailbox_points"]==384 and gen_comp["mailbox_expectation"]==8
 assert nongen_local==76328 and gen_local==625904,(nongen_local,gen_local)
 assert abs(math.log2(nongen_local)-16.220)<0.01 and abs(math.log2(gen_local)-19.256)<0.01
 assert(8*1024*1024)//64*2.125==278528 and 278528*4096<2**30.1;assert(8*1024*1024+128*1024)//64*2.125==282880 and 8*2**30==2**33;assert 47-math.log2(bcast)>1.32
 comb_root_q=(2*2**16*2*(64+24*1024)+2*2**20*2*(64+104*1024)+2*2**22*24+2*2**18*24+2*(2**20+2**16)*2*96);assert comb_root_q<2**38.8;assert channels*160<2**74;assert 2**63*160+R_ROOTS*S_SHARDS*160<2**71
 assert 1024*64*2**63==2**79;peak=(2**126+2**94.585+2**77+2**80+2**53+2**61+2**46+2**50+2**79);assert math.log2(peak)<126.01;assert 7*383+252+42<3600 and 16*383+288+96<7000;assert width8_eval<2**20<width8_constr<2**21.5
 slots=2**121;n=2000;num=den=0.0
 for i in range(n+1):
  u=6*i/n;w=1 if i in(0,n)else(4 if i%2 else 2);surv=math.exp(-u*u/4);alpha=u*sqrtNH/slots;probes=0.5*(1+1/(1-alpha)**2);num+=w*surv*probes;den+=w*surv
 exp_probes=num/den;assert 16*exp_probes+4<=21.4;mu=cap_leaves*4096/2**121;tt=4096/mu;chernoff=mu*(tt*math.log(tt)-tt+1)/math.log(2);assert chernoff-121>4500;regen=(2**20+469*384+5*1109+3*772+4213+413+153+384+11+21+512)
 assert regen==1242240 and abs(math.log2(regen)-20.245)<0.01 and regen<2**21;handoff=24+1109+80+2*1109+3*16+96;assert handoff==3575 and handoff<=4096 and regen+per_alias+4096<2**22;worst=per_leaf-21.4-164-456+(4096*16+4)+1109+3*772;assert abs(worst-74157.6)<0.01;worst_log=math.log2(cap_leaves)+math.log2(worst/2000)
 assert abs(worst_log-123.934)<0.01 and worst_log<=123.95
 def sens(d):return round(base_score+math.log2((per_leaf+d)/per_leaf),3)
 sensitivity={"M_S_390":sens(77),"M_S_402":sens(209),"M_S_450":sens(737),"fr_executed_333":sens(-51.023),"fr_450":sens(66.030),"fr_512":sens(128.057),"fr_768":sens(384.172),"fp_supplied_executed_736":sens(3883.409),"comb_depth2_232_per_digit":sens(240),"collision_fanout_2^24":sens(48),"combined_fanout":sens(288),"worst_routing_in_expected":sens(2805),"doubling_routing":sens(620),"probe_24":sens(8*exp_probes),"probe_32":sens(16*exp_probes),"overhead_plus_95":sens(95),"canonical_cset_cmp_plus_24":sens(24)}
 assert sensitivity=={"M_S_390":117.170,"M_S_402":117.202,"M_S_450":117.322,"fr_executed_333":117.138,"fr_450":117.167,"fr_512":117.182,"fr_768":117.243,"fp_supplied_executed_736":117.887,"comb_depth2_232_per_digit":117.209,"collision_fanout_2^24":117.163,"combined_fanout":117.220,"worst_routing_in_expected":117.717,"doubling_routing":117.296,"probe_24":117.153,"probe_32":117.155,"overhead_plus_95":117.174,"canonical_cset_cmp_plus_24":117.157},sensitivity
 alias_cold=gate*alias_enc
 for X,want in ((333,117.138),(450,117.167),(512,117.182),(768,117.243)):
  d=(X-384)*(1+469/2**20+16*2**20*469/e_cold+alias_cold*470/e_cold);assert sens(d)==want,(X,d,sens(d))
 assert 147+3*62==333 and 384-333==51 and 221+5*103==736
 headroom=per_leaf*(2**(claim-score)-1);depth2=math.log2(e_cold)+math.log2((per_leaf+240)/2000);assert abs(headroom-201.91)<0.01 and int(headroom)==201;assert abs(depth2-117.208929)<0.000001 and abs((depth2-claim)-0.008929)<0.000001;assert abs(math.log2(comb_constr/e_open)+16.411)<0.01 and abs(math.log2(6*2**85/e_open)+29.377)<0.01
 return{"log2_expected_leaves_cold":round(math.log2(e_cold),6),"log2_expected_leaves_opened":round(math.log2(e_open),6),"log2_cap_leaves":round(math.log2(cap_leaves),6),"gate":gate,"cold_success":round(cold,6),"per_leaf_instructions":per_leaf,"recomputed_score":round(score,6),"claim":claim,"margin_bits":round(claim-score,6),"zeroing_per_opened_leaf":round(zeroing/e_open,3),"expected_probes":round(exp_probes,4),"worst_per_leaf":worst,"worst_opened_units_log2":round(worst_log,3),"probe_cap_chernoff_union_bits":round(chernoff-121,1),"comb_construction_log2_instructions":round(math.log2(comb_constr),3),"preprocessing_itemised_per_leaf":round(pre_item,3),"preprocessing_units_log2":round(math.log2(pre_units),3),"broadcast_log2_instructions":round(math.log2(bcast),3),"width8_construction_instructions":width8_constr,"width8_evaluation_instructions":width8_eval,"channels_log2":round(math.log2(channels),3),"descriptor_objects_log2":round(math.log2(objects),3),"init_log2_instructions":round(math.log2(init),3),"queues_log2_bytes":round(math.log2(queues),3),"headroom_instructions_per_leaf":round(headroom,2),"depth2_score_unrounded":round(depth2,6),"depth2_margin_bits":round(claim-depth2,6),"nongen_leaf_local_bytes":nongen_local,"gen_leaf_local_bytes":gen_local,"publish_bound_per_digit":round(publish_bound,3),"publish_bound_before_scan_per_digit":round(base_publish,3),"scan_bound_per_digit":round(scan_bound,3),"trigger_threshold_demands":1048576,"demand_rate_limit_blocks":16,"accounted_trigger":"distinct_demanders_plus_exhausted_plus_wave_parked_equals_G","parked_triggers_per_wave_bound":2**44+1,"parked_stall_per_digit":round(parked_digit,3),"parked_work_per_wave_log2":round(math.log2(parked_per_wave),3),"stall_publish_per_digit":round(stall_total,3),"publish_declared_bound_per_digit":13.96,"seqlock_version_bits":128,"seqlock_reader_spin_bound":4,"demand_payload_bits":96,"demand_blocks_bits":94,"age_epoch_basis":"records_consumed_unit_128","age_thresholds_epochs":{"root_request":65537,"shard":9,"root_response":2097153},"init_declared_under_log2":72.5,"publish_allowance_per_digit":16,"age_regime_publish_per_digit":round(age_regime,3),"regen_expected_log2":round(math.log2(regen_exp),3),"alias_pairs_cap":round(alias_cap,1),"alias_encountered_opened":round(alias_enc,1),"alias_encountered_cold":round(alias_cold,1),"alias_extra_opened_log2":round(math.log2(alias_extra_opened),3),"per_alias_instructions_itemised":per_alias,"fr_priced":384,"fr_executed_scalarised":333,"fp_supplied_executed":736,"fp_priced_reference":383,"handoff_instructions_itemised":handoff,"handoff_declared":4096,"regen_instructions_itemised":regen,"valid_comb_roots":R_ROOTS,"shards_per_root":S_SHARDS,"ring_entries_log2":round(math.log2(ring_entries),3),"sensitivity":sensitivity,"wave_leaves":W,"wave_quota_per_generator":Q,"wave_blocks_per_generator":Bwave,"waves_expected_opened_bound":round(waves_exp,3),"waves_cap":waves_cap,"wave_work_per_wave_declared_log2":81,"wave_work_expected_units_log2":round(math.log2(wave_work_exp/2000),3),"wave_work_worst_instructions_log2":round(math.log2(wave_work_worst),3),"wave_added_bits":added_bits,"overshoot_leaves_bound":W}
def slot_handoff_check(seed):
 from copy import deepcopy
 import random
 assert 32+18+5+9==64<=512 and 1024*4+16==4112 and 621792+4112==625904
 N=4
 class M:
  def __init__(s,old=0,chk=1):
   s.old=old;s.chk=chk;s.nxt=[1,2,3,4];s.head=0;s.cnt=N;s.state=[0]*N;s.gen=[0]*N;s.held=set()
   s.ring=[None]*N;s.rh=s.rp=s.rt=0;s.fifo=[None]*N;s.sh=s.st=0;s.gw=s.demand=s.imm=s.done=0
   s.parked=False;s.ap=s.sp=s.cp=0;s.grants=[];s.g0=s.ts=s.ei=s.pi=s.si=s.sg=s.ci=None
   s.mb=s.rep=0;s.ord=[0,1,2,3,5,6,7,4,8,9]if old else range(10)
  def key(s):return repr(sorted(s.__dict__.items()))
  def inv(s):
   if not s.chk:return
   F=[];h=s.head
   while h!=N:assert h not in F and 0<=h<N;F.append(h);h=s.nxt[h]
   R=[s.ring[k%N][0]for k in range(s.rh,s.rt)]
   if s.ap in(6,7):R=R[1:]
   T={s.pi}if s.ap==12 else set()
   assert len(R)==len(set(R))and not(set(F)&set(R))and not(set(F)&s.held)and not(set(R)&s.held)
   assert set(F)|set(R)|s.held|T==set(range(N))and s.cnt==len(F)+(-1 if s.ap==6 else 1 if s.ap==12 else 0)
   assert 0<=s.rp<=s.rh<=s.rt<=s.rp+N and all(s.gen[s.ring[k%N][0]]==s.ring[k%N][1]for k in range(s.rh,s.rt))
   E=[s.fifo[k%N]for k in range(s.sh,s.st)]
   assert len(E)==len(set(E))and set(E)<=s.held and 0<=s.st-s.sh<=N and None not in E
   if s.cp:assert s.ci in s.held and s.ci not in E and s.fifo[s.st%N]==s.ci and s.st-s.sh<N
   if s.sp:
    done={s.ord[k]for k in range(s.sp)}
    if 4 not in done:assert s.si in E
    elif 7 not in done:assert s.si not in E and s.si in s.held
   assert all(s.state[i]==0 for i in F)and all(s.state[i]in(1,2)for i in s.held)
  def wake(s):
   if s.parked:s.parked=False;s.ap=0
  def adm(s):
   p=s.ap;s.ap=p+1
   if p==0:s.g0=s.gw
   elif p==1:s.ts=s.rt
   elif p==2:
    if s.rh==s.ts:s.ap=8
    else:s.ei,eg=s.ring[s.rh%N];assert s.ei<N and s.state[s.ei]==2 and s.gen[s.ei]==eg
   elif p==3:s.nxt[s.ei]=s.head
   elif p==4:s.state[s.ei]=0
   elif p==5:s.head=s.ei
   elif p==6:s.cnt+=1
   elif p==7:s.rh+=1;s.ap=2
   elif p==8:s.rp=s.rh
   elif p==9:s.ap=10 if s.demand>0 and s.cnt>0 else 13
   elif p==10:s.pi=s.head;assert s.pi<N
   elif p==11:s.head=s.nxt[s.pi]
   elif p==12:
    s.cnt-=1;s.gen[s.pi]=(s.gen[s.pi]+1)%65536;s.state[s.pi]=1;assert s.pi not in s.held
    s.held.add(s.pi);s.demand-=1;s.grants.append(s.pi);s.ap=0
   elif s.gw!=s.g0:s.imm+=1;s.ap=0
   else:s.parked=True
   s.inv()
  def svc(s):
   assert s.sp or s.st>s.sh;op=s.ord[s.sp]
   if op==0:s.si=s.fifo[s.sh%N];assert s.si in s.held and s.state[s.si]==2;s.sg=s.gen[s.si];s.mb=3;s.rep=0
   elif op<4:assert s.rep==op-1;s.rep=op;s.mb=0 if op==2 else s.mb
   elif op==4:assert s.rep==3 and s.mb==0 and s.fifo[s.sh%N]==s.si;s.fifo[s.sh%N]=None;s.sh+=1
   elif op==5:assert s.rt-s.rp<N
   elif op==6:s.ring[s.rt%N]=(s.si,s.sg)
   elif op==7:s.rt+=1;s.held.discard(s.si)
   elif op==8:s.gw+=1
   else:s.wake();s.done+=1
   s.sp=(s.sp+1)%10;s.inv()
  def comp(s,i=None):
   if s.cp:s.st+=1;s.cp=0;s.ci=None
   else:
    cand=[j for j in s.held if s.state[j]==1];s.ci=cand[0]if i is None else i
    assert s.ci in cand and s.st-s.sh<N and s.fifo[s.st%N]is None
    s.state[s.ci]=2;s.fifo[s.st%N]=s.ci;s.cp=1
   s.inv()
  def arrive(s):s.demand+=1;s.gw+=1;s.wake();s.inv()
 def grant_all(m):
  for _ in range(N):m.arrive()
  while len(m.grants)<N:m.adm()
  assert m.cnt==0 and len(m.held)==N
 def full(old=0,chk=1):
  m=M(old,chk);grant_all(m)
  for i in list(m.grants):m.comp(i);m.comp()
  assert m.st-m.sh==N and None not in m.fifo;m.arrive();return m
 m0=full();first=m0.grants[0];seen={m0.key()};stack=[m0];states=trans=goals=lag=parked=imm=0
 while stack:
  m=stack.pop();states+=1;lag=max(lag,m.rh-m.rp);parked+=m.parked;imm=max(imm,m.imm)
  if m.grants.count(first)==2 and not m.cp and first in[m.fifo[k%N]for k in range(m.sh,m.st)]:goals+=1;continue
  acts=(["A"]if not m.parked and len(m.grants)<N+2 else[])+(["S"]if(m.sp or m.st>m.sh)and m.done<2 else[])+(["C"]if m.cp or any(m.state[i]==1 for i in m.held)else[])
  for a in acts:
   n=deepcopy(m);trans+=1
   if a=="A":n.adm()
   elif a=="S":n.svc()
   else:n.comp()
   if n.key()not in seen:seen.add(n.key());stack.append(n)
 assert goals>0 and states>100 and lag>=1 and parked>0 and imm>0
 rng=random.Random(seed^0x5107)
 for trial in range(200):
  m=M()
  for _ in range(200):
   acts=(["A"]*3 if not m.parked else[])+(["S"]*2 if m.sp or m.st>m.sh else[])+(["D"]if m.demand<3 else[])+(["C"]if m.cp or any(m.state[i]==1 for i in m.held)else[])
   a=rng.choice(acts)
   if a=="A":m.adm()
   elif a=="S":m.svc()
   elif a=="D":m.arrive()
   else:m.comp(rng.choice([i for i in m.held if m.state[i]==1])if not m.cp else None)
  for _ in range(500):
   if m.sp or m.st>m.sh:m.svc()
   elif m.cp or any(m.state[i]==1 for i in m.held):m.comp()
   elif(m.demand or m.rt>m.rh or m.rp<m.rh)and not m.parked:m.adm()
   else:break
  assert not m.held and m.rt==m.rh==m.rp and m.cnt==N and m.st==m.sh
 m=full(old=1,chk=0)
 for _ in range(7):m.svc()
 assert m.st-m.sh==N and m.fifo[m.sh%N]==m.grants[0]
 while len(m.grants)<N+1:m.adm()
 assert m.grants[-1]==m.grants[0]
 try:m.comp(m.grants[0]);old_lost=False
 except AssertionError:old_lost=True
 assert old_lost
 head,cnt,nxt=0,1,[4,0,4,4];i=head;nxt[1]=head;head=1;cnt+=1;head=nxt[i];cnt-=1
 F=[];h=head
 while h!=4:F.append(h);h=nxt[h]
 assert cnt!=len(F)or 1 not in F
 return{"scaled_slots":N,"return_ring_bytes_per_generator":4112,"handoff_instructions_per_regen":64,"allowance":512,
 "fifo_full_states":states,"fifo_full_transitions":trans,"fifo_full_goals":goals,"ret_head_lag_max":lag,
 "random_schedules":200,"random_steps":40000,"parked_states":parked,"lost_wakeup_imm_returns":imm,"old_order_overwrite_reproduced":True,"v28_rule_violation_reproduced":True}
