"""Verify every layout and both endpoints of every interval by direct enumeration.
Pass the output of the C++ traversal as the optional first argument.
"""
from pathlib import Path
from math import gcd,isqrt
from fractions import Fraction as F
import sys
if not __debug__:raise SystemExit('enable assertions')
here=Path(__file__).resolve().parent
def read(name):return (here/name).read_text().splitlines()
L=55440
mods=[m for m in range(4,L+1) if L%m==0 and all((m+1)%p for p in range(2,isqrt(m+1)+1))]
assert len(mods)==43
phases=[0,1,0,3,2,5]
base=[x for x in range(720)if all(x%m!=r for m,r in zip(mods,phases))]
assert len(base)==248 and sum(sum(x%m==r for m,r in zip(mods,phases))==1 for x in range(720))==427
def verify():
    points=[]
    for line in read('layouts.txt'):
        g,h,*v=map(int,line.split())
        assert len(v)==43 and v[:6]==phases
        assert all(0<=a<m for m,a in zip(mods,v))
        # Count on the full integer period, with no row or column relaxation.
        open_set=set(range(L))
        for m,a in zip(mods,v):open_set.difference_update(range(a,L,m))
        assert len(open_set)==g and sum(x%6==5 for x in open_set)==h
        points.append((g,h))
    assert len(points)==len(set(points))==31
    assert points[0]==(7804,2551)and points[-1]==(11443,235)
    lines=[tuple(map(int,s.split()))for s in read('lines.txt')]
    assert len(lines)==32 and lines[0]==(1,0,7804) and lines[-1]==(0,1,235)
    path=Path(sys.argv[1])if len(sys.argv)>1 else here/'expected.txt'
    log=path.read_text().splitlines()
    assert len(log)==len(lines)
    for i,((n,k,t),s) in enumerate(zip(lines,log)):
        assert s.split()[:4]==['PASS',str(n),str(k),str(t)]
        assert gcd(n,k)==1 and min(n,k)>=0
        assert max(n,k)<=1000 and n+k<=1100
        assert min(n*g+k*h for g,h in points)==t
        if i:
            a,b,u=lines[i-1]
            assert a*k>n*b
            g,h=points[i-1]
            assert a*g+b*h==u and n*g+k*h==t
        print(n,k,t,'OK')
    assert all(points[i][0]<points[i+1][0] and points[i][1]>points[i+1][1] for i in range(len(points)-1))
    print('PASS 31 layouts, 32 supporting checks and 30 strictly ordered positive breakpoints')
if __name__=='__main__':verify()
