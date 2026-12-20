# PowerFit · semana del 21 al 27 de diciembre de 2026.
# Ya estaban programados en Metricool: posteos lun 21, mar 22, jue 24 (Navidad) y dom 27 (serie baile, movida desde el 13/12),
# historias lun 21 (13:38/20:08), mar 22 (13:38 y 19:00), mié 23 (13:38/20:08), jue 24 (07:30) y vie 25 (10:00).
# Acá van los huecos: historia jue 24 13:38 (aviso de la serie), historia vie 25 20:08, portadas y capas de los reels vie 25 y sáb 26.
# La serie del miércoles 23: serie-electrofitness-y/piezas.py (tema "suelo-pelvico", tapa clara).
# Uso: python3 piezas.py <salida>
import os, sys, importlib.util
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, '..')
sp = importlib.util.spec_from_file_location('sem', os.path.join(RAIZ, 'semana-2026-11-06', 'piezas.py'))
S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
P, H = S.P, S.H
sys.path.insert(0, os.path.join(RAIZ, 'serie-electrofitness-y'))
from ilus import ILUS
FR = os.path.join(RAIZ, 'fotos-reales')
for n in os.listdir(FR):
    if n[:-4] not in P.F:
        P.F[n[:-4]] = (lambda r: (lambda: P.foto(r)))(os.path.join(FR, n))

P.CSS += '''
.ilus-h{position:absolute;z-index:2;top:250px;right:70px;width:420px;height:420px;filter:drop-shadow(0 0 30px rgba(43,123,255,.35))}
/* claro dic 2026: fondo blanco y rayo azul claro atrás */
.claro{background:#FFFFFF}
.claro .bg-rc{position:absolute;right:-220px;top:420px;width:900px;height:1125px;fill:rgba(43,123,255,.10);z-index:1}
'''
RAYO_CLARO = '<svg viewBox="0 0 40 50" class="bg-rc"><path d="M26 1 L5 29 L18 29 L13 49 L35 19 L22 19 Z"/></svg>'

HIST = {
 '2026-12-24-a-historia': ('oscuro', '<div class="ilus-h">' + ILUS['puente']('#2B7BFF', 'rgba(43,123,255,.18)') + '</div><div style="height:520px"></div>'
   '<div class="eye">Serie · Nueva entrega</div><h1 style="line-height:1.08">Electro<br>fitness y<br><em>suelo<br>pélvico</em></h1>'
   '<p class="sub">Ya está en el feed: una zona que trabaja todo el día y de la que se habla poco. Siempre con evaluación previa y consultando con tu médico.</p>' + H, None, None),
 '2026-12-25-b-historia': ('foto', H + '<div class="eye">Para después de las fiestas</div><h1>Volvé a<br><em>moverte</em></h1>'
   '<p class="sub">Tu clase de prueba es gratis. Tocá el link de la bio, completá el formulario y elegí tu horario.</p>', 'ft_6735_kettle_noche', '50% 40%'),
}

PORTADAS = {
 'reel-que-se-siente-portada-claro': ('claro', RAYO_CLARO + H + '<div class="eye">La duda de siempre</div><h1 style="font-size:190px">¿Qué se<br><em>siente?</em></h1><p class="sub">Un cosquilleo que se va poniendo intenso, y la profe ajusta todo con vos.</p>' + H + '<div class="linea"></div>'),
 'reel-asi-es-una-clase-portada-oscuro': ('oscuro', H + '<div class="eye">20 minutos</div><h1 style="font-size:190px">Así es<br>una <em>clase</em></h1><p class="sub">Traje, movimientos simples y la profe siempre al lado.</p>' + H),
}

CAPAS = {
 'r6-a': P.capa('¿Duele?'),
 'r6-b': P.capa('Se siente un<br><em>cosquilleo</em>'),
 'r6-c': P.capa('que se va poniendo<br><em>intenso</em>'),
 'r6-d': P.capa('y la profe ajusta<br><em>con vos</em>'),
 'r6-fin': P.fin('Probalo<br><em style="color:#07090D">gratis</em>', 'Tu clase de prueba es gratis. Link en la bio.', 'Córdoba 340 · Cipolletti'),
 'r7-a': P.capa('Así es<br>una <em>clase</em>'),
 'r7-b': P.capa('20 minutos<br><em>con el traje</em>'),
 'r7-c': P.capa('Grupos de<br><em>hasta 3</em>'),
 'r7-d': P.capa('Movimientos<br><em>simples</em>'),
 'r7-fin': P.fin('Tu primera<br><em style="color:#07090D">es gratis</em>', 'Siempre con la profe al lado. Reservala desde el link de la bio.', 'Córdoba 340 · Cipolletti'),
}

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out + '/capas', exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        for k, (est, cuerpo, img, pos) in HIST.items():
            pg.set_content(P.html(S.pieza('hist', est, cuerpo, img, pos))); pg.wait_for_timeout(250)
            pg.locator('.pz').screenshot(path=f'{out}/{k}.png')
            sz = pg.evaluate("(()=>{const z=document.querySelector('.pz');return [z.scrollHeight,z.clientHeight]})()")
            if sz[0] > sz[1] + 2: print('DESBORDA', k, sz)
        for k, (est, cuerpo) in PORTADAS.items():
            pg.set_content(P.html(S.pieza('hist', est, cuerpo))); pg.wait_for_timeout(250)
            pg.locator('.pz').screenshot(path=f'{out}/{k}.jpg', type='jpeg', quality=92)
        for k, inner in CAPAS.items():
            pg.set_content(P.html(inner)); pg.wait_for_timeout(150)
            pg.screenshot(path=f'{out}/capas/{k}.png', omit_background=True)
        b.close()
    print('ok')
