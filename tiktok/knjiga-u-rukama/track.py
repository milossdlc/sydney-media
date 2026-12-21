import cv2, numpy as np, glob, json
cov=cv2.imread('/home/claude/portfolio-books/knjige/milica/sydney-jacobson/the-marrow-order/01-devotion/kdp/devotion-ebook-cover-v3-1600x2560.jpg')
cs=cv2.resize(cov,(800,1280),interpolation=cv2.INTER_AREA)
sift=cv2.SIFT_create(4000)
gc=cv2.cvtColor(cs,cv2.COLOR_BGR2GRAY)
kc,dc=sift.detectAndCompute(gc,None)
fl=cv2.FlannBasedMatcher(dict(algorithm=1,trees=5),dict(checks=64))
quad=np.float32([[0,0],[800,0],[800,1280],[0,1280]]).reshape(-1,1,2)
out=[]
for f in sorted(glob.glob('fr/*.png')):
    im=cv2.imread(f); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    g[:520]=0  # skip overlay text area
    kf,df=sift.detectAndCompute(g,None)
    m=fl.knnMatch(dc,df,k=2)
    good=[a for a,b in m if a.distance<0.75*b.distance]
    src=np.float32([kc[a.queryIdx].pt for a in good]).reshape(-1,1,2)
    dst=np.float32([kf[a.trainIdx].pt for a in good]).reshape(-1,1,2)
    H,mask=cv2.findHomography(src,dst,cv2.RANSAC,4.0)
    q=cv2.perspectiveTransform(quad,H).reshape(-1).tolist()
    out.append(dict(f=f,n=len(good),inl=int(mask.sum()),q=q))
    print(f,len(good),int(mask.sum()),[round(v) for v in q],flush=True)
json.dump(out,open('track.json','w'))
