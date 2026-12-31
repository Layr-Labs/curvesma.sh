"""Finite sub-banked K_S=53 direct lock-free G->B archive + direct B->YVIEW boundary checks; no production-scale run claim.
Real emitted ystage/ytransport routines are executed on sparse full-width memory:
  - ybank_begin (4*n + 11 insns, initializes B_META[slot].cur = 2^63 - 2^25, tag = valid|k)
  - yalloc_b (25 insns, +1 bl = 26 insns/Y: 68-bit B_LATCH + LDADD #1 + bit-63 G_YDROP clamp + w3 stamp)
  - yowner_round (forwards (owner_sub_base, bank_slot, k) to 1,024-sub-slice yconsume -> yoffer_scalar)
  - yaccept_scalar (member reads (owner_sub_base, bank_slot, k) -> forwards to 1,024-sub-slice yconsume)
  - ycmd_bank (begin/seal/release), ycmd_gen, yworker_once, ybank_sweep, reqh/reqh0, plus 4-page 16-KiB ERG isolation.
"""
import json, pathlib, re, sys


def check(root=None, cert=None):
    root = pathlib.Path(root) if root is not None else next(p for p in (pathlib.Path(__file__).resolve().parent, pathlib.Path('/snapshot/files'), pathlib.Path.cwd()) if (p / 'kernels/ystage.s').is_file())
    sys.path.insert(0, str(root / 'kernels'))
    import a64
    if cert is None:
        sys.path.insert(0, str(root))
        import certificate as cert
    source = (root / 'kernels/ystage.s').read_text() + '\n' + (root / 'kernels/ytransport.s').read_text()
    code, labels = a64.a64_load(source)
    U = 1 << 63; META = U; INBOX = U + (1 << 32); CTRL = U + (1 << 33)
    CMDIN = INBOX + 65536; CMDCTRL = CTRL + 4096
    G = 34 << 40; OFFER = G + 0x7300000; CMDSRC = G + 0x7600000
    SP = G + 0x7000000; CB = G + 0x2000000; YVIEW = 38 << 40; G_YDROP = G + 0x7210000
    B_LATCH = 0x0c00000000000a40; B_META_AP = 0x0c00000000000a80
    SENT = 0x51515151; CAP = 1 << 25; B_SLOTS = 1 << 26; QMAX = cert._Q1G_MAX
    INIT_CUR = (1 << 63) - CAP
    TAG = 1 << 63; ROLE_B_HI = 0x3000000  # 90-bit fabric tag: role B = 3 at bits [89:88]
    M64 = (1 << 64) - 1
    result = {}; controls = {}

    class Mem(dict):
        def __init__(self):
            super().__init__()
            self.written_granules = set()
            self.b_latched = None
            self.b_meta = {}
        def __missing__(self, k):
            if k == B_META_AP and self.b_latched is not None:
                return self.b_meta.get(self.b_latched, [INIT_CUR, 0])[0]
            if k == B_META_AP + 8 and self.b_latched is not None:
                return self.b_meta.get(self.b_latched, [INIT_CUR, 0])[1]
            return 0
        def __getitem__(self, k):
            if k == B_META_AP and self.b_latched is not None:
                return self.b_meta.get(self.b_latched, [INIT_CUR, 0])[0]
            if k == B_META_AP + 8 and self.b_latched is not None:
                return self.b_meta.get(self.b_latched, [INIT_CUR, 0])[1]
            return super().__getitem__(k)
        def __setitem__(self, k, v):
            self.written_granules.add(k >> 11)
            super().__setitem__(k, v)
            if k == B_LATCH + 8:
                self.b_latched = (super().__getitem__(B_LATCH), v)
        def ldadd(self, addr, val):
            assert addr == B_META_AP and self.b_latched is not None
            entry = self.b_meta.setdefault(self.b_latched, [INIT_CUR, 0])
            old = entry[0]
            entry[0] = (old + val) & M64
            return old

    def run(entry, mem, regs=None, dev=None, stop=None, alternate=None, limit=2000000, wfe=None, ev0=0):
        rr = {'sp': SP, 'x30': SENT}; rr.update(regs or {})
        co, la = alternate or (code, labels)
        n = a64.a64_run(co, la, entry, rr, mem, dev=dev, ls64=([(0, 1 << 64)], [(0, 1 << 64)]), out_regs=rr, stop_pc=stop, limit=limit, wfe=wfe, ev0=ev0)
        return n, rr

    def ack_device(mem, ctrl, save=None):
        def wr(off, value):
            if off == 12288 and value:
                if save is not None: save.append((mem[ctrl], mem[ctrl + 8], [mem[ctrl + 8192 + 8 * i] for i in range(16)]))
                mem[ctrl + 16] = 1
        return (ctrl, 16384, wr, lambda: None, lambda: True)

    # 1. ybank_begin (4*n + 11 insns; initializes B_META[slot].cur = 2^63 - 2^25, tag = valid|k) + live wrap-free proof:
    s_hi_bits = cert.K_S - cert.SUB_BITS
    assert s_hi_bits + cert.LOG2_POOLS == cert.N_CLUST.bit_length() - 1
    assert (1 << s_hi_bits) * cert.L_CHAIN < (1 << 63) and INIT_CUR + (1 << s_hi_bits) * cert.L_CHAIN < (1 << 64)
    for n in (0, 1, 3, 17):
        mm = Mem(); steps, _ = run('ybank_begin', mm, {'x0': (1 << 44) + 19, 'x1': n})
        assert all(mm[META + 16 * i] == INIT_CUR and mm[META + 16 * i + 8] == TAG + (1 << 44) + 19 + i for i in range(n))
        assert mm[CTRL + 104] == 0 and steps == 4 * n + 11, (n, steps)
    result['bank_begin_per_slot'] = 4; result['bank_begin_fixed'] = 11
    mm = Mem(); steps, _ = run('yboot_bank', mm, {'x0': (1 << 64) - 1, 'x1': (1 << 4) - 1})
    assert mm[CTRL + 224] == (1 << 64) - 1 and mm[CTRL + 232] == (1 << 4) - 1 and mm[CTRL + 104] == 2
    result['bank_boot'] = steps

    # 2. Direct lock-free G -> B allocator yalloc_b (25 insns, +1 bl = 26 insns/Y):
    #    Tests across full 31-bit group offsets, 53-bit y_tag -> 68-bit B routing, concurrent multi-G LDADD #1 slot uniqueness, and bit-63 G_YDROP saturation!
    alloc_steps = []
    for rel in (0, 1 << 19, 1 << 29, QMAX - 1, (1 << 31) - 1):
        mm = Mem(); first = 123456; k = first + rel; c = (1 << 53) - 1; u = (1 << 20) - 1
        sub_ = 0x2bc; y_tag = ((c >> 10) << 10) | sub_
        mm[CB + 2240] = YVIEW; mm[CB + 2248] = k; mm[CB + 2256] = c
        mm[CB + 2264] = u; mm[CB + 2272] = first; mm[CB + 2280] = G_YDROP
        init_regs = {'x14': y_tag, 'x29': CB, 'x4': 0x1000003d1, 'x10': 0xaa, 'x11': 0xbb, 'x12': 0xcc, 'x13': 0xdd,
                     **{f'x{r_}': 0x8000 + r_ for r_ in range(19, 29)}}
        steps, rr = run('yalloc_b', mm, init_regs)
        alloc_steps.append(steps)
        assert steps == 25 and rr['x4'] == 0x1000003d1 and rr['x29'] == CB and rr['x30'] == SENT and rr['sp'] == SP
        assert all(rr[f'x{r_}'] == 0x8000 + r_ for r_ in range(19, 29))
        assert (rr['x10'], rr['x11'], rr['x12'], rr['x13']) == (0xaa, 0xbb, 0xcc, 0xdd)
        exp_owner_sub = ((y_tag << 10) | (c & 0x3ff)) & ((1 << 64) - 1)
        assert mm.b_latched == (exp_owner_sub, rel & 0xffffffff)
        assert rr['x8'] == YVIEW and mm[YVIEW + 1568] == ((c >> 10) | (u << 43)) and mm[CB + 2264] == u + 1
    result['alloc_cases'] = len(alloc_steps); result['alloc_insns'] = alloc_steps
    # Concurrent multi-G atomic LDADD #1 slot uniqueness + bit-63 saturation clamp to G_YDROP:
    mm_conc = Mem(); first = 500; rel = 17; k = first + rel; c = 0x1234567; y_tag_c = ((c >> 10) << 10) | 5
    key_c = (((y_tag_c << 10) | (c & 0x3ff)) & ((1 << 64) - 1), rel)
    mm_conc.b_meta[key_c] = [INIT_CUR + CAP - 2, TAG | k]
    got_ptrs = []
    for gid in range(4):
        cb_g = CB + 4096 * gid
        mm_conc[cb_g + 2240] = YVIEW; mm_conc[cb_g + 2248] = k; mm_conc[cb_g + 2256] = c
        mm_conc[cb_g + 2264] = gid; mm_conc[cb_g + 2272] = first; mm_conc[cb_g + 2280] = G_YDROP
        st_, rr_ = run('yalloc_b', mm_conc, {'x14': y_tag_c, 'x29': cb_g, 'x4': 0x1000003d1})
        assert st_ == 25
        got_ptrs.append(rr_['x8'])
    assert got_ptrs == [YVIEW + ((CAP - 2) << 12), YVIEW + ((CAP - 1) << 12), G_YDROP, G_YDROP], got_ptrs
    assert mm_conc.b_meta[key_c][0] == (1 << 63) + 2
    controls['yalloc_concurrent_ldadd_and_ydrop_clamp'] = True
    # Negative control: old 25-bit bank/slot mask aliases 2^29 with 0:
    old = a64.a64_load(source.replace('and x1,x1,#0xffffffff', 'and x1,x1,#0x7ffff'))
    mm_old = Mem(); mm_old[CB + 2240] = YVIEW; mm_old[CB + 2248] = (1 << 29) + 1; mm_old[CB + 2272] = 1; mm_old[CB + 2280] = G_YDROP
    run('yalloc_b', mm_old, {'x14': 0, 'x29': CB}, alternate=old)
    assert mm_old.b_latched == (0, 0)
    controls['old_producer_aliases_2p29_with_zero'] = True

    # 3. Direct Phase-2 yowner_round (computes 64-bit owner_sub_base + 32-bit bank_slot -> yconsume -> yoffer_scalar)
    #    and member yaccept_scalar (reads offer payload -> yconsume):
    a, b = labels['yowner_round'][0], labels['yowner_group'][0]
    stop_ycon = next(i for i in range(a, b) if code[i] == ('bl', ['yconsume']))
    ys_st = (34 << 40) + 0x7100000
    for rel in (1 << 28, QMAX - 1):
        mm = Mem(); sig = (1 << 53) - 1; k = 123 + rel
        exp_base = (((sig >> 10) << 20) | (sig & 0x3ff)) & ((1 << 64) - 1)
        steps_o, rr_o = run('yowner_round', mm, {'x0': k, 'x1': 123, 'x2': sig}, stop=stop_ycon)
        assert steps_o <= 28 and rr_o['x0'] == exp_base and rr_o['x1'] == rel and rr_o['x3'] == k
        assert mm[ys_st + 48] == ((((k - 1) & ((1 << 44) - 1)) << 18) | ((sig & 0x3ff) << 8))
        assert mm[OFFER + 128] == 1024 and mm[OFFER + 136] == k
        assert mm[OFFER + 184] == exp_base and mm[OFFER + 192] == rel
    result['owner_direct_prefix_insns'] = steps_o
    # Non-vacuous B_META_AP stale-tag negative control: execute real ytransport.s:ychunk with mismatched tag -> traps udf!
    yt_code, yt_lbl = a64.a64_load((root / 'kernels' / 'ytransport.s').read_text())
    mm_tag = Mem(); mm_tag.rndr = lambda: 1
    mm_tag[ys_st + 96] = 0xbfd25e8cd0364141; mm_tag[ys_st + 104] = 0xbaaedce6af48a03b
    mm_tag[ys_st + 112] = 0xfffffffffffffffe; mm_tag[ys_st + 120] = 0xffffffffffffffff
    mm_tag[ys_st + 208] = (1 << 64) - 1; mm_tag[ys_st + 216] = (1 << 36) - 1
    mm_tag[ys_st + 224] = exp_base; mm_tag[ys_st + 232] = rel; mm_tag[ys_st + 240] = k
    mm_tag[ys_st + 248] = 0; mm_tag[ys_st + 256] = 0; mm_tag[ys_st + 264] = CAP - 1
    mm_tag.b_meta[(exp_base, rel)] = [INIT_CUR, TAG | (k + 1)]
    tag_trapped = False
    try: a64.a64_run(yt_code, yt_lbl, 'ychunk', {'sp': SP, 'x30': SENT}, mm_tag, limit=200000)
    except AssertionError as e_: tag_trapped = ('UDF' in str(e_))
    assert tag_trapped
    controls['owner_rejects_stale_b_meta_tag'] = tag_trapped
    # Verify yaccept_scalar forwards offer payload (owner_sub_base, bank_slot, k) to yconsume:
    ya_a, ya_b = labels['yaccept_scalar'][0], labels['ycmd_send'][0]
    stop_ya = next(i for i in range(ya_a, ya_b) if code[i] == ('bl', ['yconsume']))
    mm_ya = Mem(); mm_ya[OFFER + 2048] = 1
    mm_ya[OFFER + 8192] = 1024; mm_ya[OFFER + 8192 + 8] = 778
    mm_ya[OFFER + 8192 + 16] = (0x555 << 20) | 0x211; mm_ya[OFFER + 8192 + 24] = (3 << 26) | 99
    mm_ya[OFFER + 160] = 5; mm_ya[OFFER + 168] = 0x211
    steps_ya, rr_ya = run('yaccept_scalar', mm_ya, stop=stop_ya)
    assert rr_ya['x0'] == ((0x555 << 20) | 0x211) and rr_ya['x1'] == ((3 << 26) | 99) and rr_ya['x3'] == 778
    assert mm_ya[ys_st + 48] == ((((778 - 1) & ((1 << 44) - 1)) << 18) | (5 << 3) | (0x211 << 8))
    assert steps_o <= 28 and steps_ya <= 24 and steps_o + 10 <= 64
    assert (steps_o + 17) + (11 + 31 * 25) + 31 * (steps_ya + 12) <= 64 + 31 * 576
    result['member_accept_prefix_insns'] = steps_ya

    # 4. 4-page 16-KiB ERG-isolated LDAXR/WFE command control verification (ycmd_bank begin/seal, ycmd_gen, yworker_once, yoffer_scalar):
    def _wfe_mon_wake(flag_addr):
        def _cb(mem_, a8_, ev_):
            assert a8_[0] == (flag_addr >> 11), (a8_[0], flag_addr >> 11)
            mem_.written_granules.clear()
            mem_[flag_addr] = 1
            assert (flag_addr >> 11) in mem_.written_granules
            ev_[0] = 1
        return _cb
    assert len({(CTRL + 16) >> 11, (CTRL + 2048) >> 11, (CMDCTRL + 24) >> 11, (CMDCTRL + 2048) >> 11}) == 4
    _cg = Mem(); _GCMD = CMDSRC + 4096; _GCMDIN = G + 0x7610000
    _cg[_GCMD + 24] = 1; _cg[_GCMDIN + 0] = 6; _cg[_GCMDIN + 8] = 4; _cg[_GCMDIN + 16] = 11; _cg[_GCMDIN + 24] = 22
    _cg.written_granules.clear()
    run('ycmd_gen', _cg)
    assert ((_GCMD + 2048) >> 11) in _cg.written_granules and _cg[_GCMD + 2048] == 4 and _cg[_GCMD + 8208] == 1
    assert ((CMDSRC + 16) >> 11) not in _cg.written_granules and ((CMDSRC + 2048) >> 11) not in _cg.written_granules
    _cg.written_granules.clear()
    run('yworker_once', _cg, dev=ack_device(_cg, CMDSRC))
    assert ((_GCMD + 24) >> 11) not in _cg.written_granules and _cg[_GCMD + 2048] == 0
    controls['concurrent_pe_erg_isolation'] = True
    # WFE 2-cycle monitor wake on ycmd_bank + negative control: ordinary LDR without LDAXR fails monitor check:
    _mbw = Mem(); _mbw.defer_load_wake = True; _mbw[CTRL + 104] = 2
    for off, v in [(0, 1), (8, 1 << 44), (16, 3), (24, 99), (32, 1 << 58), (40, 0)]: _mbw[CMDIN + off] = v
    steps_bw, _ = run('ycmd_bank', _mbw, wfe=_wfe_mon_wake(CMDCTRL + 24), ev0=1)
    assert _mbw[CTRL + 112] == 99 and _mbw[CMDCTRL + 8208] == 1
    assert [_mbw[META + 16 * i + 8] for i in range(3)] == [TAG + (1 << 44) + i for i in range(3)]
    result['command_begin3_wfe2_insns'] = steps_bw
    _no_ldaxr = a64.a64_load(source.replace('ldaxr x8,[x14]', 'ldr x8,[x14]'))
    _mbad = Mem(); _mbad.defer_load_wake = True; _mbad[CTRL + 104] = 2
    for off, v in [(0, 1), (8, 1 << 44), (16, 1), (24, 99), (32, 1 << 58), (40, 0)]: _mbad[CMDIN + off] = v
    _ldr_failed = False
    try: run('ycmd_bank', _mbad, wfe=_wfe_mon_wake(CMDCTRL + 24), alternate=_no_ldaxr)
    except AssertionError: _ldr_failed = True
    assert _ldr_failed
    controls['ldr_without_ldaxr_fails_monitor_check'] = True

    # 5. ybank_sweep (QMAX and 2^31, plus > 2^31 rejection):
    class SweepMem(Mem):
        def instruction(self, pc, op, args, regs, event):
            if pc == labels['ybs_owner'][0]: self[regs['sp'] + 48] = (1 << 63) - 1
    for q in (QMAX, 1 << 31):
        mm = SweepMem(); packets = []; first = (1 << 44) + 1
        steps, _ = run('ybank_sweep', mm, {'x0': 1, 'x1': first, 'x2': first + q - 1}, dev=ack_device(mm, CMDSRC, packets))
        nb = (q + B_SLOTS - 1) // B_SLOTS
        assert len(packets) == nb
        for i, (lo, hi, packet) in enumerate(packets):
            assert (lo, hi) == (((((1 << 63) - 1) << 5) | i) & ((1 << 64) - 1), ROLE_B_HI | 0x0f)
            assert packet[:4] == [1, first + i * B_SLOTS, min(B_SLOTS, q - i * B_SLOTS), first]
            assert packet[4:6] == [1 << 58, 0]
        result['sweep_%s_banks_insns' % nb] = steps
    mm = Mem(); trapped = False
    try: run('ybank_sweep', mm, {'x0': 1, 'x1': 1, 'x2': (1 << 31) + 1})
    except AssertionError as e: trapped = 'UDF' in str(e)
    assert trapped; controls['sweep_rejects_over_2p31'] = True

    # 6. Direct H -> G request decoders (reqh ordinary + reqh0 Phase 0) extracted unchanged from route.s.
    route = (root / 'kernels/route.s').read_text()
    H_BASE = (1 << 55) - (32 << 20)
    def materialize_h(txt):
        vals = {16: H_BASE, 32: H_BASE + 65536, 40: H_BASE + 2 * 65536, 48: H_BASE + 3 * 65536, 64: H_BASE + 4 * 65536}
        def sub(m):
            reg, kind = m.group(1), int(m.group(2)); v = vals[kind]
            return "\n".join(("mov" if j == 0 else "movk") + " " + reg + ",#" + str((v >> (16 * j)) & 65535) + ("" if j == 0 else ",lsl #" + str(16 * j)) for j in range(4))
        return re.sub(r"^CONST (x\d+),(\d+)\s*$", sub, txt, flags=re.M)
    macro = route[:route.index('.endm') + len('.endm')]
    req_start = route.index('.macro REQPUT_P4')
    req_end = route.index('.globl sendh')
    stub = """\n.text\ngeneric_send:\nmov x10,#0x10000\nldp x11,x12,[x0]\nstp x11,x12,[x10]\nldp x11,x12,[x0,#40]\nstp x11,x12,[x10,#16]\nldp x11,x12,[x0,#56]\nstp x11,x12,[x10,#32]\nret\n"""
    rq_prog = a64.a64_load(materialize_h(macro + '\n' + route[req_start:req_end] + stub))
    def decode_req(entry, w2_tagged, w3, alt=rq_prog):
        mm = Mem()
        mm[H_BASE + 24] = 0x123456789abcdef0; mm[H_BASE + 32] = 0xabcdef
        ovf_a = 0xfff8_0000_0000_0000
        mm[ovf_a] = w2_tagged; mm[ovf_a + 8] = w3
        if entry == 'reqh':
            inl_s1 = 0x7100_0000_0000_3450; inl_s0 = 0x7100_0000_0000_2228
            mm[inl_s0] = w2_tagged; mm[inl_s1] = w3
            mm[0x20000] = inl_s1; mm[0x20008] = ovf_a
        else:
            mm[0x20000] = ovf_a; mm[0x20008] = ovf_a
        run(entry, mm, {'x0': 0x30000, 'x12': 0x20000, 'x9': 1, 'x13': 0x90000}, alternate=alt)
        assert mm[0x10010] == 0x123456789abcdef0 and mm[0x10018] == 0xabcdef
        assert mm[0x10020] == w2_tagged and mm[0x10028] == w3
        return mm[0x10000], mm[0x10008], mm[0x10020], mm[0x10028]
    count = 0
    for c in (0, 511, 512, 1023, 1024, (1 << 53) - 1):
        for member in (0, 31):
            for k in (1, 1 << 43, (1 << 43) + 1, cert.Q1GD, 1 << 44):
                for u in (0, cert.L_CHAIN - 1, (1 << 20) - 1):
                    w2 = (member << 3) | ((c & 1023) << 8) | (((k - 1) & ((1 << 44) - 1)) << 18)
                    w3 = (c >> 10) | (u << 43)
                    w2_emitted = w2 | 1
                    g_lo, g_hi, q_w2, q_w3 = decode_req('reqh', w2_emitted, w3)
                    assert (g_lo, g_hi) == (32 * c + member, 0)
                    w2_clean = q_w2 & ~1
                    assert ((w2_clean >> 18) + 1) == k
                    assert (((w2_clean >> 8) & 1023) | ((q_w3 & ((1 << 43) - 1)) << 10)) == c
                    assert ((w2_clean >> 3) & 31) == member and (q_w3 >> 43) == u
                    count += 1
    oldrq = a64.a64_load(materialize_h((macro + '\n' + route[req_start:req_end] + stub).replace('ubfx x17,x3,#0,#43', 'ubfx x17,x3,#7,#36')))
    assert decode_req('reqh', 1, 128, oldrq)[:2] == (1 << 15, 0)
    controls['old_ordinary_decoder_wrong_value'] = True
    mining_max = 1590000000 * 256 * 135168 - 1
    mining_stress = 4 * 1590000000 * 256 * 135168 - 1
    for g in (0, (1 << 58) - 1):
        for idx in (0, 1 << 54, mining_max, mining_stress):
            assert decode_req('reqh0', g | (1 << 63), idx << 2)[:2] == (g, 0)
    result['ordinary_request_cases'] = count
    result['mining_request_cases'] = 8
    result['maximum_mining_index'] = mining_max
    result['stress_mining_index'] = mining_stress
    result['controls'] = controls; result['all_checks_pass'] = True
    return result

if __name__ == '__main__': print(json.dumps(check(), sort_keys=True))
