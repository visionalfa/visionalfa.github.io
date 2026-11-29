# PowerFit · semana del 30 de noviembre al 6 de diciembre de 2026.
# Flor ya programó lun 30 (Vení de a dos + reel horarios), mar 1, jue 3 y sáb 5 (reels) y la historia del vie 4 a las 20:08.
# Acá van los posteos de los huecos de las 12:14 (vie 4 y dom 6), la portada clara del reel "enero" (mié 2, 18:14, para que no queden
# dos oscuros seguidos con la tapa de la serie) y las historias. La serie del miércoles: serie-electrofitness-y/piezas.py (tema "boxeo").
# Reusa estilos de semana-2026-11-06/piezas.py (que usa cyber-2026/piezas.py).
# Fotos: material nuevo del Drive subido por Flor el 27/11 (fotos-reales/d28_*).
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
.dato{position:relative;z-index:3;margin-top:34px;padding:22px 28px;border-left:6px solid #1565FF;background:rgba(21,101,255,.07);font-size:27px;line-height:1.35;font-weight:500;color:#2A2F3A}
.oscuro .dato{background:rgba(255,255,255,.06);color:#DDE6F7}
.dato b{font-weight:800}
.azul .marca .r{fill:#fff}.azul .marca b i{color:#07090D}
'''
PIE = '<div class="pie" style="margin-top:36px"><span>Córdoba 340 · Cipolletti</span><span class="boton">{}</span></div>'
PIEC = '<div class="linea"></div><div class="pie" style="margin-top:28px"><span>Córdoba 340 · Cipolletti</span><span class="boton">{}</span></div>'
VELO_ARRIBA = '<div style="position:absolute;left:0;right:0;top:0;height:1000px;background:linear-gradient(180deg,rgba(7,9,13,.9),rgba(7,9,13,.6) 55%,rgba(7,9,13,0));z-index:2"></div>'
STK = '<div style="height:330px"></div>'   # lugar libre para el sticker

POSTS = {
 '2026-12-04-post-antes-de-tu-clase': ('claro',
   '<div class="eye" style="margin-top:150px">Para tu clase</div><h1>¿Qué como<br><em>antes?</em></h1>'
   '<p class="sub">Ni recién comida ni con el estómago vacío. Algo liviano un rato antes y listo.</p>'
   '<div class="dato">Traé ropa cómoda y zapatillas, tomá agua y contale a la profe cómo venís ese día: con eso ajusta la intensidad.</div>'
   + H + PIEC.format('Probalo gratis'), None, None),
 '2026-12-06-post-cuantas-veces': ('oscuro',
   '<div class="eye" style="margin-top:250px">La duda del domingo</div><h1>¿Cuántas<br>veces por<br><em>semana?</em></h1>'
   '<p class="sub">Una, dos o tres. Depende de lo que busques, de tu agenda y de cómo te vayas sintiendo. Lo charlamos con la profe después de la evaluación previa.</p>'
   + H + PIE.format('Clase gratis →'), None, None),
}

PORTADAS = {
 'reel-enero-portada-claro': ('claro', H + '<div class="eye">Diciembre</div><h1 style="font-size:180px">No hace<br>falta esperar<br>a <em>enero</em></h1><p class="sub">Arrancá ahora y llegá con el hábito armado.</p>' + H + '<div class="linea"></div>'),
}

HIST = {
 '2026-11-30-a-historia': ('foto', H + '<div class="eye">Lunes</div><h1>Arrancamos<br>la <em>semana</em></h1><p class="sub">20 minutos con la profe al lado. ¿Te sumás?</p>', 'd28_0910_remo_kettle_ventanal', '45% 30%'),
 # Desde el 29/11 todas las historias salen solas (Flor no pone más stickers): v2 sin espacio para sticker.
 '2026-11-30-b-historia-v2': ('claro', '<div class="eye" style="margin-top:120px">Desde diciembre</div><h1>¿Mañana<br>o <em>tarde?</em></h1><p class="sub">Hay turnos para las dos.</p>'
   '<div class="dato" style="font-size:34px"><b>Lunes a jueves:</b> de 8 a 11 y de 16 a 20:30<br><b>Viernes:</b> de 8 a 10 y de 16 a 19</div>'
   '<p class="sub" style="margin-top:30px">Tu primera clase es gratis: la reservás desde el link de la bio.</p>' + H + '<div class="linea"></div>', None, None),
 '2026-12-01-a-historia': ('foto', H + '<div class="eye">Desde hoy</div><h1>También<br>a las <em>8</em></h1><p class="sub">Se suma el turno temprano. Los horarios completos están en el feed.</p>', 'd28_9f52_rodilla_arriba_espejo', '50% 28%'),
 '2026-12-01-b-historia-v2': ('foto', H + '<div class="eye">De cerca</div><h1>Esto es<br>el <em>traje</em></h1><p class="sub">Traje y pantalón con electrodos que activan los músculos mientras te movés. La profe ajusta la intensidad con vos.</p>', 'd28_fd6c_traje_imotion_sentadilla', '50% 40%'),
 '2026-12-02-a-historia': ('oscuro', '<div class="ilus-h">' + ILUS['guantes']('#2B7BFF', 'rgba(43,123,255,.18)') + '</div><div style="height:520px"></div><div class="eye">Serie · Nueva entrega</div><h1>Electro<br>fitness<br>y <em>boxeo</em></h1><p class="sub">Ya está en el feed. Pasá a verla y mandásela a quien vive con los guantes puestos.</p>' + H, None, None),
 '2026-12-02-b-historia-v2': ('foto', H + '<div class="eye">¿Hacés boxeo?</div><h1>Hay un<br>programa<br><em>para eso</em></h1><p class="sub">El equipo i-motion tiene uno pensado para boxeo y bodycombat: Combat. La profe lo suma si va con tu plan.</p>', 'd28_b442_superman_mancuernas_profe', '55% 30%'),
 '2026-12-03-a-historia': ('foto', H + '<div class="eye">Así se entrena</div><h1>Cada ejercicio,<br><em>a tu medida</em></h1><p class="sub">La profe mira, corrige y ajusta con vos.</p>', 'd28_d57f_bisagra_pierna_pared_cerca', '40% 30%'),
 '2026-12-03-b-historia-v2': ('claro', '<div class="eye" style="margin-top:120px">Lo que más nos preguntan</div><h1>¿Necesito<br><em>experiencia?</em></h1><p class="sub">No. La profe te guía desde el primer minuto, aunque nunca hayas entrenado. Vos venís con ropa cómoda; el traje te lo ponemos acá.</p>' + H + '<div class="linea"></div><div class="pie" style="margin-top:28px"><span>Córdoba 340 · Cipolletti</span><span class="boton">Clase gratis · link en la bio</span></div>', None, None),
 '2026-12-04-a-historia-v2': ('foto', H + '<div class="eye">Viernes</div><h1>Tu clase<br>de prueba es<br><em>gratis</em></h1><p class="sub">Tocá el link de la bio, completá el formulario y elegí tu horario.</p>', 'd28_8d5e_sentadilla_barra_ventanal', '50% 25%'),
}

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        tablas = ((POSTS, 'post', 1350, 'png'), (HIST, 'hist', 1920, 'png'),
                  ({k: (e, c, None, None) for k, (e, c) in PORTADAS.items()}, 'hist', 1920, 'jpg'))
        for tabla, tipo, h, ext in tablas:
            pg = b.new_page(viewport={'width': 1080, 'height': h})
            for k, (est, cuerpo, img, pos) in tabla.items():
                pg.set_content(P.html(S.pieza(tipo, est, cuerpo, img, pos))); pg.wait_for_timeout(250)
                kw = {'type': 'jpeg', 'quality': 92} if ext == 'jpg' else {}
                pg.locator('.pz').screenshot(path=f'{out}/{k}.{ext}', **kw)
                sz = pg.evaluate("(()=>{const z=document.querySelector('.pz');return [z.scrollHeight,z.clientHeight]})()")
                if sz[0] > sz[1] + 2: print('DESBORDA', k, sz)
        b.close()
    print('ok')
