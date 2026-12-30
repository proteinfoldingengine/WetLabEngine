// Exhaustive E1 count on the supplied twin fixture. Input from multichart.py.
// A column loses at most one position. Original types are >=8 bits apart,
// so erasing <=3 more positions cannot merge columns of different types.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
struct Family {
    array<int,121> member{};
    int removed[2][2]{}; // 0 means intact, chart i is encoded as i+1
};
struct Counts {
    int n[3]{};
    vector<array<int,4>> examples;
};
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int mode, size, nf;
    while (cin >> mode >> size >> nf) {
        bool source[121]{};
        for(int i=0,s;i<size;++i){cin>>s;source[s]=true;}
        vector<Family> families(nf);
        for(auto &f:families){
            for(int i=0,t;i<25;++i){cin>>t;f.member[t]=1;}
            for(auto &w:f.removed) for(int &x:w) cin>>x;
        }
        assert(cin);
        Counts count;
        auto test=[&](int a,int b,int c){
            if(mode==1 && !source[a] && (b<0 || !source[b])) return;
            int diag[8]{}, mixed[64]{};
            bool complement_equal=true;
            // Within a family the complement is determined by the removed
            // coordinate, or 0 if that coordinate belongs to the erased set.
            for(const auto &f:families){
                int pat=f.member[a]+(b<0?0:2*f.member[b])+(c<0?0:4*f.member[c]);
                int comp[2][2];
                for(int w=0;w<2;++w){
                    int obs[2];
                    for(int j=0;j<2;++j){
                        int x=f.removed[w][j];
                        int mask=x==0?0:x==a+1?1:x==b+1?2:x==c+1?4:0;
                        comp[w][j]=mask?0:x;
                        obs[j]=pat & ~mask;
                        diag[obs[j]]+=(w==0?1:-1);
                    }
                    if(comp[w][0]==comp[w][1] && obs[0]!=obs[1]){
                        int key=8*min(obs[0],obs[1])+max(obs[0],obs[1]);
                        mixed[key]+=(w==0?1:-1);
                    }
                    if(comp[w][0]>comp[w][1]) swap(comp[w][0],comp[w][1]);
                }
                if(comp[0][0]!=comp[1][0] || comp[0][1]!=comp[1][1]) complement_equal=false;
            }
            int code=0;
            if(any_of(diag,diag+8,[](int x){return x!=0;})) code=1;
            else if(complement_equal || any_of(mixed,mixed+64,[](int x){return x!=0;})) code=2;
            ++count.n[code];
            if(code && count.examples.size()<6) count.examples.push_back({a,b,c,code});
        };
        if(mode==2){
            for(int a=0;a<121;++a)for(int b=a+1;b<121;++b)for(int c=b+1;c<121;++c)test(a,b,c);
        }else{
            for(int a=0;a<121;++a)test(a,-1,-1);
            for(int a=0;a<121;++a)for(int b=a+1;b<121;++b)test(a,b,-1);
        }
        for(int n:count.n)cout<<n<<' ';
        for(const auto &r:count.examples)for(int x:r)cout<<x<<' ';
        cout<<'\n';
    }
}
