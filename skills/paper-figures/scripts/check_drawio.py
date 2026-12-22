"""Independent read-back: parse the .drawio XML, check it, draw it as SVG."""
import sys,re,html
def _b64(u): return re.sub(r"^(data:image/[\w+]+),", r"\1;base64,", u)
from lxml import etree
ME, DA = "marker-end='url(#a)'", "stroke-dasharray='4 3'"   # kept out of the f-strings: Python < 3.12 forbids backslashes there
T=etree.parse(sys.argv[1]); t=T.findall('diagram')[int(sys.argv[3])]; cells={c.get('id'):c for c in t.iter('mxCell')}
st=lambda c:dict(p.split('=',1) if '=' in p else (p,'1') for p in (c.get('style')or'').split(';') if p)
def geo(c):
    g=c.find('mxGeometry'); x,y,w,h=(float(g.get(k,0)) for k in('x','y','width','height'))
    p=cells[c.get('parent')]
    if p.get('vertex'): a=geo(p); x+=a[0]; y+=a[1]
    return x,y,w,h
m=t.find('.//mxGraphModel'); W,H=m.get('pageWidth'),m.get('pageHeight'); o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><marker id="a" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs><rect width="100%" height="100%" fill="#fff"/>']
assert len(cells)==len(list(t.iter('mxCell')));ne=0
for c in cells.values():
    s=st(c)
    if c.get('vertex'):
        x,y,w,h=geo(c)
        if not (x>=-.1 and y>=-.1 and x+w<=float(W)+.1 and y+h<=float(H)+.1):   # report and keep drawing, so the preview shows where
            print(f"WARNING: {(c.get('value') or s.get('image','')[:0] or c.get('id'))[:40]!r} lies outside the page "
                  f"({x:.0f},{y:.0f},{w:.0f}x{h:.0f} on {float(W):.0f}x{float(H):.0f}); move it inside or enlarge the canvas", file=sys.stderr)
        if 'group' in s: continue
        n0=len(o)
        F,L=s.get('fillColor','none'),s.get('strokeColor','none'); d='stroke-dasharray="4 3"' if s.get('dashed') else ''
        a=f'fill="{F}" stroke="{L}" stroke-width="{s.get("strokeWidth",1)}" {d}'
        if 'image' in s:
            o.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" href="{_b64(s["image"])}"/>')
            if s.get('imageBorder'): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{s["imageBorder"]}" stroke-width="{s["strokeWidth"]}"/>')
            continue
        if 'polyCoords' in s:
            import json; o.append('<polygon points="'+' '.join(f'{x+a*w},{y+b*h}' for a,b in json.loads(s['polyCoords']))+f'" {a}/>'); continue
        o.append(f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" {a}/>' if 'ellipse' in s else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{float(s.get("arcSize",0))/2}" {a}/>')
        v=c.get('value')
        if v:
            z=float(s['fontSize']); ls=v.replace('&nbsp;',' ').split('<br>'); al=s['align']
            X={'left':x,'center':x+w/2,'right':x+w}[al]; n=len(ls); y0=y if s['verticalAlign']=='top' else y+h/2-n*z*1.2/2
            for j,l in enumerate(ls):
                q='';S=dict(b=0,i=0,sub=0,sup=0);fam=''
                for p in re.split(r'(</?(?:b|i|sub|sup)>|<font[^>]*>|</font>)',l):
                    k=re.fullmatch(r'<(/?)(\w+)>',p)
                    if p.startswith('<font'): fam=' font-family="Liberation Serif"'
                    elif p=='</font>': fam=''
                    elif k: S[k[2]]=0 if k[1] else 1
                    elif p:
                        dy=.2*z if S['sub'] else -.35*z if S['sup'] else 0
                        q+=f'<tspan{fam} font-weight="{"bold" if S["b"] else "normal"}" font-style="{"italic" if S["i"] else "normal"}" font-size="{z*.7 if dy else z}" baseline-shift="{-dy}">{html.escape(html.unescape(p))}</tspan>'
                o.append(f'<text xml:space="preserve" x="{X}" y="{y0+j*z*1.2+z*.93}" fill="{s["fontColor"]}" font-family="{dict(Calibri="Carlito").get(s["fontFamily"],s["fontFamily"])}" text-anchor="{dict(left="start",center="middle",right="end")[al]}">{q}</text>')
        if s.get('rotation') and len(o)>n0: o.insert(n0,f'<g transform="rotate({s["rotation"]} {x+w/2} {y+h/2})">'); o.append('</g>')
    elif c.get('edge'):
        ne+=1; P={p.get('as'):(float(p.get('x')),float(p.get('y'))) for p in c.iter('mxPoint') if p.get('as')}
        for e,pre,pt in(('source','exit','sourcePoint'),('target','entry','targetPoint')):
            if c.get(e):
                x,y,w,h=geo(cells[c.get(e)]); q=(x+w*float(s[pre+'X']),y+h*float(s[pre+'Y'])); assert max(abs(q[0]-P[pt][0]),abs(q[1]-P[pt][1]))<.1; P[pt]=q
        pts=[P['sourcePoint']]+[(float(p.get('x')),float(p.get('y'))) for p in c.iterfind('.//Array/mxPoint')]+[P['targetPoint']]
        if 'curved' in s and len(pts)==4:
            o.append(f'<path d="M{pts[0][0]} {pts[0][1]} C{pts[1][0]} {pts[1][1]} {pts[2][0]} {pts[2][1]} {pts[3][0]} {pts[3][1]}" fill="none" stroke="{s["strokeColor"]}" stroke-width="{s["strokeWidth"]}" {ME if s["endArrow"]!="none" else ""}/>'); continue
        o.append(f'<polyline points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="none" stroke="{s["strokeColor"]}" stroke-width="{s["strokeWidth"]}" {DA if s.get("dashed") else ""} {ME if s["endArrow"]!="none" else ""}/>')
open(sys.argv[2],'w').write('\n'.join(o)+'</svg>'); print(len(cells),'cells',ne,'edges OK')
