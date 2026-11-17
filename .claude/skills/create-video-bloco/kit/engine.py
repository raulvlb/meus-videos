"""2D blocky-avatar drawing engine on skia."""
import math, random
import skia

W, H, FPS = 1080, 1920, 30
NEON = '#39FF14'


# ---------- utils ----------
def hexrgb(h):
    h = h.lstrip('#')
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def C(h, a=1.0):
    r, g, b = hexrgb(h)
    return skia.Color(r, g, b, int(max(0, min(1, a)) * 255))


def mix(h1, h2, t):
    a, b = hexrgb(h1), hexrgb(h2)
    return '#%02x%02x%02x' % tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def shade(h, f=0.72):
    return mix('#000000', h, f)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def seg(t, a, b):
    return clamp((t - a) / (b - a)) if b > a else float(t >= a)


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def eout(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def lerp(a, b, t):
    return a + (b - a) * t


def P(col, style='fill', sw=0, blur=0, shader=None, blend=None, alpha=None):
    p = skia.Paint(AntiAlias=True)
    p.setColor(C(col) if isinstance(col, str) else col)
    if style == 'stroke':
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(sw)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if shader is not None:
        p.setShader(shader)
    if blend is not None:
        p.setBlendMode(blend)
    if alpha is not None:
        p.setAlphaf(alpha)
    return p


OUT = '#141018'
SW = 6


def rr(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def box(c, x, y, w, h, fill, r=6, sw=SW, shd=True, frac=0.22, pattern=None):
    R = rr(x, y, w, h, r)
    c.drawRRect(R, P(fill))
    if pattern or shd:
        c.save()
        c.clipRRect(R, True)
        if pattern:
            pattern(c, x, y, w, h)
        if shd:
            c.drawRect(skia.Rect.MakeXYWH(x + w * (1 - frac), y, w * frac + 1, h), P('#000000', alpha=0.22))
        c.restore()
    if sw:
        c.drawRRect(R, P(OUT, 'stroke', sw))


def poly(c, pts, fill=None, stroke=OUT, sw=SW, alpha=None):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    if fill:
        c.drawPath(p, P(fill, alpha=alpha))
    if stroke and sw:
        c.drawPath(p, P(stroke, 'stroke', sw))
    return p


def line(c, x1, y1, x2, y2, col=OUT, sw=SW, alpha=None):
    c.drawLine(x1, y1, x2, y2, P(col, 'stroke', sw, alpha=alpha))


# ---------- emissive pass ----------
_EMIT = [None]


def emit(c, fn):
    """Draw fn later, unaffected by lighting tint of the current lit() layer."""
    if _EMIT[0] is None:
        fn(c)
    else:
        _EMIT[0].append((c.getTotalMatrix(), fn))


def lit(c, fn, tint='#0A1030', amt=0.45, lights=()):
    """Draw fn into a layer, tint it (night), add colored light shaders, then replay emissive draws."""
    prev = _EMIT[0]
    _EMIT[0] = []
    c.saveLayer()
    fn(c)
    if amt > 0:
        c.drawPaint(P(tint, alpha=amt, blend=skia.BlendMode.kSrcATop))
    for sh, a in lights:
        p = P('#ffffff', shader=sh, blend=skia.BlendMode.kSrcATop, alpha=a)
        c.drawPaint(p)
    c.restore()
    em = _EMIT[0]
    _EMIT[0] = prev
    for m, f in em:
        c.save()
        c.setMatrix(m)
        f(c)
        c.restore()


def radial(cx, cy, r, inner, outer, ia=1.0, oa=0.0):
    return skia.GradientShader.MakeRadial(skia.Point(cx, cy), r, [C(inner, ia), C(outer, oa)])


def lingrad(x0, y0, x1, y1, cols):
    return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [C(h, a) for h, a in cols])


def glow(c, x, y, r, col=NEON, a=0.6):
    c.drawCircle(x, y, r, P('#ffffff', shader=radial(x, y, r, col, col, a, 0)))


# ---------- characters ----------
SPECS = {
    'prot': dict(skin='#F2D2B0', torso='#8EC9F0', arm='#8EC9F0', hand='#F2D2B0', leg='#8EC9F0', legtop=1.0,
                 foot='#FFFFFF', hair='prot', hairc='#6B3F1E', motif='star', h=1.0, wd=1.0, head=1.0),
    'jake': dict(skin='#A86B45', torso='#D63A3A', arm='#A86B45', sleeve='#D63A3A', hand='#A86B45', leg='#A86B45',
                 short='#8A8F98', foot='#2A2A2A', hair='jake', hairc='#141414', motif='controller', headset=True,
                 h=1.0, wd=1.0, head=1.0),
    'mom': dict(skin='#A86B45', torso='#B79BD8', arm='#B79BD8', hand='#A86B45', leg='#A86B45', short='#B79BD8',
                shortlen=0.75, foot='#FFFFFF', hair='mom', hairc='#141414', motif='robe', h=1.12, wd=1.02, head=0.98),
    'sis': dict(skin='#A86B45', torso='#F4A6C6', arm='#F4A6C6', hand='#A86B45', leg='#F4A6C6', foot='#F4A6C6',
                hair='sis', hairc='#141414', motif='dots', h=0.72, wd=0.85, head=1.18, bear=True),
    'dad': dict(skin='#A86B45', torso='#2F5D3A', arm='#2F5D3A', hand='#A86B45', leg='#2B3A5C', foot='#3A2A1E',
                hair='dad', hairc='#141414', motif='plaid', h=1.2, wd=1.18, head=1.0, mustache=True),
}
SPECS['clone'] = dict(SPECS['prot'], clone=True)
SPECS.update({
    'bro': dict(skin='#E8BE98', torso='#2E5A3A', arm='#2E5A3A', hand='#E8BE98', leg='#3B5B8F', foot='#F2F2F2',
                hair='bro', hairc='#3A2416', motif='hoodie', backpack=True, h=1.12, wd=1.0, head=0.95),
    'sis2': dict(skin='#F2D2B0', torso='#F5C842', arm='#F2D2B0', sleeve='#F5C842', hand='#F2D2B0', leg='#F4F4F4',
                 foot='#D62828', hair='pony', hairc='#F2C94C', motif='dress', h=0.72, wd=0.85, head=1.18),
    'guard': dict(skin='#C68B5E', torso='#1F2D4F', arm='#1F2D4F', hand='#C68B5E', leg='#18233D', foot='#111111',
                  hair='cap', hairc='#9A9A9A', motif='uniform', h=1.2, wd=1.22, head=1.0, mustache=True,
                  mustc='#C8C8C8'),
    'v1': dict(skin='#D9A27A', torso='#8A4F7D', arm='#8A4F7D', hand='#D9A27A', leg='#3F3F46', foot='#222222',
               hair='dad', hairc='#3A2A1A', motif='none', h=1.15, wd=1.05, head=1.0),
    'v2': dict(skin='#F0C8A0', torso='#C77D2E', arm='#F0C8A0', sleeve='#C77D2E', hand='#F0C8A0', leg='#2B3A5C',
               foot='#EEEEEE', hair='mom', hairc='#6B4A2A', motif='none', h=1.1, wd=1.0, head=0.98),
    'v3': dict(skin='#8D5A3B', torso='#4F7FA8', arm='#4F7FA8', hand='#8D5A3B', leg='#555A60', foot='#222222',
               hair='prot', hairc='#141414', motif='none', h=1.12, wd=1.05, head=1.0),
    'v4': dict(skin='#F2D2B0', torso='#9AA05A', arm='#F2D2B0', sleeve='#9AA05A', hand='#F2D2B0', leg='#3A3A3A',
               foot='#7A4A2A', hair='jake', hairc='#D9B36A', motif='none', h=1.0, wd=1.0, head=1.0),
})


def red_bow(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(0, 0), (-38, -24), (-38, 24)], '#E02424', sw=4.5)
    poly(c, [(0, 0), (38, -24), (38, 24)], '#E02424', sw=4.5)
    box(c, -10, -11, 20, 22, '#B81C1C', r=6, sw=4, shd=False)
    c.restore()


def plaid(c, x, y, w, h):
    for i in range(-2, 12):
        c.drawRect(skia.Rect.MakeXYWH(x + i * 26, y, 9, h), P('#6B4226', alpha=0.55))
        c.drawRect(skia.Rect.MakeXYWH(x, y + i * 26, w, 9), P('#6B4226', alpha=0.45))
        c.drawRect(skia.Rect.MakeXYWH(x + i * 26 + 13, y, 2, h), P('#1B2E20', alpha=0.6))


def dots(c, x, y, w, h):
    for i in range(8):
        for j in range(8):
            c.drawCircle(x + 10 + i * 24 + (j % 2) * 12, y + 10 + j * 22, 4.5, P('#FFFFFF'))


def star(c, x, y, r, col='#FFD43B'):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((x + rad * math.cos(a), y + rad * math.sin(a)))
    poly(c, pts, col, sw=3.5)


class Pose:
    def __init__(self, **kw):
        self.view = 'front'   # front | side | back
        self.dir = 1          # side facing: 1 right, -1 left
        self.la = 0.0         # left arm angle (deg) (screen-left arm)
        self.ra = 0.0
        self.ll = 0.0
        self.rl = 0.0
        self.tilt = 0.0       # head tilt deg
        self.bob = 0.0        # vertical body offset
        self.eyes = 'normal'  # normal wide closed glow narrow none
        self.brows = None     # up worried angry
        self.mouth = 'line'   # line smile creepy o scream frown talk
        self.talk = 0.0       # 0..1 mouth open amount when mouth == talk
        self.alien = 0.0      # dad alien arm reveal 0..1
        self.t = 0.0          # time for wiggles
        self.blink = False
        self.__dict__.update(kw)


def walk_pose(t, speed=2.2, amp=28, **kw):
    s = math.sin(t * speed * math.pi)
    return Pose(view='side', ll=s * amp, rl=-s * amp, la=-s * amp * 0.9, ra=s * amp * 0.9,
                bob=-abs(math.cos(t * speed * math.pi)) * 4, t=t, **kw)


def draw_face(c, sp, po, hx, hy, hw, hh, side=False):
    """Face inside head rect (hx,hy top-left)."""
    cx = hx + hw / 2
    ey = hy + hh * 0.46
    my = hy + hh * 0.74
    eyes = po.eyes
    if po.blink and eyes in ('normal', 'wide'):
        eyes = 'closed'
    xs = [cx + 22 * po.dir + 4 * po.dir] if side else [cx - 21, cx + 21]
    if side:
        cx = cx + 24 * po.dir
    for ex in xs:
        if eyes == 'normal':
            c.drawOval(skia.Rect.MakeXYWH(ex - 7, ey - 11, 14, 22), P('#111111'))
        elif eyes == 'wide':
            c.drawOval(skia.Rect.MakeXYWH(ex - 10, ey - 15, 20, 30), P('#FFFFFF'))
            c.drawOval(skia.Rect.MakeXYWH(ex - 10, ey - 15, 20, 30), P('#111111', 'stroke', 4))
            c.drawOval(skia.Rect.MakeXYWH(ex - 5, ey - 7, 10, 14), P('#111111'))
        elif eyes == 'narrow':
            c.drawOval(skia.Rect.MakeXYWH(ex - 8, ey - 4, 16, 8), P('#111111'))
        elif eyes == 'closed':
            line(c, ex - 9, ey + 2, ex + 9, ey + 2, '#111111', 4.5)
        elif eyes == 'glow':
            def g(cc, ex=ex):
                glow(cc, ex, ey, 46, NEON, 0.55)
                cc.drawOval(skia.Rect.MakeXYWH(ex - 9, ey - 13, 18, 26), P(NEON))
                cc.drawOval(skia.Rect.MakeXYWH(ex - 4, ey - 7, 8, 14), P('#EFFFE0'))
            emit(c, g)
    # brows
    if po.brows and eyes != 'glow':
        for i, ex in enumerate(xs):
            sgn = -1 if (ex < cx) else 1
            if side:
                sgn = po.dir
            if po.brows == 'up':
                line(c, ex - 9, ey - 26, ex + 9, ey - 29, '#111111', 4.5)
            elif po.brows == 'worried':
                line(c, ex - 9 * sgn, ey - 24, ex + 9 * sgn, ey - 31, '#111111', 4.5)
            elif po.brows == 'angry':
                line(c, ex - 10 * sgn, ey - 30, ex + 9 * sgn, ey - 22, '#111111', 5)
    if getattr(po, 'tears', False) and not side:
        for ex in xs:
            k = (po.t * 1.5) % 1
            c.drawOval(skia.Rect.MakeXYWH(ex - 4, ey + 12 + k * 26, 8, 12), P('#7FC8FF', alpha=1 - k))
    if sp.get('mustache'):
        mw = 20 if side else 40
        box(c, cx - mw / 2, my - 15, mw, 11, sp.get('mustc', sp['hairc']), r=4, sw=0, shd=False)
    m = po.mouth
    mx = cx
    w = 14 if side else 22
    if m == 'line':
        line(c, mx - w / 2, my, mx + w / 2, my, '#111111', 4.5)
    elif m == 'smile':
        p = skia.Path(); p.moveTo(mx - w / 2, my - 3); p.quadTo(mx, my + 9, mx + w / 2, my - 3)
        c.drawPath(p, P('#111111', 'stroke', 4.5))
    elif m == 'creepy':
        ww = w * 1.8
        p = skia.Path(); p.moveTo(mx - ww / 2, my - 6); p.lineTo(mx - ww / 2 + 6, my); p.lineTo(mx + ww / 2 - 6, my)
        p.lineTo(mx + ww / 2, my - 6)
        c.drawPath(p, P('#111111', 'stroke', 4.5))
    elif m == 'frown':
        p = skia.Path(); p.moveTo(mx - w / 2, my + 4); p.quadTo(mx, my - 6, mx + w / 2, my + 4)
        c.drawPath(p, P('#111111', 'stroke', 4.5))
    elif m in ('o', 'talk', 'scream'):
        if m == 'o':
            ow, oh = 14, 18
        elif m == 'talk':
            ow, oh = 16, 4 + 14 * po.talk
        else:
            ow, oh = 34, 30
        R = skia.Rect.MakeXYWH(mx - ow / 2, my - oh / 2, ow, oh)
        c.drawRoundRect(R, ow / 2.2, oh / 2.2, P('#2A0A0A'))
        if m == 'scream':
            c.drawRect(skia.Rect.MakeXYWH(mx - ow / 2 + 5, my - oh / 2 + 2, ow - 10, 6), P('#FFFFFF'))
        c.drawRoundRect(R, ow / 2.2, oh / 2.2, P('#111111', 'stroke', 3.5))


def draw_hair(c, sp, po, hx, hy, hw, hh, side=False):
    col = sp['hairc']
    kind = sp['hair']
    x0, x1, y0 = hx - 4, hx + hw + 4, hy - 8
    d = po.dir
    if kind == 'mom':
        bw = 50
        box(c, hx + hw / 2 - bw / 2 - (14 * d if side else 0), hy - 44, bw, 46, col, r=12)
    bow = getattr(po, 'bow', True)
    if kind == 'pony':
        if side:
            bx = (x0 if d == 1 else x1) - 18 * d
            c.save(); c.translate(bx, hy + 6); c.rotate(-25 * d + math.sin(po.t * 12) * 8)
            box(c, -16, 0, 32, 96, col, r=14); c.restore()
        else:
            c.save(); c.translate(x1 - 6, hy + 2); c.rotate(-18 + math.sin(po.t * 10) * 5)
            box(c, -14, 0, 30, 100, col, r=14); c.restore()
    if kind == 'loose':
        if side:
            bx = x0 if d == 1 else x1 - 40
            box(c, bx, hy - 4, 40, hh + 34, col, r=12)
        else:
            box(c, x0 - 10, hy - 2, 30, hh + 40, col, r=12)
            box(c, x1 - 20, hy - 2, 30, hh + 40, col, r=12)
    if kind == 'cap':
        pass
    if side:
        # cap covers back half
        back = x0 if d == 1 else x1
        front = x1 if d == 1 else x0
        fr = hy + hh * (0.24 if kind != 'dad' else 0.16)
        pts = [(back, y0), (front, y0), (front, fr), (hx + hw / 2 - 10 * d, fr),
               (hx + hw / 2 - 18 * d, hy + hh * 0.58), (back, hy + hh * 0.62)]
        poly(c, pts, col)
        if kind == 'cap':
            box(c, x0 - 2, y0 - 22, hw + 12, 44, '#151515', r=8, sw=5)
            fb = front + 34 * d
            poly(c, [(front, y0 + 14), (fb, y0 + 24), (fb, y0 + 32), (front, y0 + 30)], '#0A0A0A', sw=4)
            c.drawCircle(lerp(back, front, 0.75), y0 - 2, 8, P('#E0B53A'))
        if kind == 'pony' and bow:
            red_bow(c, (x0 if d == 1 else x1) - 4 * d, hy + 4, 0.85)
        if kind in ('jake', 'bro'):
            for i in range(4):
                bx = lerp(back, front, 0.12 + i * 0.24)
                poly(c, [(bx - 14, y0 + 2), (bx + 4 * d, y0 - 26), (bx + 14, y0 + 2)], col, sw=4)
        if kind == 'sis':
            px = back - 22 * d
            box(c, min(px, px + 0) - 14, hy + 18, 28, 64, col, r=10)
            box(c, px - 15, hy + 14, 30, 12, '#FFD43B', r=4, sw=3.5)
        return
    fr = {'prot': 0.36, 'jake': 0.28, 'mom': 0.26, 'sis': 0.30, 'dad': 0.20, 'bro': 0.30, 'pony': 0.30,
          'loose': 0.30, 'cap': 0.22}[kind]
    side_drop = {'prot': 0.62, 'jake': 0.5, 'mom': 0.7, 'sis': 0.66, 'dad': 0.42, 'bro': 0.52, 'pony': 0.6,
                 'loose': 0.8, 'cap': 0.5}[kind]
    fy = hy + hh * fr
    sy = hy + hh * side_drop
    if kind == 'sis':
        for sx in (hx - 34, hx + hw + 6):
            box(c, sx, hy + 22, 28, 70, col, r=10)
            box(c, sx - 2, hy + 18, 32, 12, '#FFD43B', r=4, sw=3.5)
    pts = [(x0, y0), (x1, y0), (x1, sy), (x1 - 16, sy), (x1 - 16, fy), (x0 + 16, fy), (x0 + 16, sy), (x0, sy)]
    if kind == 'mom':
        pts = [(x0, y0), (x1, y0), (x1, sy), (x1 - 16, sy), (x1 - 16, fy + 6), (hx + hw * 0.35, fy - 4),
               (x0 + 16, fy + 10), (x0 + 16, sy), (x0, sy)]
    poly(c, pts, col)
    if kind == 'prot':
        poly(c, [(hx + hw * 0.2, y0 + 2), (hx + hw * 0.32, y0 - 16), (hx + hw * 0.5, y0 + 2)], col, sw=4)
        line(c, hx + hw * 0.45, fy - 2, hx + hw * 0.45, fy - 18, '#000000', 3, alpha=0.4)
        line(c, hx + hw * 0.7, fy - 2, hx + hw * 0.7, fy - 14, '#000000', 3, alpha=0.4)
    if kind == 'cap':
        box(c, x0 - 4, y0 - 26, hw + 16, 50, '#151515', r=10, sw=5)
        box(c, x0 - 14, y0 + 18, hw + 36, 14, '#0A0A0A', r=6, sw=4, shd=False)
        c.drawCircle(hx + hw / 2, y0 - 2, 11, P('#E0B53A')); c.drawCircle(hx + hw / 2, y0 - 2, 11, P(OUT, 'stroke', 3))
    if kind == 'pony' and bow:
        red_bow(c, x1 - 4, hy - 2, 1.0)
    if kind in ('jake', 'bro'):
        n = 5
        for i in range(n):
            bx = lerp(x0 + 6, x1 - 6, (i + 0.5) / n)
            poly(c, [(bx - 15, y0 + 3), (bx + 3, y0 - 28 - 4 * (i % 2)), (bx + 15, y0 + 3)], col, sw=4)
    if kind == 'sis':
        line(c, hx + hw / 2, y0 + 4, hx + hw / 2, fy - 4, '#3A3A3A', 3)


def draw_bear(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for ex in (-17, 17):
        c.drawCircle(ex, -46, 10, P('#8B5A2B')); c.drawCircle(ex, -46, 10, P(OUT, 'stroke', 4))
    box(c, -22, -26, 44, 40, '#8B5A2B', r=14, sw=4)
    box(c, -24, -60, 48, 40, '#8B5A2B', r=16, sw=4)
    c.drawCircle(-9, -42, 3.5, P('#111111')); c.drawCircle(9, -42, 3.5, P('#111111'))
    c.drawOval(skia.Rect.MakeXYWH(-8, -36, 16, 11), P('#D9B48A'))
    c.restore()


def tentacles(c, x, y, t, n=5, length=120, ang=90):
    for i in range(n):
        a0 = math.radians(ang + (i - (n - 1) / 2) * 16)
        p = skia.Path()
        p.moveTo(x, y)
        pts = []
        for k in range(1, 9):
            u = k / 8
            wob = math.sin(t * 6 + i * 1.7 + u * 5) * 26 * u
            dx = math.cos(a0) * length * u - math.sin(a0) * wob
            dy = math.sin(a0) * length * u + math.cos(a0) * wob
            pts.append((x + dx, y + dy))
        for q in pts:
            p.lineTo(*q)
        c.drawPath(p, P(OUT, 'stroke', 17))
        c.drawPath(p, P(NEON, 'stroke', 10))
        c.drawPath(p, P('#C8FFB0', 'stroke', 3, alpha=0.7))


def draw_char(c, name, x, y, s=1.0, po=None, alpha=1.0):
    """Draw avatar with feet center at (x,y)."""
    sp = SPECS[name]
    po = po or Pose()
    s = s * sp['h']
    c.save()
    c.translate(x, y + po.bob * s)
    c.scale(s, s)
    if alpha < 1:
        c.saveLayerAlpha(None, int(alpha * 255))
    wd = sp['wd'] / sp['h'] * 1.0
    side = po.view == 'side'
    d = po.dir
    TW = (72 if side else 120) * wd
    LH, TH, AW, AH = 118, 120, 56, 120
    hs = sp['head'] / sp['h']
    HW, HH = 104 * hs, 100 * hs
    if sp is SPECS['sis'] or name == 'sis':
        pass
    torso_y = -LH - TH
    skin = sp['skin']

    def leg(px, ang, dim=False, lift=0.0):
        c.save(); c.translate(px, -LH - lift); c.rotate(ang)
        lw = 54 * wd if not side else 54
        col = sp['leg']
        x0 = -lw / 2
        if dim:
            c.saveLayerAlpha(None, 255)
        box(c, x0, 0, lw, LH, col, r=6)
        if sp.get('short'):
            sl = sp.get('shortlen', 0.55)
            box(c, x0, 0, lw, LH * sl, sp['short'], r=6)
        box(c, x0, LH - 20, lw, 20, sp['foot'], r=6, shd=False)
        if dim:
            c.drawPaint(P('#000000', alpha=0.28, blend=skia.BlendMode.kSrcATop)); c.restore()
        c.restore()

    def arm(px, ang, dim=False, right=False):
        c.save(); c.translate(px, torso_y + 12); c.rotate(ang)
        if dim:
            c.saveLayerAlpha(None, 255)
        alien = right and po.alien > 0
        if alien:
            def ga(cc):
                glow(cc, 0, 70, 150, NEON, 0.35)
                box(cc, -AW / 2, -10, AW, AH * 0.95, '#2BC70E', r=14, sw=SW, shd=False)
                for k in range(4):
                    cc.drawCircle(-10 + (k % 2) * 18, 20 + k * 22, 6, P('#1A7A08'))
                tentacles(cc, 0, AH * 0.8, po.t, n=5, length=70 + 70 * po.alien, ang=90)
                # torn sleeve stub
                pts = [(-AW / 2 - 2, -12), (AW / 2 + 2, -12), (AW / 2 + 2, 26), (14, 18), (4, 30), (-8, 18),
                       (-AW / 2 - 2, 28)]
                p = poly(cc, pts, sp['arm'])
                cc.save(); cc.clipPath(p, doAntiAlias=True); plaid(cc, -AW, -20, AW * 2, 60); cc.restore()
                cc.drawPath(p, P(OUT, 'stroke', SW))
            emit(c, ga)
        else:
            box(c, -AW / 2, -10, AW, AH, sp['arm'], r=6, pattern=plaid if sp['motif'] == 'plaid' else (
                dots if sp['motif'] == 'dots' else None))
            if sp.get('sleeve'):
                box(c, -AW / 2, -10, AW, AH * 0.36, sp['sleeve'], r=6)
            if sp['arm'] != sp['hand']:
                box(c, -AW / 2, AH - 32, AW, 22, sp['hand'], r=6, shd=False)
            if right and getattr(po, 'light', False):
                bm = getattr(po, 'beam', 0.0)
                if bm > 0:
                    def beam(cc, bm=bm):
                        L = getattr(po, 'beamlen', 1100)
                        pth = skia.Path(); pth.moveTo(-12, AH + 20); pth.lineTo(-L * 0.28, AH + L)
                        pth.lineTo(L * 0.28, AH + L); pth.lineTo(12, AH + 20); pth.close()
                        cc.drawPath(pth, P('#ffffff', shader=lingrad(0, AH, 0, AH + L, [('#FFF6D0', 0.55 * bm),
                                                                                       ('#FFF6D0', 0.0)])))
                        glow(cc, 0, AH + 22, 60, '#FFF6D0', 0.7 * bm)
                    emit(c, beam)
                box(c, -15, AH - 34, 30, 58, '#F2C230', r=6, sw=4.5, shd=False)
                box(c, -18, AH + 10, 36, 16, '#2A2A2A', r=4, sw=4, shd=False)
        if dim:
            c.drawPaint(P('#000000', alpha=0.28, blend=skia.BlendMode.kSrcATop)); c.restore()
        c.restore()

    def torso():
        pat = {'plaid': plaid, 'dots': dots}.get(sp['motif'])
        box(c, -TW / 2, torso_y, TW, TH, sp['torso'], r=8, pattern=pat)
        m = sp['motif']
        if not side or True:
            fx = 0 if not side else 8 * d
            if m == 'star' and not (side and False):
                if po.view != 'back':
                    star(c, fx, torso_y + 48, 22 if not side else 16)
            elif m == 'controller' and po.view != 'back':
                box(c, fx - 30 * (0.7 if side else 1), torso_y + 40, 60 * (0.7 if side else 1), 32, '#FFFFFF', r=12,
                    sw=3.5, shd=False)
                c.drawCircle(fx - 14 * (0.7 if side else 1), torso_y + 56, 4.5, P('#333333'))
                c.drawCircle(fx + 14 * (0.7 if side else 1), torso_y + 56, 4.5, P('#333333'))
            elif m == 'robe':
                c.drawRect(skia.Rect.MakeXYWH(-TW / 2 + 3, torso_y + 72, TW - 6, 14), P(shade(sp['torso'], 0.7)))
                if not side:
                    line(c, -22, torso_y + 4, 0, torso_y + 70, shade(sp['torso'], 0.6), 5)
                    line(c, 22, torso_y + 4, 0, torso_y + 70, shade(sp['torso'], 0.6), 5)
        if m == 'hoodie':
            if not side and po.view != 'back':
                box(c, -34, torso_y - 8, 68, 22, shade(sp['torso'], 0.75), r=10, sw=4, shd=False)
                line(c, -14, torso_y + 12, -16, torso_y + 50, '#EEEEEE', 4); line(c, 14, torso_y + 12, 16, torso_y + 50, '#EEEEEE', 4)
                box(c, -40, torso_y + 76, 80, 30, shade(sp['torso'], 0.85), r=8, sw=4, shd=False)
            if sp.get('backpack') and not side and po.view != 'back':
                line(c, -TW / 2 + 16, torso_y + 2, -TW / 2 + 22, torso_y + TH - 10, '#111111', 9)
                line(c, TW / 2 - 16, torso_y + 2, TW / 2 - 22, torso_y + TH - 10, '#111111', 9)
        if m == 'uniform':
            if po.view != 'back':
                star(c, (-30 if not side else 10 * d), torso_y + 34, 13, '#E0B53A')
                if not side:
                    box(c, 14, torso_y + 22, 34, 26, shade(sp['torso'], 0.8), r=4, sw=3.5, shd=False)
            c.drawRect(skia.Rect.MakeXYWH(-TW / 2 + 3, torso_y + TH - 22, TW - 6, 16), P('#0A0A0A'))
            box(c, (TW / 2 - 30) if not side else -10 * d - 12, torso_y + TH - 40, 24, 36, '#2A2A2A', r=4, sw=3.5,
                shd=False)
        if m == 'dress':
            yb = torso_y + TH
            poly(c, [(-TW / 2, yb - 26), (TW / 2, yb - 26), (TW / 2 + 22, yb + 46), (-TW / 2 - 22, yb + 46)],
                 sp['torso'])
            line(c, -TW / 2 - 18, yb + 40, TW / 2 + 18, yb + 40, shade(sp['torso'], 0.7), 5)
        if sp.get('headset'):
            if side:
                box(c, -16, torso_y - 4, 32, 18, '#1A1A1A', r=8, sw=3.5, shd=False)
            else:
                p = skia.Path(); p.moveTo(-40, torso_y + 6); p.quadTo(0, torso_y + 34, 40, torso_y + 6)
                c.drawPath(p, P('#1A1A1A', 'stroke', 11))
                for ex in (-44, 44):
                    box(c, ex - 12, torso_y - 2, 24, 26, '#1A1A1A', r=8, sw=3.5, shd=False)

    def head():
        c.save()
        c.translate(0, torso_y - 2)
        c.rotate(po.tilt)
        hx, hy = -HW / 2, -HH
        if sp['hair'] == 'sis' and not side:
            pass
        box(c, hx, hy, HW, HH, skin, r=24 * hs, frac=0.18)
        if sp.get('clone'):
            c.save(); c.clipRRect(rr(hx, hy, HW, HH, 24), True)
            c.drawRRect(rr(hx + 4, hy + 4, HW - 8, HH - 8, 20), P('#7BC86A', 'stroke', 8, blur=4, alpha=0.5))
            c.restore()
        if po.view != 'back':
            draw_face(c, sp, po, hx, hy, HW, HH, side)
        draw_hair(c, sp, po, hx, hy, HW, HH, side)
        if po.view == 'back':
            c.drawRRect(rr(hx - 4, hy - 8, HW + 8, HH * 0.8, 20), P(sp['hairc']))
        c.restore()

    if side:
        # back limbs
        arm(0, -po.la * d * -1 if False else po.la, dim=True)
        leg(0, po.ll, dim=True)
        leg(0, po.rl)
        if sp.get('backpack'):
            box(c, -d * (TW / 2 + 26) - 22, torso_y + 6, 44, 96, '#1A1A1A', r=10, sw=5)
        torso()
        head()
        arm(0, po.ra, right=True)
        if sp.get('bear'):
            pass
    else:
        lx, rxp = -TW / 4 - 1, TW / 4 + 1
        if getattr(po, 'crouch', False):
            c.translate(0, LH * 0.8)
            torso()
            head()
            for kx in (lx, rxp):
                box(c, kx - 27, torso_y + TH - 96, 54, 96, sp['leg'], r=10)
            arm(-TW / 2 - AW / 2 + 16, -38)
            arm(TW / 2 + AW / 2 - 16, 38, right=True)
            if alpha < 1:
                c.restore()
            c.restore()
            return
        if sp.get('backpack') and po.view == 'back':
            pass
        if getattr(po, 'sit', False):
            leg(rxp, 96); leg(lx, -96)
        else:
            leg(lx, po.ll, lift=getattr(po, 'liftl', 0)); leg(rxp, po.rl, lift=getattr(po, 'liftr', 0))
        torso()
        if sp.get('backpack') and po.view == 'back':
            box(c, -44, torso_y + 10, 88, 100, '#1A1A1A', r=12, sw=5)
        arm(-TW / 2 - AW / 2 + 1, po.la)
        arm(TW / 2 + AW / 2 - 1, po.ra, right=True)
        head()
        if getattr(po, 'prop', None) == 'controller':
            box(c, -46, torso_y + TH - 4, 92, 34, '#1E1E24', r=14, sw=4, shd=False)
            c.drawCircle(-24, torso_y + TH + 12, 6, P('#555555')); c.drawCircle(24, torso_y + TH + 12, 6, P('#555555'))
        if sp.get('bear') and po.view == 'front' and po.__dict__.get('holdbear', True):
            draw_bear(c, TW / 2 + 32, torso_y + 150, 0.9)
    if alpha < 1:
        c.restore()
    c.restore()


# ---------- props ----------
def pod(c, x, yb, t, occ=None, w=240, h=440, crack=0.0, bright=1.0):
    """Translucent alien pod with bottom center (x,yb). occ(c) draws occupant in pod-local coords (feet at 0, -20)."""
    def g(cc):
        cc.save(); cc.translate(x, yb)
        pulse = 0.5 + 0.5 * math.sin(t * 3 + x * 0.01)
        glow(cc, 0, -h / 2, w * 1.1, NEON, (0.22 + 0.12 * pulse) * bright)
        R = skia.Rect.MakeXYWH(-w / 2, -h, w, h)
        path = skia.Path(); path.addOval(R)
        cc.drawOval(R, P('#0C3A10', alpha=0.9))
        cc.save(); cc.clipPath(path, doAntiAlias=True)
        if occ:
            occ(cc)
        cc.drawPaint(P('#ffffff', shader=lingrad(0, -h, 0, 0, [(NEON, 0.30 + 0.1 * pulse), ('#1E8F0A', 0.55)])))
        rnd = random.Random(int(x))
        for i in range(10):
            bx = rnd.uniform(-w / 2.6, w / 2.6)
            by = -((rnd.uniform(0, h) + t * 70 * rnd.uniform(0.6, 1.4)) % h)
            cc.drawCircle(bx, by, rnd.uniform(4, 9), P('#C8FFB0', alpha=0.55))
        for i in range(4):
            vp = skia.Path()
            vx = -w / 2 + 20 + i * (w - 40) / 3
            vp.moveTo(vx, -h + 30)
            vp.cubicTo(vx + 30, -h * 0.7, vx - 30, -h * 0.4, vx + 10, -30)
            cc.drawPath(vp, P('#0A3D07', 'stroke', 5, alpha=0.7))
        cc.drawOval(skia.Rect.MakeXYWH(-w * 0.32, -h * 0.9, w * 0.18, h * 0.4), P('#FFFFFF', alpha=0.18))
        cc.restore()
        cc.drawOval(R, P('#0A2A08', 'stroke', 8))
        if crack > 0:
            cp = skia.Path(); cp.moveTo(0, -h)
            for k, (dx, dy) in enumerate([(14, -0.85), (-12, -0.7), (16, -0.55), (-10, -0.4), (12, -0.25)]):
                if k / 5 <= crack:
                    cp.lineTo(dx, dy * h)
            cc.drawPath(cp, P('#E8FFD8', 'stroke', 5))
        box(cc, -w * 0.42, -18, w * 0.84, 30, '#2B2F36', r=8, sw=5)
        cc.drawRect(skia.Rect.MakeXYWH(-w * 0.3, -8, w * 0.6, 6), P(NEON, alpha=0.8 * bright))
        cc.restore()
    emit(c, g)


def splash(c, x, y, t0, t, n=18, spread=260, col=NEON):
    if t < t0 or t > t0 + 1.2:
        return
    u = t - t0
    rnd = random.Random(int(x + y))
    def g(cc):
        for i in range(n):
            a = rnd.uniform(-math.pi, 0)
            v = rnd.uniform(0.5, 1.0) * spread
            px = x + math.cos(a) * v * u * 1.6
            py = y + math.sin(a) * v * u * 1.6 + 900 * u * u
            r = rnd.uniform(6, 14) * (1 - u / 1.2)
            if r > 0:
                cc.drawCircle(px, py, r, P(col, alpha=0.9))
    emit(c, g)


# ---------- captions ----------
FONT_B = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
_tf = skia.Typeface.MakeFromFile(FONT_B)


def caption(c, words, t, y=1390):
    """words: list of (text, color) for current chunk; t = seconds since chunk start (pop-in)."""
    size = 84
    sc = 1.0 + 0.14 * (1 - eout(t / 0.12))
    font = skia.Font(_tf, size)
    # layout: wrap into lines of max ~ 860 px
    lines, cur, cw = [], [], 0
    sp = font.measureText(' ')
    for tx, col in words:
        wv = font.measureText(tx)
        if cur and cw + sp + wv > 860:
            lines.append((cur, cw)); cur, cw = [], 0
        cw = cw + (sp if cur else 0) + wv
        cur.append((tx, col, wv))
    if cur:
        lines.append((cur, cw))
    c.save()
    c.translate(W / 2, y)
    c.scale(sc, sc)
    lh = size * 1.12
    y0 = -(len(lines) - 1) * lh / 2
    for li, (ws, tw) in enumerate(lines):
        xx = -tw / 2
        yy = y0 + li * lh + size * 0.35
        for tx, col, wv in ws:
            stroke = skia.Paint(AntiAlias=True, Color=C('#000000'), Style=skia.Paint.kStroke_Style, StrokeWidth=16,
                                StrokeJoin=skia.Paint.kRound_Join)
            c.drawString(tx, xx + 3, yy + 6, font, P('#000000', alpha=0.55))
            c.drawString(tx, xx, yy, font, stroke)
            c.drawString(tx, xx, yy, font, P(col))
            xx += wv + sp
    c.restore()


def fwalk(t, speed=2.0, arms=8, **kw):
    s = math.sin(t * speed * math.pi)
    return Pose(view='front', la=s * arms, ra=s * arms, liftl=max(0, s) * 14, liftr=max(0, -s) * 14,
                bob=-abs(s) * 5, tilt=s * 2, t=t, **kw)
