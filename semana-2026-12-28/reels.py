# Reels de la semana 28/12-3/1 (lun 28 "Mitos" y sáb 2/1 "Tu clase gratis en 3 pasos"): python3 reels.py <salida_piezas>
# Igual que semana-2026-12-21/reels.py, pero con música adentro del MP4: pistas CC0 de Sonatema que Flor subió al Drive
# (carpeta "Música electrónica - Gimnasio", ver Fuentes-y-licencia.txt). Fundido de entrada y salida.
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); FR = os.path.join(AQUI, '..', 'fotos-reales')
out = sys.argv[1]
REELS = {
 'reel-mitos': ('sonatema-losing-control.mp3', 20,
   [('foto', 'wa_trx_remo_a_3', 'r8-a'), ('foto', 'wa_bisagra_una_pierna_pared_1', 'r8-b'),
    ('foto', 'wa_kettlebell_frente_2', 'r8-c'), ('foto', 'ft_6729_abdominales', 'r8-d'), ('fin', None, 'r8-fin')]),
 'reel-clase-gratis': ('sonatema-show-me-the-way-to-your-heart.mp3', 30,
   [('foto', 'ft_6724_parada', 'r9-a'), ('foto', 'wa_trx_remo_b_2', 'r9-b'),
    ('foto', 'st_6650_caminando', 'r9-c'), ('foto', 'st_4031_mancuernas', 'r9-d'), ('fin', None, 'r9-fin')]),
}
D = 3.2; X = 0.3
def run(c): subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for nombre, (pista, desde, segs) in REELS.items():
    parts = []
    for i, (tipo, src, capa) in enumerate(segs):
        p = f'{out}/_{nombre}_{i}.mp4'; cp = f'{out}/capas/{capa}.png'
        base = 'scale=1188:2112:force_original_aspect_ratio=increase,crop=1188:2112,'
        if tipo == 'foto':
            vf = f"[0:v]{base}crop=1080:1920:x='(iw-ow)/2':y='(ih-oh)*t/{D}',eq=contrast=1.04,format=yuv420p[b];[b][1:v]overlay=0:0"
            run(['ffmpeg','-y','-loop','1','-t',str(D),'-i',f'{FR}/{src}.jpg','-i',cp,'-filter_complex',vf,'-r','30','-t',str(D),'-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-an',p])
        else:
            run(['ffmpeg','-y','-loop','1','-t',str(D),'-i',cp,'-vf','format=yuv420p','-r','30','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-an',p])
        parts.append(p)
    ins = sum([['-i', q] for q in parts], [])
    fc, prev, off = '', '0:v', 0.0
    for j in range(1, len(parts)):
        off += D - X; lab = f'v{j}'
        fc += f'[{prev}][{j}:v]xfade=transition=fade:duration={X}:offset={off:.2f}[{lab}];'; prev = lab
    total = D * len(parts) - X * (len(parts) - 1)
    fc += f'[{len(parts)}:a]atrim=0:{total:.2f},asetpts=PTS-STARTPTS,afade=t=in:d=0.6,afade=t=out:st={total-1.5:.2f}:d=1.5,volume=0.85[a]'
    run(['ffmpeg','-y',*ins,'-ss',str(desde),'-i',f'{AQUI}/musica/{pista}','-filter_complex',fc,'-map',f'[{prev}]','-map','[a]',
         '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-t',f'{total:.2f}','-movflags','+faststart',f'{out}/{nombre}.mp4'])
    for q in parts: os.remove(q)
    print(nombre, round(total, 1), 's')
