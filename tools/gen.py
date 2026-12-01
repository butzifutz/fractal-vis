import json
from mpmath import mp, mpc, mpf, log, arg
exec(open('misi.py').read().split('guesses =')[0])
mp.dps=80
T=[("Seepferdchen-Spirale",mpc('-0.7756837680090537974694835039','0.1364673682946901247332744096'),24,1),
   ("Krone",mpc('-0.10110375797210418675706890936','0.956294007952354092907194341188'),37,4),
   ("Dendrit",mpc(0,1),2,2)]
out=[]
for name,c0,k,p in T:
    c=newton(c0,k,p)
    assert classify(c)==(k,p),classify(c)
    o=orbit(c,k+p)
    lam=1
    for z in o[k:k+p]: lam*=2*z
    out.append(dict(name=name,k=k,p=p,orbit=[[float(z.real),float(z.imag)] for z in o[:k+p]],
        lamAbs=float(abs(lam)),lamArg=float(arg(lam)),c=[str(int(mp.nint(c.real*mpf(2)**220))),str(int(mp.nint(c.imag*mpf(2)**220)))]))
    print(name,k,p,float(abs(lam)),out[-1]['c'])
open('targets.json','w').write(json.dumps(out))
