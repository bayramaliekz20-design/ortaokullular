# 8. sınıf Matematik · 3. ünite: Kareköklü İfadeler
K = {}
KARESIZ = [n for n in range(2, 100) if kare_ay(n)[0] == 1]
# ---------------- K1 Tam kare sayılar ve karekök ----------------
def t_kok(R):
    a = R.randint(2, 25)
    return q(f"{kok(a * a)} ifadesinin değeri kaçtır?", str(a), sec(R, str(a), [str(a * a // 2) if a * a % 2 == 0 else str(a + 2), str(a + 1), str(a - 1), str(2 * a)]), f"{a} · {a} = {a * a} olduğundan {kok(a * a)} = {a}.")
def t_tamkare(R):
    a = R.randint(4, 20); ys = R.sample([x for x in range(max(2, a * a - 30), a * a + 30) if int(x ** .5) ** 2 != x], 3)
    return q("Aşağıdakilerden hangisi bir tam kare sayıdır?", str(a * a), [str(y) for y in ys], f"{a * a} = {a}<sup>2</sup>.")
def t_arasi(R):
    n = R.choice([x for x in range(5, 400) if int(x ** .5) ** 2 != x]); a = int(n ** .5)
    return q(f"{kok(n)} hangi iki ardışık doğal sayı arasındadır?", f"{a} ile {a + 1}", sec(R, f"{a} ile {a + 1}", [f"{a - 1} ile {a}", f"{a + 1} ile {a + 2}", f"{n // 2} ile {n // 2 + 1}", f"{a - 2} ile {a - 1}"]), f"{a * a} < {n} < {(a + 1) ** 2} → {a} < {kok(n)} < {a + 1}.")
def t_yakin(R):
    n = R.choice([x for x in range(10, 300) if int(x ** .5) ** 2 != x]); a = int(n ** .5); v = a if n - a * a < (a + 1) ** 2 - n else a + 1
    if n - a * a == (a + 1) ** 2 - n: raise Atla
    return q(f"{kok(n)} sayısı hangi doğal sayıya daha yakındır?", str(v), sec(R, str(v), [str(a + 1 if v == a else a), str(v - 2), str(v + 2), str(n // 2)]), f"{a * a} ile {(a + 1) ** 2} arasında; {n}, {v * v}'ye daha yakın.")
def t_alan(R):
    a = R.randint(3, 30)
    tip = R.choice(['kenar', 'cevre'])
    if tip == 'kenar':
        return q(f"Alanı {a * a} cm² olan karenin bir kenarı kaç cm'dir?", str(a), sec(R, str(a), [str(a * a // 4) if a * a % 4 == 0 else str(a + 3), str(a + 1), str(a - 1), str(2 * a)]), f"Kenar = {kok(a * a)} = {a} cm.")
    return q(f"Alanı {a * a} m² olan kare biçimindeki bir bahçenin çevresine tel çekilecektir. Kaç m tel gerekir?", str(4 * a), sec(R, str(4 * a), [str(a), str(2 * a), str(a * a), str(4 * a + 4)]), f"Kenar {a} m; çevre 4 · {a} = {4 * a} m.")
def t_say(R):
    a, b = sorted(R.sample(range(2, 30), 2))
    if b - a < 3: raise Atla
    v = b - a - 1
    return q(f"{a * a} ile {b * b} arasında (bu iki sayı hariç) kaç tane tam kare doğal sayı vardır?", str(v), sec(R, str(v), yakin(R, v, 3)), f"{a + 1}<sup>2</sup>, …, {b - 1}<sup>2</sup> → {v} tane.")
def t_kucuk(R):
    n = R.choice([x for x in range(20, 200) if int(x ** .5) ** 2 != x]); a = int(n ** .5); v = (a + 1) ** 2 - n
    return q(f"{n} sayısına en az kaç eklenirse sonuç bir tam kare sayı olur?", str(v), sec(R, str(v), [str(n - a * a), str(v + 1), str(v + 2), str(v - 1) if v > 1 else str(v + 3)]), f"{n}'den büyük ilk tam kare {(a + 1) ** 2}; {(a + 1) ** 2} − {n} = {v}.")
NE1 = [("Her doğal sayının karekökü bir doğal sayıdır.", False, "yalnızca tam karelerin karekökü doğal sayıdır"), ("√49 = 7'dir.", True, ""), ("Tam kare sayıların karekökü doğal sayıdır.", True, ""),
       ("√50, 7 ile 8 arasındadır.", True, ""), ("Negatif sayıların karekökü gerçek sayı değildir.", True, ""), ("√16 = 8'dir.", False, "4'tür"), ("1 bir tam kare sayıdır.", True, ""),
       ("Alanı 36 cm² olan karenin kenarı 9 cm'dir.", False, "6 cm'dir"), ("İki ardışık tam kare sayının farkı her zaman tektir.", True, ""), ("√0 tanımsızdır.", False, "√0 = 0'dır")]
K[1] = {
 'kolay': uret([t_kok, t_tamkare, t_alan, dogru_s(NE1, DS("Tam kare sayılar ve karekök"))], 15, tavan=5),
 'zor': uret([t_arasi, t_yakin, t_kucuk, t_alan, dogru_s(NE1, YS("Karekök"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("√(x + 7) = 5 olduğuna göre x kaçtır?", "18", ["32", "−2", "12"], "x + 7 = 25 → x = 18."),
                   ("Alanları 49 cm² ve 81 cm² olan iki kare, alt kenarları aynı doğru üzerinde olacak biçimde yan yana bitişik konuluyor. Oluşan şeklin çevresi kaç cm'dir?", "50", ["64", "46", "32"], "Kenarlar 7 ve 9 cm. Basamaklı şeklin çevresi = 2 · (genişlik + en büyük yükseklik) = 2 · (16 + 9) = 50 cm.")]) + [t_say, t_kucuk, t_yakin, t_arasi, oncul_s(NE1, 4)], 15, tavan=4),
}
# ---------------- K2 Kareköklü ifadelerle işlemler ----------------
def k_ayir(R):
    b = R.choice([x for x in KARESIZ if x < 12]); a = R.randint(2, 9); n = a * a * b
    return q(f"{kok(n)} ifadesinin a√b biçimindeki yazılışı hangisidir?", kok(b, a), sec(R, kok(b, a), [kok(a, b) if a != b else kok(b, a + 1), kok(b * a, a), kok(b, a * a), kok(b, a + 1)]), f"{n} = {a * a} · {b} → {kok(n)} = {a}√{b}.")
def k_icine(R):
    b = R.choice(KARESIZ[:10]); a = R.randint(2, 8); n = a * a * b
    return q(f"{kok(b, a)} ifadesi hangisine eşittir?", kok(n), sec(R, kok(n), [kok(a * b), kok(a * a + b), kok(n * 2), kok(a + b)]), f"Katsayı karesi alınarak köke girer: {a}<sup>2</sup> · {b} = {n}.")
def k_topla(R):
    b = R.choice(KARESIZ[:8]); a, c = R.randint(2, 7), R.randint(2, 7); A, C = a * a * b, c * c * b; tip = R.choice(['+', '−'])
    if tip == '−' and a == c: raise Atla
    v = a + c if tip == '+' else a - c
    return q(f"{kok(A)} {tip} {kok(C)} işleminin sonucu hangisidir?", rk(v, b), sec(R, rk(v, b), [kok(A + C if tip == '+' else abs(A - C)), rk(v + 1, b), rk(a * c, b), rk(v, b * 2)]), f"{kok(A)} = {a}√{b}, {kok(C)} = {c}√{b}; {a} {tip} {c} = {v} → {rk(v, b)}.")
def rk(v, b):
    return kok(b, v) if v not in (0,) else "0"
def k_carp(R):
    a, b = R.sample(KARESIZ[:12], 2); m, n = R.randint(1, 5), R.randint(1, 5); p = a * b
    ka, kb = kare_ay(p); kat = m * n * ka
    cv = str(kat) if kb == 1 else kok(kb, kat)
    sol = f"{kok(a, m) if m > 1 else kok(a)} · {kok(b, n) if n > 1 else kok(b)}"
    return q(f"{sol} işleminin sonucu hangisidir?", cv, sec(R, cv, [kok(a + b, m * n), kok(p, m + n) if m + n > 1 else kok(p * 2), str(m * n * p), kok(p, m * n) if (ka != 1) else kok(p, m * n + 1)]), f"Katsayılar ({m}·{n}) ve kökler ({a}·{b} = {p}) ayrı ayrı çarpılır, sonra sadeleştirilir: {cv}.")
def k_bol(R):
    b = R.choice(KARESIZ[:10]); a = R.randint(2, 9); c = R.randint(2, 6)
    return q(f"{kok(a * a * b * c * c)} ÷ {kok(b)} işleminin sonucu kaçtır?", str(a * c), sec(R, str(a * c), [str(a * c * b), kok(a * c), str(a + c), str(a * c + 1)]), f"√({a * a * b * c * c} ÷ {b}) = √{a * a * c * c} = {a * c}.")
def k_ks(R):
    xs = R.sample(range(2, 7), 3); bs_ = R.sample(KARESIZ[:6], 3); vals = [x * x * b for x, b in zip(xs, bs_)]
    if len(set(vals)) < 3: raise Atla
    tip = R.choice(['en büyük', 'en küçük']); i = vals.index(max(vals) if tip == 'en büyük' else min(vals))
    secs = [kok(b, x) for x, b in zip(xs, bs_)]; d = R.choice([x for x in range(2, 60) if x not in vals])
    yan = [s_ for j, s_ in enumerate(secs) if j != i] + [kok(d)]
    if (max(vals + [d]) != max(vals) and tip == 'en büyük') or (min(vals + [d]) != min(vals) and tip == 'en küçük'): raise Atla
    return q(f"Aşağıdakilerden hangisi {tip}tür?", secs[i], yan, "Katsayılar kök içine alınıp karşılaştırılır: " + ", ".join(f"{s_} = {kok(v)}" for s_, v in zip(secs, vals)) + ".")
def k_carpim_tam(R):
    b = R.choice(KARESIZ[:10]); a = R.randint(2, 6); n = a * a * b
    yan = [x for x in [2, 3, 5, 6, 7, 10, 11] if x != b and kare_ay(n * x)[1] != 1]
    if len(yan) < 3: raise Atla
    return q(f"{kok(n)} sayısı aşağıdakilerden hangisinin karekökü ile çarpılırsa sonuç bir doğal sayı olur?", kok(b), [kok(x) for x in R.sample(yan, 3)], f"{kok(n)} = {a}√{b}; √{b} ile çarpılınca {a} · {b} = {a * b}.")
NE2 = [("√a · √b = √(a·b) (a, b ≥ 0) kuralı geçerlidir.", True, ""), ("√a + √b = √(a + b)'dir.", False, "toplamada böyle bir kural yoktur"), ("Kök içleri aynı olan ifadeler toplanabilir.", True, ""),
       ("√12 = 2√3'tür.", True, ""), ("3√2 = √18'dir.", True, ""), ("√8 + √2 = √10'dur.", False, "2√2 + √2 = 3√2'dir"), ("√20 ÷ √5 = 2'dir.", True, ""),
       ("√5 · √5 = 25'tir.", False, "5'tir"), ("Katsayı, karesi alınarak kök içine girer.", True, ""), ("2√3 ile 3√2 eşittir.", False, "√12 ve √18'dir")]
K[2] = {
 'kolay': uret([k_ayir, k_icine, k_topla, dogru_s(NE2, DS("Kareköklü ifadelerle işlemler"))], 15, tavan=5),
 'zor': uret([k_carp, k_bol, k_topla, k_ayir, dogru_s(NE2, YS("Kareköklü işlemler"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("√18 + √50 − √8 işleminin sonucu hangisidir?", "6√2", ["√60", "8√2", "4√2"], "3√2 + 5√2 − 2√2 = 6√2.")]) + [k_ks, k_carpim_tam, k_carp, k_bol, oncul_s(NE2, 4)], 15, tavan=4),
}
# ---------------- K3 Ondalık ifadelerin karekökü ve gerçek sayılar ----------------
def g_ond(R):
    a = R.randint(2, 19); tip = R.choice([1, 2])
    if a % 10 == 0: raise Atla
    if tip == 1: n = od(a * a / 100, 4); v = od(a / 10)
    else: n = od(a * a / 10000, 6); v = od(a / 100, 4)
    return q(f"√{n} ifadesinin değeri hangisidir?", v, sec(R, v, [od(a / 10 if tip == 2 else a / 100, 4), od(a, 2), od(a * a / 100 if tip == 1 else a / 1000, 4), od(a / 10 * 2, 4)]), f"{v} · {v} = {n}.")
def g_kesir(R):
    a, b = R.randint(1, 12), R.randint(2, 12)
    if gcd(a, b) != 1: raise Atla
    v = kes(a, b)
    return q(f"√{kes(a * a, b * b)} ifadesinin değeri hangisidir?", v, sec(R, v, [kes(a * a, b), kes(a, b * b), kes(b, a), kes(2 * a, 2 * b + 1)]), f"Pay ve paydanın karekökü ayrı alınır: {v}.")
IRR = [kok(2), kok(3), kok(5), kok(7), "π", kok(10), kok(11), kok(15), kok(6)]
RAS = [kok(16), kok(25), "0,75", kes(3, 4), "−5", kok("0,09"), "2,1<span style='text-decoration:overline'>3</span>", kok(kes(4, 9)), "0", kok(81)]
def g_irr(R):
    x = R.choice(_bos(IRR, lambda x: ('gi', x))); KUL.add(('gi', x))
    return q("Aşağıdakilerden hangisi irrasyonel bir sayıdır?", x, R.sample(RAS, 3), f"{x} kesir olarak yazılamaz; öteki sayılar rasyoneldir.")
def g_ras(R):
    x = R.choice(_bos(RAS, lambda x: ('gr', x))); KUL.add(('gr', x))
    return q("Aşağıdakilerden hangisi rasyonel bir sayıdır?", x, R.sample(IRR, 3), f"{x} iki tam sayının oranı olarak yazılabilir; ötekiler irrasyoneldir.")
def g_sayi(R):
    a = R.randint(2, 15); n = R.choice([x for x in range(2, 200) if kare_ay(x)[1] != 1 and int(x ** .5) == a] or [0])
    if not n: raise Atla
    return q(f"Sayı doğrusunda {kok(n)} sayısı hangi aralıkta gösterilir?", f"{a} ile {a + 1} arasında", sec(R, f"{a} ile {a + 1} arasında", [f"{a - 1} ile {a} arasında", f"{a + 1} ile {a + 2} arasında", f"{n // 2} ile {n // 2 + 1} arasında"]), f"{a * a} < {n} < {(a + 1) ** 2}.")
def g_tam_sayi(R):
    a, b = sorted(R.sample(range(2, 120), 2))
    if b - a < 20: raise Atla
    lo = int(a ** .5) + (0 if int(a ** .5) ** 2 == a else 1); hi = int(b ** .5); v = hi - lo + 1
    if v < 2: raise Atla
    return q(f"{kok(a)} ile {kok(b)} arasında (sınırlar dahil) kaç tane tam sayı vardır?", str(v), sec(R, str(v), yakin(R, v, 3)), f"{lo} ile {hi} arasındaki tam sayılar: {v} tane.")
NE3 = [("Gerçek sayılar, rasyonel ve irrasyonel sayıların birleşimidir.", True, ""), ("√2 bir rasyonel sayıdır.", False, "irrasyoneldir"), ("π irrasyonel bir sayıdır.", True, ""),
       ("Devirli ondalık sayılar irrasyoneldir.", False, "rasyoneldir, kesre çevrilebilir"), ("Her tam sayı bir rasyonel sayıdır.", True, ""), ("√0,04 = 0,2'dir.", True, ""),
       ("√0,9 = 0,3'tür.", False, "0,3² = 0,09'dur"), ("İrrasyonel sayılar sayı doğrusunda gösterilemez.", False, "gösterilebilir"), ("√(9/16) = 3/4'tür.", True, ""), ("Her doğal sayının karekökü rasyoneldir.", False, "√2 rasyonel değildir")]
K[3] = {
 'kolay': uret([g_ond, g_kesir, g_irr, dogru_s(NE3, DS("Gerçek sayılar"))], 15, tavan=5),
 'zor': uret([g_ras, g_sayi, g_ond, g_irr, dogru_s(NE3, YS("Gerçek sayılar"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("√0,49 + √0,0009 − √(1/4) işleminin sonucu kaçtır?", "0,23", ["0,73", "0,25", "0,2"], "0,7 + 0,03 − 0,5 = 0,23.")]) + [g_tam_sayi, g_sayi, g_kesir, g_ras, oncul_s(NE3, 4)], 15, tavan=4),
}
NEU = NE1 + NE2 + NE3
U = {
 'kolay': uret([t_kok, t_tamkare, k_ayir, k_icine, g_ond, g_kesir, t_alan], 20, tavan=3),
 'zor': uret([t_arasi, t_kucuk, k_topla, k_carp, k_bol, g_sayi, dogru_s(NEU, YS("Kareköklü ifadeler"), yanlis=True)], 20, tavan=3),
 'cokzor': uret([k_ks, k_carpim_tam, g_tam_sayi, t_say, t_yakin, k_carp, oncul_s(NEU, 4)], 20, tavan=3),
}
