# Contenido de la semana del 7/12 al 12/12/2026: posts, historias (todas automáticas, sin stickers) y reels.
# Uso: python3 herramientas/semana-2026-12-07.py <carpeta_salida>
# Genera los archivos con el nombre final que van en redes/ (AAAA-MM-DD-...).
from playwright.sync_api import sync_playwright
import sys, os, base64, subprocess, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from ilustraciones import ILU

OUT = sys.argv[1]
REDES = os.path.join(os.path.dirname(__file__), '..', 'redes')

def logo(a='#F4F3EE', b='#E3A82B', w=64):
    return f'<svg width="{w}" height="{int(w*.75)}" viewBox="0 8 64 48"><path d="M4 14 L17 50 L30 14" fill="none" stroke="{a}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M34 50 L47 14 L60 50" fill="none" stroke="{b}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def marca(cls):
    a, b = {'verde': ('#F4F3EE', '#E3A82B'), 'papel': ('#1F3D2B', '#E3A82B'), 'mostaza': ('#1F3D2B', '#F4F3EE')}[cls]
    return f'<div class="marca">{logo(a, b)}visión alfa</div>'

def ilu(nombre, w, estilo=''):
    return f'<div class="ilu" style="{estilo}">{ILU[nombre](w)}</div>'

def foto(path, ancho=600, alto=750):
    # Marcador: la imagen se incrusta al renderizar (puede ser un post que se genera en este mismo script)
    return f'<div class="post" style="width:{ancho}px;height:{alto}px"><img src="@@{path}@@"></div>'

def incrustar(html):
    import re
    def r(m):
        path = m.group(1); ext = 'jpeg' if path.endswith('.jpg') else 'png'
        return f'data:image/{ext};base64,' + base64.b64encode(open(path, 'rb').read()).decode()
    return re.sub(r'@@(.+?)@@', r, html)

COMUN = '''*{box-sizing:border-box;margin:0}
body{font-family:Inter,sans-serif;overflow:hidden}
.verde{background:#1F3D2B;color:#F4F3EE}.papel{background:#F4F3EE;color:#16231B}.mostaza{background:#E3A82B;color:#1F3D2B}
.marca{display:flex;align-items:center;gap:16px;font-family:'Inter Display';font-weight:800;font-size:36px;letter-spacing:-.02em}
.eye{font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:30px;color:#E3A82B}
.papel .eye{color:#C98F17}.mostaza .eye{color:#1F3D2B}
h1{font-family:'Inter Display';font-weight:800;letter-spacing:-.035em;line-height:1.0;margin-top:22px}
h1 em{font-style:normal;color:#E3A82B}.papel h1{color:#1F3D2B}.papel h1 em{color:#C98F17}.mostaza h1 em{color:#F4F3EE}
.sub{line-height:1.35;opacity:.92}
.caja{border-radius:32px;padding:38px 44px;line-height:1.35}
.verde .caja{background:rgba(244,243,238,.08);border:2px solid rgba(244,243,238,.2)}
.papel .caja{background:#fff;border:2px solid #DAD8CF}
.mostaza .caja{background:rgba(31,61,43,.08);border:2px solid rgba(31,61,43,.25)}
.caja b{color:#E3A82B}.papel .caja b{color:#C98F17}.mostaza .caja b{color:#1F3D2B}
.lista{display:flex;flex-direction:column}
.it{display:flex;gap:24px;align-items:flex-start;line-height:1.3}
.it i{flex:none;font-style:normal;border-radius:50%;background:#E3A82B;color:#1F3D2B;display:flex;align-items:center;justify-content:center;font-family:'Inter Display';font-weight:800}
.papel .it i,.mostaza .it i{background:#1F3D2B;color:#E3A82B}
.it small{display:block;opacity:.75;font-size:.78em;margin-top:4px}
.pill{background:#E3A82B;color:#1F3D2B;border-radius:999px;font-weight:800}
.papel .pill,.mostaza .pill{background:#1F3D2B;color:#F4F3EE}
.ilu svg{display:block}
.post{border-radius:28px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.35);align-self:center;transform:rotate(-2deg)}
.post img{width:100%;height:100%;display:block;object-fit:cover}
'''

# ---------- POSTS 1080x1350 ----------
CSS_POST = COMUN + '''body{width:1080px;height:1350px}
.p{width:1080px;height:1350px;padding:84px 86px;display:flex;flex-direction:column;position:relative}
.eye{margin-top:44px} h1{font-size:92px}
.sub{font-size:36px;margin-top:26px;max-width:880px}
.lista{gap:20px;margin-top:36px} .it{font-size:34px} .it i{width:56px;height:56px;font-size:26px}
.pie{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:600}
.pill{padding:18px 32px;font-size:28px}
.ilu{position:absolute;right:60px;top:56px}
'''
def cal_dic(w):
    return ILU['calendario'](w, dias=(), mes='DICIEMBRE', inicio=1, total=31)
ILU['caldic'] = cal_dic

POSTS = {
'2026-12-07-post-lo-que-no-le-delego-a-la-ia': ('verde', f'''{ilu('robot', 260)}
<div class="eye" style="margin-top:220px">IA para vender más</div>
<h1 style="font-size:80px">4 cosas que<br><em>no le delego</em><br>a la IA</h1>
<div class="lista" style="gap:16px">
<div class="it"><i>1</i><span>Los precios y las cuentas<small>Los reviso yo, número por número</small></span></div>
<div class="it"><i>2</i><span>Lo que le prometo al cliente<small>Plazos, stock y envíos: solo lo que puedo cumplir</small></span></div>
<div class="it"><i>3</i><span>Un reclamo<small>Primero lo leo y lo entiendo; después pido ayuda con el texto</small></span></div>
<div class="it"><i>4</i><span>Los datos de mis clientes<small>No pego nombres, teléfonos ni direcciones</small></span></div>
</div>
<div class="pie"><span>Ebook N.º 1</span><span class="pill">IA para vender más</span></div>'''),
'2026-12-08-post-tu-oferta-clara': ('papel', f'''{ilu('etiqueta', 270)}
<div class="eye" style="margin-top:220px">Emprender desde cero</div>
<h1 style="font-size:80px">Tu oferta<br>clara en<br><em>5 respuestas</em></h1>
<div class="lista" style="gap:16px">
<div class="it"><i>1</i><span>¿Qué vendés exactamente?<small>Tamaño, cantidad, variantes</small></span></div>
<div class="it"><i>2</i><span>¿Para quién es?<small>Una persona concreta, no “para todos”</small></span></div>
<div class="it"><i>3</i><span>¿Cuánto sale y qué incluye?</span></div>
<div class="it"><i>4</i><span>¿Cómo se compra?<small>WhatsApp, link de pago, local</small></span></div>
<div class="it"><i>5</i><span>¿Cuándo y cómo lo recibe?</span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Ebook N.º 2</span><span class="pill">Emprender desde cero</span></div>'''),
'2026-12-09-post-carla-orientacion-vocacional': ('mostaza', f'''{ilu('libros', 270)}
<div class="eye" style="margin-top:220px">Equipo Visión Alfa</div>
<h1 style="font-size:76px">¿Terminás el<br>secundario y no<br>sabés <em>qué seguir</em>?</h1>
<p class="sub" style="font-size:32px">Orientación vocacional con <b>Carla Tanzi</b>, psicóloga.</p>
<div class="lista" style="gap:14px;margin-top:26px">
<div class="it"><i>✓</i><span>Descubrir tus intereses y habilidades</span></div>
<div class="it"><i>✓</i><span>Conocer opciones de estudio y trabajo</span></div>
<div class="it"><i>✓</i><span>1 sesión semanal de 1 hora, durante 6 a 8 semanas</span></div>
<div class="it"><i>✓</i><span>Lunes, miércoles y jueves de 8 a 12 hs</span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Link en la bio → Equipo</span><span class="pill">$60.000 por sesión</span></div>'''),
'2026-12-10-post-revisa-tu-publicacion-con-ia': ('verde', f'''{ilu('celular', 260)}
<div class="eye" style="margin-top:220px">Prompt para copiar</div>
<h1 style="font-size:78px">Antes de publicar,<br>que la IA <em>revise</em><br>tu posteo</h1>
<div class="caja" style="margin-top:34px;font-size:33px">“Te paso el texto de una publicación para vender <b>[producto]</b>. Decime si se entiende <b>qué vendo</b>, <b>cuánto sale</b> y <b>cómo se compra</b>. Si falta algo, marcámelo y proponeme una versión más corta.”</div>
<p class="sub" style="font-size:30px">Pegás tu texto abajo del prompt, leés lo que te marca y decidís vos qué cambiar.</p>
<div class="pie"><span>Guardalo 📌</span><span class="pill">Ebook N.º 1 · IA para vender más</span></div>'''),
'2026-12-11-post-web-acompanamiento': ('papel', f'''{ilu('laptop', 270)}
<div class="eye" style="margin-top:220px">Tu web automatizada</div>
<h1 style="font-size:78px">Una web como<br>la mía, armada<br><em>juntos con IA</em></h1>
<div class="lista" style="gap:14px">
<div class="it"><i>✓</i><span>8 horas de reuniones<small>4 encuentros de 2 horas, de lunes a viernes de 17 a 20 hs</small></span></div>
<div class="it"><i>✓</i><span>La armamos paso a paso<small>Si algo se traba, lo resolvemos juntos con IA</small></span></div>
<div class="it"><i>✓</i><span>Acceso ilimitado a todos los ebooks</span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Link en la bio → Equipo</span><span class="pill">$250.000 · pago único</span></div>'''),
}


# ---------- HISTORIAS 1080x1920 ----------
# Zonas seguras: ~250px libres arriba y abajo. Las interactivas dejan un hueco() para el sticker.
CSS_H = COMUN + '''body{width:1080px;height:1920px}
.s{width:1080px;height:1920px;padding:330px 90px 300px;display:flex;flex-direction:column;justify-content:center;position:relative}
.s>.marca{position:absolute;left:90px;top:250px}
.eye{margin-top:40px;font-size:32px} h1{font-size:100px}
.sub{font-size:42px;margin-top:34px}
.caja{margin-top:44px;font-size:40px}
.lista{gap:28px;margin-top:44px} .it{font-size:40px} .it i{width:64px;height:64px;font-size:30px}
.cta{margin-top:56px;align-self:flex-start;padding:26px 44px;font-size:38px}
.pista{margin-top:46px;font-size:36px;font-weight:600;opacity:.75}
.ilu{align-self:center;margin-top:30px}
.post{margin-top:44px}
'''
def hueco(txt, h=380):
    return f'<p class="pista">{txt}</p><div style="height:{h}px"></div>'

def lista(items):
    return '<div class="lista">' + ''.join(f'<div class="it"><i>{n}</i><span>{t}</span></div>' for n, t in items) + '</div>'

def cta(t):
    return f'<div class="pill cta">{t}</div>'

HIST = [
# Lunes 7/12: 10:30 y 19:30
('2026-12-07-a-historia-no-le-delego', 'papel', '<div class="eye">Post nuevo</div><h1>Lo que <em>no</em> le<br>delego a la IA</h1>' + foto(f'{OUT}/2026-12-07-post-lo-que-no-le-delego-a-la-ia.png', 560, 700) + cta('¿Agregarías otra? Dejala en el post')),
('2026-12-07-b-historia-que-chequear', 'mostaza', f'''{ilu('robot', 280)}<div class="eye">Prompt para copiar</div><h1>Que la IA te diga<br>qué <em class="v" style="color:#F4F3EE">revisar</em></h1><div class="caja">“Antes de mandar este mensaje a un cliente, marcame <b>todos los datos que tengo que chequear yo</b>: precios, fechas, plazos de entrega y stock.”</div><p class="pista">Pegás el mensaje abajo del prompt y repasás uno por uno.</p>'''),
# Martes 8/12: 12:00 y 18:30
('2026-12-08-a-historia-oferta-en-3-lineas', 'verde', f'''{ilu('etiqueta', 260)}<div class="eye">Prompt para copiar</div><h1>Tu oferta<br>en <em>3 líneas</em></h1><div class="caja">“Vendo <b>[producto]</b> a <b>[precio]</b>. Es para <b>[quién]</b> y lo entrego <b>[cómo y cuándo]</b>. Escribime la oferta en 3 líneas cortas, en tono cercano, para la bio o una publicación.”</div><p class="pista">Si no podés completar algún corchete, ahí está lo que te falta definir.</p>'''),
('2026-12-08-b-historia-tu-oferta', 'papel', '<div class="eye">Post nuevo</div><h1>Tu oferta clara<br>en <em>5 respuestas</em></h1>' + foto(f'{OUT}/2026-12-08-post-tu-oferta-clara.png', 560, 700) + cta('Guardalo 📌')),
# Miércoles 9/12: 10:30 y 19:30
('2026-12-09-a-historia-carla', 'verde', '<div class="eye">Equipo Visión Alfa</div><h1>¿Qué seguir?<br>Con <em>Carla</em></h1>' + foto(f'{OUT}/2026-12-09-post-carla-orientacion-vocacional.png', 560, 700) + cta('Link en la bio → Equipo')),
('2026-12-09-b-historia-antes-de-elegir', 'papel', f'''{ilu('checklist', 280)}<div class="eye">Mini lista</div><h1>Antes de elegir<br>qué <em>estudiar</em>, anotá:</h1>''' + lista([('1','Qué tareas disfrutás hacer'),('2','Qué te sale fácil y te piden seguido'),('3','Cómo te imaginás un día de trabajo'),('4','Qué opciones hay cerca o a distancia')]) + '<p class="pista">Para pensarlo con alguien, Carla Tanzi acompaña ese proceso. Link en la bio → Equipo.</p>'),
# Jueves 10/12: 12:00 y 18:30
('2026-12-10-a-historia-tres-respuestas', 'mostaza', f'''{ilu('celular', 260)}<div class="eye">Dato</div><h1>Toda publicación<br>que vende <em class="v" style="color:#F4F3EE">responde:</em></h1>''' + lista([('1','¿Qué es?'),('2','¿Cuánto sale?'),('3','¿Cómo lo compro?')]) + '<p class="pista">Si falta alguna, la persona tiene que escribirte para preguntar, y no todos lo hacen.</p>'),
('2026-12-10-b-historia-revisa-tu-posteo', 'verde', '<div class="eye">Post nuevo</div><h1>Que la IA revise<br>tu <em>posteo</em></h1>' + foto(f'{OUT}/2026-12-10-post-revisa-tu-publicacion-con-ia.png', 560, 700) + cta('Copiá el prompt del post')),
# Viernes 11/12: 10:30 y 19:30
('2026-12-11-a-historia-web-juntos', 'papel', '<div class="eye">Tu web automatizada</div><h1>Tu web,<br>armada <em>juntos</em></h1>' + foto(f'{OUT}/2026-12-11-post-web-acompanamiento.png', 560, 700) + cta('$250.000 · Link en la bio')),
('2026-12-11-b-historia-como-se-reserva', 'mostaza', f'''{ilu('caldic', 280)}<div class="eye">Cómo se reserva</div><h1>El acompañamiento,<br><em class="v" style="color:#F4F3EE">paso a paso</em></h1>''' + lista([('1','Reservás y pagás la primera reunión en la agenda de la web'),('2','Las siguientes las reservás con el mismo mail, sin cargo'),('3','4 encuentros de 2 horas, de lunes a viernes de 17 a 20 hs'),('4','Y tenés acceso ilimitado a todos los ebooks')]) + '<p class="pista">Link en la bio → Equipo.</p>'),
]


# ---------- REELS 1080x1920, 30 fps ----------
CSS_R = '''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif}
.e{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 100px;opacity:0}
h1{font-family:'Inter Display';font-weight:800;letter-spacing:-.035em;line-height:1.02;font-size:116px;color:#F4F3EE}
h1 em{font-style:normal;color:#E3A82B} h1.dark{color:#1F3D2B} h1.dark em{color:#C98F17} h1 em.v{color:#F4F3EE}
.eye{font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:40px;color:#E3A82B;margin-bottom:30px} .eye.dark{color:#1F3D2B}
.sub{font-size:50px;line-height:1.3;margin-top:40px;color:#F4F3EE;opacity:.92} .sub.dark{color:#1F3D2B}
.ej{margin-top:44px;background:#fff;border-left:14px solid #E3A82B;border-radius:28px;padding:34px 40px;font-size:42px;line-height:1.35;color:#16231B}
.letra{font-family:'Inter Display';font-weight:800;font-size:240px;line-height:1;color:#E3A82B} .letra.v{color:#1F3D2B}
.ilu{align-self:center;margin-bottom:50px} .ilu svg{display:block}
.cta{margin-top:70px;align-self:flex-start;background:#E3A82B;color:#1F3D2B;border-radius:999px;padding:30px 54px;font-weight:800;font-size:48px}
.barra{position:absolute;left:0;bottom:0;height:14px;background:#E3A82B}
'''
def rilu(n, w=420):
    return f'<div class="ilu">{ILU[n](w)}</div>'

REELS = {
'2026-12-09-reel-no-le-delego-a-la-ia': [
 (0.0, 3.0, '#1F3D2B', rilu('robot', 420) + '<div class="eye">Uso IA para vender, pero</div><h1>3 cosas que<br><em>no le delego</em></h1>'),
 (3.0, 6.0, '#F4F3EE', '<div class="letra">1</div><h1 class="dark">Los <em>precios</em><br>y las cuentas</h1><p class="sub dark">Los reviso yo, uno por uno.</p>'),
 (6.0, 9.0, '#E3A82B', '<div class="letra v">2</div><h1 class="dark">Lo que le<br><em class="v">prometo</em><br>al cliente</h1><p class="sub dark">Plazos, stock y envíos.</p>'),
 (9.0, 12.0, '#F4F3EE', '<div class="letra">3</div><h1 class="dark">Los datos de<br>mis <em>clientes</em></h1><p class="sub dark">No los pego en el chat.</p>'),
 (12.0, 15.0, '#1F3D2B', rilu('libros', 340) + '<h1>Cómo usarla<br>y dónde <em>frenar</em></h1><p class="sub">Ebook N.º 1<br>IA para vender más</p><div class="cta">Link en la bio</div>'),
],
'2026-12-12-reel-revisa-tu-posteo': [
 (0.0, 3.0, '#1F3D2B', rilu('celular', 400) + '<div class="eye">Antes de publicar</div><h1>Tu posteo<br>tiene que<br><em>responder<br>3 cosas</em></h1>'),
 (3.0, 6.0, '#F4F3EE', '<div class="letra">1</div><h1 class="dark">¿Qué es<br><em>exactamente</em>?</h1><p class="sub dark">Tamaño, cantidad, variantes.</p>'),
 (6.0, 9.0, '#E3A82B', '<div class="letra v">2</div><h1 class="dark">¿Cuánto<br><em class="v">sale</em>?</h1><p class="sub dark">Y qué incluye.</p>'),
 (9.0, 12.0, '#F4F3EE', '<div class="letra">3</div><h1 class="dark">¿Cómo<br>lo <em>compro</em>?</h1><p class="sub dark">WhatsApp, link de pago o local.</p>'),
 (12.0, 15.0, '#1F3D2B', rilu('robot', 340) + '<h1>Pedile a la IA<br>que lo <em>revise</em></h1><p class="sub">El prompt está en el post del jueves.</p><div class="cta">Link en la bio</div>'),
],
}

def navegador(pw):
    try:
        return pw.chromium.launch()
    except Exception:
        return pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')

def reel(p, nombre, esc, fps=30):
    dur = esc[-1][1]
    html = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS_R + '</style></head><body>'
    for i, (a, b, bg, h) in enumerate(esc):
        html += f'<div class="e" id="e{i}" style="background:{bg}">{h}</div>'
    html += '<div class="barra" id="barra"></div></body></html>'
    js = '''(t)=>{const E=%s;const ease=x=>1-Math.pow(1-x,3);
E.forEach(([a,b],i)=>{const el=document.getElementById('e'+i);
 if(t<a||t>=b){el.style.opacity=0;return} el.style.opacity=1;
 [...el.children].forEach((k,j)=>{const d=a+0.12*j;const p=Math.min(1,Math.max(0,(t-d)/0.45));const e=ease(p);
   k.style.opacity=e;k.style.transform=`translateY(${(1-e)*60}px)`;});
 const sal=Math.min(1,Math.max(0,(b-t)/0.25)); if(i<E.length-1) el.style.opacity=sal;});
document.getElementById('barra').style.width=(t/%s*100)+'%%';}''' % ([[a, b] for a, b, _, _ in esc], dur)
    p.set_viewport_size({'width': 1080, 'height': 1920})
    p.set_content(html); p.wait_for_timeout(300)
    tmp = tempfile.mkdtemp()
    for f in range(int(dur * fps)):
        p.evaluate(js, f / fps); p.screenshot(path=f'{tmp}/f{f:04d}.jpg', type='jpeg', quality=92)
    # Portada: primera escena ya armada
    p.evaluate(js, 1.6); p.screenshot(path=f'{OUT}/{nombre}-portada.jpg', type='jpeg', quality=92)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', f'{tmp}/f%04d.jpg', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                    '-shortest', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-crf', '20', '-c:a', 'aac', '-movflags', '+faststart', f'{OUT}/{nombre}.mp4'], check=True)
    subprocess.run(['rm', '-rf', tmp])

solo = sys.argv[2] if len(sys.argv) > 2 else 'todo'
with sync_playwright() as pw:
    b = navegador(pw); p = b.new_page(viewport={'width': 1080, 'height': 1350})
    if solo in ('todo', 'posts'):
        for k, (cls, body) in POSTS.items():
            p.set_viewport_size({'width': 1080, 'height': 1350})
            p.set_content(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS_POST}</style></head><body><div class="p {cls}">{marca(cls)}{body}</div></body></html>')
            p.wait_for_timeout(200); p.screenshot(path=f'{OUT}/{k}.png'); print(k)
    if solo in ('todo', 'reels'):
        for k, esc in REELS.items():
            reel(p, k, esc); print(k)
    if solo in ('todo', 'historias'):
        for k, cls, body in HIST:
            p.set_viewport_size({'width': 1080, 'height': 1920})
            p.set_content(incrustar(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS_H}</style></head><body><div class="s {cls}">{marca(cls)}{body}</div></body></html>'))
            p.wait_for_timeout(200); p.screenshot(path=f'{OUT}/{k}.png'); print(k)
    b.close()
