def periodic(r, p, n=200000):
    x = 0.5
    for _ in range(n): x = r*x*(1-x)
    y = x
    for _ in range(p): y = r*y*(1-y)
    return abs(y-x) < 1e-9
def onset(p, lo, hi):   # lo: nicht periodisch, hi: periodisch
    for _ in range(40):
        m = (lo+hi)/2
        if periodic(m, p): hi = m
        else: lo = m
    return hi
print('p3', onset(3, 3.82, 3.8319), 1+8**.5)
print('p5', onset(5, 3.735, 3.73891))
