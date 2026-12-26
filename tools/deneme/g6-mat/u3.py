# 6. sınıf Matematik · 3. ünite: Sayılar ve Nicelikler (2)
# K1 Ondalık gösterim · K2 Kesir-bölme · K3 Kesir, ondalık, yüzde problemleri · K4 Uzunluk ölçme
K = {}
def od(n, b=3): return ond(n / 10 ** b, b)  # tam sayı (binde birlik) → "12,345"
BAS = {1: "onda birler", 2: "yüzde birler", 3: "binde birler"}
BD = {1: 0.1, 2: 0.01, 3: 0.001}
def tamk(a, b):
    t, k = divmod(a, b)
    return f"{t} {kes(k // gcd(k, b), b // gcd(k, b))}" if k and t else kesF(Fr(a, b))

# ---------------- K1 Ondalık gösterim ----------------
def k1_bas_adi(R):
    while True:
        x = R.randint(1000, 99999); s = od(x)
        if len(set(s.split(',')[1])) == 3 and not set(s.split(',')[1]) & set(s.split(',')[0]): break
    i = R.randint(1, 3); r = s.split(',')[1][i - 1]
    return q(f"{s} sayısında {r} rakamı hangi basamaktadır?", BAS[i], [v for k, v in BAS.items() if k != i] + ["birler"], f"Virgülden sonraki basamaklar sırasıyla onda birler, yüzde birler, binde birlerdir. {r} {i}. sırada.")
def k1_bd(R):
    while True:
        x = R.randint(1000, 99999); s = od(x); f = s.split(',')[1]
        if len(set(f)) == 3 and '0' not in f and not set(f) & set(s.split(',')[0]): break
    i = R.randint(1, 3); r = int(f[i - 1]); v = ond(r * BD[i], 3)
    return q(f"{s} sayısındaki {r} rakamının basamak değeri kaçtır?", v, sec(R, v, [ond(r * BD[j], 3) for j in (1, 2, 3) if j != i] + [str(r), str(r * 10)]), f"{r} {BAS[i]} basamağında: {r} × {ond(BD[i], 3)} = {v}.")
def k1_cozumle(R):
    a, b, c, d = R.randint(1, 9), R.randint(0, 9), R.randint(1, 9), R.randint(1, 9); x = a * 1000 + b * 100 + c * 10 + d
    s = od(x, 2)
    return q(f"{a} × 10 + {b} × 1 + {c} × 0,1 + {d} × 0,01 biçiminde çözümlenen sayı hangisidir?", s, sec(R, s, [od(x, 3), od(x, 1), od(a * 1000 + b * 100 + d * 10 + c, 2), f"{a}{b},{d}{c}", f"{a},{b}{c}{d}"]), f"{a}{b} tam, {c} onda bir, {d} yüzde bir → {s}.")
def k1_buyuk(R):
    d = [R.randint(1, 9) for _ in range(3)]; a, b = d[0], d[1]
    xs = [a * 100 + b * 10, a * 100 + b, a * 10 + b * 1, b * 100 + a * 10 + d[2]]
    xs = list(dict.fromkeys(xs))
    if len(xs) < 4: raise Atla
    m = max(xs); ss = [od(x, 3) for x in xs]
    return q("Aşağıdaki ondalık gösterimlerden hangisi en büyüktür?", od(m, 3), [s for s in ss if s != od(m, 3)], f"Önce tam kısım, sonra onda birler, yüzde birler basamakları karşılaştırılır. En büyük {od(m, 3)}.")
def k1_yuvarla(R):
    x = R.randint(1001, 99999); i = R.choice([1, 2]); kat = 10 ** (3 - i)
    y = (x + kat // 2) // kat * kat; s = od(y, 3)
    return q(f"{od(x)} sayısı {BAS[i]} basamağına yuvarlandığında hangi sayı elde edilir?", s, sec(R, s, [od(x // kat * kat, 3), od(y + kat, 3), od(x // 1000 * 1000, 3), od(y - kat, 3) if y > kat else od(y + 2 * kat, 3)]),
             f"Bir sağdaki rakama bakılır: 5 ya da büyükse artırılır, küçükse aynı kalır → {s}.")
def k1_okunus(R):
    t = R.randint(2, 30); f = R.choice([(R.randint(1, 9), 2, "yüzde"), (R.randint(1, 9), 3, "binde"), (R.randint(11, 99), 3, "binde"), (R.randint(1, 9), 1, "onda")])
    n, b, ad = f; s = f"{t},{str(n).zfill(b)}"
    yok = {"onda": ["yüzde", "binde"], "yüzde": ["onda", "binde"], "binde": ["onda", "yüzde"]}
    return q(f"“{t} tam {ad} {n}” biçiminde okunan sayı hangisidir?", s, sec(R, s, [f"{t},{str(n).zfill(bb)}" for bb in (1, 2, 3, 4) if bb != b and len(str(n)) <= bb] + [f"{n},{t}", f"{t}{n}"]),
             f"“{ad}” son rakamın basamağını gösterir: {s}.")
def k1_bin(R):
    n = R.randint(1, 999); b = R.choice([10, 100, 1000]); s = ond(n / b, 3)
    if n % 10 == 0: raise Atla
    return q(f"{kes(n, b)} kesrinin ondalık gösterimi hangisidir?", s, sec(R, s, [ond(n / (b * 10), 4), ond(n / (b / 10), 3), f"{n},{b}", str(n)]), f"Paydadaki sıfır sayısı kadar virgülden sonra basamak olur: {s}.")
def k1_fark(R):
    while True:
        x = R.randint(10000, 99999); s = od(x)
        rs = [c for c in s if c.isdigit()]
        cand = [c for c in set(rs) if rs.count(c) == 2]
        if cand: break
    r = cand[0]; pos = [i for i, c in enumerate(s.replace(',', '')) if c == r]
    # basamak değerleri: soldan 5 basamak → onlar, birler, onda, yüzde, binde
    deg = [10, 1, 0.1, 0.01, 0.001]; v = [int(r) * deg[p] for p in pos]; f = abs(v[0] - v[1])
    fs = ond(f, 3)
    return q(f"{s} sayısında bulunan iki {r} rakamının basamak değerleri arasındaki fark kaçtır?", fs, sec(R, fs, [ond(v[0] + v[1], 3), "0", ond(f * 10, 3), ond(f / 10, 4), r]),
             f"Basamak değerleri {ond(v[0], 3)} ve {ond(v[1], 3)}; fark {fs}.")
K1_K = L([("Ondalık gösterimde virgülden sonraki ilk basamağın adı nedir?", "Onda birler", ["Yüzde birler", "Onlar", "Binde birler"], "Virgülden sonra onda birler, yüzde birler, binde birler gelir."),
          ("0,7 ile 0,70 için hangisi doğrudur?", "Eşittirler.", ["0,70 daha büyüktür.", "0,7 daha büyüktür.", "Karşılaştırılamaz."], "Ondalık kısmın sonuna eklenen sıfır değeri değiştirmez.")])
K1_C = L([("Hangisi 3,5 ile 3,6 arasında bir sayı değildir?", "3,06", ["3,55", "3,51", "3,599"], "3,06 < 3,5 olduğundan aralıkta değildir."),
          ("0,1 ile 0,2 arasında kaç tane ondalık gösterim vardır?", "Sonsuz tane", ["Hiç", "9 tane", "10 tane"], "Araya her zaman bir basamak daha eklenerek yeni sayı yazılabilir.")])
K[1] = {
 'kolay': uret(K1_K + [k1_bas_adi, k1_bd, k1_bin, k1_okunus], 15, tavan=4),
 'zor': uret([k1_cozumle, k1_yuvarla, k1_buyuk, k1_bd, k1_okunus, k1_bin], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_fark, k1_yuvarla, k1_buyuk, k1_cozumle], 15, tavan=4),
}

# ---------------- K2 Kesir ve bölme ----------------
def k2_kesir(R):
    a, b = R.randint(2, 15), R.randint(2, 15)
    if gcd(a, b) != 1: raise Atla
    return q(f"{a} ÷ {b} bölme işleminin kesir gösterimi hangisidir?", kes(a, b), sec(R, kes(a, b), [kes(b, a), kes(a, a + b), kes(a + 1, b), kes(a, b + 1)]), f"a ÷ b = {kes('a', 'b')} → {a} ÷ {b} = {kes(a, b)}.")
def k2_pay(R):
    a, b = R.randint(2, 9), R.randint(3, 12)
    if gcd(a, b) != 1 or a == b: raise Atla
    return q(f"{a} pizza {b} kişi arasında eşit olarak paylaştırılıyor. Kişi başına kaç pizza düşer?", tamk(a, b), sec(R, tamk(a, b), [kesF(Fr(b, a)) if b % a else kes(b + 1, a), kes(1, b), kes(a, a + b), kes(1, a), kes(a + 1, b)]), f"{a} ÷ {b} = {kes(a, b)}" + (f" = {tamk(a, b)}" if a > b else "") + " pizza.")
def k2_ond(R):
    b = R.choice([2, 4, 5, 8, 20, 25, 50]); a = R.randint(1, 3 * b)
    if a % b == 0 or gcd(a, b) != 1: raise Atla
    s = ond(a / b, 3)
    return q(f"{kes(a, b)} kesrinin ondalık gösterimi hangisidir?", s, sec(R, s, [ond(b / a, 3), f"{a},{b}", ond(a / b * 10, 3), ond(a / b / 10, 4), ond(a / b + 0.1, 3)]), f"Pay paydaya bölünür: {a} ÷ {b} = {s}.")
def k2_kurdele(R):
    a, b = R.randint(2, 9), R.choice([4, 5, 8, 10, 20, 25])
    if gcd(a, b) != 1: raise Atla
    s = ond(a / b, 3)
    return q(f"{a} m uzunluğundaki bir kurdele {b} eşit parçaya kesiliyor. Bir parça kaç metredir?", s, sec(R, s, [ond(b / a, 3), ond(a / b * 10, 3), ond(a / b / 10, 4), ond(a * b / 100, 3), str(b - a) if b > a else str(a + b)]), f"{a} ÷ {b} = {kes(a, b)} = {s} m.")
def k2_tamli(R):
    b = R.randint(3, 9); t = R.randint(1, 6); k = R.randint(1, b - 1)
    if gcd(k, b) != 1: raise Atla
    a = t * b + k
    return q(f"{a} ÷ {b} işleminin sonucu tam sayılı kesir olarak hangisidir?", f"{t} {kes(k, b)}", sec(R, f"{t} {kes(k, b)}", [f"{k} {kes(t, b)}", f"{t + 1} {kes(k, b)}", f"{t} {kes(b - k, b)}", f"{t - 1 if t > 1 else t + 2} {kes(k, b)}"]),
             f"{a} ÷ {b}: bölüm {t}, kalan {k} → {t} {kes(k, b)}.")
def k2_arasi(R):
    a, b = R.randint(20, 99), R.randint(3, 12)
    if a % b == 0: raise Atla
    t = a // b
    return q(f"{kes(a, b)} kesri hangi iki ardışık doğal sayı arasındadır?", f"{t} ile {t + 1}", sec(R, f"{t} ile {t + 1}", [f"{t - 1} ile {t}", f"{t + 1} ile {t + 2}", f"{b} ile {b + 1}", f"{t + 2} ile {t + 3}"]), f"{a} ÷ {b} = {t}, kalan {a % b}; değer {t} ile {t + 1} arasındadır.")
def k2_ters(R):
    b = R.randint(3, 12); x = R.randint(2, 9); a = b * x + R.randint(1, b - 1)
    k = a - b * x
    return q(f"Bir bölme işleminde bölen {b}, bölüm {x} ve kalan {k} ise bu işlemin kesir gösterimi olan {kes('A', b)} kesrinde A kaçtır?", str(a), sec(R, str(a), [b * x, b * x - k, a + b, b + x + k, a - 1]), f"Bölünen = bölen × bölüm + kalan = {b} × {x} + {k} = {a}.")
def k2_karsilastir(R):
    p = [(R.randint(1, 9), R.choice([2, 4, 5, 8, 10])) for _ in range(4)]
    v = [Fr(a, b) for a, b in p]
    if len(set(v)) < 4: raise Atla
    i = v.index(max(v)); ss = [f"{a} ÷ {b}" for a, b in p]
    return q("Aşağıdaki bölme işlemlerinden hangisinin sonucu en büyüktür?", ss[i], [s for j, s in enumerate(ss) if j != i], f"Sonuçlar: {', '.join(f'{s} = {ond(float(x), 3)}' for s, x in zip(ss, v))}. En büyük {ss[i]}.")
K2_K = L([("Her kesir, payın paydaya bölümü olarak düşünülebilir. Buna göre {{3/5}} hangi işlemin sonucudur?", "3 ÷ 5", ["5 ÷ 3", "3 × 5", "5 − 3"], "Kesir çizgisi bölme anlamı taşır."),
          ("Payı paydasından büyük olan kesirler 1'e göre nasıldır?", "1'den büyüktür.", ["1'den küçüktür.", "1'e eşittir.", "0'dır."], "Örneğin 7/4 = 1 3/4.")])
K2_C = L([("Bir bölme işleminde kalan, bölenden büyük olabilir mi?", "Hayır, kalan her zaman bölenden küçüktür.", ["Evet, her zaman.", "Bazen.", "Yalnızca bölüm 0 ise."], "Kalan bölenden büyük ya da eşitse bölüm bir artırılabilir.")])
K[2] = {
 'kolay': uret(K2_K + [k2_kesir, k2_pay, k2_ond, k2_tamli], 15, tavan=4),
 'zor': uret([k2_kurdele, k2_arasi, k2_tamli, k2_ond, k2_pay, k2_karsilastir], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_ters, k2_karsilastir, k2_arasi, k2_kurdele, k2_ond], 15, tavan=4),
}

# ---------------- K3 Kesir, ondalık, yüzde ----------------
def k3_yuzde(R):
    p = R.choice([10, 20, 25, 30, 40, 50, 60, 75, 15, 5]); n = R.choice(range(40, 1001, 20)); x = p * n / 100
    if x != int(x): raise Atla
    x = int(x)
    return q(f"{sayi(n)} sayısının %{p}'{'i' if p in (5,) else ''}".replace("'", "") + f"{sayi(n)} sayısının %{p} kadarı kaçtır?", str(x), sec(R, x, [n - x, x + 10, x * 2, n // p if p else 1, x - 5]), f"{sayi(n)} × {p}/100 = {x}.")
def k3_kesir(R):
    b = R.randint(3, 9); a = R.randint(1, b - 1); n = b * R.randint(3, 15)
    if gcd(a, b) != 1: raise Atla
    x = n // b * a
    return q(f"{n} sayısının {kes(a, b)} kadarı kaçtır?", str(x), sec(R, x, [n // b, n - x, x + a, n // a if n % a == 0 else x + b, x * 2]), f"{n} ÷ {b} = {n // b}; {n // b} × {a} = {x}.")
def k3_topla(R):
    a, b = R.randint(101, 999), R.randint(11, 999); s = ond((a * 10 + b) / 100, 2) if False else None
    x, y = a / 100, b / 10
    return q(f"{ond(x, 2)} + {ond(y, 1)} işleminin sonucu kaçtır?", ond(x + y, 2), sec(R, ond(x + y, 2), [ond(x + y / 10, 3), ond(x / 10 + y, 3), ond(x + y + 1, 2), ond(x + y - 0.1, 2), ond(a + b / 100, 2)]), f"Virgüller alt alta gelecek biçimde toplanır: {ond(x + y, 2)}.")
def k3_cikar(R):
    a, b = R.randint(500, 999), R.randint(11, 399); x, y = a / 100, b / 100
    return q(f"{ond(x, 2)} − {ond(y, 2)} işleminin sonucu kaçtır?", ond(x - y, 2), sec(R, ond(x - y, 2), [ond(x + y, 2), ond(x - y + 0.1, 2), ond(x - y - 1, 2), ond(x - y / 10, 3), ond((a - b) / 10, 1)]), f"Virgüller alt alta gelecek biçimde çıkarılır: {ond(x - y, 2)}.")
def k3_indirim(R):
    n = R.choice(range(100, 2001, 50)); p = R.choice([10, 15, 20, 25, 30, 40]); x = n * p // 100
    if n * p % 100: raise Atla
    return q(f"Etiket fiyatı {sayi(n)} TL olan bir ürüne %{p} indirim yapılıyor. Ürünün indirimli fiyatı kaç TL'dir?", sayi(n - x), sec(R, sayi(n - x), [sayi(x), sayi(n + x), sayi(n - p), sayi(n - x + 10), sayi(n - 2 * x)]), f"İndirim {sayi(n)} × %{p} = {x} TL; {sayi(n)} − {x} = {sayi(n - x)} TL.")
def k3_karsilastir(R):
    p = R.choice([30, 35, 40, 45, 55, 60, 65, 70]); fr = R.choice([Fr(3, 8), Fr(5, 8), Fr(2, 5), Fr(3, 4), Fr(1, 4), Fr(7, 10)]); d = R.choice([0.32, 0.48, 0.58, 0.66, 0.72, 0.38])
    vs = {f"%{p}": p / 100, kesF(fr): float(fr), ond(d, 2): d}
    if len(set(vs.values())) < 3: raise Atla
    m = max(vs, key=vs.get)
    return q(f"%{p}, {kesF(fr)} ve {ond(d, 2)} sayılarından en büyüğü hangisidir?", m, [k for k in vs if k != m] + ["Üçü eşittir."], f"Hepsi ondalık gösterime çevrilir: {', '.join(f'{k} = {ond(v, 3)}' for k, v in vs.items())}.")
def k3_kalan(R):
    n = R.choice(range(4000, 20001, 400)); a = R.choice([Fr(1, 4), Fr(1, 5), Fr(1, 8), Fr(1, 10)]); p = R.choice([10, 20, 25, 30])
    x = n * a; y = n * p / 100
    if x.denominator != 1 or y != int(y): raise Atla
    k = n - int(x) - int(y)
    return q(f"Aylık geliri {sayi(n)} TL olan bir aile, gelirinin {kesF(a)} kadarını kiraya, %{p} kadarını mutfak masrafına ayırıyor. Geriye kaç TL kalır?",
             sayi(k), sec(R, sayi(k), [sayi(int(x) + int(y)), sayi(n - int(x)), sayi(n - int(y)), sayi(k + 100), sayi(k - 200)]), f"Kira {sayi(int(x))} TL, mutfak {sayi(int(y))} TL; kalan {sayi(n)} − {sayi(int(x))} − {sayi(int(y))} = {sayi(k)} TL.")
def k3_carp(R):
    a, b = R.randint(11, 99), R.randint(2, 9); x = a / 10 * b / 10
    return q(f"{ond(a / 10, 1)} × {ond(b / 10, 1)} işleminin sonucu kaçtır?", ond(x, 2), sec(R, ond(x, 2), [ond(x * 10, 2), ond(x / 10, 3), ond(a * b, 0), ond(a / 10 + b / 10, 2), ond(x + 0.1, 2)]), f"{a} × {b} = {a * b}; çarpanlarda toplam 2 ondalık basamak var → {ond(x, 2)}.")
def k3_yuzde_ters(R):
    p = R.choice([10, 20, 25, 40, 50]); n = R.choice(range(40, 801, 20)); x = n * p // 100
    if n * p % 100: raise Atla
    return q(f"Bir okulda öğrencilerin %{p} kadarı satranç kulübündedir. Satranç kulübünde {x} öğrenci varsa okulda toplam kaç öğrenci vardır?",
             str(n), sec(R, n, [x * p, n - x, n + x, x * 2, n // 2 if n % 2 == 0 else n + 10]), f"%{p} → {x} ise %100 → {x} × 100 ÷ {p} = {n}.")
K3_K = L([("%50 hangi kesre eşittir?", "{{1/2}}", ["{{1/5}}", "{{5/10}}'un iki katı", "{{1/50}}"], "50/100 = 1/2."),
          ("0,25 sayısının yüzde olarak gösterimi hangisidir?", "%25", ["%2,5", "%0,25", "%250"], "0,25 = 25/100 = %25.")])
K3_C = L([("Bir ürünün fiyatı önce %10 artırılıp sonra %10 indirilirse son fiyat ilk fiyata göre nasıl olur?", "İlk fiyattan %1 daha düşüktür.", ["İlk fiyata eşittir.", "İlk fiyattan %1 daha yüksektir.", "İlk fiyattan %10 daha düşüktür."], "100 → 110 → 110 × 0,9 = 99.")])
K[3] = {
 'kolay': uret(K3_K + [k3_yuzde, k3_kesir, k3_topla, k3_cikar], 15, tavan=4),
 'zor': uret([k3_indirim, k3_karsilastir, k3_carp, k3_yuzde, k3_kesir, k3_cikar], 15, tavan=3),
 'cokzor': uret(K3_C + [k3_kalan, k3_yuzde_ters, k3_karsilastir, k3_indirim, k3_carp], 15, tavan=4),
}

# ---------------- K4 Uzunluk ölçme ----------------
BR = {"km": 1000000, "hm": 100000, "dam": 10000, "m": 1000, "dm": 100, "cm": 10, "mm": 1}
def cev(x_mm, br): return ond(x_mm / BR[br], 4)
def k4_donustur(R):
    a, b = R.sample(["km", "m", "cm", "mm", "dm"], 2)
    x = R.randint(2, 99) * BR[min(a, b, key=lambda k: BR[k])] * R.choice([1, 5, 12, 25])
    if x / BR[a] > 99999 or x / BR[b] > 999999: raise Atla
    s = cev(x, b)
    return q(f"{cev(x, a)} {a} kaç {b} eder?", s, sec(R, s, [cev(x * 10, b), cev(x // 10 if x % 10 == 0 else x * 100, b), cev(x * 100, b), cev(x, a)]), f"Birimler arasında 10'ar kat ilişki vardır: {cev(x, a)} {a} = {s} {b}.")
def k4_topla(R):
    km = R.randint(1, 9) * 1000 + R.choice([0, 200, 500, 750]); m = R.randint(120, 950)
    return q(f"{ond(km / 1000, 3)} km + {m} m toplamı kaç metredir?", sayi(km + m), sec(R, sayi(km + m), [sayi(km // 1000 + m), sayi(km * 10 + m), sayi(km + m * 10), sayi(km - m), sayi(km + m + 100)]), f"{ond(km / 1000, 3)} km = {sayi(km)} m; {sayi(km)} + {m} = {sayi(km + m)} m.")
def k4_tur(R):
    p = R.choice([200, 250, 400, 500, 800]); n = R.randint(4, 25); t = p * n
    return q(f"Bir koşucu {p} m uzunluğundaki pistte {n} tur atıyor. Koşucu toplam kaç km koşmuştur?", ond(t / 1000, 3), sec(R, ond(t / 1000, 3), [ond(t / 100, 3), ond(t / 10000, 4), sayi(t), ond(t / 1000 + 1, 3), ond(p * (n - 1) / 1000, 3)]), f"{p} × {n} = {sayi(t)} m = {ond(t / 1000, 3)} km.")
def k4_en_uzun(R):
    vs = [(R.randint(1, 9) * 100 + R.randint(0, 99), "cm"), (R.randint(10, 99) * 100, "mm"), (R.randint(1, 9) * 1000 + R.randint(0, 999), "m"), (R.randint(1, 9) * 100, "dm")]
    mm = [v * BR[b] for v, b in [(vs[0][0], "cm"), (vs[1][0], "mm"), (vs[2][0] / 1000, "km"), (vs[3][0], "dm")]]
    ss = [f"{vs[0][0]} cm", f"{sayi(vs[1][0])} mm", f"{ond(vs[2][0] / 1000, 3)} km", f"{vs[3][0]} dm"]
    if len(set(mm)) < 4: raise Atla
    i = mm.index(max(mm))
    return q("Aşağıdaki uzunluklardan hangisi en uzundur?", ss[i], [s for j, s in enumerate(ss) if j != i], f"Hepsi metreye çevrilir: {', '.join(f'{s} = {ond(v / 1000, 3)} m' for s, v in zip(ss, mm))}.")
def k4_fark(R):
    a = R.randint(2, 9) * 100 + R.randint(10, 99); b = R.randint(100, a - 50)
    return q(f"{ond(a / 100, 2)} m uzunluğundaki bir tahtadan {b} cm kesiliyor. Geriye kaç cm tahta kalır?", str(a - b), sec(R, a - b, [a + b, a - b + 10, a - b - 10, a * 10 - b, abs(a // 100 - b)]), f"{ond(a / 100, 2)} m = {a} cm; {a} − {b} = {a - b} cm.")
def k4_adim(R):
    a = R.randint(45, 80); n = R.choice(range(200, 2001, 100)); t = a * n
    return q(f"Adım uzunluğu {a} cm olan bir öğrenci evinden okuluna {sayi(n)} adımda gidiyor. Ev ile okul arası kaç metredir?", ond(t / 100, 2), sec(R, ond(t / 100, 2), [ond(t / 10, 1), ond(t / 1000, 3), sayi(t), ond(t / 100 + a, 2), ond(t / 100 * 2, 2)]), f"{a} × {sayi(n)} = {sayi(t)} cm = {ond(t / 100, 2)} m.")
def k4_karma(R):
    km, m, cm = R.randint(1, 5), R.randint(10, 900), R.randint(10, 90)
    t = km * 100000 + m * 100 + cm
    return q(f"{km} km {m} m {cm} cm kaç cm eder?", sayi(t), sec(R, sayi(t), [sayi(km * 1000 + m + cm), sayi(km * 10000 + m * 100 + cm), sayi(km * 100000 + m * 10 + cm), sayi(t + 1000), sayi(km * 100000 + m + cm)]), f"{km} km = {sayi(km * 100000)} cm, {m} m = {sayi(m * 100)} cm; toplam {sayi(t)} cm.")
def k4_parca(R):
    t = R.randint(2, 9) * 100 + R.choice([0, 50]); p = R.choice([15, 20, 25, 30, 40, 45, 50]); n = t // p; r = t - n * p
    return q(f"{ond(t / 100, 2)} m uzunluğundaki bir ipten her biri {p} cm olan parçalar kesiliyor. En çok kaç parça kesilir ve geriye kaç cm ip kalır?",
             f"{n} parça, {r} cm", sec(R, f"{n} parça, {r} cm", [f"{n + 1} parça, {abs(r - p)} cm", f"{n - 1} parça, {r + p} cm", f"{t // 10} parça, 0 cm", f"{n} parça, {r + 5} cm"]), f"{ond(t / 100, 2)} m = {t} cm; {t} ÷ {p} = {n}, kalan {r}.")
K4_K = L([("1 metre kaç santimetredir?", "100", ["10", "1 000", "10 000"], "1 m = 100 cm."),
          ("Uzunluk ölçme birimlerinde bir birim, bir küçüğünün kaç katıdır?", "10 katı", ["100 katı", "1 000 katı", "2 katı"], "km, hm, dam, m, dm, cm, mm arasında 10'ar kat vardır.")])
K4_C = L([("Bir haritada 1 cm, gerçekte 5 km'yi gösteriyor. Haritada 3,4 cm olan iki şehir arası gerçekte kaç km'dir?", "17", ["15", "8,4", "170"], "3,4 × 5 = 17 km.")])
K[4] = {
 'kolay': uret(K4_K + [k4_donustur, k4_topla, k4_fark], 15, tavan=5),
 'zor': uret([k4_tur, k4_en_uzun, k4_adim, k4_donustur, k4_topla, k4_fark], 15, tavan=3),
 'cokzor': uret(K4_C + [k4_karma, k4_parca, k4_en_uzun, k4_adim, k4_tur], 15, tavan=4),
}

U = {
 'kolay': uret([k1_bas_adi, k1_bd, k1_bin, k2_kesir, k2_pay, k2_ond, k3_yuzde, k3_kesir, k3_topla, k4_donustur, k4_topla], 20, tavan=2),
 'zor': uret([k1_cozumle, k1_yuvarla, k2_kurdele, k2_arasi, k2_tamli, k3_indirim, k3_carp, k3_cikar, k4_tur, k4_adim, k4_fark], 20, tavan=2),
 'cokzor': uret([k1_fark, k1_buyuk, k2_ters, k2_karsilastir, k3_kalan, k3_yuzde_ters, k3_karsilastir, k4_karma, k4_parca, k4_en_uzun], 20, tavan=2),
}
