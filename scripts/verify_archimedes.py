"""Exact arithmetic certificates for two denominator optima in Archimedes' circle proof.

Run with Python 3.9 or newer. No external modules needed.
"""
from fractions import Fraction as F
from math import gcd, isqrt

def check(v):
    if not v:
        raise ArithmeticError("Verification failed")

def inv(v):
    return (v - 1/v)/2

def lower_candidates():
    # No downward-rounded chain can exceed the exact chain.
    z=F(96*7,22)
    for _ in range(3):
        z=inv(z)
    z-=2
    return [(p,q) for q in range(1,154)
            for p in range(int(z*q)+1,isqrt(3*q*q)+1)]

def best_lower(p,q,grids):
    # In scale q, start at the integer p+2q and round down each new radical.
    a=F(p+2*q)
    seq=[]
    for _ in range(3):
        c,b=a.numerator,a.denominator
        y=max(F(isqrt(d*d*(c*c+b*b*q*q)-1)//b,d) for d in grids)
        check(y*y<a*a+q*q)
        seq.append(y)
        a+=y
    return a*22>96*7*q,seq,a

C=F(96*71,223)
M=F(7629,500)

def exact_finish(x):
    # Is 1 + H(x)^2 < C^2?
    b=C*C/2 - 1 - x*x
    return b>0 and b*b>x*x*(1+x*x)

def next_options(x,limit,dmax):
    # All upward roundings below limit with smaller reduced denominator.
    a,b=x.numerator,x.denominator
    out=set()
    for d in range(1,dmax+1):
        c=d*a+isqrt(d*d*(a*a+b*b))+1
        while c<limit*d*b:
            z=F(c,b*d)
            if z.denominator<b:
                out.add(z)
            c+=1
    return sorted(out)

def upper_chains(d1,d2):
    check(not exact_finish(M))
    v1=inv(M)
    z=inv(v1)-2
    chains=[]
    for q in range(1,781):
        for p in range(isqrt(3*q*q)+1, int(z*q)+1):
            if gcd(p,q)!=1 or p>=z*q:
                continue
            seed=F(p,q)
            for a in next_options(2+seed,v1,d1):
                for b in next_options(a,M,d2):
                    if exact_finish(b):
                        chains.append((seed,a,b))
    return chains

def check_arch_finish(x):
    check(x==F(1007,66))
    a=F(1009)+F(1,6)
    b=F(2017)+F(1,4)
    check(a*a>1007**2+66**2)
    check(b*b>(1007+a)**2+66**2)
    check(b<66*C)

def fmt(t):
    return ' -> '.join(str(s) for s in t)

def run():
    candidates=lower_candidates()
    print("Outer candidates at q <= 153:", candidates)
    check(candidates==[(168,97),(239,138),(265,153)])
    for grids in ([8],range(1,15),range(1,16)):
        rows=[(p,q,best_lower(p,q,grids)) for p,q in candidates]
        winners=[(p,q) for p,q,(ok,_,_) in rows if ok]
        print("Outer grids",grids,"successful",winners)
        for p,q,(ok,seq,a) in rows:
            print(" ",str(F(p,q)),fmt(seq),"final numerator",a,"pass",ok)
        check(winners[0]==((168,97) if max(grids)==15 else (265,153)))
    ok,seq,a=best_lower(265,153,[8])
    check(seq==[F(4729,8),F(9377,8),F(9357,4)])
    check(a==F(9347,2) and ok and (a-F(1,8))*22<96*7*153)
    original=(F(1351,780),F(1823,240),F(1007,66))
    check_arch_finish(original[2])
    check(F(752*209,99)-780==F(7268,9))
    check(F(1007*99,66)-752==F(1517,2))
    for d1,d2,q in [(4,11,780),(8,32,780),(9,32,209),(8,33,657)]:
        rows=upper_chains(d1,d2)
        print(f"Inner grids <=({d1},{d2}) with q <= 780, {len(rows)} possible chains")
        for row in rows:
            print(" ",fmt(row))
        check(rows[0][0].denominator==q)
        if q==780:
            check(all(r[:2]==original[:2] for r in rows))
            check([r for r in rows if r[2].denominator<=66]==[original])
        else:
            check_arch_finish(rows[0][2])
            if q==209:
                check(rows[0]==(F(362,209),F(752,99),F(1007,66)))
    print("PASS")

if __name__=="__main__":
    run()
