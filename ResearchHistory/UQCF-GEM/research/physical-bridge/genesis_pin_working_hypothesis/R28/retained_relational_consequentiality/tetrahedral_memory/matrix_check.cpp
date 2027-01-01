// Direct 3x3 integer matrix enumeration. No use of the three-coordinate recurrence.
// Requires C++17 with signed __int128, for example GCC or Clang.
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
using I = __int128;
using M = std::array<I, 9>;
constexpr int v[4][3]={{1,1,1},{1,-1,-1},{-1,1,-1},{-1,-1,1}};
M Q[4];
M mul(const M &a, const M &b) {
    M r{};
    for (int i=0;i<3;++i) for (int j=0;j<3;++j)
        for (int k=0;k<3;++k) r[3*i+j]+=a[3*i+k]*b[3*k+j];
    return r;
}
M step(const M &a, int j) {return mul(mul(Q[j],a),Q[j]);}
I trace(const M &a) {return a[0]+a[4]+a[8];}
I power(I x, int n) {I y=1; while(n--) y*=x; return y;}
I upper_root(I x) {
    // Correct a floating seed by exact comparisons. The final inequality is checked.
    assert(x>0);
    I r=I(std::sqrt((long double)x));
    while(r*r<x) ++r;
    while((r-1)*(r-1)>=x) --r;
    assert((r-1)*(r-1)<x && r*r>=x);
    return r;
}
constexpr int depth=14;
I low=0, high=0, total=0;
void visit(const M &x, int last, int left) {
    if(left) {
        for(int j=0;j<4;++j) if(j!=last) visit(step(x,j),j,left-1);
        return;
    }
    for(int i=0;i<3;++i)
        assert(x[3*i]*v[last][0]+x[3*i+1]*v[last][1]+x[3*i+2]*v[last][2]==0);
    I t=trace(x), ss=0;
    for(I a:x) ss+=a*a;
    // This signed difference is supported on a plane. Its two nonzero
    // eigenvalues have opposite signs so its squared trace norm is 2 ss - t^2.
    assert(ss-t*t==2*90*90*12*power(9,depth)/25);
    assert(t%36==0 && (2*ss-t*t)%1296==0);
    low+=(t<0?-t:t)/36;
    high+=upper_root((2*ss-t*t)/1296);
    ++total;
}
int main() {
    for(int j=0;j<4;++j) for(int a=0;a<3;++a) for(int b=0;b<3;++b)
        Q[j][3*a+b]=3*(a==b)-v[j][a]*v[j][b];
    M id={1,0,0,0,1,0,0,0,1};
    M x=step(step(id,1),0), y=step(step(id,2),0);
    assert(trace(x)==90 && trace(y)==90);
    for(int i=0;i<9;++i) x[i]-=y[i];
    visit(x,0,depth);
    assert(total==power(3,depth) && low==62655088842957792LL && high==62660632164337815LL);
    std::cout << "matrix words " << (int64_t)total << " lower " << (int64_t)low
              << " upper " << (int64_t)high << " denominator " << (int64_t)(5*power(15,depth)) << "\n";
}
