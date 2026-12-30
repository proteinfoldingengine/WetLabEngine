// Run from batch79 with ../batch74/events.txt available. C++17, assertions on.
#include <bitset>
#include <cassert>
#include <fstream>
#include <iostream>
#include <array>
using namespace std;
constexpr int n=380;
using Row=bitset<n>;
using Matrix=array<Row,n>;
Matrix R,H,A,B;
int main(){
 ifstream input("../batch74/events.txt");
 long long p[n][4];
 for(auto &r:p)for(auto &x:r)assert(input>>x);
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
  __int128 gap=0;
  for(int k=0;k<4;k++){__int128 d=p[i][k]-p[j][k];gap+=(k?-1:4)*d*d;}
  assert(gap!=0);
  if(gap>0)R[i].set(j);
 }
 H=R;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(R[i][j])H[i]&=~R[j];
 int hits=0;
 for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){
  for(int i=n-1;i>=0;i--){
   A[i].reset();B[i].reset();
   if(i==a||i==b)continue;
   Row links=H[i];links.reset(a);links.reset(b);
   for(size_t j=links._Find_first();j<n;j=links._Find_next(j)){A[i]|=A[j];B[i]|=B[j];}
   A[i]|=links;B[i]|=links;
   if(i==0||i==128){
    int x=i?255:273,y=i?273:255;
    if(x!=a&&x!=b){A[i]|=A[x];A[i].set(x);}
    if(y!=a&&y!=b){B[i]|=B[y];B[i].set(y);}
   }
   if(A[i]!=B[i]){
    cerr<<a<<" "<<b<<" "<<i<<" "<<(A[i]^B[i])._Find_first()<<endl;
    assert(a==221&&b==228&&i==128&&A[i][255]&&(A[i]^B[i]).count()==1);
    hits++;
   }
  }
 }
 assert(hits==1);
 cout<<"72010 double deletions, one differing entry\n";
}
