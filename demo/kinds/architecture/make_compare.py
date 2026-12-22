from PIL import Image, ImageDraw, ImageFont
import sys; O=sys.argv[1]  # folder holding out_A, out_B, out_C from build.py
f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',22); g=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',18)
CW=580; tiles=[]
for v in 'ABC':
    im=Image.open(f'{O}/out_{v}/figure_preview.png').convert('RGB'); tiles.append(im.resize((CW, round(im.height*CW/im.width)), Image.LANCZOS))
H=max(t.height for t in tiles)+110; Wd=3*CW+4*20
sheet=Image.new('RGB',(Wd,H),'#F4F4F2'); d=ImageDraw.Draw(sheet)
caps={'A':'A  one panel, left to right','B':'B  (a) overview + (b) token map','C':'C  three titled columns  -  picked'}
for i,(v,t) in enumerate(zip('ABC',tiles)):
    x=20+i*(CW+20); y=70
    d.rounded_rectangle([x-8,y-52,x+CW+8,y+t.height+8],12,outline='#EB455F' if v=='C' else '#D5D5D0',width=4 if v=='C' else 1,fill='white')
    d.text((x,y-40),caps[v],font=f,fill='#A31D35' if v=='C' else '#222'); sheet.paste(t,(x,y))
d.text((20,H-34),'ICAL (Zhu, Gao, Zhao, ICDAR 2024, arXiv:2405.09032, CC BY 4.0), redrawn with the paper-figures skill; all three lint clean at 4.8 in.',font=g,fill='#555')
sheet=sheet.resize((1800, round(sheet.height*1800/sheet.width)), Image.LANCZOS)
sheet.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save('compare.png', optimize=True)
