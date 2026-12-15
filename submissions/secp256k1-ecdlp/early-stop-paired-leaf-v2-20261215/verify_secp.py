import random
p = 2**256 - 2**32 - 977
R = 1 << 256
P0 = p % (1 << 64)
PP = (-pow(P0, -1, 1 << 64)) % (1 << 64)
beta = int('7ae96a2b657c07106e64479eac3434e99cf0497512f58995c1396c28719501ee', 16)
assert beta**3 % p == 1 and (1 + beta + beta*beta) % p == 0

def limbs(x): return [(x >> (64*i)) % (1 << 64) for i in range(4)]
def unlimbs(v): return sum(x << (64*i) for i, x in enumerate(v))

def mont_sparse(a, b):
    A, B = limbs(a), limbs(b)
    t = [0]*5
    pl = limbs(p)
    for i in range(4):
        carry = 0
        for j in range(4):
            cur = t[j] + A[j]*B[i] + carry
            t[j] = cur % (1 << 64); carry = cur >> 64
        t[4] += carry
        m = (t[0] * PP) % (1 << 64)
        carry = 0
        for j in range(4):
            cur = t[j] + m*pl[j] + carry
            t[j] = cur % (1 << 64); carry = cur >> 64
        assert t[0] == 0
        t[4] += carry
        t = t[1:] + [0]
    return unlimbs(t[:4])

def mul_reduce(a, b):
    c = 2**32 + 977
    t = a * b
    # fold: t = lo + hi*2^256 = lo + hi*c
    for _ in range(3):
        lo, hi = t % R, t // R
        t = lo + hi * c
        if t < R: break
    return t

random.seed(20261215)
maxout = 0
for trial in range(30000):
    a = random.randrange(p); b = random.randrange(p)
    out = mont_sparse(a, b)
    assert out % p == (a * b * pow(R, -1, p)) % p
    maxout = max(maxout, out)
    red = mul_reduce(a, b)
    assert red % p == (a * b) % p and red < R + (1 << 40)
print('all ok; mont max output / p =', maxout / p)
print("p' =", hex(PP))
# canonicalisation consistency: orbit in Montgomery form
for trial in range(1000):
    x = random.randrange(p)
    xm = x * R % p
    orbit_m = sorted([(beta**k * xm) % p for k in range(3)])
    for k in range(3):
        y = beta**k * x % p
        ym = y * R % p
        assert sorted([(beta**j * ym) % p for j in range(3)]) == orbit_m
print('montgomery-form orbit canonicalisation consistent')
