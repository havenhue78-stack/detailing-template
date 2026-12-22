import cv2,numpy as np,sys
def cut(src,outer,inner,floor,out,seeds_bg=(),it=7):
    im=cv2.imread(src);h,w=im.shape[:2]
    m=np.full((h,w),cv2.GC_BGD,np.uint8)
    cv2.fillPoly(m,[np.array(outer)],cv2.GC_PR_FGD);cv2.fillPoly(m,[np.array(inner)],cv2.GC_FGD)
    b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(im,m,None,b,f,it,cv2.GC_INIT_WITH_MASK)
    g=((m==1)|(m==3)).astype(np.uint8)*255
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9));g=cv2.morphologyEx(cv2.morphologyEx(g,cv2.MORPH_CLOSE,k),cv2.MORPH_OPEN,k)
    g=(cv2.GaussianBlur(g,(9,9),0)>127).astype(np.uint8)*255
    g[floor:]=255
    n,l,s,_=cv2.connectedComponentsWithStats(g);g=(l==1+np.argmax(s[1:,4])).astype(np.uint8)*255
    a=cv2.GaussianBlur(cv2.erode(g,np.ones((3,3),np.uint8)),(5,5),0)
    cv2.imwrite(out,np.dstack([im,a]),[cv2.IMWRITE_WEBP_QUALITY,86])
    v=(im*(a[...,None]/255.)+np.array([60,60,220])*(1-a[...,None]/255.)).astype(np.uint8)
    return v
