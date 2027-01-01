"""Trace the supplied raster lowercase specimen for a local design draft."""
import json, math, sys
sys.modules['numpy'] = None
from pathlib import Path
from PIL import Image

here = Path(__file__).resolve().parent
im = Image.open(here / 'lowercase_reference.png').convert('RGB')
if im.size != (1536, 1024):
    raise ValueError(f'Unexpected lowercase specimen size: {im.size}')
columns = [70, 250, 450, 650, 850, 1050, 1250, 1490]
rows = [(175, 365, 319), (380, 565, 512), (575, 750, 704), (780, 930, 884)]
letters = ['abcdefg', 'hijklmn', 'opqrstu', 'vwxyz']

def simplify(pts, epsilon=.85):
    if len(pts) < 3: return pts
    x0,y0=pts[0];x1,y1=pts[-1];dx=x1-x0;dy=y1-y0
    denom=math.hypot(dx,dy)
    distances=[abs(dy*x-dx*y+x1*y0-y1*x0)/denom if denom else math.hypot(x-x0,y-y0) for x,y in pts]
    index=max(range(len(pts)),key=distances.__getitem__)
    if distances[index] <= epsilon: return [pts[0],pts[-1]]
    return simplify(pts[:index+1],epsilon)[:-1]+simplify(pts[index:],epsilon)

def glyph(col, row):
    cols = [70, 250, 500, 700, 900, 1100] if row == 3 else columns
    x0,x1=cols[col],cols[col+1];y0,y1,baseline=rows[row]
    pixels=im.load()
    mask={(x,y) for y in range(y0,y1) for x in range(x0,x1) if min(pixels[x,y])>180}
    if not mask: raise ValueError('Empty glyph cell')
    if any(x in (x0,x1-1) or y in (y0,y1-1) for x,y in mask): raise ValueError(f'Glyph {letters[row][col]} touches cell boundary')
    left=min(x for x,y in mask)
    edges={}
    def edge(a,b): edges.setdefault(a,[]).append(b)
    for x,y in mask:
        if (x,y-1) not in mask: edge((x,y),(x+1,y))
        if (x+1,y) not in mask: edge((x+1,y),(x+1,y+1))
        if (x,y+1) not in mask: edge((x+1,y+1),(x,y+1))
        if (x-1,y) not in mask: edge((x,y+1),(x,y))
    paths=[]
    while edges:
        start=next(iter(edges));p=start;pts=[start]
        while True:
            dest=edges[p].pop()
            if not edges[p]: del edges[p]
            p=dest;pts.append(p)
            if p==start: break
            if p not in edges: raise ValueError('Open contour')
        if abs(sum(pts[i][0]*pts[i+1][1]-pts[i+1][0]*pts[i][1] for i in range(len(pts)-1)))<30: continue
        midpoint=max(range(len(pts)-1),key=lambda i:(pts[i][0]-start[0])**2+(pts[i][1]-start[1])**2)
        simplified=simplify(pts[:midpoint+1])+simplify(pts[midpoint:]) [1:]
        paths.append([[round((x-left)*4.5),round((baseline-y)*4.5)] for x,y in simplified[:-1]])
    return paths

out={c:glyph(i,r) for r,row in enumerate(letters) for i,c in enumerate(row)}
(here/'lowercase_paths.json').write_text(json.dumps(out,indent=1),encoding='utf-8')
print('Traced', len(out), 'lowercase glyphs')
