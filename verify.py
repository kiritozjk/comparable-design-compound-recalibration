"""Finite corroboration of R18 algebra and constructions; not a universal proof."""
from fractions import Fraction as F
from itertools import product
from math import ceil, log, sqrt, floor
from random import Random
rng=Random(20261202)

# Deterministic rank-cell geometry under the occupancy event.
rank_checks=0
for _ in range(1000):
    B=rng.randint(1,12); k=rng.randint(1,8)
    counts=[rng.randint(2*k+1,4*k+4) for _ in range(B)]
    pts=[(F(i)+F(j+1,v+1))/B for i,v in enumerate(counts) for j in range(v)]
    r=len(pts); J=(r+k-1)//k
    cuts=[F(0)]+[pts[j*k-1] for j in range(1,J)]+[F(1)]
    assert len(cuts)==J+1
    for a,b in zip(cuts,cuts[1:]):
        assert b-a<=F(2,B)
    rank_checks+=1
print('Ordered rank-grid geometry cases:',rank_checks)

# Exact discretization and mass domination, for arbitrary monotone functions.
step_checks=0
for _ in range(1000):
    L=rng.randint(2,35); g=sorted(F(rng.randint(0,30),30) for i in range(L))
    weights=[rng.randint(1,20) for i in range(L)]; p=[F(v,sum(weights)) for v in weights]
    cuts=sorted(set([0,L]+[rng.randrange(1,L) for i in range(6)]))
    masses=[sum(p[l:r]) for l,r in zip(cuts,cuts[1:])]; h=max(masses)
    err=sum(p[i]*(g[i]-g[l])**2 for l,r in zip(cuts,cuts[1:]) for i in range(l,r))
    assert err<=h
    a=[F(rng.randint(-10,10),10) for _ in masses]
    assert sum(w*v*v for w,v in zip(masses,a))<=h*len(a)*sum(v*v for v in a)/len(a)
    step_checks+=1
print('Exact step approximation and norm-domination cases:',step_checks)

# Exact offset profiling identity over a two-cell Bernoulli experiment.
profile_checks=0
for _ in range(72):
    p=F(rng.randint(1,7),8); w=[p,1-p]; g=[F(rng.randint(0,8),8) for _ in w]
    f=[F(rng.randint(-16,24),8) for _ in w]
    s=rng.randint(1,4); mean=sum(a*(b-c) for a,b,c in zip(w,g,f))
    oracle=sum(a*(b-c-mean)**2 for a,b,c in zip(w,g,f))
    residuals=[F(y)-f[i] for i in range(2) for y in (0,1)]
    probs=[w[i]*(g[i] if y else 1-g[i]) for i in range(2) for y in (0,1)]
    var=sum(p*(z-mean)**2 for p,z in zip(probs,residuals))
    R=F(0); clipped=F(0)
    for seq in product(range(4),repeat=s):
        prob=F(1)
        for x in seq: prob*=probs[x]
        chat=sum(residuals[x] for x in seq)/s
        R+=prob*sum(a*(b-c-chat)**2 for a,b,c in zip(w,g,f))
        clipped+=prob*sum(a*(b-min(F(1),max(F(0),c+chat)))**2 for a,b,c in zip(w,g,f))
    assert R==oracle+var/s and var<=9 and clipped<=R
    profile_checks+=1
print('Exact intercept-profile cases:',profile_checks)

# Testing construction, rate comparisons and penalized validation inequalities.
shape_checks=edges=0
for k in range(1,9):
    h=F(1,32*k); b=[F(1,2)+(2*i-k+1)*h for i in range(k)]
    for bits in product((-1,1),repeat=k):
        g=[v+s*h for v,s in zip(b,bits)]
        assert all(F(1,4)<=x<=F(3,4) for x in g)
        assert all(a<=b for a,b in zip(g,g[1:]))
        assert sum(abs((bits[i+1]-bits[i])*h) for i in range(k-1))<=2*k*h
        for i,x in enumerate(g):
            y=b[i]-bits[i]*h
            assert (x-y)**2/(y*(1-y))<=F(64,3)*h*h
            edges+=1
        shape_checks+=1
print('Exact staircase cases:',shape_checks,'; exact adjacent Bernoulli chi-square checks:',edges)

for _ in range(10000):
    m=rng.randint(1,10000); n=rng.randint(1,10000); N=m*n
    V=0 if rng.randrange(8)==0 else 2*10**(-rng.uniform(0,6)); tau=rng.random()
    a=N**(-2/3); q=min(V*V,(V/n)**(2/3)); B=min(tau*tau,1/n); C=min(tau*tau,q)
    assert min(tau*tau,1/n+q)<=B+C+1e-15
    if V:
        t=(n*V*V)**(1/3); k=max(1,floor(t)); h=min(tau,V/k,sqrt(k/n))/32
        assert 2*k*h<=V+1e-12 and k*h<=1/16+1e-12
        assert h*h*1024>=min(tau*tau,q)/2-1e-15
    k=max(1,floor(N**(1/3))); h=sqrt(k/N)/32
    assert k*h<=1/32+1e-12 and h*h*1024>=a/2-1e-15
    # Validate deterministic comparison on the Bernstein good event.
    J=rng.randint(2,10); T=rng.randint(1,100000); x=rng.random()*4
    u=[rng.random()+.01 for _ in range(J)]; w=[v/sum(u) for v in u]
    r=[rng.random() for _ in w]; penalty=[16*log(2/v)/T for v in w]; common=16*x/T
    emp=[v+rng.uniform(-1,1)*(v/2+p+common) for v,p in zip(r,penalty)]
    best=min(range(J),key=lambda i:emp[i]+penalty[i])
    for i in range(J):
        assert r[best]<=3*r[i]+4*penalty[i]+4*common+1e-12
print('Rate and penalized holdout algebra cases: 10000')
print('All finite checks passed.')
