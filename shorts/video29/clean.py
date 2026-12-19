import cv2,numpy as np,subprocess,sys
src,out=sys.argv[1],sys.argv[2]
cap=cv2.VideoCapture(src); fps=cap.get(5); W=int(cap.get(3)); H=int(cap.get(4))
p=subprocess.Popen(["ffmpeg","-nostdin","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-i",src,"-map","0:v","-map","1:a?","-c:v","libx264","-crf","12","-preset","fast","-pix_fmt","yuv420p","-c:a","aac",out],stdin=subprocess.PIPE)
x0,y0,x1,y1=110,1180,970,1325
m=np.zeros((H,W),np.uint8); cv2.rectangle(m,(x0,y0),(x1,y1),255,-1)
soft=cv2.GaussianBlur(m,(61,61),0)[...,None]/255.0; sm=cv2.resize(m,None,fx=0.25,fy=0.25)
i=0
while True:
    ok,fr=cap.read()
    if not ok: break
    t=i/fps; i+=1
    if t<2.4:
        hsv=cv2.cvtColor(fr,cv2.COLOR_BGR2HSV)
        r=(((hsv[...,0]<8)|(hsv[...,0]>172))&(hsv[...,1]>140)&(hsv[...,2]>150)).astype(np.uint8)*255
        reg=np.zeros_like(r); reg[230:760,330:930]=1; r=r*reg
        r=cv2.dilate(r,np.ones((37,37),np.uint8))
        if r.any(): fr=cv2.inpaint(fr,r,9,cv2.INPAINT_NS)
    inp=cv2.GaussianBlur(cv2.resize(cv2.inpaint(cv2.resize(fr,None,fx=0.25,fy=0.25),sm,5,cv2.INPAINT_TELEA),(W,H)),(41,41),0)
    p.stdin.write((fr*(1-soft)+inp*soft).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print("fertig",out)
