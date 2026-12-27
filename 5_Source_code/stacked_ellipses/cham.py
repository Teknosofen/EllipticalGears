# Fasning mot elefantfot: undersidan smalnas av i tre steg om 0,2 mm (0,5 / 0,33 / 0,17 mm),
# runt ytterkontur och alla hal. Stegen foljer lagerhojden, sa utskriften blir som en fas.
from shapely.geometry import Polygon
STEG=((0.0,.5),(0.2,.33),(0.4,.17));FH=0.6
def slabs(p,h):
    out=[]
    for z,d in STEG:
        q=p.buffer(-d,16).simplify(.01)
        if q.geom_type!='Polygon':q=max(q.geoms,key=lambda g:g.area)
        assert len(q.interiors)==len(p.interiors) and q.area>.6*p.area
        out.append((q,z,0.2))
    return out+[(p,FH,h-FH)]
