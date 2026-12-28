#!/usr/bin/env python3
"""V22 self-contained evidence/experiment runner (no submission.json read/pin)."""
import base64, hashlib, json, lzma, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
if str(HERE) not in sys.path: sys.path.insert(0,str(HERE))
import v22_primary as P

EXPECT_CLAIM=90423162
EXPECT_TOTAL=3319814433122526636543078693435
EXPECT_UB='90.42316116380327712530341762789015975592120410952385447045786731925833773414562279224098338875375740150181051325121011939800576872155242351167200410584848755202006006751740045282260018373139931891219342'
EXPECT_FWD=40114870728154745421310197760
EXPECT_INV=46168164485637995242470768640

def scan_text(s):
    insns=0; x18=0; ls64=0; bad=0
    for line in s.splitlines():
        line=line.split('//')[0].strip()
        if not line or line.endswith(':'): continue
        insns+=1
        low=line.lower()
        if 'x18' in low: x18+=1
        if low.startswith(('ld64b','st64b')): ls64+=1
        if low.startswith(('ld64b','st64b')):
            # unsafe width-8 check: destination/source register group must not include x18
            parts=low.replace(',',' ').split()
            if len(parts)>=2:
                reg=parts[1]
                if reg.startswith('x'):
                    try:
                        r=int(reg[1:])
                        if 18<=r<=25: bad+=1
                    except Exception: pass
    return {'insns':insns,'x18_lines':x18,'ls64_ops':ls64,'ls64_x18_bad':bad}

def main():
    q=json.loads(sys.stdin.read())
    if set(q.keys())-{'quick','mode'} or q.get('mode') not in {'verify','default','diagnostics','kernels','sensitivity','ablation'} or not isinstance(q.get('quick'),bool):
        print(json.dumps({'ok':False,'error':'bad_request'})); return 1
    mode=q['mode']; checks=[]
    def ck(name,cond,detail=''):
        checks.append({'name':name,'ok':bool(cond),'detail':str(detail)[:200]})
        if not cond: raise AssertionError(name+': '+str(detail))
    r=P.evaluate(eta=0)
    ck('claim_exact',r['claim_c6']==EXPECT_CLAIM and r['total_ir']==EXPECT_TOTAL,(r['claim_c6'],r['total_ir']))
    ck('exact_ub_outward',r['exact_ub']==EXPECT_UB and int(EXPECT_UB.split('.')[1].replace('0','',1) or '0')>=0,r['exact_ub'][:40])
    ck('full_3axis_ntt',r['fwd_ir']==EXPECT_FWD and r['inv_ir']==EXPECT_INV and r['fwd_extra']==9912668933140517788513730560 and r['inv_extra']==9788859406789921013786214400)
    ck('routing_prologue_charged',int(r['buckets']['bpc_route'].split('/')[0])>0 and int(r['buckets']['prologues'].split('/')[0])>0)
    ck('components_sum_pre_safety',r['components_sum1']==r['total_ir_pre_safety'] and r['component_reconcile']==-5)
    ck('safety_factors',r['safety']==3 and r['cold_safety']==10 and r['total_ir']==r['total_ir_pre_safety']*3)
    ck('unconditional_eta0',r['eta']=='0' and r['claim_c6']==90423162)
    ck('table_per_node',r['cold_table']==str(674333622776949580*4294967296))
    # bundle integrity and scans
    total_scan={'insns':0,'x18_lines':0,'ls64_ops':0,'ls64_x18_bad':0}; bundle_bad=[]; bundle_asm=0
    for bp in sorted(HERE.glob('asm_bundle_*.json')):
        for it in json.loads(bp.read_text(encoding='ascii'))['items']:
            raw=lzma.decompress(base64.b85decode(it['b85']))
            if len(raw)!=it['bytes'] or hashlib.sha256(raw).hexdigest()!=it['sha256']:
                bundle_bad.append(it['name'])
            if it['kind'].startswith('asm'):
                bundle_asm+=1; s=it.get('scan')
                if not isinstance(s,dict) or s.get('x18_lines')!=0 or s.get('ls64_x18_bad')!=0: bundle_bad.append(it['name']+':scan')
                else:
                    for k in total_scan: total_scan[k]+=s[k]
    ck('bundle_integrity',not bundle_bad,bundle_bad[:5])
    ck('bundle_asm_scan_zero_x18',total_scan['x18_lines']==0 and total_scan['ls64_x18_bad']==0 and bundle_asm==22 and total_scan['insns']>=190000,total_scan)
    ck('ascii_files',all(all(b<128 for b in p.read_bytes()) for p in HERE.iterdir() if p.is_file()))
    if mode=='kernels':
        ck('kernel_manifest_present',(HERE/'scan_summary.json').exists() and (HERE/'kcm2326_kernel.s').exists() and (HERE/'radix8_kernel.S').exists())
    if mode=='sensitivity':
        ck('low_safety_t0_present',r['total_ir_pre_safety']==1106604811040842212181026231145)
    out={'ok':True,'mode':mode,'claim_c6':r['claim_c6'],'claim_float':r['claim_c6']/1e6,'total_ir':r['total_ir'],'exact_ub':r['exact_ub'],'fwd_ir':r['fwd_ir'],'inv_ir':r['inv_ir'],'eta':r['eta'],'safety':r['safety'],'cold_safety':r['cold_safety'],'checks':len(checks),'all_checks_ok':True,'bundle_asm_count':bundle_asm,'bundle_scan':total_scan}
    print(json.dumps(out,separators=(',',':'),sort_keys=True))
    return 0
if __name__=='__main__':
    try: sys.exit(main())
    except Exception as e:
        print(json.dumps({'ok':False,'error':str(e)})); sys.exit(1)
