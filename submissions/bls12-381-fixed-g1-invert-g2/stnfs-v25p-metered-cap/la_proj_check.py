"""Executes the shipped la_proj.s projection loop instruction by instruction (a small
AArch64 subset interpreter: ldp post-index, mul, umulh, adds, adcs, adc, subs, b.ne) on
random 255-bit operands and edge cases, compares the 576-bit accumulator with exact
integer arithmetic, and counts the loop body (the charge per multiply-accumulate)."""
import os, random
_DIR = os.path.dirname(os.path.abspath(__file__))
R_ORDER = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
M64 = (1 << 64) - 1
ACC = ['x17', 'x19', 'x20', 'x21', 'x22', 'x23', 'x24', 'x25', 'x26']
def loop_body():
  lines = open(os.path.join(_DIR, "la_proj.s")).read().splitlines()
  on, body = False, []
  for ln in lines:
    s = ln.strip()
    if s == ".Lloop:":
      on = True; continue
    if s == ".Ldone:":
      break
    if on and s and not s.startswith("//"):
      op, rest = s.split(None, 1) if ' ' in s or '\t' in s else (s, '')
      body.append((op, [a.strip() for a in rest.replace('[', '').replace(']', '').split(',')]))
  return body
def run(body, xs, vs, acc0):
  mem = {}; base_x, base_v = 1 << 20, 1 << 30
  for t, (a, b) in enumerate(zip(xs, vs)):
    for k in range(4):
      mem[base_x + 32 * t + 8 * k] = (a >> (64 * k)) & M64
      mem[base_v + 32 * t + 8 * k] = (b >> (64 * k)) & M64
  reg = {'xzr': 0, 'x1': base_x, 'x2': base_v, 'x27': len(xs)}
  for k, r in enumerate(ACC):
    reg[r] = (acc0 >> (64 * k)) & M64
  C = 0; Z = 0; executed = 0
  while True:
    for op, a in body:
      executed += 1
      if op == 'ldp':
        p = reg[a[2]]; reg[a[0]] = mem[p]; reg[a[1]] = mem[p + 8]; reg[a[2]] = p + int(a[3].lstrip('#'))
      elif op == 'mul':
        reg[a[0]] = (reg[a[1]] * reg[a[2]]) & M64
      elif op == 'umulh':
        reg[a[0]] = (reg[a[1]] * reg[a[2]]) >> 64
      elif op in ('adds', 'adcs', 'adc'):
        s = reg[a[1]] + reg[a[2]] + (C if op != 'adds' else 0)
        reg[a[0]] = s & M64
        if op != 'adc':
          C = s >> 64
      elif op == 'subs':
        s = reg[a[1]] - int(a[2].lstrip('#')); reg[a[0]] = s & M64; Z = int(reg[a[0]] == 0); C = int(s >= 0)
      elif op == 'b.ne':
        break
      else:
        raise ValueError(op)
    if Z:
      break
  return sum(reg[r] << (64 * k) for k, r in enumerate(ACC)), executed
def check(seed=1, trials=200):
  body = loop_body()
  n = len(body); rng = random.Random(seed); ok = True
  cases = [([R_ORDER - 1] * 8, [R_ORDER - 1] * 8, (1 << 576) - 1 - 8 * (R_ORDER - 1) ** 2),
           ([2 ** 255 - 1] * 3, [2 ** 255 - 1] * 3, 0), ([0], [0], 0), ([1], [M64], (1 << 512) - 1)]
  for _ in range(trials):
    L = rng.randrange(1, 9)
    cases.append(([rng.randrange(R_ORDER) for _ in range(L)], [rng.randrange(R_ORDER) for _ in range(L)], rng.randrange(1 << 570)))
  for xs, vs, acc0 in cases:
    got, ex = run(body, xs, vs, acc0)
    want = acc0 + sum(a * b for a, b in zip(xs, vs))
    ok &= want < 1 << 576 and got == want and ex == n * len(xs)
  regs = {a[0] for op, a in body if op not in ('subs', 'b.ne')} | {r for op, a in body for r in a if r.startswith('x')}
  return dict(ok=ok, cases=len(cases), loop_instructions=n, branches=[op for op, a in body if op.startswith('b')],
              registers_used=len(regs - {'xzr'}), uses_x18=('x18' in regs))
if __name__ == "__main__":
  print(check())
