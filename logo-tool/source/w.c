// Runs the firmware's own startup animation in the browser
#include <string.h>
#include "osd/osd_logo_anim.h"
#include "osd/osd_ouch.h"
void *memset(void*d,int c,size_t n){char*p=d;while(n--)*p++=c;return d;}
void *memcpy(void*d,const void*s,size_t n){char*p=d;const char*q=s;while(n--)*p++=*q++;return d;}
int memcmp(const void*a,const void*b,size_t n){const unsigned char*p=a,*q=b;for(;n--;p++,q++)if(*p!=*q)return *p-*q;return 0;}
size_t strlen(const char*s){size_t n=0;while(s[n])n++;return n;}
static uint8_t font[256*54], cells[13*30];
static bool rd(uint8_t c,uint8_t*p){memcpy(p,font+c*54,54);return true;}
static void put(int x,int y,uint8_t c){if(x>=0&&y>=0&&x<30&&y<13)cells[y*30+x]=c;}
static void text(int x,int y,const char*s){while(*s)put(x++,y,*s++);}
uint8_t *fontAt(void){return font;}
uint8_t *cellsAt(void){return cells;}
void readFont(void){logoAnimReadFont(rd);}
int isDysney(void){return logoAnimIsDysney();}
void frame(int mode,int t){
  logoAnimBegin(mode,30,13,3,1,t);while(!logoAnimStep()){}
  for(int r=0;r<13;r++)for(int c=0;c<30;c++)cells[r*30+c]=logoAnimCell(r,c);
  if(mode==1&&t>=LOGO_ANIM_END_MS){static const char T[]="TRICKY OS V1.3";
    text(1,5,"THE");if(!logoAnimIsDysney())text(16,5,"BY DYSNEY.FPV");
    int n=(t-LOGO_ANIM_END_MS)/60;for(int i=0;i<n&&T[i];i++)if(T[i]!=' ')ouchDrawGlyph(2,1+2*i,6,T[i],put);}
}
char *strncpy(char*d,const char*s,size_t n){size_t i=0;for(;i<n&&s[i];i++)d[i]=s[i];for(;i<n;i++)d[i]=0;return d;}
