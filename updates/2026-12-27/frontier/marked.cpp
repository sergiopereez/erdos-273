// Sergio Perez, with OpenAI Codex, 26 December 2026.
// Direct check on x = 5+6y. All coordinates and all labels below refer to y.
// No input files or search transcripts are used.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Mask=unsigned __int128;
using V=vector<int>;
using Options=vector<Mask>;
int size_of(Mask x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
int pop(Mask& x){
    int a=(uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));
    x&=x-1;return a;
}
Mask layer[121][120],universe=(Mask(1)<<120)-1;
V base,rows,cols,dots;
set<Mask> shapes;
int lowest=235;
long long shape_tests=0,expanded=0,projected=0,paints=0,checked=0;
void derive(){
    for(int m=18;m<=55440;m++)if(55440%m==0){
        bool prime=true;
        for(int p=2;p*p<=m+1;p++)if((m+1)%p==0)prime=false;
        if(!prime)continue;
        int t=gcd(77,m), q=m/t/gcd(m,6);
        assert(120%q==0);
        (t==1?base:t==7?rows:t==11?cols:dots).push_back(q);
    }
    for(V* v:{&base,&rows,&cols,&dots})sort(v->begin(),v->end());
    assert(base==V({3,5,6,10,12,20,30,40}));
    assert(rows.size()==12&&cols.size()==10&&dots.size()==8);
    for(int d=1;d<=120;d++)if(120%d==0)
        for(int x=0;x<120;x++)layer[d][x%d]|=Mask(1)<<x;
}
// Canonicalize independent binary subtrees at depths 1,2. Preserve parity and y mod 15.
Mask canonical(Mask m){
    for(int d:{4,2})for(int a=0;a<d;a++){
        Mask A=m&layer[2*d][a],B=m&layer[2*d][a+d];
        Mask Aup=0,Bdown=0;
        for(Mask z=A;z;){int x=pop(z);Aup|=Mask(1)<<((x+120-15*d)%120);}
        for(Mask z=B;z;){int x=pop(z);Bdown|=Mask(1)<<((x+15*d)%120);}
        if((Aup|Bdown)<(A|B))m=(m&~(A|B))|Aup|Bdown;
    }
    return m;
}
void domains(int i,Mask m){
    if(i==8){shape_tests++;shapes.insert(canonical(m));return;}
    int d=base[i];
    for(int a=0;a<d;a++)if(m&layer[d][a])domains(i+1,m&~layer[d][a]);
}
struct Search{
    Mask initial,selected[12],digits[7]{};
    array<Options,12> R;
    array<Options,10> C;
    array<Options,8> D;
    int width[120]{},suffix[13]{},filled[120]{};
    Options choices(int d){
        Options s;
        for(int a=0;a<d;a++)if(auto u=initial&layer[d][a])s.push_back(u);
        assert(!s.empty());
        sort(s.begin(),s.end(),[](Mask x,Mask y){return size_of(x)>size_of(y);});
        return s;
    }
    int column_cost(){
        int cost=0;
        for(auto& list:C){
            int best=0;
            for(Mask q:list){
                if(7*size_of(q)<=best)break;
                int v=0;
                while(q)v+=max(width[pop(q)],0);
                best=max(best,v);
            }
            cost+=best;
        }
        return cost;
    }
    int singles(Mask available,bool marked){
        int cost=0;
        for(auto& list:D){
            int best=0;
            for(Mask s:list){
                if(size_of(s)<=best)break;
                Mask m=s&available;
                if(!marked)best=max(best,size_of(m));
                else if(size_of(m)>best)for(Mask h:digits)best=max(best,size_of(m&~h));
            }
            cost+=best;
        }
        return cost;
    }
    bool closed(bool marked){
        int area=0;Mask live=0;
        for(Mask s=initial;s;){
            int x=pop(s);
            if(width[x]>0){area+=width[x];live|=Mask(1)<<x;}
        }
        return 11*area-column_cost()-singles(live,marked)>=lowest;
    }
    void colors(int i,int used){
        paints++;
        if(closed(true))return;
        if(i==12){checked++;return;}
        Mask a=selected[i];
        for(int j=0;j<7&&j<=used;j++){
            Mask old=digits[j],both=old&a;
            digits[j]=old|a;
            for(Mask s=both;s;)++width[pop(s)];
            colors(i+1,max(used,j+1));
            for(Mask s=both;s;)--width[pop(s)];
            digits[j]=old;
        }
    }
    void decide(int i,int area,int dot){
        projected++;
        int bound=11*(area-suffix[i])-column_cost()-dot;
        if(bound>=lowest)return;
        if(i==12){
            if(closed(false))return;
            colors(0,0);return;
        }
        int cap=size_of(R[i][0]);
        for(Mask a:R[i]){
            if(bound+11*(cap-size_of(a))>=lowest)break;
            int k=area;
            for(Mask t=a;t;)if(--width[pop(t)]>=0)--k;
            selected[i]=a;
            decide(i+1,k,dot);
            for(Mask t=a;t;)++width[pop(t)];
        }
    }
    void run(Mask m){
        initial=m;
        int area=7*size_of(m),dot=0,cheap=11*area;
        for(int d:rows){int t=0;for(int a=0;a<d;a++)t=max(t,size_of(m&layer[d][a]));cheap-=11*t;}
        for(int d:cols){int t=0;for(int a=0;a<d;a++)t=max(t,size_of(m&layer[d][a]));cheap-=7*t;}
        for(int d:dots){int t=0;for(int a=0;a<d;a++)t=max(t,size_of(m&layer[d][a]));dot+=t;}
        if(cheap-dot>=lowest)return;
        expanded++;
        for(Mask t=m;t;)width[pop(t)]=7;
        for(int i=0;i<12;i++)R[i]=choices(rows[i]);
        for(int i=0;i<10;i++)C[i]=choices(cols[i]);
        for(int i=0;i<8;i++)D[i]=choices(dots[i]);
        for(int i=11;i>=0;i--)suffix[i]=suffix[i+1]+size_of(R[i][0]);
        decide(0,area,dot);
    }
};
int main(){
    derive();
    for(int a:{1,6})domains(4,universe&~(layer[3][0]|layer[5][0]|layer[6][1]|layer[10][a]));
    cout<<"completed base choices "<<shape_tests<<" residual masks "<<shapes.size()<<endl;
    for(Mask m:shapes){assert(m);Search s{};s.run(m);}
    cout<<"expanded "<<expanded<<" projections "<<projected<<" colour nodes "<<paints<<" surviving leaves "<<checked<<endl;
    assert(checked==0);
    cout<<"PASS minimum at least "<<lowest<<endl;
}
