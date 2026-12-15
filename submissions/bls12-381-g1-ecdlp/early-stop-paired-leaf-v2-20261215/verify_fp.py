import random
p=int('1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab',16)
R=1<<384
pinv=(-pow(p,-1,1<<64))%(1<<64)
P=[(p>>(64*i))&((1<<64)-1) for i in range(6)]
def cios(a,b):
    A=[(a>>(64*i))&((1<<64)-1) for i in range(6)]
    B=[(b>>(64*i))&((1<<64)-1) for i in range(6)]
    t=[0]*7
    for i in range(6):
        carry=0
        for j in range(6):
            cur=t[j]+A[j]*B[i]+carry; t[j]=cur&((1<<64)-1); carry=cur>>64
        t[6]+=carry
        m=(t[0]*pinv)&((1<<64)-1)
        carry=0
        for j in range(6):
            cur=t[j]+m*P[j]+carry; t[j]=cur&((1<<64)-1); carry=cur>>64
        t[6]+=carry
        assert t[0]==0
        t=t[1:]+[0]
    return sum(t[j]<<(64*j) for j in range(6))
rng=random.Random(1); mx=0
for _ in range(20000):
    a=rng.randrange(p); b=rng.randrange(p)
    out=cios(a,b); mx=max(mx,out/p)
    assert out%p == a*b*pow(R,-1,p)%p
print('all ok, max out/p',mx)
