import cv2,numpy as np,subprocess,sys
src,out,x0,y0,x1,y1=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:7])
cap=cv2.VideoCapture(src); fps=cap.get(5); W=int(cap.get(3)); H=int(cap.get(4))
p=subprocess.Popen(["ffmpeg","-nostdin","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-i",src,"-map","0:v","-map","1:a?","-c:v","libx264","-crf","10","-preset","fast","-pix_fmt","yuv420p","-c:a","copy",out],stdin=subprocess.PIPE)
m=np.zeros((H,W),np.uint8); cv2.rectangle(m,(x0,y0),(x1,y1),255,-1)
soft=cv2.GaussianBlur(m,(61,61),0)[...,None]/255.0; sm=cv2.resize(m,None,fx=0.25,fy=0.25)
while True:
    ok,fr=cap.read()
    if not ok: break
    inp=cv2.GaussianBlur(cv2.resize(cv2.inpaint(cv2.resize(fr,None,fx=0.25,fy=0.25),sm,5,cv2.INPAINT_TELEA),(W,H)),(41,41),0)
    p.stdin.write((fr*(1-soft)+inp*soft).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print("fertig",out)
