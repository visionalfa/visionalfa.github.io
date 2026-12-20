# Contenido de la semana del 21/12 al 26/12/2026: posts, historias (todas automáticas, sin stickers) y reels.
# Uso: python3 herramientas/semana-2026-12-21.py <carpeta_salida>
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
TABLA = '''<style>.tb{margin-top:34px;border-collapse:separate;border-spacing:0;font-size:30px;width:100%;background:#fff;border:2px solid #DAD8CF;border-radius:28px;overflow:hidden}
.tb th{background:#1F3D2B;color:#F4F3EE;font-weight:700;text-align:left;padding:16px 22px}
.tb td{padding:13px 22px;border-top:2px solid #ECEAE3}.tb td.g{font-weight:800;color:#1F3D2B}.tb .f{color:#C98F17;font-weight:800}</style>
<table class="tb"><tr><th>Mes</th><th>Ventas</th><th>Costos</th><th>Ganancia</th></tr>
<tr><td>Enero</td><td>…</td><td>…</td><td class="g f">=B2-C2</td></tr>
<tr><td>Febrero</td><td>…</td><td>…</td><td class="g">↓</td></tr>
<tr><td>…</td><td>…</td><td>…</td><td class="g">↓</td></tr>
<tr><td>Diciembre</td><td>…</td><td>…</td><td class="g">↓</td></tr></table>'''

POSTS = {
'2026-12-21-post-tu-ano-en-una-planilla': ('papel', f'''{ilu('laptop', 250)}
<div class="eye" style="margin-top:210px">Excel para emprendedores</div>
<h1 style="font-size:80px">Tu 2026 en una<br>planilla de<br><em>4 columnas</em></h1>
{TABLA}
<p class="sub" style="font-size:31px;margin-top:28px">Escribís la fórmula de ganancia en enero y la arrastrás hasta diciembre. Así ves qué mes vendió más y cuál te dejó más ganancia.</p>
<div class="pie" style="color:#1F3D2B"><span>Guardalo 📌</span><span class="pill">Ebook N.º 3 · Excel para emprendedores</span></div>'''),
'2026-12-22-post-planifica-enero-con-ia': ('verde', f'''{ilu('bloques', 250)}
<div class="eye" style="margin-top:210px">Prompt para copiar</div>
<h1 style="font-size:78px">Planificá enero<br>con la IA, en<br><em>4 partes</em></h1>
<div class="lista" style="gap:16px">
<div class="it"><i>R</i><span>Rol<small>“Actuá como asesor comercial de emprendimientos.”</small></span></div>
<div class="it"><i>C</i><span>Contexto<small>Qué vendés, por dónde y cómo te fue este año</small></span></div>
<div class="it"><i>T</i><span>Tarea<small>“Armame un plan de ventas de 4 semanas para enero.”</small></span></div>
<div class="it"><i>F</i><span>Formato<small>“En una tabla: semana, acción y tiempo que lleva.”</small></span></div>
</div>
<div class="pie"><span>El prompt, en el texto</span><span class="pill" style="white-space:nowrap">Ebook N.º 1 · IA para vender más</span></div>'''),
'2026-12-23-post-antes-de-invertir': ('mostaza', f'''{ilu('bolsa', 260)}
<div class="eye" style="margin-top:220px">Emprender desde cero</div>
<h1 style="font-size:78px">¿Arrancás en enero?<br>3 preguntas antes<br>de <em>invertir</em></h1>
<div class="lista" style="gap:18px">
<div class="it"><i>1</i><span>¿Quién te lo compraría?<small>Pensá en personas concretas, no en “todo el mundo”</small></span></div>
<div class="it"><i>2</i><span>¿Cuánto pagaría y cuánto te cuesta hacerlo?<small>Si la diferencia no te cierra, revisalo antes de producir</small></span></div>
<div class="it"><i>3</i><span>¿Cómo te va a conocer?<small>Instagram, WhatsApp, una feria, el boca en boca</small></span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Ebook N.º 2</span><span class="pill">Emprender desde cero</span></div>'''),
'2026-12-24-post-felices-fiestas-flor': ('verde', f'''{ilu('flor', 270)}
<div class="eye" style="margin-top:230px">Felices fiestas</div>
<h1 style="font-size:84px">¡Hola! Soy <em>Flor</em>,<br>la que está detrás<br>de Visión Alfa</h1>
<div class="lista" style="gap:16px">
<div class="it"><i>✓</i><span>Licenciada en Relaciones Públicas (UADE)<small>Y un MBA que hice viviendo en España</small></span></div>
<div class="it"><i>✓</i><span>Trabajo en consumo masivo<small>Del lado comercial, recorriendo comercios de la Patagonia</small></span></div>
<div class="it"><i>✓</i><span>Armé esta web con IA, en unas 8 horas<small>Aprendiendo en el camino</small></span></div>
</div>
<div class="pie"><span>Gracias por estar del otro lado</span><span class="pill">Link en la bio → Quién soy</span></div>'''),
'2026-12-25-post-para-leer-en-vacaciones': ('papel', f'''{ilu('libros', 250)}
<div class="eye" style="margin-top:210px">Planes Visión Alfa</div>
<h1 style="font-size:80px">Para leer en las<br>vacaciones,<br><em>elegí cómo</em></h1>
<div class="lista" style="gap:18px">
<div class="it"><i>1</i><span>Ebook suelto · <b style="color:#C98F17">$25.000</b><small>El que necesitás hoy, tuyo para siempre</small></span></div>
<div class="it"><i>2</i><span>Membresía · <b style="color:#C98F17">$15.000 por mes</b><small>Toda la colección mientras estés suscripto. Cancelás cuando quieras</small></span></div>
<div class="it"><i>3</i><span>Acceso de por vida · <b style="color:#C98F17">$90.000 una vez</b><small>Los 7 ebooks y todos los que salgan</small></span></div>
</div>
<p class="sub" style="font-size:29px;margin-top:26px">Se leen en el celular o en la compu. Pagás con Mercado Pago.</p>
<div class="pie" style="color:#1F3D2B"><span>7 ebooks</span><span class="pill">Link en la bio → Planes</span></div>'''),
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
# Lunes 21/12: 10:30 y 19:30
('2026-12-21-a-historia-tu-ano', 'verde', '<div class="eye">Post nuevo</div><h1>Tu año en<br><em>4 columnas</em></h1>' + foto(f'{OUT}/2026-12-21-post-tu-ano-en-una-planilla.png', 560, 700) + cta('Armala con tus números')),
('2026-12-21-b-historia-formula-ia', 'mostaza', f'''{ilu('robot', 260)}<div class="eye">Prompt para copiar</div><h1>Pedile las<br><em class="v" style="color:#F4F3EE">fórmulas</em> a la IA</h1><div class="caja">“Tengo una planilla con los meses en la columna <b>A</b>, las ventas en la <b>B</b> y los costos en la <b>C</b>. Dame las fórmulas para calcular la ganancia de cada mes, el total del año y el mes con más ganancia. Explicámelo paso a paso, como si nunca hubiera usado Excel.”</div><p class="pista">Probala con tus datos y fijate que los totales den bien.</p>'''),
# Martes 22/12: 12:00 y 18:30
('2026-12-22-a-historia-antes-de-planificar', 'papel', f'''{ilu('checklist', 260)}<div class="eye">Mini lista</div><h1>Antes de planificar<br><em>enero</em>, anotá:</h1>''' + lista([('1','Qué producto vendiste más este año'),('2','Qué mes te fue mejor y cuál peor'),('3','Qué te trabó y querés cambiar')]) + '<p class="pista">Con eso completás el prompt del post de hoy, a las 18 hs.</p>'),
('2026-12-22-b-historia-planifica-enero', 'verde', '<div class="eye">Post nuevo</div><h1>Planificá enero<br>con la <em>IA</em></h1>' + foto(f'{OUT}/2026-12-22-post-planifica-enero-con-ia.png', 560, 700) + cta('Copiá el prompt del post')),
# Miércoles 23/12: 10:30 y 19:30
('2026-12-23-a-historia-antes-de-invertir', 'papel', '<div class="eye">Post nuevo</div><h1>3 preguntas<br>antes de <em>invertir</em></h1>' + foto(f'{OUT}/2026-12-23-post-antes-de-invertir.png', 560, 700) + cta('¿Cuál te cuesta más? Contame en el post')),
('2026-12-23-b-historia-probar-tu-idea', 'verde', f'''{ilu('caja', 260)}<div class="eye">Mini lista</div><h1>3 formas de probar<br>tu idea <em>gastando poco</em></h1>''' + lista([('1','Mostrásela a 10 personas que podrían comprarla y preguntales cuánto pagarían'),('2','Hacé una tanda chica antes de comprar al por mayor'),('3','Tomá pedidos con seña antes de producir')]) + '<p class="pista">Más en el ebook N.º 2, Emprender desde cero.</p>'),
# Jueves 24/12: 12:00 y 18:30
('2026-12-24-a-historia-web-sola', 'mostaza', f'''{ilu('laptop', 260)}<div class="eye">Lo que armé con IA</div><h1>Lo que mi web<br>hace <em class="v" style="color:#F4F3EE">sola</em>, también<br>en las fiestas</h1>''' + lista([('✓','Cobra con Mercado Pago'),('✓','Entrega los ebooks apenas se acredita el pago'),('✓','Agenda los turnos y manda los mails')]) + '<p class="pista">Cómo armar la tuya: ebook N.º 7, Tu web de ventas con IA.</p>'),
('2026-12-24-b-historia-felices-fiestas', 'verde', '<div class="eye">Post nuevo</div><h1>¡Felices<br><em>fiestas</em>!</h1>' + foto(f'{OUT}/2026-12-24-post-felices-fiestas-flor.png', 560, 700) + cta('Link en la bio → Quién soy')),
# Viernes 25/12: 10:30 y 19:30
('2026-12-25-a-historia-vacaciones', 'mostaza', '<div class="eye">Post nuevo</div><h1>Para leer en<br>las <em class="v" style="color:#F4F3EE">vacaciones</em></h1>' + foto(f'{OUT}/2026-12-25-post-para-leer-en-vacaciones.png', 560, 700) + cta('Link en la bio → Planes')),
('2026-12-25-b-historia-por-cual-empiezo', 'papel', f'''{ilu('libros', 240)}<div class="eye">¿Por dónde empiezo?</div><h1>Qué ebook leer<br><em>primero</em></h1>''' + lista([('2','Si estás arrancando<small>Emprender desde cero</small>'),('3','Si ya vendés y querés ordenar tus números<small>Excel para emprendedores</small>'),('1','Si querés usar IA en tu negocio<small>IA para vender más</small>'),('7','Si querés tu propia web<small>Tu web de ventas con IA</small>')]) + '<p class="pista">¿Dudás entre dos? Contame por mensaje.</p>'),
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
'2026-12-23-reel-tu-ano-en-una-planilla': [
 (0.0, 3.0, '#1F3D2B', rilu('laptop', 400) + '<div class="eye">Antes de planificar enero</div><h1>¿Cómo te fue<br>en <em>2026</em>?</h1>'),
 (3.0, 6.0, '#F4F3EE', '<div class="letra">1</div><h1 class="dark">Anotá las<br><em>ventas</em><br>de cada mes</h1>'),
 (6.0, 9.0, '#E3A82B', '<div class="letra v">2</div><h1 class="dark">Al lado,<br>tus <em class="v">costos</em></h1><p class="sub dark">Lo que gastaste para vender.</p>'),
 (9.0, 12.0, '#F4F3EE', '<div class="letra">3</div><h1 class="dark">Restá y ves<br>tu <em>ganancia</em></h1><p class="sub dark">=B2-C2 y arrastrás<br>hasta diciembre.</p>'),
 (12.0, 15.0, '#1F3D2B', rilu('libros', 340) + '<h1>Plantillas listas<br>en el <em>ebook</em></h1><p class="sub">Ebook N.º 3<br>Excel para emprendedores</p><div class="cta">Link en la bio</div>'),
],
'2026-12-26-reel-antes-de-invertir': [
 (0.0, 3.0, '#1F3D2B', rilu('bolsa', 400) + '<div class="eye">¿Arrancás en enero?</div><h1>3 preguntas<br>antes de<br><em>invertir</em></h1>'),
 (3.0, 6.0, '#F4F3EE', '<div class="letra">1</div><h1 class="dark">¿Quién te lo<br><em>compraría</em>?</h1><p class="sub dark">Personas concretas,<br>no “todo el mundo”.</p>'),
 (6.0, 9.0, '#E3A82B', '<div class="letra v">2</div><h1 class="dark">¿Cuánto pagaría<br>y cuánto te<br><em class="v">cuesta</em>?</h1>'),
 (9.0, 12.0, '#F4F3EE', '<div class="letra">3</div><h1 class="dark">¿Cómo te va<br>a <em>conocer</em>?</h1><p class="sub dark">Instagram, WhatsApp,<br>una feria.</p>'),
 (12.0, 15.0, '#1F3D2B', rilu('libros', 340) + '<h1>De la idea a tu<br><em>primera venta</em></h1><p class="sub">Ebook N.º 2<br>Emprender desde cero</p><div class="cta">Link en la bio</div>'),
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
