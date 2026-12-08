#!/usr/bin/env python3
"""Render actual production pages through full-area native pages, including pairing branches."""
from pathlib import Path
import subprocess,tempfile
ROOT=Path(__file__).resolve().parents[2]
s=(ROOT/'examples/companion_radio/ui-new/UITask.cpp').read_text()
def block(marker):
 a=s.index(marker);i=s.index('{',a);j=i+1;depth=1
 while depth:depth+=(s[j]=='{')-(s[j]=='}');j+=1
 return s[a:j]
code=r'''
#ifndef LORAGOTCHI_SPECIES_EDITION
#define LORAGOTCHI_SPECIES_EDITION 0
#endif
#ifndef LORAGOTCHI_AIR_EDITION
#define LORAGOTCHI_AIR_EDITION 0
#endif
#ifndef LORAGOTCHI_LAND_EDITION
#define LORAGOTCHI_LAND_EDITION 0
#endif
#ifndef LORAGOTCHI_ANIMAL_EDITION
#define LORAGOTCHI_ANIMAL_EDITION (LORAGOTCHI_AIR_EDITION || LORAGOTCHI_LAND_EDITION)
#endif
#include <cassert>
#include <cstdio>
#include <vector>
#include <string>
#include "examples/companion_radio/ui-new/LoRaFishLayout.h"
using std::min;using std::max;
template<class T>T constrain(T v,T a,T b){return std::max(a,std::min(v,b));}
ColorVal UIColor::primary_txt=1,UIColor::secondary_txt=2;
static unsigned long now=5000;static unsigned long millis(){return now;}
struct UITask {bool connected=false,gps=false;bool hasConnection(){return connected;}bool getGPSState(){return gps;}};
struct {uint32_t pin=0;uint32_t getBLEPin(){return pin;}}the_mesh;
struct {uint32_t ageMinutes=0xffffffff,rfEvents=0xffffffff,messages=0xffffffff,txAcks=0xffffffff;uint8_t happiness=100;}fish;
static uint16_t loRaFishGeneration=65535;
static uint16_t battery=4200;static uint16_t loRaFishDisplayBattery(UITask*){return battery;}
#include "examples/companion_radio/ui-new/LoRaFishBattery.h"
static bool loRaFishColorDisplay=false;
static bool clockValid=true;
static bool loRaFishClock(char*t,size_t tn,char*d,size_t dn){snprintf(t,tn,"23:59");snprintf(d,dn,"2026-11-07");return clockValid;}
static uint32_t lorafish_rf_sample_seq=0,loRaFishRfSeenSeq=0,lorafish_last_rf_ms=0;
static float lorafish_last_rssi=-127,lorafish_last_snr=-20;
static int8_t loRaFishRfHistory[48]={};static uint8_t loRaFishRfHistoryCount=0;
#include "examples/companion_radio/LoRaFishRfStats.h"
static LoRaFishRfStats::Window lorafish_rf_stats;
struct LocationProvider{
 bool valid=false;bool isValid(){return valid;}long satellitesCount(){return 99;}
 long getLatitude(){return -90000000;}long getLongitude(){return -180000000;}
}location;
struct {LocationProvider*current=nullptr;LocationProvider*getLocationProvider(){return current;}}sensors;
class Recorder:public DisplayDriver {
 int x=0,y=0,size=1;struct Box{int x,y,w,h;};std::vector<Box>boxes;
public:
 struct Shape{int x,y,w,h;bool outline;};std::vector<Shape> shapes;
 std::vector<std::string>printed;
 Recorder(int w,int h):DisplayDriver(w,h){}
 bool isOn()override{return true;}void turnOn()override{}void turnOff()override{}
 void clear()override{}void startFrame(ColorVal)override{}void endFrame()override{}
 void setTextSize(int s)override{size=s;}void setColor(ColorVal)override{}
 void setCursor(int a,int b)override{x=a;y=b;}uint16_t getTextWidth(const char*s)override{return strlen(s)*6*size;}
 void print(const char*s)override{
  if(!*s)return;int w=getTextWidth(s),h=8*size;
  assert(x>=0&&y>=0&&x+w<=width()&&y+h<=height());
  for(auto b:boxes)if(x<b.x+b.w&&x+w>b.x&&y<b.y+b.h&&y+h>b.y){fprintf(stderr,"overlap %s at %d,%d",s,x,y);abort();}
  boxes.push_back({x,y,w,h});printed.emplace_back(s);x+=w;
 }
 void fillRect(int x,int y,int w,int h)override{assert(x>=0&&y>=0&&x+w<=width()&&y+h<=height());shapes.push_back({x,y,w,h,false});}
 void drawRect(int x,int y,int w,int h)override{shapes.push_back({x,y,w,h,true});}
 void drawXbm(int,int,const uint8_t*,int,int)override{}
 bool has(const char*s){return std::find(printed.begin(),printed.end(),s)!=printed.end();}
};
'''
code+=block('static int loRaFishBatteryPercent(')+chr(10)+'static LoRaFishBattery::Tracker loRaFishBatteryTracker;'+chr(10)+block('static void drawLoRaFishBatteryLeft(')+chr(10)
code+=block('static void drawLoRaFishHeader(')+chr(10)
for name in ['tdeckPanel','tdeckPage','tdeckText','tdeckFooter','drawLoRaFishStats','drawLoRaFishClockPage','drawLoRaFishPairing']:
 code+=block('static void '+name+'(')+chr(10)
code+=r'''
int main(){
 UITask task;
 for(bool connected:{false,true}){
 task.connected=connected;
 Recorder stats(320,240); LoRaFishLayout::Region sr(stats,0,0,320,240); drawLoRaFishStats(sr,&task);
 for(auto label:{"RF EVENTS","MESSAGES","ACKS","BLE","1:NEXT   2:BACK"})assert(stats.has(label));
 for(bool valid:{false,true}){clockValid=valid;Recorder clock(320,240);LoRaFishLayout::Region cr(clock,0,0,320,240);drawLoRaFishClockPage(cr,&task);assert(clock.has("23:59"));assert(clock.has("1:NEXT   2:BACK"));}
 for(uint32_t pin:{0u,123456u}){the_mesh.pin=pin;Recorder pairing(320,240);LoRaFishLayout::Region pr(pairing,0,0,320,240);drawLoRaFishPairing(pr);assert(pairing.has(pin?"123456":"No PIN configured"));assert(pairing.has("ENTER: next"));}
 }
 puts("PASS T-Deck themed stats, clock and PIN: native bounds, text overlap and required labels");
}
'''
assert 'LoRaFishLayout::Region nativePage(display,0,0,w,h);' in s
assert 'loRaFishPage == LORAFISH_DX_CONTACT_PAGE))' in s
with tempfile.TemporaryDirectory() as t:
 p=Path(t);(p/'test.cpp').write_text(code)
 subprocess.run(['g++','-std=c++17','-DLORAGOTCHI_NATIVE_UI=1','-DLILYGO_TDECK','-DLORAFISH_TDECK_PIXEL_ART','-I'+str(ROOT),'-I'+str(ROOT/'src'),str(p/'test.cpp'),'-o',str(p/'test')],check=True)
 subprocess.run([str(p/'test')],check=True)
