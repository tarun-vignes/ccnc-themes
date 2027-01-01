from fontTools.ttLib import TTFont
from pathlib import Path
import string

path=Path('font-development/hellfire-racing/HellfireRacing-Prototype.ttf')
f=TTFont(path,checkChecksums=2)
fontmap=f.getBestCmap()
required=set(string.printable[:95]+'°')
missing=sorted(c for c in required if ord(c) not in fontmap)
digits=[f['hmtx'].metrics[fontmap[ord(c)]][0] for c in '0123456789']
g=f['glyf']; bounds=[]
for c in sorted(required-set(missing)):
    if c==' ': continue
    name=fontmap[ord(c)]; item=g[name]; item.recalcBounds(g)
    advance,_=f['hmtx'].metrics[name]
    if item.xMin < 0 or item.xMax > advance or item.yMin < -250 or item.yMax > 850:
        bounds.append((c,item.xMin,item.xMax,item.yMin,item.yMax,advance))
print('glyphs',len(f.getGlyphOrder()),'missing',repr(''.join(missing)))
print('digit widths',digits,'tabular',len(set(digits))==1)
print('bounds issues',bounds)
print('GPOS kerning', 'GPOS' in f, 'GSUB', 'GSUB' in f)
print('bytes',path.stat().st_size)
if missing or bounds or len(set(digits))!=1: raise SystemExit(1)
otf=TTFont(path.with_suffix('.otf'),checkChecksums=2)
assert otf.getBestCmap()==fontmap
assert all(otf['hmtx'].metrics[name][0]==f['hmtx'].metrics[name][0] for name in f.getGlyphOrder())
assert 'CFF ' in otf and 'GPOS' in otf
print('OTF cmap, advance widths, CFF and GPOS: OK')
