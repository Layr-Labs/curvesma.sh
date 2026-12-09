"""Generate a standalone AArch64 wrapper from the isolated sub2 emitter."""

import gen_loops as g

out = g.header("t_sub2_topcut") + g.prologue() + g.const_c0()
k = g.Gen()
a = k.ld256("x1", 0)
b = k.ld256("x2", 0)
c = k.ld256("x3", 0)
d = k.sub2(a, b, c)
k.st256(d, "x0", 0)
out += k.out + g.epilogue()
print("\n".join(out))
