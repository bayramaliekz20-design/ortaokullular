# 5. sınıf Matematik · 2. ünite: Sayılar ve Nicelikler (1)
# K1 Çok basamaklı sayılar · K2 Doğal sayılarla işlemler ve problemler
K = {}
S = sayi
BAS = ['birler', 'onlar', 'yüzler', 'binler', 'on binler', 'yüz binler', 'milyonlar', 'on milyonlar', 'yüz milyonlar', 'milyarlar']
OKU1 = ['', 'bir', 'iki', 'üç', 'dört', 'beş', 'altı', 'yedi', 'sekiz', 'dokuz']
OKU10 = ['', 'on', 'yirmi', 'otuz', 'kırk', 'elli', 'altmış', 'yetmiş', 'seksen', 'doksan']

def uc(n):
    y, o, b = n // 100, n // 10 % 10, n % 10
    return ((('' if y == 1 else OKU1[y] + ' ') + 'yüz ') if y else '') + (OKU10[o] + ' ' if o else '') + OKU1[b]

def oku(n):
    if n == 0: return 'sıfır'
    parca = []
    for ad, bol in (('milyar', 10**9), ('milyon', 10**6), ('bin', 10**3)):
        k = n // bol % 1000
        if k: parca.append(('' if (ad == 'bin' and k == 1) else uc(k).strip() + ' ') + ad)
    if n % 1000: parca.append(uc(n % 1000).strip())
    return ' '.join(' '.join(parca).split())

def rasgele(R, bas):
    return R.randint(10 ** (bas - 1), 10 ** bas - 1)

# ---------------- K1 Çok basamaklı sayılar ----------------
def k1_bdeger(R):
    n = rasgele(R, R.randint(5, 9)); t = str(n); i = R.randrange(len(t))
    if t[i] == '0': raise Atla()
    r = int(t[i]); v = r * 10 ** (len(t) - 1 - i)
    return q(f"{S(n)} sayısında soldan {i + 1}. sıradaki {r} rakamının basamak değeri kaçtır?", S(v), sec(R, S(v), [S(r), S(v * 10), S(v // 10) if v >= 10 else S(v * 100), S(r * 10 ** (len(t) - i))]),
             f"Basamak değeri = rakam × bulunduğu basamağın değeri. {r} rakamı {BAS[len(t) - 1 - i]} basamağındadır: {r} × {S(10 ** (len(t) - 1 - i))} = {S(v)}.")
def k1_basamak_adi(R):
    n = rasgele(R, R.randint(6, 9)); t = str(n); i = R.randrange(len(t) - 1)
    return q(f"{S(n)} sayısında soldan {i + 1}. rakam ({t[i]}) hangi basamaktadır?", BAS[len(t) - 1 - i].capitalize() + " basamağı", sec(R, BAS[len(t) - 1 - i].capitalize() + " basamağı", [b.capitalize() + " basamağı" for b in BAS[max(0, len(t) - 4):len(t) + 1]]),
             f"{len(t)} basamaklı sayıda basamaklar sağdan sola birler, onlar, yüzler, binler… diye sıralanır. Soldan {i + 1}. rakam {BAS[len(t) - 1 - i]} basamağındadır.")
def k1_okunus(R):
    n = rasgele(R, R.randint(5, 8))
    if '0' not in str(n)[1:]:
        t = list(str(n)); t[R.randint(1, len(t) - 1)] = '0'; n = int(''.join(t))
    yan = []
    t = str(n)
    for _ in range(8):
        u = list(t); i = R.randrange(len(u)); u[i] = str((int(u[i]) + R.randint(1, 8)) % 10)
        if u[0] != '0': yan.append(oku(int(''.join(u))))
    return q(f"{S(n)} sayısının okunuşu hangisidir?", oku(n), sec(R, oku(n), yan),
             f"Sayı sağdan sola üçerli bölüklere ayrılarak okunur: {S(n)} → {oku(n)}.")
def k1_yazilis(R):
    n = rasgele(R, R.randint(5, 9))
    yan = [S(int(str(n)[::-1])) if str(n)[-1] != '0' else S(n + 10), S(n + 10 ** R.randint(1, 4)), S(n // 10), S(n * 10)]
    return q(f"“{oku(n)}” sayısının rakamlarla yazılışı hangisidir?", S(n), sec(R, S(n), yan),
             f"Bölük bölük yazılır: {oku(n)} = {S(n)}.")
def k1_cozumle(R):
    n = rasgele(R, R.randint(4, 6)); t = str(n)
    parcalar = [f"{t[i]} × {S(10 ** (len(t) - 1 - i))}" if len(t) - 1 - i else f"{t[i]} × 1" for i in range(len(t)) if t[i] != '0']
    return q(f"{' + '.join(parcalar)} işleminin sonucu hangi sayıdır?", S(n), sec(R, S(n), [S(int(t[::-1])) if t[-1] != '0' else S(n + 1), S(n * 10), S(n + 100), S(n - 10 ** (len(t) - 2))]),
             f"Çözümlemedeki her terim bir basamak değerini gösterir; toplamları {S(n)} eder.")
def k1_yuvarla(R):
    n = rasgele(R, R.randint(5, 7)); k = R.choice([2, 3, 4]); b = 10 ** k
    y = (n + b // 2) // b * b
    if y == 0 or n < b: raise Atla()
    ad = {2: 'yüzlüğe', 3: 'binliğe', 4: 'on binliğe'}[k]
    return q(f"{S(n)} sayısı en yakın {ad} yuvarlanırsa hangi sayı elde edilir?", S(y), sec(R, S(y), [S(n // b * b) if n // b * b != y else S(y + b), S(y + b), S(y - b), S((n + 5 * b) // (10 * b) * 10 * b)]),
             f"Yuvarlanacak basamağın sağındaki rakama bakılır: 5 ya da daha büyükse bir artırılır, küçükse aynı kalır. {S(n)} → {S(y)}.")
def k1_buyuk(R):
    r = R.sample(range(10), R.randint(5, 7))
    if 0 in r and len(r) == 1: raise Atla()
    b = int(''.join(sorted(map(str, r), reverse=True)))
    k = sorted(map(str, r));
    if k[0] == '0': k[0], k[1] = k[1], k[0]
    kk = int(''.join(k))
    return q(f"{', '.join(map(str, r))} rakamlarının hepsi birer kez kullanılarak yazılabilecek en büyük sayı hangisidir?", S(b), sec(R, S(b), [S(kk), S(int(str(b)[::-1])) if str(b)[-1] != '0' else S(b - 9), S(int(str(b)[1] + str(b)[0] + str(b)[2:]))]),
             "En büyük sayı için rakamlar büyükten küçüğe sıralanır.")
def k1_kucuk(R):
    r = R.sample(range(10), R.randint(5, 7))
    if 0 not in r: r[R.randrange(len(r))] = 0
    k = sorted(map(str, r)); k[0], k[1] = k[1], k[0]; kk = int(''.join(k))
    s = ''.join(sorted(map(str, r)))
    return q(f"{', '.join(map(str, r))} rakamlarının hepsi birer kez kullanılarak yazılabilecek en küçük sayı hangisidir?", S(kk), sec(R, S(kk), [S(int(s[1:])) + ' (sıfır başta)', S(int(''.join(sorted(map(str, r), reverse=True)))), S(int(k[0] + k[2] + k[1] + ''.join(k[3:])))]),
             "En küçük sayı için rakamlar küçükten büyüğe dizilir; ancak 0 başa yazılamaz. Bu yüzden 0'dan sonraki en küçük rakam başa, 0 ikinci sıraya yazılır.")
def k1_fark_bd(R):
    n = rasgele(R, 7); t = str(n)
    ch = [c for c in set(t) if t.count(c) >= 2 and c != '0']
    if not ch: raise Atla()
    c = ch[0]; i = t.index(c); j = t.index(c, i + 1)
    a, b = int(c) * 10 ** (len(t) - 1 - i), int(c) * 10 ** (len(t) - 1 - j)
    return q(f"{S(n)} sayısındaki iki {c} rakamının basamak değerleri farkı kaçtır?", S(a - b), sec(R, S(a - b), [S(a + b), "0", S(a), S(a - b + 10 ** (len(t) - 1 - j))]),
             f"Soldaki {c}: {S(a)}, sağdaki {c}: {S(b)}. Fark {S(a)} − {S(b)} = {S(a - b)}. Aynı rakamın basamak değerleri, bulunduğu basamağa göre değişir.")
def k1_bolukler(R):
    n = rasgele(R, R.randint(7, 10)); t = str(n)
    m = n // 10 ** 6 % 1000; b = n // 1000 % 1000
    sor = R.choice(['milyonlar', 'binler'])
    v = m if sor == 'milyonlar' else b
    return q(f"{S(n)} sayısının {sor} bölüğündeki sayı kaçtır?", str(v), sec(R, v, [n % 1000, b if sor == 'milyonlar' else m, v + 1, v + 10]),
             f"Sağdan üçerli bölükler: birler bölüğü {n % 1000:03d}, binler bölüğü {b:03d}, milyonlar bölüğü {m}. {sor.capitalize()} bölüğündeki sayı {v}.")
def k1_aralik(R):
    a = rasgele(R, 5) // 1000 * 1000; d = R.choice([1000, 10000, 100])
    if a + 5 * d >= 10 ** 6: raise Atla()
    return q(f"{S(a)}, {S(a + d)}, {S(a + 2 * d)}, … diye devam eden sayı dizisinin 6. terimi kaçtır?", S(a + 5 * d), sec(R, S(a + 5 * d), [S(a + 6 * d), S(a + 4 * d), S(a + 5 * d + d // 10 if d >= 1000 else a + 50 * d)]),
             f"Dizi {S(d)}'er artıyor. 6. terim = ilk terim + 5 × {S(d)} = {S(a)} + {S(5 * d)} = {S(a + 5 * d)}.")
def k1_sayi_bul(R):
    m, b, y = R.randint(1, 99), R.randint(1, 999), R.randint(1, 999)
    n = m * 10 ** 6 + b * 1000 + y
    return q(f"Milyonlar bölüğünde {m}, binler bölüğünde {b}, birler bölüğünde {y} bulunan sayı hangisidir?", S(n), sec(R, S(n), [S(m * 10 ** 6 + y * 1000 + b), S(m * 10 ** 5 + b * 1000 + y), S(m * 10 ** 6 + b * 100 + y), S(n * 10)]),
             f"Her bölük üç basamaklıdır; eksik basamaklar 0 ile doldurulur: {m} | {b:03d} | {y:03d} → {S(n)}.")

K1_SABIT = [
 q("Sayıları okurken sağdan sola kaçarlı gruplara (bölüklere) ayırırız?", "3", ["2", "4", "10"], "Her bölükte birler, onlar, yüzler olmak üzere üç basamak bulunur."),
 q("Milyonlar bölüğünden sonra (solunda) gelen bölük hangisidir?", "Milyarlar", ["Binler", "Trilyonlar", "Yüz milyonlar"], "Bölükler sağdan sola: birler, binler, milyonlar, milyarlar."),
 q("Bir milyon kaç tane binden oluşur?", "1 000", ["100", "10 000", "1 000 000"], "1 000 000 ÷ 1 000 = 1 000."),
 q("En küçük 7 basamaklı doğal sayı hangisidir?", "1 000 000", ["999 999", "1 000 001", "9 999 999"], "7 basamaklı en küçük sayı, 1'in ardından altı tane 0 gelir: 1 000 000 (bir milyon)."),
]
K1_SABIT_C = [
 qs("Aşağıdaki ifadelerden hangileri doğrudur?<br>I. 5 basamaklı en büyük sayı ile 6 basamaklı en küçük sayı ardışıktır.<br>II. Bir sayının basamak sayısı, rakam sayısına eşittir.<br>III. 0 rakamının basamak değeri bulunduğu basamağa göre değişir.", ["I ve II", "I ve III", "II ve III", "I, II ve III"], 0,
    "99 999 + 1 = 100 000 (I doğru). Basamak sayısı rakam sayısıdır (II doğru). 0'ın basamak değeri her basamakta 0'dır (III yanlış)."),
 q("Rakamları birbirinden farklı 6 basamaklı en büyük çift sayı hangisidir?", "987 654", ["987 650", "999 998", "987 643"], "Rakamlar büyükten küçüğe dizilir: 987 654. Son rakam 4 çift olduğu için sayı çifttir."),
]

K[1] = {
 'kolay': uret(K1_SABIT + [k1_bdeger, k1_basamak_adi, k1_yazilis, k1_cozumle, k1_bolukler], 15),
 'zor': uret([k1_okunus, k1_yuvarla, k1_buyuk, k1_bdeger, k1_sayi_bul, k1_aralik, k1_cozumle, k1_yazilis], 15),
 'cokzor': uret(K1_SABIT_C + [k1_kucuk, k1_fark_bd, k1_yuvarla, k1_okunus, k1_sayi_bul, k1_aralik, k1_buyuk], 15),
}

# ---------------- K2 Doğal sayılarla işlemler ve problemler ----------------
def k2_topla(R):
    a, b = rasgele(R, R.randint(4, 6)), rasgele(R, R.randint(3, 5))
    return q(f"{S(a)} + {S(b)} işleminin sonucu kaçtır?", S(a + b), sec(R, S(a + b), [S(a + b + 10), S(a + b - 100), S(a + b + 1000), S(a - b)]),
             f"Basamaklar alt alta gelecek biçimde toplanır: {S(a)} + {S(b)} = {S(a + b)}.")
def k2_cikar(R):
    a, b = rasgele(R, R.randint(4, 6)), rasgele(R, R.randint(3, 4))
    return q(f"{S(a)} − {S(b)} işleminin sonucu kaçtır?", S(a - b), sec(R, S(a - b), [S(a - b + 10), S(a - b - 10), S(a + b), S(a - b + 100)]),
             f"{S(a)} − {S(b)} = {S(a - b)}. Kontrol: {S(a - b)} + {S(b)} = {S(a)}.")
def k2_carp(R):
    a, b = R.randint(12, 999), R.randint(11, 99)
    return q(f"{S(a)} × {b} işleminin sonucu kaçtır?", S(a * b), sec(R, S(a * b), [S(a * b + a), S(a * b - a), S(a * (b // 10) + a * (b % 10)), S(a * b + 10)]),
             f"{S(a)} × {b} = {S(a)} × {b // 10 * 10} + {S(a)} × {b % 10} = {S(a * (b // 10 * 10))} + {S(a * (b % 10))} = {S(a * b)}.")
def k2_bol(R):
    b, c = R.randint(3, 25), R.randint(12, 999)
    return q(f"{S(b * c)} ÷ {b} işleminin sonucu kaçtır?", S(c), sec(R, S(c), [S(c + 1), S(c - 1), S(c * 10), S(c + 10)]),
             f"{S(b * c)} ÷ {b} = {S(c)}. Kontrol: {S(c)} × {b} = {S(b * c)}.")
def k2_kalan(R):
    b, c = R.randint(3, 15), R.randint(10, 300); k = R.randint(1, b - 1)
    return q(f"{S(b * c + k)} ÷ {b} işleminde kalan kaçtır?", str(k), sec(R, k, [b - k, k + 1, 0, b, (k + 2) % b]),
             f"{b} × {c} = {S(b * c)}; {S(b * c + k)} − {S(b * c)} = {k}. Kalan, bölenden ({b}) küçük olmalıdır.")
def k2_zaman(R):
    tur = R.choice(['saat-dk', 'dk-sn', 'gün-saat'])
    n = R.randint(2, 12)
    if tur == 'saat-dk': s, v, c = f"{n} saat kaç dakikadır?", n * 60, "1 saat = 60 dakika"
    elif tur == 'dk-sn': s, v, c = f"{n} dakika kaç saniyedir?", n * 60, "1 dakika = 60 saniye"
    else: s, v, c = f"{n} gün kaç saattir?", n * 24, "1 gün = 24 saat"
    return q(s, str(v), sec(R, v, [n * 100, n * 10, v + 60 if tur != 'gün-saat' else v + 24, n * 12]),
             f"{c}: {n} × {60 if tur != 'gün-saat' else 24} = {v}.")
def k2_problem_topla(R):
    a, b = R.randint(1200, 9000), R.randint(300, 4000)
    yer = R.choice(['kütüphanede', 'okulda', 'fabrikada', 'depoda'])
    nes = {'kütüphanede': 'kitap', 'okulda': 'defter', 'fabrikada': 'şişe', 'depoda': 'koli'}[yer]
    return q(f"Bir {yer} {S(a)} {nes} vardı. {S(b)} {nes} daha getirildi. Toplam kaç {nes} oldu?", S(a + b), sec(R, S(a + b), [S(a - b), S(a + b + 100), S(a + b - 10), S(a + b + 1000)]),
             f"“Daha getirildi” toplama gerektirir: {S(a)} + {S(b)} = {S(a + b)}.")
def k2_problem_kalan(R):
    a, b, c = R.randint(4000, 9000), R.randint(500, 1800), R.randint(500, 1800)
    return q(f"Bir çiftçi {S(a)} kg buğday hasat etti. {S(b)} kg'ını sattı, {S(c)} kg'ını depoya koydu. Geriye kaç kg buğday kaldı?", S(a - b - c), sec(R, S(a - b - c), [S(a - b), S(a - c), S(a - b + c), S(a - b - c + 100)]),
             f"{S(a)} − {S(b)} − {S(c)} = {S(a - b - c)} kg.")
def k2_problem_carp(R):
    k, a = R.randint(12, 48), R.randint(15, 90)
    return q(f"Bir okulda {k} sınıf vardır ve her sınıfta {a} sıra bulunmaktadır. Okulda toplam kaç sıra vardır?", S(k * a), sec(R, S(k * a), [S(k + a), S(k * a + k), S(k * a - a), S(k * (a + 10))]),
             f"Eşit gruplar çarpma ile bulunur: {k} × {a} = {S(k * a)}.")
def k2_problem_bol(R):
    b, c = R.randint(6, 24), R.randint(15, 80)
    return q(f"{S(b * c)} ceviz {b} çocuğa eşit olarak paylaştırılıyor. Her çocuğa kaç ceviz düşer?", S(c), sec(R, S(c), [S(c + b), S(c * 2), S(b * c - b), S(c - 2)]),
             f"Eşit paylaştırma bölme ile bulunur: {S(b * c)} ÷ {b} = {S(c)}.")
def k2_oncelik(R):
    a, b, c, d = R.randint(10, 60), R.randint(2, 9), R.randint(2, 9), R.randint(2, 30)
    v = a + b * c - d
    if v < 0: raise Atla()
    return q(f"{a} + {b} × {c} − {d} işleminin sonucu kaçtır?", str(v), sec(R, v, [(a + b) * c - d, a + b * (c - d) if c > d else (a + b) * c + d, a + b + c - d, v + 10]),
             f"Önce çarpma yapılır: {b} × {c} = {b * c}. Sonra soldan sağa: {a} + {b * c} − {d} = {v}.")
def k2_iki_adim(R):
    f, n, p = R.randint(15, 60), R.randint(3, 9), R.randint(5, 20)
    para = f * n + p
    para = (para // 50 + 1) * 50 if para % 50 else para + 50
    return q(f"Ayşe tanesi {f} TL olan defterlerden {n} tane aldı. Kasaya {para} TL verdi. Kaç TL para üstü almalıdır?", str(para - f * n), sec(R, para - f * n, [para - f, f * n, para - f * n + 10, para - f * n - 5]),
             f"Defterlerin tutarı {f} × {n} = {f * n} TL. Para üstü {para} − {f * n} = {para - f * n} TL.")
def k2_ters(R):
    a, b = R.randint(100, 900), R.randint(100, 900)
    return q(f"Bir sayıya {b} eklenince {S(a + b)} elde ediliyor. Bu sayı kaçtır?", S(a), sec(R, S(a), [S(a + b + b), S(a + 10), S(a - 10), S(b)]),
             f"Toplamanın tersi çıkarmadır: {a + b} − {b} = {a}.")
def k2_ters_carp(R):
    a, b = R.randint(12, 99), R.randint(3, 15)
    return q(f"Bir sayının {b} katının 25 fazlası {ek(a * b + 25, 'dir')}. Bu sayı kaçtır?", str(a), sec(R, a, [a + 25, (a * b + 25) // b, a * b, a - 1]),
             f"Tersten gidilir: {a * b + 25} − 25 = {a * b}; {a * b} ÷ {b} = {a}.")
def k2_zaman_problem(R):
    h1, m1 = R.randint(7, 15), R.choice(range(0, 60, 5)); dk = R.randint(35, 170)
    t = h1 * 60 + m1 + dk; h2, m2 = t // 60, t % 60
    return q(f"Saat {h1}.{ek(m1, 'de').replace(str(m1), f'{m1:02d}', 1) if m1 else ek(h1, 'de').replace(str(h1), '00', 1)} başlayan bir film {dk} dakika sürdü. Film saat kaçta bitti?", f"{h2}.{m2:02d}", sec(R, f"{h2}.{m2:02d}", [f"{h1 + dk // 100}.{(m1 + dk % 100) % 60:02d}", f"{h2 + 1}.{m2:02d}", f"{h2}.{(m2 + 10) % 60:02d}", f"{h2 - 1}.{m2:02d}"]),
             f"{dk} dakika = {dk // 60} saat {dk % 60} dakika. {h1}.{m1:02d} + {dk // 60} sa {dk % 60} dk = {h2}.{m2:02d}.")
def k2_karma(R):
    k, a, s = R.randint(4, 9), R.randint(20, 48), R.randint(3, 6)
    t = k * a
    if t % s: raise Atla()
    return q(f"Bir manav {k} kasa elma aldı; her kasada {a} elma vardı. Elmaları her poşete {s} elma gelecek biçimde poşetlere koyarsa kaç poşet elma olur?", str(t // s), sec(R, t // s, [t, k * s, t // s + k, a // s * k if a // s * k != t // s else t // s + 2]),
             f"Önce toplam elma: {k} × {a} = {t}. Sonra poşet sayısı: {t} ÷ {s} = {t // s}.")
def k2_tahmin(R):
    a, b = R.randint(310, 890), R.randint(21, 79)
    ay, by = round(a, -2), round(b, -1)
    return q(f"{a} × {b} işleminin sonucunu yüzlüğe ve onluğa yuvarlayarak tahmin eden bir öğrenci hangi sonucu bulur?", S(ay * by), sec(R, S(ay * by), [S(a * b), S(ay * b), S(a * by), S((ay + 100) * by)]),
             f"{a} → {ay}, {b} → {by}. Tahmin: {ay} × {by} = {S(ay * by)}. (Gerçek sonuç {S(a * b)}.)")
def k2_eksik(R):
    a, b = R.randint(1000, 8000), R.randint(100, 900)
    return q(f"□ − {S(b)} = {S(a)} eşitliğinde □ yerine hangi sayı gelmelidir?", S(a + b), sec(R, S(a + b), [S(a - b), S(a + b + 10), S(a + b - 100), S(a)]),
             f"Eksilen = fark + çıkan: {S(a)} + {S(b)} = {S(a + b)}.")
def k2_bolme_problem(R):
    b, k = R.randint(25, 45), R.randint(3, 8); n = b * k + R.randint(1, b - 1)
    return q(f"Bir okuldaki {n} öğrenci, her birine {b} öğrenci binen otobüslerle geziye gidecek. En az kaç otobüs gerekir?", str(k + 1), sec(R, k + 1, [k, k + 2, n // 10, b // k if b // k not in (k, k + 1) else k + 3]),
             f"{n} ÷ {b} = {k}, kalan {n - b * k}. Kalan öğrenciler için bir otobüs daha gerekir: {k} + 1 = {k + 1}.")

K2_SABIT = [
 q("Problem çözme adımlarının doğru sırası hangisidir?", "Anla – plan yap – uygula – kontrol et", ["Uygula – anla – kontrol et – plan yap", "Plan yap – uygula – anla – kontrol et", "Kontrol et – plan yap – anla – uygula"], "Önce problemi anlarız, sonra plan yapar, uygular ve sonucu kontrol ederiz."),
 q("Çarpma ve toplamanın birlikte olduğu bir işlemde hangisi önce yapılır?", "Çarpma", ["Toplama", "Soldaki işlem", "Hangisi kolaysa"], "İşlem önceliğinde çarpma ve bölme, toplama ve çıkarmadan önce yapılır."),
 q("Bir bölme işleminde kalan için hangisi her zaman doğrudur?", "Kalan bölenden küçüktür.", ["Kalan bölenden büyüktür.", "Kalan bölüme eşittir.", "Kalan her zaman 0'dır."], "Kalan bölene eşit ya da büyük olsaydı bir kez daha bölme yapılabilirdi."),
]
K2_SABIT_C = [
 q("Bir bölme işleminde bölen 15, kalan 9'dur. Bölünen 15'e tam bölünecek hâle getirilmek istenirse bölünene en az kaç eklenmelidir?", "6", ["9", "15", "24"], "Kalan 9 olduğuna göre bölünen, 15'in bir katından 9 fazladır. Bir sonraki kata ulaşmak için 15 − 9 = 6 eklenmelidir."),
 q("Ardışık üç doğal sayının toplamı 252'dir. En büyük sayı kaçtır?", "85", ["84", "83", "86"], "Ortadaki sayı 252 ÷ 3 = 84'tür. Sayılar 83, 84, 85; en büyüğü 85."),
]

K[2] = {
 'kolay': uret(K2_SABIT + [k2_topla, k2_cikar, k2_carp, k2_bol, k2_zaman, k2_problem_topla], 15),
 'zor': uret([k2_kalan, k2_problem_kalan, k2_problem_carp, k2_problem_bol, k2_oncelik, k2_eksik, k2_zaman_problem, k2_ters], 15),
 'cokzor': uret(K2_SABIT_C + [k2_iki_adim, k2_ters_carp, k2_karma, k2_tahmin, k2_bolme_problem, k2_zaman_problem, k2_oncelik], 15),
}

U = {
 'kolay': uret([k1_bdeger, k1_basamak_adi, k1_yazilis, k1_cozumle, k1_bolukler, k2_topla, k2_cikar, k2_carp, k2_bol, k2_zaman, k2_problem_topla], 20),
 'zor': uret([k1_okunus, k1_yuvarla, k1_buyuk, k1_sayi_bul, k1_aralik, k2_kalan, k2_problem_kalan, k2_problem_carp, k2_oncelik, k2_eksik, k2_zaman_problem], 20),
 'cokzor': uret([k1_kucuk, k1_fark_bd, k1_yuvarla, k1_okunus, k2_iki_adim, k2_ters_carp, k2_karma, k2_tahmin, k2_bolme_problem, k2_zaman_problem, k1_sayi_bul], 20),
}
