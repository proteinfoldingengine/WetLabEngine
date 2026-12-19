#include <cmath>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <bit>
#include <cstdint>
#include <limits>
using namespace std;
static_assert(numeric_limits<double>::is_iec559 && sizeof(double)==8);
double up(double x){
 if(!isfinite(x)) abort();
 if(x==0)return numeric_limits<double>::denorm_min();
#ifdef WIDER
 return nextafter(x,numeric_limits<double>::infinity());
#else
 return bit_cast<double>(bit_cast<uint64_t>(x)+(x>0?1ULL:~0ULL));
#endif
}
double down(double x){return -up(-x);}
struct I{
 double l,h;
 I(double x=0):l(x),h(x){}
 I(double x,double y):l(x),h(y){if(!(x<=y))abort();}
 bool nz()const{return l>0||h<0;}
};
I operator+(I a,I b){return {down(a.l+b.l),up(a.h+b.h)};}
I operator-(I a,I b){return {down(a.l-b.h),up(a.h-b.l)};}
I operator*(I a,I b){
 double p=a.l*b.l,q=a.h*b.l,r=a.l*b.h,s=a.h*b.h;
 return {down(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s)))};
}
I sq(I a){I t=a*a;return I(max(0.,t.l),t.h);}
I rec(I a){if(a.l<=0)abort();return {down(1/a.h),up(1/a.l)};}
I root(I a){return {down(sqrt(a.l)),up(sqrt(a.h))};}
I unitroot(I a){return root(I(max(0.,a.l),min(1.,a.h)));}
I half(I x,bool upper){
 // exact dyadic endpoints at the depths used
 double m=(x.l+x.h)/2;
 return upper?I(m,x.h):I(x.l,m);
}
struct C{I x,y;};
C operator*(C a,C b){return {a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x};}
C bar(C a){return {a.x,I()-a.y};}


struct Pair{C x,y;};
Pair operator*(Pair a,Pair b){return {a.x*b.x,a.y*b.y};}
Pair rev(Pair a){return {bar(a.x),bar(a.y)};}
struct V{I x,y,z;};
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
V operator*(V a,V b){return {a.x*b.x,a.y*b.y,a.z*b.z};}
I dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
I dist(Pair a,V w){return 4*dot(w,{sq(a.x.y),sq(a.y.y),sq((a.x*bar(a.y)).y)});}
// Exclude solutions with all three sine vectors nonzero.
bool force(Pair *t,V w){
 V S[3],N[3],D[3];
 for(int i=0;i<3;i++){
  auto a=t[i];
  S[i]={a.x.y,a.y.y,(a.x*bar(a.y)).y};
  N[i]={I()-a.y.x,a.x.x,1};
  D[i]=w*S[i];
 }
 for(int i=0;i<3;i++){
  int j=(i+1)%3,l=(i+2)%3;
  if(dot(S[i],D[j]).nz())return true;
  if(dot(N[i],cross(D[j],D[l])).nz())return true;
  if(dot(w*cross(N[i],D[l]),cross(N[j],D[l])).nz())return true;
 }
 return false;
}
long long cnt[40]={};
#ifdef WIDER
constexpr double delta=1./128;
I target[]={{1339,1341},{413,415},{1693,1695}};
#else
constexpr double delta=0;
I target[]={1340,414,1694};
#endif
bool ray(I t,int sign,I d,I a,I b,I c,Pair &p){
 // x half-angle Cayley parameter [-1,1].
 auto cx=[](I v){return (1-sq(v))*rec(1+sq(v));};
 auto sx=[](I v){return 2*v*rec(1+sq(v));};
 I l=cx(t.l),r=cx(t.h);
 C X={I(min(l.l,r.l),t.nz()?max(l.h,r.h):1),I(sx(t.l).l,sx(t.h).h)};
 I h=4*a*b*sq(X.y);
 if(h.l>d.h)return false;
 // D=a+b exp(ix), |D|^2=(a+b)^2-h
 I f=sq(a+b)-h;
 if(f.l<1){p={X,{I(-1,1),I(-1,1)}};return true;}
 I len=root(f);
 if((a+b+len).l<=0){p={X,{I(-1,1),I(-1,1)}};return true;}
 I v=h*rec(a+b+len);
 // 72^2 - (|D|+c)^2=v(144-v)
 I div=4*c*len; if(div.l<=0){p={X,{I(-1,1),I(-1,1)}};return true;}
 I s=(d-v*(144-v))*rec(div);
 if(s.h<0||s.l>1)return false;
 C Z={unitroot(1-s),sign*unitroot(s)};
 I im=2*b*X.x*X.y;
 I re=a+b-2*b*sq(X.y);
 I den=2*len*(len+re);
 if(den.l<=0){p={X,{I(-1,1),I(-1,1)}};return true;}
 I sn=im*rec(root(den));
 C Y=C{unitroot(1-sq(sn)),sn}*Z;
 p={X,Y};return true;
}
void visit(I k,I *t,int signs,int depth){
 cnt[depth]++;
 I a=72-8*k,b=I(3-delta,3+delta)*k,c=I(5-delta,5+delta)*k;
 V w={a*b,a*c,b*c};
 Pair p[3],u[3];
 for(int i=0;i<3;i++)if(!ray(t[i],signs>>i&1?1:-1,target[i],a,b,c,p[i]))return;
 for(int i=0;i<3;i++){
   int j=(i+1)%3,l=(i+2)%3;
   if((dist(p[j]*rev(p[l]),w)-target[i]).nz())return;
   u[i]=p[j]*p[l]*rev(p[i]);
 }
 if(force(u,w))return;
 if(depth>=9){fprintf(stderr,"Unresolved box\n");abort();}
 for(int l=0;l<16;l++){
   I q[3];
   for(int i=0;i<3;i++)q[i]=half(t[i],l>>i&1);
   visit(half(k,l&8),q,signs,depth+1);
 }
}
int main(){
 long long all=0;
 I t[3]={I(-1,1),I(-1,1),I(-1,1)};
 for(int j=0;j<8;j++){

   fill(cnt,cnt+40,0LL);
   visit(I(.75,6),t,j,0);
   long long total=0;
   printf("chart %d ",j);
   for(int i=0;i<13;i++)if(cnt[i]){printf("%d:%lld ",i,cnt[i]);total+=cnt[i];}
   all+=total; printf("total %lld unresolved 0\n",total);fflush(stdout);
 }
 printf("All eight charts: %lld boxes, none unresolved.\n",all);
}
