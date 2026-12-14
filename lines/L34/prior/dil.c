// Dilation-scan kernel (exploratory). Single thread. See taskD_scan.py for the definition of the statistic.
#include <stdlib.h>
#include <math.h>
#include <string.h>
static unsigned long long st;
static inline unsigned long long rnd(void){ st ^= st<<13; st ^= st>>7; st ^= st<<17; return st; }
static inline int mism(const signed char*a,const signed char*b,int len){ int c=0; for(int i=0;i<len;i++) c += (a[i]!=b[i]); return c; }
static int best_mism(const signed char*u,int r1,int r2,int Bh,int D,int *perfect){
    int len=2*Bh+1, best=len+1;
    for(int d=-D; d<=D; d++){ int c=mism(u+r1-Bh, u+r2+d-Bh, len); if(c<best) best=c; }
    *perfect = (best==0);
    return best;
}
// u[0..N] (index = W), code[0..N] context code at radius m (-1 = invalid). out[10].
// returns number of valid base positions R.
int dil_eval(const signed char*u,int N,const long long*code,double s,int m,int D,int imgLo,int imgHi,int baseLo,
             int Kmax,long budget,unsigned long long seed,int minBh,double*out){
    for(int i=0;i<10;i++) out[i]=NAN;
    int Bh=(int)floor(s*(m-0.5))-D;
    out[8]=Bh;
    if(Bh<minBh) return 0;
    static int pos[4096], rr[4096], ord[4096];
    int R=0;
    for(int n=(baseLo>m+1?baseLo:m+1); n+m<=N; n++){
        long r=(long)floor(s*(n+0.5)+0.5);
        if(r-Bh-D<imgLo) continue;
        if(r+Bh+D>imgHi) break;
        if(code[n]<0) continue;
        pos[R]=n; rr[R]=(int)r; R++;
    }
    out[9]=R;
    if(R<2) return R;
    int len=2*Bh+1, sep=len+D;
    long K=budget/((long)len*(2*D+1)); if(K>Kmax) K=Kmax; if(K<50) K=50;
    // enumerate if few pairs
    long tot=(long)R*(R-1)/2;
    double ss=0,ss2=0,ds=0,ds2=0; long ns=0,nd=0,ps=0,pd=0;
    st=seed*0x9E3779B97F4A7C15ULL+0x1234567ULL; rnd(); rnd();
    if(tot<=2*K){
        for(int i=0;i<R;i++) for(int j=i+1;j<R;j++){
            if(rr[j]-rr[i]<sep) continue;
            int pf; double v=(double)best_mism(u,rr[i],rr[j],Bh,D,&pf)/len;
            if(code[pos[i]]==code[pos[j]]){ ss+=v; ss2+=v*v; ns++; ps+=pf; } else { ds+=v; ds2+=v*v; nd++; pd+=pf; }
        }
    } else {
        // sample: random position, then random partner; classify. Draw until K same and K diff (bounded attempts).
        long att=0, maxatt=40*K;
        while((ns<K || nd<K) && att<maxatt){
            att++;
            int i=(int)(rnd()%R), j=(int)(rnd()%R);
            if(abs(rr[j]-rr[i])<sep) continue;
            int same=(code[pos[i]]==code[pos[j]]);
            if(same && ns>=K) continue;
            if(!same && nd>=K) continue;
            int pf; double v=(double)best_mism(u,rr[i],rr[j],Bh,D,&pf)/len;
            if(same){ ss+=v; ss2+=v*v; ns++; ps+=pf; } else { ds+=v; ds2+=v*v; nd++; pd+=pf; }
        }
    }
    out[0]=ns; out[1]=nd;
    if(ns>0){ out[2]=ss/ns; out[4]=ns>1? sqrt(fmax(0,(ss2-ss*ss/ns)/(ns-1))):NAN; out[6]=(double)ps/ns; }
    if(nd>0){ out[3]=ds/nd; out[5]=nd>1? sqrt(fmax(0,(ds2-ds*ds/nd)/(nd-1))):NAN; out[7]=(double)pd/nd; }
    return R;
}
