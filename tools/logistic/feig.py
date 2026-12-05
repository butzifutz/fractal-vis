from mpmath import mp, mpf
mp.dps = 50
def g(r, n):          # f^n(0.5) - 0.5 und Ableitung nach r
    x = mpf('0.5'); dx = mpf(0)
    for _ in range(n):
        dx = x*(1-x) + r*(1-2*x)*dx
        x = r*x*(1-x)
    return x - mpf('0.5'), dx
def superstable(r, n):
    for _ in range(80):
        F, dF = g(r, n); s = F/dF; r -= s
        if abs(s) < mpf(10)**-45: break
    return r
def cascade(p, r0, r1, K):
    # r0: grober Startwert für Periode p, r1 für 2p
    R = [superstable(mpf(r0), p), superstable(mpf(r1), 2*p)]
    for k in range(2, K):
        d = (R[-1]-R[-2]) / (R[-2]-R[-3] if k > 2 else mpf('4.669'))
        guess = R[-1] + (R[-1]-R[-2]) / mpf('4.6692016')
        R.append(superstable(guess, p*2**k))
    # Richardson-Extrapolation
    inf = R[-1] + (R[-1]-R[-2]) / (mpf('4.669201609102990671853203820466') - 1)
    return R, inf
for name, p, r0, r1, K in [('main',1,2.0,3.2360679,13), ('p3',3,3.8319,3.8445,11), ('p5',5,3.7389,3.7428,10)]:
    R, inf = cascade(p, r0, r1, K)
    print(name, 'superstable', [mp.nstr(x, 18) for x in R[:4]], '... inf =', mp.nstr(inf, 20))
