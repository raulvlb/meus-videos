from sets import *

SPECS['sis2l'] = dict(SPECS['sis2'], hair='loose')
CB = [0, 9.8, 18.0, 25.3, 34.55, 40.7, 51.5]


def bwalk(t, speed=2.4, **kw):
    po = fwalk(t, speed, arms=14, **kw)
    po.view = 'back'
    return po


def run_side(t, d=1, **kw):
    po = walk_pose(t, 3.0, 36, dir=d, **kw)
    return po


def runners_to_door(c, t, t0, names, seed=1, dur=3.5):
    rnd = random.Random(seed)
    for i, n in enumerate(names):
        st = t0 + rnd.uniform(-1.5, 0.8)
        k = clamp((t - st) / dur)
        sx = rnd.uniform(-150, 1230)
        x = lerp(sx, 540 + rnd.uniform(-160, 160), k)
        y = lerp(2150 + rnd.uniform(0, 250), 1430, k)
        s = lerp(1.7, 0.75, k)
        if k >= 0.98:
            continue
        draw_char(c, n, x, y, s, bwalk(t + i * 0.37, 3.0))


VIS = ['v1', 'v2', 'v3', 'v4', 'v2', 'v1', 'v4', 'v3']


# ---------------- CLIP 1 ----------------
def clip1(c, t):
    if t < 3.0:
        cam(c, 1.0 + 0.04 * t, 540, 1150)
        if t < 1.3:
            la = 1.0
        elif t < 2.6:
            la = 1.0 if int(t * 13) % 3 else 0.0
            la *= 1 - (t - 1.3) / 1.6
        else:
            la = 0.0
        dark = 1 - la
        def scene(cc):
            gallery(cc, t, la)
            draw_char(cc, 'sis2', 540, 1990, 1.6, Pose(view='back', t=t, tilt=3 * math.sin(t)))
        lights = [light(540, 600, 1100, WARM, 0.25 * la)]
        if t > 2.6:
            lights.append(light(540, 1300, 1400, RED, 0.25 * emerg(t)))
        lit(c, scene, NIGHT, 0.15 + 0.5 * dark, lights)
    elif t < 6.8:
        cam(c, 1.0, 540, 1200)
        def scene(cc):
            hall(cc, t)
            runners_to_door(cc, t, 3.0, VIS, 1)
        lit(c, scene, NIGHT, 0.5, [light(540, 900, 1500, RED, 0.3 * emerg(t))])
    else:
        u = ease(seg(t, 6.9, 9.6))
        cam(c, lerp(1.0, 2.2, u), 540, lerp(1300, 1420, u))
        def scene(cc):
            hall(cc, t)
            runners_to_door(cc, t, 5.5, VIS[:5], 3)
            turned = t > 7.4
            po = Pose(view='front' if turned else 'back', brows='worried', eyes='wide' if t > 8.2 else 'normal',
                      mouth='o' if t > 8.2 else 'line', t=t)
            draw_char(cc, 'bro', 540, 1880, 1.55, po)
        lit(c, scene, NIGHT, 0.5, [light(540, 900, 1500, RED, 0.32 * emerg(t))])


# ---------------- CLIP 2 ----------------
def clip2(c, t):
    if t < 1.75:
        cam(c, 1.0, 540, 1200)
        def scene(cc):
            hall(cc, t)
            runners_to_door(cc, t, -0.5, VIS, 5)
        lit(c, scene, NIGHT, 0.5, [light(540, 900, 1500, RED, 0.3 * emerg(t))])
    elif t < 4.0:
        cam(c, 1.25, 500, 1350)
        def scene(cc):
            hall(cc, t)
            counter(cc, 300, 1820, has_light=t < 2.4)
            if t < 3.3:
                on = t >= 2.8
                po = Pose(view='front', brows='angry', eyes='normal', mouth='line', ra=-70 if t < 2.4 else -20,
                          light=t >= 2.4, beam=(1.0 if (t > 3.0 or int(t * 20) % 2) else 0.2) if on else 0, t=t)
                draw_char(cc, 'bro', 640, 1900, 1.25, po)
            else:
                x = 640 - (t - 3.3) * 900
                po = run_side(t, -1, brows='angry', eyes='normal', mouth='line', light=True, beam=1.0)
                po.ra = 80
                draw_char(cc, 'bro', x, 1900, 1.25, po)
        lit(c, scene, NIGHT, 0.5, [light(540, 900, 1500, RED, 0.3 * emerg(t))])
    elif t < 6.7:
        cam(c, 1.7, 540, 1560)
        def scene(cc):
            hall(cc, t)
            wave = math.sin(t * 9) * 22
            draw_char(cc, 'guard', 540, 1980, 1.5, Pose(brows='angry', eyes='wide', mouth='scream' if
                                                         int(t * 4) % 2 else 'o', ra=-150 + wave, la=10, t=t))
        lit(c, scene, NIGHT, 0.5, [light(540, 900, 1500, RED, 0.32 * emerg(t))])
    else:
        lt = t - 6.7
        cam(c, 1.0, 540, 1000)
        def scene(cc):
            corridor(cc, t, lit=[0] * 6)
            zz = 0.12 + lt * 0.35
            x, y = fpt(0.5, zz)
            s = 2.4 * zscale(zz)
            draw_char(cc, 'bro', x, y, s, bwalk(t, 3.0))
            def bm(c2, x=x, y=y, s=s):
                hx, hy = x + 60 * s, y - 230 * s
                poly(c2, [(hx - 10, hy), (hx + 10, hy), (620, 900), (460, 900)], '#FFF6D0', sw=0, alpha=0.45)
                glow(c2, 540, 900, 160, '#FFF6D0', 0.5)
            emit(cc, bm)
        lit(c, scene, '#000000', 0.55, [light(540, 900, 600, '#FFF6D0', 0.2)])


# ---------------- CLIP 3 ----------------
def clip3(c, t):
    if t < 2.9:
        x = lerp(-250, 1150, t / 2.9)
        cam(c, 0.78, 540, 1250)
        def scene(cc):
            dino_hall(cc, t, beam_x=x)
            po = run_side(t, 1, brows='worried', eyes='normal', mouth='line', light=True, beam=1.0, beamlen=1300)
            po.ra = -82
            draw_char(cc, 'bro', x, 1950, 1.0, po)
        lit(c, scene, '#000000', 0.62, [light(x + 500, 1500, 900, '#FFF6D0', 0.25)])
    elif t < 5.0:
        lt = t - 2.9
        x = 120 + lt * 160
        cam(c, 1.1, 540, 1350)
        sweep = -95 + math.sin(lt * 3.2) * 25
        def scene(cc):
            vitrine_room(cc, t)
            po = walk_pose(t, 1.4, 18, dir=1, brows='worried', eyes='normal', mouth='line', light=True, beam=1.0,
                           beamlen=1200)
            po.ra = sweep
            draw_char(cc, 'bro', x, 1880, 1.2, po)
        bx = x + 700
        lit(c, scene, '#000000', 0.62, [light(bx, 1300 + (sweep + 95) * 12, 450, '#FFF6D0', 0.35),
                                        light(540, 800, 1600, RED, 0.12 * emerg(t))])
    else:
        lt = t - 5.0
        cam(c, 2.0 + 0.2 * lt, 540, 1600)
        up = t > 6.0
        def scene(cc):
            vitrine_room(cc, t)
            draw_char(cc, 'sis2', 540, 1880, 1.6, Pose(crouch=True, eyes='wide' if up else 'closed', tears=True,
                                                       mouth='frown', brows='worried', t=t))
        lit(c, scene, '#000000', 0.62, [light(560, 1500, 380 + 60 * ease(seg(t, 5.0, 5.4)), '#FFF6D0',
                                              0.45 * ease(seg(t, 5.0, 5.3)))])


# ---------------- CLIP 4 ----------------
def carry(cc, x, y, s, t, d=-1, bow=True, loose=False, scream=False):
    po = run_side(t, d, brows='angry', eyes='normal', mouth='line', light=True, beam=1.0)
    po.ra = 80 * (-d)
    po.la = 40 * (-d)
    sis = 'sis2l' if loose else 'sis2'
    spo = Pose(view='side', dir=d, eyes='wide', mouth='scream' if scream else 'o', brows='worried', ll=-60 * d,
               rl=-45 * d, la=-60 * d, ra=-70 * d, bow=bow, t=t)
    draw_char(cc, sis, x - d * 70 * s, y - 175 * s + po.bob * s, s * 1.0, spo)
    draw_char(cc, 'bro', x, y, s, po)


def clip4(c, t):
    if t < 5.3:
        dz = lerp(1.0, 0.68, ease(t / 5.3))
        lit_v = [1.0 if VZ[i][0] < dz - 0.03 else 0.0 for i in range(6)]
        cam(c, 1.0 + 0.03 * t, 540, 1050)
        lit(c, lambda cc: corridor(cc, t, dark_z=dz, lit=lit_v), '#000000', 0.45)
        def scene(cc):
            for n, u in (('bro', 0.42), ('sis2', 0.58)):
                x, y = fpt(u, 0.08)
                draw_char(cc, n, x, y, 2.4 * zscale(0.08) * (1 if n == 'bro' else 1.0),
                          Pose(view='back', light=False, t=t))
        lit(c, scene, '#000000', 0.45)
    elif t < 6.9:
        lt = t - 5.3
        cam(c, 1.0, 540, 1150)
        lit_v = [1.0 if VZ[i][0] < 0.62 else 0.0 for i in range(6)]
        fell = t > 6.25
        lit(c, lambda cc: corridor(cc, t, dark_z=0.68 - lt * 0.04, lit=lit_v), '#000000', 0.45)
        def scene(cc):
            zz = 0.34 - lt * 0.1
            x, y = fpt(0.38, zz)
            s = 2.4 * zscale(zz)
            bpo = fwalk(t, 3.2, arms=10, brows='angry', eyes='normal', mouth='line', light=True)
            bpo.ra = 20
            draw_char(cc, 'bro', x, y, s, bpo)
            x2, y2 = fpt(0.6, zz + 0.02)
            s2 = 2.4 * zscale(zz + 0.02)
            if not fell:
                spo = fwalk(t + 0.3, 3.4, arms=10, brows='worried', eyes='wide', mouth='o')
                spo.la = -40
                draw_char(cc, 'sis2', x2, y2, s2, spo)
            else:
                k = ease(seg(t, 6.25, 6.5))
                cc.save(); cc.translate(x2, y2); cc.rotate(-80 * k)
                draw_char(cc, 'sis2', 0, 0, s2, Pose(eyes='closed', mouth='o', brows='worried', la=-60, ra=-40))
                cc.restore()
        lit(c, scene, '#000000', 0.45)
    else:
        lt = t - 6.9
        cam(c, 1.15, 540, 1350)
        dark_x = 1500 - lt * 260
        def scene(cc):
            vitrine_room(cc, t)
            if lt < 0.8:
                k = ease(lt / 0.8)
                draw_char(cc, 'sis2', 600, 1880 - 260 * k, 1.1, Pose(view='side', dir=-1, eyes='wide', mouth='o',
                                                                    la=-70, ra=-80, t=t))
                draw_char(cc, 'bro', 540, 1880, 1.25, Pose(view='side', dir=-1, brows='angry', la=60, ra=70,
                                                           light=True, beam=0.6, t=t))
            else:
                x = 600 - (lt - 0.8) * 260
                carry(cc, x, 1880, 1.25, t)
            def dk(c2):
                c2.drawRect(skia.Rect.MakeLTRB(dark_x, -800, 3000, 3000), P('#000000'))
                for i in range(14):
                    r = 120 + 30 * math.sin(t * 3 + i)
                    c2.drawCircle(dark_x - 20, -200 + i * 180, r, P('#000000', blur=40))
            emit(cc, dk)
        lit(c, scene, '#000000', 0.55, [light(540, 900, 1600, RED, 0.12 * emerg(t))])


# ---------------- CLIP 5 ----------------
def clip5(c, t):
    if t < 2.4:
        cam(c, 2.1, 560, 1300, shake=4, t=t)
        grabbed = t >= 1.55
        def scene(cc):
            vitrine_room(cc, t)
            carry(cc, 560, 1880, 1.25, t, bow=not grabbed, loose=grabbed, scream=t > 1.3)
            def dk(c2):
                c2.drawRect(skia.Rect.MakeLTRB(860, -800, 3000, 3000), P('#000000'))
                for i in range(10):
                    c2.drawCircle(850, 800 + i * 120, 110 + 20 * math.sin(t * 3 + i), P('#000000', blur=40))
            emit(cc, dk)
            # hand
            if t > 0.5:
                if t < 1.4:
                    reach = lerp(-60, 120, ease(seg(t, 0.5, 1.4)))
                    grab = 0
                elif t < 1.6:
                    reach, grab = 120, seg(t, 1.4, 1.6)
                else:
                    reach, grab = lerp(120, -300, ease(seg(t, 1.6, 2.3))), 1
                def hd(c2, reach=reach, grab=grab):
                    shadow_hand(c2, 900, 1350, 180, reach, t, 0.9, grab)
                    if grab >= 1:
                        hx = 900 - (reach + 150) * 0.9
                        red_bow(c2, hx, 1360, 0.9)
                emit(cc, hd)
        lit(c, scene, '#000000', 0.5, [light(540, 900, 1600, RED, 0.15 * emerg(t))])
        flash(c, t, 1.55, 0.2, '#000000', 0.5)
    elif t < 4.4:
        lt = t - 2.4
        cam(c, 1.0, 540, 1200)
        doors = lerp(0.0, 0.7, ease(seg(t, 2.6, 4.4)))
        def scene(cc):
            hall(cc, t, doors=doors)
            k = lt / 2.0
            y = lerp(2250, 1700, k); s = lerp(1.6, 1.05, k)
            draw_char(cc, 'sis2l', 540 + 40 * s, y - 200 * s, s * 0.95, Pose(view='back', ll=-30, rl=30, la=-50,
                                                                           ra=50, t=t))
            draw_char(cc, 'bro', 540, y, s, bwalk(t, 3.2))
        lit(c, scene, NIGHT, 0.5, [light(540, 900, 1500, RED, 0.35 * emerg(t))])
    else:
        slam = t >= 5.4
        cam(c, 1.5, 540, 1100, shake=22 if 5.4 < t < 5.9 else 0, t=t)
        doors = 1.0 if slam else lerp(0.7, 0.9, seg(t, 4.4, 5.4))
        def scene(cc):
            hall(cc, t, doors=doors)
            if not slam:
                k = ease(seg(t, 4.4, 5.35))
                y = lerp(1900, 1420, k) - math.sin(k * math.pi) * 200
                s = lerp(1.05, 0.55, k)
                draw_char(cc, 'sis2l', 540 + 40 * s, y - 200 * s, s * 0.95, Pose(view='back', ll=-30, rl=30,
                                                                               la=-50, ra=50, t=t))
                draw_char(cc, 'bro', 540, y, s, Pose(view='back', ll=-30, rl=40, la=-120, ra=120))
        lit(c, scene, NIGHT, 0.5, [light(540, 900, 1500, RED, 0.35 * emerg(t))])
        flash(c, t, 5.4, 0.3, '#FFFFFF', 0.6)


# ---------------- CLIP 6 ----------------
def clip6(c, t):
    if t < 2.0:
        cam(c, 1.45, 660, 1380)
        def scene(cc):
            exterior(cc, t)
            draw_char(cc, 'bro', 380, 1330, 1.05, Pose(sit=True, eyes='closed', mouth='o', la=-20, ra=20,
                                                       light=True, bob=118 * 0.0, t=t))
            draw_char(cc, 'sis2l', 600, 1340, 1.05, Pose(crouch=True, eyes='normal', mouth='o', t=t))
            if t < 1.0:
                x = lerp(1250, 860, ease(t))
                draw_char(cc, 'guard', x, 1620, 1.1, walk_pose(t, 1.6, 22, dir=-1, eyes='normal', mouth='line'))
            else:
                cnt = int((t - 1.0) * 3) % 2
                draw_char(cc, 'guard', 860, 1620, 1.1, Pose(eyes='normal', mouth='line', la=-110 - 10 * cnt, t=t,
                                                            brows='up'))
        lit(c, scene, '#000000', 0.25)
    elif t < 3.1:
        cam(c, 2.4, 540, 1340)
        def scene(cc):
            exterior(cc, t)
            draw_char(cc, 'guard', 540, 1900, 1.6, Pose(eyes='wide', mouth='o', brows='up', la=-100, t=t))
        lit(c, scene, '#000000', 0.25)
    elif t < 6.3:
        lt = t - 3.1
        cam(c, 1.0 + 0.04 * lt, 540, 960)
        def scene(cc):
            cc.drawRect(skia.Rect.MakeLTRB(-400, -400, 1500, 2400), P('#55555C'))
            for k in range(-4, 16):
                line(cc, k * 140, -400, k * 140 - 500, 2400, '#46464C', 5)
            for k in range(0, 8):
                line(cc, -400, k * 320, 1500, k * 320, '#46464C', 5)
            cc.drawOval(skia.Rect.MakeXYWH(-300, -300, 1700, 1500), P(WARM, alpha=0.18))
            # legs of siblings at top (feet), shadows stretching down
            for n, x, s in (('bro', 330, 1.6), ('sis2l', 560, 1.6)):
                cc.save(); cc.clipRect(skia.Rect.MakeLTRB(-500, -500, 1600, 330))
                draw_char(cc, n, x, 300, s, Pose(eyes='normal', mouth='line'))
                cc.restore()
            ground_shadow(cc, 330, 300, 1300, 200, 0, 'tall', 0.8)
            ground_shadow(cc, 560, 300, 820, 150, -4, 'small', 0.8)
            ground_shadow(cc, 800, 300, 1550, 240, -10 + 3 * math.sin(t * 2), 'thin', 0.85 * ease(seg(t, 3.1, 3.9)),
                          t=t)
        lit(c, scene, '#000000', 0.3)
    else:
        offs = [8.7, 8.0, 7.3, 6.6]
        on = [0.0 if t > o else (1.0 if t < o - 0.25 or int(t * 20) % 2 else 0.3) for o in offs]
        cam(c, 1.0, 540, 1150)
        def scene(cc):
            exterior(cc, t, lamps_on=on)
            draw_char(cc, 'bro', 380, 1330, 1.05, Pose(sit=True, eyes='wide', mouth='line', la=-20, ra=20,
                                                       light=True, t=t, brows='worried'))
            draw_char(cc, 'sis2l', 600, 1340, 1.05, Pose(crouch=True, eyes='wide', mouth='o', t=t))
            draw_char(cc, 'guard', 900, 1620, 1.1, Pose(eyes='wide', mouth='o', brows='up', t=t))
        lit(c, scene, '#000000', 0.25 + 0.5 * seg(t, 6.6, 8.7))
        if t > 8.7:
            c.resetMatrix()
            c.drawPaint(P('#000000', alpha=seg(t, 8.7, 9.0)))


CLIPS = [clip1, clip2, clip3, clip4, clip5, clip6]
