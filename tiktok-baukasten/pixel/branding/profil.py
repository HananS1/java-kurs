import numpy as np
from PIL import Image, ImageDraw
S=64
def C(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
def M(): return Image.new('L',(S,S),0)
def ell(b): m=M(); ImageDraw.Draw(m).ellipse(b,fill=1); return np.array(m,bool)
def poly(p): m=M(); ImageDraw.Draw(m).polygon(p,fill=1); return np.array(m,bool)
def line(p,w): m=M(); ImageDraw.Draw(m).line(p,fill=1,width=w); return np.array(m,bool)
def sh(m,dx,dy): return np.roll(np.roll(m,dy,0),dx,1)
def edge(m): return m&~(sh(m,1,0)&sh(m,-1,0)&sh(m,0,1)&sh(m,0,-1))
def blob(img,m,col,ol,shade=2):
    col=C(col); img[m]=col; img[m&~sh(m,-shade,-shade)]=col*0.8; img[m&~sh(m,2,2)]=col+(255-col)*0.3; img[edge(m)]=C(ol)
YY,XX=np.mgrid[0:S,0:S]
img=np.zeros((S,S,3))
# background: sky -> hills -> grass (like the videos)
for i,c in enumerate(['#7FC8E0','#92D3E6','#A8DDEA','#BFE7EE']): img[i*8:(i+1)*8]=C(c)
img[32:]=C('#BFE7EE')
hill=YY>=(36+3*np.sin(XX*0.15)).astype(int); img[hill]=C('#78B096')
g=YY>=44; img[g]=C('#5DAA47'); img[g&((XX+YY)%3==0)]=C('#79BE55')
for x,y,c in((6,50,'#F6D04D'),(14,58,'#E9603E'),(52,52,'#FFFFFF'),(58,60,'#F6D04D'),(9,61,'#FFFFFF')): img[y,x]=C(c)
for cx,cy in((10,9),(50,14)):
    cm=ell((cx-5,cy-2,cx+5,cy+3))|ell((cx-1,cy-4,cx+6,cy+2)); img[cm]=255
# esophagus
blob(img,line([(36,2),(36,12),(34,18)],6),'#E7909E','#7E2E30',1)
# stomach mascot (J shape)
st=ell((14,14,54,48))|ell((10,30,40,56)); st&=~ell((-6,6,22,34))
blob(img,st,'#F08A9E','#6E2230',3)
# rugae folds
for k in range(3):
    xs=np.arange(20,50); ys=(26+k*7+1.5*np.sin(xs*0.5+k)).astype(int); m=np.zeros((S,S),bool); m[ys,xs]=True; m&=st&~edge(st)&~sh(edge(st),0,1)
    img[m]=C('#E06F86')
# face
for ex in (24,38):
    e=ell((ex-4,26,ex+4,35)); img[e]=255; img[edge(e)]=C('#2A1A14')
    img[29:33,ex-1:ex+2]=C('#2A1A14'); img[29,ex]=255
for bx in (20,42): img[37:39,bx-2:bx+2]=C('#FF6F8A')
mo=ell((26,36,36,44))&(YY>=40); img[mo]=C('#5A1622'); img[edge(ell((26,36,36,44)))&(YY>=40)]=C('#2A1A14')
img[42:44,29:33]=C('#F27A8A')
# little chili in hand-ish at side
ch=poly([(40,58),(48,50),(54,42),(58,40),(59,44),(55,52),(46,60),(40,61)]); blob(img,ch,'#E02A22','#6E1010',1)
st2=poly([(57,41),(60,35),(62,36),(60,42)]); blob(img,st2,'#3E8A2A','#1E4A14',0)
# sparkles
for x,y in((9,22),(56,26)):
    for d in(-1,0,1): img[y+d,x]=255; img[y,x+d]=255
im=Image.fromarray(np.clip(img,0,255).astype(np.uint8)).resize((1024,1024),Image.NEAREST)
im.save('Profilbild.png')
# round preview
m=Image.new('L',(1024,1024),0); ImageDraw.Draw(m).ellipse((0,0,1023,1023),fill=255)
bg=Image.new('RGB',(1024,1024),(20,20,20)); bg.paste(im,(0,0),m); bg.resize((256,256),Image.LANCZOS).save('Profil-rund-vorschau.png')
