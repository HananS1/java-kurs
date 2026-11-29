import cv2,numpy as np,subprocess,sys,json
src,out,boxes=sys.argv[1],sys.argv[2],json.loads(sys.argv[3])   # [[t0,t1,x,y,w,h],...]
cap=cv2.VideoCapture(src); W=int(cap.get(3)); H=int(cap.get(4)); fps=cap.get(5)
p=subprocess.Popen(["ffmpeg","-nostdin","-loglevel","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-i",src,"-map","0:v","-map","1:a?","-c:v","libx264","-crf","10","-preset","fast","-pix_fmt","yuv420p","-c:a","copy",out],stdin=subprocess.PIPE)
f=0
while True:
    ok,fr=cap.read()
    if not ok: break
    t=f/fps; m=np.zeros((H,W),np.uint8)
    for t0,t1,x,y,w,h in boxes:
        if t0<=t<=t1:
            g=cv2.cvtColor(fr[y:y+h,x:x+w],cv2.COLOR_BGR2GRAY)
            m[y:y+h,x:x+w]=cv2.dilate(((g>185)|(g<35)).astype(np.uint8),np.ones((9,9),np.uint8))*255
    if m.any():
        fr=cv2.inpaint(fr,m,6,cv2.INPAINT_TELEA)
        s=cv2.GaussianBlur(m,(21,21),0)[...,None]/255.0
        fr=(fr*(1-s)+cv2.GaussianBlur(fr,(31,31),0)*s).astype(np.uint8)
    p.stdin.write(fr.tobytes()); f+=1
p.stdin.close(); p.wait(); print("fertig",out)
