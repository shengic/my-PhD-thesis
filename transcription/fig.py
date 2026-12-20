#!/usr/bin/env python3
"""fig.py v0.2 — crop a figure/table region from a scanned half-page and correct scan distortion.
Usage: python3 fig.py <half.png> x0 y0 x1 y1 <out.png> [--noskew] [--aspect W:H]
  x0..y1 are fractions (0-1) of the half-page image.
Steps: crop -> deskew (dominant line angle via Hough, clipped to +-8 deg) -> optional aspect fix ->
       grayscale, background flatten (divide by large blur), autocontrast -> white border.
"""
import sys, cv2, numpy as np

def deskew_angle(gray):
    edges=cv2.Canny(gray,50,150)
    lines=cv2.HoughLinesP(edges,1,np.pi/360,threshold=80,minLineLength=max(40,gray.shape[1]//8),maxLineGap=5)
    if lines is None: return 0.0
    angs=[]
    for x1,y1,x2,y2 in lines.reshape(-1,4):
        a=np.degrees(np.arctan2(y2-y1,x2-x1))
        a=((a+45)%90)-45   # fold to [-45,45): near-horizontal and near-vertical both -> ~0
        if abs(a)<8: angs.append(a)
    return float(np.median(angs)) if angs else 0.0

def main():
    src,x0,y0,x1,y1,out=sys.argv[1:7]; x0,y0,x1,y1=map(float,(x0,y0,x1,y1))
    noskew='--noskew' in sys.argv
    aspect=None
    if '--aspect' in sys.argv:
        w,h=sys.argv[sys.argv.index('--aspect')+1].split(':'); aspect=float(w)/float(h)
    im=cv2.imread(src); H,W=im.shape[:2]
    crop=im[int(y0*H):int(y1*H), int(x0*W):int(x1*W)]
    gray=cv2.cvtColor(crop,cv2.COLOR_BGR2GRAY)
    ang=0.0 if noskew else deskew_angle(gray)
    if abs(ang)>0.15:
        h,w=gray.shape; M=cv2.getRotationMatrix2D((w/2,h/2),ang,1.0)
        gray=cv2.warpAffine(gray,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    # flatten illumination
    bg=cv2.GaussianBlur(gray,(0,0),max(15,gray.shape[1]//40))
    flat=cv2.divide(gray,bg,scale=255)
    # autocontrast
    lo,hi=np.percentile(flat,1),np.percentile(flat,99)
    flat=np.clip((flat.astype(np.float32)-lo)*255/(hi-lo+1e-6),0,255).astype(np.uint8)
    # whiten light background (suppress bleed-through), keep ink
    f=flat.astype(np.float32); flat=np.clip(np.where(f>150, 255, f*255/150),0,255).astype(np.uint8)
    if aspect:
        h,w=flat.shape; flat=cv2.resize(flat,(int(h*aspect),h),interpolation=cv2.INTER_AREA)
    flat=cv2.copyMakeBorder(flat,10,10,10,10,cv2.BORDER_CONSTANT,value=255)
    cv2.imwrite(out,flat)
    print(f'{out}: crop {crop.shape[1]}x{crop.shape[0]}, deskew {ang:+.2f} deg')

if __name__=='__main__': main()
