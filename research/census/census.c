// census/census.c (agent RC): residual-type census of the open nodes of a 2-adic witness forest.
// Forest semantics = factory/fx.c (= forestdfa/replay.c): (value,k) dedupe, per-level union-find of components,
// node closed iff comp(lo) == comp(hi).  Changes: union by MIN component id (canonical roots), per-level map
// orig component -> current class, tracking of the two arm labels (label 0 = T(B), label R1 = T(9B-1)),
// bottom-up open-descendant counts for k = 0..8.
// usage: census LIMIT DMIN DMAX HIDFILE OUTBIN [PRE RESF]       (labels on stdin, fx format)
//        census LIMIT DUMP HIDFILE - PRE RESF                    (DUMP: print full state of node (PRE,RESF), stop)
// OUTBIN records (struct Rec) for every OPEN node with DMIN <= d <= DMAX.  desc[k] = #open descendants at depth d+k
// (desc[0] = 1), or 0xFFFF if d+k > LIMIT (unknown).  Unexplored nodes at d == LIMIT count as open.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <assert.h>
typedef unsigned __int128 U; typedef uint64_t L;
typedef struct {U l,h;} Z;
static inline Z add(Z a,Z b){Z r;r.l=a.l+b.l;r.h=a.h+b.h+(r.l<a.l);assert(r.h>=a.h);return r;}
static inline Z half(Z a){Z r;r.l=(a.l>>1)|(a.h<<127);r.h=a.h>>1;return r;}
typedef struct {Z x;int k,c;} V;
typedef struct __attribute__((packed)) {L res,hlo,hhi; uint32_t nlab; uint16_t szlo,szhi; uint16_t desc[9]; uint8_t d,live; int8_t gap,pad; uint8_t d0,d1,du,common,hdeg0,hdeg1; uint16_t ne0,ne1,ni0,ni1; uint8_t A2,B2,C2,A3,B3,C3,A4,B4,C4,hirun,mm;} Rec; // 79 bytes
// round 3: AM = #M-step paths (of 2^M) on which comp(hi) gets no join, BM = #distinct hi-neighbour classes over the other paths,
// CM = #closed paths, all from anton's backward rule (pairs (a,k)~(z',k') with z' = preimage of 3y+1, y = m-1 step image);
// 255 = not computed.  hirun = consecutive steps (ending here) in which comp(hi) received no join.
// round 2: d0/d1 = anchor distance (#component joins) using the exact one-step equalities (a,k)~(3a+1,k+1) of child bit r = 1-(a mod 2)
// (finite <=> that child closes); du = same with the union of both bits' edges; 255 = disconnected; common = both bits connect the
// anchors and their anchor-connected component sets share a non-anchor component; hdeg = #intercomponent edges at comp(hi);
// ne = all equalities, ni = intercomponent ones, per bit.
static V *lev[64]; static int nlev[64]; static int *cm[64]; static int alo[64],ahi[64]; static int *newidx;
static int *par; static int NC,NV,LIMIT,DMIN,DMAX,PRE=0,DUMP=0,R1=-1; static L RESF=0;
static unsigned *stamp; static int *sidx; static unsigned gen; static L mask; static Z p3[200];
static L *hkey; static long hid_of(int c); static long *hidv;
static FILE *of; static L nodes,leaves,missing,nrec; static int lastleaf;
static void zprint(FILE*f,Z a);
static unsigned *stamp2; static int *sidx2; static unsigned gen2; static int *dist,*dstamp; static unsigned dgen; static L eqmis,eqchk;
typedef struct {int d[3],common,hdeg[2],ne[2],ni[2];} EQ; static int *eu[2],*ev[2];
static int lookup2(int d,Z x,int k){L h=((L)x.l*0x9e3779b97f4a7c15ULL)^((L)k*0x8cb92ba72f3d8dd7ULL)^((L)(x.l>>64)*0x94d049bb133111ebULL)^((L)x.h*0xbf58476d1ce4e5b9ULL);
 for(L i=(h^(h>>31))&mask;;i=(i+1)&mask){if(stamp2[i]!=gen2)return -1;V*b=&lev[d][sidx2[i]];if(b->k==k&&b->x.l==x.l&&b->x.h==x.h)return sidx2[i];}}
static void insert2(int d,int j){Z x=lev[d][j].x;int k=lev[d][j].k;L h=((L)x.l*0x9e3779b97f4a7c15ULL)^((L)k*0x8cb92ba72f3d8dd7ULL)^((L)(x.l>>64)*0x94d049bb133111ebULL)^((L)x.h*0xbf58476d1ce4e5b9ULL);
 for(L i=(h^(h>>31))&mask;;i=(i+1)&mask){if(stamp2[i]!=gen2){stamp2[i]=gen2;sidx2[i]=j;return;}}}
// BFS by relaxation over the edge lists in mask m (1 = bit0, 2 = bit1); returns distance lo->hi (255 if none); marks reach in stamp gen
static int bfs(int m,int lo,int hi,int *ne,unsigned *g){dgen++;*g=dgen;dstamp[lo]=dgen;dist[lo]=0;int ch=1;
 while(ch){ch=0;for(int r=0;r<2;r++)if(m>>r&1)for(int e=0;e<ne[r];e++){int u=eu[r][e],v=ev[r][e];
   if(dstamp[u]==dgen&&(dstamp[v]!=dgen||dist[v]>dist[u]+1)){dstamp[v]=dgen;dist[v]=dist[u]+1;ch=1;}
   if(dstamp[v]==dgen&&(dstamp[u]!=dgen||dist[u]>dist[v]+1)){dstamp[u]=dgen;dist[u]=dist[v]+1;ch=1;}}}
 return dstamp[hi]==dgen?(dist[hi]>254?254:dist[hi]):255;}
static int DUMPEQ=0, CHECKALL=0;
static uint32_t g_om[5]; static int g_omunk; static int M34LO=25,M34HI=35; static L mschk[5],msmis[5]; static int DUMPMS=0;
typedef struct {int cu,cv,p,m;} ME; static ME *mel; static int nme,mecap;
static int zge(Z a,Z b){if(a.h!=b.h)return a.h>b.h;return a.l>=b.l;}
static Z zsub(Z a,Z b){Z r;r.l=a.l-b.l;r.h=a.h-b.h-(a.l<b.l);return r;}
static Z zdiv3(Z a,unsigned *rem){U hh=a.h;U qh=hh/3;U r=hh%3;U hi64=(a.l>>64),lo64=(a.l&(((U)1<<64)-1));
 U t1=(r<<64)|hi64;U q1=t1/3;r=t1%3;U t2=(r<<64)|lo64;U q2=t2/3;r=t2%3;Z q;q.h=qh;q.l=(q1<<64)|q2;*rem=(unsigned)r;return q;}
static void addedge(int cu,int cv,int p,int m){if(nme==mecap){mecap=mecap?2*mecap:4096;mel=realloc(mel,sizeof(ME)*mecap);}mel[nme].cu=cu;mel[nme].cv=cv;mel[nme].p=p;mel[nme].m=m;nme++;}
static int *dpar,*dst; static unsigned dsg; static int *nbst; static unsigned nbg;
static int dfind(int x){if(dst[x]!=(int)dsg){dst[x]=dsg;dpar[x]=x;}while(dpar[x]!=x){if(dst[dpar[x]]!=(int)dsg){dst[dpar[x]]=dsg;dpar[dpar[x]]=dpar[x];}dpar[x]=dpar[dpar[x]];x=dpar[x];}return x;}
// all new pairs within M steps (table2 must hold level d); returns A,B,C and the closed-path mask
static void mstep(int d,int lo,int hi,int M,int *A,int *B,int *C,uint32_t *cmask){
 nme=0; Z one={1,0};
 for(int j=0;j<nlev[d];j++){V a=lev[d][j];
  for(int m=1;m<=M;m++)for(int s=0;s<(1<<(m-1));s++){
   Z y=a.x;int e=a.k;
   for(int i=0;i<m-1;i++){if((s>>i)&1)y=add(y,p3[e]);if(y.l&1){Z t=add(add(y,y),y);y=add(t,one);e++;}y=half(y);}
   int b=1-(int)(y.l&1);
   Z z=add(add(add(y,y),y),one); int ez=e+1;
   Z cz[64];int ce[64];int nc=1;cz[0]=z;ce[0]=ez;
   for(int i=m-2;i>=0;i--){int sb=(s>>i)&1;Z nz[64];int ne_[64];int nn=0;
    for(int c=0;c<nc;c++){Z w=cz[c];int ew=ce[c];Z w2=add(w,w);
     Z t3=sb?p3[ew]:(Z){0,0}; if(zge(w2,t3)&&nn<64){nz[nn]=zsub(w2,t3);ne_[nn]=ew;nn++;}
     if(ew>=1){Z q=zsub(w2,one);unsigned rm=(unsigned)((((U)(uint64_t)q.l%3)+((U)(uint64_t)(q.l>>64)%3)+((U)(uint64_t)q.h%3)+((U)(uint64_t)(q.h>>64)%3))%3);Z u={0,0};if(rm==0)u=zdiv3(q,&rm);if(rm==0&&(u.l&1)){Z t4=sb?p3[ew-1]:(Z){0,0};if(zge(u,t4)&&nn<64){nz[nn]=zsub(u,t4);ne_[nn]=ew-1;nn++;}}}}
    nc=nn;for(int c=0;c<nn;c++){cz[c]=nz[c];ce[c]=ne_[c];}}
   for(int c=0;c<nc;c++){int g=lookup2(d,cz[c],ce[c]);if(g<0)continue;int cu=a.c,cv=lev[d][g].c;
    if(DUMPMS&&(cu==hi||cv==hi)){printf("H m %d path %d  ",m,s|(b<<(m-1)));zprint(stdout,a.x);printf(" %d class %d ~ ",a.k,cu);zprint(stdout,cz[c]);printf(" %d class %d\n",ce[c],cv);}
    if(cu!=cv)addedge(cu,cv,s|(b<<(m-1)),m);}
  }}
 *A=0;*C=0;*cmask=0; nbg++; int nb=0;
 for(int r=0;r<(1<<M);r++){dsg++;int iso=1;
  for(int e=0;e<nme;e++){ME*x=&mel[e];if((r&((1<<x->m)-1))!=x->p)continue;
   int u=dfind(x->cu),v=dfind(x->cv);if(u!=v){if(u<v)dpar[v]=u;else dpar[u]=v;}
   if(x->cu==hi||x->cv==hi){iso=0;int o=x->cu==hi?x->cv:x->cu;if(nbst[o]!=(int)nbg){nbst[o]=nbg;nb++;}}}
  if(iso)(*A)++;
  if(dfind(lo)==dfind(hi)){(*C)++;*cmask|=1u<<r;}
  if(DUMPMS)printf("PATH M %d r %d hi_isolated %d closed %d\n",M,r,iso,dfind(lo)==dfind(hi));
 }
 *B=nb;
}
static uint32_t spread(uint32_t x){uint32_t r=0;for(int i=0;i<16;i++)if(x>>i&1)r|=1u<<(2*i);return r;}
static void eqan(int d,int lo,int hi,EQ*q){memset(q,0,sizeof *q);gen2++;
 for(int j=0;j<nlev[d];j++)insert2(d,j);
 int nie[2]={0,0};
 for(int j=0;j<nlev[d];j++){V a=lev[d][j];Z t=add(add(a.x,a.x),a.x);Z one={1,0};t=add(t,one);int m=lookup2(d,t,a.k+1);if(m<0)continue;
  int r=1-(int)(a.x.l&1); int cu=a.c,cv=lev[d][m].c; q->ne[r]++;
  if(DUMPEQ){printf("E bit %d  ",r);zprint(stdout,a.x);printf(" %d class %d  ~  ",a.k,cu);zprint(stdout,lev[d][m].x);printf(" %d class %d\n",a.k+1,cv);}
  if(cu!=cv){q->ni[r]++;eu[r][nie[r]]=cu;ev[r][nie[r]]=cv;nie[r]++;if(cu==hi||cv==hi)q->hdeg[r]++;}}
 unsigned g0,g1,gu; q->d[0]=bfs(1,lo,hi,nie,&g0);
 static unsigned char *rs0; if(!rs0)rs0=calloc(NC,1);
 // reach set of bit 0: copy marks
 int nr0=0; static int *r0l; if(!r0l)r0l=malloc(sizeof(int)*NC);
 for(int r=0;r<2;r++)for(int e=0;e<nie[0]&&r==0;e++){int u=eu[0][e],v=ev[0][e];if(dstamp[u]==g0&&!rs0[u]){rs0[u]=1;r0l[nr0++]=u;}if(dstamp[v]==g0&&!rs0[v]){rs0[v]=1;r0l[nr0++]=v;}}
 q->d[1]=bfs(2,lo,hi,nie,&g1);
 if(q->d[0]<255&&q->d[1]<255){for(int i=0;i<nr0;i++){int c=r0l[i];if(c!=lo&&c!=hi&&dstamp[c]==g1){q->common=1;break;}}}
 for(int i=0;i<nr0;i++)rs0[r0l[i]]=0;
 q->d[2]=bfs(3,lo,hi,nie,&gu);
}
static int root(int x){while(x!=par[x]){par[x]=par[par[x]];x=par[x];}return x;}
static void unite(int a,int b){a=root(a);b=root(b);if(a==b)return;if(a<b)par[b]=a;else par[a]=b;}
static L mix(L z){z+=0x9e3779b97f4a7c15ULL;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
static void zprint(FILE*f,Z a){char buf[100];int n=0;if(!a.l&&!a.h){fputc('0',f);return;}
 while(a.l||a.h){ // divide by 10
  U r=0; U hh=a.h; U qh=hh/10; r=hh%10; // high part
  // low part: (r*2^128 + a.l)/10 using 64-bit chunks
  U hi64=(a.l>>64),lo64=(a.l&(((U)1<<64)-1));
  U t1=(r<<64)|hi64; U q1=t1/10; r=t1%10; U t2=(r<<64)|lo64; U q2=t2/10; r=t2%10;
  a.h=qh; a.l=(q1<<64)|q2; buf[n++]='0'+(int)r;}
 while(n)fputc(buf[--n],f);}
static void dumpstate(int d){
 printf("NODE d %d res %llu nlabels %d lo_label_idx %d hi_label_idx %d\n",d,(unsigned long long)RESF,nlev[d],alo[d],ahi[d]);
 printf("ARMS lo k %d hi k %d gap %d\n",lev[d][alo[d]].k,lev[d][ahi[d]].k,lev[d][alo[d]].k-lev[d][ahi[d]].k);
 printf("COMPMAP orig_component -> current_class (min id); helper key = min pool.json index\n");
 for(int o=0;o<NC;o++)if(cm[d][o]!=o)printf("M %d %d %ld\n",o,cm[d][o],hidv[o]);
 printf("LABELS value_constant k class  (form = a + 3^k * R, R = (t - res)/2^d)\n");
 for(int j=0;j<nlev[d];j++){printf("V ");zprint(stdout,lev[d][j].x);printf(" %d %d\n",lev[d][j].k,lev[d][j].c);}
}
// returns 1 if node open; fills desc
static void visit(int d,L res,int lo,int hi,uint16_t *desc,int pszhi,int prun){
 nodes++;
 for(int k=0;k<9;k++)desc[k]=0;
 for(int j=0;j<5;j++)g_om[j]=0; g_omunk=0;
 if(DUMP&&d==PRE){dumpstate(d);if(lo!=hi){EQ q;DUMPEQ=1;eqan(d,lo,hi,&q);if(getenv("MS")){int A,B,C;uint32_t cmk;DUMPEQ=0;DUMPMS=1;mstep(d,lo,hi,atoi(getenv("MS")),&A,&B,&C,&cmk);printf("MSSUM A %d B %d C %d\n",A,B,C);}printf("EQSUM d0 %d d1 %d du %d common %d ne %d %d ni %d %d hdeg %d %d\n",q.d[0],q.d[1],q.d[2],q.common,q.ne[0],q.ne[1],q.ni[0],q.ni[1],q.hdeg[0],q.hdeg[1]);}exit(0);}
 if(lo==hi){leaves++;lastleaf=d;return;}
 desc[0]=1;
 EQ q; int haveq=0; if(d<LIMIT&&((d>=DMIN&&d<=DMAX)||CHECKALL)){eqan(d,lo,hi,&q);haveq=1;}
 int szh=0; for(int o=0;o<NC;o++)if(cm[d][o]==hi)szh++; int hrun=(szh>pszhi)?0:prun+1; if(d==0)hrun=0;
 int MA[5],MB[5],MC[5]; uint32_t MK[5]; int haveM[5]={0,0,0,0,0};
 if(haveq){for(int M=2;M<=4;M++){if(M>2&&(d<M34LO||d>M34HI))continue;mstep(d,lo,hi,M,&MA[M],&MB[M],&MC[M],&MK[M]);haveM[M]=1;}}
 uint32_t om[5]={1,0,0,0,0}; int omunk=0;
 if(d==LIMIT){missing++;for(int k=1;k<9;k++)desc[k]=0xFFFF;omunk=0x1E;}
 else{
  int nlive=0;
  for(int bit=0;bit<2;bit++){
   if(d<PRE && bit!=(int)((RESF>>d)&1)){for(int k=1;k<9;k++)desc[k]=0xFFFF;omunk=0x1E;continue;}
   V*old=lev[d],*nx=lev[d+1];int nn=0;gen++;
   for(int i=0;i<NC;i++)par[i]=i;
   for(int j=0;j<nlev[d];j++){V a=old[j];int k=a.k;Z y=a.x;if(bit)y=add(y,p3[k]);
    if(y.l&1){Z t=add(add(y,y),y);Z one={1,0};y=add(t,one);k++;}
    y=half(y);
    L h=((L)y.l*0x9e3779b97f4a7c15ULL)^((L)k*0x8cb92ba72f3d8dd7ULL)^((L)(y.l>>64)*0x94d049bb133111ebULL)^((L)y.h*0xbf58476d1ce4e5b9ULL);
    for(L i=(h^(h>>31))&mask;;i=(i+1)&mask){
     if(stamp[i]!=gen){stamp[i]=gen;sidx[i]=nn;newidx[j]=nn;nx[nn].x=y;nx[nn].k=k;nx[nn].c=a.c;nn++;break;}
     V*b=&nx[sidx[i]];
     if(b->k==k&&b->x.l==y.l&&b->x.h==y.h){newidx[j]=sidx[i];if(a.c!=b->c)unite(a.c,b->c);break;}
    }
   }
   nlev[d+1]=nn; alo[d+1]=newidx[alo[d]]; ahi[d+1]=newidx[ahi[d]];
   int l=root(lo),r=root(hi);
   for(int j=0;j<nn;j++)nx[j].c=root(nx[j].c);
   for(int o=0;o<NC;o++)cm[d+1][o]=root(cm[d][o]);
   uint16_t cd[9];
   visit(d+1,res|((L)bit<<d),l,r,cd,szh,hrun);
   for(int j=1;j<5;j++){om[j]|=spread(g_om[j-1])<<bit; if(g_omunk>>(j-1)&1)omunk|=1<<j;}
   if(cd[0])nlive++;
   if(haveq){eqchk++; if((q.d[bit]<255)!=(cd[0]==0))eqmis++;}
   if(desc[1]!=0xFFFF)for(int k=1;k<9;k++){if(cd[k-1]==0xFFFF||desc[k]==0xFFFF)desc[k]=0xFFFF;else desc[k]+=cd[k-1];}
  }
 }
 for(int M=2;M<=4;M++)if(haveM[M]&&!(omunk>>M&1)){mschk[M]++;if((~om[M]&((1u<<(1<<M))-1))!=MK[M])msmis[M]++;}
 if(d>=DMIN&&d<=DMAX&&of){
  Rec R; memset(&R,0,sizeof R); R.d=d; R.res=res; R.nlab=nlev[d];
  R.live=(d<LIMIT&&desc[1]!=0xFFFF)?desc[1]:255;
  int g=lev[d][alo[d]].k-lev[d][ahi[d]].k; assert(g>-128&&g<128); R.gap=g;
  L hl=0,hh=0; int sl=0,sh=0;
  for(int o=0;o<NC;o++){int c=cm[d][o]; if(c==lo&&o!=lo){hl+=hkey[o];sl++;} else if(c==hi&&o!=hi){hh+=hkey[o];sh++;}}
  R.hlo=hl;R.hhi=hh;R.szlo=sl;R.szhi=sh; memcpy(R.desc,desc,sizeof R.desc);
  if(haveq){R.d0=q.d[0];R.d1=q.d[1];R.du=q.d[2];R.common=q.common;R.hdeg0=q.hdeg[0]>255?255:q.hdeg[0];R.hdeg1=q.hdeg[1]>255?255:q.hdeg[1];R.ne0=q.ne[0];R.ne1=q.ne[1];R.ni0=q.ni[0];R.ni1=q.ni[1];}
  else{R.d0=R.d1=R.du=254;}
  R.A2=R.B2=R.C2=R.A3=R.B3=R.C3=R.A4=R.B4=R.C4=255;
  if(haveM[2]){R.A2=MA[2];R.B2=MB[2]>254?254:MB[2];R.C2=MC[2];}
  if(haveM[3]){R.A3=MA[3];R.B3=MB[3]>254?254:MB[3];R.C3=MC[3];}
  if(haveM[4]){R.A4=MA[4];R.B4=MB[4]>254?254:MB[4];R.C4=MC[4];}
  R.hirun=hrun>255?255:hrun;
  fwrite(&R,sizeof R,1,of); nrec++;
 }
 for(int j=0;j<5;j++)g_om[j]=om[j]; g_omunk=omunk;
}
int main(int argc,char**argv){
 assert(argc>=6); LIMIT=atoi(argv[1]); assert(LIMIT<63);
 if(!strcmp(argv[2],"SAMPLE")){ // census LIMIT SAMPLE HID N SEED : random 62-bit points, print res and closure depth (or -1)
  DMIN=99;DMAX=-1; }
 else if(!strcmp(argv[2],"DUMP")){DUMP=1;DMIN=99;DMAX=-1;} else {DMIN=atoi(argv[2]);DMAX=atoi(argv[3]);}
 const char*hidf=(DUMP||!strcmp(argv[2],"SAMPLE"))?argv[3]:argv[4]; const char*outf=DUMP?"-":argv[5];
 if(argc>7){PRE=atoi(argv[6]);RESF=strtoull(argv[7],0,10);}
 else if(DUMP&&argc>6){PRE=atoi(argv[5]);RESF=strtoull(argv[6],0,10);}
 if(DUMP)LIMIT=PRE;
 p3[0].l=1;p3[0].h=0;for(int i=1;i<150;i++)p3[i]=add(add(p3[i-1],p3[i-1]),p3[i-1]);
 assert(scanf("%d %d",&NV,&NC)==2);
 par=malloc(sizeof(int)*NC); L m=16;while(m<3*(L)NV)m*=2;mask=m-1;
 stamp=calloc(m,sizeof(unsigned));sidx=malloc(sizeof(int)*m); newidx=malloc(sizeof(int)*NV);
 stamp2=calloc(m,sizeof(unsigned));sidx2=malloc(sizeof(int)*m); dist=malloc(sizeof(int)*NC); dstamp=calloc(NC,sizeof(int));
 for(int r=0;r<2;r++){eu[r]=malloc(sizeof(int)*NV);ev[r]=malloc(sizeof(int)*NV);}
 dpar=malloc(sizeof(int)*NC);dst=calloc(NC,sizeof(int));nbst=calloc(NC,sizeof(int)); if(getenv("M34LO"))M34LO=atoi(getenv("M34LO")); if(getenv("M34HI"))M34HI=atoi(getenv("M34HI")); CHECKALL=getenv("CHECKALL")!=NULL;
 for(int i=0;i<=LIMIT;i++){lev[i]=malloc(sizeof(V)*NV);cm[i]=malloc(sizeof(int)*NC);}
 int prevc=0;
 for(int i=0;i<NV;i++){char s[200];int k,c;assert(scanf("%s %d %d",s,&k,&c)==3);Z a={0,0};
  for(char*p=s;*p;p++){Z y=add(a,a),z=add(y,y);a=add(add(z,z),y);Z dd={(U)(*p-'0'),0};a=add(a,dd);}
  lev[0][i].x=a;lev[0][i].k=k;lev[0][i].c=c;
  assert(c==prevc||c==prevc+1); prevc=c; if(c==1&&R1<0)R1=i; assert(k+LIMIT<149);}
 assert(lev[0][0].c==0 && R1>0 && prevc==NC-1);
 nlev[0]=NV; alo[0]=0; ahi[0]=R1; for(int o=0;o<NC;o++)cm[0][o]=o;
 FILE*hf=fopen(hidf,"r"); int nc2; assert(fscanf(hf,"%d",&nc2)==1&&nc2==NC);
 hkey=malloc(sizeof(L)*NC); hidv=malloc(sizeof(long)*NC);
 for(int o=0;o<NC;o++){long v;assert(fscanf(hf,"%ld",&v)==1);hidv[o]=v;hkey[o]=mix((L)(v>=0?v:1000000-o));}
 fclose(hf);
 if(!strcmp(argv[2],"SAMPLE")){long N=atol(argv[4]);L sd=strtoull(argv[5],0,10);uint16_t ds[9];PRE=LIMIT;
  for(long i=0;i<N;i++){sd=mix(sd+i);RESF=sd&((1ULL<<LIMIT)-1);lastleaf=-1;visit(0,0,0,1,ds,0,0);printf("%llu %d\n",(unsigned long long)RESF,lastleaf);}
  return 0;}
 if(!DUMP){of=fopen(outf,"wb");assert(of);}
 uint16_t desc[9];
 visit(0,0,0,1,desc,0,0);
 if(of)fclose(of);
 for(int M=2;M<=4;M++)fprintf(stderr,"mstep M=%d checked nodes %llu path-mask mismatches %llu\n",M,(unsigned long long)mschk[M],(unsigned long long)msmis[M]);
 fprintf(stderr,"eqcheck children %llu mismatches %llu\n",(unsigned long long)eqchk,(unsigned long long)eqmis);
 fprintf(stderr,"leaves %llu missing %llu nodes %llu records %llu recsize %zu\n",(unsigned long long)leaves,(unsigned long long)missing,(unsigned long long)nodes,(unsigned long long)nrec,sizeof(Rec));
 return 0;
}
