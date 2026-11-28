"""Compone la portada con el logotipo SVG y una captura original de FINOVA."""
from pathlib import Path
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import cairosvg
import numpy as np
import os

root=Path(__file__).resolve().parent.parent
out=root/'docs/marca'
W,H=2560,1280
x,y=np.meshgrid(np.linspace(0,1,W),np.linspace(0,1,H))
left=np.array([12,33,57]); right=np.array([22,91,110]); t=(x*.8+y*.2)[...,None]
bg=left*(1-t)+right*t
for cx,cy,r,c in [(0.85,0.15,.42,[30,60,65]),(.78,.95,.48,[8,44,37]),(.06,.07,.38,[8,15,30])]:
    glow=np.exp(-((x-cx)**2+(y-cy)**2)/(r*r)*2)[...,None]
    bg+=glow*np.array(c)
im=Image.fromarray(np.clip(bg,0,255).astype('uint8'),'RGB').convert('RGBA')
D=ImageDraw.Draw(im)
fontdir=Path('/usr/share/fonts/truetype/dejavu')
def font(size,bold=False):
    candidates=[os.getenv('FINOVA_FONT_BOLD' if bold else 'FINOVA_FONT_REGULAR'),f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if bold else ""}.ttf',f'/System/Library/Fonts/Supplemental/Arial{" Bold" if bold else ""}.ttf']
    for p in candidates:
        if p and Path(p).exists(): return ImageFont.truetype(p,size)
    return ImageFont.truetype('DejaVuSans.ttf',size)
# Subtle glass frame, real screenshot with its original aspect ratio.
photo=Image.open(root/'docs/capturas/03_evaluacion_inversion.webp').convert('RGB')
width=1430; height=round(width*photo.height/photo.width); photo=photo.resize((width,height),Image.Resampling.LANCZOS)
px,py=1030,250
shadow=Image.new('RGBA',(W,H));sd=ImageDraw.Draw(shadow);sd.rounded_rectangle((px-13,py-9,px+width+15,py+height+26),radius=32,fill=(0,8,25,180));im=Image.alpha_composite(im,shadow.filter(ImageFilter.GaussianBlur(28)))
D=ImageDraw.Draw(im);D.rounded_rectangle((px-12,py-12,px+width+12,py+height+12),radius=29,fill=(180,230,246,80),outline=(196,238,250,180),width=2)
mask=Image.new('L',(width,height));ImageDraw.Draw(mask).rounded_rectangle((0,0,width-1,height-1),radius=18,fill=255);im.paste(photo,(px,py),mask)
# Identity and product promise
logo=Image.open(BytesIO(cairosvg.svg2png(url=str(out/'logo.svg'),output_width=126,output_height=126))).convert('RGBA');im.alpha_composite(logo,(112,105));D=ImageDraw.Draw(im)
D.text((261,110),'FINOVA',font=font(91,True),fill='#f5fcff')
D.text((267,218),'INTELIGENCIA FINANCIERA EMPRESARIAL',font=font(25,True),fill='#a5e8f5')
for i,line in enumerate(['De los datos','a las decisiones.']): D.text((120,389+i*104),line,font=font(82,True),fill='#f1fcff')
for i,line in enumerate(['Analice su empresa, evalúe inversiones','y optimice recursos en un mismo entorno.']): D.text((124,648+i*55),line,font=font(34),fill='#cce5ef')
D.line((124,827,910,827),fill='#6da9bb',width=2)
for i,(a,b) in enumerate([('01','Finanzas e inversión'),('02','Solver y pronósticos'),('03','Excel e inteligencia artificial')]):
    yy=862+i*66;D.text((126,yy),a,font=font(25,True),fill='#8fdef0');D.text((198,yy-2),b,font=font(32),fill='#e9f6fa')
D.text((125,1175),'PROCESAMIENTO LOCAL  /  CÓDIGO ABIERTO',font=font(22,True),fill='#94cddd')
D.text((1030,1086),'Interfaz real de FINOVA · Órbita Estudio (datos ficticios)',font=font(26),fill='#d6eef3')
im=im.convert('RGB');im.save(out/'portada.png',optimize=True)
small=im.resize((1280,640),Image.Resampling.LANCZOS)
for q in [94,90,85,80,75]:
    small.save(out/'social-preview.jpg',quality=q,optimize=True,subsampling=0)
    if (out/'social-preview.jpg').stat().st_size<950000:break
assert (out/'social-preview.jpg').stat().st_size<1000000
print('Portada y social preview creados.')
