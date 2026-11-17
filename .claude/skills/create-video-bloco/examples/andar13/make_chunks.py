# Gera 3d/chunks.js (legendas) a partir de words.json. Rode na pasta do vídeo.
import json,re
words=json.load(open('words.json'))
HL_RED={'treze','nunca','dez','nove','dentes','rachou','escuro','estalou','correu','compridos','juntas'}
HL_YEL={'elevador','avó','vó','vizinhos','pescoços','pijama','estrela','dedos','olhos','rosto','like','tv','máscara','verdes'}
def norm(w): return re.sub(r'[^\wà-ü\-]','',w.lower())
chunks,cur=[],[]
for w in words:
    cur.append(w)
    if len(cur)>=3 or len(' '.join(x['w'] for x in cur))>=16 or re.search(r'[.,:;!?…]$',w['w']): chunks.append(cur);cur=[]
if cur: chunks.append(cur)
CH=[]
for i,ch in enumerate(chunks):
    s,e=ch[0]['s'],ch[-1]['e']+0.35
    if i+1<len(chunks): e=min(e,chunks[i+1][0]['s'])
    toks=[]
    for x in ch:
        n=norm(x['w']);tx=x['w'].replace('...','').rstrip('.,:;…')
        toks.append([tx.upper(),'#FF4A4A'] if n in HL_RED else [tx.upper(),'#FFE14A'] if n in HL_YEL else [tx,'#FFFFFF'])
    CH.append([s,e,toks])
open('3d/chunks.js','w').write('window.CH='+json.dumps(CH,ensure_ascii=False)+';')
print(len(CH),'blocos de legenda')
