# Vista previa total de la semana 14-20/12 (posteos ya cargados en Metricool en gris + carrusel nuevo)
from PIL import Image, ImageDraw, ImageFont
import textwrap, os
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; R=B.replace('Bold','Regular')
if not os.path.exists(R): R=B
fb=lambda s:ImageFont.truetype(B,s); fr=lambda s:ImageFont.truetype(R,s)
S='../serie-electrofitness-y/2026-12-20/electrofitness-y-oficina-{}.png'
dias=[('LUN 14/12','Posteo','"Con los años se pierde masa muscular, y entrenar fuerza ayuda a cuidarla..."'),
('MAR 15/12','Posteo','"No importa la edad ni cuánto hace que no entrenás..."'),
('MIÉ 16/12','Posteo','"¿Sabías que? El equipo tiene programas suaves de recuperación, como Capillary y Drenaje..."'),
('JUE 17/12','Posteo','"Abrimos a las 8. Antes del trabajo o a la tarde: 20 minutos y seguís con tu día."'),
('VIE 18/12','Reel','"Así se entrena en PowerFit: grupos reducidos, cada clase distinta y siempre acompañada..."'),
('SÁB 19/12','Posteo','"Correr en la barda. Subidas, bajadas y piedras..."'),
('DOM 20/12','Carrusel (5)','')]
cw,ch,pad=300,375,20; W=7*cw+8*pad; sh=int((cw//2-4)*16/9)
img=Image.new('RGB',(W,2000),'#F1EFE9'); d=ImageDraw.Draw(img)
d.text((pad,25),'POWERFIT · SEMANA DEL 14 AL 20 DE DICIEMBRE',font=fb(40),fill='#07090D')
d.text((pad,75),'Posteos 12:14 · Historias 13:38 y 20:08 (hora Argentina) · En gris: ya cargado en Metricool el 5/12 por Flor y su equipo (su imagen no se puede bajar desde acá)',font=fr(22),fill='#444')
y0=130; yy=y0+70
for i,(dia,tipo,txt) in enumerate(dias):
    x=pad+i*(cw+pad)
    d.text((x,y0),dia,font=fb(26),fill='#1565FF'); d.text((x,y0+34),f'12:14 · {tipo}',font=fr(20),fill='#07090D')
    if i==6:
        img.paste(Image.open(S.format(1)).convert('RGB').resize((cw,ch)),(x,yy))
        d.text((x,yy+ch+20),'NUEVO · serie',font=fb(18),fill='#1565FF'); d.text((x,yy+ch+46),'Sin historias (fin de semana)',font=fr(18),fill='#444')
        continue
    d.rectangle([x,yy,x+cw,yy+ch],fill='#9A9FA8')
    d.multiline_text((x+16,yy+20),'\n'.join(textwrap.wrap(txt,25)),font=fr(21),fill='white',spacing=6)
    if i<5:
        for j,h in enumerate(['13:38','20:08']):
            sx=x+j*(cw//2+4)
            d.text((sx,yy+ch+20),f'Historia {h}',font=fb(17),fill='#07090D')
            d.rectangle([sx,yy+ch+48,sx+cw//2-4,yy+ch+48+sh],fill='#B5B9C0')
            d.text((sx+10,yy+ch+60),'automática',font=fr(15),fill='white')
    else:
        d.text((x,yy+ch+20),'Sin historias (fin de semana)',font=fr(18),fill='#444')
yc=yy+ch+48+sh+40
d.text((pad,yc),'CARRUSEL DEL DOMINGO 20/12 · "ELECTROFITNESS Y OFICINA" (lo nuevo de esta semana)',font=fb(26),fill='#07090D')
cw2,ch2=(W-6*pad)//5,int((W-6*pad)//5*1.25)
for k in range(1,6):
    img.paste(Image.open(S.format(k)).convert('RGB').resize((cw2,ch2)),(pad+(k-1)*(cw2+pad),yc+45))
img=img.crop((0,0,W,yc+45+ch2+pad)); img.save('vista-previa-total.jpg',quality=88); print(img.size)
