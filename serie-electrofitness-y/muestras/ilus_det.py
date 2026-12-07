# Muestra: ilustración más detallada (volumen, ropa, pelo, sombras) en estilo PowerFit
PIEL='#E9B48F'; PIEL_S='#C98B66'; TRAJE='#121826'; TRAJE_L='#26304A'; AZ='#1565FF'; AZL='#2B7BFF'; PELO='#3B2417'; PELO_L='#5A3825'
def bailarina_det(fondo='#DCE7FF'):
    return f'''<svg viewBox="0 0 400 420" xmlns="http://www.w3.org/2000/svg">
 <defs>
  <radialGradient id="glow" cx="50%" cy="45%" r="50%"><stop offset="0" stop-color="{AZL}" stop-opacity=".35"/><stop offset="1" stop-color="{AZL}" stop-opacity="0"/></radialGradient>
  <linearGradient id="traje" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{TRAJE_L}"/><stop offset=".6" stop-color="{TRAJE}"/></linearGradient>
  <linearGradient id="pierna" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1C2338"/><stop offset=".5" stop-color="#2A3552"/><stop offset="1" stop-color="#151B2C"/></linearGradient>
 </defs>
 <circle cx="205" cy="200" r="175" fill="{fondo}"/>
 <circle cx="205" cy="190" r="170" fill="url(#glow)"/>
 <ellipse cx="205" cy="392" rx="120" ry="12" fill="#0B1A3A" opacity=".18"/>
 <!-- pierna de atrás -->
 <path d="M196 262 C186 300 168 322 140 340" stroke="url(#pierna)" stroke-width="30" stroke-linecap="round" fill="none"/>
 <path d="M140 340 C128 348 112 352 98 350" stroke="#1C2338" stroke-width="22" stroke-linecap="round" fill="none"/>
 <path d="M86 340 q-6 16 8 20 l34 -2 q8 -8 0 -16 z" fill="#fff" stroke="#C9D3E6" stroke-width="2"/>
 <path d="M90 356 h36" stroke="{AZ}" stroke-width="4" stroke-linecap="round"/>
 <!-- pierna de adelante -->
 <path d="M216 262 C236 300 238 330 232 372" stroke="url(#pierna)" stroke-width="32" stroke-linecap="round" fill="none"/>
 <path d="M214 368 q-4 18 10 20 l46 0 q10 -4 4 -14 l-20 -8 z" fill="#fff" stroke="#C9D3E6" stroke-width="2"/>
 <path d="M222 384 h44" stroke="{AZ}" stroke-width="4" stroke-linecap="round"/>
 <!-- short del pantalón con electrodos -->
 <path d="M178 238 L234 236 L246 286 L218 292 L208 268 L196 290 L168 282 Z" fill="url(#traje)"/>
 <path d="M178 262 l22 2 M214 264 l24 -2" stroke="{AZL}" stroke-width="5" stroke-linecap="round"/>
 <!-- brazo de atrás (abierto) -->
 <path d="M182 150 C160 160 140 170 118 166" stroke="{PIEL_S}" stroke-width="20" stroke-linecap="round" fill="none"/>
 <path d="M118 166 C104 164 94 156 88 146" stroke="{PIEL_S}" stroke-width="16" stroke-linecap="round" fill="none"/>
 <circle cx="86" cy="142" r="10" fill="{PIEL_S}"/>
 <!-- torso / chaleco -->
 <path d="M172 140 C194 128 224 128 242 142 C240 170 230 196 230 214 C230 226 234 234 234 242 L178 244 C180 232 184 222 184 212 C184 192 172 168 172 140 Z" fill="url(#traje)"/>
 <path d="M176 138 C196 128 222 128 238 140" stroke="{TRAJE_L}" stroke-width="4" fill="none"/>
 <path d="M182 172 C200 178 218 178 234 170" stroke="{AZL}" stroke-width="7" stroke-linecap="round" fill="none"/>
 <path d="M180 206 C200 212 218 212 236 204" stroke="{AZL}" stroke-width="7" stroke-linecap="round" fill="none"/>
 <path d="M206 140 V238" stroke="#0A0E18" stroke-width="3" opacity=".6"/>
 <circle cx="194" cy="190" r="5" fill="#9CC2FF"/><circle cx="220" cy="190" r="5" fill="#9CC2FF"/>
 <!-- cuello y cabeza -->
 <path d="M204 128 V114" stroke="{PIEL_S}" stroke-width="16" stroke-linecap="round"/>
 <ellipse cx="208" cy="96" rx="22" ry="25" fill="{PIEL}"/>
 <path d="M226 100 q4 6 -2 10" stroke="{PIEL_S}" stroke-width="3" fill="none" stroke-linecap="round"/>
 <path d="M219 92 q3 -2 6 0" stroke="#2A1A10" stroke-width="3" stroke-linecap="round" fill="none"/>
 <path d="M217 112 q5 3 9 -1" stroke="#B0563F" stroke-width="3" stroke-linecap="round" fill="none"/>
 <path d="M186 98 C182 70 208 60 228 72 C236 78 234 86 228 84 C214 80 200 84 196 100 Z" fill="{PELO}"/>
 <path d="M192 80 C200 70 214 68 224 74" stroke="{PELO_L}" stroke-width="4" fill="none" stroke-linecap="round"/>
 <path d="M188 84 C168 82 152 92 140 110 C152 104 164 104 172 108 C160 112 152 122 150 134 C164 120 180 112 192 104 Z" fill="{PELO}"/>
 <path d="M186 86 l8 6" stroke="{AZ}" stroke-width="6" stroke-linecap="round"/>
 <!-- brazo de adelante (arriba) -->
 <path d="M234 146 C252 128 262 108 266 84" stroke="{PIEL}" stroke-width="20" stroke-linecap="round" fill="none"/>
 <path d="M266 84 C270 66 276 52 286 40" stroke="{PIEL}" stroke-width="16" stroke-linecap="round" fill="none"/>
 <path d="M246 130 C256 114 262 100 264 86" stroke="#F4CBAA" stroke-width="5" stroke-linecap="round" fill="none"/>
 <circle cx="289" cy="35" r="10" fill="{PIEL}"/>
 <path d="M252 116 l18 6" stroke="{AZL}" stroke-width="6" stroke-linecap="round"/>
 <!-- notas y rayos -->
 <g fill="{AZ}"><path d="M318 70 V30 l34 -8 V62" stroke="{AZ}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="310" cy="72" rx="11" ry="8"/><ellipse cx="344" cy="64" rx="11" ry="8"/></g>
 <g fill="{AZL}" opacity=".7"><path d="M64 70 V44 l12 4" stroke="{AZL}" stroke-width="5" fill="none" stroke-linecap="round"/><ellipse cx="58" cy="72" rx="8" ry="6"/></g>
 <path d="M336 170 l-16 22 h10 l-5 18 l20 -26 h-10 z" fill="{AZ}"/>
 <path d="M70 230 l-12 16 h8 l-4 13 l15 -19 h-8 z" fill="{AZL}" opacity=".8"/>
 <g stroke="{AZL}" stroke-width="4" stroke-linecap="round" opacity=".55" fill="none"><path d="M300 110 q14 6 18 20"/><path d="M110 120 q-14 6 -16 22"/><path d="M270 300 q16 4 22 16"/></g>
</svg>'''
