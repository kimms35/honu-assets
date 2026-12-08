"""슬라임 소품 10개를 만든다(2026-12-08 채널 주인 확정). 먼저 templates/reel-free 에서 python3 kit.py 를 돌려 slime/base.png 를 만든 뒤 실행.
결과: 이 폴더의 <소품>.png(608x416, 칸당 16px) 와 <소품>.svg(viewBox -12 -10 38 26, 슬라임 칸 좌표).
"""
import os
from PIL import Image
CELL=16; W,H=34,26; OX,OY=7,8; DX=2; DY=2
OUT=(40,44,72,255)
slime=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','reel-free','project','slime','base.png')).convert('RGBA')
LOG={}; CUR=[7]; CELLS={}
def base(ox=None):
    LOG.clear(); CUR[0]=ox or OX
    c=Image.new('RGBA',(W*CELL,H*CELL),(0,0,0,0)); c.alpha_composite(slime,(((ox or OX)+DX)*CELL,(OY+DY)*CELL)); return c
def sh(cells,d=2): return [(x+d,y) for x,y in cells]
def put(img,cells,color):
    for x,y in cells: LOG[(x-CUR[0],y-OY)]=color
    for x,y in cells:
        for i in range(CELL):
            for j in range(CELL): img.putpixel(((x+DX)*CELL+i,(y+DY)*CELL+j),color)
def prop(img,fills,n4=False):
    allc=set(c for cells,_ in fills for c in cells)
    ring=set()
    for x,y in allc:
        for dx,dy in ([(1,0),(-1,0),(0,1),(0,-1)] if n4 else [(a,b) for a in(-1,0,1) for b in(-1,0,1)]):
                n=(x+dx,y+dy)
                if n not in allc and -DX<=n[0]<W-DX and -DY<=n[1]<H-DY: ring.add(n)
    put(img,ring,OUT)
    for cells,col in fills: put(img,cells,col)
def rows(spec): return [(x,y) for y,(a,b) in spec.items() for x in range(a,b+1)]
Y=(255,204,51,255); YS=(230,160,20,255); W1=(255,250,220,255)
out={}
# 1 hard hat
im=base(); dome=rows({5:(11,14),6:(10,15),7:(9,16)}); brim=rows({8:(7,18)})
prop(im,[(sh(dome),Y),(sh(brim),YS),(sh([(11,6),(12,6)]),W1),(sh([(12,5),(13,5),(12,7),(13,7)]),YS)]); out['hat']=im; CELLS['hat']=dict(LOG)
# 2 glasses
im=base(); F=(190,72,60,255); LENS=(225,245,255,255)
def box(x0,x1,y0,y1): return [(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]
eyes=[(x,y) for x in (11,12,17,18) for y in range(14,18)]
Lb=box(10,13,13,18); Rb=box(16,19,13,18)
edge=lambda b:[c for c in b if c[0] in(min(a for a,_ in b),max(a for a,_ in b)) or c[1] in(13,18)]
put(im,[c for c in Lb+Rb if c not in eyes],LENS); put(im,edge(Lb)+edge(Rb)+[(14,15),(15,15),(9,15),(8,15),(20,15),(21,15)],F); out['glasses']=im; CELLS['glasses']=dict(LOG)
# 3 magnifier
im=base(); import math
cx,cy,r=25.0,14.0,2.6
disk=[(x,y) for x in range(21,29) for y in range(10,19) if (x-cx)**2+(y-cy)**2<=r*r]
rim=[(x,y) for x in range(21,29) for y in range(10,19) if r*r<(x-cx)**2+(y-cy)**2<=(r+1.1)**2]
handle=[(23,18),(22,19),(21,20)]
put(im,rim,OUT); put(im,disk,(215,245,255,255)); put(im,[(24,13)],(255,255,255,255)); prop(im,[(handle,(160,95,45,255))]); put(im,rim,(90,96,120,255)); out['magnifier']=im; CELLS['magnifier']=dict(LOG)
# 4 warning sign
im=base(10); tri=rows({3:(4,4),4:(3,5),5:(3,5),6:(2,6),7:(2,6),8:(1,7),9:(1,7),10:(0,8)}); post=[(4,y) for y in range(11,22)]
prop(im,[(post,(150,150,165,255)),(tri,Y)]); put(im,[(4,5),(4,6),(4,7),(4,9)],OUT); out['sign']=im; CELLS['sign']=dict(LOG)
# 5 megaphone
im=base(); cone=rows({}) 
cone=[(23,y) for y in range(13,16)]+[(24,y) for y in range(13,16)]+[(25,y) for y in range(12,17)]+[(26,y) for y in range(11,18)]
rim=[(27,y) for y in range(11,18)]
prop(im,[(cone,(240,85,70,255)),(rim,(255,170,160,255)),([(22,14)],(70,70,90,255))])
put(im,[(29,9),(29,12),(29,16),(29,19)],OUT); out['megaphone']=im; CELLS['megaphone']=dict(LOG)

# 6 laptop
im=base(); scr=[(x,y) for x in range(24,29) for y in range(11,16)]; kb=rows({16:(22,29)})
prop(im,[(scr,(110,190,250,255)),(kb,(200,200,212,255)),([(25,12),(26,12),(25,14),(26,14),(27,14)],(255,255,255,255)),([(27,12)],(255,204,51,255))]); out['laptop']=im; CELLS['laptop']=dict(LOG)
# 7 clipboard
im=base(); board=[(x,y) for x in range(23,29) for y in range(11,20)]; paper=[(x,y) for x in range(24,28) for y in range(12,19)]
G=(80,190,110,255); L=(170,170,185,255)
prop(im,[(board,(190,130,70,255)),(paper,(255,255,255,255)),([(25,10),(26,10),(25,11),(26,11)],(150,150,165,255)),
 ([(24,13),(24,15),(24,17)],G),([(25,13),(26,13),(27,13),(25,15),(26,15),(27,15),(25,17),(26,17)],L)]); out['clipboard']=im; CELLS['clipboard']=dict(LOG)
# 8 light bulb (tips)
im=base(); GLB=(255,224,90,255); GLW=(255,248,200,255)
glass=rows({1:(14,15),2:(13,16),3:(13,16),4:(13,16),5:(14,15)}); cap=rows({6:(14,15)})
prop(im,[(glass,GLB),(cap,(160,160,175,255)),([(14,2),(14,3)],GLW)])
put(im,[(11,1),(18,1),(11,4),(18,4),(14,-1) if False else (15,0)],(255,204,51,255)); out['bulb']=im; CELLS['bulb']=dict(LOG)
# 9 trophy
im=base(); GD=(255,204,51,255); GS=(225,160,20,255)
cup=rows({11:(23,28),12:(23,28),13:(24,27),14:(25,26)}); stem=rows({15:(25,26)}); bs=rows({16:(24,27),17:(23,28)})
prop(im,[(cup,GD),(stem,GS),(bs,(150,100,50,255)),([(22,12),(29,12)],GD),([(24,11),(24,12)],(255,245,190,255))],n4=True); out['trophy']=im; CELLS['trophy']=dict(LOG)
# 10 hourglass
im=base(); WD=(150,95,45,255); GL=(220,240,255,255); SD=(255,204,51,255)
bars=rows({10:(23,28),18:(23,28)}); glass=rows({11:(24,27),12:(24,27),13:(25,26),14:(25,26),15:(25,26),16:(24,27),17:(24,27)})
prop(im,[(bars,WD),(glass,GL),([(24,12),(25,12),(26,12),(27,12),(25,13),(26,13)],SD),([(25,15)],SD),([(24,17),(25,17),(26,17),(27,17),(25,16),(26,16)],SD)],n4=True); out['hourglass']=im; CELLS['hourglass']=dict(LOG)



import json,os
X0,Y0,XW,YH=-12,-10,38,26
OUTD=os.path.dirname(os.path.abspath(__file__)); os.makedirs(OUTD,exist_ok=True)
for k,cells in CELLS.items():
    assert all(X0<=x<X0+XW and Y0<=y<Y0+YH for x,y in cells), k
    im=Image.new('RGBA',(XW*CELL,YH*CELL),(0,0,0,0))
    for (x,y),c in cells.items():
        for i in range(CELL):
            for j in range(CELL): im.putpixel(((x-X0)*CELL+i,(y-Y0)*CELL+j),c)
    im.save(os.path.join(OUTD,f'{k}.png'))
    rects=''.join(f'<rect x="{x}" y="{y}" width="1" height="1" fill="#{c[0]:02X}{c[1]:02X}{c[2]:02X}"/>' for (x,y),c in sorted(cells.items(),key=lambda t:(t[0][1],t[0][0])))
    open(os.path.join(OUTD,f'{k}.svg'),'w').write(f'<svg class="px prop" xmlns="http://www.w3.org/2000/svg" viewBox="{X0} {Y0} {XW} {YH}" shape-rendering="crispEdges">{rects}</svg>')
print('exported',len(CELLS))
