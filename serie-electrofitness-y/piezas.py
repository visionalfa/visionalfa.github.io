# Serie "Electrofitness y…": carrusel de 5 placas por tema.
# Uso: python3 piezas.py <tema> <salida>   (tema = clave de TEMAS)
import os, sys, importlib.util
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('sem', os.path.join(AQUI, '..', 'semana-2026-11-06', 'piezas.py'))
S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
P = S.P
sys.path.insert(0, AQUI)
from ilus import ILUS

P.CSS += '''
.serie{font-family:'Inter Display';font-style:italic;font-weight:900;text-transform:uppercase;letter-spacing:.02em;font-size:30px;color:#8EB6FF;position:relative;z-index:3}
.claro .serie{color:#1565FF}
.dato{position:relative;z-index:3;margin-top:36px;padding:22px 28px;border-left:6px solid #1565FF;background:rgba(21,101,255,.07);font-size:27px;line-height:1.35;font-weight:500;color:#2A2F3A}
.dato b{font-weight:800;color:#0B0D12}
.ilus{position:absolute;z-index:2}
.claro .ilus{top:100px;right:70px;width:360px;height:360px}
.oscuro .ilus{top:110px;right:40px;width:380px;height:380px;opacity:.95;filter:drop-shadow(0 0 30px rgba(43,123,255,.35))}
/* placas claras (estética dic 2026): fondo blanco y rayo azul claro atrás, como en las oscuras */
.claro{background:#FFFFFF}
.claro .bg-rc{position:absolute;right:-220px;top:220px;width:900px;height:1125px;fill:rgba(43,123,255,.10);z-index:1}
.nro{font-family:'Inter Display';font-style:italic;font-weight:900;font-size:120px;color:#1565FF;line-height:1;position:relative;z-index:3}
'''
H = '<div class="hueco"></div>'
RAYO_CLARO = '<svg viewBox="0 0 40 50" class="bg-rc"><path d="M26 1 L5 29 L18 29 L13 49 L35 19 L22 19 Z"/></svg>'

def tapa(tema, sub, ilus=None):
    il = f'<div class="ilus">{ILUS[ilus]("#2B7BFF","rgba(43,123,255,.18)")}</div>' if ilus else ''
    return ('oscuro', il + f'<div class="eye" style="margin-top:250px">Serie · Electrofitness y…</div><h1 style="font-size:170px">Electro<br>fitness<br>y <em>{tema}</em></h1><p class="sub">{sub}</p>' + H + '<div class="pie"><span>Deslizá</span><span class="boton">Ver más →</span></div>')
def tapa_clara(tema, sub, ilus=None):
    # tapa clara (dic 2026): para cuando el damero claro/oscuro del feed pide claro ese día
    il = f'<div class="ilus">{ILUS[ilus]()}</div>' if ilus else ''
    return ('claro', RAYO_CLARO + il + f'<div class="eye" style="margin-top:250px">Serie · Electrofitness y…</div><h1 style="font-size:170px">Electro<br>fitness<br>y <em>{tema}</em></h1><p class="sub">{sub}</p>' + H + '<div class="pie"><span>Deslizá</span><span class="boton">Ver más →</span></div>')
def tapa_clara_foto(tema, sub):
    # tapa clara para ilustración realista (dic 2026): deja libre el cuadrado de arriba a la derecha (640-1080 x 0-460),
    # donde se pega la ilustración en Canva; el rayo baja para no cruzarse con ella.
    return ('claro', RAYO_CLARO.replace('class="bg-rc"', 'class="bg-rc" style="top:480px"') + f'<div class="eye" style="margin-top:250px">Serie · Electrofitness y…</div><h1 style="font-size:170px">Electro<br>fitness<br>y <em>{tema}</em></h1><p class="sub">{sub}</p>' + H + '<div class="pie"><span>Deslizá</span><span class="boton">Ver más →</span></div>')
def placa(n, titulo, texto, dato, ilus=None):
    il = f'<div class="ilus">{ILUS[ilus]()}</div>' if ilus else ''
    return ('claro', RAYO_CLARO + il + f'<div class="serie" style="margin-top:150px">Electrofitness y…</div><div class="nro" style="margin-top:30px">{n:02d}</div><h1 style="font-size:124px">{titulo}</h1><p class="sub">{texto}</p><div class="dato">{dato}</div>' + H + '<div class="linea"></div>')
def cierre(titulo, texto):
    return ('oscuro', f'<div class="eye" style="margin-top:300px">PowerFit</div><h1>{titulo}</h1><p class="sub">{texto}</p>' + H + '<div class="pie"><span>Córdoba 340 · Cipolletti</span><span class="boton">Clase gratis →</span></div>')

TEMAS = {
 'running': [
   tapa('running', 'Si salís a correr, esto te puede ayudar a correr mejor y a llegar con más piernas a la próxima salida.', 'corredor'),
   placa(1, 'Piernas y<br>glúteos que<br><em>sostienen</em>', 'Más fuerza en glúteos, piernas y abdomen ayuda a que la zancada sea más estable y el cuerpo absorba mejor cada paso.', 'En el equipo i-motion hay programas de <b>fuerza</b> y uno específico de <b>glúteos</b> que la profe puede sumar a tu clase.', 'pesa'),
   placa(2, 'Más<br><em>resistencia</em>', 'Trabajar la resistencia muscular hace que el cansancio llegue más tarde, sobre todo en los últimos kilómetros.', 'El programa <b>Resistencia</b> está pensado para mejorar la resistencia a la fatiga y la capacidad aeróbica.', 'cronometro'),
   placa(3, 'Y para<br>después:<br><em>recuperar</em>', 'Después de una salida larga, una sesión suave puede ayudar a que las piernas se sientan más livianas.', 'Los programas de recuperación como <b>Capillary</b> y <b>Drenaje</b> trabajan con impulsos suaves que activan la circulación.', 'bateria'),
   cierre('No reemplaza<br>tus <em>salidas</em>', 'Las complementa. 20 minutos, una o dos veces por semana, y la profe arma el plan según cómo venís corriendo.'),
 ],
 'futbol': [
   tapa('fútbol', 'Si jugás los fines de semana o entrenás con tu equipo, esto te puede ayudar a llegar mejor a cada partido.', 'arco'),
   placa(1, 'Fuerza<br>para el<br><em>arranque</em>', 'Piques, saltos y cambios de dirección salen de piernas, glúteos y abdomen fuertes. Trabajarlos puede ayudarte a sentirte más firme en cada jugada.', 'El equipo i-motion tiene un programa automático de <b>Preparación Fútbol</b>, pensado para trabajar la resistencia y la fuerza explosiva.', 'sentadilla'),
   placa(2, 'Llegar entero<br>al <em>segundo<br>tiempo</em>', 'Trabajar la resistencia muscular puede ayudar a que el cansancio en las piernas llegue más tarde.', 'Ese programa combina fuerza y <b>resistencia</b>. La profe decide cómo sumarlo a tu clase según tu evaluación previa.', 'pelota'),
   placa(3, 'Y después<br>del partido:<br><em>aflojar</em>', 'Una sesión suave después de jugar puede ayudar a que el cuerpo se sienta más suelto.', 'Entre los programas recovery está <b>Contracturas</b>, con impulsos suaves para la tensión muscular. Si tenés una molestia o una lesión, primero consultá con tu médico.', 'bateria'),
   cierre('No reemplaza<br>la <em>cancha</em>', 'La complementa. 20 minutos, una o dos veces por semana, y la profe arma el plan después de la evaluación previa.'),
 ],
 'amigas': [
   tapa('amigas', 'Con tu amiga, tu hermana o tu pareja: entrenar de a dos (o de a tres) tiene lo suyo.', 'duo'),
   placa(1, 'Cada una<br>con su<br><em>intensidad</em>', 'Pueden entrenar juntas aunque una recién arranque y la otra venga entrenando hace rato. Cada traje se regula por separado.', 'En el equipo i-motion cada persona tiene <b>su propio programa y su intensidad</b>. La profe los va ajustando durante toda la clase.', 'perillas'),
   placa(2, 'De a dos<br>cuesta menos<br><em>arrancar</em>', 'Cuando alguien te espera, es más difícil inventar excusas. Y la clase se pasa volando.', 'Las clases son en grupos de <b>hasta 3 personas</b>, de 20 minutos y con la profe siempre al lado.', 'calendario'),
   placa(3, 'Aunque<br>busquen<br><em>otra cosa</em>', 'Una quiere más fuerza, la otra trabajar glúteos y la tercera recién empieza. Se puede, en la misma clase.', 'La profe elige el programa de cada una: por ejemplo <b>Fuerza</b>, <b>Glúteos</b> o <b>Basic</b>, pensado para quien recién empieza.', 'duo'),
   cierre('Traé a<br>tu <em>amiga</em>', 'La clase de prueba es gratis para cada una. Completen el formulario del link de la bio y elijan su horario. Cada una hace su evaluación previa.'),
 ],
 'boxeo': [
   tapa('boxeo', 'Si entrenás boxeo, hacés bodycombat o te tienta empezar, esto te puede sumar.', 'guantes'),
   placa(1, 'Golpes<br>con más<br><em>base</em>', 'Un buen golpe arranca en las piernas, pasa por la cadera y el abdomen y termina en el brazo. Fortalecer todo eso junto puede ayudarte a sentirte más firme.', 'El equipo i-motion tiene un programa automático <b>Combat</b>, pensado para bodycombat y boxeo.', 'bolsa'),
   placa(2, 'Aguantar<br>el último<br><em>round</em>', 'Trabajar la resistencia muscular puede ayudar a que el cansancio en brazos y hombros llegue más tarde.', 'Con el programa <b>Resistencia</b>, pensado para la resistencia a la fatiga, la profe puede sumar ese trabajo a tu clase.', 'cronometro'),
   placa(3, 'Hombros<br>y espalda,<br><em>más sueltos</em>', 'Después de una semana de guantes y bolsa, una sesión suave puede ayudar a que el cuerpo se sienta más liviano.', 'Entre los programas recovery están <b>Contracturas</b> y <b>Relax</b>, con impulsos suaves. Si tenés una molestia o una lesión, primero consultá con tu médico.', 'bateria'),
   cierre('No reemplaza<br>tus <em>guantes</em>', 'Los complementa. 20 minutos, una o dos veces por semana, y la profe arma el plan después de la evaluación previa.'),
 ],
 'baile': [
   tapa_clara('baile', 'Si vas a zumba, a ritmos, a danza o simplemente no parás de bailar, esto te puede sumar.', 'bailarina'),
   placa(1, 'Piernas<br>y core que<br><em>sostienen</em>', 'Pasos, saltos y giros salen de piernas, glúteos y abdomen fuertes. Trabajarlos puede ayudarte a sentirte más firme y con más control.', 'El equipo i-motion tiene un programa automático <b>Dance</b>, pensado para quienes bailan.', 'sentadilla'),
   placa(2, 'Llegar con<br>ganas a la<br><em>última canción</em>', 'Trabajar la resistencia muscular puede ayudar a que el cansancio en las piernas llegue más tarde.', 'Con programas como <b>Resistencia</b> o <b>Cardio</b>, la profe puede sumar ese trabajo a tu clase según tu evaluación previa.', 'notas'),
   placa(3, 'Y después:<br>piernas<br><em>más livianas</em>', 'Después de una semana de clases y ensayos, una sesión suave puede ayudar a que el cuerpo se sienta más suelto.', 'Entre los programas recovery están <b>Capillary</b> y <b>Relax</b>, con impulsos suaves. Si tenés una molestia o una lesión, primero consultá con tu médico.', 'bateria'),
   cierre('No reemplaza<br>tu <em>clase de baile</em>', 'La complementa. 20 minutos, una o dos veces por semana, y la profe arma el plan después de la evaluación previa. Tu clase de prueba es gratis: la reservás desde el link de la bio.'),
 ],
}

TEMAS['baile-base'] = [tapa_clara_foto('baile', 'Si vas a zumba, a ritmos, a danza o simplemente no parás de bailar, esto te puede sumar.')]

TEMAS['oficina'] = [
   tapa('oficina', 'Si pasás muchas horas sentada frente a la compu y terminás el día con la espalda cargada, esto te puede sumar.', 'escritorio'),
   placa(1, 'Core y<br>espalda que<br><em>sostienen</em>', 'Pasar muchas horas sentada pide un abdomen y una espalda fuertes. Trabajarlos puede ayudarte a sentirte más firme en la silla y al moverte.', 'El equipo i-motion tiene programas de <b>Abdominal</b> y <b>Fuerza</b>, y uno llamado <b>Dolor mecánico</b>, pensado para trabajar el control postural.', 'sentadilla'),
   placa(2, 'Aflojar<br>la <em>tensión</em>', 'Después de una semana de compu, reuniones y apuro, una sesión suave puede ayudar a que la espalda se sienta más suelta.', 'Entre los programas recovery está <b>Contracturas</b>, con impulsos suaves para la tensión de la espalda. Si tenés dolor o una lesión, primero consultá con tu médico.', 'estirar'),
   placa(3, 'Entra en<br>tu <em>día</em>', 'La clase dura 20 minutos: antes del trabajo, al mediodía o a la salida. Y podés cerrar la sesión más tranquila.', 'El programa <b>Relax</b> trabaja con impulsos suaves. La profe arma tu plan después de la evaluación previa.', 'cronometro'),
   cierre('No reemplaza<br>tus <em>pausas</em>', 'Las complementa: levantate, estirá, caminá un rato. Y para sumar fuerza, 20 minutos con la profe al lado. Tu clase de prueba es gratis: la reservás desde el link de la bio.'),
]

TEMAS['oficina-clara'] = [tapa_clara('oficina', 'Si pasás muchas horas sentada frente a la compu y terminás el día con la espalda cargada, esto te puede sumar.', 'escritorio')]

TEMAS['suelo-pelvico'] = [
   (lambda t: (t[0], t[1].replace('margin-top:250px', 'margin-top:170px').replace('font-size:170px', 'font-size:146px;line-height:1.08').replace('y <em>suelo pélvico</em>', 'y <em>suelo<br>pélvico</em>')))(
     tapa_clara('suelo pélvico', 'Una zona de la que se habla poco y que trabaja todo el día: cuando te reís, saltás, levantás algo o entrenás.', 'puente')),
   placa(1, 'Una zona<br>que <em>sostiene</em>', 'El suelo pélvico trabaja junto con el abdomen y la espalda baja para darte estabilidad en el día a día.', 'El equipo i-motion tiene un programa de <b>Suelo pélvico</b>, pensado para trabajar la estabilidad y el control de la zona.', 'estirar'),
   placa(2, 'Junto con<br>tu <em>core</em>', 'En la clase se puede combinar con ejercicios simples de abdomen y glúteos, a tu ritmo y sin cargar peso.', 'La profe puede sumar programas como <b>Abdominal</b> o <b>Glúteos</b> y va ajustando la intensidad con vos durante toda la clase.', 'perillas'),
   placa(3, 'Primero,<br><em>tu médico</em>', 'Si tenés alguna molestia, estás en tratamiento o querés volver a entrenar después de un embarazo, consultalo antes con tu médico.', 'Antes de empezar hay una <b>evaluación previa</b> y se pide apto médico según cada caso. El embarazo y el posparto reciente están entre las contraindicaciones del equipo.', 'planilla'),
   cierre('No reemplaza<br>a tu <em>especialista</em>', 'Lo complementa. 20 minutos con la profe al lado, después de la evaluación previa. Tu clase de prueba es gratis: la reservás desde el link de la bio.'),
]

if __name__ == '__main__':
    tema, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for i, (est, cuerpo) in enumerate(TEMAS[tema], 1):
            pg.set_content(P.html(S.pieza('post', est, cuerpo))); pg.wait_for_timeout(200)
            pg.locator('.pz').screenshot(path=f'{out}/electrofitness-y-{tema}-{i}.png')
            sz = pg.evaluate("(()=>{const z=document.querySelector('.pz');return [z.scrollHeight,z.clientHeight]})()")
            if sz[0] > sz[1] + 2: print('DESBORDA', i, sz)
        b.close()
    print('ok')

