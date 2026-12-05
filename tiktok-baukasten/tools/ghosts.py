import numpy as np,json
from PIL import Image
FIG={'TOTENGRAEBER':('figs/totengraeber.jpg',[120,265,300,295],[256,319],13),
 'HOFNARR':('figs/hofnarr.jpg',[40,30,400,610],[304,111],22),
 'KAMINKEHRER':('figs/kaminkehrer.jpg',[110,215,270,345],[188,261],13),
 'LANDSKNECHT':('figs/landsknecht.jpg',[235,50,260,630],[360,111],22),
 'GERBER':('figs/gerber.jpg',[105,175,200,255],[175,220],11),
 'HAUSIERER':('figs/hausierer.jpg',[40,20,330,610],[221,99],22),
 'PESTARZT':('pest_cut.png',None,[399,119],30)}
meta={}
for k,(src,crop,head,hr) in FIG.items():
    im=Image.open(src).convert('RGBA')
    if crop is None: crop=[0,0,im.width,im.height]
    x,y,w,h=crop;im=im.crop((x,y,x+w,y+h));S=max(1,700/h);W2,H2=round(w*S),round(h*S);im=im.resize((W2,H2),Image.LANCZOS)
    a=np.asarray(im).astype(float);l=a[...,0]*.3+a[...,1]*.59+a[...,2]*.11
    al=np.clip((172-l)/95,0,1)**1.1
    hx=(head[0]-x)*S;hy=(head[1]-y)*S
    if k=='PESTARZT': m=a[...,3]/255
    else:
        yy,xx=np.mgrid[0:H2,0:W2];ex=(xx-hx)/(min(W2,H2*0.62)*0.48);ey=(yy-H2*0.53)/(H2*0.52);m=np.clip((1-np.sqrt(ex*ex+ey*ey))/0.28,0,1)*0.9
    yy=np.linspace(0,1,H2)[:,None]*np.ones((1,W2))
    out=np.dstack([232-20*yy,222-14*yy,206+10*yy,255*al*m]).astype(np.uint8)
    Image.fromarray(out,'RGBA').save(f'figs/g_{k}.png')
    meta[k]={'hx':hx,'hy':hy,'hr':hr*S,'w':W2,'h':H2}
json.dump(meta,open('figs/ghosts.json','w'));print(meta)
