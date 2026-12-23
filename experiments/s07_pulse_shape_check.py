"""Independent pulse-correlation and summary check for s07_pulse_shape.py."""
import argparse, csv, hashlib, math, wave
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.signal import butter, resample_poly, sosfiltfilt

FS=120000

def load_pcm(path):
    with wave.open(str(path),'rb') as w:
        assert w.getframerate()==FS and w.getnchannels()==2 and w.getsampwidth()==2
        return np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)

def independent_ncc(x,y):
    # Polyphase interpolation plus direct dot products, unlike the scorer's FFT correlation.
    w=np.hanning(120)
    x=resample_poly(x,32,1)*np.hanning(120*32)
    y=resample_poly(y,32,1)*np.hanning(120*32)
    x=x-x.mean(); y=y-y.mean()
    # samples within +/- 40 us (4.8 source samples), interpolate both channels.
    shifts=range(-153,154)
    den=math.sqrt(float(x@x)*float(y@y))
    return max(abs(float(x[max(0,s):min(len(x),len(x)+s)] @ y[max(0,-s):min(len(y),len(y)-s)]))/den for s in shifts)

def main():
    p=argparse.ArgumentParser(); p.add_argument('root',type=Path); p.add_argument('result',type=Path); a=p.parse_args()
    expected={}
    with a.result.open(encoding='utf-8') as f:
        for line in f:
            q=line.strip().split(',')
            if len(q)==7 and q[0].isdigit():
                expected[int(q[0]),int(q[2]),int(q[4])]=(float(q[3]),float(q[5]),float(q[6]),int(q[1]))
    if not expected: raise SystemExit('no event rows found')
    sos=butter(4,[2000,45000],fs=FS,btype='bandpass',output='sos')
    cache={}; groups=defaultdict(list); err=0.0
    for (clip,mark,decoy),(cm,cd,delta,component) in expected.items():
        if clip not in cache: cache[clip]=sosfiltfilt(sos,load_pcm(a.root/'S07'/f'{clip}.wav'),axis=0)
        z=cache[clip]
        am=independent_ncc(z[mark-60:mark+60,0],z[mark-60:mark+60,1])
        ad=independent_ncc(z[decoy-60:decoy+60,0],z[decoy-60:decoy+60,1])
        err=max(err,abs((am-ad)-delta)); groups[component].append(am-ad)
    score={g:float(np.median(v)) for g,v in groups.items()}
    pos=sum(v>0 for v in score.values()); n=len(score)
    tail=sum(math.comb(n,k) for k in range(pos,n+1))/2**n
    # Resampling and finite-window edge conventions can move correlations slightly.
    if err>0.02: raise SystemExit(f'correlation disagreement: max paired delta error {err:.6g}')
    summary=next(line.strip().split(',') for line in a.result.read_text(encoding='utf-8').splitlines() if line.startswith('summary,'))
    if int(summary[1])!=len(expected) or int(summary[2])!=n or int(summary[4])!=pos or abs(float(summary[6])-tail)>1e-12:
        raise SystemExit('summary count or exact sign tail mismatch')
    if abs(float(summary[3])-float(np.median(list(score.values()))))>0.02: raise SystemExit('median disagreement')
    print(f'checked {len(expected)} event pairs, {n} components; max delta difference {err:.6g}; sign tail {tail:.12g}')
if __name__=='__main__': main()
