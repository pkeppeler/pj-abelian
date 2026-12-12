import sys, numpy as np
from PIL import Image
pal = np.array([
    [0x26,0x21,0x5C],  # 0: deep indigo
    [0xD8,0x5A,0x30],  # 1: coral
    [0x1D,0x9E,0x75],  # 2: teal
    [0xFA,0xEE,0xDA],  # 3: cream
], dtype=np.uint8)
def load(w,h): return np.fromfile(f"out/id_{w}x{h}.raw", dtype=np.uint8).reshape(h,w)
def img(a, scale): return Image.fromarray(pal[a]).resize((a.shape[1]*scale, a.shape[0]*scale), Image.NEAREST)
img(load(256,256),3).save("out/Sandpile identity 256x256.png")
img(load(300,500),2).save("out/Sandpile identity 300x500.png")
# gallery: 64, 128, 256 each scaled to 384px
tiles = [img(load(n,n), 384//n) for n in (64,128,256)]
gap=16; W=sum(t.width for t in tiles)+gap*4; H=384+gap*2
g = Image.new("RGB",(W,H),(255,255,255)); x=gap
for t in tiles: g.paste(t,(x,gap)); x+=t.width+gap
g.save("out/Sandpile identity sizes.png")
print("ok")
