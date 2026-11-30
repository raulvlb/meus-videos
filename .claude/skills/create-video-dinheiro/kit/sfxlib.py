"""Efeitos sonoros sintetizados (sem downloads). Use: from sfxlib import *; init(duracao); boom(...); save()."""
import numpy as np, soundfile as sf
SR = 48000
_S = {}

def init(dur, seed=2):
    _S['N'] = int(SR * dur); _S['out'] = np.zeros(_S['N']); _S['t'] = np.arange(_S['N']) / SR
    _S['rng'] = np.random.default_rng(seed)

def T():
    return _S['t']

def add(at, sig):
    out, N = _S['out'], _S['N']; i = int(at * SR); n = min(len(sig), N - i)
    if n > 0: out[i:i + n] += sig[:n]

def env(n, a=0.005, d=0.5):
    tt = np.arange(n) / SR; return np.minimum(1, tt / a) * np.exp(-tt / d)

def noise(n, smooth=1):
    x = _S['rng'].standard_normal(n)
    return np.convolve(x, np.ones(smooth) / smooth, 'same') * (smooth ** 0.5) if smooth > 1 else x

def boom(at, f0=90, f1=35, dur=1.6, g=0.6):
    n = int(dur * SR); tt = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-tt * 4)
    add(at, (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.5) + noise(n, 30) * env(n, 0.001, 0.12) * 0.6) * g)

def click(at, g=0.4):
    n = int(0.05 * SR); add(at, noise(n) * env(n, 0.0005, 0.006) * g)

def tick(at, g=0.3):
    n = int(0.08 * SR); tt = np.arange(n) / SR
    add(at, (np.sin(2 * np.pi * 2400 * tt) + 0.5 * np.sin(2 * np.pi * 3700 * tt)) * env(n, 0.001, 0.012) * g)
    add(at + 0.5, np.sin(2 * np.pi * 1900 * tt) * env(n, 0.001, 0.012) * g * 0.8)

def whoosh(at, dur=0.7, g=0.4):
    n = int(dur * SR); tt = np.arange(n) / SR; add(at, noise(n, 60) * np.sin(np.pi * tt / dur) ** 2 * g)

def squelch(at, dur=0.6, g=0.35):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * (300 - 250 * tt / dur) * tt * (1 + 0.3 * np.sin(2 * np.pi * 18 * tt)))
    add(at, (s * 0.5 + noise(n, 12) * 0.5) * env(n, 0.01, 0.18) * g)

def creak(at, dur=0.7, g=0.18):
    n = int(dur * SR); tt = np.arange(n) / SR; f = 180 + 60 * np.sin(2 * np.pi * 3 * tt)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.5 + 0.5 * np.sin(2 * np.pi * 35 * tt))
    add(at, np.convolve(s, np.ones(8) / 8, 'same') * np.minimum(1, tt / 0.05) * np.exp(-tt / 0.35) * g)

def heart(at, g=0.5):
    for o, k in ((0, 1), (0.22, 0.7)):
        n = int(0.3 * SR); tt = np.arange(n) / SR; add(at + o, np.sin(2 * np.pi * 48 * tt) * env(n, 0.004, 0.08) * g * k)

def blip(at, f=220, dur=0.12, g=0.12):
    n = int(dur * SR); tt = np.arange(n) / SR; add(at, np.sign(np.sin(2 * np.pi * f * tt)) * env(n, 0.002, 0.05) * g)

def drone(times, levels, base=55):
    """Ambiente grave contínuo; times/levels = envelope de volume (ex.: mais alto nas cenas tensas)."""
    t = T(); lvl = np.interp(t, times, levels)
    dr = (np.sin(2 * np.pi * base * t) + 0.6 * np.sin(2 * np.pi * base * 1.335 * t + 1) +
          0.3 * np.sin(2 * np.pi * base * 2.01 * t)) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.2 * t))
    _S['out'] += (dr * 0.5 + noise(_S['N'], 400) * 0.3) * lvl

def alarm(a, b, f=660, g=0.06):
    t = T(); m = (t >= a) & (t < b); ph = 0.5 + 0.5 * np.sin(t * 7)
    s = np.zeros(_S['N'])
    s[m] = (np.sign(np.sin(2 * np.pi * f * t[m])) * 0.3 + np.sin(2 * np.pi * f * t[m]) * 0.7) * np.clip(ph[m] - 0.55, 0, 1) * g
    _S['out'] += np.convolve(s, np.ones(6) / 6, 'same')

def save(path='sfx.wav'):
    out = np.tanh(_S['out'] * 1.2) * 0.8
    sf.write(path, np.stack([out, out], 1).astype(np.float32), SR)


# ------------------------------------------------------------ v2: transições mais limpas
def _svf_bp(x, fc, q=1.6):
    """filtro passa-faixa de estado variável com frequência central variando no tempo (fc: array)"""
    y = np.zeros_like(x); lp = bp = 0.0; damp = 1.0 / q
    f = 2 * np.sin(np.pi * np.clip(fc, 20, SR / 6) / SR)
    for i in range(len(x)):
        hp = x[i] - lp - damp * bp
        bp += f[i] * hp
        lp += f[i] * bp
        y[i] = bp
    return y


def swish(at, dur=0.32, g=0.16, f0=700, f1=5200):
    """'fiu' de ar, curto e brilhante (sobe de f0 a f1); substitui o whoosh abafado"""
    n = int(dur * SR); tt = np.arange(n) / SR; u = tt / dur
    fc = f0 * (f1 / f0) ** (u ** 0.8)
    s = _svf_bp(noise(n), fc, 2.2)
    e = np.minimum(1, u / 0.35) ** 2 * np.exp(-np.maximum(0, u - 0.35) * 7)
    s = s * e
    add(at, s / (np.abs(s).max() + 1e-9) * g)


def pop(at, g=0.16, f0=950, f1=320):
    """'pop' de bolha para elementos entrando na tela; substitui o click de ruído"""
    n = int(0.09 * SR); tt = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-tt * 55)
    add(at, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.035) * g)
