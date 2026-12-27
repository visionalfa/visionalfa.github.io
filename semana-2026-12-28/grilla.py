# Grilla del feed (3 columnas, lo más nuevo arriba a la izquierda) y vista de las historias nuevas.
# Las publicaciones que están solo en Metricool (no se pueden bajar desde acá) van como cuadro claro u oscuro según su tono confirmado.
from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; f=lambda s:ImageFont.truetype(B,s)
A='../semana-2026-12-21/'
items=[('24/12','oscuro','Feliz Navidad'),('26/12',A+'reel-que-se-siente-portada-claro.jpg','Reel'),('27/12',A+'reel-asi-es-una-clase-portada-oscuro.jpg','Reel'),
('28/12','reel-mitos-portada-claro.jpg','Reel NUEVO'),('29/12','oscuro','Venir de a dos (Flor)'),('30/12','2026-12-30-post-que-es-claro.png','NUEVO'),
('31/12','oscuro','Feliz 2027 (Flor)'),('2/1','reel-clase-gratis-portada-claro.jpg','Reel NUEVO'),('3/1','2027-01-03-post-primera-clase-oscuro.png','NUEVO'),
('4/1','claro','Hábito nuevo (Flor)'),('7/1','oscuro','¿Sabías que? (Flor)'),('8/1','claro','Abrimos a las 8 (Flor)')][::-1]
tw,th,g=300,375,8
img=Image.new('RGB',(3*tw+4*g,80+4*(th+g)+g),'white'); d=ImageDraw.Draw(img)
d.text((g,14),'FEED · 24/12 al 8/1 (más nuevo arriba a la izquierda)',font=f(24),fill='#07090D')
d.text((g,48),'Cuadros lisos = ya cargado en Metricool, color según su tono',font=f(16),fill='#555')
for i,(fe,p,lab) in enumerate(items):
    x=g+(i%3)*(tw+g); y=80+(i//3)*(th+g)
    if p in('claro','oscuro'):
        d.rectangle([x,y,x+tw,y+th],fill='#F4F6FA' if p=='claro' else '#0C1630',outline='#C8CDD6')
        d.text((x+16,y+th//2-12),lab,font=f(20),fill='#07090D' if p=='claro' else 'white')
    else:
        im=Image.open(p).convert('RGB'); r=max(tw/im.width,th/im.height)
        im=im.resize((int(im.width*r)+1,int(im.height*r)+1)); l=(im.width-tw)//2; t=(im.height-th)//2
        img.paste(im.crop((l,t,l+tw,t+th)),(x,y))
        if 'NUEVO' in lab: d.rectangle([x+tw-104,y,x+tw,y+30],fill='#1565FF'); d.text((x+tw-96,y+4),'NUEVO',font=f(18),fill='white')
    d.rectangle([x,y,x+70,y+30],fill='black'); d.text((x+6,y+4),fe,font=f(18),fill='yellow')
img.save('grilla-feed-2027-01-08.jpg',quality=88)
hs=[('lun 28 13:38','2026-12-28-a-historia.png'),('mar 29 20:08','2026-12-29-b-historia.png'),('jue 31 13:38','2026-12-31-a-historia.png'),
    ('jue 31 20:08','2026-12-31-b-historia.png'),('vie 1/1 13:38','2027-01-01-a-historia.png'),('vie 1/1 20:08','2027-01-01-b-historia.png')]
w,h=300,533; v=Image.new('RGB',(6*w+7*g,80+h+g),'white'); d=ImageDraw.Draw(v)
d.text((g,14),'HISTORIAS NUEVAS (salen solas, sin stickers)',font=f(24),fill='#07090D')
for i,(t,p) in enumerate(hs):
    x=g+i*(w+g); v.paste(Image.open(p).convert('RGB').resize((w,h)),(x,80)); d.rectangle([x,80,x+160,110],fill='black'); d.text((x+6,84),t,font=f(18),fill='yellow')
v.save('historias-nuevas.jpg',quality=88); print('ok')
