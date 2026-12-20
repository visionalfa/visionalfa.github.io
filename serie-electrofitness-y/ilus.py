# Ilustraciones de línea para la serie "Electrofitness y…" (SVG propio, estilo PowerFit).
# Cada función devuelve un <svg>. c = color de trazo, f = color de relleno suave.

def _svg(body, vb='0 0 200 200', c='#1565FF', f='#DCE7FF', w=8):
    return (f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="{c}" '
            f'stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" style="--f:{f}">{body}</svg>')

RAYO = '<path d="M0 0 L-14 20 L-4 20 L-8 36 L10 12 L0 12 Z" fill="currentColor" stroke="none"/>'

def corredor(c='#1565FF', f='#DCE7FF'):
    return _svg(f'''
  <circle cx="150" cy="100" r="62" fill="{f}" stroke="none"/>
  <g stroke-width="5" opacity=".55"><path d="M18 78h34M8 98h40M22 118h28"/></g>
  <circle cx="122" cy="34" r="14" fill="{c}" stroke="none"/>
  <path d="M114 52 L98 100"/>
  <path d="M110 60 L88 74 L74 92"/>
  <path d="M110 60 L134 74 L152 62"/>
  <path d="M98 100 L128 120 L120 158 L136 162"/>
  <path d="M98 100 L80 132 L52 140 L46 128"/>
  <g transform="translate(170 26)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

def sentadilla(c='#1565FF', f='#DCE7FF'):
    return _svg(f'''
  <ellipse cx="104" cy="168" rx="70" ry="10" fill="{f}" stroke="none"/>
  <circle cx="92" cy="40" r="14" fill="{c}" stroke="none"/>
  <path d="M96 58 L112 104"/>
  <path d="M100 66 L140 74 L160 70"/>
  <path d="M112 104 L80 118 L84 160 L100 162"/>
  <path d="M112 104 L120 134 L132 160 L148 162" opacity=".55"/>
  <path d="M58 92c10-12 26-12 36 0" stroke-width="5" opacity=".6"/>
  <g transform="translate(46 112)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

def cronometro(c='#1565FF', f='#DCE7FF'):
    return _svg(f'''
  <circle cx="100" cy="112" r="64" fill="{f}"/>
  <path d="M86 34h28M100 34v14M150 60l10-10"/>
  <path d="M100 112 L100 76" stroke-width="9"/>
  <path d="M100 112 L126 126" stroke-width="7"/>
  <circle cx="100" cy="112" r="6" fill="{c}" stroke="none"/>
  <path d="M18 186h40l10-18 14 32 12-26 8 12h80" stroke-width="5"/>''', vb='0 0 200 214', c=c, f=f)

def bateria(c='#1565FF', f='#DCE7FF'):
    return _svg(f'''
  <rect x="38" y="62" width="112" height="70" rx="14"/>
  <path d="M158 84v26" stroke-width="10"/>
  <rect x="52" y="76" width="56" height="42" rx="6" fill="{f}" stroke="none"/>
  <g transform="translate(104 72)" style="color:{c}">{RAYO}</g>
  <path d="M30 160c20-14 40 14 60 0s40 14 60 0s30 10 40 4" stroke-width="5" opacity=".6"/>
  <path d="M30 182c20-14 40 14 60 0s40 14 60 0s30 10 40 4" stroke-width="5" opacity=".35"/>''', c=c, f=f)

def pesa(c='#1565FF', f='#DCE7FF'):
    return _svg(f'''
  <ellipse cx="100" cy="186" rx="62" ry="9" fill="{f}" stroke="none"/>
  <path d="M68 92 C62 40 138 40 132 92" stroke-width="12"/>
  <circle cx="100" cy="126" r="54" fill="{f}" stroke-width="9"/>
  <g transform="translate(102 104) scale(1.5)" style="color:{c}">{RAYO}</g>
  <path d="M28 70l-14-6M26 100H10M172 70l14-6M174 100h16" stroke-width="6" opacity=".6"/>''', c=c, f=f)


def pelota(c='#1565FF', f='#DCE7FF'):
    # pelota de fútbol clásica (pentágono central + costuras) con líneas de movimiento
    return _svg(f'''
  <ellipse cx="112" cy="184" rx="58" ry="8" fill="{f}" stroke="none"/>
  <circle cx="112" cy="104" r="66" fill="{f}"/>
  <path d="M112 80 L134 96 L126 122 L98 122 L90 96 Z" fill="{c}" stroke-width="5"/>
  <path d="M112 80 L112 46 M134 96 L166 84 M126 122 L144 150 M98 122 L80 150 M90 96 L58 84" stroke-width="5"/>
  <path d="M112 46 L88 40 M112 46 L136 40 M166 84 L172 110 M144 150 L128 168 M80 150 L96 168 M58 84 L52 110" stroke-width="5" opacity=".7"/>
  <g stroke-width="6" opacity=".55"><path d="M10 70h26M4 100h28M14 130h22"/></g>''', c=c, f=f)

def arco(c='#1565FF', f='#DCE7FF'):
    # arco de fútbol con red y pelota entrando + rayo
    return _svg(f'''
  <path d="M10 178h180" stroke-width="6" opacity=".6"/>
  <path d="M30 176 V52 H170 V176" stroke-width="9"/>
  <path d="M30 52 L50 72 H150 L170 52 M50 72 V176 M150 72 V176" stroke-width="4" opacity=".7"/>
  <g stroke-width="3" opacity=".45"><path d="M70 72v104M90 72v104M110 72v104M130 72v104M50 96h100M50 120h100M50 144h100"/></g>
  <circle cx="118" cy="140" r="24" fill="{f}" stroke-width="6"/>
  <path d="M118 128 L128 136 L124 148 L112 148 L108 136 Z" fill="{c}" stroke="none"/>
  <g transform="translate(176 20)" style="color:{c}">{RAYO}</g>''', vb='0 0 200 200', c=c, f=f)

def duo(c='#1565FF', f='#DCE7FF'):
    # dos personas chocando las manos arriba (entrenar de a dos) + rayo
    return _svg(f'''
  <ellipse cx="100" cy="184" rx="84" ry="9" fill="{f}" stroke="none"/>
  <circle cx="100" cy="30" r="20" fill="{f}" stroke="none"/>
  <circle cx="58" cy="62" r="13" fill="{c}" stroke="none"/>
  <path d="M60 78 L64 124"/>
  <path d="M62 88 L84 62 L96 38"/>
  <path d="M62 90 L40 108"/>
  <path d="M64 124 L50 152 L44 178"/>
  <path d="M64 124 L76 154 L80 178"/>
  <circle cx="142" cy="62" r="13" fill="{c}" stroke="none"/>
  <path d="M140 78 L136 124"/>
  <path d="M138 88 L116 62 L104 38"/>
  <path d="M138 90 L160 108"/>
  <path d="M136 124 L124 154 L120 178"/>
  <path d="M136 124 L150 152 L156 178"/>
  <g stroke-width="5" opacity=".6"><path d="M84 22l-8-8M116 22l8-8M100 12V2"/></g>
  <g transform="translate(176 110)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

def perillas(c='#1565FF', f='#DCE7FF'):
    # dos perillas de intensidad en posiciones distintas (cada traje con la suya)
    return _svg(f'''
  <rect x="14" y="40" width="172" height="120" rx="20" fill="{f}" stroke-width="7"/>
  <circle cx="62" cy="96" r="30" fill="#fff"/>
  <path d="M62 96 L44 78" stroke-width="9"/>
  <circle cx="138" cy="96" r="30" fill="#fff"/>
  <path d="M138 96 L162 88" stroke-width="9"/>
  <g stroke-width="4" opacity=".6"><path d="M30 120l-6 6M62 58v-8M94 120l6 6M106 120l-6 6M138 58v-8M170 120l6 6"/></g>
  <path d="M40 142h44M116 142h44" stroke-width="5" opacity=".5"/>
  <g transform="translate(100 10)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

def calendario(c='#1565FF', f='#DCE7FF'):
    # calendario con dos días marcados (se agendan juntas)
    return _svg(f'''
  <rect x="24" y="38" width="152" height="140" rx="16" fill="#fff"/>
  <path d="M24 74h152" stroke-width="7"/>
  <rect x="28" y="42" width="144" height="28" rx="10" fill="{f}" stroke="none"/>
  <path d="M62 24v28M138 24v28" stroke-width="9"/>
  <g stroke-width="4" opacity=".35"><path d="M50 100h16M92 100h16M134 100h16M50 128h16M134 128h16M50 156h16M92 156h16M134 156h16"/></g>
  <circle cx="100" cy="128" r="17" fill="{f}" stroke-width="6"/>
  <path d="M92 128l6 6 11-12" stroke-width="5"/>
  <g transform="translate(100 18) scale(.9)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

def guantes(c='#1565FF', f='#DCE7FF'):
    # par de guantes de boxeo colgando de sus cordones + rayo
    return _svg(f'''
  <ellipse cx="100" cy="188" rx="74" ry="8" fill="{f}" stroke="none"/>
  <path d="M100 10 L68 52 M100 10 L136 52" stroke-width="5" opacity=".7"/>
  <g transform="rotate(-10 62 112)">
    <path d="M38 96 C34 66 52 54 70 56 C92 58 100 74 98 98 L96 132 C96 146 86 152 72 152 L54 152 C42 152 36 144 36 132 Z" fill="{f}"/>
    <path d="M40 104 C30 100 22 112 28 124 C32 132 38 132 40 130" />
    <rect x="38" y="150" width="58" height="26" rx="6" fill="#fff"/>
    <path d="M52 76 C62 70 78 70 86 80" stroke-width="5" opacity=".55"/>
  </g>
  <g transform="rotate(10 138 112)">
    <path d="M162 96 C166 66 148 54 130 56 C108 58 100 74 102 98 L104 132 C104 146 114 152 128 152 L146 152 C158 152 164 144 164 132 Z" fill="{f}"/>
    <path d="M160 104 C170 100 178 112 172 124 C168 132 162 132 160 130" />
    <rect x="104" y="150" width="58" height="26" rx="6" fill="#fff"/>
    <path d="M148 76 C138 70 122 70 114 80" stroke-width="5" opacity=".55"/>
  </g>
  <g transform="translate(180 28)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

def bolsa(c='#1565FF', f='#DCE7FF'):
    # bolsa de boxeo colgada, con líneas de impacto y rayo
    return _svg(f'''
  <path d="M100 4 V22 M100 22 L76 44 M100 22 L124 44" stroke-width="5"/>
  <rect x="64" y="44" width="72" height="136" rx="24" fill="{f}"/>
  <path d="M64 70 H136 M64 154 H136" stroke-width="5" opacity=".6"/>
  <g stroke-width="6" opacity=".7"><path d="M20 98 L42 104 M16 122 L42 122 M20 146 L42 140"/></g>
  <g transform="translate(104 98) scale(1.3)" style="color:{c}">{RAYO}</g>
  <ellipse cx="100" cy="194" rx="46" ry="5" fill="{f}" stroke="none"/>''', vb='0 0 200 204', c=c, f=f)

def bailarina(c='#1565FF', f='#DCE7FF'):
    # persona bailando: un brazo arriba, cadera de costado, pierna en paso + notas musicales
    return _svg(f'''
  <ellipse cx="96" cy="186" rx="70" ry="8" fill="{f}" stroke="none"/>
  <circle cx="96" cy="100" r="58" fill="{f}" stroke="none"/>
  <circle cx="90" cy="40" r="14" fill="{c}" stroke="none"/>
  <path d="M92 56 Q100 80 94 104"/>
  <path d="M94 64 L118 44 L128 14"/>
  <path d="M92 66 L66 80 L50 70"/>
  <path d="M94 104 L120 132 L118 176 L132 180"/>
  <path d="M94 104 L74 140 L52 152"/>
  <path d="M152 46 V18 L176 12 V40" stroke-width="5"/>
  <ellipse cx="146" cy="47" rx="8" ry="6" fill="{c}" stroke="none"/>
  <ellipse cx="170" cy="41" rx="8" ry="6" fill="{c}" stroke="none"/>
  <path d="M30 32 V12 L40 16" stroke-width="5" opacity=".7"/>
  <ellipse cx="25" cy="33" rx="6" ry="5" fill="{c}" stroke="none" opacity=".7"/>
  <g transform="translate(170 110)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

def notas(c='#1565FF', f='#DCE7FF'):
    # parlante con ondas y notas musicales
    return _svg(f'''
  <ellipse cx="100" cy="188" rx="70" ry="8" fill="{f}" stroke="none"/>
  <rect x="34" y="60" width="80" height="120" rx="14" fill="#fff"/>
  <circle cx="74" cy="138" r="26" fill="{f}" stroke-width="7"/>
  <circle cx="74" cy="138" r="7" fill="{c}" stroke="none"/>
  <circle cx="74" cy="86" r="10" fill="{f}" stroke-width="6"/>
  <path d="M128 112c10 8 10 22 0 30M144 100c18 14 18 40 0 54" stroke-width="6" opacity=".7"/>
  <path d="M140 60 V22 L176 14 V52" stroke-width="6"/>
  <ellipse cx="132" cy="61" rx="10" ry="8" fill="{c}" stroke="none"/>
  <ellipse cx="168" cy="53" rx="10" ry="8" fill="{c}" stroke="none"/>
  <g transform="translate(80 22)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

def escritorio(c='#1565FF', f='#DCE7FF'):
    # persona sentada en la compu (oficina): silla, escritorio y notebook
    return _svg(f'''
  <ellipse cx="100" cy="186" rx="76" ry="8" fill="{f}" stroke="none"/>
  <circle cx="84" cy="96" r="60" fill="{f}" stroke="none"/>
  <circle cx="66" cy="44" r="14" fill="{c}" stroke="none"/>
  <path d="M68 62 Q62 90 66 116"/>
  <path d="M68 72 L96 96 L124 92"/>
  <path d="M66 116 L108 118 L108 166 L120 168"/>
  <path d="M40 100 L44 140 M44 140 L32 180 M44 140 L60 180" stroke-width="6"/>
  <path d="M30 98 Q38 120 66 120" stroke-width="6" opacity=".6"/>
  <path d="M100 124 H184 M172 124 V182" stroke-width="7"/>
  <path d="M138 122 L150 82 L182 82 L172 122" fill="#fff" stroke-width="6"/>
  <g transform="translate(36 22)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

def estirar(c='#1565FF', f='#DCE7FF'):
    # persona parada estirando los brazos arriba, espalda larga
    return _svg(f'''
  <ellipse cx="100" cy="186" rx="64" ry="8" fill="{f}" stroke="none"/>
  <circle cx="100" cy="104" r="62" fill="{f}" stroke="none"/>
  <circle cx="100" cy="58" r="14" fill="{c}" stroke="none"/>
  <path d="M100 76 L100 124"/>
  <path d="M100 82 L84 50 L90 14"/>
  <path d="M100 82 L116 50 L110 14"/>
  <path d="M100 124 L86 176 L74 180"/>
  <path d="M100 124 L114 176 L126 180"/>
  <path d="M60 80 Q52 100 60 120 M140 80 Q148 100 140 120" stroke-width="5" opacity=".6"/>
  <g transform="translate(162 40)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

ILUS = {'pesa': pesa, 'corredor': corredor, 'sentadilla': sentadilla, 'cronometro': cronometro, 'bateria': bateria, 'pelota': pelota, 'arco': arco, 'duo': duo, 'perillas': perillas, 'calendario': calendario, 'guantes': guantes, 'bolsa': bolsa, 'bailarina': bailarina, 'notas': notas, 'escritorio': escritorio, 'estirar': estirar}

def puente(c='#1565FF', f='#DCE7FF'):
    # persona acostada boca arriba haciendo puente de glúteos (suelo pélvico / core)
    return _svg(f'''
  <ellipse cx="100" cy="170" rx="84" ry="9" fill="{f}" stroke="none"/>
  <circle cx="104" cy="112" r="58" fill="{f}" stroke="none"/>
  <circle cx="34" cy="150" r="13" fill="{c}" stroke="none"/>
  <path d="M50 150 L104 112"/>
  <path d="M104 112 L138 104 L150 160 L166 162"/>
  <path d="M60 160 L94 162" stroke-width="7"/>
  <path d="M88 84 Q104 70 120 84" stroke-width="5" opacity=".6"/>
  <g transform="translate(150 40)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

def planilla(c='#1565FF', f='#DCE7FF'):
    # planilla con tildes: evaluación previa
    return _svg(f'''
  <circle cx="104" cy="104" r="64" fill="{f}" stroke="none"/>
  <rect x="58" y="34" width="88" height="128" rx="10" fill="#fff"/>
  <path d="M84 30 h36 v14 h-36 z" fill="{c}" stroke="none"/>
  <path d="M74 72 l8 8 l14 -16 M74 104 l8 8 l14 -16 M74 136 l8 8 l14 -16" stroke-width="6"/>
  <path d="M108 76 h26 M108 108 h26 M108 140 h18" stroke-width="5" opacity=".6"/>
  <g transform="translate(166 30)" style="color:{c}">{RAYO}</g>''', c=c, f=f)

ILUS['puente'] = puente
ILUS['planilla'] = planilla
