# Contenido de la semana del 14/12 al 19/12/2026: posts, historias (todas automáticas, sin stickers) y reels.
# Uso: python3 herramientas/semana-2026-12-14.py <carpeta_salida>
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
    return ILU['calendario'](w, dias=(24, 25, 31), mes='DICIEMBRE', inicio=1, total=31)
ILU['caldic'] = cal_dic

POSTS = {
'2026-12-14-post-promo-que-deja-ganancia': ('verde', f'''{ilu('etiqueta', 260)}
<div class="eye" style="margin-top:220px">Precios que dejan ganancia</div>
<h1 style="font-size:80px">Antes de poner<br><em>20% OFF</em>,<br>hacé esta cuenta</h1>
<div class="caja" style="margin-top:34px;font-size:32px">Precio <b>$10.000</b> · costo <b>$6.000</b> → ganás <b>$4.000</b><br>Con 20% OFF: precio <b>$8.000</b> · costo <b>$6.000</b> → ganás <b>$2.000</b></div>
<div class="lista" style="gap:14px;margin-top:30px">
<div class="it"><i>!</i><span>El descuento sale de tu ganancia, no del precio<small>En este ejemplo, ganás la mitad por cada venta</small></span></div>
<div class="it"><i>✓</i><span>Para ganar lo mismo, tenés que vender el doble</span></div>
</div>
<div class="pie"><span>Ebook N.º 4</span><span class="pill">Precios que dejan ganancia</span></div>'''),
'2026-12-15-post-fechas-de-entrega-whatsapp': ('papel', f'''{ilu('celular', 260)}
<div class="eye" style="margin-top:220px">Mensaje para copiar</div>
<h1 style="font-size:76px">Fechas de entrega<br>de fin de año,<br><em>en un mensaje</em></h1>
<div class="caja" style="margin-top:30px;font-size:31px">“¡Hola! Te cuento cómo trabajamos estas fiestas 🎄<br>📦 Pedidos para Navidad: hasta el <b>[día]</b><br>🚚 Envíos: <b>[días y zonas]</b><br>⛔ No hacemos entregas: <b>[días]</b><br>¿Querés que te reserve el tuyo?”</div>
<p class="sub" style="font-size:29px;margin-top:22px">Completá los corchetes y guardalo como respuesta rápida en WhatsApp Business.</p>
<div class="pie" style="color:#1F3D2B"><span>Guardalo 📌</span><span class="pill">Ebook N.º 5 · WhatsApp e Instagram</span></div>'''),
'2026-12-16-post-comercios-enero': ('mostaza', f'''{ilu('comercio', 270)}
<div class="eye" style="margin-top:220px">Cómo venderle a comercios</div>
<h1 style="font-size:78px">¿Querés entrar<br>a un comercio?<br><em>Llevá esto</em></h1>
<div class="lista" style="gap:16px">
<div class="it"><i>1</i><span>Lista de precios mayoristas<small>Clara, impresa o en PDF, con fecha</small></span></div>
<div class="it"><i>2</i><span>Una muestra del producto<small>Que lo puedan ver y tocar</small></span></div>
<div class="it"><i>3</i><span>Tus condiciones<small>Compra mínima, formas de pago y plazos de entrega</small></span></div>
<div class="it"><i>4</i><span>Cómo reponen<small>A quién te escriben y en cuántos días llega</small></span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Ebook N.º 6</span><span class="pill">Cómo venderle a comercios</span></div>'''),
'2026-12-17-post-cierre-de-ano-equipo': ('verde', f'''{ilu('checklist', 260)}
<div class="eye" style="margin-top:220px">Equipo Visión Alfa</div>
<h1 style="font-size:78px">La reunión de<br>cierre de año,<br>en <em>3 preguntas</em></h1>
<div class="lista" style="gap:16px">
<div class="it"><i>1</i><span>¿Qué nos salió bien este año?</span></div>
<div class="it"><i>2</i><span>¿Qué nos trabó o nos costó?</span></div>
<div class="it"><i>3</i><span>¿Qué cambiamos para enero?<small>Y quién se ocupa de cada cosa</small></span></div>
</div>
<p class="sub" style="font-size:30px;margin-top:30px">Si querés hacerla con alguien que guíe la conversación: <b style="color:#E3A82B">Marcelo De los Santos</b>, coach ontológico, hace sesiones grupales para equipos.</p>
<div class="pie"><span>Link en la bio → Equipo</span><span class="pill">$60.000 · sesión de 1 hora</span></div>'''),
'2026-12-18-post-asesoria-plan-enero': ('papel', f'''{ilu('laptop', 270)}
<div class="eye" style="margin-top:220px">Asesoría con Flor</div>
<h1 style="font-size:80px">Una hora para<br>ordenar tu<br><em>emprendimiento</em></h1>
<div class="lista" style="gap:14px">
<div class="it"><i>✓</i><span>Revisamos juntos tu caso<small>Qué vendés, a qué precio y por dónde</small></span></div>
<div class="it"><i>✓</i><span>Respondo tus dudas puntuales</span></div>
<div class="it"><i>✓</i><span>Armamos los próximos pasos</span></div>
<div class="it"><i>✓</i><span>Videollamada · lunes a viernes de 17 a 20 hs</span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Link en la bio → Planes</span><span class="pill">$60.000 la hora</span></div>'''),
}


# ---------- HISTORIAS 1080x1920 (todas automáticas, sin stickers) ----------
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
.url{margin-top:40px;font-family:'Inter Display';font-weight:800;font-size:50px;letter-spacing:-.01em}
'''
def lista(items):
    return '<div class="lista">' + ''.join(f'<div class="it"><i>{n}</i><span>{t}</span></div>' for n, t in items) + '</div>'

def cta(t):
    return f'<div class="pill cta">{t}</div>'

HIST = [
# Lunes 14/12: 10:30 y 19:30
('2026-12-14-a-historia-promo-20-off', 'papel', '<div class="eye">Post nuevo</div><h1>Antes del <em>20% OFF</em>,<br>la cuenta</h1>' + foto(f'{OUT}/2026-12-14-post-promo-que-deja-ganancia.png', 560, 700) + cta('Hacela con tus números')),
('2026-12-14-b-historia-prompt-promo', 'mostaza', f'''{ilu('robot', 260)}<div class="eye">Prompt para copiar</div><h1>Que la IA te<br>arme la <em class="v" style="color:#F4F3EE">cuenta</em></h1><div class="caja">“Vendo <b>[producto]</b> a <b>[precio]</b> y me cuesta <b>[costo]</b>. Si hago <b>[X]%</b> de descuento, ¿cuánto gano por unidad y cuántas tengo que vender para ganar lo mismo que sin descuento? Mostrame la cuenta paso a paso.”</div><p class="pista">Revisá vos cada número antes de decidir la promo.</p>'''),
# Martes 15/12: 12:00 y 18:30
('2026-12-15-a-historia-antes-de-prometer', 'verde', f'''{ilu('caldic', 280)}<div class="eye">Mini lista</div><h1>Antes de prometer<br>“llega para <em>Navidad</em>”:</h1>''' + lista([('1','Definí el último día que tomás pedidos'),('2','Anotá los días sin entregas: 24, 25, 31 y 1'),('3','Preguntá cuánto tarda el correo o el cadete esas semanas')]) + '<p class="pista">Con eso armás el mensaje del post de hoy a las 18.</p>'),
('2026-12-15-b-historia-fechas-de-entrega', 'papel', '<div class="eye">Post nuevo</div><h1>Tus fechas de<br>entrega, <em>claras</em></h1>' + foto(f'{OUT}/2026-12-15-post-fechas-de-entrega-whatsapp.png', 560, 700) + cta('Copiá el mensaje del post')),
# Miércoles 16/12: 10:30 y 19:30
('2026-12-16-a-historia-comercios', 'verde', '<div class="eye">Post nuevo</div><h1>Qué llevar<br>a un <em>comercio</em></h1>' + foto(f'{OUT}/2026-12-16-post-comercios-enero.png', 560, 700) + cta('¿Te falta alguna? Contame en el post')),
('2026-12-16-b-historia-test-perfil', 'mostaza', f'''{ilu('lupa', 270)}<div class="eye">Recurso gratis</div><h1>Descubrí tu<br>perfil de <em class="v" style="color:#F4F3EE">competencias</em></h1>''' + lista([('10','preguntas cortas'),('✓','Conector/a, Organizador/a, Creativo/a o Resolutivo/a'),('✓','Tus fortalezas y cómo contarlas en el CV y la entrevista')]) + '<div class="url">visionalfa.github.io/perfil.html</div><p class="pista" style="margin-top:20px">O link en la bio → Recursos. Es orientativo, no es un test psicológico.</p>'),
# Jueves 17/12: 12:00 y 18:30
('2026-12-17-a-historia-reunion-que-sirve', 'papel', f'''{ilu('checklist', 260)}<div class="eye">Tip</div><h1>Una reunión de<br>cierre que <em>sirve</em></h1>''' + lista([('1','30 minutos, con horario de inicio y de fin'),('2','Todos hablan, no solo quien la organiza'),('3','Terminan con acuerdos anotados y un responsable para cada uno')]) + '<p class="pista">Las 3 preguntas para guiarla, en el post de hoy a las 18.</p>'),
('2026-12-17-b-historia-cierre-equipo', 'verde', '<div class="eye">Post nuevo</div><h1>Cierre de año<br>con tu <em>equipo</em></h1>' + foto(f'{OUT}/2026-12-17-post-cierre-de-ano-equipo.png', 560, 700) + cta('Link en la bio → Equipo')),
# Viernes 18/12: 10:30 y 19:30
('2026-12-18-a-historia-asesoria', 'mostaza', '<div class="eye">Asesoría con Flor</div><h1>Una hora,<br><em class="v" style="color:#F4F3EE">tu caso</em></h1>' + foto(f'{OUT}/2026-12-18-post-asesoria-plan-enero.png', 560, 700) + cta('$60.000 · Link en la bio')),
('2026-12-18-b-historia-que-llevar-asesoria', 'papel', f'''{ilu('libros', 260)}<div class="eye">Para aprovechar la hora</div><h1>Antes de la<br>asesoría, <em>anotá</em>:</h1>''' + lista([('1','Qué vendés y a qué precio'),('2','Por dónde vendés hoy'),('3','Qué te está trabando'),('4','Qué querés lograr en enero')]) + '<p class="pista">Se reserva y se paga en la agenda de la web. Link en la bio → Planes.</p>'),
]


# ---------- REELS 1080x1920, 30 fps ----------
CSS_R = '''*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif}
.e{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 100px;opacity:0}
h1{font-family:'Inter Display';font-weight:800;letter-spacing:-.035em;line-height:1.02;font-size:116px;color:#F4F3EE}
h1 em{font-style:normal;color:#E3A82B} h1.dark{color:#1F3D2B} h1.dark em{color:#C98F17} h1 em.v{color:#F4F3EE}
.eye{font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:40px;color:#E3A82B;margin-bottom:30px} .eye.dark{color:#1F3D2B}
.sub{font-size:50px;line-height:1.3;margin-top:40px;color:#F4F3EE;opacity:.92} .sub.dark{color:#1F3D2B}
.letra{font-family:'Inter Display';font-weight:800;font-size:240px;line-height:1;color:#E3A82B} .letra.v{color:#1F3D2B}
.ilu{align-self:center;margin-bottom:50px} .ilu svg{display:block}
.cta{margin-top:70px;align-self:flex-start;background:#E3A82B;color:#1F3D2B;border-radius:999px;padding:30px 54px;font-weight:800;font-size:48px}
.barra{position:absolute;left:0;bottom:0;height:14px;background:#E3A82B}
'''
def rilu(n, w=420):
    return f'<div class="ilu">{ILU[n](w)}</div>'

REELS = {
'2026-12-16-reel-antes-del-20-off': [
 (0.0, 3.0, '#1F3D2B', rilu('etiqueta', 400) + '<div class="eye">Promo de fin de año</div><h1>¿Vas a poner<br><em>20% OFF</em>?</h1>'),
 (3.0, 6.0, '#F4F3EE', '<div class="letra">1</div><h1 class="dark">Hoy ganás<br><em>$4.000</em><br>por venta</h1><p class="sub dark">Precio $10.000, costo $6.000.</p>'),
 (6.0, 9.0, '#E3A82B', '<div class="letra v">2</div><h1 class="dark">Con 20% OFF<br>ganás <em class="v">$2.000</em></h1><p class="sub dark">El costo no baja.</p>'),
 (9.0, 12.0, '#F4F3EE', '<div class="letra">3</div><h1 class="dark">Para ganar<br>lo mismo, vendés<br>el <em>doble</em></h1>'),
 (12.0, 15.0, '#1F3D2B', rilu('libros', 340) + '<h1>Hacé la cuenta<br><em>antes</em></h1><p class="sub">Ebook N.º 4<br>Precios que dejan ganancia</p><div class="cta">Link en la bio</div>'),
],
'2026-12-19-reel-fechas-de-entrega': [
 (0.0, 3.0, '#1F3D2B', rilu('caldic', 400) + '<div class="eye">Antes de prometer</div><h1>“Llega para<br><em>Navidad</em>”</h1>'),
 (3.0, 6.0, '#F4F3EE', '<div class="letra">1</div><h1 class="dark">Poné un<br><em>último día</em><br>de pedidos</h1>'),
 (6.0, 9.0, '#E3A82B', '<div class="letra v">2</div><h1 class="dark">Avisá qué días<br><em class="v">no hay</em><br>entregas</h1>'),
 (9.0, 12.0, '#F4F3EE', '<div class="letra">3</div><h1 class="dark">Dejalo en una<br><em>respuesta</em><br>rápida</h1><p class="sub dark">En WhatsApp Business.</p>'),
 (12.0, 15.0, '#1F3D2B', rilu('celular', 340) + '<h1>El mensaje<br>está en el <em>post</em></h1><p class="sub">Ebook N.º 5<br>Vender por WhatsApp e Instagram</p><div class="cta">Link en la bio</div>'),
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
