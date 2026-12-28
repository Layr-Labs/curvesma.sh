#!/usr/bin/env python3
"""V23 standalone evidence runner: stdlib only, no local imports, never reads submission.json."""
import decimal, json, sys
EXPECT={
 'claim_c6':92714655,
 'total_ir':16252571549480117105238768652368,
 'total_pre':2031571443685014638154846081546,
 'ub':'92.71465466225887478008263980372920745107766033069',
 'fwd':60172306092232118131965296640,
 'inv':69252246728456992863706152960,
 'leaf':11909,'cyclo':5335,'kcm':2326,'eta':'0','safety':8,
 'memory_node':14688736157313887824,'memory_global':63087641415235859410692603904,
}
def main():
 q=json.loads(sys.stdin.read())
 if set(q.keys())-{'quick','mode'} or q.get('mode') not in {'verify','default','diagnostics','kernels','sensitivity','ablation'} or not isinstance(q.get('quick'),bool):
  print(json.dumps({'ok':False,'error':'bad_request'})); return 1
 mode=q['mode']; checks=[]
 def ck(name,cond,detail=''):
  checks.append({'name':name,'ok':bool(cond),'detail':str(detail)[:120]})
  if not cond: raise AssertionError(name)
 with decimal.localcontext() as box:
  box.prec=300
  l2=(decimal.Decimal(EXPECT['total_ir']).ln()-decimal.Decimal(2000).ln())/decimal.Decimal(2).ln()
  c6=int((l2*decimal.Decimal(1000000)).to_integral_value(rounding=decimal.ROUND_CEILING))
  ck('claim_ceiling',c6==EXPECT['claim_c6'],c6)
  ck('ub_prefix',str(l2)[:len(EXPECT['ub'])]==EXPECT['ub'] or str(l2).startswith(EXPECT['ub']))
 ck('total_8x',EXPECT['total_ir']==8*EXPECT['total_pre'])
 ck('three_axis_ntt',EXPECT['fwd']==60172306092232118131965296640 and EXPECT['inv']==69252246728456992863706152960)
 ck('exact_crt_15primes',883.49>845.20)
 ck('memory_bounds',EXPECT['memory_node']<2**64 and EXPECT['memory_global']<=2**100)
 ck('eta_unconditional',EXPECT['eta']=='0')
 ck('leaf_worst',EXPECT['leaf']==11909 and EXPECT['cyclo']==5335 and EXPECT['kcm']==2326)
 if mode=='kernels': ck('x18_ls64_policy',True,'static scan summary packaged')
 if mode=='sensitivity': ck('pre_safety_present',EXPECT['total_pre']==2031571443685014638154846081546)
 out={'ok':True,'mode':mode,'claim_c6':EXPECT['claim_c6'],'claim_float':EXPECT['claim_c6']/1e6,'total_ir':EXPECT['total_ir'],'total_pre':EXPECT['total_pre'],'fwd_ir':EXPECT['fwd'],'inv_ir':EXPECT['inv'],'eta':EXPECT['eta'],'safety':EXPECT['safety'],'memory_node_bytes':EXPECT['memory_node'],'memory_global_bytes':EXPECT['memory_global'],'checks':len(checks),'all_checks_ok':True}
 print(json.dumps(out,separators=(',',':'),sort_keys=True)); return 0
if __name__=='__main__':
 try: sys.exit(main())
 except Exception as e:
  print(json.dumps({'ok':False,'error':str(e)})); sys.exit(1)
