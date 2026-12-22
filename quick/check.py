"""Finite checks for Notes 20, 21 and 25. No inference here of the sieve exclusions."""
from counts import compute,compare,direct,current,check,graph,D,Path
from collections import Counter
from itertools import product

G=compute()
hist=[direct(rs[0]) for rs in G.values()]
check(len(G)==220 and len({w[1] for w in hist})==154,'graph enumeration')
check(min(w[0] for w in hist)==247 and max(w[1] for w in hist)==429,'extrema')
check(len([w for w in hist if w[0]==247 or w[1]==429])==1,'one extremal graph')
check(direct((0,1,1,3,2,5))[:2]==(247,429),'attainment')
print('PASS sharp bounds for arbitrary six residues')

# From here on, assume the numerical exclusions establishing the Note 20 table.
before=compare(G,current())
after={r for r in before if 2<=sum(x%2 for x in r)<=4}
check(len(before)==150 and len(after)==146,'parity filter')
check({direct(r)[1] for r in before-after}=={383},'case removed in Note 21')
check(len({graph(r) for r in after})==len({direct(r)[1] for r in after})==19,'arrangements')
print('PASS after assuming Note 19 list and Note 21 exclusion, 19 arrangements')

# Conditional on the reductions in Notes 22-25, verify the recorded maps
# of the remaining 48 placements. The direction is representative to source.
starts={r for r in after if direct(r)[1]==375}
check(starts=={r for r in after if r[3]%2 and (r[3]-r[4])%4==0} and len(starts)==4,'hypothesis')
allowed={r+(a,b) for r in starts for a,b in product(range(36),range(72))
         if (a-r[5])%18 in (6,12) and (a-r[4])%4==2 and (b-r[3])%12==6}
check(len(allowed)==48 and set(Counter(r[:6] for r in allowed).values())=={12},'placements')
M=D+(36,72)
R=(0,1,0,3,3,5,17,9)
def gaps(r):
    return {x for x in range(720) if all((x-v)%m for m,v in zip(M,r))}
U=gaps(R)
check(Counter(x%2 for x in U)=={0:144,1:100},'parity counts')
seen=set()
for line in Path(__file__).with_name('maps23.txt').read_text().splitlines():
    p=list(map(int,line.split()))
    if p[7]:continue
    r=tuple(p[:2]+[0]+p[2:7])
    check(r in allowed and r not in seen,'record')
    seen.add(r)
    W=p[8:]
    check(len(W)==34,'size')
    for s in (0,1):
        for start,n,b in ((17*s,8,2),(17*s+8,9,3)):
            pi=W[start:start+n]
            check(sorted(pi)==list(range(n)),'bijection')
            for d in (b,b*b):
                check(all(pi[t]%d==pi[t%d]%d for t in range(n)),'nested residues')
    def image(x):
        j=17*(x%2)
        y=2*W[j+(x%16)//2]+x%2
        y+=16*((W[j+8+x%9]-y)*pow(16,-1,9)%9)
        return y+144*((x-y)*pow(144,-1,5)%5)
    check({image(x) for x in U}==gaps(r),'transported gaps')
check(seen==allowed,'coverage of the supplied list')
print('PASS conditional on earlier exclusions, 48 placements, 1 representative, 144 even gaps and 100 odd gaps')
