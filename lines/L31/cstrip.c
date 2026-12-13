// L31: least integer v >= 0 with Lap v <= 1 on a box with given Dirichlet data on its frame (exact: topple + peel).
// stdin: Wd Hd, then (Hd+2) x (Wd+2) int64 values: frame = boundary data, interior = initial guess (>= 0).
// stdout: the solution interior, Hd x Wd int64 (binary).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef int64_t I;
int main(void){
  int Wd,Hd; if(fread(&Wd,4,1,stdin)!=1||fread(&Hd,4,1,stdin)!=1) return 1;
  int W2=Wd+2,H2=Hd+2; I *v=malloc(sizeof(I)*W2*H2); if(fread(v,sizeof(I),(size_t)W2*H2,stdin)!=(size_t)W2*H2) return 2;
  I *s=malloc(sizeof(I)*W2*H2); int *st=malloc(sizeof(int)*W2*H2*2); unsigned char *b=malloc(W2*H2);
  #define ID(x,y) ((y)*W2+(x))
  for(;;){
    for(int y=1;y<=Hd;y++)for(int x=1;x<=Wd;x++){int i=ID(x,y); s[i]=2+v[i-1]+v[i+1]+v[i-W2]+v[i+W2]-4*v[i];}
    long sp=0; for(int y=1;y<=Hd;y++)for(int x=1;x<=Wd;x++){int i=ID(x,y); if(s[i]>=4) st[sp++]=i;}
    while(sp){int i=st[--sp]; if(s[i]<4) continue; I q=s[i]>>2; s[i]-=4*q; v[i]+=q;
      int nb[4]={i-1,i+1,i-W2,i+W2};
      for(int k=0;k<4;k++){int j=nb[k]; int x=j%W2,y=j/W2; if(x<1||x>Wd||y<1||y>Hd) continue; I o=s[j]; s[j]+=q; if(o<4&&s[j]>=4) st[sp++]=j;}}
    // peel: burning on {v>=1}; cells with v<=0 burnt; frame burnt
    int deg; long np=0; sp=0;
    for(int i=0;i<W2*H2;i++) b[i]=1;
    for(int y=1;y<=Hd;y++)for(int x=1;x<=Wd;x++){int i=ID(x,y); b[i]=(v[i]<=0);}
    for(int y=1;y<=Hd;y++)for(int x=1;x<=Wd;x++){int i=ID(x,y); if(b[i]) continue; deg=!b[i-1]+!b[i+1]+!b[i-W2]+!b[i+W2]; if(s[i]>=deg){b[i]=2; st[sp++]=i;}}
    while(sp){int i=st[--sp]; int nb[4]={i-1,i+1,i-W2,i+W2}; for(int k=0;k<4;k++){int j=nb[k]; if(b[j]) continue; deg=!b[j-1]+!b[j+1]+!b[j-W2]+!b[j+W2]; if(s[j]>=deg){b[j]=2; st[sp++]=j;}}}
    for(int y=1;y<=Hd;y++)for(int x=1;x<=Wd;x++){int i=ID(x,y); if(!b[i]){v[i]--; np++;}}
    if(!np) break;
  }
  for(int y=1;y<=Hd;y++) fwrite(&v[ID(1,y)],sizeof(I),Wd,stdout);
  return 0;
}
