# PowerFit · semana del 28/12/2026 al 3/1/2027.
# Ya estaban en Metricool (Flor, 27/12): posteo "venir de a dos" (oscuro; se pasó del lun 28 al mar 29 para no quedar
# pegado al reel oscuro del 27/12), historias 28 (13:38 → pasada al 29 13:38 junto con el posteo, y 20:08), 29 (19:00),
# 30 (13:38, 19:00, 20:08), 31 (07:30), 1/1 (10:00) y el posteo "Feliz 2027" del 31 (oscuro).
# Nuevo acá: reel lun 28 "Mitos" (portada clara), posteo mié 30 "¿Qué es?" (claro), reel sáb 2/1 "Tu clase gratis en 3 pasos"
# (portada clara), posteo dom 3/1 "Antes de tu primera clase" (foto oscura) y 6 historias sin stickers.
# Uso: python3 piezas.py <salida>
import os, sys, importlib.util
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, '..')
sp = importlib.util.spec_from_file_location('sem', os.path.join(RAIZ, 'semana-2026-11-06', 'piezas.py'))
S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
P, H = S.P, S.H
FR = os.path.join(RAIZ, 'fotos-reales')
for n in os.listdir(FR):
    if n[:-4] not in P.F:
        P.F[n[:-4]] = (lambda r: (lambda: P.foto(r)))(os.path.join(FR, n))

P.CSS += '''
/* claro dic 2026: fondo blanco y rayo azul claro atrás */
.claro{background:#FFFFFF}
.claro .bg-rc{position:absolute;right:-220px;top:420px;width:900px;height:1125px;fill:rgba(43,123,255,.10);z-index:1}
.post .bg-rc{top:300px}
.dato{position:relative;z-index:3;border:2px solid #1565FF;border-radius:22px;padding:24px 30px;font-size:30px;line-height:1.35;font-weight:500;margin-top:34px;background:#fff}
.oscuro .dato,.foto .dato{background:rgba(7,9,13,.55);border-color:#2B7BFF;color:#fff}
.dato b{color:#1565FF;font-weight:800}.oscuro .dato b,.foto .dato b{color:#8EB6FF}
.lista{position:relative;z-index:3;margin-top:26px}
'''
RC = '<svg viewBox="0 0 40 50" class="bg-rc"><path d="M26 1 L5 29 L18 29 L13 49 L35 19 L22 19 Z"/></svg>'
PIE = '<div class="pie"><span>Córdoba 340 · Cipolletti</span><span class="boton">{}</span></div>'

POSTS = {
 '2026-12-30-post-que-es-claro': ('claro', RC + '<div class="eye" style="margin-top:60px">Para arrancar de cero</div>'
   '<h1 style="font-size:126px">¿Qué es el<br><em>electro<br>fitness?</em></h1>'
   '<p class="sub">Entrenás con un traje con electrodos que activan los músculos mientras hacés movimientos simples.</p>'
   '<div class="dato"><b>En PowerFit:</b> clases de 20 minutos, grupos de hasta 3 y la profe siempre al lado.</div>'
   + H + '<div class="linea"></div>' + PIE.replace('class="pie"', 'class="pie" style="margin-top:28px"').format('Probalo gratis'), None, None),
 '2027-01-03-post-primera-clase-oscuro': ('foto', H + '<div class="eye">Antes de tu primera clase</div>'
   '<h1 style="font-size:132px">Primero,<br><em>te conocemos</em></h1>'
   '<p class="sub" style="font-size:34px">La profe hace una evaluación previa y, si hace falta, te pide apto médico. No vengas recién comida ni en ayunas.</p>'
   + PIE.replace('class="pie"', 'class="pie" style="margin-top:34px"').format('Link en la bio'), 'wa_c522_kettle_arriba', '50% 12%'),
}

HIST = {
 '2026-12-28-a-historia': ('claro', RC + '<div class="eye" style="margin-top:140px">Mito o verdad</div>'
   '<h1 style="font-size:150px">¿Es solo<br>para <em>mujeres?</em></h1>'
   '<p class="sub"><b>Mito.</b> Vienen hombres y mujeres, y cada uno entrena a su ritmo con la intensidad que la profe le ajusta.</p>' + H + '<div class="linea"></div>', None, None),
 '2026-12-29-b-historia': ('oscuro', '<div class="eye" style="margin-top:140px">El equipo</div>'
   '<h1 style="font-size:150px">Traje<br><em>i-motion</em></h1>'
   '<p class="sub">Chaleco y pantalón con electrodos. Te lo ponemos acá: vos venís con ropa cómoda y zapatillas.</p>' + H, None, None),
 '2026-12-31-a-historia': ('azul', '<div class="eye" style="margin-top:140px">Para enero</div>'
   '<h1 style="font-size:150px">Arrancá el<br>año <em>entrenando</em></h1>'
   '<p class="sub">Tu clase de prueba es gratis. Tocá el link de la bio, completá el formulario y elegí tu horario.</p>' + H, None, None),
 '2026-12-31-b-historia': ('oscuro', '<div class="eye" style="margin-top:140px">31 de diciembre</div>'
   '<h1 style="font-size:160px">¡Feliz<br><em>año nuevo!</em></h1>'
   '<p class="sub">Gracias por entrenar con nosotras este año. Que el 2027 venga con mucha energía.</p>' + H, None, None),
 '2027-01-01-a-historia': ('claro', RC + '<div class="eye" style="margin-top:140px">Una duda que llega seguido</div>'
   '<h1 style="font-size:150px">¿Qué llevo a<br>la <em>primera?</em></h1>'
   '<p class="sub">Ropa cómoda y zapatillas. El traje con electrodos te lo ponemos acá.</p>' + H + '<div class="linea"></div>', None, None),
 '2027-01-01-b-historia': ('oscuro', '<div class="eye" style="margin-top:140px">Grupos chicos</div>'
   '<h1 style="font-size:150px">Hasta 3<br><em>por clase</em></h1>'
   '<p class="sub">20 minutos con la profe al lado. Tu clase de prueba es gratis: link en la bio.</p>' + H, None, None),
}

PORTADAS = {
 'reel-mitos-portada-claro': ('claro', RC + H + '<div class="eye">Lo que se dice</div><h1 style="font-size:180px">3 mitos del<br><em>electro<br>fitness</em></h1><p class="sub">Y lo que pasa de verdad en una clase.</p>' + H + '<div class="linea"></div>'),
 'reel-clase-gratis-portada-claro': ('claro', RC + H + '<div class="eye">Sin vueltas</div><h1 style="font-size:180px">Tu clase<br><em>gratis</em><br>en 3 pasos</h1><p class="sub">Link en la bio, formulario y elegís tu horario.</p>' + H + '<div class="linea"></div>'),
}

CAPAS = {
 'r8-a': P.capa('3 mitos del<br><em>electro<br>fitness</em>'),
 'r8-b': P.capa('“Es solo para<br><em>mujeres</em>”', 'Mito. Vienen hombres y mujeres, cada uno a su ritmo.'),
 'r8-c': P.capa('“El traje hace<br><em>todo solo</em>”', 'Mito. Vos hacés los movimientos; los electrodos suman.'),
 'r8-d': P.capa('“Hay que estar<br><em>en forma</em>”', 'Mito. La profe ajusta la intensidad a cada persona.'),
 'r8-fin': P.fin('Probalo<br><em style="color:#07090D">gratis</em>', 'Tu clase de prueba es gratis. Link en la bio.', 'Córdoba 340 · Cipolletti'),
 'r9-a': P.capa('Tu clase<br><em>gratis</em>'),
 'r9-b': P.capa('1. Tocás el<br><em>link de la bio</em>'),
 'r9-c': P.capa('2. Completás<br>el <em>formulario</em>'),
 'r9-d': P.capa('3. Elegís<br>tu <em>horario</em>'),
 'r9-fin': P.fin('¡Y listo!<br><em style="color:#07090D">Te esperamos</em>', 'Se agenda sola. Venís con ropa cómoda y zapatillas.', 'Córdoba 340 · Cipolletti'),
}

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out + '/capas', exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for tabla, tipo, h in ((POSTS, 'post', 1350), (HIST, 'hist', 1920)):
            pg = b.new_page(viewport={'width': 1080, 'height': h})
            for k, (est, cuerpo, img, pos) in tabla.items():
                pg.set_content(P.html(S.pieza(tipo, est, cuerpo, img, pos))); pg.wait_for_timeout(250)
                pg.locator('.pz').screenshot(path=f'{out}/{k}.png')
                sz = pg.evaluate("(()=>{const z=document.querySelector('.pz');return [z.scrollHeight,z.clientHeight]})()")
                if sz[0] > sz[1] + 2: print('DESBORDA', k, sz)
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        for k, (est, cuerpo) in PORTADAS.items():
            pg.set_content(P.html(S.pieza('hist', est, cuerpo))); pg.wait_for_timeout(250)
            pg.locator('.pz').screenshot(path=f'{out}/{k}.jpg', type='jpeg', quality=92)
        for k, inner in CAPAS.items():
            pg.set_content(P.html(inner)); pg.wait_for_timeout(150)
            pg.screenshot(path=f'{out}/capas/{k}.png', omit_background=True)
        b.close()
    print('ok')
