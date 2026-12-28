#!/usr/bin/env python3
import decimal,json,sys
R=int('73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001',16)
K=(39*R+99)//100
R_ITER=100*383+1024
WN=K*R_ITER; WD=2000
EXPECT=257795974; UB='257.7959736157365417183904764956103844207393226513923163950000971775688086216141929493639379509590904713'
def main():
 q=json.loads(sys.stdin.read())
 if set(q.keys())-{'quick','mode'} or q.get('mode') not in {'verify','default','diagnostics','kernels','sensitivity','ablation'} or not isinstance(q.get('quick'),bool):
  print(json.dumps({'ok':False,'error':'bad_request'})); return 1
 ck=[]
 def c(n,cond):
  ck.append({'name':n,'ok':bool(cond)})
  if not cond: raise AssertionError(n)
 c('success_ge_39',100*K>=39*R and (K-1)*100<39*R)
 c('K_lt_r',0<K<R)
 c('R_iter',100*383+1024==39324)
 c('R_total',WN==K*39324)
 with decimal.localcontext() as box:
  box.prec=150
  l2=(decimal.Decimal(WN).ln()-decimal.Decimal(WD).ln())/decimal.Decimal(2).ln()
  c6=int((l2*decimal.Decimal(1000000)).to_integral_value(rounding=decimal.ROUND_CEILING))
  ub=str(l2.quantize(decimal.Decimal(1).scaleb(-100),rounding=decimal.ROUND_CEILING))
  c('claim',c6==EXPECT); c('ub',ub==UB)
 print(json.dumps({'ok':True,'mode':q['mode'],'claim_c6':c6,'claim_float':c6/1e6,'K':str(K),'r':str(R),'R_iter':R_ITER,'R_total':str(WN),'W_num':str(WN),'W_den':WD,'success_probability':'0.39','memory_bytes':2048,'checks':len(ck),'all_checks_ok':True},separators=(',',':'),sort_keys=True)); return 0
if __name__=='__main__':
 try: sys.exit(main())
 except Exception as e:
  print(json.dumps({'ok':False,'error':str(e)})); sys.exit(1)
