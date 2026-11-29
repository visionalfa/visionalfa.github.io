# Contenido de la semana del 30/11 al 5/12/2026: posts, historias (todas automáticas, sin stickers) y reels.
# Uso: python3 herramientas/semana-2026-11-30.py <carpeta_salida>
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
'2026-11-30-post-planilla-de-stock': ('verde', f'''{ilu('checklist', 260)}
<div class="eye" style="margin-top:220px">Excel para emprendedores</div>
<h1 style="font-size:80px">Tu planilla<br>de stock con<br><em>5 columnas</em></h1>
<div class="lista" style="gap:16px">
<div class="it"><i>1</i><span>Producto<small>Nombre o código, uno por fila</small></span></div>
<div class="it"><i>2</i><span>Stock actual<small>Lo que tenés hoy</small></span></div>
<div class="it"><i>3</i><span>Stock mínimo<small>El número en el que tenés que reponer</small></span></div>
<div class="it"><i>4</i><span>Costo por unidad<small>Para saber cuánta plata tenés en mercadería</small></span></div>
<div class="it"><i>5</i><span>Estado<small>Una fórmula que te avisa “Reponer”</small></span></div>
</div>
<div class="pie"><span>Ebook N.º 3</span><span class="pill">Excel para emprendedores</span></div>'''),
'2026-12-01-post-diciembre-checklist': ('papel', f'''{ilu('caldic', 280)}
<div class="eye" style="margin-top:220px">Fin de año</div>
<h1 style="font-size:80px">Para vender en<br><em>diciembre</em>,<br>dejá listo:</h1>
<div class="lista" style="gap:16px">
<div class="it"><i>1</i><span>Hasta qué día tomás pedidos<small>Y hasta cuándo entregás antes de las fiestas</small></span></div>
<div class="it"><i>2</i><span>El stock de lo que más sale<small>Revisalo antes de que se te termine</small></span></div>
<div class="it"><i>3</i><span>Mensajes guardados<small>Precios, envíos y medios de pago</small></span></div>
<div class="it"><i>4</i><span>Tus horarios de fin de año<small>En el perfil de Instagram y en WhatsApp</small></span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Guardalo 📌</span><span class="pill">¿Cuál te falta?</span></div>'''),
'2026-12-02-post-lo-que-mi-web-hace-sola': ('mostaza', f'''{ilu('laptop', 280)}
<div class="eye" style="margin-top:220px">Mi web, armada con IA</div>
<h1 style="font-size:80px">4 cosas que<br>mi web hace<br><em>sola</em></h1>
<div class="lista" style="gap:16px">
<div class="it"><i>1</i><span>Cobra con Mercado Pago</span></div>
<div class="it"><i>2</i><span>Entrega los ebooks<small>Apenas se acredita el pago, se leen desde Mi cuenta</small></span></div>
<div class="it"><i>3</i><span>Agenda los turnos<small>Asesorías y sesiones, sin ida y vuelta de mensajes</small></span></div>
<div class="it"><i>4</i><span>Manda los mails<small>Las confirmaciones salen automáticas</small></span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Ebook N.º 7</span><span class="pill">Tu web de ventas con IA</span></div>'''),
'2026-12-03-post-silvana-rrhh': ('verde', f'''{ilu('encuesta', 280)}
<div class="eye" style="margin-top:220px">Equipo Visión Alfa</div>
<h1 style="font-size:78px">¿Vas a sumar<br>a alguien a tu<br><em>emprendimiento?</em></h1>
<p class="sub" style="font-size:32px">Asesoría con <b>Silvana Cuevas</b>, técnica en Recursos Humanos.</p>
<div class="lista" style="gap:14px;margin-top:26px">
<div class="it"><i>✓</i><span>Perfil del puesto, búsqueda y entrevistas</span></div>
<div class="it"><i>✓</i><span>Recibir bien a quien entra y ordenar contratos, legajos y vacaciones</span></div>
<div class="it"><i>✓</i><span>1 hora · lunes, miércoles y viernes de 13 a 17 hs</span></div>
</div>
<div class="pie"><span>Link en la bio → Equipo</span><span class="pill">$60.000</span></div>'''),
'2026-12-04-post-recursos-primer-trabajo': ('papel', f'''{ilu('lupa', 280)}
<div class="eye" style="margin-top:220px">Recursos gratis</div>
<h1 style="font-size:80px">¿Buscás tu<br><em>primer trabajo</em>?<br>Todo gratis:</h1>
<div class="lista" style="gap:16px">
<div class="it"><i>1</i><span>Armador de CV<small>Completás tus datos y lo bajás en PDF</small></span></div>
<div class="it"><i>2</i><span>Test de perfil de competencias<small>10 preguntas para conocer tus fortalezas</small></span></div>
<div class="it"><i>3</i><span>Mensajes para postularte<small>Para mail, LinkedIn y WhatsApp</small></span></div>
<div class="it"><i>4</i><span>Cómo preparar la entrevista<small>Las preguntas de siempre y cómo responderlas</small></span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Sin registrarte</span><span class="pill">Link en la bio → Recursos</span></div>'''),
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
# Lunes 30/11: 10:30 y 19:30
('2026-11-30-a-historia-planilla-stock', 'papel', '<div class="eye">Post nuevo</div><h1>Tu planilla<br>de <em>stock</em></h1>' + foto(f'{OUT}/2026-11-30-post-planilla-de-stock.png', 560, 700) + cta('Guardalo 📌')),
('2026-11-30-b-historia-formula-reponer', 'mostaza', f'''{ilu('robot', 280)}<div class="eye">Prompt para copiar</div><h1>Que la planilla<br>te <em>avise</em></h1><div class="caja">“Tengo una planilla de Excel con el stock actual en la columna <b>B</b> y el stock mínimo en la <b>C</b>. Dame una fórmula para la columna <b>D</b> que diga ‘Reponer’ cuando B sea menor o igual que C.”</div><p class="pista">Te va a dar algo así: =SI(B2&lt;=C2;"Reponer";"OK")</p>'''),
# Martes 1/12: 12:00 y 18:30
('2026-12-01-a-historia-fechas-fin-de-ano', 'verde', f'''{ilu('celular', 260)}<div class="eye">Prompt para copiar</div><h1>Avisá tus fechas<br>de <em>fin de año</em></h1><div class="caja">“Vendo <b>[producto]</b>. Tomo pedidos hasta el <b>[fecha]</b> y entrego hasta el <b>[fecha]</b>. Escribime un mensaje corto y amable para avisarles a mis clientes por WhatsApp y otro para una historia de Instagram.”</div>'''),
('2026-12-01-b-historia-diciembre', 'papel', '<div class="eye">Post nuevo</div><h1>Diciembre:<br>dejá <em>listo</em></h1>' + foto(f'{OUT}/2026-12-01-post-diciembre-checklist.png', 560, 700) + cta('¿Cuál te falta? Contame por mensaje')),
# Miércoles 2/12: 10:30 y 19:30
('2026-12-02-a-historia-web-sola', 'verde', '<div class="eye">Post nuevo</div><h1>Lo que mi web<br>hace <em>sola</em></h1>' + foto(f'{OUT}/2026-12-02-post-lo-que-mi-web-hace-sola.png', 560, 700) + cta('Link en la bio')),
('2026-12-02-b-historia-partes-de-tu-web', 'papel', f'''{ilu('laptop', 280)}<div class="eye">Mini lista</div><h1>Lo que no puede<br>faltar en <em>tu web</em></h1>''' + lista([('1','Qué vendés, con fotos claras'),('2','El precio y qué incluye'),('3','Cómo se compra: botón de pago o WhatsApp'),('4','Cómo y cuándo entregás')]) + '<p class="pista">Si te trabás en un paso, se lo contás a la IA y lo resuelven juntos.</p>'),
# Jueves 3/12: 12:00 y 18:30
('2026-12-03-a-historia-perfil-del-puesto', 'mostaza', f'''{ilu('checklist', 280)}<div class="eye">Antes de contratar</div><h1>Escribí el perfil<br>del <em>puesto</em></h1>''' + lista([('1','Qué tareas va a hacer'),('2','Qué días y en qué horario'),('3','Qué tiene que saber sí o sí'),('4','Qué le podés enseñar vos')]) + '<p class="pista">Con eso claro, la búsqueda y la entrevista salen mucho más fáciles.</p>'),
('2026-12-03-b-historia-silvana', 'verde', '<div class="eye">Equipo Visión Alfa</div><h1>Sumar gente,<br>con <em>Silvana</em></h1>' + foto(f'{OUT}/2026-12-03-post-silvana-rrhh.png', 560, 700) + cta('$60.000 · Link en la bio')),
# Viernes 4/12: 10:30 y 19:30
('2026-12-04-a-historia-primer-trabajo', 'papel', '<div class="eye">Post nuevo</div><h1>Tu primer trabajo:<br>todo <em>gratis</em></h1>' + foto(f'{OUT}/2026-12-04-post-recursos-primer-trabajo.png', 560, 700) + cta('Link en la bio → Recursos')),
('2026-12-04-b-historia-test-perfil', 'mostaza', f'''{ilu('lupa', 280)}<div class="eye">Test gratis</div><h1 style="font-size:84px">¿Conector/a,<br>Organizador/a,<br>Creativo/a o<br><em>Resolutivo/a</em>?</h1><p class="sub">10 preguntas para descubrir tus fortalezas, en qué trabajos te va mejor y cómo contarlo en el CV y la entrevista.</p><div class="caja" style="font-weight:800;text-align:center">visionalfa.github.io/perfil.html</div><p class="pista">Es orientativo, no es un test psicológico.</p>'''),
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
'2026-12-02-reel-mi-web-sola': [
 (0.0, 3.0, '#1F3D2B', rilu('laptop', 420) + '<div class="eye">Así funciona la mía</div><h1>3 cosas que<br>mi web hace<br><em>sola</em></h1>'),
 (3.0, 6.0, '#F4F3EE', '<div class="letra">1</div><h1 class="dark">Cobra con<br><em>Mercado Pago</em></h1><p class="sub dark">El pago entra por la web.</p>'),
 (6.0, 9.0, '#E3A82B', '<div class="letra v">2</div><h1 class="dark">Entrega<br>los <em class="v">ebooks</em></h1><p class="sub dark">Apenas se acredita el pago.</p>'),
 (9.0, 12.0, '#F4F3EE', '<div class="letra">3</div><h1 class="dark">Agenda<br>los <em>turnos</em></h1><p class="sub dark">Y los mails salen automáticos.</p>'),
 (12.0, 15.0, '#1F3D2B', rilu('libros', 340) + '<h1>La armé con IA<br><em>en unas 8 horas</em></h1><p class="sub">Ebook N.º 7<br>Tu web de ventas con IA</p><div class="cta">Link en la bio</div>'),
],
'2026-12-05-reel-diciembre': [
 (0.0, 3.0, '#1F3D2B', rilu('caldic', 400) + '<div class="eye">Fin de año</div><h1>Para vender<br>en <em>diciembre</em>,<br>dejá listo:</h1>'),
 (3.0, 6.0, '#F4F3EE', '<div class="letra">1</div><h1 class="dark">Hasta qué día<br>tomás <em>pedidos</em></h1><p class="sub dark">Y avisalo con tiempo.</p>'),
 (6.0, 9.0, '#E3A82B', '<div class="letra v">2</div><h1 class="dark">El stock de<br>lo que <em class="v">más sale</em></h1><p class="sub dark">Revisalo en tu planilla.</p>'),
 (9.0, 12.0, '#F4F3EE', '<div class="letra">3</div><h1 class="dark">Tus <em>horarios</em><br>de fin de año</h1><p class="sub dark">En el perfil y en WhatsApp.</p>'),
 (12.0, 15.0, '#1F3D2B', rilu('libros', 340) + '<h1>Más para<br>ordenar tu<br><em>emprendimiento</em></h1><p class="sub">7 ebooks · $25.000 cada uno</p><div class="cta">Link en la bio</div>'),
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
