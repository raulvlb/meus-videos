"""Linha de produção do canal. Uso (sempre a partir da pasta do projeto):
  python3 KIT/video.py setup
  python3 KIT/video.py juntar narracao.wav parte1.wav parte2.wav  -> narração única (0,25 s entre partes)
  python3 KIT/video.py alinhar narracao.wav roteiro.txt        -> words.json, clips.json
  python3 KIT/video.py stills projeto.py 1.0 5.2 9.8 [--vertical] -> stills/contato.jpg
  python3 KIT/video.py variedade projeto.py                      -> % de tela de cada cena-modelo + alertas de repetição
  python3 KIT/video.py folha projeto.py [--vertical]             -> stills/folha.jpg (um quadro de cada tomada)
  python3 KIT/video.py render projeto.py [--de S] [--ate S] [--vertical] [--saida frames]
  python3 KIT/video.py audio projeto.py                          -> audio_final.wav (narração + música + efeitos)
  python3 KIT/video.py montar projeto.py [--saida video.mp4]
  python3 KIT/video.py short projeto.py N                        -> short_N.mp4 (N = índice em SHORTS, de 1 a 3)
  python3 KIT/video.py thumb projeto.py --t 12.3 --pose pose_chocado --texto "LINHA 1|LINHA 2" [--vertical] [--saida thumb.jpg] [--short N]
"""
import os, sys, json, runpy, subprocess, argparse, math
KIT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KIT)
ROOT = os.path.dirname(KIT)
MUSICA = os.path.join(ROOT, 'assets', 'musica', 'musica-fundo.mp3')

VID = None
PROJ = None


def sh(cmd):
    print('+', cmd if isinstance(cmd, str) else ' '.join(cmd))
    subprocess.run(cmd, shell=isinstance(cmd, str), check=True)


def load(path):
    global VID, PROJ
    import engine
    PROJ = runpy.run_path(path)
    VID = engine.Video(PROJ['SHOTS'], PROJ.get('WORDS', 'words.json'), PROJ.get('NARRACAO', 'narracao.wav'),
                       PROJ.get('HL_YEL', ()), PROJ.get('HL_RED', ()), PROJ.get('DUR'),
                       impactos=PROJ.get('IMPACTOS', ()))
    return VID


def dur_audio(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())


# ----------------------------------------------------------------------- setup
def cmd_setup(a):
    sh('pip install -q --break-system-packages skia-python soundfile scipy numpy pillow 2>&1 | grep -v WARNING || true')
    import skia  # noqa
    print('ok: skia', skia.__version__)


def cmd_juntar(a):
    n = len(a.partes)
    ins = []
    for p in a.partes:
        ins += ['-i', p]
    fc = ''.join(f'[{i}:a]aresample=24000,aformat=channel_layouts=mono,apad=pad_dur=0.25[a{i}];' for i in range(n))
    fc += ''.join(f'[a{i}]' for i in range(n)) + f'concat=n={n}:v=0:a=1[a]'
    sh(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-filter_complex', fc, '-map', '[a]', a.saida])
    print(a.saida, f'{dur_audio(a.saida):.2f} s')


def cmd_alinhar(a):
    sh(['python3', os.path.join(KIT, 'align.py'), a.audio, a.roteiro])
    w = json.load(open('words.json'))
    print(' | '.join(f"{x['w']}:{x['s']:.2f}" for x in w))


# ----------------------------------------------------------------------- frames
def _overlay_short(info):
    import engine as E
    a, b, titulo = info

    def ov(cv, T, vertical):
        if titulo:
            sz = E.fit_size(titulo, 940, 78)
            w = E.text_width(titulo, sz)
            q = E.ease_back((T - a) / 0.3)
            cv.save(); cv.translate(540, 250); cv.scale(q, q)
            E.rect(cv, -w / 2 - 34, -70, w / 2 + 34, 40, E.RED, 7, 22)
            E.text(cv, titulo, 0, 12, E.TF_ANTON, sz, E.WHITE, stroke=8)
            cv.restore()
        if T > b - 1.8:
            q = E.ease_back((T - (b - 1.8)) / 0.3)
            cv.save(); cv.translate(540, 1720); cv.scale(q, q)
            E.rect(cv, -440, -70, 440, 50, E.YEL, 7, 26)
            E.text(cv, 'VÍDEO COMPLETO NO CANAL', 0, 14, E.TF_ANTON, 62, E.INK)
            cv.restore()
    return ov


def _render_one(args):
    i, outdir, vertical, short = args
    T = i / 30.0
    ov = _overlay_short(short) if short else None
    VID.frame(T, vertical=vertical, overlay=ov).save(os.path.join(outdir, f'{i:05d}.jpg'), quality=92)
    return i


def render_range(t0, t1, outdir, vertical=False, short=None, workers=None):
    from multiprocessing import Pool
    os.makedirs(outdir, exist_ok=True)
    i0, i1 = int(round(t0 * 30)), int(round(t1 * 30))
    todo = [i for i in range(i0, i1) if not os.path.exists(os.path.join(outdir, f'{i:05d}.jpg'))]
    print(f'quadros {i0}..{i1} ({len(todo)} a fazer) -> {outdir}')
    n = workers or max(1, os.cpu_count() * 2)
    with Pool(n) as p:
        for k, _ in enumerate(p.imap_unordered(_render_one, [(i, outdir, vertical, short) for i in todo], chunksize=4)):
            if k % 300 == 0:
                print(f'  {k}/{len(todo)}', flush=True)
    return i0, i1


LIMITE_CENA = 0.10     # nenhuma cena-modelo acima de 10% do tempo
LIMITE_SEGUIDAS = 2    # no máximo 2 tomadas seguidas da mesma cena-modelo


def _nome_cena(cena):
    return getattr(cena, '__qualname__', 'cena').split('.')[0]


def variedade(mostrar=True):
    """tempo de tela por cena-modelo; devolve a lista de alertas"""
    from collections import Counter
    tot = sum(s.b - s.a for s in VID.shots) or 1
    tempo, n = Counter(), Counter()
    for s in VID.shots:
        k = _nome_cena(s.cena); tempo[k] += s.b - s.a; n[k] += 1
    alertas = [f'{k} ocupa {100 * v / tot:.0f}% do vídeo (máx. {100 * LIMITE_CENA:.0f}%)' for k, v in tempo.items() if v / tot > LIMITE_CENA]
    prev, seg = None, 0
    for s in VID.shots:
        k = _nome_cena(s.cena); seg = seg + 1 if k == prev else 1; prev = k
        if seg == LIMITE_SEGUIDAS + 1:
            alertas.append(f'{k}: {seg} tomadas seguidas em {s.a:.1f}s')
    if mostrar:
        print(f'{len(VID.shots)} tomadas, {len(tempo)} cenas-modelo diferentes')
        for k, v in tempo.most_common():
            print(f'  {k:16s}{n[k]:4d} tomadas {100 * v / tot:5.1f}%')
        for al in alertas:
            print('  ATENÇÃO:', al)
        if not alertas:
            print('  variedade ok')
    return alertas


def cmd_variedade(a):
    load(a.projeto)
    variedade()


def cmd_folha(a):
    from PIL import Image, ImageDraw
    load(a.projeto)
    os.makedirs('stills', exist_ok=True)
    tw, th = (180, 320) if a.vertical else (320, 180)
    cols = 16 if a.vertical else 12
    rows = math.ceil(len(VID.shots) / cols)
    sheet = Image.new('RGB', (tw * cols, th * rows), 'white')
    for k, s in enumerate(VID.shots):
        t = s.a + min(1.3, (s.b - s.a) * 0.6)
        im = VID.frame(t, vertical=a.vertical, captions=False).resize((tw, th))
        d = ImageDraw.Draw(im); d.rectangle([0, 0, 64, 18], fill='black')
        d.text((3, 3), f'{int(s.a // 60)}:{int(s.a % 60):02d}', fill='white')
        sheet.paste(im, ((k % cols) * tw, (k // cols) * th))
    sheet.save('stills/folha.jpg', quality=85)
    print('stills/folha.jpg')
    variedade()


def cmd_render(a):
    load(a.projeto)
    if a.de == 0:
        variedade()
    t1 = a.ate if a.ate is not None else VID.dur
    render_range(a.de, t1, a.saida or ('frames_v' if a.vertical else 'frames'), a.vertical)


def cmd_stills(a):
    from PIL import Image
    load(a.projeto)
    os.makedirs('stills', exist_ok=True)
    ims = []
    for t in a.tempos:
        im = VID.frame(t, vertical=a.vertical)
        p = f'stills/s_{t:07.2f}.jpg'
        im.save(p, quality=88)
        ims.append(im)
    tw, th = (480, 853) if a.vertical else (640, 360)
    cols = 6 if a.vertical else 4
    rows = math.ceil(len(ims) / cols)
    sheet = Image.new('RGB', (tw * cols, th * rows), 'white')
    for k, im in enumerate(ims):
        sheet.paste(im.resize((tw, th)), ((k % cols) * tw, (k // cols) * th))
    sheet.save('stills/contato.jpg', quality=88)
    print('stills/contato.jpg')


# ----------------------------------------------------------------------- áudio
def make_sfx(dur, out='sfx.wav'):
    sys.path.insert(0, KIT)
    import sfxlib as S
    S.init(dur + 0.5)
    for k, s in enumerate(VID.shots):
        if k == 0:
            continue
        if s.impacto:
            S.boom(s.a, 90, 35, 1.0, 0.5)
        elif k % 4 == 0:
            S.swish(max(0, s.a - 0.2), 0.32, 0.16)
        elif k % 4 == 2:
            S.pop(s.a + 0.05, 0.14)
    for t in PROJ.get('IMPACTOS', ()):
        S.boom(t, 100, 38, 0.9, 0.55)
    for t, kind in PROJ.get('SFX', []):
        if kind == 'boom':
            S.boom(t, 110, 40, 0.8, 0.55)
        elif kind == 'whoosh':
            S.swish(t, 0.32, 0.2)
        elif kind in ('click', 'pop'):
            S.pop(t, 0.18)
        elif kind == 'tick':
            S.tick(t, 0.3)
    S.save(out)


def cmd_audio(a):
    load(a.projeto)
    dur = VID.dur
    make_sfx(dur, 'sfx.wav')
    musica = PROJ.get('MUSICA', MUSICA)
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-i', PROJ.get('NARRACAO', 'narracao.wav'), '-stream_loop', '-1', '-i', musica, '-i', 'sfx.wav',
        '-filter_complex', f'[0:a]volume=1.6,apad[v];[1:a]atrim=0:{dur},volume=0.22,afade=t=out:st={max(0, dur - 1)}:d=1[m];[2:a]volume=0.7[s];'
        f'[v][m][s]amix=inputs=3:normalize=0:duration=longest,atrim=0:{dur},alimiter=limit=0.95[a]',
        '-map', '[a]', '-ar', '48000', 'audio_final.wav'])


def cmd_montar(a):
    load(a.projeto)
    if not os.path.exists('audio_final.wav'):
        cmd_audio(a)
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', 'frames/%05d.jpg', '-i', 'audio_final.wav',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
        '-t', f'{VID.dur:.3f}', '-movflags', '+faststart', a.saida or 'video.mp4'])


def cmd_short(a):
    load(a.projeto)
    n = a.n
    s0, s1, titulo = PROJ['SHORTS'][n - 1]
    out = f'frames_short{n}'
    render_range(s0, s1, out, vertical=True, short=(s0, s1, titulo))
    if not os.path.exists('audio_final.wav'):
        cmd_audio(a)
    i0 = int(round(s0 * 30))
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-start_number', str(i0), '-i', f'{out}/%05d.jpg',
        '-ss', f'{s0:.3f}', '-t', f'{s1 - s0:.3f}', '-i', 'audio_final.wav',
        '-af', f'afade=t=in:d=0.15,afade=t=out:st={max(0, s1 - s0 - 0.4):.3f}:d=0.4',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
        '-t', f'{s1 - s0:.3f}', '-movflags', '+faststart', f'short_{n}.mp4'])


# ----------------------------------------------------------------------- thumbnails
def cmd_thumb(a):
    import engine as E
    import skia
    import numpy as np
    from PIL import Image, ImageFilter, ImageEnhance
    load(a.projeto)
    vertical = a.vertical
    ow, oh = (E.VW, E.VH) if vertical else (E.W, E.H)
    bg = VID.frame(a.t, vertical=vertical, captions=False, sem_pers=True)
    bg = ImageEnhance.Contrast(bg.filter(ImageFilter.GaussianBlur(3))).enhance(1.15)
    surf = skia.Surface(ow, oh)
    cv = surf.getCanvas()
    cv.drawImage(E.np_img(np.asarray(bg.convert('RGBA'))), 0, 0)
    lines = [l for l in a.texto.split('|') if l]
    if not vertical:
        cv.drawRect(skia.Rect.MakeWH(ow, oh), E.P(shader=E.lin(0, 0, ow * 0.7, 0, [(0, 0, 0, 200), (0, 0, 0, 120), (0, 0, 0, 0)], [0, 0.55, 1])))
    else:
        cv.drawRect(skia.Rect.MakeWH(ow, oh), E.P(shader=E.lin(0, 0, 0, oh * 0.55, [(0, 0, 0, 210), (0, 0, 0, 90), (0, 0, 0, 0)], [0, 0.6, 1])))
    im = E.charimg(a.pose)
    if vertical:
        hh = 1400; ww = im.width() * hh / im.height(); x, y = ow / 2 - ww / 2 + 60, oh - hh + 80
    else:
        hh = 1000; ww = im.width() * hh / im.height(); x, y = ow - ww - 60, oh - hh + 120
    wp = skia.Paint(AntiAlias=True)
    wp.setColorFilter(skia.ColorFilters.Blend(skia.ColorWHITE, skia.BlendMode.kSrcIn))
    for k in range(16):
        ang = k * math.pi / 8
        cv.drawImageRect(im, skia.Rect.MakeXYWH(x + 14 * math.cos(ang), y + 14 * math.sin(ang), ww, hh), E.SAMP, wp)
    cv.drawImageRect(im, skia.Rect.MakeXYWH(x, y, ww, hh), E.SAMP)
    hi = set(w.upper() for w in (a.destaque or '').split(',') if w)
    if vertical:
        size = 170; y0 = 300; cx = ow / 2; maxw = 980
    else:
        size = 190; y0 = 260; cx = 620; maxw = 1150
    for li, line in enumerate(lines):
        s = E.fit_size(line, maxw, size)
        f = E.font(E.TF_ANTON, s)
        words = line.split(' ')
        sp = s * 0.25
        widths = [f.measureText(w) for w in words]
        xx = cx - (sum(widths) + sp * (len(words) - 1)) / 2
        yy = y0 + li * size * 1.08
        for w, wd in zip(words, widths):
            c = E.YEL if (w.upper().strip('!?.,') in hi or (li == len(lines) - 1 and not hi)) else E.WHITE
            cv.drawString(w, xx + 10, yy + 12, f, E.P((0, 0, 0), 160, blur=6))
            cv.drawString(w, xx, yy, f, E.P(E.INK, stroke=s * 0.16))
            cv.drawString(w, xx, yy, f, E.P(c))
            xx += wd + sp
    if a.seta and not vertical:
        E.arrow(cv, 1040, 700, 1240, 560, 1, 0, E.RED, 26)
    out = Image.fromarray(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3])
    if not vertical:
        out = out.resize((1280, 720), Image.LANCZOS)
    out = out.filter(ImageFilter.UnsharpMask(1.5, 60, 2))
    nome = a.saida or ('thumb_vertical.jpg' if vertical else 'thumb.jpg')
    out.save(nome, quality=93)
    print(nome)


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='cmd', required=True)
    sp.add_parser('setup')
    p = sp.add_parser('juntar'); p.add_argument('saida'); p.add_argument('partes', nargs='+')
    p = sp.add_parser('alinhar'); p.add_argument('audio'); p.add_argument('roteiro')
    p = sp.add_parser('stills'); p.add_argument('projeto'); p.add_argument('tempos', type=float, nargs='+'); p.add_argument('--vertical', action='store_true')
    p = sp.add_parser('render'); p.add_argument('projeto'); p.add_argument('--de', type=float, default=0.0); p.add_argument('--ate', type=float)
    p.add_argument('--vertical', action='store_true'); p.add_argument('--saida')
    p = sp.add_parser('audio'); p.add_argument('projeto')
    p = sp.add_parser('variedade'); p.add_argument('projeto')
    p = sp.add_parser('folha'); p.add_argument('projeto'); p.add_argument('--vertical', action='store_true')
    p = sp.add_parser('montar'); p.add_argument('projeto'); p.add_argument('--saida')
    p = sp.add_parser('short'); p.add_argument('projeto'); p.add_argument('n', type=int)
    p = sp.add_parser('thumb'); p.add_argument('projeto'); p.add_argument('--t', type=float, required=True); p.add_argument('--pose', default='pose_chocado')
    p.add_argument('--texto', required=True); p.add_argument('--destaque'); p.add_argument('--vertical', action='store_true')
    p.add_argument('--saida'); p.add_argument('--seta', action='store_true')
    a = ap.parse_args()
    {'setup': cmd_setup, 'juntar': cmd_juntar, 'alinhar': cmd_alinhar, 'stills': cmd_stills, 'render': cmd_render, 'audio': cmd_audio,
     'montar': cmd_montar, 'short': cmd_short, 'thumb': cmd_thumb, 'variedade': cmd_variedade, 'folha': cmd_folha}[a.cmd](a)


if __name__ == '__main__':
    main()
