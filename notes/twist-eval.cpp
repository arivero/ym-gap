#include <gmpxx.h>
#include <array>
#include <vector>
#include <iostream>
#include <string>
#include <stdexcept>
using namespace std;
using Z=mpz_class;
const Z S=Z("1"+string(124,'0'));
Z quot(const Z&a,long b){return a/b;}
Z mul(const Z&a,const Z&b){return (a*b)/S;}
Z logunit(Z x){
 Z v=(x-S)*S/(x+S), t=v, result=0;
 for(int k=0;k<200;k++){result+=t/(2*k+1); t=mul(t,mul(v,v));}
 return 2*result;
}
Z l2=logunit(2*S);
Z lnx(Z x){
 int j=0;
 while(x<S){x*=2;--j;}
 while(x>2*S){x/=2;++j;}
 return logunit(x)+j*l2;
}
Z atan_inv(long u){
 Z t=S/u, res=0;
 for(int k=0;k<130;k++){res+=t/(2*k+1);t/=-(u*u);}
 return res;
}
Z pi=16*atan_inv(5)-4*atan_inv(239);
Z gamma_const(){
 vector<mpq_class>b={1};
 for(unsigned m=1;m<=64;m++){
  mpq_class a=0;
  Z k=1;
  for(unsigned j=0;j<m;j++){a+=k*b[j]; k=(k*(m+1-j))/(j+1);}
  b.push_back(-a/(m+1));
 }
 mpq_class y=-mpq_class(1,512);for(unsigned j=1;j<=256;j++) y+=mpq_class(1,j);
 Z p=1;
 for(unsigned j=2;j<=64;j+=2){p*=65536;y+=b[j]/(j*p);}
 y.canonicalize();
 return (S*y.get_num())/y.get_den()-8*l2;
}
Z em=gamma_const();
Z E1(const Z&z){
 Z t=S,s=-em-lnx(z);
 for(long k=1;k<=600;k++){t=-mul(t,z)/k; s-=t/k;}
 return s;
}
Z expseries(const Z&x){
 if(abs(x)>101*S)throw runtime_error("x large");
 Z t=S,s=S;
 for(long k=1;k<=600;k++){t=mul(t,x)/k; s+=t;}
 return s;
}
string show(Z x){
 string sign=x<0?"-":"";
 if(x<0)x=-x;
 string a=x.get_str();
 if(a.size()<125)a=string(125-a.size(),'0')+a;
 return sign+a.substr(0,a.size()-124)+"."+a.substr(a.size()-124,44);
}
const int M=1152;
vector<long> theta(int a,int h){
 vector<long> u(M+1);u[0]=1;
 for(int d=0;d<4;d++){
  int base=d?3:6, shift=d?(d<=h):a;
  vector<long> v(M+1);
  for(int j=-13;j<=13;j++){
   int m=base*j+shift;
   for(int r=m*m;r<=M;r++)v[r]+=u[r-m*m];
  }
  u.swap(v);
 }
 return u;
}
int main(){
 vector<Z> e(M+1);for(int i=1;i<=M;i++)e[i]=E1(pi*i/36);
 auto ref=theta(3,0);
 cout<<"pi="<<show(pi)<<" gamma="<<show(em)<<" E1="<<show(e[1])<<" "<<show(e[M])<<"\n";
 Z f[2][4];
 for(int a:{0,1})for(int h=1;h<=3;h++){
  auto t=theta(2*a,h);Z u=0;
  for(int i=1;i<=M;i++)u+=2*(t[i]-ref[i])*e[i];
  for(int l=1;l<=32;l++){
   long d=0;
   for(int i=-5;i<=5;i++)for(int j=-2;j<=2;j++)for(int k=-2;k<=2;k++)for(int o=-2;o<=2;o++){
    if(i*i+4*(j*j+k*k+o*o)!=l)continue;
    int z=a*i+j+(h>=2?k:0)+(h>=3?o:0);
    d+=(z%3==0?2:-1)-(i%2==0?2:-2);
   }
   Z z=pi*l;
   u+=8*d*mul(S+z,expseries(-z))*S/(mul(z,z));
  }
  f[a][h]=u;
  cout<<"a="<<a<<" h="<<h<<" log="<<show(u)<<" f="<<show(expseries(u))<<"\n";
 }
 int models[][5]={{3,1,1,2,2},{6,1,2,3,3},{4,2,2,2,3}};
 Z total=0,pure=0;
 for(auto& d: models){
  for(int k=0;k<=3;k++){
   Z value=0;int ct=0;bool assigned=false;
   for(int j=1;j<=4;j++){
    bool flag=d[j]==k;
    ct+=flag;
    value+=f[k==0||(flag&&!assigned)?0:1][d[j]];
    assigned|=flag;
   }
   if(k&&!ct)continue;
   Z ratio=expseries(value);int count=d[0]*(k?2*ct:1);
   total+=ratio*count;if(!k)pure+=ratio*count;
   cout<<"m#="<<d[0]<<" k="<<k<<" covers="<<count<<" R="<<show(ratio)<<" partial="<<show(ratio*count/72)<<"\n";
  }
 }
 cout<<"pure fraction "<<show(pure*S/total)<<" mixed contribution "<<show((total-pure)/72)<<"\n"; cout<<"LIMIT "<<show(total/72)<<"\n";
}
