// deepsample/ds.c (agent DS): single 2-adic path version of factory/fx.c visit() (same step, same (value,k) dedupe,
// same per-level union-find; closure = root(comp 0) == root(comp 1), depth counted as fx counts leaf depth).
// usage: ds LABELS TFILE MAXD   ; TFILE lines: "hex" (t as up to 128-bit hex; bit d of t = branch bit at depth d)
// output per line: "hex depth" (closed at that depth) or "hex OPEN" (open at MAXD)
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
static int *par; static int NC,NV; static unsigned *stamp; static int *sidx; static unsigned gen; static L mask; static Z p3[200];
static int root(int x){while(x!=par[x]){par[x]=par[par[x]];x=par[x];}return x;}
int main(int argc,char**argv){
 assert(argc==4||argc==6); int MAXD=atoi(argv[3]); assert(MAXD<=128);
 double THR=argc==6?atof(argv[4]):0; int MINN=argc==6?atoi(argv[5]):0; double SUM=0; int NDONE=0;
 p3[0].l=1;p3[0].h=0;for(int i=1;i<150;i++)p3[i]=add(add(p3[i-1],p3[i-1]),p3[i-1]);
 FILE*lf=fopen(argv[1],"r"); assert(lf); assert(fscanf(lf,"%d %d",&NV,&NC)==2);
 par=malloc(sizeof(int)*NC); L m=16;while(m<3*(L)NV)m*=2;mask=m-1;
 stamp=calloc(m,sizeof(unsigned));sidx=malloc(sizeof(int)*m);
 V*L0=malloc(sizeof(V)*NV),*A=malloc(sizeof(V)*NV),*B=malloc(sizeof(V)*NV);
 int prevc=0,R1=-1;
 for(int i=0;i<NV;i++){char s[200];int k,c;assert(fscanf(lf,"%s %d %d",s,&k,&c)==3);Z a={0,0};
  for(char*p=s;*p;p++){Z y=add(a,a),z=add(y,y);a=add(add(z,z),y);Z dd={(U)(*p-'0'),0};a=add(a,dd);}
  L0[i].x=a;L0[i].k=k;L0[i].c=c; assert(c==prevc||c==prevc+1); prevc=c; if(c==1&&R1<0)R1=i; assert(k+MAXD<149);}
 fclose(lf); assert(L0[0].c==0&&R1>0&&prevc==NC-1);
 FILE*tf=fopen(argv[2],"r"); assert(tf); char line[256];
 while(fgets(line,sizeof line,tf)){
  char*p=line; while(*p==' ')p++; if(!*p||*p=='\n')continue;
  U t=0; char hex[64]; int n=0; for(;*p&&*p!='\n'&&*p!=' ';p++){hex[n++]=*p; int v=(*p<='9')?*p-'0':((*p|32)-'a'+10); t=(t<<4)|(U)v;} hex[n]=0;
  memcpy(A,L0,sizeof(V)*NV); int nl=NV; int lo=0,hi=1,closed=-1;
  for(int d=0;d<MAXD;d++){
   int bit=(int)((t>>d)&1); V*old=A,*nx=B; int nn=0; gen++;
   if(gen==0){memset(stamp,0,sizeof(unsigned)*m);gen=1;}
   for(int i=0;i<NC;i++)par[i]=i;
   for(int j=0;j<nl;j++){V a=old[j];int k=a.k;Z y=a.x;if(bit)y=add(y,p3[k]);
    if(y.l&1){Z tt=add(add(y,y),y);Z one={1,0};y=add(tt,one);k++;}
    y=half(y);
    L h=((L)y.l*0x9e3779b97f4a7c15ULL)^((L)k*0x8cb92ba72f3d8dd7ULL)^((L)(y.l>>64)*0x94d049bb133111ebULL)^((L)y.h*0xbf58476d1ce4e5b9ULL);
    for(L i=(h^(h>>31))&mask;;i=(i+1)&mask){
     if(stamp[i]!=gen){stamp[i]=gen;sidx[i]=nn;nx[nn].x=y;nx[nn].k=k;nx[nn].c=a.c;nn++;break;}
     V*b=&nx[sidx[i]];
     if(b->k==k&&b->x.l==y.l&&b->x.h==y.h){if(a.c!=b->c){int v=root(a.c),w=root(b->c);par[v]=w;}break;}
    }
   }
   int l=root(lo),r=root(hi);
   if(l==r){closed=d+1;break;}
   for(int j=0;j<nn;j++)nx[j].c=root(nx[j].c);
   lo=l;hi=r; nl=nn; A=nx; B=old;
  }
  if(closed>=0)printf("%s %d\n",hex,closed); else printf("%s OPEN\n",hex);
  fflush(stdout);
  SUM+=closed>=0?__builtin_ldexp(1.0,closed):__builtin_ldexp(1.0,MAXD); NDONE++;
  if(THR>0&&NDONE>=MINN&&SUM/NDONE>THR){printf("STOP n %d est %.3g\n",NDONE,SUM/NDONE);break;}
 }
 return 0;
}
