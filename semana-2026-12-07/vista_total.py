# Vista previa total de la semana 7-13/12 (posteos ya cargados en Metricool en gris + carrusel nuevo)
from PIL import Image, ImageDraw, ImageFont
import textwrap, os
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; R=B.replace('Bold','Regular')
if not os.path.exists(R): R=B
fb=lambda s:ImageFont.truetype(B,s); fr=lambda s:ImageFont.truetype(R,s)
S='../serie-electrofitness-y/2026-12-13/electrofitness-y-baile-{}.png'
dias=[('LUN 7/12','Posteo','"Poco tiempo no es excusa. En 20 minutos el traje activa muchos músculos a la vez..."'),
('MAR 8/12','Posteo','"Fuerza sin cargar las articulaciones. El estímulo llega directo al músculo..."'),
('MIÉ 9/12','Posteo','"¿Sabías que? Brazos, piernas, glúteos, abdomen y espalda trabajan en el mismo ejercicio..."'),
('JUE 10/12','Posteo','"Un core fuerte se nota en el día a día: en la compu, al cargar las bolsas..."'),
('VIE 11/12','Posteo','"Electrofitness y ciclismo. Piernas más fuertes para pedalear..."'),
('SÁB 12/12','Reel','"20 minutos y seguís con tu día. Hombres y mujeres, cada uno a su ritmo."'),
('DOM 13/12','Carrusel (5)','')]
cw,ch,pad=300,375,20; W=7*cw+8*pad; sh=int((cw//2-4)*16/9)
img=Image.new('RGB',(W,2000),'#F1EFE9'); d=ImageDraw.Draw(img)
d.text((pad,25),'POWERFIT · SEMANA DEL 7 AL 13 DE DICIEMBRE',font=fb(40),fill='#07090D')
d.text((pad,75),'Posteos 12:14 · Historias 13:38 y 20:08 (hora Argentina) · En gris: ya cargado en Metricool el 5/12 (su imagen no se puede bajar desde acá)',font=fr(22),fill='#444')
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
d.text((pad,yc),'CARRUSEL DEL DOMINGO 13/12 · "ELECTROFITNESS Y BAILE" (lo nuevo de esta semana)',font=fb(26),fill='#07090D')
cw2,ch2=(W-6*pad)//5,int((W-6*pad)//5*1.25)
for k in range(1,6):
    img.paste(Image.open(S.format(k)).convert('RGB').resize((cw2,ch2)),(pad+(k-1)*(cw2+pad),yc+45))
img=img.crop((0,0,W,yc+45+ch2+pad)); img.save('vista-previa-total.jpg',quality=88); print(img.size)
