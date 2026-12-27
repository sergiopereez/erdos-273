// Adapted by Sergio Perez with OpenAI Codex, 2026-12-26.
// Derived from Scott Leibrand's frontier/fibers.cpp (see LICENSE and README.md).
// Changes: verify only 427, integer supporting lines, accelerated columns,
// singleton saturation test and colour search for the full range of weights.
// Input: numerator of lambda, denominator, claimed minimum of n G + k H.
// The endpoints (1,0) and (0,1) check G and H separately.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using V=vector<int>;
using Six=array<int,6>;
constexpr int N=720;
bool admiss(int d){
 if(d<4)return false;
 for(int k=2;k*k<=d+1;k++)if((d+1)%k==0)return false;
 return true;
}
struct Problem{
 int bias,bonus,target;
 static constexpr int r=7,c=11,mark=5;
 int assigned[N+1]={};
 int weights[N];
 int wt(int x)const{return weights[x];}
 int sumwt(const V& v)const{int n=0;for(int x:v)n+=wt(x);return n;}
 V base,row,col,dot;
 int phase[N+1]={}, width[N]={};
 long long visited=0,probes=0;
 // Distances to already assigned base classes in the same parity.
 array<int,14> signature(int i,int a){
   array<int,14> s{};s[0]=a%2;
   for(int j=0;j<i;j++){
     int m=base[j],diff=abs(phase[m]-a);
     if(diff%2==0)s[j+1]=gcd(diff,gcd(m,base[i]));
   }
   return s;
 }
 bool closed(int score)const{return score>=target;}
 // Distinct projections having identical intersections need only be counted once.
 struct Options{int d,cap;vector<V> addr;};
 Options project(const V& free,int d){
   vector<V> v(d);
   for(int x:free)v[x%d].push_back(x);
   v.erase(remove_if(v.begin(),v.end(),[](auto &a){return a.empty();}),v.end());
   sort(v.begin(),v.end(),[](auto&a,auto&b){return a.size()>b.size();});
   if(v.empty())v.emplace_back();
   if(bonus)sort(v.begin(),v.end(),[&](auto &a,auto &b){return sumwt(a)>sumwt(b);});
   return {d,sumwt(v[0]),std::move(v)};
 }
 int maximum(const V& free,int d){
   assert(d>0&&d<=N);int a[N];fill_n(a,d,0);
   for(int x:free)a[x%d]+=wt(x);
   return *max_element(a,a+d);
 }
 // A column may take only one residue in each projection.
 struct Bin{int d,m; V pre;};
 struct Profile{int cap=0;vector<Bin> bins;};
 vector<Profile> catalogs;
 int active[N]={};
 int fastcol(const Profile& h){
   int best=0;
   for(auto &b:h.bins){
     if(b.m<=best)break;
     int tot=0;
     for(int x:b.pre)tot+=active[x];
     best=max(tot,best);
   }
   return best;
 }
 void prepare(const V& free){
   catalogs.clear();
   for(int x:free)active[x]=r*wt(x);
   for(int d:col){
     vector<Bin> w(d);
     for(int a=0;a<d;a++)w[a]={a,0,{}};
     for(int x:free){
       auto& h=w[x%d];h.m+=r*wt(x);h.pre.push_back(x);
     }
     w.erase(remove_if(w.begin(),w.end(),[](auto&v){return !v.m;}),w.end());
     sort(w.begin(),w.end(),[](auto &a,auto &b){return a.m>b.m;});
     catalogs.push_back({w.empty()?0:w[0].m,std::move(w)});
   }
 }

 // Extra branch for a weighted sum. Colour the projected 7-rows, up to renaming digits.
 // Reprice a singleton by its best choice of a 7-digit shared across its cells.
 int usedbits[N]={},left[N]={};
 V rowset[N];
 long long coloring=0;int dotUpper=0;
 void paint(const V& free, const V& order,int ix,int used,int raw){
    ++coloring;
    if(raw>=target)return;
    if(ix>=6){
      int cost=0;
      for(int x:free){
        active[x]=wt(x)*max(0,7-__builtin_popcount(usedbits[x])-left[x]);
        cost+=11*active[x];
      }
      for(auto &h:catalogs)cost-=fastcol(h);
      if(cost-dotUpper>=target)return;
      for(int d:dot){
        int best=0;
        int a[7*N];fill_n(a,7*d,0);
        for(int x:free)if(active[x])for(int j=0;j<7;j++)if(!(usedbits[x]>>j&1)){
          int t=x%d+j*d;
          best=max(best,a[t]+=wt(x));
        }
        cost-=best;
      }
      if(cost>=target)return;
      if(ix==int(order.size())){
        cerr<<"Unclosed colour assignment "<<cost<<" below "<<target<<endl;
        exit(2);
      }
    }
    int d=order[ix];const auto& cells=rowset[d];
    for(int q=0;q<7 && q<=used;q++){
       int inc=0;
       V changed;
       for(int x:cells){
         int w=7-__builtin_popcount(usedbits[x])-left[x];
         if(usedbits[x]>>q&1){if(w>=0)inc+=wt(x);}
         else {changed.push_back(x);usedbits[x]|=1<<q;}
         --left[x];
       }
       paint(free,order,ix+1,max(used,q+1),raw+inc);
       for(int x:changed)usedbits[x]^=1<<q;
       for(int x:cells)++left[x];
    }
 }
 void saturation(const V& free,int raw){
    assert(col.size()==10);
    for(int x:free){left[x]=7-width[x];assert(!usedbits[x]);}
    V order=row;
    for(int d:order){
      rowset[d].clear();
      for(int x:free)if(x%d==assigned[d])rowset[d].push_back(x);
    }
    sort(order.begin(),order.end(),[&](int a,int b){return rowset[a].size()>rowset[b].size();});
    paint(free,order,0,0,raw);
    for(int x:free)active[x]=wt(x)*max(width[x],0);
 }
 void split(const V& free,const vector<Options>& opts,int ix,int value){
   ++probes;
   int remaining=value;
   for(auto &h:catalogs)remaining-=fastcol(h);
   if(closed(remaining))return;
   if(ix==int(opts.size())){
       int raw=remaining;
       V available;
       for(int x:free)if(width[x]>0)available.push_back(x);
       for(int d:dot)remaining+=maximum(free,d)-maximum(available,d);
       if(remaining<target)saturation(free,raw);
       return;
   }
   const auto &o=opts[ix];
   for(auto &v:o.addr){
     int loss=c*(o.cap-sumwt(v));
     if(closed(remaining+loss))break;
     for(int x:v){
       if(--width[x]<0)loss+=c*wt(x);
       else active[x]-=wt(x);
     }
     assigned[o.d]=v.empty()?0:v.front()%o.d;
     if(!closed(remaining+loss))split(free,opts,ix+1,value+loss);
     for(int x:v)if(++width[x]>0)active[x]+=wt(x);
   }
 }
 void walk(int ix,const V& free){
   ++visited;
   int value=77*sumwt(free);
   for(int d:dot)value-=maximum(free,d);
   for(int d:row)value-=c*maximum(free,d);
   int bound=value;
   for(int d:col)bound-=r*maximum(free,d);
   for(int j=ix;j<int(base.size());j++)bound-=77*maximum(free,base[j]);
   if(closed(bound))return;
   if(ix==int(base.size())){
     vector<Options> opts;
     for(int d:row)opts.push_back(project(free,d));
     for(int x:free)width[x]=r;
     prepare(free);
     dotUpper=0;for(int d:dot)dotUpper+=maximum(free,d);
     split(free,opts,0,value);return;
   }
   int m=base[ix],cut=maximum(free,m);if(!cut){phase[m]=0;walk(ix+1,free);return;}
   int freq[N]={};for(int x:free)freq[x%m]+=wt(x);
   set<array<int,14>> seen;
   for(int a=0;a<m;a++)if(freq[a]>0&&!closed(bound+77*(cut-freq[a]))&&seen.insert(signature(ix,a)).second){
      phase[m]=a;V next;next.reserve(free.size());
      for(int x:free)if(x%m!=a)next.push_back(x);
      walk(ix+1,next);
   }
 }
 void run(Six preset){
   for(int x=0;x<N;x++)weights[x]=bias+bonus*int(x%6==mark);
   for(int d=1;d<=N;++d)if(N%d==0){
     if(admiss(d))base.push_back(d);
     if(admiss(d*r))row.push_back(d);
     if(admiss(d*c))col.push_back(d);
     if(admiss(d*77))dot.push_back(d);
   }
   assert(base.size()==13&&row.size()+col.size()==22&&dot.size()==8);
   assert(row.size()==12&&col.size()==10);
   int start=6;
   for(int i=0;i<start;i++)phase[base[i]]=preset[i];
   V free;
   for(int x=0;x<N;x++){
     bool good=true;
     for(int i=0;i<start;i++)if(x%base[i]==phase[base[i]])good=false;
     if(good&&wt(x)>0)free.push_back(x);
   }
   walk(start,free);
   cout<<"PASS "<<bias<<" "<<bonus<<" "<<target<<" base "<<visited<<" row "<<probes<<" colour "<<coloring<<endl;
 }
};
int main(){
 bool read=false;
 while(true){
    Problem t{};
    if(!(cin>>t.bias>>t.bonus>>t.target))break;
    assert(t.bias>=0&&t.bonus>=0&&t.bias+t.bonus<=16000);
    assert(t.target>0&&t.target<=55440*(t.bias+t.bonus));
    t.run({0,1,0,3,2,5});
    read=true;
 }
 assert(read&&cin.eof());
}
