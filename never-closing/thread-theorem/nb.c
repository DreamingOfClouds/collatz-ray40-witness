// nb/nb.c (agent NB, from nc/thr.c): exact fx4 forest step along single threads, multi-limb (NL x 64 bit) values, no depth cap below ~300.
// Same step/identification as r3x/fx4.c: form x + 3^k t, bit b: y = x + b*3^k; odd -> 3y+1, k++; y/=2; forms equal in (x,k) identified,
// components unioned; node closed when comp(root0) ~ comp(root1).
// usage: thr dfs LIMIT NODECAP < labels  (stdin after labels: one start prefix per line as bit string, bit0 first)
//          -> explores all open descendants of the prefix node to depth LIMIT; prints "OPEN <bits>" at LIMIT, "LEV d nopen" profile
//        thr nat MAXSTEPS < labels (stdin after labels: one prefix bit string per line; the natural z with these bits then zeros forever)
//          -> "z_bits CLOSE d" or "NEVER d" (all form values in {1,2}, no merge possible) or "MAX d"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <assert.h>
#include <math.h>
#ifndef NL
#define NL 8
#endif
#ifndef PK
#define PK 322
#endif
typedef uint64_t L; typedef unsigned __int128 U;
typedef struct {L w[NL];} N;
typedef struct {N x; int k,c;} V;
static N p3[PK+8]; static int NV,NC,R1; static V *base; static int *par;
typedef struct {unsigned st; int idx; L fp;} SL; static SL *slot; static unsigned gen; static L mask;
static int root(int x){while(x!=par[x]){par[x]=par[par[x]];x=par[x];}return x;}
static inline void addn(N*a,const N*b){U c=0;for(int i=0;i<NL;i++){c+=(U)a->w[i]+b->w[i];a->w[i]=(L)c;c>>=64;}assert(!c);}
static inline void tri1(N*a){U c=1;for(int i=0;i<NL;i++){c+=(U)a->w[i]*3;a->w[i]=(L)c;c>>=64;}assert(!c);}
static inline void halfn(N*a){for(int i=0;i<NL-1;i++)a->w[i]=(a->w[i]>>1)|(a->w[i+1]<<63);a->w[NL-1]>>=1;}
static int maxk; static int FILL=0; static unsigned long long rng=12345;
// step: from old (n forms) with bit; writes nx; returns closed?; updates *lo,*hi (component ids), *nn
static int step(V*old,int n,int bit,int*lo,int*hi,V*nx,int*nn_){
  int nn=0; gen++; for(int i=0;i<NC;i++)par[i]=i;
  for(int j=0;j<n;j++){V a=old[j]; if(bit){assert(a.k<PK-1);addn(&a.x,&p3[a.k]);} if(a.x.w[0]&1){tri1(&a.x);a.k++; if(a.k>maxk)maxk=a.k;} halfn(&a.x);
    L h=(L)a.k*0x8cb92ba72f3d8dd7ULL; for(int i=0;i<NL;i++)h=(h^a.x.w[i])*0x9e3779b97f4a7c15ULL; h^=h>>29;
    for(L i=(h^(h>>31))&mask;;i=(i+1)&mask){SL*sl=&slot[i];
      if(sl->st!=gen){sl->st=gen;sl->idx=nn;sl->fp=h;nx[nn]=a;nn++;break;}
      if(sl->fp!=h)continue; V*b=&nx[sl->idx];
      if(b->k==a.k&&!memcmp(&b->x,&a.x,sizeof(N))){if(a.c!=b->c){int v=root(a.c),w=root(b->c);if(v!=w)par[v]=w;}break;}}}
  int l=root(*lo),r=root(*hi); *nn_=nn; *lo=l;*hi=r;
  if(l==r) return 1;
  for(int j=0;j<nn;j++)nx[j].c=root(nx[j].c);
  return 0;}
static int isone(const N*x){for(int i=1;i<NL;i++)if(x->w[i])return 0; return x->w[0]==1||x->w[0]==2;}

typedef struct {V*f;int n,lo,hi,d;char bits[420];} ST;
static V *A,*B,*C,*D0;
static N armA[440]; static int armK[440]; static double armMin[440]; static int R1i=-1;
static void armstep(int d,int bit){N x=armA[d]; int k=armK[d]; if(bit){assert(k<PK-1);addn(&x,&p3[k]);} if(x.w[0]&1){tri1(&x);k++;} halfn(&x); armA[d+1]=x; armK[d+1]=k; {double w=(k-armK[0])*1.584962500721156-(d+1); armMin[d+1]=armMin[d]<w?armMin[d]:w;}}

static double Wof(int d){return (armK[d]-armK[0])*1.584962500721156-d;}
static int wbin(double w){int b=(int)floor(w)+256; if(b<0)b=0; if(b>319)b=319; return b;}
static int desc(int L){N x=armA[L]; int k=armK[L]; double thr=armMin[L]-1; for(int j=0;j<3000;j++){ double w=(k-armK[0])*1.584962500721156-(L+j); if(w<thr)return j; if(x.w[NL-1]>>60)return -2; if(x.w[0]&1){tri1(&x);k++;} halfn(&x);} return -1;}
static char shp[400000]; static int shn; static long snodes; static int smaxd; static int SM; static long SCAP;
static void sdfs(V*S,int n,int lo,int hi,int dep){ // S open node at relative depth dep
  snodes++; if(dep>smaxd)smaxd=dep;
  if(dep>=SM||snodes>SCAP||shn>399990){shp[shn++]='X';return;}
  V*X=malloc(sizeof(V)*(n>0?n:1)),*Y=malloc(sizeof(V)*(n>0?n:1)); int l0=lo,h0=hi,l1=lo,h1=hi,n0,n1;
  int c0=step(S,n,0,&l0,&h0,X,&n0); int c1=step(S,n,1,&l1,&h1,Y,&n1);
  shp[shn++]='0'+(c0?0:1)+(c1?0:2);
  if(!c0)sdfs(X,n0,l0,h0,dep+1); if(!c1)sdfs(Y,n1,l1,h1,dep+1); free(X);free(Y);}
static long whist[440][320][2]; static long ewcnt[320],ewsum[320],ewmax[320],ew8[320];
static unsigned long long rs;
static int rbit(void){rs=rs*6364136223846793005ULL+1442695040888963407ULL;return (int)(rs>>63);}
// continue from state (S,n,lo,hi) at depth d with tail mode (0 zeros,1 ones,2 random) up to ZMAX steps; returns closing depth, or -(depth) if NEVER (zero tail, all forms in {1,2}), or 0 if ZMAX hit. Does not modify S.
static int cont(V*S,int n,int lo,int hi,int d,int mode,int ZMAX){
  memcpy(D0,S,sizeof(V)*n); V*X=D0,*Y=C; int nn; int nonneg=1;
  for(int j=0;j<ZMAX;j++){int bit=mode==2?rbit():mode; if(step(X,n,bit,&lo,&hi,Y,&nn))return d+j+1; V*t=X;X=Y;Y=t;n=nn;
    if(mode==0){int all=1;for(int i=0;i<n&&all;i++)if(!isone(&X[i].x))all=0; if(all)return -(d+j+1);} }
  return 0;}
int main(int argc,char**argv){
  // nb zdfs LIMIT CAP ZMAX CTRL  |  nb spine ZMAX CTRL
  int MODE=!strcmp(argv[1],"zdfs")?0:(!strcmp(argv[1],"trace")?2:(!strcmp(argv[1],"sib")?3:1)); int TMODE=0; int LIMIT=0,ZMAX,CTRL; long CAP=0;
  if(MODE==0){LIMIT=atoi(argv[2]);CAP=atol(argv[3]);ZMAX=atoi(argv[4]);CTRL=atoi(argv[5]);} else {ZMAX=atoi(argv[2]);CTRL=atoi(argv[3]); TMODE=CTRL; SM=ZMAX; SCAP=CTRL;}
  p3[0].w[0]=1; for(int i=1;i<PK;i++){p3[i]=p3[i-1]; N t=p3[i]; addn(&p3[i],&t); addn(&p3[i],&t);}
  assert(scanf("%d %d",&NV,&NC)==2); par=malloc(sizeof(int)*NC); L m=16;while(m<3*(L)NV)m*=2;mask=m-1; slot=calloc(m,sizeof(SL));
  base=malloc(sizeof(V)*NV);
  for(int i=0;i<NV;i++){char s[200];int k,c;assert(scanf("%s %d %d",s,&k,&c)==3); N a; memset(&a,0,sizeof a);
    for(char*p=s;*p;p++){N t=a; for(int r=0;r<9;r++)addn(&a,&t); N dd; memset(&dd,0,sizeof dd); dd.w[0]=*p-'0'; addn(&a,&dd);}
    base[i].x=a;base[i].k=k;base[i].c=c; if(c==1&&R1i<0)R1i=i;}
  A=malloc(sizeof(V)*NV);B=malloc(sizeof(V)*NV);C=malloc(sizeof(V)*NV);D0=malloc(sizeof(V)*NV);
  char pre[420];
  while(scanf("%419s",pre)==1){
    int plen=strlen(pre); memcpy(A,base,sizeof(V)*NV); int n=NV,lo=0,hi=1,nn; maxk=0; rs=0x9e3779b97f4a7c15ULL^plen;
    if(MODE==3){ // sib: walk thread pre; at each depth d fork sibling (flipped bit d) and DFS its subtree to relative depth SM
      for(int d=0;d<plen;d++){int b=pre[d]-48; int l1=lo,h1=hi,n1;
        int cs=step(A,n,1-b,&l1,&h1,C,&n1);
        shn=0;snodes=0;smaxd=0; if(!cs){V*S=malloc(sizeof(V)*n1);memcpy(S,C,sizeof(V)*n1); sdfs(S,n1,l1,h1,1); free(S);} shp[shn]=0;
        unsigned long long hsh=1469598103934665603ULL; for(int i=0;i<shn;i++)hsh=(hsh^shp[i])*1099511628211ULL;
        printf("SIB %d b %d n %d closeimm %d nodes %ld maxrel %d hash %016llx %s\n",d,b,n,cs,snodes,smaxd+1,hsh,shn<300?shp:"long");
        if(step(A,n,b,&lo,&hi,B,&nn)){printf("THREAD_CLOSES %d\n",d+1);break;} V*t=A;A=B;B=t;n=nn; fflush(stdout);}
      continue;}
    if(MODE==2){ // trace: prefix then tail TMODE (0 zeros,1 ones,2 random); per step print d n |C_lo| |C_hi| #classes
      int d; for(d=0;d<plen+ZMAX;d++){int bit=d<plen?pre[d]-48:(TMODE==2?rbit():TMODE);
        if(step(A,n,bit,&lo,&hi,B,&nn)){printf("TR %d CLOSE\n",d+1);break;} V*t=A;A=B;B=t;n=nn;
        if(d+1>=plen-40){int a0=0,a1=0; for(int j=0;j<n;j++){if(A[j].c==lo)a0++; else if(A[j].c==hi)a1++;} printf("TR %d n %d c0 %d c1 %d\n",d+1,n,a0,a1);} }
      fflush(stdout); continue;}
    if(MODE==1){ // spine: at each depth d (after d bits) whose last bit is 1, fork continuations
      int lastone=0;
      for(int d=0;d<=plen;d++){
        if(d>0&&pre[d-1]=='1'){lastone=d;
          int z=cont(A,n,lo,hi,d,0,ZMAX); printf("SP %d n %d Z %d",d,n,z);
          if(CTRL){int o=cont(A,n,lo,hi,d,1,ZMAX); int r1=cont(A,n,lo,hi,d,2,ZMAX); int r2=cont(A,n,lo,hi,d,2,ZMAX); printf(" O %d R %d %d",o,r1,r2);}
          printf("\n"); fflush(stdout);}
        if(d==plen)break;
        if(step(A,n,pre[d]-'0',&lo,&hi,B,&nn)){printf("SPCLOSE %d lastone %d\n",d+1,lastone);break;} V*t=A;A=B;B=t;n=nn;}
      printf("SPEND\n");fflush(stdout); continue;}
    int lastone=0; for(int i=0;i<plen;i++)if(pre[i]=='1')lastone=i+1;
    armA[0]=base[R1i].x; armK[0]=base[R1i].k; armMin[0]=0; for(int i=0;i<plen;i++)armstep(i,pre[i]-48);
    memset(whist,0,sizeof whist);memset(ewcnt,0,sizeof ewcnt);memset(ewsum,0,sizeof ewsum);memset(ewmax,0,sizeof ewmax);memset(ew8,0,sizeof ew8);
    int d,ok=1; for(d=0;d<plen;d++){if(step(A,n,pre[d]-'0',&lo,&hi,B,&nn)){printf("PREFIX_CLOSES %s at %d\n",pre,d+1);ok=0;break;} V*t=A;A=B;B=t;n=nn;}
    if(!ok){fflush(stdout);continue;}
    static long levopen[420],nat[420],nat0[420],emax[420],ehist[420][64],c0o[420],c1o[420],tz[420][64]; 
    memset(levopen,0,sizeof levopen);memset(nat,0,sizeof nat);memset(nat0,0,sizeof nat0);memset(emax,0,sizeof emax);memset(ehist,0,sizeof ehist);memset(c0o,0,sizeof c0o);memset(c1o,0,sizeof c1o);memset(tz,0,sizeof tz);
    long ezmax=0; static long oh[420][3],rh[420][3]; memset(oh,0,sizeof oh); memset(rh,0,sizeof rh); static long ohist[400],rhist[400]; memset(ohist,0,sizeof ohist); memset(rhist,0,sizeof rhist); long onever=0; // count ZMAX hits
    ST *stk=malloc(sizeof(ST)*300); int sp=0; long nodes=0; char bits[420]; memcpy(bits,pre,plen); int cd=plen; int capped=0; int rst=lastone; double rstW=Wof(lastone<=plen?lastone:plen);
    stk[sp].f=malloc(sizeof(V)*n); memcpy(stk[sp].f,A,sizeof(V)*n); stk[sp].n=n;stk[sp].lo=lo;stk[sp].hi=hi;stk[sp].d=cd;memcpy(stk[sp].bits,bits,cd); sp++;
    int first=1;
    while(sp>0){
      sp--; ST s=stk[sp]; memcpy(A,s.f,sizeof(V)*s.n); free(s.f); n=s.n;lo=s.lo;hi=s.hi;cd=s.d;memcpy(bits,s.bits,cd);
      if(first){first=0;} else {rst=cd; armstep(cd-1,1); rstW=Wof(cd);} // popped 1-child: run starts here
      while(1){
        levopen[cd]++; nodes++;
        if(CTRL&&cd==rst&&cd<LIMIT){int o=cont(A,n,lo,hi,cd,1,ZMAX); int r=cont(A,n,lo,hi,cd,2,ZMAX); if(o>0)ohist[o-cd]++; else onever++; if(r>0)rhist[r-cd]++;} {int t0=cd-rst; if(t0>63)t0=63; tz[cd][t0]++;}
        if(cd>=LIMIT||nodes>CAP){ if(nodes>CAP)capped=1;
          // node open at LIMIT inside a 0-run starting at rst: continue zeros
          int z=cont(A,n,lo,hi,cd,0,ZMAX); int E; if(z>0)E=z-rst; else {E=cd+ZMAX-rst; ezmax++;}
          if(z<=0){bits[cd]=0;printf("ZOPEN %s rst %d z %d\n",bits,rst,z);}
          nat[rst]++; if(E>emax[rst])emax[rst]=E; ehist[rst][E>63?63:E]++; {int wb=wbin(rstW); ewcnt[wb]++; ewsum[wb]+=E; if(E>ewmax[wb])ewmax[wb]=E; if(E>=8)ew8[wb]++;} if(getenv("NE"))printf("NE %d %d %d %.2f %.2f\n",rst,E,desc(rst),Wof(rst),armMin[rst]);
          if(E>=24){bits[cd]=0; printf("BIGE L %d E %d nat %.*s\n",rst,E,rst,bits);}
          break;}
        int lo0=lo,hi0=hi,lo1=lo,hi1=hi,n0,n1;
        int c0=step(A,n,0,&lo0,&hi0,B,&n0);
        int c1=step(A,n,1,&lo1,&hi1,C,&n1);
        if(!c0)c0o[cd]++; if(!c1)c1o[cd]++;
        armstep(cd,0); whist[cd+1][wbin(Wof(cd+1))][!c0]++; armstep(cd,1); whist[cd+1][wbin(Wof(cd+1))][!c1]++;
        if(c1)nat0[cd+1]++; // natural of bitlen cd+1 closes exactly at its bitlen (E=0)
        if(c0){ int E=cd+1-rst; nat[rst]++; if(E>emax[rst])emax[rst]=E; ehist[rst][E>63?63:E]++; {int wb=wbin(rstW); ewcnt[wb]++; ewsum[wb]+=E; if(E>ewmax[wb])ewmax[wb]=E; if(E>=8)ew8[wb]++;} if(getenv("NE"))printf("NE %d %d %d %.2f %.2f\n",rst,E,desc(rst),Wof(rst),armMin[rst]);
          if(E>=24){bits[cd]=0; printf("BIGE L %d E %d nat %.*s\n",rst,E,rst,bits);} }
        if(c0&&c1)break;
        if(!c0&&!c1){ assert(sp<300); stk[sp].f=malloc(sizeof(V)*n1); memcpy(stk[sp].f,C,sizeof(V)*n1); stk[sp].n=n1;stk[sp].lo=lo1;stk[sp].hi=hi1;stk[sp].d=cd+1;
          memcpy(stk[sp].bits,bits,cd); stk[sp].bits[cd]='1'; sp++; }
        if(!c0){bits[cd]='0'; armstep(cd,0); V*t=A;A=B;B=t;n=n0;lo=lo0;hi=hi0;} else {bits[cd]='1'; armstep(cd,1); V*t=A;A=C;C=t;n=n1;lo=lo1;hi=hi1; rst=cd+1; rstW=Wof(cd+1);}
        cd++;
      }
      if(capped)break;
    }
    while(sp>0){sp--;free(stk[sp].f);}
    free(stk);
    printf("PREFIX %s nodes %ld%s zmaxhits %ld\n",pre,nodes,capped?" CAPPED":"",ezmax);
    for(int i=0;i<=LIMIT;i++)if(levopen[i]||nat[i]||nat0[i]){printf("L %d open %ld c0open %ld c1open %ld natopen %ld nat_E0 %ld Emax %ld Ehist",i,levopen[i],c0o[i],c1o[i],nat[i],nat0[i],emax[i]);
      for(int e=0;e<64;e++)if(ehist[i][e])printf(" %d:%ld",e,ehist[i][e]); printf(" | tz"); for(int e=0;e<64;e++)if(tz[i][e])printf(" %d:%ld",e,tz[i][e]); printf("\n");}
    for(int d=0;d<440;d++){int any=0; for(int b=0;b<320;b++)if(whist[d][b][0]||whist[d][b][1])any=1; if(!any)continue; printf("WH %d",d); for(int b=0;b<320;b++)if(whist[d][b][0]||whist[d][b][1])printf(" %d:%ld/%ld",b-256,whist[d][b][1],whist[d][b][0]); printf("\n");}
    printf("EW"); for(int b=0;b<320;b++)if(ewcnt[b])printf(" %d:%ld,%.2f,%ld,%ld",b-256,ewcnt[b],(double)ewsum[b]/ewcnt[b],ewmax[b],ew8[b]); printf("\n");
    if(CTRL){printf("ONES_EXCESS cap%d:%ld",ZMAX,onever); for(int e=0;e<400;e++)if(ohist[e])printf(" %d:%ld",e,ohist[e]); printf("\nRAND_EXCESS"); for(int e=0;e<400;e++)if(rhist[e])printf(" %d:%ld",e,rhist[e]); printf("\n");}
    fflush(stdout);
  }
  return 0;}
