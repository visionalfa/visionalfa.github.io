# PowerFit · semana del 23 al 29 de noviembre de 2026.
# Flor ya programó un reel por día (23-29/11). Acá van los posteos de los huecos de las 12:14 (24, 26, 28 y 29),
# las historias de lunes a viernes. La serie del miércoles se genera con serie-electrofitness-y/piezas.py (tema "amigas").
# Reusa estilos de semana-2026-11-06/piezas.py (que usa cyber-2026/piezas.py).
# Fotos: material nuevo del Drive subido por Flor el 18/11 (fotos-reales/d18_*).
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
 '2026-11-24-post-lo-puede-hacer-cualquiera': ('claro',
   '<div class="eye" style="margin-top:150px">Antes de empezar</div><h1>¿Lo puede<br>hacer<br><em>cualquiera?</em></h1>'
   '<p class="sub">Casi todo el mundo, pero no todo el mundo. Por eso antes de la primera clase hacemos una evaluación previa y, según el caso, te pedimos apto médico.</p>'
   '<div class="dato">Hay situaciones en las que no se recomienda: por ejemplo <b>marcapasos o implantes metálicos, embarazo, epilepsia o cardiopatía grave</b>, entre otras.</div>'
   + H + PIEC.format('Probalo gratis'), None, None),
 '2026-11-26-post-no-tenes-tiempo': ('foto', H +
   '<div class="eye">Fin de año a mil</div><h1>¿No tenés<br><em>tiempo?</em></h1>'
   '<p class="sub">20 minutos entran en cualquier agenda, aun en diciembre.</p>',
   'd18_0667_profe_corrige_press_colchoneta', '50% 20%'),
 '2026-11-28-post-dra-gonzalez': ('azul',
   '<div class="eye" style="margin-top:250px">Trabajamos en equipo</div><h1>Junto a la<br><em>Dra. Rocío<br>González</em></h1>'
   '<p class="sub">Médica clínica, especialista en diabetes, obesidad y medicina del estilo de vida. El movimiento y la consulta médica, cada uno en lo suyo.</p>'
   + H + PIE.format('Su contacto, en la bio'), None, None),
 '2026-11-29-post-no-te-gusta-el-gym': ('claro',
   '<div class="eye" style="margin-top:190px">Domingo</div><h1>¿No te<br>gusta el<br><em>gimnasio?</em></h1>'
   '<p class="sub">Esto es otra cosa: 20 minutos, grupos de hasta 3 y la profe al lado diciéndote qué hacer. Probá una clase gratis y después nos contás.</p>'
   + H + PIEC.format('Link en la bio →'), None, None),
}

HIST = {
 '2026-11-23-a-historia': ('foto', VELO_ARRIBA + '<div class="eye" style="margin-top:20px">Lunes</div><h1>Arranca<br>la <em>semana</em></h1>'
   '<p class="sub">Grupos chiquitos, cada una a su ritmo.</p>' + H, 'd18_c3d2_dos_alumnas_puente_traje', '60% 30%'),
 '2026-11-23-b-historia': ('claro', '<div class="eye" style="margin-top:120px">Contanos</div><h1>¿Qué te<br>frena para<br><em>probar?</em></h1>' + H + '<div class="linea"></div>', None, None),
 '2026-11-24-a-historia': ('oscuro', '<div class="eye" style="margin-top:120px">Encuesta</div><h1 style="font-size:150px">¿Sabías que<br>antes hay una<br><em>evaluación?</em></h1><p class="sub">Antes de tu primera clase charlamos y vemos si hace falta apto médico.</p>' + H, None, None),
 '2026-11-24-b-historia': ('foto', H + '<div class="eye">En cada clase</div><h1>La profe,<br><em>siempre</em><br>al lado</h1><p class="sub">Mira cada movimiento y ajusta la intensidad con vos.</p>', 'd18_4865_profe_parada_mira_alumna', '70% 30%'),
 '2026-11-25-a-historia': ('foto', VELO_ARRIBA + '<div class="eye" style="margin-top:20px">Encuesta</div><h1>¿Con quién<br><em>vendrías?</em></h1>' + H, 'd18_24c4_dos_alumnas_sonrien_colchoneta', '45% 30%'),
 '2026-11-25-b-historia': ('oscuro', '<div class="ilus-h">' + ILUS['duo']('#2B7BFF', 'rgba(43,123,255,.18)') + '</div><div style="height:520px"></div><div class="eye">Serie · Nueva entrega</div><h1>Electro<br>fitness<br>y <em>amigas</em></h1><p class="sub">Ya está en el feed. Pasá a verla y etiquetá a la amiga que traerías.</p>' + H, None, None),
 '2026-11-26-a-historia': ('claro', '<div class="eye" style="margin-top:120px">Sincerate</div><h1 style="font-size:150px">¿Qué tan<br>a mil venís<br>con el <em>fin<br>de año?</em></h1>' + H + '<div class="linea"></div>', None, None),
 '2026-11-26-b-historia': ('foto', H + '<div class="eye">Así se entrena</div><h1>A tu<br><em>medida</em></h1><p class="sub">La profe te acompaña y adapta cada ejercicio.</p>', 'd18_5762_profe_sostiene_pies', '60% 30%'),
 '2026-11-27-a-historia': ('foto', H + '<div class="eye">Viernes</div><h1>¿Cerrás la<br>semana<br><em>entrenando?</em></h1><p class="sub">20 minutos y listo. La primera clase es gratis.</p>', 'd18_6756_alumna_sentada_mancuerna', '62% 30%'),
 '2026-11-27-b-historia': ('azul', '<div class="eye" style="margin-top:120px">Para arrancar</div><h1>Reservá tu<br>clase<br><em>gratis</em></h1><p class="sub">Tocá el link, completá el formulario y elegí tu horario.</p>' + H, None, None),
}

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for tabla, tipo, h in ((POSTS, 'post', 1350), (HIST, 'hist', 1920)):
            pg = b.new_page(viewport={'width': 1080, 'height': h})
            for k, (est, cuerpo, img, pos) in tabla.items():
                pg.set_content(P.html(S.pieza(tipo, est, cuerpo, img, pos))); pg.wait_for_timeout(250)
                pg.locator('.pz').screenshot(path=f'{out}/{k}.png')
                sz = pg.evaluate("(()=>{const z=document.querySelector('.pz');return [z.scrollHeight,z.clientHeight]})()")
                if sz[0] > sz[1] + 2: print('DESBORDA', k, sz)
        b.close()
    print('ok')
