import cv2, numpy as np, json, sys
cov=cv2.imread('/home/claude/portfolio-books/knjige/milica/sydney-jacobson/the-marrow-order/01-devotion/kdp/devotion-ebook-cover-v3-1600x2560.jpg')
cs=cv2.resize(cov,(800,1280),interpolation=cv2.INTER_AREA)
T=json.load(open('track.json'))
Q=np.array([t['q'] for t in T]).reshape(-1,4,2)
# temporal smoothing of corners
k=11; Qs=Q.copy()
for i in range(len(Q)):
    a=max(0,i-k//2); b=min(len(Q),i+k//2+1); Qs[i]=Q[a:b].mean(0)
src=np.float32([[0,0],[800,0],[800,1280],[0,1280]])
def skin(im):
    y=cv2.cvtColor(im,cv2.COLOR_BGR2YCrCb)
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    m=cv2.inRange(y,(55,133,77),(255,173,127))
    # exclude strongly saturated reds (lantern/roses)
    m&=cv2.inRange(hsv,(0,25,0),(30,200,255))|cv2.inRange(hsv,(165,25,0),(180,170,255))
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    m=cv2.dilate(m,np.ones((9,9),np.uint8))
    return m
def comp(i,im,debug=False):
    H=cv2.getPerspectiveTransform(src,np.float32(Qs[i]))
    w=cv2.warpPerspective(cs,H,(im.shape[1],im.shape[0]),flags=cv2.INTER_LINEAR)
    m=cv2.warpPerspective(np.full((1280,800),255,np.uint8),H,(im.shape[1],im.shape[0]))
    m=cv2.erode(m,np.ones((3,3),np.uint8))
    band=np.full((1280,800),255,np.uint8); band[:int(0.35*1280),:]=0; band[int(0.35*1280):int(0.72*1280),170:630]=0
    bw=cv2.warpPerspective(band,H,(im.shape[1],im.shape[0]))
    m=cv2.subtract(m,cv2.bitwise_and(skin(im),bw))
    m=cv2.GaussianBlur(m,(7,7),0)
    # match brightness of the scene: blend cover with frame lighting (low-freq)
    a=(m.astype(np.float32)/255)[...,None]
    fl=cv2.GaussianBlur(im,(0,0),25).astype(np.float32); cl=cv2.GaussianBlur(w,(0,0),25).astype(np.float32)+1
    gain=np.clip(fl/cl,0.5,1.4)
    w2=np.clip(w.astype(np.float32)*(0.55*gain+0.45),0,255)
    o=(im*(1-a)+w2*a).astype(np.uint8)
    if debug: cv2.polylines(o,[np.int32(Qs[i])],True,(0,255,0),2)
    return o
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):
        im=cv2.imread(T[i]['f']); cv2.imwrite(f't{i}.jpg',cv2.resize(comp(i,im),(540,960)))
