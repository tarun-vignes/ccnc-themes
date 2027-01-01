import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'tools-download'/'font-shaper'))
import uharfbuzz as hb

data=Path('font-development/hellfire-racing/HellfireRacing-Prototype.ttf').read_bytes()
font=hb.Font(hb.Face(data)); font.scale=(1000,1000)
def width(text, kern):
    b=hb.Buffer(); b.add_str(text); b.guess_segment_properties()
    hb.shape(font,b,{'kern':kern})
    return sum(p.x_advance for p in b.glyph_positions)
for pair in ('AV','To','Ya'):
    on,off=width(pair,True),width(pair,False)
    print(pair,'kerning on',on,'off',off,'difference',on-off)
    assert on<off
