// r3x/fx4.c (agent OR): fx3.c with a cache-friendlier dedupe (one 16-byte slot {stamp, idx, 64-bit fingerprint} + prefetch);
// insertion order and equality test unchanged, so output is identical to fx3/fx.
// r3x/fx3.c (agent OR): copy of factory/fx.c; wit mode takes optional PRE RESF (cylinder t = RESF mod 2^PRE) and logs open (missing) residues to stderr.
// factory/fx.c (agent X): generic 2-adic forest for any buyer family, built on forestdfa/replay.c + wit2.c (variant C).
// Labels file (stdin): "NV NC" then NV lines "a k c" (form a+3^k*t, component c), components sorted+contiguous,
// label 0 = T(B) in comp 0, comp 1 = component of T(9B-1).  Family-independent: B enters only through the labels.
// usage: fx open LIMIT CAPSEC            -> iterative deepening, prints per completed limit; stops at cap or closure
//        (optional args 4..6: first limit of the deepening, cylinder prefix bits PRE and residue RESF: only t = RESF mod 2^PRE)
//        fx wit  LIMIT leaves_out wit_out -> full DFS; leaves "res 2^d" (DFS, bit 0 first); witness "L res d" / "C u v t a b"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <assert.h>
#include <time.h>
typedef unsigned __int128 U; typedef uint64_t L;
typedef struct {U l,h;} Z;
static inline Z add(Z a,Z b){Z r;r.l=a.l+b.l;r.h=a.h+b.h+(r.l<a.l);assert(r.h>=a.h);return r;}
static inline Z half(Z a){Z r;r.l=(a.l>>1)|(a.h<<127);r.h=a.h>>1;return r;}
typedef struct {Z x;int k,c;} V;
static V *lev[64]; static int nlev[64]; static int *cls[64]; static int *newidx;
static int *par; static int NC, NV, LIMIT, WIT, ABORT;
typedef struct {unsigned st; int idx; L fp;} SL; static SL *slot; static Z *ty; static int *tk; static L *th; static unsigned gen; static L mask;
static Z p3[200]; static double CAP; static clock_t T0; static int PRE=0; static L RESF=0;
static int root(int x){while(x!=par[x]){par[x]=par[par[x]];x=par[x];}return x;}
static L leaves,missing,nodes,hist[64]; static FILE *lf,*wf;
static int *cnt,*q,*cexp,*mem_s,*mem,*COMP,*ccl_s,*ccl,*cpar,*cpcls,*cdist;
static int firstt(int u,int v,int d){int lo=0,hi=d;while(lo<hi){int mid=(lo+hi)/2;if(cls[mid][u]==cls[mid][v])hi=mid;else lo=mid+1;}return lo;}
static void leafwork(int d,L res){ // == wit2.c variant C (component BFS, min-t pair per hop), all leaves dumped
 int n=nlev[d]; int *c=cls[d];
 fprintf(wf,"L %llu %d\n",(unsigned long long)res,d);
 memset(cnt,0,sizeof(int)*(n+1)); for(int i=0;i<NV;i++)cnt[c[i]]++;
 mem_s[0]=0; for(int i=0;i<n;i++)mem_s[i+1]=mem_s[i]+cnt[i]; for(int i=0;i<n;i++)cnt[i]=mem_s[i];
 for(int i=0;i<NV;i++)mem[cnt[c[i]]++]=i;
 for(int i=0;i<NC;i++)cdist[i]=-1; for(int i=0;i<n;i++)cexp[i]=0;
 int qh=0,qt=0; cdist[0]=0; q[qt++]=0;
 while(qh<qt&&cdist[1]<0){int a=q[qh++];
  for(int j=ccl_s[a];j<ccl_s[a+1];j++){int i=ccl[j]; int x=c[i]; if(cexp[x])continue; cexp[x]=1;
   for(int k=mem_s[x];k<mem_s[x+1];k++){int b=COMP[mem[k]]; if(cdist[b]<0){cdist[b]=cdist[a]+1;cpar[b]=a;cpcls[b]=x;q[qt++]=b;}}}}
 assert(cdist[1]>=0);
 int m=cdist[1]; int b=1;
 for(int h=0;h<m;h++){int a=cpar[b],x=cpcls[b]; int bu=-1,bv=-1,bt=99,tries=0;
  for(int k=mem_s[x];k<mem_s[x+1]&&tries<256;k++){int u=mem[k]; if(COMP[u]!=a)continue;
   for(int k2=mem_s[x];k2<mem_s[x+1]&&tries<256;k2++){int v=mem[k2]; if(COMP[v]!=b)continue; tries++;
    int t=firstt(u,v,d); if(t<bt){bt=t;bu=u;bv=v;}}}
  assert(bu>=0); fprintf(wf,"C %d %d %d %d %d\n",bu,bv,bt,a,b); b=a;}
}
static void visit(int d,L res,int lo,int hi){
 if(ABORT)return;
 nodes++;
 if((nodes&255)==0 && CAP>0 && (double)(clock()-T0)/CLOCKS_PER_SEC>CAP){ABORT=1;return;}
 if(lo==hi){hist[d]++; if(WIT){fprintf(lf,"%llu %llu\n",(unsigned long long)res,1ULL<<d);leafwork(d,res);} leaves++;return;}
 if(d==LIMIT){missing++; if(WIT)fprintf(stderr,"OPEN %llu %d\n",(unsigned long long)res,d); return;}
 for(int bit=0;bit<2;bit++){
  if(d<PRE && bit!=(int)((RESF>>d)&1))continue;
  V*old=lev[d],*nx=lev[d+1];int nn=0;gen++;
  for(int i=0;i<NC;i++)par[i]=i;
  int n0=nlev[d];
  for(int j=0;j<n0;j++){V a=old[j];int k=a.k;Z y=a.x;if(bit)y=add(y,p3[k]);
   if(y.l&1){Z t=add(add(y,y),y);Z one={1,0};y=add(t,one);k++;}
   y=half(y);
   L h=((L)y.l*0x9e3779b97f4a7c15ULL)^((L)k*0x8cb92ba72f3d8dd7ULL)^((L)(y.l>>64)*0x94d049bb133111ebULL)^((L)y.h*0xbf58476d1ce4e5b9ULL);
   ty[j]=y; tk[j]=k; th[j]=h;}
  for(int j=0;j<n0;j++){
   if(j+24<n0){L hh=th[j+24]; __builtin_prefetch(&slot[(hh^(hh>>31))&mask],1);}
   Z y=ty[j]; int k=tk[j]; L h=th[j]; int ac=old[j].c;
   for(L i=(h^(h>>31))&mask;;i=(i+1)&mask){
    SL*sl=&slot[i];
    if(sl->st!=gen){sl->st=gen;sl->idx=nn;sl->fp=h;newidx[j]=nn;nx[nn].x=y;nx[nn].k=k;nx[nn].c=ac;nn++;break;}
    if(sl->fp!=h)continue;
    V*b=&nx[sl->idx];
    if(b->k==k&&b->x.l==y.l&&b->x.h==y.h){newidx[j]=sl->idx;if(ac!=b->c){int v=root(ac),w=root(b->c);par[v]=w;}break;}
   }
  }
  nlev[d+1]=nn;
  if(WIT){int *cd=cls[d],*ce=cls[d+1]; for(int i=0;i<NV;i++)ce[i]=newidx[cd[i]];}
  int l=root(lo),r=root(hi);
  if(l!=r)for(int j=0;j<nn;j++)nx[j].c=root(nx[j].c);
  visit(d+1,res|((L)bit<<d),l,r);
 }
}
int main(int argc,char**argv){
 assert(argc>=4); WIT=!strcmp(argv[1],"wit"); LIMIT=atoi(argv[2]); assert(LIMIT<63);
 if(WIT){lf=fopen(argv[3],"w"); wf=fopen(argv[4],"w"); if(argc>6){PRE=atoi(argv[5]);RESF=strtoull(argv[6],0,10);}} else CAP=atof(argv[3]);
 p3[0].l=1;p3[0].h=0;for(int i=1;i<150;i++)p3[i]=add(add(p3[i-1],p3[i-1]),p3[i-1]);
 assert(scanf("%d %d",&NV,&NC)==2);
 par=malloc(sizeof(int)*NC); L m=16;while(m<3*(L)NV)m*=2;mask=m-1;
 slot=calloc(m,sizeof(SL)); ty=malloc(sizeof(Z)*NV); tk=malloc(sizeof(int)*NV); th=malloc(sizeof(L)*NV); newidx=malloc(sizeof(int)*NV);
 for(int i=0;i<=LIMIT;i++){lev[i]=malloc(sizeof(V)*NV); if(WIT)cls[i]=malloc(sizeof(int)*NV);}
 int R1=-1, prevc=0;
 for(int i=0;i<NV;i++){char s[200];int k,c;assert(scanf("%s %d %d",s,&k,&c)==3);Z a={0,0};
  for(char*p=s;*p;p++){Z y=add(a,a),z=add(y,y);a=add(add(z,z),y);Z dd={(U)(*p-'0'),0};a=add(a,dd);}
  lev[0][i].x=a;lev[0][i].k=k;lev[0][i].c=c; if(WIT)cls[0][i]=i;
  assert(c==prevc||c==prevc+1); prevc=c; if(c==1&&R1<0)R1=i; assert(k+LIMIT<149);}
 assert(lev[0][0].c==0 && R1>0 && prevc==NC-1);
 nlev[0]=NV;
 if(WIT){
  cnt=malloc(sizeof(int)*(NV+2));cexp=malloc(sizeof(int)*NV);mem_s=malloc(sizeof(int)*(NV+2));mem=malloc(sizeof(int)*NV);
  COMP=malloc(sizeof(int)*NV); for(int i=0;i<NV;i++)COMP[i]=lev[0][i].c;
  int *cc=calloc(NC+1,sizeof(int)); for(int i=0;i<NV;i++)cc[COMP[i]]++; ccl_s=malloc(sizeof(int)*(NC+1));ccl_s[0]=0;for(int i=0;i<NC;i++)ccl_s[i+1]=ccl_s[i]+cc[i];
  for(int i=0;i<NC;i++)cc[i]=ccl_s[i]; ccl=malloc(sizeof(int)*NV); for(int i=0;i<NV;i++)ccl[cc[COMP[i]]++]=i;
  cpar=malloc(sizeof(int)*NC);cpcls=malloc(sizeof(int)*NC);cdist=malloc(sizeof(int)*NC); q=malloc(sizeof(int)*(NV+NC));
  T0=clock(); visit(0,0,0,1); fclose(lf); fclose(wf);
  printf("R1 %d leaves %llu missing %llu nodes %llu\nhist:",R1,(unsigned long long)leaves,(unsigned long long)missing,(unsigned long long)nodes);
  for(int i=0;i<=LIMIT;i++)if(hist[i])printf(" %d:%llu",i,(unsigned long long)hist[i]); printf("\n");
  return missing?2:0;
 }
 // open mode: iterative deepening
 T0=clock(); int closed=0, MAXL=LIMIT, L0=argc>4?atoi(argv[4]):1; if(argc>6){PRE=atoi(argv[5]);RESF=strtoull(argv[6],0,10);} if(L0<PRE)L0=PRE;
 for(int lim=L0;lim<=MAXL&&!closed;lim++){
  LIMIT=lim; leaves=missing=nodes=0; memset(hist,0,sizeof hist); ABORT=0; gen=0; memset(slot,0,sizeof(SL)*m);
  visit(0,0,0,1);
  if(ABORT){printf("ABORT lim %d at %.1fs\n",lim,(double)(clock()-T0)/CLOCKS_PER_SEC);break;}
  printf("LIM %d leaves %llu open %llu nodes %llu t %.2f hist:",lim,(unsigned long long)leaves,(unsigned long long)missing,(unsigned long long)nodes,(double)(clock()-T0)/CLOCKS_PER_SEC);
  for(int i=0;i<=lim;i++)if(hist[i])printf(" %d:%llu",i,(unsigned long long)hist[i]); printf("\n"); fflush(stdout);
  if(missing==0){closed=1;printf("CLOSED depth %d leaves %llu\n",lim,(unsigned long long)leaves);}
 }
 return 0;
}
