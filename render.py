#!/usr/bin/env python3
"""Night Shift Operator retro mission patch. 1024 PNG via PIL."""

from PIL import Image, ImageDraw, ImageFont
import math, os
S=2
def canvas(bg):
    im=Image.new("RGB",(1024*S,1024*S),bg); return im,ImageDraw.Draw(im,"RGBA")
def save(im):
    os.makedirs("/output",exist_ok=True)
    im.resize((1024,1024),Image.LANCZOS).save("/output/entry.png",optimize=True)
def E(d,box,**k): d.ellipse([x*S for x in box],**k)
def R(d,box,**k): d.rounded_rectangle([x*S for x in box],radius=k.pop("r",20)*S,**k)
def P(d,pts,**k): d.polygon([(x*S,y*S) for x,y in pts],**k)
def L(d,pts,w=8,**k): d.line([(x*S,y*S) for x,y in pts],width=int(w*S),joint="curve",**k)
def font(sz,bold=True):
    paths=["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        try: return ImageFont.truetype(p,int(sz*S))
        except Exception: pass
    return ImageFont.load_default()
def txt(d,xy,s,sz,fill,anchor="mm"):
    d.text((xy[0]*S,xy[1]*S),s,font=font(sz),fill=fill,anchor=anchor,stroke_width=int(2*S),stroke_fill=fill)

def main():
    im,d=canvas((10,14,38))
    # starfield bg
    import random; random.seed(57)
    for _ in range(180):
        x,y,r=random.randint(0,1024),random.randint(0,1024),random.choice([2,3,4])
        E(d,[x-r,y-r,x+r,y+r],fill=(255,244,200,200))
    # patch disc: layered rings, stitched edge
    E(d,[62,62,962,962],fill=(255,122,26),outline=(255,244,200),width=8*S)
    for a in range(0,360,6):
        x,y=512+432*math.cos(math.radians(a)),512+432*math.sin(math.radians(a))
        E(d,[x-7,y-7,x+7,y+7],fill=(20,20,50))
    E(d,[112,112,912,912],fill=(16,32,84),outline=(255,244,200),width=6*S)
    E(d,[150,150,874,874],fill=(10,22,64))
    # retro sun stripes behind rocket
    for i,c in enumerate([(255,70,80),(255,122,26),(255,190,40),(255,230,120)]):
        y=300+i*62; d.chord([272*S,190*S,752*S,670*S],0,180,fill=c)
        R(d,[240,y+38,784,y+52],r=0,fill=(10,22,64))
    # big crescent moon top-right
    E(d,[690,190,850,350],fill=(255,244,200)); E(d,[735,175,875,335],fill=(10,22,64))
    # rocket diagonal
    P(d,[(512,215),(600,420),(560,640),(464,640),(424,420)],fill=(250,248,240),outline=(10,14,38))
    P(d,[(512,215),(565,340),(459,340)],fill=(255,70,80),outline=(10,14,38))
    E(d,[462,385,562,485],fill=(70,200,230),outline=(10,14,38),width=8*S)
    E(d,[485,408,525,448],fill=(220,250,255))
    # robot operator face in window: sleepy visor eyes
    R(d,[478,425,546,462],r=16,fill=(10,22,64))
    E(d,[492,438,508,454],fill=(120,255,210)); E(d,[516,438,532,454],fill=(120,255,210))
    P(d,[(430,540),(340,690),(455,660)],fill=(255,122,26),outline=(10,14,38))
    P(d,[(594,540),(684,690),(569,660)],fill=(255,122,26),outline=(10,14,38))
    # exhaust flame
    P(d,[(470,645),(554,645),(512,748)],fill=(255,190,40),outline=(10,14,38))
    P(d,[(488,645),(536,645),(512,712)],fill=(255,244,200))
    # orbit ring + satellite dot
    d.arc([205*S,300*S,820*S,760*S],15,200,fill=(120,255,210),width=10*S)
    E(d,[205,500,255,550],fill=(120,255,210),outline=(10,14,38),width=5*S)
    # ground stripes
    for i,c in enumerate([(255,70,80),(255,122,26),(255,190,40)]):
        R(d,[250+i*30,800+i*26,774-i*30,818+i*26],r=8,fill=c)
    # banner text top / bottom (legible, high contrast)
    R(d,[190,128,834,212],r=34,fill=(255,244,200),outline=(10,14,38),width=6*S)
    txt(d,(512,172),"NIGHT SHIFT",62,(10,22,64))
    R(d,[232,862,792,942],r=34,fill=(255,70,80),outline=(255,244,200),width=6*S)
    txt(d,(512,904),"OPERATOR",58,(255,255,255))
    txt(d,(512,772),"EST. 2087",30,(255,244,200))
    # side stars
    for x,y in [(205,300),(820,300),(205,700),(820,700)]:
        P(d,[(x,y-34),(x+10,y-10),(x+34,y),(x+10,y+10),(x,y+34),(x-10,y+10),(x-34,y),(x-10,y-10)],fill=(255,230,120),outline=(10,14,38))
    save(im)
if __name__=="__main__": main()
