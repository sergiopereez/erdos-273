"""Small independent calculation for Note 20. No optimization or third-party packages."""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import gcd,lcm
from pathlib import Path
import csv
D=(4,6,10,12,16,18)
N=lcm(*D)
def check(test,msg):
    if not test:raise ValueError(msg)
def heads():
    for b,s,c,d,e in product(range(2),range(2),range(12),range(4),range(6)):
        yield (0,b,s,c,d,e)
def graph(r):
    return tuple((D[i],D[j]) for i,j in combinations(range(6),2) if (r[i]-r[j])%gcd(D[i],D[j])==0)
def direct(r):
    counts=[0]*N
    for m,b in zip(D,r):
        for x in range(b%m,N,m):counts[x]+=1
    return tuple(counts.count(i) for i in range(7))
def by_cliques(g):
    # g determines the sizes of all intersections by the generalized CRT.
    from math import comb
    c=[0]*7
    for i in range(6,-1,-1):
        for B in combinations(D,i):
            if all(e in g for e in combinations(B,2)):c[i]+=N//lcm(*B)
        c[i]-=sum(comb(j,i)*c[j] for j in range(i+1,7))
    return tuple(c)
def isometry(r,t):
    # The least shifts modulo 720 suffice to find an isometry on the two parity classes.
    flip=(r[2]^t[2])%2
    params=[]
    for s in (0,1):
        I=[(m,x,y) for m,x,y in zip(D,r,t) if x%2==s]
        a=next(((u,v) for u in (1,-1) for v in range(flip,N,2)
                if all((u*x+v-y)%m==0 for m,x,y in I)),None)
        check(a is not None,'missing isometry')
        params.append(a)
    for m,x,y in zip(D,r,t):
        u,v=params[x%2]
        check((u*x+v-y)%m==0 and abs(u)==1 and v%2==flip,'wrong isometry')
    return params
def compute():
    G=defaultdict(list)
    for r in heads():
        g=graph(r);G[g].append(r)
        check(by_cliques(g)==direct(r),'intersection count')
    stats=Counter()
    for g,v in G.items():
        stats[direct(v[0])[1]]+=1
        for r in v:isometry(r,v[0])
    check(sum(map(len,G.values()))==1152 and sum(stats.values())==len(G),'universe')
    print('PASS 1152 choices',len(G),'graphs',len(stats),'different singleton counts before exclusions')
    return G
def current():
    with Path(__file__).with_name('cases.csv').open(encoding='ascii') as f:
        return [tuple(map(int,row)) for row in list(csv.reader(f))[1:]]
def compare(G,table):
    counts=set();graphs=set();seen=set()
    for h,s,a,b,c,d,e,n,f,j,k,l in table:
        r=(a,b,s,c,d,e)
        g=graph(r)
        check(g not in graphs and j not in counts,'repeated graph or count')
        check(r in G[g] and len(G[g])==n,'class size')
        check((f,j,k,l,0,0,0)==direct(r)==by_cliques(g),'incorrect row')
        graphs.add(g);counts.add(j)
        for t in G[g]:
            isometry(r,t)
            check(t not in seen,'overlap')
            seen.add(t)
    check(len(seen)==150 and len(counts)==len(graphs)==20,'survivors')
    print('PASS',len(seen),'surviving choices',len(graphs),'graphs',len(counts),'singleton counts')
    print('PASS counts in ascending order',*sorted(counts))
    return seen
if __name__=='__main__':compare(compute(),current())
