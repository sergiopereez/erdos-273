"""Exact necessary inequalities for all outside labels and for the smooth subset."""
from witness import *
from itertools import product
from csv import writer
Q,count,scaled,unit=map(int,read('large.txt')[0].split())
assert (Q,count,scaled,unit)==(10**8,5761455,2146933126979492558,10**14)
theta=F(13,12)**4
error=F(4,3)*F(scaled,2*unit)*theta/(13*Q*(1-theta/2))
assert 4**13<Q and error< F(1,20000)
def prime_max(p,cap):
    product_sum=1+F(3*p-1,(p-1)**2)
    a=[F(2*j+1,p**j)/product_sum for j in range(cap)]
    return a+[1-sum(a)]
mass={}
for (a,u),(b,v),(c,w) in product(enumerate(prime_max(2,3)),enumerate(prime_max(3,2)),enumerate(prime_max(5,1))):
    d=2**(1+a)*3**b*5**c
    mass[d]=u*v*w
assert sum(mass.values())==1 and sorted(mass)==[d for d in range(2,721,2)if 720%d==0]
def price(n,k,d):
    scores=[0]*d
    for x in base:scores[x%d]+=n+k*(x%6==5)
    return F(max(scores)*d,720)
if __name__=='__main__':
    out=writer(sys.stdout,lineterminator='\n')
    out.writerow(['n','k','T','T/55440','loss_upper','smooth_rhs','rhs_floor_1e-12']+['d'+str(d)for d in sorted(mass)])
    for line in read('lines.txt'):
        n,k,t=map(int,line.split())
        fees={d:price(n,k,d)for d in sorted(mass)}
        avg=sum(fees[d]*mass[d] for d in fees)
        assert 0<avg<=n+k and max(fees.values())==n+k
        # Coarser three-group form, valid also for the outside reciprocal sum.
        for d,f in fees.items():
            cap=n+k if d%18==0 else max(F(2,3)*(n+k),n) if d%6==0 else max(F(5*n+2*k,9),n)
            assert cap>=f
        rhs=F(t,L)-error*avg
        assert rhs>0
        out.writerow([n,k,t,F(t,L),error*avg,rhs,rhs*10**12//1,*fees.values()])
