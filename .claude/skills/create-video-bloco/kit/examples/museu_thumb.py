import skia, math
from clips import *
MONO = skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf')

def stroke_text(c, s, x, y, size, col, sw=18, rot=0):
    f = skia.Font(FONT, size); w = f.measureText(s)
    c.save(); c.translate(x, y); c.rotate(rot)
    st = skia.Paint(AntiAlias=True, Color=C('#000000'), Style=skia.Paint.kStroke_Style, StrokeWidth=sw,
                    StrokeJoin=skia.Paint.kRound_Join)
    c.drawString(s, -w / 2 + 6, 10, f, P('#000000', alpha=0.6))
    c.drawString(s, -w / 2, 0, f, st); c.drawString(s, -w / 2, 0, f, P(col))
    c.restore()

def timer(c, cx, cy, size):
    f = skia.Font(MONO, size); w = f.measureText('00:05')
    box(c, cx - w / 2 - 30, cy - size * 0.85, w + 60, size * 1.15, '#140404', r=20, sw=7, shd=False)
    glow(c, cx, cy - size * 0.3, w * 0.9, RED, 0.45)
    c.drawString('00:05', cx - w / 2, cy, f, P('#FF3030'))

def bg(c, z, cx, cy):
    c.save(); cam(c, z, cx, cy)
    lit(c, lambda cc: corridor(cc, 0.3, dark_z=0.5, lit=[1, 1, 1, 0, 0, 0]), '#000000', 0.45,
        [light(540, 1500, 1200, RED, 0.2)])
    c.restore()

def chars(c, bro, sis, glare, t=0.3):
    def f(cc):
        sx, sy, ss = sis
        draw_char(cc, 'sis2', sx, sy, ss, Pose(eyes='wide', mouth='scream', brows='worried', tears=True,
                                               la=-150, ra=-30, t=t))
        bx, by, bs = bro
        draw_char(cc, 'bro', bx, by, bs, Pose(eyes='wide', mouth='scream', brows='worried', light=True, ra=-35,
                                              la=25, t=t))
        gx, gy, gr = glare
        emit(cc, lambda c2: (glow(c2, gx, gy, gr, '#FFF6D0', 0.9), c2.drawCircle(gx, gy, gr * 0.1, P('#FFFFFF'))))
    lit(c, f, '#000000', 0.22, [light(glare[0], glare[1], 900, '#FFF6D0', 0.25)])

def hand(c, x, y, ang, reach, s, bx, by, br):
    glow(c, bx, by, br, RED, 0.75)
    for i in range(10):
        c.drawCircle(x + i * 18, y - i * 30, 150 * s, P('#000000', blur=50))
    shadow_hand(c, x, y, ang, reach, 0.4, s, 0.3)

def vertical():
    s = skia.Surface(1080, 1920); c = s.getCanvas(); c.clear(C('#000000'))
    bg(c, 1.0, 540, 900)
    hand(c, 1180, 300, 128, 300, 1.35, 1000, 520, 620)
    chars(c, (430, 1800, 2.0), (760, 1430, 1.75), (150, 1560, 330))
    c.resetMatrix(); vignette(c, 0.8)
    timer(c, 330, 260, 130)
    stroke_text(c, 'NÃO OLHE', 540, 1560, 160, '#FFFFFF', 26, -3)
    stroke_text(c, 'PRA TRÁS', 540, 1745, 180, '#FFE14A', 28, -3)
    s.makeImageSnapshot().save('thumb_vertical.png', skia.kPNG)

def horizontal():
    s = skia.Surface(1280, 720); c = s.getCanvas(); c.clear(C('#000000'))
    c.save(); c.translate(0, 0); c.scale(0.667, 0.667); c.translate(-50, -620)
    bg(c, 1.0, 540, 960)
    c.restore()
    hand(c, 900, -40, 128, 230, 1.0, 700, 120, 420)
    chars(c, (300, 900, 1.25), (520, 640, 1.1), (90, 640, 200))
    c.drawPaint(P('#ffffff', shader=skia.GradientShader.MakeRadial(skia.Point(640, 360), 800,
                [C('#000000', 0), C('#000000', 0), C('#000000', 0.8)], [0, 0.5, 1.0])))
    timer(c, 1060, 140, 90)
    stroke_text(c, 'NÃO OLHE', 960, 450, 112, '#FFFFFF', 20, -3)
    stroke_text(c, 'PRA TRÁS', 960, 590, 124, '#FFE14A', 22, -3)
    s.makeImageSnapshot().save('thumb_horizontal.png', skia.kPNG)

vertical(); horizontal()
