#include <cmath>
#include <cstdio>
int main(){
 const long double pi=acosl(-1), root=sqrtl(pi);
 long double M[4]={},B[4]={};
 for(int h=0;h<=3;h++){
  long double m=-2.L/3,b=-3*pi/10;
  if(!h)m+=logl(4*pi)-0.5772156649015328606065L;
  for(int i=-7;i<=7;i++)for(int j=-7;j<=7;j++)for(int k=-7;k<=7;k++){
    long double x=i+(h>=1?1.L/3:0),y=j+(h>=2?1.L/3:0),z=k+(h==3?1.L/3:0);
    long double s=x*x+y*y+z*z,p=x*x*x*x+y*y*y*y+z*z*z*z;
    if(s>0){m-=std::expint(-pi*s); b+=pi*pi/3*p/s*expl(-pi*s);}
    int q=i*i+j*j+k*k;if(!q)continue;
    int a=i*i*i*i+j*j*j*j+k*k*k*k;
    long double cs=((h>=1?i:0)+(h>=2?j:0)+(h==3?k:0))%3?-.5L:1.L;
    long double t=pi*q,g=expl(-t)*sqrtl(t);
    long double g3=root/2*erfcl(sqrtl(t))+g;
    long double g5=1.5L*g3+t*g,g7=2.5L*g5+t*t*g,g9=3.5L*g7+t*t*t*g;
    m+=cs*g3/powl(t,1.5L);
    b+=cs*(72*g5-96*g7+32.L*a/(q*q)*g9)/(96*pi*root*powl(q,2.5L));
  }
  printf("j=%d M=%.16Lf nu=%.16Lf\n",h,m,b); M[h]=m; B[h]=b;
 }
 int d[3][5]={{3,1,1,2,2},{6,1,2,3,3},{4,2,2,2,3}};
 long double A=0,P=0,F=0,Q=0;
 for(auto&row:d){
   long double m=0,b=0,w=row[0]/72.L;
   for(int a=1;a<5;a++){
     int j=row[a];m+=M[j];b+=B[j];
     P+=2*w*expl(2*M[j]);Q+=4*w*expl(2*M[j])*B[j];
   }
   A+=w*expl(2*m); F+=2*w*expl(2*m)*b;
 }
 printf("A=%.16Lf F=%.16Lf P=%.16Lf Q=%.16Lf P/A=%.16Lf\n",A,F,P,Q,P/A);
}
