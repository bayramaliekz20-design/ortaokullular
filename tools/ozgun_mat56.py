"""5. ve 6. sınıf özgün matematik soru kalıpları. yaz_ozgun_mat.py tarafından exec ile yüklenir
(oradaki yardımcıları kullanır: soru, sayisal, ks, ds, ts, us, ek, bars, tablo, konu, Atla, ISIM, Fr, math)."""

G5, G6 = {}, {}

def bs(n):
    """Binlik ayraçlı doğal sayı (MEB yazımı: 4 805 362)."""
    s = f'{abs(n):,}'.replace(',', '\u00a0')
    return ('−' if n < 0 else '') + s

def bsay(d, *aday):
    xs = list(aday) + [d + k for k in (1, -1, 2, -2, 10, -10)]
    return [bs(x) for x in xs if x >= 0]

def dsay(d, *aday):
    """Ondalık cevaplı sorular için çeldiriciler (Fraction değerler)."""
    xs = list(aday) + [d + Fr(k, 10) for k in (1, -1, 2)] + [d * 10, d / 10]
    return [ds(x) for x in xs if x >= 0]

def tamli(x):
    """Bileşik kesri tam sayılı kesir olarak yaz: 3{{2/5}}."""
    x = Fr(x)
    t, k = divmod(x.numerator, x.denominator)
    if k == 0: return str(t)
    return (str(t) if t else '') + ks(Fr(k, x.denominator))

NAD = {3: 'üçgen', 4: 'dörtgen', 5: 'beşgen', 6: 'altıgen', 7: 'yedigen', 8: 'sekizgen', 9: 'dokuzgen', 10: 'ongen'}
MEYVE = ['elma', 'muz', 'çilek', 'kiraz', 'portakal', 'karpuz']
SPOR = ['futbol', 'voleybol', 'basketbol', 'yüzme', 'satranç', 'tenis']
RENK = ['kırmızı', 'mavi', 'yeşil', 'sarı', 'beyaz', 'mor']
OL = ['İmkânsız', 'Az olasılıklı', 'Eşit olasılıklı (yarı yarıya)', 'Çok olasılıklı', 'Kesin']

def soru56(r, s, dogru, yanlis, c):
    """5-6. sınıf: sayısal cevaplar da binlik ayraçla yazılır (çeldiricilerle aynı biçim)."""
    return soru(r, s, bs(dogru) if isinstance(dogru, int) else dogru, yanlis, c)

def secenek_metin(r, dogru, havuz):
    return [h for h in havuz if h != dogru]

# ================================================================ 5. SINIF
@konu(G5, 'Temel geometrik kavramlar ve çizimler')
def _(r):
    a, b = r.randint(2, 18), r.randint(2, 18)
    if r.random() < .5:
        return soru56(r, f"A, B ve C noktaları bu sırayla bir doğru üzerindedir. |AB| = {a} cm ve |BC| = {b} cm ise |AC| kaç cm'dir?",
                    a + b, bsay(a + b, abs(a - b), a * b, 2 * (a + b)), f"B noktası A ile C'nin arasındadır, bu yüzden |AC| = |AB| + |BC| = {a} + {b} = {a + b} cm.")
    return soru56(r, f"A, B ve C noktaları bu sırayla bir doğru üzerindedir. |AC| = {a + b} cm ve |AB| = {a} cm ise |BC| kaç cm'dir?",
                b, bsay(b, a + b + a, a, a + b), f"|BC| = |AC| − |AB| = {a + b} − {a} = {b} cm.")
@konu(G5, 'Temel geometrik kavramlar ve çizimler')
def _(r):
    n = r.randint(3, 7); harf = 'ABCDEFG'[:n]; d = n * (n - 1) // 2
    return soru56(r, f"Bir doğru üzerinde sırasıyla {', '.join(harf)} noktaları vardır. Uç noktaları bu noktalardan seçilen kaç farklı doğru parçası vardır?",
                d, bsay(d, n - 1, n, n * (n - 1)), f"Her nokta kendinden sonra gelen noktalarla doğru parçası oluşturur: {' + '.join(str(i) for i in range(n - 1, 0, -1))} = {d}.")
@konu(G5, 'Temel geometrik kavramlar ve çizimler')
def _(r):
    t = r.choice([('İki ucu da belirli olan, iki nokta arasındaki düz çizgi', 'Doğru parçası'),
                  ('Bir ucu belli olan, diğer yönde sınırsız uzayan düz çizgi', 'Işın'),
                  ('İki yönde de sınırsız uzayan düz çizgi', 'Doğru'),
                  ('Boyutu olmayan, bir konumu gösteren işaret', 'Nokta')])
    return soru56(r, f"\"{t[0]}\" tanımı hangi kavrama aittir?", t[1],
                secenek_metin(r, t[1], ['Doğru parçası', 'Işın', 'Doğru', 'Nokta', 'Düzlem']), f"Tanım, {t[1].lower()} kavramını anlatır.")

@konu(G5, 'Açılar ve açı ölçme')
def _(r):
    x = r.choice(list(range(10, 180, 5)) + [90, 90, 180])
    tur = 'Dar açı' if x < 90 else 'Dik açı' if x == 90 else 'Geniş açı' if x < 180 else 'Doğru açı'
    return soru56(r, f"Ölçüsü {x}° olan açı hangi tür açıdır?", tur, secenek_metin(r, tur, ['Dar açı', 'Dik açı', 'Geniş açı', 'Doğru açı', 'Tam açı']),
                "0° ile 90° arası dar, 90° dik, 90° ile 180° arası geniş, 180° doğru açıdır." + f" {x}° → {tur.lower()}.")
@konu(G5, 'Açılar ve açı ölçme')
def _(r):
    h = r.randint(1, 11); a = 30 * min(h, 12 - h)
    return soru56(r, f"Saat tam {h}.00 iken akrep ile yelkovan arasındaki küçük açı kaç derecedir?", a, bsay(a, 30 * h if 30 * h != a else 360 - a, 6 * h, a + 30),
                f"Saat kadranı 12 eş parçadır; iki rakam arası 360° ÷ 12 = 30°. Yelkovan 12'de, akrep {h}'de; aralarında {min(h, 12 - h)} aralık var: {min(h, 12 - h)} · 30° = {a}°.")
@konu(G5, 'Açılar ve açı ölçme')
def _(r):
    x, y = r.randint(15, 80), r.randint(15, 80)
    return soru56(r, f"[OB ışını AOC açısının içindedir. m(AOB) = {x}° ve m(BOC) = {y}° ise m(AOC) kaç derecedir?", x + y, bsay(x + y, abs(x - y), 180 - x - y, 90 - x if 90 > x else x + y + 10),
                f"Komşu açıların ölçüleri toplanır: {x}° + {y}° = {x + y}°.")

@konu(G5, 'Doğruların oluşturduğu açılar')
def _(r):
    x = r.randint(10, 80)
    if r.random() < .5:
        return soru56(r, f"Ölçüsü {x}° olan açının tümleri kaç derecedir?", 90 - x, bsay(90 - x, 180 - x, x, 360 - x),
                    f"Ölçüleri toplamı 90° olan iki açı tümlerdir: 90° − {x}° = {90 - x}°.")
    x = r.randint(10, 170)
    return soru56(r, f"Ölçüsü {x}° olan açının bütünleri kaç derecedir?", 180 - x, bsay(180 - x, abs(90 - x), x, 360 - x),
                f"Ölçüleri toplamı 180° olan iki açı bütünlerdir: 180° − {x}° = {180 - x}°.")
@konu(G5, 'Doğruların oluşturduğu açılar')
def _(r):
    x = r.choice([v for v in range(20, 165, 5) if v != 90])
    ne = r.choice(['ters', 'komşu'])
    dog = x if ne == 'ters' else 180 - x
    return soru56(r, f"İki doğru bir noktada kesişerek dört açı oluşturuyor. Bu açılardan biri {x}° ise bu açının {'karşısındaki (ters)' if ne == 'ters' else 'yanındaki (komşu bütünler)'} açı kaç derecedir?",
                dog, bsay(dog, 180 - dog, 90, 360 - x),
                f"Kesişen iki doğruda karşılıklı (ters) açılar eşittir, yan yana açılar bütünlerdir (toplamı 180°). {'Ters açı ' + str(x) + '°' if ne == 'ters' else f'180° − {x}° = {180 - x}°'}.")

@konu(G5, 'Çokgenler')
def _(r):
    n = r.randint(3, 10); a = r.randint(2, 15)
    if r.random() < .5:
        return soru56(r, f"Bir kenarının uzunluğu {a} cm olan düzgün {NAD[n]}in çevre uzunluğu kaç cm'dir?", n * a, bsay(n * a, (n - 1) * a, (n + 1) * a, n + a),
                    f"Düzgün {NAD[n]}in {n} kenarı eşittir: {n} · {a} = {n * a} cm.")
    return soru56(r, f"Çevre uzunluğu {n * a} cm olan düzgün {NAD[n]}in bir kenarı kaç cm'dir?", a, bsay(a, n * a - n, a + n, a * 2),
                f"{n} eş kenar vardır: {n * a} ÷ {n} = {a} cm.")
@konu(G5, 'Çokgenler')
def _(r):
    ns = r.sample(range(3, 9), 3); toplam = sum(ns)
    ne = r.choice(['kenar', 'köşe'])
    return soru56(r, f"Bir {NAD[ns[0]]}, bir {NAD[ns[1]]} ve bir {NAD[ns[2]]}in {ne} sayılarının toplamı kaçtır?", toplam, bsay(toplam, toplam + 3, toplam - 3, 2 * toplam),
                f"Çokgenin kenar sayısı köşe sayısına eşittir: {ns[0]} + {ns[1]} + {ns[2]} = {toplam}.")

@konu(G5, 'Çember ve üçgen inşası')
def _(r):
    rr = r.randint(2, 25)
    if r.random() < .5:
        return soru56(r, f"Yarıçapı {rr} cm olan çemberin çapı kaç cm'dir?", 2 * rr, bsay(2 * rr, rr // 2 if rr % 2 == 0 else rr + 2, rr * rr, 4 * rr),
                    f"Çap, yarıçapın 2 katıdır: 2 · {rr} = {2 * rr} cm.")
    return soru56(r, f"Çapı {2 * rr} cm olan çemberin yarıçapı kaç cm'dir?", rr, bsay(rr, 4 * rr, 2 * rr, rr + 2),
                f"Yarıçap, çapın yarısıdır: {2 * rr} ÷ 2 = {rr} cm.")
@konu(G5, 'Çember ve üçgen inşası')
def _(r):
    tip = r.choice(['eş', 'iki', 'çeşit'])
    if tip == 'eş': a = r.randint(3, 12); k = [a, a, a]; dog = 'Eşkenar üçgen'
    elif tip == 'iki':
        a, b = r.randint(4, 12), r.randint(3, 12)
        if a == b or b >= 2 * a: raise Atla
        k = [a, a, b]; dog = 'İkizkenar üçgen'
    else:
        k = sorted(r.sample(range(3, 13), 3))
        if k[0] + k[1] <= k[2] or k[0] ** 2 + k[1] ** 2 == k[2] ** 2: raise Atla
        dog = 'Çeşitkenar üçgen'
    r.shuffle(k)
    return soru56(r, f"Kenar uzunlukları {k[0]} cm, {k[1]} cm ve {k[2]} cm olan üçgen, kenarlarına göre hangi türdendir?", dog,
                secenek_metin(r, dog, ['Eşkenar üçgen', 'İkizkenar üçgen', 'Çeşitkenar üçgen', 'Bu uzunluklarla üçgen çizilemez']),
                "Üç kenarı eşit olan eşkenar, yalnızca iki kenarı eşit olan ikizkenar, kenarlarının hepsi farklı olan çeşitkenar üçgendir.")
@konu(G5, 'Çember ve üçgen inşası')
def _(r):
    a, b = r.randint(4, 15), r.randint(3, 15)
    if a == b or b >= 2 * a: raise Atla
    P = 2 * a + b
    return soru56(r, f"İkizkenar bir üçgenin eş kenarlarından biri {a} cm, üçüncü kenarı {b} cm'dir. Bu üçgenin çevre uzunluğu kaç cm'dir?", P, bsay(P, a + b, a + 2 * b, 3 * a),
                f"Eş kenarlar {a}'şar cm: {a} + {a} + {b} = {P} cm.")

@konu(G5, 'Çok basamaklı sayılar')
def _(r):
    n = r.randint(1_000_000, 99_999_999); s = str(n)
    poz = [i for i, ch in enumerate(s[:-1]) if ch != '0' and s.count(ch) == 1]
    if not poz: raise Atla
    i = r.choice(poz); dg = int(s[i]); p = len(s) - 1 - i
    dog = dg * 10 ** p
    yan = [bs(dg), bs(dg * 10 ** (p + 1)), bs(dg * 10 ** (p - 1)) if p else bs(dg * 100), bs(10 ** p)]
    return soru56(r, f"{bs(n)} sayısında {dg} rakamının basamak değeri kaçtır?", bs(dog), yan,
                f"{dg} rakamı sağdan {p + 1}. basamakta; basamak değeri {dg} · {bs(10 ** p)} = {bs(dog)}. Sayı değeri ise {dg}{ek(dg, 'dir')}.")
@konu(G5, 'Çok basamaklı sayılar')
def _(r):
    n = r.randint(10_000, 9_999_999)
    b, ad = r.choice([(10, 'onluğa'), (100, 'yüzlüğe'), (1000, 'binliğe')])
    if n % b == 0 or n % b == b // 2: raise Atla
    dog = (n + b // 2) // b * b; alt = n // b * b; ust = alt + b
    yan = [bs(ust if dog == alt else alt), bs(dog + b), bs(dog - b), bs(n // (b // 10) * (b // 10)) if b > 10 else bs(dog + 2 * b)]
    return soru56(r, f"{bs(n)} sayısı en yakın {ad} yuvarlanırsa hangi sayı elde edilir?", bs(dog), yan,
                f"{bs(n)} sayısı {bs(alt)} ile {bs(ust)} arasındadır; {'aşağı' if dog == alt else 'yukarı'} yuvarlanır (yuvarlanan basamağın sağındaki rakama bak): {bs(dog)}.")

@konu(G5, 'Doğal sayılarla işlemler ve problemler')
def _(r):
    a, p, b, q = r.randint(2, 6), r.randint(12, 45), r.randint(2, 5), r.randint(8, 30)
    t = a * p + b * q; para = next(x for x in (100, 200, 500, 1000) if x > t)
    k, m = r.sample(['defterlerden', 'kalemlerden', 'silgilerden', 'cetvellerden', 'dosyalardan', 'boya kutularından'], 2)
    return soru56(r, f"{r.choice(ISIM)} tanesi {p} TL olan {k} {a} tane, tanesi {q} TL olan {m} {b} tane alıyor ve kasaya {para} TL veriyor. Kaç TL para üstü almalıdır?",
                para - t, bsay(para - t, t, para - a * p, para - (p + q)), f"Ödenecek tutar: {a} · {p} + {b} · {q} = {a * p} + {b * q} = {t} TL. Para üstü: {para} − {t} = {para - t} TL.")
@konu(G5, 'Doğal sayılarla işlemler ve problemler')
def _(r):
    k = r.choice([25, 30, 35, 40, 45, 50]); N = r.randint(3 * k, 12 * k)
    if N % k == 0: raise Atla
    dog = N // k + 1
    return soru56(r, f"Bir okuldan {N} öğrenci geziye gidecektir. Her otobüse en fazla {k} öğrenci binebiliyorsa en az kaç otobüs gerekir?", dog, bsay(dog, N // k, N % k, dog + 1),
                f"{N} ÷ {k} = {N // k}, kalan {N % k}. Kalan {N % k} öğrenci için bir otobüs daha gerekir: {N // k} + 1 = {dog}.")
@konu(G5, 'Doğal sayılarla işlemler ve problemler')
def _(r):
    sira, kisi, bos = r.randint(12, 40), r.randint(12, 30), r.randint(5, 60)
    T = sira * kisi
    return soru56(r, f"Bir salonda {sira} sıra, her sırada {kisi} koltuk vardır. Bir gösteride {bos} koltuk boş kaldığına göre kaç kişi gösteriyi izlemiştir?", T - bos,
                bsay(T - bos, T, T + bos, sira + kisi), f"Toplam koltuk: {sira} · {kisi} = {T}. İzleyen: {T} − {bos} = {T - bos}.")

@konu(G5, 'Dikdörtgenin çevre uzunluğu')
def _(r):
    a, b = r.randint(3, 40), r.randint(2, 30)
    if a == b: raise Atla
    return soru56(r, f"Kısa kenarı {min(a, b)} m, uzun kenarı {max(a, b)} m olan dikdörtgen şeklindeki bir bahçenin çevre uzunluğu kaç m'dir?", 2 * (a + b),
                bsay(2 * (a + b), a + b, a * b, 2 * a + b), f"Çevre = 2 · (kısa kenar + uzun kenar) = 2 · ({min(a, b)} + {max(a, b)}) = {2 * (a + b)} m.")
@konu(G5, 'Dikdörtgenin çevre uzunluğu')
def _(r):
    a, b = r.randint(3, 40), r.randint(2, 30)
    if a == b: raise Atla
    P = 2 * (a + b)
    return soru56(r, f"Çevre uzunluğu {P} cm olan bir dikdörtgenin bir kenarı {a} cm'dir. Diğer kenarı kaç cm'dir?", b, bsay(b, P - a, P // 2, P - 2 * a),
                f"İki farklı kenarın toplamı çevrenin yarısıdır: {P} ÷ 2 = {P // 2}. Diğer kenar: {P // 2} − {a} = {b} cm.")
@konu(G5, 'Dikdörtgenin çevre uzunluğu')
def _(r):
    a = r.randint(3, 30)
    return soru56(r, f"Bir kenarı {a} cm olan karenin çevre uzunluğu kaç cm'dir?", 4 * a, bsay(4 * a, 2 * a, a * a, a + 4),
                f"Karenin dört kenarı eşittir: 4 · {a} = {4 * a} cm.")

@konu(G5, 'Alan ve dikdörtgenin alanı')
def _(r):
    a, b = r.randint(3, 25), r.randint(2, 20)
    if a == b: raise Atla
    return soru56(r, f"Kenar uzunlukları {a} cm ve {b} cm olan dikdörtgenin alanı kaç cm²'dir?", a * b, bsay(a * b, 2 * (a + b), a + b, a * b + a),
                f"Dikdörtgenin alanı = kısa kenar · uzun kenar = {a} · {b} = {a * b} cm².")
@konu(G5, 'Alan ve dikdörtgenin alanı')
def _(r):
    a, b = r.randint(3, 25), r.randint(2, 20)
    if a == b: raise Atla
    return soru56(r, f"Alanı {a * b} m² olan dikdörtgen şeklindeki bir odanın bir kenarı {a} m'dir. Diğer kenarı kaç m'dir?", b, bsay(b, a * b - a, a, 2 * b),
                f"Alan = kenar · kenar ⇒ diğer kenar = {a * b} ÷ {a} = {b} m.")
@konu(G5, 'Alan ve dikdörtgenin alanı')
def _(r):
    a = r.randint(2, 20)
    return soru56(r, f"Çevre uzunluğu {4 * a} cm olan karenin alanı kaç cm²'dir?", a * a, bsay(a * a, 4 * a, 2 * a, 16 * a),
                f"Bir kenar: {4 * a} ÷ 4 = {a} cm. Alan: {a} · {a} = {a * a} cm².")

@konu(G5, 'Çevre ve alan problemleri')
def _(r):
    a, b, f = r.randint(5, 30), r.randint(4, 25), r.randint(3, 15)
    if a == b: raise Atla
    P = 2 * (a + b)
    return soru56(r, f"Kenarları {a} m ve {b} m olan dikdörtgen şeklindeki bir bahçenin çevresi tel ile çevrilecektir. Telin metresi {f} TL ise kaç TL ödenir?", P * f,
                bsay(P * f, (a + b) * f, a * b * f, P + f), f"Çevre: 2 · ({a} + {b}) = {P} m. Ücret: {P} · {f} = {P * f} TL.")
@konu(G5, 'Çevre ve alan problemleri')
def _(r):
    a, b, f = r.randint(3, 12), r.randint(2, 10), r.randint(20, 90)
    if a == b: raise Atla
    A = a * b
    return soru56(r, f"Kenarları {a} m ve {b} m olan dikdörtgen şeklindeki bir odanın tabanı parke ile kaplanacaktır. Parkenin metrekaresi {f} TL ise kaç TL ödenir?", A * f,
                bsay(A * f, 2 * (a + b) * f, A + f, (a + b) * f), f"Alan: {a} · {b} = {A} m². Ücret: {A} · {f} = {A * f} TL.")
@konu(G5, 'Çevre ve alan problemleri')
def _(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    if a == b: raise Atla
    k = r.randint(2, 4)
    A1, A2 = a * b, a * k * b * k
    return soru56(r, f"Kenarları {a} cm ve {b} cm olan bir dikdörtgenin her iki kenarı {k} katına çıkarılıyor. Yeni dikdörtgenin alanı kaç cm²'dir?", A2,
                bsay(A2, A1 * k, A1 + k, 2 * (a + b) * k), f"Yeni kenarlar {a * k} cm ve {b * k} cm. Alan: {a * k} · {b * k} = {A2} cm² (eski alanın {k * k} katı).")

@konu(G5, 'Kesirler ve gösterimleri')
def _(r):
    b = r.randint(2, 9); t = r.randint(1, 6); k = r.randint(1, b - 1)
    x = Fr(t * b + k, b)
    if x.denominator != b: raise Atla
    if r.random() < .5:
        return soru56(r, f"{t}{ks(Fr(k, b))} tam sayılı kesrinin bileşik kesir gösterimi hangisidir?", ks(x),
                    [f'{{{{{t + k}/{b}}}}}' if t + k != b else f'{{{{{t * b}/{b}}}}}', f'{{{{{t * k + b}/{b}}}}}', f'{{{{{t * b + k}/{t}}}}}', f'{{{{{t * b}/{b}}}}}'],
                    f"Tam kısım paydayla çarpılıp paya eklenir: {t} · {b} + {k} = {t * b + k}. Payda aynı kalır: {ks(x)}.")
    return soru56(r, f"{ks(x)} bileşik kesrinin tam sayılı kesir gösterimi hangisidir?", f"{t}{ks(Fr(k, b))}",
                [f"{t + 1}{ks(Fr(k, b))}", f"{k}{ks(Fr(t, b))}" if t < b else f"{t}{ks(Fr(1, b))}" if k != 1 else f"{t - 1}{ks(Fr(k, b))}", f"{t}{ks(Fr(b - k, b))}" if b - k != k else f"{t + 2}{ks(Fr(k, b))}", f"{t - 1}{ks(Fr(k, b))}" if t > 1 else f"{t + 3}{ks(Fr(k, b))}"],
                f"{t * b + k} ÷ {b} = {t}, kalan {k}. Bölüm tam kısım, kalan pay olur: {t}{ks(Fr(k, b))}.")
@konu(G5, 'Kesirler ve gösterimleri')
def _(r):
    b = r.randint(2, 9); a = r.randint(1, b - 1); N = b * r.randint(2, 15)
    if math.gcd(a, b) != 1: raise Atla
    dog = N // b * a
    nesne = r.choice([('bilyenin', 'tanedir'), ('öğrencinin', 'kişidir'), ('kitabın', 'tanedir'), ('fidanın', 'tanedir')])
    return soru56(r, f"{N} {nesne[0]} {ks(Fr(a, b))} kadarı kaç {nesne[1]}?", dog, bsay(dog, N // b, N - dog, N * a),
                f"Önce {N} ÷ {b} = {N // b} (bir parça), sonra {N // b} · {a} = {dog}.")

@konu(G5, 'Ondalık gösterim ve yüzde')
def _(r):
    b = r.choice([10, 100]); a = r.randint(1, b - 1)
    if a % 10 == 0 and b == 100: raise Atla
    x = Fr(a, b)
    yan = [ds(x * 10), ds(x / 10), f'{a},{b}', ds(Fr(a, 1000)) if b == 10 else ds(x + Fr(1, 10))]
    return soru56(r, f"{{{{{a}/{b}}}}} kesrinin ondalık gösterimi hangisidir?", ds(x), yan,
                f"Paydası {b} olan kesirde virgülden sonra {'bir' if b == 10 else 'iki'} basamak olur: {ds(x)}.")
@konu(G5, 'Ondalık gösterim ve yüzde')
def _(r):
    a = r.randint(1, 99)
    ne = r.choice(['yüzde', 'ondalık'])
    if ne == 'yüzde':
        return soru56(r, f"100 eş kareye bölünmüş bir tablonun {a} karesi boyanmıştır. Boyalı kısım tablonun yüzde kaçıdır?", f'%{a}', [f'%{100 - a}', f'%{a * 10 if a < 10 else a // 10 if a % 10 == 0 else a + 10}', f'%{a + 1}', f'%{a - 1}' if a > 1 else '%10'],
                    f"Yüzde, 100 parçadan kaçının alındığını gösterir: {{{{{a}/100}}}} = %{a}.")
    return soru56(r, f"100 eş kareye bölünmüş bir tablonun {a} karesi boyanmıştır. Boyalı kısmın ondalık gösterimi hangisidir?", ds(Fr(a, 100)), dsay(Fr(a, 100), Fr(a, 10), Fr(100 - a, 100), Fr(a, 1000)),
                f"{{{{{a}/100}}}} = {ds(Fr(a, 100))}.")
@konu(G5, 'Ondalık gösterim ve yüzde')
def _(r):
    p = r.choice([10, 20, 25, 50, 75]); N = r.choice([20, 40, 60, 80, 100, 120, 200, 240, 300, 400])
    if N * p % 100: raise Atla
    dog = N * p // 100
    return soru56(r, f"{N} öğrencinin %{p}{ek(p, 'iyelik')} kaç öğrencidir?", dog, bsay(dog, N - dog, p, N // p if N % p == 0 else dog + 5),
                f"%{p} = {ks(Fr(p, 100))}. {N} · {ks(Fr(p, 100))} = {dog}.")

@konu(G5, 'Kesirleri karşılaştırma ve sıralama')
def _(r):
    b = r.randint(5, 15); pays = r.sample(range(1, b), 3)
    xs = [f'{{{{{a}/{b}}}}}' for a in pays]
    dog = f'{{{{{max(pays)}/{b}}}}}'
    return soru56(r, f"{', '.join(xs)} kesirlerinden en büyüğü hangisidir?", dog, [x for x in xs if x != dog] + [f'{{{{{b}/{max(pays)}}}}}'],
                "Paydaları eşit kesirlerde payı büyük olan kesir daha büyüktür.")
@konu(G5, 'Kesirleri karşılaştırma ve sıralama')
def _(r):
    a = r.randint(1, 6); ps = r.sample(range(a + 1, 15), 3)
    xs = [f'{{{{{a}/{p}}}}}' for p in ps]
    dog = f'{{{{{a}/{max(ps)}}}}}'
    return soru56(r, f"{', '.join(xs)} kesirlerinden en küçüğü hangisidir?", dog, [x for x in xs if x != dog] + [f'{{{{{a}/{min(ps) - 1 if min(ps) - 1 > a else max(ps) + 1}}}}}'],
                "Payları eşit kesirlerde paydası büyük olan kesir daha küçüktür (bütün daha fazla parçaya bölünmüştür).")
@konu(G5, 'Kesirleri karşılaştırma ve sıralama')
def _(r):
    b = r.choice([2, 3, 4, 5]); m = r.choice([2, 3, 4])
    B = b * m
    a1 = r.randint(1, b - 1); a2 = r.randint(1, B - 1)
    if a1 * m == a2: raise Atla
    x1, x2 = Fr(a1, b), Fr(a2, B)
    n1, n2 = r.sample(ISIM, 2)
    dog = n1 if x1 > x2 else n2
    return soru56(r, f"{n1} bir pastanın {{{{{a1}/{b}}}}} kadarını, {n2} aynı büyüklükteki başka bir pastanın {{{{{a2}/{B}}}}} kadarını yemiştir. Hangisi daha fazla pasta yemiştir?",
                dog, [n2 if dog == n1 else n1, 'İkisi eşit miktarda yemiştir', 'Bu bilgilerle karşılaştırılamaz'],
                f"Paydaları eşitle: {{{{{a1}/{b}}}}} = {{{{{a1 * m}/{B}}}}}. {{{{{a1 * m}/{B}}}}} ile {{{{{a2}/{B}}}}} karşılaştırılır; büyük kesir {dog} adlı öğrenciye aittir.")

def _ham(r, liste, n):
    secim = r.sample(liste, 4)
    w = [r.randint(1, 6) for _ in secim]
    seq = [s for s, k in zip(secim, w) for _ in range(k)]
    while len(seq) < n: seq.append(r.choice(secim))
    seq = seq[:n]; r.shuffle(seq)
    return secim, seq
@konu(G5, 'Araştırma sorusu ve veri toplama')
def _(r):
    liste, kelime = r.choice([(MEYVE, 'meyve'), (SPOR, 'spor dalı'), (RENK, 'renk')])
    secim, seq = _ham(r, liste, r.randint(10, 16))
    say = {s: seq.count(s) for s in secim}
    hedef = r.choice([s for s in secim if say[s]])
    return soru56(r, f"Bir sınıftaki öğrencilere en sevdikleri {kelime} sorulmuş ve cevaplar şöyle not edilmiştir:<br><i>{', '.join(seq)}</i><br>Bu verilere göre {hedef} cevabını veren kaç öğrenci vardır?",
                say[hedef], bsay(say[hedef], len(seq) - say[hedef], len(seq), say[hedef] + 3),
                f"Çetele tutarak say: {', '.join(f'{s} {say[s]}' for s in secim if say[s])}. {hedef}: {say[hedef]}.")
@konu(G5, 'Araştırma sorusu ve veri toplama')
def _(r):
    liste, kelime = r.choice([(MEYVE, 'meyve'), (SPOR, 'spor dalı'), (RENK, 'renk')])
    secim, seq = _ham(r, liste, r.randint(10, 16))
    say = {s: seq.count(s) for s in secim}
    en = max(say.values())
    if list(say.values()).count(en) > 1: raise Atla
    dog = max(say, key=say.get)
    return soru56(r, f"Bir grup öğrenciye en sevdikleri {kelime} sorulmuş ve cevaplar şöyle not edilmiştir:<br><i>{', '.join(seq)}</i><br>En çok tercih edilen cevap hangisidir?",
                dog, [s for s in secim if s != dog], f"Sıklık tablosu: {', '.join(f'{s} {say[s]}' for s in secim)}. En büyük sıklık {en}: {dog}.")
@konu(G5, 'Araştırma sorusu ve veri toplama')
def _(r):
    konu_ = r.choice([('okula geliş biçimi', 'Sınıfımızdaki öğrenciler okula en çok hangi yolla geliyor?', 'Ben okula otobüsle mi geliyorum?'),
                      ('kitap okuma', 'Sınıfımızdaki öğrenciler bir haftada kaç sayfa kitap okuyor?', 'Okuduğum son kitabın adı nedir?'),
                      ('evcil hayvan', 'Okulumuzdaki öğrencilerin evlerinde en çok hangi evcil hayvan besleniyor?', 'Kedi bir evcil hayvan mıdır?'),
                      ('uyku süresi', '5. sınıf öğrencileri her gece kaç saat uyuyor?', 'Dün gece kaç saat uyudum?'),
                      ('sevilen ders', 'Sınıfımızda en çok sevilen ders hangisidir?', 'Matematik dersi haftada kaç saattir?'),
                      ('ekran süresi', 'Sınıfımızdaki öğrenciler günde kaç dakika ekran başında geçiriyor?', 'Telefonumun ekranı kaç inçtir?')])
    yan = [konu_[2], 'Türkiye\'nin başkenti neresidir?', 'Okulumuzun adı nedir?', 'Bugün günlerden ne?']
    return soru56(r, f"\"{konu_[0].capitalize()}\" konusunda araştırma yapmak isteyen bir öğrenci için hangisi uygun bir istatistiksel araştırma sorusudur?",
                konu_[1], yan, "İstatistiksel araştırma sorusu, cevabı kişiden kişiye değişen ve veri toplanarak cevaplanan sorudur. Tek bir cevabı olan sorular bu türden değildir.")

@konu(G5, 'Veriyi görselleştirme ve yorumlama')
def _(r):
    liste, baslik = r.choice([(['Pzt', 'Salı', 'Çrş', 'Prş', 'Cuma'], 'Kütüphaneden ödünç alınan kitap sayısı'), (['5-A', '5-B', '5-C', '5-D'], 'Sınıfların topladığı atık pil (kg)'), (['Ocak', 'Şubat', 'Mart', 'Nisan'], 'Satılan bilet sayısı')])
    mul = r.choice([1, 1, 5]); v = [r.randint(2, 18) * mul for _ in liste]
    if len(set(v)) < len(v): raise Atla
    ne = r.choice(['fark', 'toplam'])
    if ne == 'fark':
        d = max(v) - min(v)
        return soru56(r, bars(baslik, liste, v) + "Grafiğe göre en büyük değer ile en küçük değer arasındaki fark kaçtır?", d, bsay(d, max(v), max(v) + min(v), sum(v)),
                    f"En büyük {max(v)}, en küçük {min(v)}: {max(v)} − {min(v)} = {d}.")
    t = sum(v)
    return soru56(r, bars(baslik, liste, v) + "Grafiğe göre değerlerin toplamı kaçtır?", t, bsay(t, t - min(v), max(v) * len(v), t + 5),
                f"{' + '.join(map(str, v))} = {t}.")
@konu(G5, 'Veriyi görselleştirme ve yorumlama')
def _(r):
    liste = r.sample(MEYVE, 4); v = [r.randint(2, 15) for _ in liste]
    if len(set(v)) < len(v): raise Atla
    i, j = r.sample(range(4), 2)
    if v[i] < v[j]: i, j = j, i
    d = v[i] - v[j]
    return soru56(r, bars('En sevilen meyve (öğrenci sayısı)', liste, v) + f"Grafiğe göre {liste[i]} seçen öğrenci sayısı, {liste[j]} seçenlerden kaç fazladır?", d,
                bsay(d, v[i] + v[j], v[i], v[j]), f"{v[i]} − {v[j]} = {d}.")

@konu(G5, 'Eşitliğin korunumu ve işlem özellikleri')
def _(r):
    a, b, c = r.randint(10, 60), r.randint(5, 40), r.randint(5, 40)
    if a + b - c <= 0: raise Atla
    x = a + b - c
    return soru56(r, f"{a} + {b} = {c} + □ eşitliğinde □ yerine hangi sayı gelmelidir?", x, bsay(x, a + b + c, a + b, x + c if c else 1),
                f"Sol taraf {a + b}. Eşitliğin korunması için {c} + □ = {a + b} ⇒ □ = {x}.")
@konu(G5, 'Eşitliğin korunumu ve işlem özellikleri')
def _(r):
    a, b, c = r.randint(2, 12), r.randint(10, 19), r.randint(2, 9)
    if r.random() < .5:
        b0, b1 = b // 10 * 10, b % 10
        if b1 == 0: raise Atla
        return soru56(r, f"{a} · {b} = {a} · {b0} + {a} · □ eşitliğinde □ yerine hangi sayı gelmelidir?", b1, bsay(b1, a * b1, b0, b),
                    f"{b} = {b0} + {b1} olduğundan çarpmanın toplama üzerine dağılma özelliğiyle {a} · {b} = {a} · {b0} + {a} · {b1}. □ = {b1}.")
    k = r.choice([2, 3, 4, 5])
    return soru56(r, f"{a * k} · {c} = {a} · □ eşitliğinde □ yerine hangi sayı gelmelidir?", c * k, bsay(c * k, c, c + k, a * c),
                f"{a * k} = {a} · {k} olduğundan {a * k} · {c} = {a} · ({k} · {c}) = {a} · {c * k}.")

@konu(G5, 'İşlem önceliği')
def _(r):
    a, b, c, d = r.randint(2, 30), r.randint(2, 9), r.randint(2, 9), r.randint(1, 20)
    tip = r.randint(0, 3)
    if tip == 0: s, dog, yan, ad = f'{a} + {b} · {c}', a + b * c, [(a + b) * c], f"Önce çarpma: {b} · {c} = {b * c}. Sonra toplama: {a} + {b * c} = {a + b * c}."
    elif tip == 1: s, dog, yan, ad = f'({a} + {b}) · {c}', (a + b) * c, [a + b * c], f"Önce parantez: {a} + {b} = {a + b}. Sonra çarpma: {a + b} · {c} = {(a + b) * c}."
    elif tip == 2:
        if a * b - c * d < 0 or (a * b - c) * d < 0: raise Atla
        s, dog, yan, ad = f'{a} · {b} − {c} · {d}', a * b - c * d, [(a * b - c) * d], f"Önce çarpmalar: {a} · {b} = {a * b} ve {c} · {d} = {c * d}. Sonra çıkarma: {a * b} − {c * d} = {a * b - c * d}."
    else:
        s, dog, yan, ad = f'{a * b} ÷ {b} + {c} · {d}', a + c * d, [(a + c) * d, a + c + d], f"Önce bölme ve çarpma: {a * b} ÷ {b} = {a}, {c} · {d} = {c * d}. Sonra toplama: {a} + {c * d} = {a + c * d}."
    return soru56(r, f"{s} işleminin sonucu kaçtır?", dog, bsay(dog, *yan, dog + c),
                "İşlem önceliği: parantez, sonra çarpma ve bölme, en son toplama ve çıkarma. " + ad)

@konu(G5, 'Örüntüler')
def _(r):
    a, d = r.randint(1, 20), r.randint(2, 9); k = r.randint(8, 20)
    t = [a + i * d for i in range(4)]
    dog = a + (k - 1) * d
    return soru56(r, f"{', '.join(map(str, t))}, … sayı örüntüsünün {k}. terimi kaçtır?", dog, bsay(dog, a + k * d, k * d, dog - a + 1 if a != 1 else dog + d),
                f"Her terim bir öncekinden {d} fazla. {k}. terim = ilk terim + ({k} − 1) · {d} = {a} + {(k - 1) * d} = {dog}.")
@konu(G5, 'Örüntüler')
def _(r):
    sek, ilk, art = r.choice([('kare', 4, 3), ('üçgen', 3, 2), ('altıgen', 6, 5), ('beşgen', 5, 4)])
    k = r.randint(5, 15); dog = ilk + (k - 1) * art
    return soru56(r, f"Kibrit çöpleriyle yan yana {sek}ler yapılıyor. 1. adımda 1 {sek} için {ilk} çöp, her yeni adımda bir {sek} eklemek için {art} çöp daha kullanılıyor. {k}. adımda toplam kaç çöp kullanılır?",
                dog, bsay(dog, ilk * k, art * k, dog + art), f"{ilk} + ({k} − 1) · {art} = {ilk} + {(k - 1) * art} = {dog}.")

@konu(G5, 'Algoritmalar')
def _(r):
    x, m, e = r.randint(2, 30), r.randint(2, 6), r.randint(1, 15)
    if r.random() < .5:
        y = x * m + e
        return soru56(r, f"Bir algoritmanın adımları: 1) Başla. 2) Bir sayı al. 3) Sayıyı {m} ile çarp. 4) Sonuca {e} ekle. 5) Sonucu yaz. 6) Bitir.<br>Bu algoritmaya {x} sayısı verilirse sonuç ne olur?",
                    y, bsay(y, (x + e) * m, x * m, x + m + e), f"{x} · {m} = {x * m}, {x * m} + {e} = {y}.")
    y = x * m + e
    return soru56(r, f"Bir algoritmanın adımları: 1) Başla. 2) Bir sayı al. 3) Sayıyı {m} ile çarp. 4) Sonuca {e} ekle. 5) Sonucu yaz. 6) Bitir.<br>Algoritma sonunda {y} yazıldığına göre başta alınan sayı kaçtır?",
                x, bsay(x, y * m + e, (y + e) // m if (y + e) % m == 0 else x + 1, y - e), f"Adımları tersten uygula: {y} − {e} = {y - e}, {y - e} ÷ {m} = {x}.")
@konu(G5, 'Algoritmalar')
def _(r):
    x = r.randint(3, 60)
    y = x // 2 if x % 2 == 0 else 3 * x + 1
    return soru56(r, f"Algoritma: 1) Başla. 2) Bir sayı al. 3) Sayı çift ise sayıyı 2'ye böl; tek ise sayıyı 3 ile çarpıp 1 ekle. 4) Sonucu yaz. 5) Bitir.<br>Bu algoritmaya {x} verilirse sonuç ne olur?",
                y, bsay(y, 3 * x + 1 if x % 2 == 0 else (x - 1) // 2, x * 2, y + 2), f"{x} {'çift' if x % 2 == 0 else 'tek'} sayıdır: " + (f"{x} ÷ 2 = {y}." if x % 2 == 0 else f"3 · {x} + 1 = {y}."))

@konu(G5, 'Olasılık spektrumu')
def _(r):
    k, m = r.randint(0, 9), r.randint(0, 9)
    if k + m == 0: raise Atla
    renk = r.choice(['kırmızı', 'mavi'])
    a = k if renk == 'kırmızı' else m; n = k + m
    dog = OL[0] if a == 0 else OL[4] if a == n else OL[2] if 2 * a == n else OL[3] if 2 * a > n else OL[1]
    return soru56(r, f"Bir torbada {k} kırmızı ve {m} mavi bilye vardır. Torbadan bakmadan bir bilye çekiliyor. Çekilen bilyenin {renk} olması olasılık spektrumunda nerededir?",
                dog, secenek_metin(r, dog, OL), f"{n} bilyenin {a} tanesi {renk}. " + {OL[0]: 'Hiç yoksa imkânsızdır (0).', OL[4]: 'Hepsi bu renkse kesindir (1).', OL[2]: 'Yarısı bu renk: eşit olasılıklı (yarım).', OL[3]: 'Yarısından fazlası bu renk: çok olasılıklıdır.', OL[1]: 'Yarısından azı bu renk: az olasılıklıdır.'}[dog])
@konu(G5, 'Olasılık spektrumu')
def _(r):
    o = r.choice([('6\'dan büyük bir sayı gelmesi', OL[0]), ('6 veya daha küçük bir sayı gelmesi', OL[4]), ('çift sayı gelmesi', OL[2]), ('tek sayı gelmesi', OL[2]),
                  ('6 gelmesi', OL[1]), ('1\'den büyük bir sayı gelmesi', OL[3]), ('0 gelmesi', OL[0]), ('2\'den büyük bir sayı gelmesi', OL[3]), ('5 veya 6 gelmesi', OL[1])])
    return soru56(r, f"Bir zar atıldığında üst yüze {o[0]} olayı olasılık spektrumunda nerededir?", o[1], secenek_metin(r, o[1], OL),
                "Zarın yüzlerinde 1, 2, 3, 4, 5, 6 vardır. Uygun yüz yoksa imkânsız, hepsi uygunsa kesin, yarısı uygunsa eşit olasılıklı, yarıdan azı uygunsa az, fazlası uygunsa çok olasılıklıdır.")

# ================================================================ 6. SINIF
def bolen(n): return [d for d in range(1, n + 1) if n % d == 0]

@konu(G6, 'Çarpanlar ve katlar')
def _(r):
    n = r.choice([12, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48, 50, 54, 56, 60, 63, 64, 72, 75, 80, 84, 90, 96, 100])
    d = len(bolen(n))
    return soru56(r, f"{n} sayısının kaç tane çarpanı (pozitif böleni) vardır?", d, bsay(d, d - 2, d // 2, d + 1),
                f"Çarpanlar: {', '.join(map(str, bolen(n)))}. Toplam {d} tane.")
@konu(G6, 'Çarpanlar ve katlar')
def _(r):
    k = r.randint(3, 12); a = r.randint(10, 60); b = a + r.randint(30, 90)
    dog = b // k - (a - 1) // k
    return soru56(r, f"{a} ile {b} arasında ({a} ve {b} dahil) {k}'{ek(k, 'in')[1:]} kaç tane katı vardır?", dog, bsay(dog, (b - a) // k, dog + 1, dog - 1),
                f"{b} ÷ {k} = {b // k} ve {a - 1} ÷ {k} = {(a - 1) // k} (tam kısımlar). {b // k} − {(a - 1) // k} = {dog}.")

@konu(G6, 'Bölünebilme kuralları')
def _(r):
    while True:
        ds_ = [r.randint(1, 9), r.randint(0, 9), r.randint(0, 9)]
        need = (-sum(ds_)) % 9
        if need != 0: break
    i = r.randint(1, 3); s = [str(x) for x in ds_]; s.insert(i, '□'); sayi = ''.join(s)
    return soru56(r, f"Dört basamaklı {sayi} sayısı 9 ile tam bölünebildiğine göre □ yerine hangi rakam gelmelidir?", need, bsay(need, (need + 3) % 10, 9 - need if 9 - need != need else 1, (need + 6) % 9),
                f"9 ile bölünebilmek için rakamlar toplamı 9'un katı olmalı. Bilinen rakamlar toplamı {sum(ds_)}; {sum(ds_)} + {need} = {sum(ds_) + need}.")
@konu(G6, 'Bölünebilme kuralları')
def _(r):
    ds_ = [r.randint(1, 9), r.randint(0, 9), r.randint(0, 9)]
    s = [str(x) for x in ds_]; s.insert(2, '□'); sayi = ''.join(s)
    uy = [x for x in range(10) if (sum(ds_) + x) % 3 == 0]
    return soru56(r, f"{sayi} sayısı 3 ile tam bölünebildiğine göre □ yerine kaç farklı rakam yazılabilir?", len(uy), bsay(len(uy), len(uy) + 1, 10 - len(uy), 3),
                f"Rakamlar toplamı 3'ün katı olmalı. Bilinenlerin toplamı {sum(ds_)}; uygun rakamlar: {', '.join(map(str, uy))} ({len(uy)} tane).")
@konu(G6, 'Bölünebilme kuralları')
def _(r):
    k = r.choice([2, 4, 5, 6, 10])
    n = r.randint(1000, 9999); n -= n % k
    yan = []
    while len(yan) < 3:
        m = r.randint(1000, 9999)
        if m % k and bs(m) not in yan: yan.append(bs(m))
    kural = {2: 'birler basamağı çift', 4: 'son iki basamağı 4\'ün katı', 5: 'birler basamağı 0 ya da 5', 6: 'hem 2 hem 3 ile bölünebilir', 10: 'birler basamağı 0'}[k]
    return soru56(r, f"Aşağıdaki sayılardan hangisi {k} ile tam bölünür?", bs(n), yan, f"{k} ile bölünebilen sayının {kural} olmalıdır. {bs(n)} bu kurala uyar.")

@konu(G6, 'Asal sayılar ve asal çarpanlar')
def _(r):
    p = r.choice([11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97])
    yan = r.sample([21, 27, 33, 39, 49, 51, 57, 63, 69, 77, 81, 87, 91, 93, 95, 99], 3)
    return soru56(r, "Aşağıdakilerden hangisi asal sayıdır?", p, yan, f"Asal sayının yalnızca iki çarpanı vardır: 1 ve kendisi. {p} böyledir. " + ', '.join(f'{y} = {bolen(y)[1]} · {y // bolen(y)[1]}' for y in yan) + '.')
@konu(G6, 'Asal sayılar ve asal çarpanlar')
def _(r):
    a, b, c = r.randint(1, 4), r.randint(0, 3), r.randint(0, 2)
    n = 2 ** a * 3 ** b * 5 ** c
    if n > 1000 or n < 12: raise Atla
    def yz(a, b, c): return ' · '.join(us(t, e) if e > 1 else str(t) for t, e in ((2, a), (3, b), (5, c)) if e)
    dog = yz(a, b, c)
    yan = [yz(a + 1, b, c), yz(a, b + 1, c), yz(max(a - 1, 1), b + 1, c) if b else yz(a, 1, c), yz(a, b, c + 1)]
    return soru56(r, f"{n} sayısının asal çarpanlarına ayrılmış biçimi hangisidir?", dog, yan, f"{n} sayısını sırayla asal sayılara böl: 2'ye {a} kez" + (f", 3'e {b} kez" if b else '') + (f", 5'e {c} kez" if c else '') + f". {n} = {dog}.")
@konu(G6, 'Asal sayılar ve asal çarpanlar')
def _(r):
    n = r.choice([30, 42, 66, 70, 78, 84, 90, 105, 110, 126, 130, 140, 150, 154, 165, 170, 182, 190, 198, 210])
    ps = [p for p in (2, 3, 5, 7, 11, 13, 17, 19) if n % p == 0]
    dog = sum(ps)
    return soru56(r, f"{n} sayısının farklı asal çarpanlarının toplamı kaçtır?", dog, bsay(dog, dog + 1, len(ps), sum(bolen(n)[1:4])),
                f"{n} sayısının asal çarpanları: {', '.join(map(str, ps))}. Toplam {dog}.")

@konu(G6, 'Ortak bölen (EBOB) ve ortak kat (EKOK)')
def _(r):
    g = r.randint(3, 15); a, b = g * r.randint(2, 9), g * r.randint(2, 9)
    if a == b or math.gcd(a, b) != g: raise Atla
    p = a // g + b // g
    return soru56(r, f"Uzunlukları {a} cm ve {b} cm olan iki tahta, hiç artmayacak şekilde eşit uzunlukta parçalara ayrılacaktır. Parçalar mümkün olan en uzun boyda olursa toplam kaç parça elde edilir?",
                p, bsay(p, g, a * b // g, p + 2), f"Parça boyu EBOB({a}, {b}) = {g} cm. Parça sayısı: {a} ÷ {g} + {b} ÷ {g} = {a // g} + {b // g} = {p}.")
@konu(G6, 'Ortak bölen (EBOB) ve ortak kat (EKOK)')
def _(r):
    a, b = r.randint(4, 20), r.randint(4, 20)
    if a == b: raise Atla
    l = a * b // math.gcd(a, b)
    if l == a * b and r.random() < .3: raise Atla
    h = r.randint(8, 10)
    return soru56(r, f"Bir duraktan A otobüsü {a} dakikada bir, B otobüsü {b} dakikada bir kalkıyor. İki otobüs saat {h}.00'{'de' if h == 8 else 'da'} birlikte kalktıktan sonra ilk kez kaç dakika sonra yine birlikte kalkar?",
                l, bsay(l, a * b if a * b != l else a + b, math.gcd(a, b) if math.gcd(a, b) > 1 else max(a, b), l + max(a, b)), f"Birlikte kalkış süresi EKOK({a}, {b}) = {l} dakikadır.")
@konu(G6, 'Ortak bölen (EBOB) ve ortak kat (EKOK)')
def _(r):
    a, b = r.randint(6, 60), r.randint(6, 60)
    if a == b: raise Atla
    ne = r.choice(['EBOB', 'EKOK'])
    g = math.gcd(a, b); l = a * b // g
    dog = g if ne == 'EBOB' else l
    return soru56(r, f"{ne}({a}, {b}) kaçtır?", dog, bsay(dog, l if ne == 'EBOB' else g, a * b if a * b != l else min(a, b), dog * 2),
                f"EBOB({a}, {b}) = {g}, EKOK({a}, {b}) = {l}. (EBOB · EKOK = {a} · {b} = {a * b}.)")

@konu(G6, 'Deneysel olasılık')
def _(r):
    ren = r.sample(RENK, 3); v = [r.randint(2, 20) for _ in ren]; N = sum(v)
    i = r.randrange(3); x = Fr(v[i], N)
    return soru56(r, f"Bir çarkıfelek {N} kez çevrilmiş ve sonuçlar tabloya yazılmıştır:" + tablo(['Renk'] + ren, ['Gelme sayısı'] + v) + f"Bu deneye göre {ren[i]} gelmesinin deneysel olasılığı kaçtır?",
                ks(x), [ks(Fr(v[i], N - v[i])), ks(Fr(N - v[i], N)), ks(Fr(1, 3)) if x != Fr(1, 3) else ks(Fr(1, 2)), ks(Fr(v[i], 100)) if x != Fr(v[i], 100) else ks(Fr(1, N))],
                f"Deneysel olasılık = olayın gerçekleşme sayısı ÷ deneme sayısı = {v[i]} ÷ {N} = {ks(x)}.")
@konu(G6, 'Deneysel olasılık')
def _(r):
    N = r.choice([20, 25, 50, 100]); y = r.randint(2, N - 2); p = (N - y) * 100 // N
    if p == 50: raise Atla
    return soru56(r, f"Bir madeni para {N} kez atılmış ve {y} kez yazı gelmiştir. Bu deneyde tura gelmesinin deneysel olasılığı yüzde kaçtır?",
                f'%{p}', [f'%{100 - p}', '%50', f'%{N - y}', f'%{p + 10}' if p <= 90 else f'%{p - 10}'],
                f"Tura {N} − {y} = {N - y} kez gelmiştir. {N - y} ÷ {N} = {ks(Fr(N - y, N))} = %{p}.")

@konu(G6, 'Ondalık gösterimler ve basamak değerleri')
def _(r):
    n = r.randint(1000, 99999); s = f'{n / 1000:.3f}'
    tam, ond = s.split('.')
    poz = [i for i, ch in enumerate(ond) if ch != '0' and s.count(ch) == 1]
    if not poz: raise Atla
    i = r.choice(poz); dg = int(ond[i]); x = Fr(dg, 10 ** (i + 1))
    yan = [ds(x * 10), ds(x / 10), str(dg), ds(x * 100) if i == 2 else ds(x / 100)]
    sayi = f'{tam},{ond}'
    return soru56(r, f"{sayi} sayısında {dg} rakamının basamak değeri kaçtır?", ds(x), yan,
                f"{dg} rakamı virgülden sonra {['onda birler', 'yüzde birler', 'binde birler'][i]} basamağındadır: {dg} · {ds(Fr(1, 10 ** (i + 1)))} = {ds(x)}.")
@konu(G6, 'Ondalık gösterimler ve basamak değerleri')
def _(r):
    n = r.randint(1000, 99999); x = Fr(n, 1000)
    b, ad = r.choice([(10, 'onda birler'), (100, 'yüzde birler'), (1, 'birler')])
    y = x * b
    if y.denominator == 1 or (y - math.floor(y)) == Fr(1, 2): raise Atla
    dog = Fr(math.floor(y + Fr(1, 2)), b)
    alt = Fr(math.floor(y), b)
    return soru56(r, f"{ds(x)} sayısı {ad} basamağına yuvarlanırsa hangi sayı elde edilir?", ds(dog), [ds(alt if dog != alt else alt + Fr(1, b)), ds(dog + Fr(1, b)), ds(Fr(math.floor(x * b * 10), b * 10)) if b < 100 else ds(dog / 10 + 1), ds(dog * 10)],
                f"Yuvarlanacak basamağın sağındaki rakam 5 veya daha büyükse yukarı, değilse aşağı yuvarlanır: {ds(dog)}.")
@konu(G6, 'Ondalık gösterimler ve basamak değerleri')
def _(r):
    a, b = Fr(r.randint(100, 9999), 100), Fr(r.randint(100, 9999), 100)
    if r.random() < .5:
        return soru56(r, f"{ds(a)} + {ds(b)} işleminin sonucu kaçtır?", ds(a + b), dsay(a + b, a + b + 1, a + b - Fr(1, 100) if a + b > 1 else a + b + Fr(1, 100)),
                    f"Virgüller alt alta gelecek şekilde topla: {ds(a)} + {ds(b)} = {ds(a + b)}.")
    if a < b: a, b = b, a
    if a == b: raise Atla
    return soru56(r, f"{ds(a)} − {ds(b)} işleminin sonucu kaçtır?", ds(a - b), dsay(a - b, a + b, a - b + 1),
                f"Virgüller alt alta gelecek şekilde çıkar: {ds(a)} − {ds(b)} = {ds(a - b)}.")

@konu(G6, 'Kesir ve bölme ilişkisi')
def _(r):
    p, k = r.randint(2, 12), r.randint(2, 9)
    if p % k == 0: raise Atla
    x = Fr(p, k)
    nes = r.choice(['pizza', 'pide', 'karpuz', 'pasta'])
    return soru56(r, f"{p} {nes} {k} kişiye eşit olarak paylaştırılırsa kişi başına kaç {nes} düşer?", tamli(x),
                [tamli(Fr(k, p)), tamli(x + 1), tamli(Fr(p, k + 1)) if Fr(p, k + 1) != x else tamli(x + 2), tamli(Fr(p + 1, k))],
                f"Paylaştırma bir bölmedir: {p} ÷ {k} = {ks(x)}" + (f" = {tamli(x)}." if x > 1 else "."))
@konu(G6, 'Kesir ve bölme ilişkisi')
def _(r):
    b = r.randint(2, 9); a = r.randint(1, 3 * b)
    if a % b == 0 or math.gcd(a, b) != 1: raise Atla
    return soru56(r, f"{ks(Fr(a, b))} kesri hangi bölme işleminin sonucuna eşittir?", f'{a} ÷ {b}', [f'{b} ÷ {a}', f'{a} · {b}', f'{a} − {b}' if a > b else f'{b} − {a}', f'{a + b} ÷ {b}'],
                f"Kesir çizgisi bölme anlamına gelir: {ks(Fr(a, b))} = {a} ÷ {b}.")

@konu(G6, 'Kesir, ondalık ve yüzde problemleri')
def _(r):
    P = r.choice(range(100, 2001, 20)); p = r.choice([10, 15, 20, 25, 30, 40, 50])
    if P * p % 100: raise Atla
    ind = P * p // 100
    return soru56(r, f"Etiket fiyatı {bs(P)} TL olan bir ayakkabıda %{p} indirim yapılıyor. İndirimli fiyat kaç TL'dir?", bs(P - ind), bsay(P - ind, ind, P - p, P + ind),
                f"İndirim tutarı: {bs(P)} · {ks(Fr(p, 100))} = {ind} TL. İndirimli fiyat: {bs(P)} − {ind} = {bs(P - ind)} TL.")
@konu(G6, 'Kesir, ondalık ve yüzde problemleri')
def _(r):
    a, b = r.choice([(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (2, 5), (1, 5)]); c, d = r.choice([(1, 2), (1, 3), (1, 4), (2, 3)])
    M = b * d * r.randint(2, 12)
    h1 = M * a // b; kal = M - h1; h2 = kal * c // d; son = kal - h2
    return soru56(r, f"{r.choice(ISIM)} harçlığı olan {bs(M)} TL'nin {ks(Fr(a, b))} kadarıyla kitap, kalan paranın {ks(Fr(c, d))} kadarıyla defter alıyor. Geriye kaç TL parası kalır?",
                bs(son), bsay(son, M - h1 - M * c // d, h2, kal), f"Kitap: {bs(M)} · {ks(Fr(a, b))} = {h1}, kalan {kal}. Defter: {kal} · {ks(Fr(c, d))} = {h2}. Geriye {kal} − {h2} = {son} TL.")
@konu(G6, 'Kesir, ondalık ve yüzde problemleri')
def _(r):
    N = r.choice([20, 25, 40, 50, 80, 120, 200, 250]); k = r.randint(1, N - 1)
    if k * 100 % N: raise Atla
    p = k * 100 // N
    return soru56(r, f"{N} soruluk bir sınavda {k} soruyu doğru cevaplayan öğrenci soruların yüzde kaçını doğru cevaplamıştır?", f'%{p}', [f'%{k}' if k != p else f'%{p + 10}', f'%{100 - p}' if 100 - p != p else f'%{p // 2}', f'%{p + 5}', f'%{p - 5}' if p > 5 else '%1'],
                f"{k} ÷ {N} = {ks(Fr(k, N))} = {ds(Fr(k, N))} = %{p}.")

@konu(G6, 'Uzunluk ölçme birimleri')
def _(r):
    birim = [('km', 1000), ('m', 1), ('dm', Fr(1, 10)), ('cm', Fr(1, 100)), ('mm', Fr(1, 1000))]
    i, j = r.sample(range(5), 2)
    if abs(i - j) > 3: raise Atla
    x = Fr(r.randint(1, 999), r.choice([1, 10, 100]))
    y = x * birim[i][1] / birim[j][1]
    if len(ds(y)) > 9 or y < Fr(1, 1000): raise Atla
    k = birim[i][1] / birim[j][1]
    yan = [ds(x / k), ds(y * 10), ds(y / 10)]
    return soru56(r, f"{ds(x)} {birim[i][0]} kaç {birim[j][0]} eder?",
                ds(y), yan, f"1 {birim[i][0]} = {ds(k)} {birim[j][0]}. {ds(x)} · {ds(k)} = {ds(y)} {birim[j][0]}.")
@konu(G6, 'Uzunluk ölçme birimleri')
def _(r):
    a, b = r.randint(1, 9), r.randint(50, 950)
    if b % 10 == 0 and r.random() < .5: raise Atla
    top = a * 1000 + b
    return soru56(r, f"{r.choice(ISIM)} sabah {a} km, akşam {b} m yürüyüş yapıyor. Bir günde toplam kaç metre yürür?", bs(top), bsay(top, a + b, a * 100 + b, a * 1000 - b),
                f"{a} km = {bs(a * 1000)} m. {bs(a * 1000)} + {b} = {bs(top)} m.")

@konu(G6, 'Veri toplama, düzenleme ve gösterme')
def _(r):
    liste = r.sample(SPOR, 4); v = [r.randint(3, 20) for _ in liste]
    if len(set(v)) < 4: raise Atla
    ne = r.choice(['toplam', 'fark', 'oran'])
    if ne == 'toplam':
        t = sum(v)
        return soru56(r, bars('Kulüplere kayıtlı öğrenci sayısı', liste, v) + "Grafiğe göre bu dört kulübe toplam kaç öğrenci kayıtlıdır?", t, bsay(t, t - min(v), max(v) * 4, t + 4), f"{' + '.join(map(str, v))} = {t}.")
    if ne == 'fark':
        d = max(v) - min(v)
        return soru56(r, bars('Kulüplere kayıtlı öğrenci sayısı', liste, v) + "En kalabalık kulüp ile en az kişili kulüp arasında kaç öğrenci fark vardır?", d, bsay(d, max(v), max(v) + min(v), d + 2), f"{max(v)} − {min(v)} = {d}.")
    i, j = r.sample(range(4), 2)
    if v[i] % v[j]: raise Atla
    return soru56(r, bars('Kulüplere kayıtlı öğrenci sayısı', liste, v) + f"{liste[i].capitalize()} kulübündeki öğrenci sayısı, {liste[j]} kulübündekinin kaç katıdır?", v[i] // v[j], bsay(v[i] // v[j], v[i] - v[j], v[i] // v[j] + 1), f"{v[i]} ÷ {v[j]} = {v[i] // v[j]}.")
@konu(G6, 'Veri toplama, düzenleme ve gösterme')
def _(r):
    secim, seq = _ham(r, r.choice([MEYVE, RENK]), r.randint(14, 20))
    say = {s: seq.count(s) for s in secim}
    hedef = r.choice(secim)
    return soru56(r, f"Toplanan veriler: <i>{', '.join(seq)}</i><br>Bu veriler sıklık tablosuna dökülürse {hedef} satırına kaç yazılır?", say[hedef], bsay(say[hedef], len(seq), len(seq) - say[hedef], say[hedef] + 2),
                f"Her cevabı çeteleyle say: {', '.join(f'{s} {say[s]}' for s in secim)}.")

@konu(G6, 'Veriyi yorumlama ve istatistiksel sonuçları tartışma')
def _(r):
    n = r.randint(4, 7); v = [r.randint(5, 40) for _ in range(n)]
    if sum(v) % n: raise Atla
    o = sum(v) // n
    return soru56(r, f"Bir öğrencinin {n} gün boyunca kitap okuma süreleri (dakika): {', '.join(map(str, v))}.<br>Bu verilerin aritmetik ortalaması kaçtır?", o, bsay(o, sum(v), max(v) - min(v), sorted(v)[n // 2]),
                f"Toplam: {' + '.join(map(str, v))} = {sum(v)}. Ortalama: {sum(v)} ÷ {n} = {o}.")
@konu(G6, 'Veriyi yorumlama ve istatistiksel sonuçları tartışma')
def _(r):
    n = r.randint(5, 8); v = [r.randint(10, 99) for _ in range(n)]
    a = max(v) - min(v)
    return soru56(r, f"Bir basketbol takımının maçlarda attığı sayılar: {', '.join(map(str, v))}.<br>Bu veri grubunun açıklığı kaçtır?", a, bsay(a, max(v), max(v) + min(v), sum(v) // n),
                f"Açıklık = en büyük değer − en küçük değer = {max(v)} − {min(v)} = {a}.")
@konu(G6, 'Veriyi yorumlama ve istatistiksel sonuçları tartışma')
def _(r):
    n = r.randint(3, 5); o = r.randint(60, 90); v = [r.randint(50, 100) for _ in range(n - 1)]
    son = o * n - sum(v)
    if not 0 <= son <= 100: raise Atla
    return soru56(r, f"{r.choice(ISIM)} {n} sınavın ilk {n - 1} tanesinden {', '.join(map(str, v))} puan almıştır. {n} sınavın ortalamasının {o} olması için son sınavdan kaç puan almalıdır?",
                son, bsay(son, o, o * (n - 1) - sum(v) if o * (n - 1) - sum(v) > 0 else son + 5, son + n), f"Gereken toplam: {o} · {n} = {o * n}. Bilinen toplam {sum(v)}. Son sınav: {o * n} − {sum(v)} = {son}.")

@konu(G6, 'Paralel iki doğru ve bir kesenle oluşan açılar')
def _(r):
    x = r.choice([v for v in range(25, 160, 5) if v != 90])
    ne, dog = r.choice([('yöndeş', x), ('iç ters', x), ('dış ters', x), ('karşı durumlu', 180 - x)])
    return soru56(r, f"d₁ ∥ d₂ doğrularını bir k doğrusu kesiyor. Oluşan açılardan biri {x}° ise bu açının {ne} açısı kaç derecedir?", dog, bsay(dog, 180 - dog, 90 - x if x < 90 else 360 - x, dog + 10),
                f"Paralel iki doğru bir kesenle kesildiğinde yöndeş, iç ters ve dış ters açılar eşittir; karşı durumlu açılar bütünlerdir (toplamı 180°). {ne.capitalize()} açı: {dog}°.")
@konu(G6, 'Paralel iki doğru ve bir kesenle oluşan açılar')
def _(r):
    k = r.randint(5, 30); c = r.randint(5, 40)
    # 2x + c ile 3x - k yöndeş: eşit -> x = c + k
    x = c + k; A = 2 * x + c
    if A >= 180: raise Atla
    return soru56(r, f"d₁ ∥ d₂ doğrularını bir kesen kesiyor. Yöndeş iki açının ölçüleri (2x + {c})° ve (3x − {k})° olduğuna göre x kaçtır?", x, bsay(x, A, abs(c - k), x + 5),
                f"Yöndeş açılar eşittir: 2x + {c} = 3x − {k} ⇒ x = {c} + {k} = {x}.")

@konu(G6, 'Dörtgenler ve köşegenleri')
def _(r):
    a, b, c = r.randint(50, 130), r.randint(50, 130), r.randint(50, 130)
    d = 360 - a - b - c
    if not 30 <= d <= 170: raise Atla
    return soru56(r, f"Bir dörtgenin üç iç açısının ölçüleri {a}°, {b}° ve {c}° olarak verilmiştir. Dördüncü açının ölçüsü kaç derecedir?", d, bsay(d, 180 - (a + b + c) % 180, d + 20, d - 10),
                f"Dörtgenin iç açıları toplamı 360°'dir: 360 − ({a} + {b} + {c}) = {d}°.")
@konu(G6, 'Dörtgenler ve köşegenleri')
def _(r):
    x = r.choice([v for v in range(40, 150, 5) if v != 90])
    ne = r.choice(['karşısındaki', 'komşusu olan'])
    dog = x if ne == 'karşısındaki' else 180 - x
    return soru56(r, f"Bir paralelkenarın bir iç açısının ölçüsü {x}° olarak verilmiştir. Bu açının {ne} açı kaç derecedir?", dog, bsay(dog, 180 - dog, 360 - x, 90),
                "Paralelkenarda karşılıklı açılar eşit, komşu açılar bütünlerdir (toplamı 180°).")
@konu(G6, 'Dörtgenler ve köşegenleri')
def _(r):
    sek, ozel = r.choice([('dikdörtgen', 'Köşegenleri eşit uzunluktadır.'), ('kare', 'Köşegenleri eşit uzunlukta ve birbirine diktir.'), ('eşkenar dörtgen', 'Köşegenleri birbirine diktir.'), ('paralelkenar', 'Köşegenleri birbirini ortalar.')])
    havuz = ['Köşegenleri eşit uzunluktadır.', 'Köşegenleri eşit uzunlukta ve birbirine diktir.', 'Köşegenleri birbirine diktir.', 'Köşegenleri birbirini ortalar.']
    return soru56(r, f"Bir {sek}in köşegenleri için en doğru ifade hangisidir?", ozel, [h for h in havuz if h != ozel] + ['Köşegeni yoktur.'],
                "Paralelkenarın köşegenleri birbirini ortalar; dikdörtgende ayrıca eşittir; eşkenar dörtgende diktir; karede hem eşit hem diktir.")

@konu(G6, 'Üçgen ve dörtgenlerde açı problemleri')
def _(r):
    a, b = r.randint(20, 110), r.randint(20, 110)
    c = 180 - a - b
    if c < 10: raise Atla
    return soru56(r, f"Bir üçgenin iki iç açısı {a}° ve {b}° olarak verilmiştir. Üçüncü açısı kaç derecedir?", c, bsay(c, 360 - a - b, a + b, 90 - min(a, b)),
                f"Üçgenin iç açıları toplamı 180°: 180 − ({a} + {b}) = {c}°.")
@konu(G6, 'Üçgen ve dörtgenlerde açı problemleri')
def _(r):
    t = r.choice(range(20, 161, 4))
    if t == 60: raise Atla
    tab = (180 - t) // 2
    return soru56(r, f"İkizkenar bir üçgenin tepe açısı {t}° olarak verilmiştir. Taban açılarından biri kaç derecedir?", tab, bsay(tab, 180 - t, t, 90 - t // 2 + 10),
                f"Taban açıları eşittir: (180 − {t}) ÷ 2 = {tab}°.")
@konu(G6, 'Üçgen ve dörtgenlerde açı problemleri')
def _(r):
    a, b = r.randint(25, 80), r.randint(25, 80)
    return soru56(r, f"Bir üçgenin iki iç açısı {a}° ve {b}° olarak verilmiştir. Üçüncü köşedeki dış açı kaç derecedir?", a + b, bsay(a + b, 180 - a - b, 360 - a - b, abs(a - b)),
                f"Dış açı, kendisine komşu olmayan iki iç açının toplamına eşittir: {a} + {b} = {a + b}°.")

@konu(G6, 'Bilinmeyen nicelikler ve cebirsel ifadeler')
def _(r):
    k, c = r.randint(2, 9), r.randint(2, 15)
    if k == c: raise Atla
    ne = r.choice(['fazlası', 'eksiği'])
    dog = f"{k}x {'+' if ne == 'fazlası' else '−'} {c}"
    yan = [f"{k}(x {'+' if ne == 'fazlası' else '−'} {c})", f"{c}x {'+' if ne == 'fazlası' else '−'} {k}", f"{k}x {'−' if ne == 'fazlası' else '+'} {c}", f"x + {k + c}"]
    return soru56(r, f"\"Bir sayının {k} katının {c} {ne}\" ifadesinin cebirsel gösterimi hangisidir? (Sayı x ile gösterilsin.)", dog, yan,
                f"Önce sayının {k} katı: {k}x. Sonra {c} {ne}: {dog}.")
@konu(G6, 'Bilinmeyen nicelikler ve cebirsel ifadeler')
def _(r):
    a, b, x = r.randint(2, 9), r.randint(1, 20), r.randint(2, 12)
    ne = r.choice(['+', '−'])
    v = a * x + b if ne == '+' else a * x - b
    if v < 0: raise Atla
    return soru56(r, f"{a}x {ne} {b} cebirsel ifadesinin x = {x} için değeri kaçtır?", v, bsay(v, a + x + (b if ne == '+' else -b), a * (x + b) if ne == '+' else a * (x - b), int(f'{a}{x}') + (b if ne == '+' else -b)),
                f"x yerine {x} yaz: {a} · {x} {ne} {b} = {a * x} {ne} {b} = {v}.")

@konu(G6, 'Sayı ve şekil örüntüleri')
def _(r):
    a, b = r.randint(2, 9), r.randint(-5, 10)
    t = [a * n + b for n in range(1, 5)]
    if min(t) <= 0: raise Atla
    def fx(a, b): return f"{a}n" + ('' if b == 0 else f" + {b}" if b > 0 else f" − {-b}")
    dog = fx(a, b)
    yan = [fx(a, b + a), fx(b + a, a) if b + a > 0 else fx(a + 1, b), f"n + {a}" if b != 0 or a != 1 else fx(a, 1), fx(a, b - a) if b - a != 0 else fx(a, 2)]
    return soru56(r, f"{', '.join(map(str, t))}, … sayı örüntüsünün genel terimi (n. terimi) hangisidir?", dog, yan,
                f"Her terim bir öncekinden {a} fazla, bu yüzden ifade {a}n ile başlar. n = 1 için {dog.replace('n', ' · 1')} = {t[0]} olmalıdır. Genel terim {dog}.")
@konu(G6, 'Sayı ve şekil örüntüleri')
def _(r):
    a, b = r.randint(2, 7), r.randint(0, 6); n = r.randint(10, 30)
    v = a * n + b
    return soru56(r, f"n. adımındaki kare sayısı {a}n{' + ' + str(b) if b else ''} ile bulunan bir şekil örüntüsünün {n}. adımında kaç kare vardır?", v, bsay(v, a * (n + b), a + n + b, v + a),
                f"n yerine {n} yaz: {a} · {n}{' + ' + str(b) if b else ''} = {v}.")

@konu(G6, 'Cebirsel ifadeler ve algoritmalar')
def _(r):
    a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(1, 12)
    return soru56(r, f"{a}x + {c} + {b}x cebirsel ifadesinin en sade biçimi hangisidir?", f"{a + b}x + {c}", [f"{a + b + c}x", f"{a * b}x + {c}", f"{a + b}x + {c + a}", f"{a}x + {b + c}"],
                f"Benzer terimler toplanır: {a}x + {b}x = {a + b}x. Sabit terim {c} aynen kalır: {a + b}x + {c}.")
@konu(G6, 'Cebirsel ifadeler ve algoritmalar')
def _(r):
    a, b, x = r.randint(2, 6), r.randint(1, 9), r.randint(2, 15)
    y = (x + b) * a
    return soru56(r, f"Algoritma: 1) Başla. 2) x'i al. 3) x'e {b} ekle. 4) Sonucu {a} ile çarp. 5) Sonucu yaz. 6) Bitir.<br>Bu algoritmanın cebirsel ifadesi {a}(x + {b}) biçimindedir. x = {x} için sonuç kaçtır?",
                y, bsay(y, a * x + b, x + b, a * x), f"{x} + {b} = {x + b}; {x + b} · {a} = {y}.")

@konu(G6, 'Alan ölçme birimleri')
def _(r):
    x = r.randint(2, 90)
    tip = r.choice(['m2cm', 'dekar', 'hektar', 'ar'])
    if tip == 'm2cm':
        return soru56(r, f"{x} m² kaç cm²'dir?", bs(x * 10000), bsay(x * 10000, x * 100, x * 1000, x * 100000), f"1 m² = 100 cm · 100 cm = 10 000 cm². {x} · 10 000 = {bs(x * 10000)} cm².")
    if tip == 'dekar':
        return soru56(r, f"{x} dekarlık bir tarla kaç m²'dir?", bs(x * 1000), bsay(x * 1000, x * 100, x * 10000, x * 10), f"1 dekar = 1 000 m². {x} · 1 000 = {bs(x * 1000)} m².")
    if tip == 'hektar':
        return soru56(r, f"{x} hektarlık bir orman alanı kaç m²'dir?", bs(x * 10000), bsay(x * 10000, x * 1000, x * 100, x * 100000), f"1 hektar = 10 000 m². {x} · 10 000 = {bs(x * 10000)} m².")
    return soru56(r, f"{x} ar kaç m²'dir?", bs(x * 100), bsay(x * 100, x * 10, x * 1000, x * 10000), f"1 ar = 100 m². {x} · 100 = {bs(x * 100)} m².")
@konu(G6, 'Alan ölçme birimleri')
def _(r):
    a, b = r.randint(20, 90), r.randint(20, 90)
    A = a * b * 10
    if A % 1000: raise Atla
    return soru56(r, f"Kenarları {a * 10} m ve {b} m olan dikdörtgen biçimindeki bir tarlanın alanı kaç dekardır?", bs(A // 1000), bsay(A // 1000, A // 100, A // 10000 if A >= 10000 else A // 1000 + 3, A),
                f"Alan: {a * 10} · {b} = {bs(A)} m². 1 dekar = 1 000 m²: {bs(A)} ÷ 1 000 = {A // 1000} dekar.")

@konu(G6, 'Paralelkenar ve üçgenin alanı')
def _(r):
    a, h = r.randint(3, 25), r.randint(2, 20)
    if r.random() < .5:
        return soru56(r, f"Taban uzunluğu {a} cm ve bu tabana ait yüksekliği {h} cm olan paralelkenarın alanı kaç cm²'dir?", a * h, bsay(a * h, a * h // 2 if a * h % 2 == 0 else a * h + 1, 2 * (a + h), a + h),
                    f"Paralelkenarın alanı = taban · yükseklik = {a} · {h} = {a * h} cm².")
    if a * h % 2: raise Atla
    return soru56(r, f"Bir kenarı {a} cm ve bu kenara ait yüksekliği {h} cm olan üçgenin alanı kaç cm²'dir?", a * h // 2, bsay(a * h // 2, a * h, a + h, a * h // 2 + h),
                f"Üçgenin alanı = (taban · yükseklik) ÷ 2 = {a} · {h} ÷ 2 = {a * h // 2} cm².")
@konu(G6, 'Paralelkenar ve üçgenin alanı')
def _(r):
    a, h = r.randint(3, 20), r.randint(2, 20)
    A = a * h
    return soru56(r, f"Alanı {A} cm² olan bir paralelkenarın taban uzunluğu {a} cm'dir. Bu tabana ait yükseklik kaç cm'dir?", h, bsay(h, 2 * h, A - a, h + a),
                f"Yükseklik = alan ÷ taban = {A} ÷ {a} = {h} cm.")

@konu(G6, 'Çemberin uzunluğu')
def _(r):
    rr = r.randint(2, 30)
    if r.random() < .5:
        return soru56(r, f"Yarıçapı {rr} cm olan çemberin uzunluğu kaç cm'dir? (π = 3 alınız.)", 6 * rr, bsay(6 * rr, 3 * rr, 3 * rr * rr, 2 * rr),
                    f"Çevre = 2 · π · r = 2 · 3 · {rr} = {6 * rr} cm.")
    return soru56(r, f"Uzunluğu {6 * rr} cm olan çemberin yarıçapı kaç cm'dir? (π = 3 alınız.)", rr, bsay(rr, 2 * rr, 3 * rr, 6 * rr // 3),
                f"2 · 3 · r = {6 * rr} ⇒ r = {6 * rr} ÷ 6 = {rr} cm.")
@konu(G6, 'Çemberin uzunluğu')
def _(r):
    rr, n = r.randint(10, 50), r.randint(2, 20)
    L = 6 * rr * n
    return soru56(r, f"Yarıçapı {rr} cm olan bir bisiklet tekerleği {n} tam tur dönüyor. Bisiklet kaç cm yol alır? (π = 3 alınız.)", bs(L), bsay(L, 3 * rr * n, 6 * rr + n, 2 * rr * n),
                f"Bir tur = çember uzunluğu = 2 · 3 · {rr} = {6 * rr} cm. {n} tur: {6 * rr} · {n} = {bs(L)} cm.")

@konu(G6, 'Merkez açı ve yay uzunluğu')
def _(r):
    rr = r.randint(2, 20); a = r.choice([30, 45, 60, 90, 120, 150, 180, 240, 270, 300])
    C = 6 * rr
    if C * a % 360: raise Atla
    L = C * a // 360
    return soru56(r, f"Yarıçapı {rr} cm olan bir çemberde ölçüsü {a}° olan merkez açının gördüğü yayın uzunluğu kaç cm'dir? (π = 3 alınız.)", L, bsay(L, C, C - L, a // rr if a // rr != L else L + 3),
                f"Çember uzunluğu 2 · 3 · {rr} = {C} cm. Yay, çemberin {ks(Fr(a, 360))} kadarıdır: {C} · {ks(Fr(a, 360))} = {L} cm.")
@konu(G6, 'Merkez açı ve yay uzunluğu')
def _(r):
    k = r.choice([2, 3, 4, 5, 6, 8, 9, 10, 12])
    a = 360 // k
    return soru56(r, f"Bir çember {k} eş yaya bölünüyor. Her bir yayı gören merkez açının ölçüsü kaç derecedir?", a, bsay(a, 180 // k if 180 % k == 0 else a + 10, 360 - a, a * 2),
                f"Tam açı 360°: 360 ÷ {k} = {a}°.")
