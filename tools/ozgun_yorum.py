# Yeni nesil yorum soruları: tablo, grafik ve deney okuma. Sayılar her üretimde yeniden seçilir, cevaplar hesaplanır.
# ozgun_bilgi2.py'nin sonunda exec edilir (soru, say_soru, Atla, YENI hazırdır). Grafik çizimi yaz_ozgun_mat.py'den alınır.
_m = open(f'{kok}/tools/yaz_ozgun_mat.py', encoding='utf-8').read()
exec(_m[_m.index('def tablo('):_m.index('class Atla')])

AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
HARF = ['K', 'L', 'M', 'N']

def farkli(r, n, alt, ust, adim):
    return r.sample(range(alt, ust + 1, adim), n)

def gyorum(baslik, etiketler, birim, alt, ust, adim, cizgi=False, n=5):
    """Sütun ya da çizgi grafiğinden 'hangisi söylenebilir / söylenemez' ve fark soruları."""
    def f(r):
        E = r.choice(etiketler) if isinstance(etiketler[0], list) else etiketler
        if len(E) > n:
            i = r.randint(0, len(E) - n); E = E[i:i + n]
        V = farkli(r, len(E), alt, ust, adim)
        fig = (line_chart if cizgi else bars)(f'{baslik} ({birim})', E, V)
        im, ia = V.index(max(V)), V.index(min(V))
        a, b = r.sample(range(len(E)), 2)
        if V[a] < V[b]: a, b = b, a
        fk, top = V[a] - V[b], sum(V)
        if r.random() < .3:
            return say_soru(r, fig + f"Grafiğe göre {E[a]} ile {E[b]} değerleri arasındaki fark kaç {birim}?", fk,
                            [fk + adim, fk - adim, V[a] + V[b], V[a], fk + 2 * adim], f"{V[a]} − {V[b]} = {fk} {birim}.")
        D = [f"{E[im]}, grafikteki en yüksek değere sahiptir.", f"{E[ia]}, grafikteki en düşük değere sahiptir.",
             f"{E[a]} değeri, {E[b]} değerinden {fk} {birim} fazladır.", f"Grafikteki değerlerin toplamı {top} {birim} eder."]
        Y = [f"{E[j]}, grafikteki en yüksek değere sahiptir." for j in range(len(E)) if j != im][:2] + \
            [f"{E[j]}, grafikteki en düşük değere sahiptir." for j in range(len(E)) if j != ia][:2] + \
            [f"{E[a]} değeri, {E[b]} değerinden {fk + adim} {birim} fazladır.", f"Grafikteki değerlerin toplamı {top + adim} {birim} eder."]
        ac = f"Grafikteki değerler: " + ', '.join(f"{e} {v}" for e, v in zip(E, V)) + '.'
        if r.random() < .5:
            return soru(r, fig + "Grafiğe göre aşağıdakilerden hangisi <b>söylenebilir</b>?", r.choice(D), Y, ac)
        y = r.choice(Y); q = soru(r, fig + "Grafiğe göre aşağıdakilerden hangisi <b>söylenemez</b>?", y, D, ac)
        return q
    return f

# ---------------------------------------------------------------- deney değişkenleri
DENEY = {
 'yay': ('Aynı yaya farklı kütleler asılarak yayın uzama miktarı ölçülüyor.', 'Asılan kütle', 'Yayın uzama miktarı', 'Kullanılan yay'),
 'surtunme': ('Aynı tahta takoz farklı yüzeyler üzerinde çekilerek sürtünme kuvveti ölçülüyor.', 'Yüzeyin cinsi', 'Sürtünme kuvveti', 'Takozun kütlesi'),
 'golge': ('Işık kaynağı ile cisim arasındaki uzaklık değiştirilerek perdedeki gölgenin boyu ölçülüyor.', 'Kaynak ile cisim arasındaki uzaklık', 'Gölgenin boyu', 'Cismin büyüklüğü'),
 'pil': ('Aynı ampule farklı sayıda özdeş pil bağlanarak ampulün parlaklığı gözleniyor.', 'Pil sayısı', 'Ampulün parlaklığı', 'Ampulün türü'),
 'erime': ('Özdeş buz parçaları farklı sıcaklıktaki ortamlara konup erime süreleri ölçülüyor.', 'Ortamın sıcaklığı', 'Erime süresi', 'Buz parçasının kütlesi'),
 'tel': ('Aynı cins ve kalınlıktaki teller farklı uzunluklarda devreye bağlanıp ampulün parlaklığı gözleniyor.', 'Telin uzunluğu', 'Ampulün parlaklığı', 'Telin cinsi'),
 'yogunluk': ('Eşit hacimli farklı sıvıların kütleleri terazide ölçülüyor.', 'Sıvının cinsi', 'Sıvının kütlesi', 'Sıvıların hacmi'),
 'cozunme': ('Eşit miktardaki suya farklı sıcaklıklarda eşit miktar şeker atılıp çözünme süresi ölçülüyor.', 'Suyun sıcaklığı', 'Çözünme süresi', 'Şeker miktarı'),
 'mercek': ('Aynı mercek farklı uzaklıklardaki bir mumdan gelen ışığa tutulup oluşan görüntünün büyüklüğü inceleniyor.', 'Mumun merceğe uzaklığı', 'Görüntünün büyüklüğü', 'Kullanılan mercek'),
 'basinc': ('Aynı tuğla farklı yüzeyleri üzerine kuma konup kumdaki batma derinliği ölçülüyor.', 'Tuğlanın kuma değen yüzey alanı', 'Batma derinliği', 'Tuğlanın ağırlığı'),
 'fotosentez': ('Su içindeki bir su bitkisine farklı uzaklıklardan ışık tutulup dakikada çıkan kabarcık sayısı sayılıyor.', 'Işık kaynağının uzaklığı', 'Kabarcık (oksijen) sayısı', 'Bitkinin türü'),
 'asit': ('Farklı çözeltilere turnusol kâğıdı batırılarak kâğıdın rengi gözleniyor.', 'Çözeltinin cinsi', 'Turnusol kâğıdının rengi', 'Kullanılan kâğıt türü'),
}
def deney(*anahtar):
    def f(r):
        k = r.choice(anahtar); d, bag, bagli, kontrol = DENEY[k]
        tur, dogru = r.choice([('bağımsız değişken (değiştirilen)', bag), ('bağımlı değişken (ölçülen)', bagli), ('kontrol edilen değişken (sabit tutulan)', kontrol)])
        baska = [x for kk, v in DENEY.items() if kk != k for x in v[1:]]
        yanlis = [x for x in (bag, bagli, kontrol) if x != dogru] + r.sample(baska, 2)
        return soru(r, f"<p><b>Deney:</b> {d}</p>Bu deneyde <b>{tur}</b> hangisidir?", dogru, yanlis,
                    f"Bağımsız: {bag}. Bağımlı: {bagli}. Kontrol: {kontrol}.")
    return f

# ---------------------------------------------------------------- Fen tablo ve grafikleri
def yay_tablo(r):
    k = r.choice([2, 3, 4, 5]); F = r.sample(range(1, 7), 3); F.sort(); x = r.choice([f for f in range(2, 11) if f not in F])
    return say_soru(r, tablo(['Uygulanan kuvvet (N)'] + F, ['Yayın uzaması (cm)'] + [k * f for f in F]) + f"Tablodaki yaya {x} N'luk kuvvet uygulanırsa yay kaç cm uzar?",
                    k * x, [k * x + k, k * x - k, k + x, x * (k + 1), k * x + 2 * k], f"Her 1 N için {k} cm uzuyor: {x} × {k} = {k * x} cm.")

def isinma(r):
    t0, s = r.choice([(20, 20), (40, 20), (60, 20), (20, 40), (40, 30), (70, 15)])
    T = []; t = t0
    for _ in range(7): T.append(min(t, 100)); t += s
    dk = T.index(100)
    fig = line_chart('Isıtılan suyun sıcaklığı (°C)', [f'{i}. dk' for i in range(7)], T)
    if r.random() < .5:
        return say_soru(r, fig + "Su kaçıncı dakikada kaynamaya başlamıştır?", dk, [dk + 1, dk - 1, dk + 2, 6], f"Sıcaklık {dk}. dakikada 100 °C'ye ulaşıp sabit kalıyor; kaynama başlamıştır.")
    return soru(r, fig + f"Grafiğe göre {dk}. dakikadan sonra suyun sıcaklığı için ne söylenebilir?", 'Kaynama süresince sabit kalır',
                ['Artmaya devam eder', 'Azalır', 'Önce azalır sonra artar'], 'Saf maddelerin hâl değişimi sırasında sıcaklık sabit kalır.')

def surat_tablo(r):
    while True:
        X = [(r.choice([60, 80, 100, 120, 150, 200, 240, 300]), r.choice([2, 4, 5, 10])) for _ in range(4)]
        V = [y / z for y, z in X]
        if len(set(V)) == 4 and all(v == int(v) for v in V): break
    i = V.index(max(V)) if r.random() < .6 else V.index(min(V)); en = 'en süratli' if V[i] == max(V) else 'en yavaş'
    return soru(r, tablo(['Araç', 'Alınan yol (m)', 'Geçen süre (s)'], *[[h, y, z] for h, (y, z) in zip(HARF, X)]) + f"Tabloya göre {en} hareket eden araç hangisidir?",
                HARF[i], [h for h in HARF if h != HARF[i]], 'Sürat = yol ÷ zaman: ' + ', '.join(f'{h}: {int(v)} m/s' for h, v in zip(HARF, V)) + '.')

def yogunluk_tablo(r):
    while True:
        X = [(r.choice([20, 30, 40, 50, 60, 80, 90, 100, 120]), r.choice([10, 20, 40, 50, 60])) for _ in range(4)]
        D = [m / v for m, v in X]
        if len(set(D)) == 4 and sum(d < 1 for d in D) == 1: break
    s = tablo(['Cisim', 'Kütle (g)', 'Hacim (cm³)'], *[[h, m, v] for h, (m, v) in zip(HARF, X)])
    ac = 'Yoğunluk = kütle ÷ hacim: ' + ', '.join(f'{h}: {sayi(d)} g/cm³' for h, d in zip(HARF, D)) + '. Suyun yoğunluğu 1 g/cm³tür.'
    if r.random() < .5:
        i = [d < 1 for d in D].index(True)
        return soru(r, s + "Bu cisimler suya bırakılırsa hangisi yüzer? (Suyun yoğunluğu 1 g/cm³)", HARF[i], [h for h in HARF if h != HARF[i]], ac)
    i = D.index(max(D))
    return soru(r, s + "Tabloya göre yoğunluğu en büyük olan cisim hangisidir?", HARF[i], [h for h in HARF if h != HARF[i]], ac)

def is_tablo(r):
    ad = ['Ali', 'Elif', 'Can', 'Zeynep']
    while True:
        X = [(r.choice([10, 20, 25, 40, 50]), r.choice([2, 3, 4, 5, 6])) for _ in range(4)]; W = [f * x for f, x in X]
        if len(set(W)) == 4: break
    i = W.index(max(W))
    return soru(r, tablo(['Öğrenci', 'Uyguladığı kuvvet (N)', 'Kutunun kuvvet yönünde aldığı yol (m)'], *[[a, f, x] for a, (f, x) in zip(ad, X)]) +
                "Tabloya göre en fazla iş yapan öğrenci kimdir?", ad[i], [a for a in ad if a != ad[i]], 'İş = kuvvet × yol: ' + ', '.join(f'{a}: {w} J' for a, w in zip(ad, W)) + '.')

def cozunurluk(r):
    b, s = r.choice([(20, 10), (30, 10), (10, 20), (36, 4), (40, 5)])
    T = [0, 20, 40, 60]; C = [b + s * i for i in range(4)]
    fig = line_chart('100 g suda çözünen en fazla madde (g) – sıcaklık (°C)', [str(t) for t in T], C)
    i = r.randint(0, 3)
    if r.random() < .5:
        return say_soru(r, fig + f"{T[i]} °C'deki 200 g suda bu maddeden en fazla kaç g çözünür?", 2 * C[i], [C[i], 2 * C[i] + s, C[i] + s, 4 * C[i]], f"100 g suda {C[i]} g çözünürse 200 g suda {2 * C[i]} g çözünür.")
    return soru(r, fig + "Grafiğe göre aşağıdakilerden hangisi söylenebilir?", 'Sıcaklık arttıkça bu maddenin sudaki çözünürlüğü artar',
                ['Sıcaklık arttıkça çözünürlük azalır', 'Çözünürlük sıcaklıktan etkilenmez', 'Madde 60 °C\'de hiç çözünmez'], 'Grafik sürekli yükseliyor.')

def basinc_tablo(r):
    while True:
        X = [(r.choice([20, 40, 60, 80, 100, 120]), r.choice([1, 2, 4, 5])) for _ in range(4)]; P = [g / a for g, a in X]
        if len(set(P)) == 4: break
    i = P.index(max(P)) if r.random() < .5 else P.index(min(P)); en = 'en büyük' if P[i] == max(P) else 'en küçük'
    return soru(r, tablo(['Cisim', 'Ağırlık (N)', 'Yere değen yüzey alanı (m²)'], *[[h, g, a] for h, (g, a) in zip(HARF, X)]) +
                f"Tabloya göre zemine {en} basıncı uygulayan cisim hangisidir?", HARF[i], [h for h in HARF if h != HARF[i]],
                'Basınç = ağırlık ÷ yüzey alanı: ' + ', '.join(f'{h}: {sayi(p)} Pa' for h, p in zip(HARF, P)) + '.')

def ph_tablo(r):
    while True:
        P = r.sample([1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13], 4)
        if sum(p > 7 for p in P) == 1 or sum(p < 7 for p in P) == 1: break
    s = tablo(['Çözelti'] + HARF, ['pH'] + P)
    ac = 'pH 7\'den küçükse asit, büyükse bazdır; asitte pH küçüldükçe asitlik artar.'
    if sum(p > 7 for p in P) == 1:
        i = [p > 7 for p in P].index(True); return soru(r, s + "Tablodaki çözeltilerden hangisi bazdır?", HARF[i], [h for h in HARF if h != HARF[i]], ac)
    i = [p < 7 for p in P].index(True); return soru(r, s + "Tablodaki çözeltilerden hangisi asittir?", HARF[i], [h for h in HARF if h != HARF[i]], ac)

def fotosentez_grafik(r):
    U = [10, 20, 30, 40]; b = r.choice([40, 48, 60]); s = r.choice([8, 10, 12])
    fig = bars('Işık kaynağının uzaklığına göre dakikadaki kabarcık sayısı', [f'{u} cm' for u in U], [b - s * i for i in range(4)])
    return soru(r, fig + "Grafiğe göre ışık kaynağı bitkiden uzaklaştıkça ne olur?", 'Fotosentez hızı (oksijen üretimi) azalır',
                ['Fotosentez hızı artar', 'Fotosentez hızı değişmez', 'Bitki karbondioksit üretmeye başlar'], 'Kabarcık sayısı azalıyor: ışık azaldıkça fotosentez yavaşlar.')

# ---------------------------------------------------------------- Sosyal tablo ve grafikleri
def yogunluk_nufus(r):
    while True:
        X = [(r.choice([200, 300, 400, 500, 600, 800, 900, 1000, 1200]) * 1000, r.choice([2, 4, 5, 8, 10]) * 1000) for _ in range(4)]
        D = [n // a for n, a in X]
        if len(set(D)) == 4 and all(n % a == 0 for n, a in X): break
    s = tablo(['Şehir', 'Nüfus (kişi)', 'Yüz ölçümü (km²)'], *[[h, f'{n:,}'.replace(',', '.'), f'{a:,}'.replace(',', '.')] for h, (n, a) in zip(HARF, X)])
    ac = 'Nüfus yoğunluğu = nüfus ÷ yüz ölçümü: ' + ', '.join(f'{h}: {d} kişi/km²' for h, d in zip(HARF, D)) + '.'
    if r.random() < .5:
        i = D.index(max(D)); return soru(r, s + "Tabloya göre nüfus yoğunluğu en fazla olan şehir hangisidir?", HARF[i], [h for h in HARF if h != HARF[i]], ac)
    i = r.randint(0, 3)
    return say_soru(r, s + f"{HARF[i]} şehrinin nüfus yoğunluğu kaç kişi/km²dir?", D[i], [D[i] * 10, D[i] + 50, D[i] // 2, D[i] * 2], ac)

def olcek(r):
    N = r.choice([100000, 200000, 250000, 500000, 1000000]); cm = r.randint(2, 9); km = N * cm // 100000
    return say_soru(r, f"1/{N:,} ölçekli bir haritada iki şehir arasındaki uzaklık {cm} cm'dir.".replace(',', '.') + " Bu iki şehir arasındaki gerçek uzaklık kaç km'dir?",
                    km, [km * 10, km / 10 if km % 10 == 0 else km + cm, cm * 10, km + N // 100000], f"Haritada 1 cm = {N // 100000} km. {cm} × {N // 100000} = {km} km.")

def artis_cizgi(baslik, birim):
    def f(r):
        Y = [str(2019 + i) for i in range(6)]
        while True:
            V = [r.choice(range(20, 101, 5)) for _ in range(6)]
            A = [V[i + 1] - V[i] for i in range(5)]
            if len(set(V)) == 6 and A.count(max(A)) == 1 and max(A) > 0: break
        i = A.index(max(A))
        return soru(r, line_chart(f'{baslik} ({birim})', Y, V) + "Grafiğe göre en fazla artış hangi yıllar arasında olmuştur?", f"{Y[i]}-{Y[i + 1]}",
                    [f"{Y[j]}-{Y[j + 1]}" for j in range(5) if j != i], 'Yıllık değişimler: ' + ', '.join(f"{Y[j]}-{Y[j + 1]}: {A[j]:+d}" for j in range(5)) + '.')
    return f

# ---------------------------------------------------------------- üniteleri bağla
KITAP = ['Ali', 'Elif', 'Mert', 'Zeynep', 'Kerem', 'Defne']
YORUM = {
 ('fen', 5): {2: [yay_tablo, yay_tablo, deney('yay', 'surtunme')], 4: [deney('golge')], 5: [isinma, isinma, deney('erime')], 6: [deney('pil', 'tel')]},
 ('fen', 6): {2: [surat_tablo, surat_tablo], 5: [yogunluk_tablo, yogunluk_tablo, deney('yogunluk')], 6: [deney('tel', 'pil')]},
 ('fen', 7): {2: [is_tablo, is_tablo], 4: [deney('mercek')], 5: [cozunurluk, cozunurluk, deney('cozunme')]},
 ('fen', 8): {3: [basinc_tablo, basinc_tablo, deney('basinc')], 4: [ph_tablo, ph_tablo, deney('asit')], 6: [fotosentez_grafik, deney('fotosentez')]},
 ('sos', 5): {2: [gyorum('Bir şehrin aylık yağış miktarı', AYLAR, 'mm', 10, 120, 5, n=6)], 5: [gyorum('Bir köyün yıllık ürün miktarı', ['Buğday', 'Arpa', 'Mısır', 'Ayçiçeği', 'Pancar'], 'ton', 20, 200, 10), gyorum('Bir ailenin aylık giderleri', ['Kira', 'Mutfak', 'Fatura', 'Ulaşım', 'Eğitim'], 'TL', 100, 600, 25)]},
 ('sos', 6): {2: [yogunluk_nufus, yogunluk_nufus, olcek, olcek], 5: [gyorum('Bir ilin yıllık ürün miktarı', ['Pamuk', 'Buğday', 'Mısır', 'Narenciye', 'Sebze'], 'bin ton', 10, 150, 5)]},
 ('sos', 7): {2: [gyorum('Ülkelere göre ihracat', ['Almanya', 'İngiltere', 'Irak', 'İtalya', 'ABD'], 'milyar $', 2, 25, 1)], 5: [artis_cizgi('Bir fabrikanın yıllık üretimi', 'bin adet'), artis_cizgi('Bir ilçenin yıllık süt üretimi', 'bin ton')]},
 ('tr', 5): {6: [gyorum('Öğrencilerin günlük ekran süresi', KITAP, 'dakika', 30, 180, 10), gyorum('Öğrencilerin haftalık spor süresi', KITAP, 'dakika', 30, 300, 15)]},
 ('tr', 6): {5: [gyorum('Bir sınıfın aylara göre okuduğu kitap sayısı', AYLAR[8:] + AYLAR[:6], 'kitap', 5, 60, 1, cizgi=True)]},
 ('tr', 7): {5: [gyorum('Öğrencilerin bir ayda okuduğu kitap sayısı', KITAP, 'kitap', 1, 15, 1)]},
 ('tr', 8): {5: [gyorum('Bir okulda en çok kullanılan uygulamalar (öğrenci sayısı)', ['Sözlük', 'Harita', 'Takvim', 'Hesap', 'Notlar'], 'öğrenci', 10, 120, 5), artis_cizgi('Bir kütüphanenin yıllık ziyaretçi sayısı', 'bin kişi')]},
}
for anah, b in YORUM.items():
    for u, ks in b.items(): YENI[anah].setdefault(u, []).extend(ks)
