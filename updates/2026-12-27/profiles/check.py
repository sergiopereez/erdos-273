"""Finite region data and explicit row selections for the reduced list."""
from pathlib import Path
from itertools import combinations,product,permutations
from collections import Counter,defaultdict
from functools import lru_cache
from math import gcd,isqrt
import hashlib,sys,csv
if not __debug__:raise SystemExit('Enable assertions')
ROOT=Path(__file__).resolve().parent
FILE=Path(sys.argv[1])
assert hashlib.sha256(FILE.read_bytes()).hexdigest()=='d3afc5d14f63c0db3547e16acf752c66929e96ebc1f50037b63c33a3f69f8a88'
CASES={int(row['once']):{k:int(v)for k,v in row.items()}for row in csv.DictReader(open(FILE))}
raw=(ROOT/'targets242.txt').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='44f220955e49380c271ce32d5d7a83eee1fb383636139354544d36ea0d659164'
targets=[tuple(map(int,l.split()[1:]))for l in raw.decode().splitlines()]
assert len(set(targets))==len(targets)==242
removed=set([(238, 390, 10, 6), (240, 390, 10, 3), (240, 390, 10, 5), (241, 381, 11, 5), (241, 381, 11, 15), (241, 381, 11, 23), (241, 381, 11, 29), (241, 381, 11, 45), (241, 381, 15, 5), (241, 381, 15, 11), (241, 381, 15, 27), (241, 381, 15, 45), (241, 381, 15, 69), (241, 395, 2, 5), (241, 395, 2, 11), (242, 382, 9, 5), (242, 382, 9, 11), (242, 382, 9, 15), (242, 382, 9, 27), (242, 382, 9, 33), (243, 381, 11, 6), (243, 381, 15, 6), (244, 382, 9, 6), (244, 389, 10, 3), (244, 390, 6, 9), (244, 390, 10, 9), (244, 395, 2, 10), (244, 395, 2, 26), (245, 381, 6, 5), (245, 381, 6, 11), (245, 381, 6, 15), (245, 381, 6, 45), (246, 381, 5, 11), (246, 381, 5, 15), (246, 381, 5, 23), (246, 381, 5, 29), (246, 381, 5, 45), (246, 381, 9, 5), (246, 381, 9, 11), (246, 381, 9, 15), (246, 381, 9, 27), (246, 381, 9, 69), (246, 381, 11, 9), (246, 381, 11, 17), (246, 381, 11, 65), (246, 381, 15, 9), (246, 381, 15, 17), (246, 381, 15, 33), (246, 387, 30, 53), (246, 387, 30, 59), (246, 387, 30, 69), (247, 381, 6, 10), (247, 381, 6, 18), (248, 381, 5, 6), (248, 381, 9, 6), (248, 387, 30, 54), (248, 387, 30, 62), (250, 381, 6, 9), (250, 381, 6, 17), (251, 381, 5, 9), (251, 381, 5, 17), (251, 381, 9, 17), (251, 381, 9, 33), (262, 339, 11, 35), (264, 339, 11, 0), (264, 339, 11, 6)])
assert removed<set(targets)
assert sorted(removed)==[tuple(map(int,s.split()[1:]))for s in (ROOT/'excluded.txt').read_text().splitlines()]
targets=[t for t in targets if t not in removed]
assert len(targets)==176
def body():
    return ''.join('target '+' '.join(map(str,t))+'\n'for t in targets)
primes=[n for n in range(2,1001)if all(n%i for i in range(2,isqrt(n)+1))]
pure=[m for a,b in product(range(1,25),range(16)) for m in [2**a*3**b]
      if m<=10**6 and m not in (2,4,6,12,16,18,36,72) and all(m+1==p or (m+1)%p for p in primes)]
D=tuple(sorted({gcd(m,144)for m in pure}))
assert D==(16,18,36,48,72,144)
def feature(T):
    width=tuple(sorted((len(y)for y in T),reverse=True))
    G=tuple(max(Counter(x%d for c in T for x in c).values(),default=0)for d in D)
    return width,G
def data(row):
    g,i,a,b=row
    f=CASES[i]
    off=1-f['a6']
    H={m:(f[f'a{m}']+off)%m for m in (4,6,12,16,18)}
    H.update({36:a,72:b})
    parity=(f['a10']+off)%2
    U=[x for x in range(144)if all(x%m!=r for m,r in H.items())]
    assert g==5*len(U)-sum(x%2==parity for x in U)
    T=tuple(tuple(tuple(x for x in U if x%2==z//3 and x%9==r)for r in range(z%3,9,3))for z in range(6))
    assert sum(len(y) for t in T for y in t)==len(U)
    return parity,T
def state(T):
    parity,region=T
    return (parity,tuple(sorted(map(feature,region[:3]))+sorted(map(feature,region[3:]))))
def widths(s):
    return s[0],tuple(row[0]for row in s[1])
def below(a,b):
    return all(x<=y for x,y in zip(a,b))
@lru_cache(None)
def widthok(a,b):
    return any(all(below(x,y)for x,y in zip(a,c))for c in permutations(b))
def smaller(s,t):
    p,a=widths(s);q,b=widths(t)
    return p==q and all(widthok(a[i:i+3],b[i:i+3])for i in (0,3))
@lru_cache(None)
def rowselect(template,T):
    w,g=template
    if not below(w,feature(T)[0]):return None
    for v in sorted(set(permutations(w))):
        if not below(v,tuple(map(len,T))):continue
        for C in product(*(combinations(h,q) for h,q in zip(T,v))):
            a,b=feature(C)
            if a==w and below(b,g):return C
    return None
def lift(template,t):
    p,d=template;q,T=t
    assert p==q
    witness=[]
    for j in (0,3):
        for perm in permutations(range(j,j+3)):
            choices=[rowselect(d[j+k],T[z])for k,z in enumerate(perm)]
            if None not in choices:
                for k,z in enumerate(perm):
                    C=choices[k]
                    assert all(set(v)<=set(u)for v,u in zip(C,T[z]))
                    a,b=feature(C)
                    assert a==d[j+k][0] and below(b,d[j+k][1])
                    witness.append((z,C))
                break
        else:return None
    return tuple(witness)
def compute(targets):
    raw={t:data(t)for t in sorted(targets)}
    groups=defaultdict(list)
    for t,U in raw.items():groups[state(U)].append(t)
    order=sorted(groups,key=lambda p:(groups[p][0][0],-sum(sum(q[1])for q in p[1]),groups[p][0]))
    basis=[]
    for p in order:
        if not any(smaller(q,p)for q in basis):basis.append(p)
    assert all(not smaller(p,q) and not smaller(q,p) for p,q in combinations(basis,2))
    print('input',len(targets),'individual profiles',len(groups),'width minima',len(basis))
    assert (len(groups),len(basis))==(134, 81)
    covered=Counter()
    for j,q in enumerate(basis,1):
        print('template',j,*groups[q][0])
    for row,U in raw.items():
        p=state(U)
        for q in basis:
            if smaller(q,p)and lift(q,U)is not None:
                covered[q]+=1
                w=lift(q,U)
                assert sorted(z for z,C in w)==list(range(6))
                bits=sum(1<<x for z,C in w for y in C for x in y)
                assert bits.bit_count()==sum(len(y) for z,C in w for y in C)
                print('selection',*row,basis.index(q)+1,''.join(str(z)for z,C in w),f'{bits:036x}')
                break
        else:raise AssertionError(row)
    assert sum(covered.values())==176 and len(covered)==len(basis)
    print('cover',sum(covered.values()),len(covered),sorted(Counter(groups[p][0][1]for p in covered).items()))
    return groups,basis,covered
if __name__=='__main__':
    assert (ROOT/'targets176.txt').read_text()==body()
    compute(targets)
