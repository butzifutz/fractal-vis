from mpmath import mp, mpc
mp.dps = 80

def orbit(c, n):
    z = mpc(0); o = [z]
    for _ in range(n):
        z = z*z + c; o.append(z)
    return o

def newton(c, k, p, it=100):
    for _ in range(it):
        z = mpc(0); dz = mpc(0); zk = dzk = None
        for i in range(1, k+p+1):
            dz = 2*z*dz + 1; z = z*z + c
            if i == k: zk, dzk = z, dz
        F = z - zk; dF = dz - dzk
        if dF == 0: return None
        s = F/dF; c -= s
        if abs(s) < mp.mpf(10)**(-75): return c
        if abs(c) > 3: return None
    return None

def classify(c):
    o = orbit(c, 200)
    if any(abs(x) < 1e-30 for x in o[1:]): return None
    eps = mp.mpf(10)**(-50)
    for n in range(2, 160):          # find minimal k+p
        for p in range(1, 12):
            k = n - p
            if k >= 1 and abs(o[k]-o[k+p]) < eps:
                return k, p
    return None

guesses = [(-0.77568377,0.13646737),(-0.1011,0.9563),(0.2925755,0.0149977),
           (-1.543689,0),(0.432539867562512,0.226118675951765),(0.3367,0.0490),
           (-0.7454,0.1130),(-1.7685,0.0018)]
for gr, gi in guesses:
    g = mpc(gr, gi); found = None
    for p in range(1, 5):
        for k in range(2, 40):
            c = newton(g, k, p)
            if c is None or abs(c-g) > 2e-5: continue
            cl = classify(c)
            if cl and (found is None or abs(c-g) < abs(found[0]-g)):
                found = (c, *cl)
    if not found:
        print(gr, gi, 'none'); continue
    c, k, p = found
    o = orbit(c, k+p)
    lam = 1
    for z in o[k:k+p]: lam *= 2*z
    print(f"{gr},{gi} -> {mp.nstr(c.real,30)} {mp.nstr(c.imag,30)} M{k},{p} |lam|={mp.nstr(abs(lam),5)} arg={mp.nstr(mp.arg(lam),5)}", flush=True)
