# Vista previa total de la semana 21-27/12 (en gris lo ya cargado en Metricool por Flor y su equipo + lo nuevo)
from PIL import Image, ImageDraw, ImageFont
import textwrap, os
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; R=B.replace('Bold','Regular')
if not os.path.exists(R): R=B
fb=lambda s:ImageFont.truetype(B,s); fr=lambda s:ImageFont.truetype(R,s)
S='../serie-electrofitness-y/2026-12-23/electrofitness-y-suelo-pelvico-{}.png'
# (día, tipo, texto si está en gris, imagen nueva o None, historias: lista de (hora, ruta o None=ya cargada))
dias=[('LUN 21/12','Posteo','"No hace falta entrenar horas. Con dos clases de 20 minutos por semana..."',None,[('13:38',None),('20:08',None)]),
('MAR 22/12','Posteo','"Si lo venís pensando, este es el momento..."',None,[('13:38',None),('19:00',None)]),
('MIÉ 23/12','Carrusel (5)','',S.format(1),[('13:38',None),('20:08',None)]),
('JUE 24/12','Posteo','"¡Feliz Navidad! ... El 24 abrimos de 8 a 11 y el 25 descansamos."',None,[('07:30',None),('13:38','2026-12-24-a-historia.png')]),
('VIE 25/12','Reel','',"reel-que-se-siente-portada-claro.jpg",[('10:00',None),('20:08','2026-12-25-b-historia.png')]),
('SÁB 26/12','Reel','',"reel-asi-es-una-clase-portada-oscuro.jpg",[]),
('DOM 27/12','Carrusel (5)','"Electrofitness y baile" (cargado para este día)','../serie-electrofitness-y/2026-12-13/electrofitness-y-baile-1-clara.png',[])]
cw,ch,pad=300,375,20; W=7*cw+8*pad; sh=int((cw//2-4)*16/9)
img=Image.new('RGB',(W,2000),'#FFFFFF'); d=ImageDraw.Draw(img)
d.text((pad,25),'POWERFIT · SEMANA DEL 21 AL 27 DE DICIEMBRE',font=fb(40),fill='#07090D')
d.text((pad,75),'Posteos 12:14 (hora Argentina) · En gris: ya cargado en Metricool por Flor y su equipo (su imagen no se puede bajar desde acá) · NUEVO: agregado ahora',font=fr(22),fill='#444')
y0=130; yy=y0+70
for i,(dia,tipo,txt,ruta,hs) in enumerate(dias):
    x=pad+i*(cw+pad)
    d.text((x,y0),dia,font=fb(26),fill='#1565FF'); d.text((x,y0+34),f'12:14 · {tipo}',font=fr(20),fill='#07090D')
    if ruta:
        im=Image.open(ruta).convert('RGB'); r=max(cw/im.width,ch/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1))
        l=(im.width-cw)//2; t=(im.height-ch)//2; img.paste(im.crop((l,t,l+cw,t+ch)),(x,yy))
        lab='YA ESTABA' if i==6 else 'NUEVO'
        d.rectangle([x,yy,x+120,yy+30],fill='#07090D' if i==6 else '#1565FF'); d.text((x+8,yy+4),lab,font=fb(18),fill='white')
    else:
        d.rectangle([x,yy,x+cw,yy+ch],fill='#9A9FA8')
        d.multiline_text((x+16,yy+20),'\n'.join(textwrap.wrap(txt,25)),font=fr(21),fill='white',spacing=6)
    if not hs: d.text((x,yy+ch+20),'Sin historias (fin de semana)',font=fr(18),fill='#444')
    for j,(h,p) in enumerate(hs):
        sx=x+j*(cw//2+4)
        d.text((sx,yy+ch+20),f'Historia {h}',font=fb(17),fill='#1565FF' if p else '#07090D')
        if p: img.paste(Image.open(p).convert('RGB').resize((cw//2-4,sh)),(sx,yy+ch+48))
        else:
            d.rectangle([sx,yy+ch+48,sx+cw//2-4,yy+ch+48+sh],fill='#B5B9C0'); d.text((sx+10,yy+ch+60),'ya cargada',font=fr(15),fill='white')
yc=yy+ch+48+sh+40
d.text((pad,yc),'CARRUSEL DEL MIÉRCOLES 23/12 · "ELECTROFITNESS Y SUELO PÉLVICO" (serie)',font=fb(26),fill='#07090D')
cw2,ch2=(W-6*pad)//5,int((W-6*pad)//5*1.25)
for k in range(1,6):
    img.paste(Image.open(S.format(k)).convert('RGB').resize((cw2,ch2)),(pad+(k-1)*(cw2+pad),yc+45))
img=img.crop((0,0,W,yc+45+ch2+pad)); img.save('vista-previa-total.jpg',quality=88); print(img.size)
