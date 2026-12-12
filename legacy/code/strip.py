import numpy as np
from PIL import Image, ImageDraw, ImageFont
pal=np.array([[0x26,0x21,0x5C],[0xD8,0x5A,0x30],[0x1D,0x9E,0x75],[0xFA,0xEE,0xDA]],dtype=np.uint8)
W=100; hs=[100,116,126,134,136,138,140,170]; S=2; gap=24; top=20; lab=44
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",20)
except Exception: font=ImageFont.load_default()
maxh=max(hs)*S
tiles=[Image.fromarray(pal[np.fromfile(f"sweepdata/w{W}_h{h}.raw",dtype=np.uint8).reshape(h,W)]).resize((W*S,h*S),Image.NEAREST) for h in hs]
out=Image.new("RGB",(len(hs)*(W*S+gap)+gap, top+maxh+lab),(255,255,255)); d=ImageDraw.Draw(out); x=gap
for h,t in zip(hs,tiles):
    y=top+(maxh-t.height)//2; out.paste(t,(x,y))
    s=f"H/W = {h/W:.2f}"; tw=d.textlength(s,font=font); d.text((x+(W*S-tw)/2, top+maxh+12), s, fill=(60,60,60), font=font)
    x+=W*S+gap
out.save("out/Sandpile identity square to band.png"); print(out.size)
