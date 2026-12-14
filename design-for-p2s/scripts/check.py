"""Screen one binary STL in millimeters. Bore coordinates use the STL frame."""
import argparse, math, struct
from pathlib import Path
from collections import defaultdict

def check(path,size,bore,tol):
    def require(ok,msg):
        if not ok:
            raise ValueError(msg)
    require(math.isfinite(tol) and tol>0,'Invalid comparison tolerance')
    data=path.read_bytes()
    require(len(data)>=84,'Missing STL header')
    count=struct.unpack_from('<I',data,80)[0]
    require(count>0 and len(data)==84+50*count,'Expected nonempty binary STL')
    edges={}
    graph=defaultdict(set)
    volume=0
    for row in struct.iter_unpack('<12fH',memoryview(data)[84:]):
        a,b,c=row[3:6],row[6:9],row[9:12]
        require(all(map(math.isfinite,a+b+c)),'Nonfinite vertex')
        x,y,z=[i-j for i,j in zip(b,a)]
        u,v,w=[i-j for i,j in zip(c,a)]
        normal=(y*w-z*v,z*u-x*w,x*v-y*u)
        require(math.hypot(*normal)>1e-12,'Degenerate facet')
        volume+=sum(i*j for i,j in zip(a,normal))/6
        for s,t in ((a,b),(b,c),(c,a)):
            require((s,t) not in edges,'Duplicate directed edge or inconsistent winding')
            edges[s,t]=True
            graph[s].add(t)
    require(all((t,s) in edges for s,t in edges),'Open mesh')
    seen=set()
    todo=[next(iter(graph))]
    while todo:
        q=todo.pop()
        if q not in seen:
            seen.add(q)
            todo.extend(graph[q]-seen)
    require(len(seen)==len(graph),'Disconnected shells')
    require(volume>0,'Nonpositive signed volume')
    bounds=[(min(p[k] for p in graph),max(p[k] for p in graph)) for k in range(3)]
    dims=[b-a for a,b in bounds]
    print('XYZ mm',dims,'volume mm3',round(volume,4))
    require(all(0<d<=256.00001 for d in dims),'Outside nominal P2S box in this orientation')
    if size:
        require(all(abs(i-j)<=tol for i,j in zip(size,dims)),'Unexpected external size')
    for x,y,d in bore:
        require(d>2*tol and all(map(math.isfinite,[x,y,d])),'Invalid bore request')
        radii={p:math.hypot(p[0]-x,p[1]-y) for p in graph}
        require(min(radii.values())>=d/2-tol/2,'Vertex inside requested bore')
        for h in bounds[2]:
            ring=[p for p,r in radii.items() if abs(r-d/2)<=tol/2 and abs(p[2]-h)<1e-5]
            ring.sort(key=lambda p:math.atan2(p[1]-y,p[0]-x))
            require(len(ring)>=8,'Missing rim at requested center')
            for a,b in zip(ring,ring[1:]+ring[:1]):
                require(b in graph[a],'Incomplete rim')
                mid=math.hypot((a[0]+b[0])/2-x,(a[1]+b[1])/2-y)
                require(2*mid>=d-tol,'Excessive bore faceting')
        print('Rims verified at',x,y,'diameter',d,'within',tol,'mm')
    print('STL screening passed')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('path',type=Path)
    p.add_argument('--size',nargs=3,type=float)
    p.add_argument('--bore',nargs=3,type=float,action='append',default=[])
    p.add_argument('--tol',type=float,default=.02,help='digital comparison tolerance in mm')
    try:
        check(**vars(p.parse_args()))
    except ValueError as e:
        p.error(str(e))
