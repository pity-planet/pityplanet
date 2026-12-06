import numpy as np, subprocess
SR=32000; BPM=84; spb=60/BPM; bars=16; L=int(bars*4*spb*SR); tail=int(3*SR)
buf=np.zeros(L+tail)
def f(n): # note name -> hz
    names={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
    o=int(n[-1]); k=names[n[0]]+(1 if '#' in n else 0)
    return 440*2**(((o+1)*12+k-69)/12)
def add(t,hz,dur,amp,kind):
    i=int(t*SR); n=int(dur*SR)
    if i>=len(buf): return
    n=min(n,len(buf)-i); x=np.arange(n)/SR
    if kind=='box':  # music box / soft marimba
        w=np.sin(2*np.pi*hz*x)*np.exp(-x*3.2)+.35*np.sin(2*np.pi*hz*2*x)*np.exp(-x*7)+.12*np.sin(2*np.pi*hz*4.01*x)*np.exp(-x*14)
    elif kind=='pluck':
        w=np.sin(2*np.pi*hz*x)*np.exp(-x*5)+.25*np.sin(2*np.pi*hz*3*x)*np.exp(-x*12)
    else: # bass
        w=np.sin(2*np.pi*hz*x)*np.exp(-x*1.8)+.2*np.sin(2*np.pi*hz*2*x)*np.exp(-x*4)
    a=np.minimum(1,x/.006)  # click-free attack
    buf[i:i+n]+=amp*w*a
chords=[('C3',['C4','E4','G4','B4']),('A2',['A3','C4','E4','G4']),('F2',['F3','A3','C4','E4']),('G2',['G3','B3','D4','E4']),
        ('C3',['C4','E4','G4','B4']),('E2',['E3','G3','B3','D4']),('F2',['F3','A3','C4','E4']),('G2',['G3','C4','D4','F4'])]
mel=[[('E5',0),('G5',1),('E5',2),('D5',3)],[('C5',0),('E5',1),('A5',2),('G5',3.5)],[('A5',0),('G5',1),('E5',2),('C5',3)],[('D5',0),('E5',1),('G5',2),('E5',3)],
     [('G5',0),('A5',1),('G5',2),('E5',3)],[('B4',0),('E5',1),('G5',2),('E5',3)],[('A5',0),('C6',1),('A5',2),('G5',3)],[('D5',0),('G5',1),('E5',2),('D5',3)]]
mel2=[[('G5',0),('E5',1),('D5',2),('E5',3)],[('E5',0),('A5',1),('G5',2),('E5',3)],[('C6',0),('A5',1),('G5',2),('A5',3)],[('B5',0),('G5',1),('D5',2),('G5',3)],
      [('E5',0),('G5',1),('C6',2),('G5',3)],[('G5',0),('B5',1),('G5',2),('E5',3)],[('F5',0),('A5',1),('C6',2),('A5',3)],[('D5',0),('E5',1),('D5',2),('C5',3.5)]]
for bar in range(bars):
    t0=bar*4*spb; bass,ch=chords[bar%8]; m=(mel if bar<8 else mel2)[bar%8]
    add(t0,f(bass),2.2*spb,.34,'bass'); add(t0+2*spb,f(bass),2*spb,.22,'bass')
    order=[0,1,2,3,2,1,2,3]
    for k in range(8):
        add(t0+k*spb/2,f(ch[order[k]]),1.2*spb,.11,'pluck')
    for n,b in m: add(t0+b*spb,f(n),2.2*spb,.2,'box')
# gentle reverb: feedback comb taps
out=buf.copy()
for d,g in [(0.173,.28),(0.241,.22),(0.337,.18),(0.451,.12)]:
    k=int(d*SR); out[k:]+=g*buf[:-k]
# fold tail so it loops seamlessly
loop=out[:L].copy(); loop[:tail]+=out[L:L+tail]
loop=loop/np.max(np.abs(loop))*.8
# soft stereo: slight haas
st=np.stack([loop,np.roll(loop,int(.012*SR))*.95],1)
pcm=(st*32767).astype('<i2')
open('/tmp/mus/loop.raw','wb').write(pcm.tobytes())
print(L/SR,'sec')
