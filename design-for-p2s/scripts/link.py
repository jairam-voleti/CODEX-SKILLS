"""Parametric flat tie or vertical bore test strip. Units are millimeters."""
import argparse, math, struct
from pathlib import Path

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))

def cross(a,b):
    x,y,z=a
    u,v,w=b
    return y*w-z*v,z*u-x*w,x*v-y*u

def generate(pitch,diameters,width,margin,height):
    if not all(math.isfinite(x) and x>0 for x in [pitch,width,margin,height,*diameters]):
        raise ValueError("Expected positive finite dimensions")
    if max(diameters)/2 + 1.2 > min(width/2,margin,pitch/2):
        raise ValueError("Insufficient material around bore for this template")
    faces=[]
    def quad(a,b,c,d):
        faces.extend([(a,b,c),(a,c,d)])
    for i,d in enumerate(diameters):
        x=i*pitch
        lo=x-margin if i==0 else (i-.5)*pitch
        hi=x+margin if i==len(diameters)-1 else (i+.5)*pitch
        h=width/2
        corners=[(lo,-h),(hi,-h),(hi,h),(lo,h)]
        n=max(32,math.ceil(math.pi/2/math.acos(1-min(.01/max(diameters),.1))))
        ring=[]
        for j,(a,b) in enumerate(corners):
            c,e=corners[(j+1)%4]
            start=math.atan2(b,a-x)
            span=(math.atan2(e,c-x)-start)%math.tau
            for k in range(n):
                t=start+span*k/n
                if k==0:
                    u,v=a,b
                elif j in (1,3):
                    m=k if j==1 else n-k
                    reach=margin if (j==1 and i==len(diameters)-1) or (j==3 and i==0) else pitch/2
                    u,v=a,reach*math.tan((2*m/n-1)*math.atan2(h,reach))
                else:
                    u,v=x+b/math.tan(t),b
                ring.append(((u,v),(x+d/2*math.cos(t),d/2*math.sin(t)),j))
        for (a,b,j),(c,e,_) in zip(ring,ring[1:]+ring[:1]):
            A,B,C,E=[p+(height,) for p in (a,b,c,e)]
            a,b,c,e=[p+(0,) for p in (a,b,c,e)]
            quad(A,C,E,B)
            quad(b,e,c,a)
            quad(b,B,E,e)
            if not ((j==1 and i<len(diameters)-1) or (j==3 and i)):
                quad(a,c,C,A)
    return faces

def save(path,faces):
    with open(path,'wb') as f:
        f.write(struct.pack('<80sI',b'flat tie mm',len(faces)))
        for a,b,c in faces:
            v=cross(sub(b,a),sub(c,a))
            n=math.hypot(*v)
            f.write(struct.pack('<12fH',*(x/n for x in v),*a,*b,*c,0))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    p.add_argument('--diameters',nargs='+',type=float,required=True)
    for key,default in [('pitch',50),('width',16),('margin',8),('height',4)]:
        p.add_argument('--'+key,type=float,default=default)
    args=vars(p.parse_args())
    path=args.pop('output')
    save(path,generate(**args))
