# Contenido de la semana del 23/11 al 28/11/2026: posts, historias (todas automáticas, sin stickers) y reels.
# Uso: python3 herramientas/semana-2026-11-23.py <carpeta_salida>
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
POSTS = {
'2026-11-23-post-respuestas-rapidas-whatsapp': ('verde', f'''{ilu('celular', 260)}
<div class="eye" style="margin-top:220px">WhatsApp Business</div>
<h1 style="font-size:80px">4 respuestas<br>rápidas para tener<br><em>guardadas</em></h1>
<div class="lista" style="gap:16px">
<div class="it"><i>1</i><span>Saludo y catálogo<small>“¡Hola! Gracias por escribir. Acá te dejo lo que tengo…”</small></span></div>
<div class="it"><i>2</i><span>Precios y formas de pago<small>Claro y a la vista, sin “te paso por privado”</small></span></div>
<div class="it"><i>3</i><span>Envíos y entregas<small>Zonas, costo y cuánto tarda</small></span></div>
<div class="it"><i>4</i><span>Seguimiento<small>Para quien preguntó y no volvió a escribir</small></span></div>
</div>
<div class="pie"><span>Ebook N.º 5</span><span class="pill">Vender por WhatsApp e Instagram</span></div>'''),
'2026-11-24-post-esta-caro': ('papel', f'''{ilu('etiqueta', 280)}
<div class="eye" style="margin-top:220px">IA para vender más</div>
<h1 style="font-size:80px">Te dicen<br><em>“está caro”</em>.<br>¿Qué respondés?</h1>
<p class="sub" style="font-size:32px">Antes de bajar el precio, practicá la respuesta con la IA:</p>
<div class="caja" style="margin-top:24px;font-size:30px">“Vendo <b>[producto]</b> a <b>[precio]</b>. Incluye <b>[qué incluye]</b>. Dame 3 formas cortas y amables de responder cuando un cliente me dice que está caro, sin bajar el precio.”</div>
<div class="pie" style="color:#1F3D2B"><span>Ebook N.º 1</span><span class="pill">IA para vender más</span></div>'''),
'2026-11-25-post-antes-de-ofrecer-a-comercios': ('mostaza', f'''{ilu('comercio', 280)}
<div class="eye" style="margin-top:220px">Venderle a comercios</div>
<h1 style="font-size:78px">Antes de ofrecerle<br>tu producto a un<br><em>comercio</em>, tené:</h1>
<div class="lista" style="gap:16px">
<div class="it"><i>1</i><span>Lista de precios mayoristas<small>Y el precio sugerido de venta al público</small></span></div>
<div class="it"><i>2</i><span>Compra mínima<small>Cuántas unidades o qué monto</small></span></div>
<div class="it"><i>3</i><span>Cómo y cada cuánto entregás</span></div>
<div class="it"><i>4</i><span>Formas y plazos de pago</span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Ebook N.º 6</span><span class="pill">Cómo venderle a comercios</span></div>'''),
'2026-11-26-post-carolina-contenido-ia': ('verde', f'''{ilu('pantallas', 290)}
<div class="eye" style="margin-top:220px">Equipo Visión Alfa</div>
<h1 style="font-size:80px">Tu contenido<br>para redes,<br><em>con IA</em></h1>
<p class="sub" style="font-size:32px">Asesoría con <b>Carolina Soto</b>, diseñadora gráfica y AI Marketing Designer.</p>
<div class="lista" style="gap:14px;margin-top:26px">
<div class="it"><i>✓</i><span>Cómo crear estáticos y videos con Claude, Midjourney y Magnific</span></div>
<div class="it"><i>✓</i><span>Te llevás tu flujo de trabajo y tus prompts</span></div>
<div class="it"><i>✓</i><span>1 hora · lunes a viernes de 17 a 20 hs</span></div>
</div>
<div class="pie"><span>Link en la bio → Equipo</span><span class="pill">$60.000</span></div>'''),
'2026-11-27-post-precio-que-deja-ganancia': ('papel', f'''{ilu('caja', 280)}
<div class="eye" style="margin-top:220px">Precios</div>
<h1 style="font-size:80px">Tu precio tiene<br>que cubrir<br><em>3 cosas</em></h1>
<div class="lista" style="gap:18px">
<div class="it"><i>1</i><span>Lo que te cuesta el producto<small>Materiales, mercadería, packaging, envío</small></span></div>
<div class="it"><i>2</i><span>Una parte de tus gastos fijos<small>Internet, alquiler, comisiones, tu tiempo</small></span></div>
<div class="it"><i>3</i><span>Tu ganancia<small>Lo que te queda después de todo lo anterior</small></span></div>
</div>
<div class="pie" style="color:#1F3D2B"><span>Ebook N.º 4 · $25.000</span><span class="pill">Precios que dejan ganancia</span></div>'''),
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
# Lunes 23: 10:30 y 19:30
('2026-11-23-a-historia-respuestas-rapidas', 'papel', '<div class="eye">Post nuevo</div><h1>4 respuestas<br>para tener <em>guardadas</em></h1>' + foto(f'{OUT}/2026-11-23-post-respuestas-rapidas-whatsapp.png', 560, 700) + cta('Guardalo 📌')),
('2026-11-23-b-historia-como-activarlas', 'verde', f'''{ilu('celular', 260)}<div class="eye">WhatsApp Business</div><h1>Cómo se<br><em>activan</em></h1>''' + lista([('1','Abrí Herramientas para la empresa'),('2','Entrá a Respuestas rápidas y creá una con un atajo, por ejemplo /precios'),('3','En el chat escribís / y elegís la que necesitás')]) + '<p class="pista">Lo armás una vez y lo usás siempre.</p>'),
# Martes 24: 12:00 y 18:30
('2026-11-24-a-historia-practica-con-ia', 'mostaza', f'''{ilu('robot', 300)}<div class="eye">Prompt para copiar</div><h1>Practicá la venta<br>con la <em>IA</em></h1><div class="caja">“Hacé de cliente que quiere comprar <b>[producto]</b> pero duda por el precio. Haceme preguntas de a una y, al final, decime qué respuesta mía te convenció más y por qué.”</div>'''),
('2026-11-24-b-historia-esta-caro', 'papel', '<div class="eye">Post nuevo</div><h1>Te dicen<br><em>“está caro”</em></h1>' + foto(f'{OUT}/2026-11-24-post-esta-caro.png', 560, 700) + cta('Copiá el prompt 📌')),
# Miércoles 25: 10:30 y 19:30
('2026-11-25-a-historia-comercios', 'verde', '<div class="eye">Post nuevo</div><h1>Antes de ofrecerle<br>a un <em>comercio</em></h1>' + foto(f'{OUT}/2026-11-25-post-antes-de-ofrecer-a-comercios.png', 560, 700) + cta('Guardalo 📌')),
('2026-11-25-b-historia-pregunta-comercio', 'papel', f'''{ilu('comercio', 300)}<div class="eye">Tip de calle</div><h1>Antes de mostrar<br>tu producto,<br><em>preguntá</em></h1><div class="caja">“¿Qué es lo que más te piden tus clientes y hoy no conseguís?” Con esa respuesta sabés qué ofrecer primero y cómo contarlo.</div><p class="pista">Trabajo del lado comercial y recorro comercios de la Patagonia: escuchar primero siempre ayuda.</p>'''),
# Jueves 26: 12:00 y 18:30
('2026-11-26-a-historia-ideas-contenido', 'mostaza', f'''{ilu('bloques', 300)}<div class="eye">Prompt para copiar</div><h1>Ideas para tus<br><em class="v">publicaciones</em></h1><div class="caja">“Vendo <b>[producto]</b> a <b>[tipo de cliente]</b>. Dame 10 ideas de publicaciones para Instagram: 7 que enseñen algo útil y 3 que muestren el producto. Para cada una, una primera línea que llame la atención.”</div>'''),
('2026-11-26-b-historia-carolina', 'verde', '<div class="eye">Equipo Visión Alfa</div><h1>Tu contenido<br>con IA, con <em>Carolina</em></h1>' + foto(f'{OUT}/2026-11-26-post-carolina-contenido-ia.png', 560, 700) + cta('$60.000 · Link en la bio')),
# Viernes 27: 10:30 y 19:30
('2026-11-27-a-historia-precio', 'papel', '<div class="eye">Post nuevo</div><h1>Tu precio cubre<br><em>3 cosas</em></h1>' + foto(f'{OUT}/2026-11-27-post-precio-que-deja-ganancia.png', 560, 700) + cta('Link en la bio')),
('2026-11-27-b-historia-cuenta-rapida', 'mostaza', f'''{ilu('checklist', 300)}<div class="eye">Hacé la cuenta</div><h1>¿Cuánto te queda<br>por <em class="v">venta?</em></h1>''' + lista([('+','Precio de venta'),('−','Lo que te cuesta el producto'),('−','Comisión de cobro y envío'),('=','Lo que te queda para gastos fijos y ganancia')]) + '<p class="pista">Si da poco o negativo, revisá el precio antes de vender más.</p>'),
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
'2026-11-25-reel-tareas-para-la-ia': [
 (0.0, 3.0, '#1F3D2B', rilu('robot', 420) + '<div class="eye">Probalo esta semana</div><h1>3 tareas que<br>podés pasarle<br><em>a la IA</em></h1>'),
 (3.0, 6.0, '#F4F3EE', '<div class="letra">1</div><h1 class="dark">Responder las<br><em>preguntas de siempre</em></h1><p class="sub dark">Precio, envíos, formas de pago.</p>'),
 (6.0, 9.0, '#E3A82B', '<div class="letra v">2</div><h1 class="dark">Armar tu<br><em class="v">planilla</em><br>de ventas</h1><p class="sub dark">Pedile las columnas y las fórmulas.</p>'),
 (9.0, 12.0, '#F4F3EE', '<div class="letra">3</div><h1 class="dark">Ideas para<br>tus <em>publicaciones</em></h1><p class="sub dark">Vos elegís y le das tu estilo.</p>'),
 (12.0, 15.0, '#1F3D2B', rilu('libros', 340) + '<h1>Prompts listos<br><em>para copiar</em></h1><p class="sub">Ebook N.º 1<br>IA para vender más</p><div class="cta">Link en la bio</div>'),
],
'2026-11-28-reel-esta-caro': [
 (0.0, 3.0, '#1F3D2B', rilu('etiqueta', 400) + '<div class="eye">Sin bajar el precio</div><h1>Te dicen<br><em>“está caro”</em>.<br>Probá esto:</h1>'),
 (3.0, 6.0, '#F4F3EE', '<div class="letra">1</div><h1 class="dark">Contá qué<br><em>incluye</em></h1><p class="sub dark">Envío, atención, lo que lo hace distinto.</p>'),
 (6.0, 9.0, '#E3A82B', '<div class="letra v">2</div><h1 class="dark">Preguntá<br><em class="v">qué busca</em></h1><p class="sub dark">“¿Para qué lo necesitás?”</p>'),
 (9.0, 12.0, '#F4F3EE', '<div class="letra">3</div><h1 class="dark">Ofrecé una<br><em>opción</em> más<br>simple</h1><p class="sub dark">Otra presentación o un tamaño menor.</p>'),
 (12.0, 15.0, '#1F3D2B', rilu('celular', 300) + '<h1>Más respuestas<br><em>para vender</em></h1><p class="sub">Ebook N.º 5<br>Vender por WhatsApp e Instagram</p><div class="cta">Link en la bio</div>'),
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
