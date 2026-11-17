import numpy as np, soundfile as sf
SR=48000; DUR=51.5; N=int(SR*DUR); t=np.arange(N)/SR
rng=np.random.default_rng(2)
out=np.zeros(N)
def add(at, sig):
    i=int(at*SR); n=min(len(sig),N-i); out[i:i+n]+=sig[:n]
def env(n,a=0.005,d=0.5):
    tt=np.arange(n)/SR; return np.minimum(1,tt/a)*np.exp(-tt/d)
def boom(at,f0=90,f1=35,dur=1.6,g=0.6):
    n=int(dur*SR); tt=np.arange(n)/SR; f=f1+(f0-f1)*np.exp(-tt*4)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.003,0.5)
    nz=np.convolve(rng.standard_normal(n),np.ones(30)/30,'same')*env(n,0.001,0.12)*3
    add(at,(s+nz)*g)
def tick(at,g=0.35):
    n=int(0.08*SR); tt=np.arange(n)/SR
    add(at,(np.sin(2*np.pi*2400*tt)+0.5*np.sin(2*np.pi*3700*tt))*env(n,0.001,0.012)*g)
    add(at+0.5,(np.sin(2*np.pi*1900*tt))*env(n,0.001,0.012)*g*0.8)
def click(at,g=0.4):
    n=int(0.05*SR); add(at, rng.standard_normal(n)*env(n,0.0005,0.006)*g)
def whoosh(at,dur=0.7,g=0.4):
    n=int(dur*SR); tt=np.arange(n)/SR
    nz=rng.standard_normal(n); k=60; nz=np.convolve(nz,np.ones(k)/k,'same')*6
    add(at, nz*np.sin(np.pi*tt/dur)**2*g)
def clunk(at,g=0.5):
    boom(at,140,60,0.5,g*0.6); click(at,g)
# ambience drone
lvl=np.interp(t,[0,2.6,3,18,25,34.5,40.7,41,47,49.5,51.5],[0.03,0.03,0.08,0.08,0.09,0.15,0.12,0.04,0.05,0.10,0.0])
dr=(np.sin(2*np.pi*55*t)+0.6*np.sin(2*np.pi*73.4*t+1)+0.3*np.sin(2*np.pi*110.5*t))*(0.7+0.3*np.sin(2*np.pi*0.2*t))
ln=np.convolve(rng.standard_normal(N),np.ones(400)/400,'same')*6
out+=(dr*0.5+ln*0.6)*lvl
# emergency alarm pulses
alarm=np.zeros(N)
for a,b in ((2.6,18.0),(34.55,40.7)):
    m=(t>=a)&(t<b)
    ph=0.5+0.5*np.sin(t*7)
    alarm[m]=(np.sign(np.sin(2*np.pi*660*t[m]))*0.3+np.sin(2*np.pi*660*t[m])*0.7)*np.clip(ph[m]-0.55,0,1)*0.06
out+=np.convolve(alarm,np.ones(6)/6,'same')
# flicker buzz + power down
for k in range(14):
    if k%3: click(1.3+k*0.08,0.15)
n=int(1.2*SR); tt=np.arange(n)/SR
add(2.5, np.sin(2*np.pi*np.cumsum(120*np.exp(-tt*2)+20)/SR)*env(n,0.01,0.5)*0.35)
click(12.6,0.5)
for a in (16.72,20.24,30.84,33.94,34.70,36.95): tick(a,0.3); boom(a,70,35,0.9,0.25)
whoosh(35.6,0.8,0.5); boom(36.1,110,40,1.2,0.4)
boom(39.95,120,30,2.2,0.85); click(39.95,0.8)
boom(43.8,100,30,2.0,0.55)
for a in (47.3,48.0,48.7,49.4): clunk(a,0.5)
boom(49.4,60,25,2.0,0.5)
out=np.tanh(out*1.2)*0.8
sf.write('sfx.wav',np.stack([out,out],1).astype(np.float32),SR)
print('ok')
