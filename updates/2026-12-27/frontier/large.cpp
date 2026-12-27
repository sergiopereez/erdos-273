// An upper bound for the product F over primes at most 10^8.
// Integer arithmetic. The accumulator is rounded up at each prime.
#include <cstdint>
#include <cassert>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
int main(){
    using Wide=unsigned __int128;
    constexpr int Q=100000000;
    constexpr uint64_t scale=100000000000000ULL;
    std::vector<bool> composite(Q+1,false);
    uint64_t value=scale;
    int count=0;
    for(int p=2;p<=Q;p++)if(!composite[p]){
        if(p<=Q/p)for(int j=p*p;j<=Q;j+=p)composite[j]=true;
        ++count;
        uint64_t den=uint64_t(p-1)*(p-1);
        Wide next=value+(Wide(value)*(3ULL*p-1)+den-1)/den;
        assert(next<Wide(100000)*scale);
        value=uint64_t(next);
    }
    std::cout<<Q<<" "<<count<<" "<<value<<" "<<scale<<"\n";
}
