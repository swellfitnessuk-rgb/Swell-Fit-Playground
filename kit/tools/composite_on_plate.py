import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
plate=np.asarray(Image.open('kitchen_lived_final.png').convert('RGB')).astype(np.float32)
def comp(cut,out,bag):
    c=np.asarray(Image.open(cut).convert('RGBA')).astype(np.float32)
    rgb=c[...,:3]; a=c[...,3]/255
    H,W=a.shape
    sat=rgb.max(-1)-rgb.min(-1); lum=rgb.mean(-1)
    yy,xx=np.mgrid[0:H,0:W]
    x0,y0,x1,y1=bag
    inbag=(xx>=x0-5)&(xx<=x1+5)&(yy>=y0-120)&(yy<=y1+40)
    low=yy>y0-50
    mat=(sat<22)&(lum>12)&(lum<130)&low&~inbag
    a=np.where(mat,0,a)
    a=np.where(a<0.35,0,a)
    lab,n=ndimage.label(a>0.5); sizes=ndimage.sum(np.ones_like(a),lab,range(1,n+1))
    keep=np.isin(lab,1+np.argsort(sizes)[-1:])
    keep=ndimage.binary_dilation(keep,iterations=3)
    a=a*keep
    am=Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    a=np.asarray(am).astype(np.float32)/255
    # contact shadows under feet + bag
    ys=np.nonzero(a.max(1)>0.5)[0]; ybot=ys.max()
    sh=(a>0.5)&(yy>ybot-120)
    s=np.asarray(Image.fromarray((sh*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18))).astype(np.float32)/255*0.5
    s=np.roll(s,14,axis=0)
    base=plate*(1-s[...,None])
    o=rgb*a[...,None]+base*(1-a[...,None])
    Image.fromarray(o.clip(0,255).astype(np.uint8)).save(out)
comp('cut_S3a.png','S3a_LOCKED.png',(384,1707,1104,2077))
comp('cut_S4.png','S4_LOCKED.png',(1880-1536,1579,1052,1992))
