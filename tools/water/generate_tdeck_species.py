from PIL import Image
import numpy as np
from scipy.ndimage import label, distance_transform_edt
from pathlib import Path
import re, sys
root=Path(__file__).resolve().parents[2]; ui=root/'examples/companion_radio/ui-new'; W,H=48,40
im=Image.open(sys.argv[1])
# Use connected components rather than uniform rows (art crosses row boundaries).
a=np.array(im); labels,n=label(a[:,:,3]>110); components=[]
for i in range(1,n+1):
 yy,xx=np.where(labels==i)
 if len(xx)>4000: components.append((xx.mean(),yy.mean(),i,(xx.min(),yy.min(),xx.max()+1,yy.max()+1)))
print([(round(x),round(y),b) for x,y,i,b in components]); assert len(components)==16
frames=[]
for row in range(4):
 group=sorted(sorted(components,key=lambda c:c[1])[row*4:row*4+4],key=lambda c:c[0]); boxes=[c[3] for c in group]; mw=max(b[2]-b[0] for b in boxes); mh=max(b[3]-b[1] for b in boxes); scale=min(46/mw,38/mh)
 fs=[]
 for x,y,i,b in group:
  crop=a[b[1]:b[3],b[0]:b[2]].copy(); crop[:,:,3]=np.where(labels[b[1]:b[3],b[0]:b[2]]==i,crop[:,:,3],0); pic=Image.fromarray(crop).resize((round(crop.shape[1]*scale),round(crop.shape[0]*scale)),Image.Resampling.LANCZOS); canvas=Image.new('RGBA',(W,H)); canvas.paste(pic,(W-1-pic.width,(H-pic.height)//2)); p=np.array(canvas).astype(int); rgb=((p[:,:,0]>>3)<<11)|((p[:,:,1]>>2)<<5)|(p[:,:,2]>>3); rgb[p[:,:,3]<110]=0; rgb[(p[:,:,3]>=110)&(rgb==0)]=1; fs.append(rgb)
 frames.append(fs)
# Remaining registry animals: shade their existing semantic silhouettes offline.
text=(ui/'LoRaFishWaterArt.h').read_text(); vals=[int(x,16) for x in re.findall(r'0x([0-9a-fA-F]{2})',text)]; assert len(vals)==14*2*192
sh=[]
for sp in range(2,15):
 fs=[]
 for phase in range(2):
  v=vals[((sp-1)*2+phase)*192:((sp-1)*2+phase+1)*192]; roles=np.array([(b>>(2*k))&3 for b in v for k in range(4)],dtype=np.uint8).reshape(24,32); roles=np.array(Image.fromarray(roles).resize((48,36),Image.Resampling.NEAREST)); roles=np.pad(roles,((2,2),(0,0))); dist=distance_transform_edt(roles>0); yy,xx=np.indices(roles.shape); light=np.clip(75+dist*17+(20-yy)*2,45,240).astype(int); light[roles==3]=35; packed=(roles.astype(int)<<8)|light; packed[roles==0]=0; fs.append(packed)
 sh.append(fs)
def arr(name, data):
 return 'static const uint16_t '+name+' PROGMEM = {\n'+',\n'.join('{'+','.join('0x%04x'%v for v in f.ravel())+'}' for f in data)+'\n};\n'
# flattened frame arrays with explicit dimensions
out='#pragma once\n#include <stdint.h>\n#include <pgmspace.h>\nnamespace TDeckSpeciesArt {\n'
out+=arr('painted[16][1920]',[f for fs in frames for f in fs]); out+=arr('relief[26][1920]',[f for fs in sh for f in fs]); out+='}\n'; (ui/'LoRaFishTDeckSpeciesArt.h').write_text(out)
