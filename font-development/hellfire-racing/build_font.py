"""Experimental original stroke-built typeface; no production or licence claim."""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools-download' / 'font-pathops'))
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib.removeOverlaps import removeOverlaps
import pathops

# Each path is a sequence of points on an original 5 x 7 drawing grid.
P = {
'A':'0,0 0,6 1,7 4,7 5,6 5,0;0,3 5,3','B':'0,0 0,7 4,7 5,6 5,5 4,4 0,4;4,4 5,3 5,1 4,0 0,0',
'C':'5,7 1,7 0,6 0,1 1,0 5,0','D':'0,0 0,7 4,7 5,6 5,1 4,0 0,0',
'E':'5,7 0,7 0,0 5,0;0,4 4,4','F':'5,7 0,7 0,0;0,4 4,4',
'G':'5,7 1,7 0,6 0,1 1,0 5,0 5,3 3,3','H':'0,7 0,0;5,7 5,0;0,4 5,4',
'I':'0,7 5,7;2.5,7 2.5,0;0,0 5,0','J':'0,1 1,0 4,0 5,1 5,7',
'K':'0,0 0,7;5,7 0,3;2,4.6 5,0','L':'0,7 0,0 5,0',
'M':'0,0 0,7 2.5,3.4 5,7 5,0','N':'0,0 0,7 5,0 5,7',
'O':'1,0 0,1 0,6 1,7 4,7 5,6 5,1 4,0 1,0','P':'0,0 0,7 4,7 5,6 5,5 4,4 0,4',
'Q':'1,0 0,1 0,6 1,7 4,7 5,6 5,1 4,0 1,0;3,1.5 5.5,-0.7',
'R':'0,0 0,7 4,7 5,6 5,5 4,4 0,4;2.5,4 5,0',
'S':'5,7 1,7 0,6 0,5 1,4 4,4 5,3 5,1 4,0 0,0',
'T':'0,7 5,7;2.5,7 2.5,0','U':'0,7 0,1 1,0 4,0 5,1 5,7',
'V':'0,7 2.5,0 5,7','W':'0,7 1,0 2.5,4 4,0 5,7','X':'0,7 5,0;5,7 0,0',
'Y':'0,7 2.5,4 5,7;2.5,4 2.5,0','Z':'0,7 5,7 0,0 5,0',
'a':'0.5,4.5 4,4.5 5,4 5,0;5,2.5 1,2.5 0,2 0,0.7 1,0 5,0',
'b':'0,7.5 0,0;0,4 1,4.5 4,4.5 5,4 5,0.7 4,0 0,0',
'c':'5,4.5 1,4.5 0,3.7 0,0.8 1,0 5,0','d':'5,7.5 5,0;5,4.5 1,4.5 0,3.7 0,0.8 1,0 5,0',
'e':'0,2.4 5,2.4 5,3.7 4,4.5 1,4.5 0,3.7 0,0.8 1,0 5,0',
'f':'1,0 1,6.5 2,7.5 5,7.5;0,4.5 4,4.5',
'g':'5,4.5 1,4.5 0,3.7 0,0.8 1,0 5,0 5,-1.4 4,-2 0,-2;5,0 5,4.5',
'h':'0,7.5 0,0;0,4 1,4.5 4,4.5 5,4 5,0',
'i':'2.5,4.5 2.5,0;2.5,7 2.5,7.3','j':'4,4.5 4,-1.2 3,-2 0,-2;4,7 4,7.3',
'k':'0,7.5 0,0;5,4.5 0,1.5;2,2.7 5,0','l':'2,7.5 2,0.6 3,0 4,0',
'm':'0,0 0,4.5 4.5,4.5 5,4 5,0;2.5,4.5 2.5,0','n':'0,0 0,4.5 4,4.5 5,4 5,0',
'o':'1,0 0,0.8 0,3.7 1,4.5 4,4.5 5,3.7 5,0.8 4,0 1,0',
'p':'0,-2 0,4.5 4,4.5 5,3.7 5,0.8 4,0 0,0',
'q':'5,-2 5,4.5 1,4.5 0,3.7 0,0.8 1,0 5,0',
'r':'0,0 0,3.7 1,4.5 4.5,4.5','s':'5,4.5 1,4.5 0,3.7 0,3 1,2.3 4,2.3 5,1.6 5,0.7 4,0 0,0',
't':'2,6.5 2,0.7 3,0 5,0;0,4.5 5,4.5','u':'0,4.5 0,0.8 1,0 5,0 5,4.5',
'v':'0,4.5 2.5,0 5,4.5','w':'0,4.5 1,0 2.5,3 4,0 5,4.5',
'x':'0,4.5 5,0;5,4.5 0,0','y':'0,4.5 2.5,0 5,4.5;2.5,0 1,-2 0,-2',
'z':'0,4.5 5,4.5 0,0 5,0',
'0':'0.65,0 0,0.65 0,6.35 0.65,7 4.35,7 5,6.35 5,0.65 4.35,0 0.65,0','1':'0.5,7 4,7 4,0',
'2':'0,6 1,7 4,7 5,6 5,5 0,1 0,0 5,0','3':'0,7 5,7 5,4 1.3,4;5,4 5,0 0,0',
'4':'4,0 4,7 0,2.5 5,2.5','5':'5,7 0,7 0,4 4,4 5,3 5,1 4,0 0,0',
'6':'5,7 1,7 0,6 0,1 1,0 4,0 5,1 5,3 4,4 0,4','7':'0,7 5,7 1,0',
'8':'1,4 0,5 0,6 1,7 4,7 5,6 5,5 4,4 1,4 0,3 0,1 1,0 4,0 5,1 5,3 4,4',
'9':'5,3 1,3 0,4 0,6 1,7 4,7 5,6 5,1 4,0 0,0',
'.':'2,0 2,0.4',',':'2,0.4 1,-1',':':'2,4 2,4.4;2,0 2,0.4',';':'2,4 2,4.4;2,0.4 1,-1',
'!':'2,7 2,2.8;2,0 2,0.35','?':'0,6 1,7 4,7 5,6 5,5 2.5,3.4 2.5,2.8;2.5,0 2.5,0.35',
"'":'2,7 2,5.8','"':'1,7 1,5.8;4,7 4,5.8','-':'0.5,3 4.5,3','_':'0,-1 5,-1',
'+':'0,3 5,3;2.5,5.5 2.5,0.5','=':'0,4 5,4;0,2 5,2','/':'0,-0.5 5,7.5',
'\\':'0,7.5 5,-0.5','(':'4,7.5 2,6 1,4 1,2 2,0 4,-1',' )':'1,7.5 3,6 4,4 4,2 3,0 1,-1',
'%':'0,0 5,7;0.5,5.5 0.5,6.7 1.7,6.7 1.7,5.5 0.5,5.5;3.3,0.4 3.3,1.6 4.5,1.6 4.5,0.4 3.3,0.4',
'°':'1.2,5.2 1.2,7 3,7 3,5.2 1.2,5.2','#':'1,0 2,7;3,0 4,7;0,2.5 5,2.5;0,5 5,5',
'$':'5,6.5 1,6.5 0,5.5 1,4 4,3.5 5,2 4,0.5 0,0.5;2.5,7.5 2.5,-0.5',
'&':'5,0 1,5 1,6.5 2,7 3,7 4,6 4,5 0,2 0,1 1,0 3,0 5,2',
'@':'4,1 2,1 1,2 1,4 2,5 4,5 4,2 5,2 5,6 4,7 1,7 0,6 0,1 1,0 5,0',
'[':'4,7.5 1,7.5 1,-1 4,-1',']':'1,7.5 4,7.5 4,-1 1,-1','*':'0,5 5,5;1,7 4,3;4,7 1,3',
'<':'4,6 1,3.5 4,1','>':'1,6 4,3.5 1,1','|':'2.5,7.5 2.5,-1',
'~':'0,3 1,4 3,2.5 5,3.5','^':'0,4.5 2.5,7 5,4.5','`':'1,7.5 3,6',
'{':'4,7.5 2,7 2,4 1,3.5 2,3 2,0 4,-1','}':'1,7.5 3,7 3,4 4,3.5 3,3 3,0 1,-1'
}
P[')']=P.pop(' )')
SCALE=85; SLANT=.23; THICK=160; WIDTH=1.14
def polygon(pen, pts):
    pen.moveTo(pts[0]); [pen.lineTo(pt) for pt in pts[1:]]; pen.closePath()
def smooth_traced_contour(pen, pts):
    """Soften shallow raster-trace kinks while preserving deliberate sharp corners."""
    corners=[]
    for i, (x,y) in enumerate(pts):
        x0,y0=pts[i-1];x1,y1=pts[(i+1)%len(pts)]
        ax,ay=x-x0,y-y0;bx,by=x1-x,y1-y
        a,b=math.hypot(ax,ay),math.hypot(bx,by)
        if a and b:
            angle=math.degrees(math.acos(max(-1,min(1,(ax*bx+ay*by)/(a*b)))))
        else: angle=0
        radius=min(9,a*.18,b*.18) if 8 < angle < 58 else 0
        if radius:
            pre=(round(x-ax/a*radius),round(y-ay/a*radius))
            post=(round(x+bx/b*radius),round(y+by/b*radius))
            corners.append((pre,(x,y),post))
        else: corners.append(((x,y),None,(x,y)))
    pen.moveTo(corners[0][0])
    for pre,control,post in corners:
        pen.lineTo(pre)
        if control: pen.qCurveTo(control,post)
    pen.closePath()
def geometry_glyph(entry, char):
    """Build from the handoff's specimen paths, retaining its visible layers."""
    pen = TTGlyphPen(None)
    def pt(x, y): return (round(x * .85 + 75), round(y * .85))
    for layer in entry['layers']:
        contour = 0
        for command in layer['commands']:
            op, *v = command
            if op == 'M':
                converter = Cu2QuPen(pen, max_err=1, reverse_direction=(contour == 0 or char == 'Q'))
                contour += 1
                converter.moveTo(pt(*v))
            elif op == 'L': converter.lineTo(pt(*v))
            elif op == 'C': converter.curveTo(pt(*v[0:2]), pt(*v[2:4]), pt(*v[4:6]))
            elif op == 'Z': converter.closePath()
            else: raise ValueError(f'Unexpected geometry command: {op}')
    return pen.glyph()
def specimen_glyph(drawings, baseline, scale, reverse_counter=True):
    """Convert visible specimen vectors into quadratic font outlines."""
    pen = TTGlyphPen(None)
    left = min(d['rect'].x0 for d in drawings)
    def xy(p): return (round((p.x-left)*scale+75), round((baseline-p.y)*scale))
    for drawing in drawings:
        end = None
        contour = 0
        for item in drawing['items']:
            if item[0] not in ('l', 'c'): raise ValueError('Unexpected specimen path')
            start = xy(item[1])
            if end != start:
                if end is not None: converter.closePath()
                converter = Cu2QuPen(pen, max_err=1, reverse_direction=(contour == 0 or not reverse_counter))
                contour += 1
                converter.moveTo(start)
            if item[0] == 'l':
                end = xy(item[2]); converter.lineTo(end)
            else:
                end = xy(item[4]); converter.curveTo(xy(item[2]), xy(item[3]), end)
        if end is not None: converter.closePath()
    return pen.glyph()
def rounded_zero():
    """Squared instrument-style zero, drawn with quadratic corner curves."""
    pen = TTGlyphPen(None)
    def pt(x, y): return (round(x + SLANT*y + 80), round(y))
    # Outer and counter contours have opposite winding.
    pen.moveTo(pt(125, -70))
    pen.lineTo(pt(475, -70)); pen.qCurveTo(pt(565, -70), pt(565, 20))
    pen.lineTo(pt(565, 575)); pen.qCurveTo(pt(565, 665), pt(475, 665))
    pen.lineTo(pt(125, 665)); pen.qCurveTo(pt(35, 665), pt(35, 575))
    pen.lineTo(pt(35, 20)); pen.qCurveTo(pt(35, -70), pt(125, -70)); pen.closePath()
    pen.moveTo(pt(190, 65))
    pen.qCurveTo(pt(170, 65), pt(170, 85)); pen.lineTo(pt(170, 510))
    pen.qCurveTo(pt(170, 530), pt(190, 530)); pen.lineTo(pt(410, 530))
    pen.qCurveTo(pt(430, 530), pt(430, 510)); pen.lineTo(pt(430, 85))
    pen.qCurveTo(pt(430, 65), pt(410, 65)); pen.lineTo(pt(190, 65)); pen.closePath()
    return pen.glyph()
def glyph(paths, thickness=THICK):
    pen=TTGlyphPen(None)
    for path in paths.split(';'):
        points=[tuple(map(float,p.split(','))) for p in path.split()]
        for index,(x,y) in enumerate(points):
            cx=x*SCALE*WIDTH+SLANT*y*SCALE+140; cy=y*SCALE
            r=thickness/2
            if 0 < index < len(points)-1 or points[0]==points[-1]:
                polygon(pen,[(round(cx+r*math.cos(-math.pi*i/12)),round(cy+r*math.sin(-math.pi*i/12))) for i in range(24)])
            else:
                polygon(pen,[(round(cx-r-SLANT*r),round(cy-r)),(round(cx-r+SLANT*r),round(cy+r)),(round(cx+r+SLANT*r),round(cy+r)),(round(cx+r-SLANT*r),round(cy-r))])
        for (x1,y1),(x2,y2) in zip(points,points[1:]):
            x1,y1=x1*SCALE*WIDTH+SLANT*y1*SCALE+140,y1*SCALE
            x2,y2=x2*SCALE*WIDTH+SLANT*y2*SCALE+140,y2*SCALE
            dx,dy=x2-x1,y2-y1; length=math.hypot(dx,dy)
            if not length: continue
            nx,ny=-dy/length*thickness/2,dx/length*thickness/2
            polygon(pen,[(round(x1+nx),round(y1+ny)),(round(x2+nx),round(y2+ny)),(round(x2-nx),round(y2-ny)),(round(x1-nx),round(y1-ny))])
    return pen.glyph()
def curved_symbol(char):
    """Hand-drawn smooth punctuation; outline independent of specimen fonts."""
    p=pathops.Path()
    if char=='@':
        p.moveTo(525,70);p.cubicTo(385,-5,155,-5,85,135);p.cubicTo(20,250,45,440,140,550)
        p.cubicTo(225,650,430,650,525,565);p.cubicTo(610,490,590,340,555,280)
        p.cubicTo(525,225,460,230,455,290);p.lineTo(470,455)
        p.moveTo(468,428);p.cubicTo(420,470,345,470,300,430);p.cubicTo(245,380,240,285,280,255)
        p.cubicTo(330,220,405,250,455,300)
    elif char=='&':
        p.moveTo(470,60);p.lineTo(205,375);p.cubicTo(105,500,165,600,260,600)
        p.cubicTo(355,600,395,525,335,455);p.cubicTo(285,400,170,370,130,300)
        p.cubicTo(60,185,130,65,250,65);p.cubicTo(350,65,435,155,495,285)
    else: raise ValueError(char)
    p.stroke(75,pathops.LineCap.ROUND_CAP,pathops.LineJoin.ROUND_JOIN,4)
    p.convertConicsToQuads()
    pen=TTGlyphPen(None)
    transform=TransformPen(Cu2QuPen(pen,max_err=1), (1,0,SLANT,1,0,0))
    p.draw(transform)
    return pen.glyph()
def main():
    order=['.notdef','space']+['uni%04X'%ord(c) for c in P]
    fb=FontBuilder(1000,isTTF=True); fb.setupGlyphOrder(order)
    fb.setupCharacterMap({32:'space',**{ord(c):'uni%04X'%ord(c) for c in P}})
    glyphs={'.notdef':glyph('0,0 0,7 5,7 5,0 0,0;0,0 5,7'),'space':TTGlyphPen(None).glyph()}
    punctuation = set('!?. ,:;\'\"-_+=/\\()%°#$&@[]*<>|~^`{}')
    glyphs.update({'uni%04X'%ord(c):glyph(p, 100 if c in '%°$&@' else 110 if c in punctuation else THICK) for c,p in P.items()})
    for char in '@&': glyphs['uni%04X'%ord(char)] = curved_symbol(char)
    geometry = json.loads((Path(__file__).resolve().parent / 'uppercase_numerals.json').read_text(encoding='utf-8'))
    for c, entry in geometry.items():
        glyphs['uni%04X'%ord(c)] = geometry_glyph(entry, c)
    lower = json.loads((Path(__file__).resolve().parent / 'lowercase_paths.json').read_text(encoding='utf-8'))
    for c, contours in lower.items():
        pen = TTGlyphPen(None)
        for contour in contours:
            if len(contour) >= 3:
                smooth_traced_contour(pen, [tuple(pt) for pt in contour])
        glyphs['uni%04X'%ord(c)] = pen.glyph()
    def transformed(original, scale_x, scale_y):
        pen = TTGlyphPen(None)
        original.draw(TransformPen(pen, (scale_x, 0, 0, scale_y, 0, 0)), None)
        return pen.glyph()
    # Preserve the approved zero and distinguish the letter by its wider form.
    glyphs['uni004F'] = transformed(glyphs['uni004F'], 1.14, 1)
    fb.setupGlyf(glyphs)
    widths={'.notdef':(700,40),'space':(280,0)}
    for c in P:
        n='uni%04X'%ord(c); g=glyphs[n]; g.recalcBounds(fb.font['glyf'])
        ink_width = g.xMax - g.xMin
        advance = 900 if c in '0123456789' else max(240, ink_width + 110)
        left = (advance - ink_width) // 2
        g.coordinates.translate((left - g.xMin, 0))
        g.recalcBounds(fb.font['glyf'])
        widths[n]=(advance,g.xMin)
    fb.setupHorizontalMetrics(widths); fb.setupHorizontalHeader(ascent=850,descent=-250)
    fb.setupNameTable({'familyName':'Hellfire Racing Prototype','styleName':'Bold Italic','uniqueFontIdentifier':'Hellfire Racing Prototype 0.1','fullName':'Hellfire Racing Prototype Bold Italic','psName':'HellfireRacingPrototype-BoldItalic','version':'Version 0.1'})
    fb.setupOS2(sTypoAscender=850,sTypoDescender=-250,usWinAscent=850,usWinDescent=250,usWeightClass=700,fsSelection=0x21)
    fb.font['head'].macStyle=3
    fb.setupPost(italicAngle=-11); fb.setupMaxp()
    features='feature kern { pos uni0041 uni0056 -40; pos uni0054 uni006F -30; pos uni0059 uni0061 -35; } kern;'
    addOpenTypeFeaturesFromString(fb.font,features)
    removeOverlaps(fb.font)
    fb.save('font-development/hellfire-racing/HellfireRacing-Prototype.ttf')
    # CFF/OpenType build from our own outlines, retaining the same character map and metrics.
    otf=FontBuilder(1000,isTTF=False); otf.setupGlyphOrder(order)
    otf.setupCharacterMap({32:'space',**{ord(c):'uni%04X'%ord(c) for c in P}})
    outlines=fb.font.getGlyphSet(); charstrings={}
    for name in order:
        pen=T2CharStringPen(widths[name][0],outlines)
        outlines[name].draw(pen)
        charstrings[name]=pen.getCharString(private=None,globalSubrs=None)
    otf.setupCFF('HellfireRacingPrototype-BoldItalic',{'FullName':'Hellfire Racing Prototype Bold Italic','FamilyName':'Hellfire Racing Prototype','Weight':'Bold'},charstrings,{})
    otf.setupHorizontalMetrics(widths); otf.setupHorizontalHeader(ascent=850,descent=-250)
    otf.setupNameTable({'familyName':'Hellfire Racing Prototype','styleName':'Bold Italic','uniqueFontIdentifier':'Hellfire Racing Prototype 0.1 OTF','fullName':'Hellfire Racing Prototype Bold Italic','psName':'HellfireRacingPrototype-BoldItalic','version':'Version 0.1'})
    otf.setupOS2(sTypoAscender=850,sTypoDescender=-250,usWinAscent=850,usWinDescent=250,usWeightClass=700,fsSelection=0x21)
    otf.font['head'].macStyle=3
    otf.setupPost(italicAngle=-11); otf.setupMaxp()
    addOpenTypeFeaturesFromString(otf.font,features)
    otf.save('font-development/hellfire-racing/HellfireRacing-Prototype.otf')
if __name__=='__main__': main()
