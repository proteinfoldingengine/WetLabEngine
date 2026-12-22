// Retrospective enumeration. g++ -std=c++17 -O2 intervals.cpp -o intervals
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#include <string>
#include <functional>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif
int bits(int x){return __builtin_popcount(unsigned(x));}
int id(int x){return __builtin_ctz(unsigned(x));}
int n,k,pa[5],child[5],start;
using Row=array<long long,20>;
Row total[6][5][7];
struct Record{int profile,height,paths;};
map<int,Record> states;
int view(int cover,int i){return (cover>>(5*i))&31;}
int at(int profile,int v){return (profile>>(3*v))&7;}
int parent(int bit){return pa[id(bit)%5];}
int local(int cover,int v){
 int best=k+1;
 for(int s=0;s<1<<k;s++)if(bits(s)<best){
  int a=0;
  for(int b=s;b;b&=b-1)a|=view(cover,id(b));
  if((a&child[v])==child[v])best=bits(s);
 }
 assert(best<=k);return best;
}
void visit(int removed){
 if(states.count(removed))return;
 int c=start^removed,profile=0,h=1,nodes=0;
 for(int i=0;i<k;i++) nodes|=view(c,i);
 assert(nodes==(1<<n)-1);
 for(int v=0;v<n;v++){
  int t=local(c,v);profile|=t<<(3*v);h=max(h,t);
 }
 states[removed]={profile,h,0};
 if(bits(removed)==(n==5?5:6))return;
 for(int i=0;i<k;i++)for(int v=1;v<n;v++){
  int y=view(c,i);
  if(!(y&(1<<v))||(y&child[v]))continue;
  for(int j=0;j<k;j++)if(i!=j&&(view(c,j)&(1<<v))){
   visit(removed|(1<<(i*5+v)));break;
  }
 }
}
template<class F>void subsets(int mask,F f){
 for(int a=mask;;a=mask&(a-1)){f(a);if(!a)break;}
}
void audit(){
 states.clear();visit(0);
 for(auto&[d,r]:states){
  auto &z=total[n][k][bits(d)];z[0]++;
  int paths=d?0:1, zero=0,one=0;
  vector<int> ideals;
  subsets(d,[&](int a){
   if(!states.count(a))return;
   ideals.push_back(a);int h=states.at(a).height,enabled=0;
   for(int m=d^a;m;m&=m-1){
    int e=m&-m;auto it=states.find(a|e);
    if(it==states.end())continue;
    ++enabled;int delta=it->second.height-h;assert(delta==0||delta==1);
    (delta?one:zero)|=e;
    if((a|e)==d)paths+=states.at(a).paths;
   }
   z[3]+=enabled*(enabled-1)/2;
  });
  assert(paths>0);r.paths=paths;z[2]+=paths;z[1]+=ideals.size();
  z[14]+=(zero&one)!=0;z[15]+=paths>1;
  int seen=0;vector<int> components;
  for(int v=0;v<n;v++){
   int mask=0;
   for(int b=d;b;b&=b-1)if(parent(b&-b)==v)mask|=b&-b;
   int len=1<<bits(mask);
   z[4]+=len;if(mask)z[12]+=len;if(child[v])z[13]+=len;
   if(!mask)continue;
   map<int,int> f;
   for(int a:ideals){
    int val=at(states.at(a).profile,v);
    auto ins=f.emplace(a&mask,val);
    assert(ins.first->second==val);
   }
   assert(int(f.size())==len);
   // Form all Mobius coefficients by direct alternating sum.
   vector<int> groups;
   for(int b=mask;b;b&=b-1)groups.push_back(b&-b);
   set<int> edges;
   for(auto [b,x]:f){
    int coef=0;
    subsets(b,[&](int a){coef+=((bits(b^a)&1)?-1:1)*f.at(a);});
    if(!coef)continue;
    int deg=bits(b);
    if(deg>=3&&deg<=5){++z[9+deg-3];seen|=1<<deg;}
    for(int u=b;u;u&=u-1)for(int w=u&(u-1);w;w&=w-1)edges.insert((u&-u)|(w&-w));
   }
   // Cross-check edge set using actual pair contrasts in every background.
   for(int a:groups)for(int b:groups)if(a<b){
    bool mixed=false;
    subsets(mask^a^b,[&](int l){mixed|=(f.at(l|a|b)+f.at(l)!=f.at(l|a)+f.at(l|b));});
    assert(mixed==bool(edges.count(a|b)));
   }
   for(int edge:edges){
    int merged=edge;
    for(int &g:groups)if(g&edge){merged|=g;g=0;}
    groups.push_back(merged);
   }
   for(int g:groups)if(g)components.push_back(g);
   for(auto [b,x]:f){
    int y=f.at(0);for(int g:groups)if(g)y+=f.at(b&g)-f.at(0);
    assert(y==x);
   }
  }
  for(int i=3;i<=5;i++)z[5+i-3]+=bool(seen&(1<<i));
  z[8]+=seen!=0;
  if(n<=4&&bits(d)<=5){
   set<int> profiles,rich;
   for(int a:ideals){
    profiles.insert(states.at(a).profile);
    int signature=0;
    for(int g:components){
     int v=parent(g&-g);
     int inc=local(start^(a&g),v)-at(states.at(0).profile,v);
     assert(inc>=0&&inc<=3);
     signature=4*signature+inc;
    }
    rich.insert(signature);
   }
   assert(rich.size()>=profiles.size());
   z[16]+=ideals.size()-profiles.size();z[17]+=ideals.size()-rich.size();
   z[18]+=rich.size()>profiles.size();z[19]+=ideals.size()>rich.size();
  }
 }
}
void tree(){
 fill(child,child+5,0);
 for(int j=1;j<n;j++)child[pa[j]]|=1<<j;
 vector<int> all;
 for(int y=1;y<1<<n;y+=2){
  bool ok=true;
  for(int j=1;j<n;j++)if((y>>j&1)&&!(y>>pa[j]&1))ok=false;
  if(ok)all.push_back(y);
 }
 function<void(int,int,int,int)> select=[&](int i,int j,int c,int u){
  if(j==k){if(u==(1<<n)-1){start=c;audit();}return;}
  for(;i<int(all.size());i++)select(i+1,j+1,c|(all[i]<<(5*j)),u|all[i]);
 };
 for(k=1;k<=4;k++)select(0,0,0,0);
}
int main(){
 for(n=1;n<=5;n++){
  set<string> seen;
  function<string(int)> code=[&](int v){
   multiset<string> a;for(int j=1;j<n;j++)if(pa[j]==v)a.insert(code(j));
   string s="(";for(auto x:a)s+=x;return s+")";
  };
  function<void(int)> build=[&](int v){
   if(v==n){if(seen.insert(code(0)).second)tree();return;}
   for(pa[v]=0;pa[v]<v;pa[v]++)build(v+1);
  };build(1);
  for(k=1;k<=4;k++)for(int count=0;count<=(n==5?5:6);count++){
   cout<<n<<" "<<k<<" "<<count;for(auto x:total[n][k][count])cout<<" "<<x;cout<<"\n";
  }
 }
}
