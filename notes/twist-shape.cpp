// Large-beta ratio on L=(n,2n,2n,2n) and its iterated shape limit.
// Build with g++ -O3 -std=c++17 twist-shape.cpp -o twist-shape
// Run ./twist-shape. Only finite sums and scalar functions are evaluated.
#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <utility>
#include <vector>

using Real=long double;
using Four=std::array<int,4>;
using Six=std::array<int,6>;
using Triple=std::array<int,3>;
using Scores=std::array<Real,6>;
const Real pi=acosl(-1.L);

Triple triple(int k) { return {k%3,(k/3)%3,k/9}; }
int mod(int k) { return (k%3+3)%3; }

// Bin nonzero characters by (nonzero temporal coordinate, spatial support).
// Each qualifying form has rank two over F3. The two orientations count twice.
std::map<Six,int> count_forms() {
    std::map<Six,int> counts;
    int total=0;
    for (int i=1;i<27;i++) for (int j=0;j<27;j++) {
        const auto m=triple(i), k=triple(j);
        if (mod(m[0]*k[0]+m[1]*k[1]+m[2]*k[2])) continue;
        std::set<Four> image;
        for (int a=0;a<3;a++) for (int b=0;b<27;b++) {
            Triple v=triple(b);
            Four z{};
            for (int l=0;l<3;l++) {
                int q=(l+1)%3, r=(l+2)%3;
                z[0]+=k[l]*v[l];
                z[l+1]=mod(-k[l]*a+m[r]*v[q]-m[q]*v[r]);
            }
            z[0]=mod(z[0]);
            image.insert(z);
        }
        if (image.size()!=9) throw std::runtime_error("rank");
        Six freq{};
        for (const auto& z:image) if (z!=Four{}) {
            int s=(z[1]!=0)+(z[2]!=0)+(z[3]!=0);
            if (!s) throw std::runtime_error("pure temporal shift");
            ++freq[3*(z[0]!=0)+s-1];
        }
        ++counts[freq];
        ++total;
    }
    if (total!=234) throw std::runtime_error("flux count");
    return counts;
}

// Low-time heat integral in winding coordinates, then its reciprocal-lattice
// complement. For integer j, Gamma(j,x) = (j-1)! exp(-x) sum_{k<j} x^k/k!.
Real gamma_upper(int j,Real x) {
    Real y=1, power=1;
    for (int k=1;k<j;k++) {
        power*=x;
        y=k*y+power;
    }
    return y*expl(-x);
}
Real sq(Real x) { return x*x; }
std::pair<Real,Real> shape(int t,int s,int radius,Real cut) {
    Real A=0,B=0;
    for (int i=-radius;i<=radius;i++)
    for (int j=-radius;j<=radius;j++)
    for (int k=-radius;k<=radius;k++)
    for (int l=-radius;l<=radius;l++) {
        int spatial=i*i+4*(j*j+k*k+l*l);
        if (spatial!=0) {
            Real a=spatial/4.L;
            Real phase=(mod(t*i+j+(s>=2?k:0)+(s>=3?l:0))?-.5L:1.L)
                      -(i%2?-1.L:1.L);
            Real fourth=sq(i*i)+16*(sq(j*j)+sq(k*k)+sq(l*l));
            Real r=a/cut, weight=phase/(2*pi*pi);
            A+=weight*gamma_upper(2,r)/sq(a);
            B+=weight/12*(3*gamma_upper(3,r)/(sq(a)*a)
               -.75L*spatial*gamma_upper(4,r)/sq(sq(a))
               +fourth*gamma_upper(5,r)/(16*sq(sq(a))*a));
        }
        for (int half=0;half<=1;half++) {
            Real u=sq(2*pi*(i+(half?.5L:t/3.L)));
            Real v=sq(pi*(j+(half?0.L:1.L/3)));
            Real w=sq(pi*(k+(!half&&s>=2?1.L/3:0.L)));
            Real z=sq(pi*(l+(!half&&s>=3?1.L/3:0.L)));
            Real p=u+v+w+z, sign=half?-1.L:1.L;
            if (cut*p>70) continue;
            A-=sign*std::expint(-cut*p);
            B+=sign*(u*u+v*v+w*w+z*z)*expl(-cut*p)/(12*p);
        }
    }
    return {A,B};
}


// Product over temporal momenta is 2 cosh(n gamma)-2 cos(2 pi b0).
// The extensive part is accumulated using compensated summation.
Real logdet(int n,int t,int s) {
    std::vector<Real> a(2*n),d(2*n);
    for (int j=0;j<2*n;j++) {
        a[j]=sq(2*sinl(pi*j/(2*n)));
        d[j]=sq(2*sinl(pi*(j+1.L/3)/(2*n)));
    }
    Real c=s==0?-1.L:(t==0?1.L:-.5L),value=0,err=0;
    for (int i=0;i<2*n;i++)
    for (int j=0;j<2*n;j++)
    for (int k=0;k<2*n;k++) {
        Real lap=(s>=1?d:a)[i]+(s>=2?d:a)[j]+(s>=3?d:a)[k];
        Real y=2*n*asinhl(sqrtl(lap)/2);
        Real q=expl(-y);
        Real term=y+log1pl(q*(q-2*c))-err;
        Real tmp=value+term;
        err=(tmp-value)-term;
        value=tmp;
    }
    return value;
}
Real dot(const Six& n,const Scores& a) {
    Real z=0;
    for (int i=0;i<6;i++) z+=n[i]*a[i];
    return z;
}
int main() {
    const auto forms=count_forms();
    Scores A{},B{};
    std::cout << std::setprecision(13) << "time\tspace\tA\tB\n";
    for (int i=0;i<6;++i) {
        const auto [a,b]=shape(i/3,1+i%3,10,.1L);
        A[i]=a;
        B[i]=b;
        std::cout << i/3 << '\t' << 1+i%3 << '\t' << a << '\t' << b << '\n';
    }
    std::cout << "counts in shift bins\tmultiplicity\tconstant\tcorrection\n";
    Real limit=0,coefficient=0;
    for (const auto& [counts,number]:forms) {
        Real weight=number*expl(dot(counts,A))/144;
        Real slope=weight*dot(counts,B);
        for (auto k:counts) std::cout << k;
        std::cout << '\t' << number << '\t' << weight << '\t' << slope << '\n';
        limit+=weight;
        coefficient+=slope;
    }
    std::cout << "limit\t" << limit << "\t1/n^2 coefficient\t" << coefficient << '\n';
    std::cout << "n\tratio\tn^2 deviation\tn^4 residual\n";
    for (int n:{2,4,6,8,12,16,24,32,48,64}) {
        Real H=logdet(n,1,0), ratio=0;
        Scores logs{};
        for (int i=0;i<6;i++) logs[i]=H-logdet(n,i/3,1+i%3);
        for (const auto& [counts,number]:forms)
            ratio+=number*expl(dot(counts,logs))/144;
        Real diff=n*n*(ratio-limit);
        std::cout << n << '\t' << ratio << '\t' << diff << '\t'
                  << n*n*(diff-coefficient) << '\n' << std::flush;
    }
}
