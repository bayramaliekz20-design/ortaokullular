# 8. sınıf Matematik · 11. ünite: Dönüşüm Geometrisi
K = {}
def nk(x, y): return f"({ts(x)}, {ts(y)})"
YON = [("sağa", 1, 0), ("sola", -1, 0), ("yukarı", 0, 1), ("aşağı", 0, -1)]
def ot(R):
    x, y = R.randint(-6, 6), R.randint(-6, 6); (y1, dx1, dy1), (y2, dx2, dy2) = R.sample(YON, 2)
    if dx1 * dx2 + dy1 * dy2 != 0: raise Atla
    a, b = R.randint(1, 6), R.randint(1, 6); X, Y = x + dx1 * a + dx2 * b, y + dy1 * a + dy2 * b
    return q(f"A{nk(x, y)} noktası {a} birim {y1} ve {b} birim {y2} ötelenirse görüntüsü hangisi olur?", f"A'{nk(X, Y)}", sec(R, f"A'{nk(X, Y)}", [f"A'{nk(x - dx1 * a - dx2 * b, y - dy1 * a - dy2 * b)}", f"A'{nk(x + dx1 * a + dx2 * b, y - dy1 * a - dy2 * b) if dy1 or dy2 else nk(X, -Y)}", f"A'{nk(Y, X)}", f"A'{nk(X + 1, Y)}"]), f"Yatay ve dikey değişimler eklenir: A'{nk(X, Y)}.")
def ys(R):
    x, y = R.randint(-7, 7), R.randint(-7, 7)
    if x == 0 or y == 0 or abs(x) == abs(y): raise Atla
    t = R.choice(['x', 'y'])
    v = nk(x, -y) if t == 'x' else nk(-x, y)
    return q(f"A{nk(x, y)} noktasının {t} eksenine göre yansıması hangisidir?", f"A'{v}", sec(R, f"A'{v}", [f"A'{nk(-x, y) if t == 'x' else nk(x, -y)}", f"A'{nk(-x, -y)}", f"A'{nk(y, x)}"]), f"{t} eksenine göre yansımada {'y' if t == 'x' else 'x'} koordinatının işareti değişir: A'{v}.")
def ys_dogru(R):
    x, y = R.randint(-6, 6), R.randint(-6, 6); t = R.choice(['x', 'y']); k = R.choice([-3, -2, -1, 1, 2, 3])
    if t == 'x': v = nk(2 * k - x, y); ac = f"x = {ts(k)}"
    else: v = nk(x, 2 * k - y); ac = f"y = {ts(k)}"
    return q(f"A{nk(x, y)} noktasının {ac} doğrusuna göre yansıması hangisidir?", f"A'{v}", sec(R, f"A'{v}", [f"A'{nk(-x, y)}", f"A'{nk(x, -y)}", f"A'{nk(2 * k + x, y) if t == 'x' else nk(x, 2 * k + y)}", f"A'{nk(k - x, y) if t == 'x' else nk(x, k - y)}"]), f"Doğruya uzaklık korunur, öbür tarafa geçilir: A'{v}.")
def ot_bul(R):
    x, y = R.randint(-6, 6), R.randint(-6, 6); dx, dy = R.randint(-6, 6), R.randint(-6, 6)
    if dx == 0 or dy == 0: raise Atla
    d = f"{abs(dx)} birim {'sağa' if dx > 0 else 'sola'}, {abs(dy)} birim {'yukarı' if dy > 0 else 'aşağı'}"
    yan = [f"{abs(dx)} birim {'sola' if dx > 0 else 'sağa'}, {abs(dy)} birim {'yukarı' if dy > 0 else 'aşağı'}", f"{abs(dx)} birim {'sağa' if dx > 0 else 'sola'}, {abs(dy)} birim {'aşağı' if dy > 0 else 'yukarı'}", f"{abs(dy)} birim {'sağa' if dx > 0 else 'sola'}, {abs(dx)} birim {'yukarı' if dy > 0 else 'aşağı'}"]
    if abs(dx) == abs(dy): raise Atla
    return q(f"A{nk(x, y)} noktası ötelenerek A'{nk(x + dx, y + dy)} noktasına taşınmıştır. Yapılan öteleme hangisidir?", d, yan, f"Δx = {ts(dx)}, Δy = {ts(dy)}.")
# K2 ardışık
def ard(R):
    x, y = R.randint(-6, 6), R.randint(-6, 6)
    if x == 0 or y == 0: raise Atla
    a = R.randint(1, 5); yn, dx, dy = R.choice(YON); t = R.choice(['x', 'y']); sira = R.choice([0, 1])
    if sira == 0:
        X, Y = x + dx * a, y + dy * a; X, Y = (X, -Y) if t == 'x' else (-X, Y)
        tx = f"önce {a} birim {yn} ötelenip sonra {t} eksenine göre yansıtılırsa"
    else:
        X, Y = (x, -y) if t == 'x' else (-x, y); X, Y = X + dx * a, Y + dy * a
        tx = f"önce {t} eksenine göre yansıtılıp sonra {a} birim {yn} ötelenirse"
    return q(f"A{nk(x, y)} noktası {tx} son görüntüsü hangisi olur?", nk(X, Y), sec(R, nk(X, Y), [nk(-X, Y), nk(X, -Y), nk(x + dx * a, y + dy * a), nk(-X, -Y), nk(X + 1, Y)]), f"Adımlar sırasıyla uygulanır: {nk(X, Y)}.")
def ard_iki(R):
    x, y = R.randint(-6, 6), R.randint(-6, 6)
    if x == 0 or y == 0 or x == y: raise Atla
    X, Y = -x, -y
    return q(f"A{nk(x, y)} noktası önce x eksenine, sonra y eksenine göre yansıtılırsa son görüntüsü hangisidir?", nk(X, Y), sec(R, nk(X, Y), [nk(x, -y), nk(-x, y), nk(x, y), nk(y, x)]), f"x eksenine göre {nk(x, -y)}, sonra y eksenine göre {nk(X, Y)}.")
def ard_ot(R):
    x, y = R.randint(-5, 5), R.randint(-5, 5); a, b, c, d = [R.randint(1, 5) for _ in range(4)]
    X, Y = x + a - c, y + b - d
    return q(f"A{nk(x, y)} noktası önce {a} birim sağa ve {b} birim yukarı, sonra {c} birim sola ve {d} birim aşağı ötelenirse son görüntüsü hangisidir?", nk(X, Y), sec(R, nk(X, Y), [nk(x + a + c, y + b + d), nk(x - a + c, y - b + d), nk(X, -Y), nk(X + 1, Y - 1)]), f"x: {ts(x)} + {a} − {c} = {ts(X)}; y: {ts(y)} + {b} − {d} = {ts(Y)}.")
NE = [("Ötelemede şeklin boyutu ve yönü değişmez.", True, ""), ("Yansımada şekil ile görüntüsü eştir.", True, ""), ("x eksenine göre yansımada x koordinatı değişir.", False, "y koordinatının işareti değişir"),
      ("Yansıma doğrusu, nokta ile görüntüsünü birleştiren doğru parçasının orta dikmesidir.", True, ""), ("Ötelemede şeklin boyutu büyür.", False, "boyut değişmez"), ("Ardışık iki öteleme tek bir öteleme ile ifade edilebilir.", True, ""),
      ("y eksenine göre yansımada y koordinatı aynı kalır.", True, ""), ("Dönüşümlerde sıra değişirse sonuç her zaman aynıdır.", False, "sonuç değişebilir"), ("Yansımada şeklin yönü (sağ-sol) ters döner.", True, "")]
K[1] = {
 'kolay': uret([ot, ys, dogru_s(NE, DS("Öteleme ve yansıma"))], 15, tavan=6),
 'zor': uret([ys_dogru, ot_bul, ot, ys, dogru_s(NE, YS("Öteleme ve yansıma"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("A(2, 5) noktasının bir doğruya göre yansıması A'(8, 5)'tir. Yansıma doğrusu hangisidir?", "x = 5", ["y = 5", "x = 6", "x = 3"], "Orta nokta (5, 5); doğru x = 5.")]) + [ys_dogru, ot_bul, oncul_s(NE, 4), ys], 15, tavan=5),
}
K[2] = {
 'kolay': uret([ard_ot, ard_iki, ot], 15, tavan=6),
 'zor': uret([ard, ard_ot, ard_iki, dogru_s(NE, YS("Dönüşümler"), yanlis=True)], 15, tavan=5),
 'cokzor': uret(L([("A(3, −2) noktası önce y eksenine göre yansıtılıyor, sonra 4 birim sağa ötelenip x eksenine göre yansıtılıyor. Son görüntü hangisidir?", "(1, 2)", ["(7, 2)", "(1, −2)", "(−7, 2)"], "(−3, −2) → (1, −2) → (1, 2).")]) + [ard, ard_iki, ard_ot, oncul_s(NE)], 15, tavan=5),
}
U = {
 'kolay': uret([ot, ys, ard_ot, ard_iki, dogru_s(NE, DS("Dönüşüm geometrisi"))], 20, tavan=5),
 'zor': uret([ys_dogru, ot_bul, ard, ard_ot, ys], 20, tavan=4),
 'cokzor': uret([ard, ys_dogru, ot_bul, ard_iki, oncul_s(NE, 4)], 20, tavan=5),
}
