# 6. sınıf Matematik: ortak yardımcılar (her ünite dosyasından önce çalışır)
from fractions import Fraction as Fr
from math import gcd

def L(rows): return [q(a, b, c, d) for a, b, c, d in rows]
def kes(a, b): return f"{{{{{a}/{b}}}}}"
def kesF(x):
    x = Fr(x)
    return str(x.numerator) if x.denominator == 1 else kes(x.numerator, x.denominator)
def bolen(n): return [d for d in range(1, n + 1) if n % d == 0]
def asal(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))
def carpan(n):
    out, p = {}, 2
    while n > 1:
        while n % p == 0: out[p] = out.get(p, 0) + 1; n //= p
        p += 1
    return out
_US = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
def cstr(d):
    return ' · '.join(f"{p}{str(e).translate(_US) if e > 1 else ''}" for p, e in sorted(d.items()))
def ekok(a, b): return a * b // gcd(a, b)
def yakin(R, x, n=8, adim=1):
    return [x + adim * k for k in range(-n, n + 1) if k and x + adim * k > 0]
def saat(dk):
    dk %= 24 * 60
    return f"{dk // 60:02d}.{dk % 60:02d}"
