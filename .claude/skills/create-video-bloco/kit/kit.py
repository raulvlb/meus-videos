import math, random
import skia
from engine import *

NIGHT = '#0A0F2A'
RED = '#FF2A2A'
WARM = '#FFD98A'
FONT = skia.Typeface.MakeFromFile(FONT_B)


def cam(c, z=1.0, cx=W / 2, cy=H / 2, shake=0.0, t=0.0, rot=0.0):
    sx = math.sin(t * 61) * shake + math.sin(t * 37) * shake * 0.5
    sy = math.cos(t * 53) * shake
    c.translate(W / 2 + sx, H / 2 + sy)
    c.scale(z, z)
    if rot:
        c.rotate(rot)
    c.translate(-cx, -cy)


def vignette(c, a=0.75):
    c.drawPaint(P('#ffffff', shader=skia.GradientShader.MakeRadial(
        skia.Point(W / 2, H / 2), H * 0.62, [C('#000000', 0), C('#000000', 0), C('#000000', a)], [0, 0.55, 1.0])))


def flash(c, t, t0, dur=0.35, col='#FFFFFF', a=0.8):
    if t0 <= t < t0 + dur:
        c.drawPaint(P(col, alpha=a * (1 - (t - t0) / dur)))


def light(x, y, r, col, a):
    return (radial(x, y, r, col, col, 1, 0), a)


def emerg(t):
    """emergency red blink 0..1"""
    return 0.5 + 0.5 * math.sin(t * 7)


def text(c, s, x, y, size, col, center=True):
    f = skia.Font(FONT, size)
    w = f.measureText(s)
    c.drawString(s, x - w / 2 if center else x, y, f, P(col))




def stroke_text(c, s, x, y, size, col, sw=18, rot=0):
    """Texto grosso com contorno preto (thumbnails)."""
    f = skia.Font(FONT, size); w = f.measureText(s)
    c.save(); c.translate(x, y); c.rotate(rot)
    st = skia.Paint(AntiAlias=True, Color=C('#000000'), Style=skia.Paint.kStroke_Style, StrokeWidth=sw,
                    StrokeJoin=skia.Paint.kRound_Join)
    c.drawString(s, -w / 2 + 6, 10, f, P('#000000', alpha=0.6))
    c.drawString(s, -w / 2, 0, f, st); c.drawString(s, -w / 2, 0, f, P(col))
    c.restore()
