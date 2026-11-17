"""Renderiza o vídeo. story.py deve definir CLIPS (lista de funções f(c, t_local)), HL_RED e HL_YEL (sets de
palavras minúsculas para destacar nas legendas) e opcionalmente END_BLACK (segundos absolutos para fade a preto).
uso: python3 render.py still 3.2 10.5 ...   (gera still_XX.XX.png)
     python3 render.py clip N               (gera clipN.mp4)"""
import sys, json, subprocess, os, re
import skia
from story import *

CB = json.load(open('clips.json'))
words = json.load(open('words.json'))

def norm(w):
    return re.sub(r'[^\wà-ü\-]', '', w.lower())

chunks, cur = [], []
for w in words:
    cur.append(w)
    if len(cur) >= 3 or len(' '.join(x['w'] for x in cur)) >= 16 or re.search(r'[.,:;!?…]$', w['w']):
        chunks.append(cur); cur = []
if cur:
    chunks.append(cur)
CH = []
for i, ch in enumerate(chunks):
    s, e = ch[0]['s'], ch[-1]['e'] + 0.35
    if i + 1 < len(chunks):
        e = min(e, chunks[i + 1][0]['s'])
    toks = []
    for x in ch:
        n = norm(x['w']); tx = x['w'].replace('...', '').rstrip('.,:;…')
        if n in HL_RED: toks.append((tx.upper(), '#FF4A4A'))
        elif n in HL_YEL: toks.append((tx.upper(), '#FFE14A'))
        else: toks.append((tx, '#FFFFFF'))
    CH.append((s, e, toks))

def frame(surface, T):
    c = surface.getCanvas()
    c.clear(C('#000000'))
    ci = max(i for i in range(len(CLIPS)) if CB[i] <= T)
    c.save(); CLIPS[ci](c, T - CB[ci]); c.restore()
    c.resetMatrix()
    vignette(c)
    eb = globals().get('END_BLACK')
    if eb is not None and T > eb:
        c.drawPaint(P('#000000', alpha=seg(T, eb, eb + 0.3)))
    for s, e, toks in CH:
        if s <= T < e:
            caption(c, toks, T - s); break

def render_clip(ci):
    out = f'clip{ci}.mp4'; tmp = f'clip{ci}.tmp.mp4'
    surf = skia.Surface(W, H)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                          '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(round(CB[ci] * FPS), round(CB[ci + 1] * FPS)):
        frame(surf, f / FPS)
        p.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out)

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        surf = skia.Surface(W, H)
        for T in map(float, sys.argv[2:]):
            frame(surf, T)
            surf.makeImageSnapshot().save(f'still_{T:05.2f}.png', skia.kPNG)
    else:
        render_clip(int(sys.argv[2]))
