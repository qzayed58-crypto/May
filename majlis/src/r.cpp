#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstring>
using namespace std;
struct V{float x,y,z;V(float a=0,float b=0,float c=0):x(a),y(b),z(c){}};
static inline V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V operator*(V a,float s){return V(a.x*s,a.y*s,a.z*s);} static inline V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline float len(V a){return sqrtf(dot(a,a));}
static inline V norm(V a){return a*(1.f/(len(a)+1e-9f));} static inline V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float clampf(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline V mix(V a,V b,float t){return a*(1-t)+b*t;}
// primitives: 0 ellipsoid, 1 round cone/capsule, 2 round box (yaw), 3 torus(axis), 4 cylinder y
struct P{int t;V a,b;float r,r2,yaw;int mat;float k;int who;};
struct G{V c;float R;vector<P>p;};
vector<G>groups; 
struct Mat{V col;float spec,gloss;int tex;}; vector<Mat>mats;
struct Who{V head;float hr;V r,u,f;int mouth;int eyes;float blush;}; vector<Who>who;
struct Lamp{V p,col;float power;}; vector<Lamp>lamps; int studio=-1;
static inline float sdP(const P&q,V p){
  switch(q.t){
  case 0:{V d=p-q.a;V r=q.b;float k0=len(V(d.x/r.x,d.y/r.y,d.z/r.z));float k1=len(V(d.x/(r.x*r.x),d.y/(r.y*r.y),d.z/(r.z*r.z)));return k0*(k0-1)/(k1+1e-9f);}
  case 1:{V ba=q.b-q.a,pa=p-q.a;float h=clampf(dot(pa,ba)/dot(ba,ba),0,1);return len(pa-ba*h)-(q.r+(q.r2-q.r)*h);}
  case 2:{V d=p-q.a;float c=cosf(q.yaw),s=sinf(q.yaw);V l(c*d.x-s*d.z,d.y,s*d.x+c*d.z);V e(fabsf(l.x)-q.b.x+q.r,fabsf(l.y)-q.b.y+q.r,fabsf(l.z)-q.b.z+q.r);
     V m(max(e.x,0.f),max(e.y,0.f),max(e.z,0.f));return len(m)+min(max(e.x,max(e.y,e.z)),0.f)-q.r;}
  case 3:{V d=p-q.a;V n=q.b;float h=dot(d,n);V rad=d-n*h;float x=len(rad)-q.r;return sqrtf(x*x+h*h)-q.r2;}
  default:{V d=p-q.a;float dx=sqrtf(d.x*d.x+d.z*d.z)-q.r+0.02f,dy=fabsf(d.y)-q.r2+0.02f;return min(max(dx,dy),0.f)+len(V(max(dx,0.f),max(dy,0.f),0))-0.02f;}
  }
}
static inline float bound(const P&q,V&c){
  if(q.t==0){c=q.a;return max(q.b.x,max(q.b.y,q.b.z));}
  if(q.t==1){c=(q.a+q.b)*0.5f;return len(q.b-q.a)*0.5f+max(q.r,q.r2);}
  if(q.t==2){c=q.a;return len(q.b);} if(q.t==3){c=q.a;return q.r+q.r2;}
  c=q.a;return sqrtf(q.r*q.r+q.r2*q.r2);
}
float mapf(V p,int*mat,int*wh){
  float d=p.y; int m=studio>=0?studio:0,w=-1;              // floor
  if(studio<0){
  float wz=p.z+3.6f; if(wz<d){d=wz;m=1;}
  float wx=p.x+4.6f; if(wx<d){d=wx;m=2;} float wx2=4.6f-p.x; if(wx2<d){d=wx2;m=2;}
  }
  for(const G&g:groups){ float bd=len(p-g.c)-g.R; if(bd>d)continue;
    for(const P&q:g.p){float s=sdP(q,p); if(q.k>0&&m>=0){ float h=clampf(0.5f+0.5f*(d-s)/q.k,0,1); float sm=d+(s-d)*h-q.k*h*(1-h); if(s<d){m=q.mat;w=q.who;} d=sm; } else if(s<d){d=s;m=q.mat;w=q.who;}}
  }
  if(mat)*mat=m; if(wh)*wh=w; return d;
}
V normal(V p){const float e=0.0012f;V k1(1,-1,-1),k2(-1,-1,1),k3(-1,1,-1),k4(1,1,1);
  return norm(k1*mapf(p+k1*e,0,0)+k2*mapf(p+k2*e,0,0)+k3*mapf(p+k3*e,0,0)+k4*mapf(p+k4*e,0,0));}
float shadow(V p,V l,float maxd){float res=1,t=0.02f;for(int i=0;i<48&&t<maxd;i++){float h=mapf(p+l*t,0,0);res=min(res,7*h/t);if(res<0.01f)break;t+=clampf(h,0.015f,0.3f);}return clampf(res,0,1);}
float ao(V p,V n){float o=0,s=1;for(int i=1;i<=5;i++){float h=0.035f*i;o+=(h-mapf(p+n*h,0,0))*s;s*=0.75f;}return clampf(1-2.4f*o,0.25f,1);}
static inline float ell(float x,float y,float rx,float ry){return sqrtf(x*x/(rx*rx)+y*y/(ry*ry));}
V face(const Who&h,V p,V base){
  V d=(p-h.head)*(1.f/h.hr); float x=dot(d,h.r),y=dot(d,h.u),z=dot(d,h.f); if(z<0.35f)return base;
  V dark(0.035f,0.008f,0.002f),white(1,1,1),tongue(0.75f,0.09f,0.05f),cheek(1.0f,0.22f,0.04f);
  V c=base;
  for(int s=-1;s<=1;s+=2){
    float b=ell(x-s*0.56f,y+0.22f,0.17f,0.10f); if(b<1)c=mix(c,cheek,h.blush*(1-b*b));
    float e=ell(x-s*0.34f,y-0.08f,0.135f,0.185f);
    if(h.eyes==1){ float yy=y-0.06f+2.2f*(x-s*0.34f)*(x-s*0.34f); if(fabsf(yy)<0.028f&&fabsf(x-s*0.34f)<0.13f)c=dark; }
    else if(e<1){c=dark; if(ell(x-s*0.34f-0.040f,y-0.155f,0.046f,0.056f)<1)c=white; if(ell(x-s*0.34f+0.038f,y-0.010f,0.022f,0.026f)<1)c=white;}
  }
  float my=y+0.30f;
  if(h.mouth==0){ float curve=y-(1.35f*x*x-0.50f); if((fabsf(curve)<0.040f&&fabsf(x)<0.36f)||ell(fabsf(x)-0.36f,y+0.325f,0.043f,0.043f)<1)c=dark; }
  else if(h.mouth==1){ if(ell(x,my+0.08f,0.11f,0.13f)<1){c=dark; if(ell(x,my+0.15f,0.075f,0.055f)<1)c=tongue;} }
  else { float w=h.mouth==2?0.24f:0.29f, dp=h.mouth==2?0.18f:0.29f;
    float top=0.02f+0.35f*x*x-0.01f; if(my<top&&ell(x,my-top,w,dp)<1){c=dark; if(ell(x,my-(top-dp*0.82f),w*0.62f,dp*0.42f)<1)c=tongue;} }
  return c;
}
V texcol(int m,V p,V base){
  int t=mats[m].tex;
  if(t==1){ // carpet on wood floor
    float ax=fabsf(p.x),az=p.z+0.9f;
    if(ax<2.05f&&fabsf(az)<1.55f){ V red(0.20f,0.018f,0.02f),gold(0.55f,0.30f,0.05f),navy(0.02f,0.04f,0.11f);
      float e=min(2.05f-ax,1.55f-fabsf(az)); if(e<0.07f)return gold; if(e<0.2f)return navy; if(e<0.24f)return gold;
      float u=fmodf(p.x*2.2f+20,1.f)-0.5f,v=fmodf(az*2.2f+20,1.f)-0.5f; float dm=fabsf(u)+fabsf(v); if(dm<0.16f)return navy; if(dm<0.21f)return gold;
      float md=fabsf(p.x)*0.8f+fabsf(az); if(md<0.55f)return md<0.42f?navy:gold; return red; }
    float pl=floorf(p.x*3.2f); float sh=0.85f+0.3f*fabsf(sinf(pl*12.9f)); float seam=fabsf(p.x*3.2f-pl-0.5f)>0.48f?0.55f:1; return base*(sh*seam);
  }
  if(t==2){ // back wall: panels, window with night sky
    float ax=fabsf(p.x);
    for(int s=-1;s<=1;s+=2){ float x=p.x-s*2.35f,y=p.y-2.05f; float hw=0.62f;
      bool in=fabsf(x)<hw&&y>-0.72f&&(y<0.45f||x*x+(y-0.45f)*(y-0.45f)<hw*hw);
      bool fr=fabsf(x)<hw+0.09f&&y>-0.82f&&(y<0.45f||x*x+(y-0.45f)*(y-0.45f)<(hw+0.09f)*(hw+0.09f));
      if(in){ if(fabsf(x)<0.025f||fabsf(y-0.05f)<0.025f)return V(0.30f,0.15f,0.05f);
        V sky=mix(V(0.09f,0.10f,0.24f),V(0.008f,0.014f,0.05f),clampf((y+0.7f)/1.7f,0,1));
        float gx=floorf(p.x*14),gy=floorf(p.y*14); float h=fabsf(fmodf(sinf(gx*127.1f+gy*311.7f)*43758.5f,1.f)); if(h>0.965f){float fx=p.x*14-gx-0.5f,fy=p.y*14-gy-0.5f; if(fx*fx+fy*fy<0.035f)sky=V(1,1,0.9f);}
        if(s<0){float mx=x-0.2f,my=y-0.55f; if(mx*mx+my*my<0.026f&&(mx-0.08f)*(mx-0.08f)+(my-0.04f)*(my-0.04f)>0.022f)sky=V(1.6f,1.35f,0.7f);} 
        return sky; }
      if(fr)return V(0.30f,0.15f,0.05f); }
    if(p.y<0.95f){ float u=fmodf(p.x*1.6f+20,1.f); V c(0.10f,0.055f,0.03f); if(u<0.04f||u>0.96f||fabsf(p.y-0.85f)<0.02f)c=V(0.45f,0.25f,0.06f); return c; }
    if(ax<1.45f){ float u=fmodf(p.x*5+20,1.f)-0.5f,v=fmodf(p.y*5,1.f)-0.5f; float a=fabsf(u)+fabsf(v),b=max(fabsf(u),fabsf(v));
      V c(0.022f,0.085f,0.085f); if(fabsf(a-0.46f)<0.035f||fabsf(b-0.30f)<0.025f)c=V(0.13f,0.20f,0.14f); if(fabsf(ax-1.40f)<0.035f)c=V(0.55f,0.32f,0.07f); return c; }
    return base;
  }
  return base;
}
int W,H; 
V shade(V ro,V rd){
  float t=0.02f;int m=-1,w=-1;bool hit=false;
  for(int i=0;i<220;i++){V p=ro+rd*t;float h=mapf(p,&m,&w);if(h<0.0006f*(1+t)){hit=true;break;}t+=h*0.9f;if(t>18)break;}
  V bg=studio>=0?mix(V(0.20f,0.22f,0.30f),V(0.045f,0.05f,0.09f),clampf(rd.y*2.2f+0.35f,0,1)):V(0.02f,0.018f,0.03f);
  if(!hit)return bg;
  V p=ro+rd*t,n=normal(p); V col=mats[m].col; col=texcol(m,p,col);
  if(w>=0&&mats[m].tex==3)col=face(who[w],p,col);
  float occ=ao(p,n);
  V key=norm(V(0.45f,0.85f,0.65f)); float dif=max(dot(n,key),0.f); if(dif>0)dif*=shadow(p+n*0.004f,key,5.0f);
  V fill=norm(V(-0.7f,0.3f,0.6f));
  V lit=col*(V(1.0f,0.90f,0.76f)*(dif*0.95f)+V(0.42f,0.45f,0.60f)*(max(dot(n,fill),0.f)*0.55f)+mix(V(0.20f,0.15f,0.13f),V(0.36f,0.36f,0.46f),0.5f+0.5f*n.y)*(occ*1.0f));
  for(const Lamp&l:lamps){V d=l.p-p;float r2=dot(d,d);V L=norm(d);lit=lit+col*l.col*(max(dot(n,L),0.f)*l.power/(0.35f+r2));}
  V hv=norm(key-rd); lit=lit+V(1,0.95f,0.85f)*(mats[m].spec*powf(max(dot(n,hv),0.f),mats[m].gloss)*(dif>0?1:0.3f));
  float rim=powf(1-max(dot(n,rd*-1),0.f),3.f); if(mats[m].tex==3||mats[m].spec>0.1f)lit=lit+V(1.0f,0.65f,0.3f)*(rim*0.22f*occ);
  if(mats[m].tex==4)lit=col*1.4f;
  if(mats[m].tex==6)return V(9,0,9);
  if(studio>=0&&m==studio)lit=mix(lit,bg,clampf((len(V(p.x,0,p.z))-1.2f)/3.0f,0,1));
  return lit;
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); char tag[16]; V ro,ta; float fov=40;
  while(fscanf(f,"%15s",tag)==1){
    if(!strcmp(tag,"cam")){if(fscanf(f,"%f %f %f %f %f %f %f %d %d",&ro.x,&ro.y,&ro.z,&ta.x,&ta.y,&ta.z,&fov,&W,&H)!=9)return 1;}
    else if(!strcmp(tag,"mat")){Mat m;if(fscanf(f,"%f %f %f %f %f %d",&m.col.x,&m.col.y,&m.col.z,&m.spec,&m.gloss,&m.tex)!=6)return 1;mats.push_back(m);}
    else if(!strcmp(tag,"who")){Who h;if(fscanf(f,"%f %f %f %f %f %d %d %f",&h.head.x,&h.head.y,&h.head.z,&h.hr,&h.f.x,&h.mouth,&h.eyes,&h.blush)!=8)return 1; float yaw=h.f.x; h.f=V(sinf(yaw),0,cosf(yaw)); h.u=V(0,1,0); h.r=cross(h.u,h.f); who.push_back(h);}
    else if(!strcmp(tag,"lamp")){Lamp l;if(fscanf(f,"%f %f %f %f %f %f %f",&l.p.x,&l.p.y,&l.p.z,&l.col.x,&l.col.y,&l.col.z,&l.power)!=7)return 1;lamps.push_back(l);}
    else if(!strcmp(tag,"studio")){if(fscanf(f,"%d",&studio)!=1)return 1;}
    else if(!strcmp(tag,"g")){groups.push_back(G());}
    else if(!strcmp(tag,"p")){P q;if(fscanf(f,"%d %f %f %f %f %f %f %f %f %f %d %f %d",&q.t,&q.a.x,&q.a.y,&q.a.z,&q.b.x,&q.b.y,&q.b.z,&q.r,&q.r2,&q.yaw,&q.mat,&q.k,&q.who)!=13)return 1;groups.back().p.push_back(q);}
  }
  fclose(f);
  for(G&g:groups){V lo(1e9,1e9,1e9),hi(-1e9,-1e9,-1e9);for(P&q:g.p){V c;float r=bound(q,c)+q.k;lo=V(min(lo.x,c.x-r),min(lo.y,c.y-r),min(lo.z,c.z-r));hi=V(max(hi.x,c.x+r),max(hi.y,c.y+r),max(hi.z,c.z+r));}
    g.c=(lo+hi)*0.5f;g.R=0;for(P&q:g.p){V c;float r=bound(q,c)+q.k;g.R=max(g.R,len(c-g.c)+r);}}
  V fw=norm(ta-ro),rt=norm(cross(fw,V(0,1,0))),up=cross(rt,fw); float th=tanf(fov*3.14159265f/360);
  vector<unsigned char>img(W*H*3);
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
    V acc;const float off[2][2]={{0.25f,0.25f},{0.75f,0.75f}};
    for(int s=0;s<2;s++){float u=(2*(x+off[s][0])/W-1)*th*W/H,v=(1-2*(y+off[s][1])/H)*th; V c=shade(ro,norm(fw+rt*u+up*v)); 
      c=V(c.x/(1+0.18f*c.x),c.y/(1+0.18f*c.y),c.z/(1+0.18f*c.z))*1.12f; acc=acc+V(min(c.x,1.f),min(c.y,1.f),min(c.z,1.f))*0.5f;}
    float vx=(x-W/2.f)/W,vy=(y-H/2.f)/H; float vg=1-0.35f*(vx*vx+vy*vy);
    img[(y*W+x)*3]=powf(acc.x*vg,1/2.2f)*255;img[(y*W+x)*3+1]=powf(acc.y*vg,1/2.2f)*255;img[(y*W+x)*3+2]=powf(acc.z*vg,1/2.2f)*255;
  }
  FILE*o=fopen(argv[2],"wb");fprintf(o,"P6\n%d %d\n255\n",W,H);fwrite(img.data(),1,img.size(),o);fclose(o);
}
