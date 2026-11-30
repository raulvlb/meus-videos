"""Alinha o roteiro à narração (sem ASR): detecta pausas e distribui as palavras por DP.
uso: python3 align.py narracao.mp3 roteiro.txt
roteiro.txt: um parágrafo por clipe (linha em branco separa). Tags [emoção] são ignoradas.
Saída: words.json (palavra, início, fim, clipe) e clips.json (limites de cada clipe em segundos)."""
import re, json, sys, subprocess

audio, rot = sys.argv[1], sys.argv[2]
paras = [re.sub(r'\[[^\]]*\]', '', p).strip() for p in re.split(r'\n\s*\n', open(rot).read()) if p.strip()]
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of',
                                     'csv=p=0', audio]).decode())
log = subprocess.run(['ffmpeg', '-i', audio, '-af', 'silencedetect=n=-33dB:d=0.14', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
SEG, cur = [], 0.0
for s, e in zip(st, en + [dur] * (len(st) - len(en))):
    if s - cur > 0.12:
        SEG.append((cur, s))
    cur = e
if dur - cur > 0.12:
    SEG.append((cur, dur))
words = [(w, ci) for ci, p in enumerate(paras) for w in p.split()]

def syl(w):
    return max(1, len(re.findall(r'[aeiouáéíóúâêôãõàyü]+', w.lower())))

S = [syl(w) for w, _ in words]
n, m = len(words), len(SEG)
if m > n:  # mais pausas que palavras: junta segmentos curtos
    SEG = SEG[:n]; m = n
rate = sum(b - a for a, b in SEG) / sum(S)
pre = [0]
for s in S:
    pre.append(pre[-1] + s)
INF = 1e18
dp = [[INF] * (n + 1) for _ in range(m + 1)]
bk = [[0] * (n + 1) for _ in range(m + 1)]
dp[0][0] = 0

def pen(j):
    if j == n:
        return 0
    w, ci = words[j - 1]
    if words[j][1] != ci:
        return 0           # fim de parágrafo
    return 0 if re.search(r'(\.\.\.|[.,:;!?…])$', w) else 0.6

for k in range(1, m + 1):
    a, b = SEG[k - 1]; d = max(b - a, 0.05)
    for j in range(1, n + 1):
        best, bi = INF, 0
        for i in range(max(k - 1, j - 40), j):
            if dp[k - 1][i] == INF:
                continue
            c = dp[k - 1][i] + ((pre[j] - pre[i]) * rate - d) ** 2 / d + pen(j) + \
                (3.0 if words[i][1] != words[j - 1][1] else 0)
            if c < best:
                best, bi = c, i
        dp[k][j], bk[k][j] = best, bi
j, groups = n, []
for k in range(m, 0, -1):
    i = bk[k][j]; groups.append((i, j)); j = i
groups.reverse()
out = []
for (i, j), (a, b) in zip(groups, SEG):
    ss = S[i:j]; T = sum(ss); acc = 0
    print(f'{a:6.2f}-{b:6.2f}: ' + ' '.join(w for w, _ in words[i:j]))
    for (w, ci), s in zip(words[i:j], ss):
        out.append({'w': w, 's': round(a + (b - a) * acc / T, 3), 'e': round(a + (b - a) * (acc + s) / T, 3),
                    'clip': ci})
        acc += s
json.dump(out, open('words.json', 'w'), ensure_ascii=False)
CB = [0.0]
for ci in range(1, len(paras)):
    first = next(x for x in out if x['clip'] == ci)
    prev_end = max(x['e'] for x in out if x['clip'] == ci - 1)
    CB.append(round((prev_end + first['s']) / 2, 2))
CB.append(round(dur + 1.5, 2))
json.dump(CB, open('clips.json', 'w'))
print('limites dos clipes:', CB)
