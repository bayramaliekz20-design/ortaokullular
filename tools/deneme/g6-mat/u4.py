# 6. sınıf Matematik · 4. ünite: İstatistiksel Araştırma Süreci
# K1 Veri toplama, düzenleme, gösterme · K2 Veriyi yorumlama (aritmetik ortalama, açıklık)
K = {}
KAT = [("meyve", ["elma", "muz", "çilek", "kiraz", "portakal"]), ("spor", ["futbol", "voleybol", "basketbol", "yüzme", "tenis"]), ("renk", ["mavi", "kırmızı", "yeşil", "mor", "sarı"]),
       ("kitap türü", ["macera", "bilim kurgu", "masal", "şiir", "mizah"]), ("ders", ["Matematik", "Türkçe", "Fen", "Sosyal", "İngilizce"])]
def tablo(ks, vs, bas="Sıklık"): return "<br>".join(f"{k}: {v}" for k, v in zip(ks, vs))

# ---------------- K1 ----------------
def k1_toplam(R):
    ad, ks = R.choice(KAT); ks = R.sample(ks, 4); vs = [R.randint(2, 15) for _ in ks]
    return q(f"Bir sınıfta öğrencilere en sevdikleri {ad} sorulmuş ve sonuçlar sıklık tablosuna işlenmiştir:<br>{tablo(ks, vs)}<br>Ankete kaç öğrenci katılmıştır?", str(sum(vs)), sec(R, sum(vs), yakin(R, sum(vs), 6) + [max(vs) * 4]), f"Sıklıklar toplanır: {' + '.join(map(str, vs))} = {sum(vs)}.")
def k1_tepe(R):
    ad, ks = R.choice(KAT); ks = R.sample(ks, 4); vs = R.sample(range(3, 18), 4)
    i = vs.index(max(vs))
    return q(f"En sevilen {ad} sorusuna verilen cevaplar:<br>{tablo(ks, vs)}<br>En çok tercih edilen hangisidir?", ks[i], [k for j, k in enumerate(ks) if j != i], f"En büyük sıklık {vs[i]}: {ks[i]}.")
def k1_fark(R):
    ad, ks = R.choice(KAT); ks = R.sample(ks, 4); vs = R.sample(range(3, 25), 4)
    a, b = R.sample(range(4), 2); f = abs(vs[a] - vs[b])
    return q(f"Sıklık tablosu:<br>{tablo(ks, vs)}<br>“{ks[a]}” ile “{ks[b]}” seçen öğrenci sayıları arasındaki fark kaçtır?", str(f), sec(R, f, yakin(R, f, 5) + [vs[a] + vs[b]]), f"|{vs[a]} − {vs[b]}| = {f}.")
def k1_cetele(R):
    n = R.randint(7, 38); b, k = divmod(n, 5)
    return q(f"Bir çetele tablosunda {b} tane beşli grup ve {k} tane tek çizgi bulunmaktadır. Bu çetele kaç veriyi göstermektedir?" if k else f"Bir çetele tablosunda yalnızca {b} tane beşli grup bulunmaktadır. Bu çetele kaç veriyi göstermektedir?", str(n),
             sec(R, n, [b + k, b * 4 + k, b * 5, n + 5, n - 1, b * 10 + k]), f"Her beşli grup 5 veridir: {b} × 5 + {k} = {n}.")
def k1_ikili(R):
    ad, ks = R.choice(KAT); ks = R.sample(ks, 3); kz = [R.randint(2, 14) for _ in ks]; er = [R.randint(2, 14) for _ in ks]
    t = "<br>".join(f"{k}: kız {a}, erkek {b}" for k, a, b in zip(ks, kz, er)); i = R.randrange(3)
    tip = R.choice(["top", "fark", "kiz"])
    if tip == "top":
        x = kz[i] + er[i]; s = f"“{ks[i]}” seçen toplam öğrenci sayısı kaçtır?"; c = f"{kz[i]} + {er[i]} = {x}."
    elif tip == "fark":
        x = abs(sum(kz) - sum(er)); s = "Ankete katılan kız ve erkek öğrenci sayıları arasındaki fark kaçtır?"; c = f"Kız {sum(kz)}, erkek {sum(er)}; fark {x}."
    else:
        x = sum(kz); s = "Ankete kaç kız öğrenci katılmıştır?"; c = f"{' + '.join(map(str, kz))} = {x}."
    return q(f"İkili sütun grafiğinde gösterilen veriler şöyledir:<br>{t}<br>{s}", str(x), sec(R, x, yakin(R, x, 5) + [sum(kz) + sum(er)]), c)
def k1_yuzde(R):
    ad, ks = R.choice(KAT); ks = R.sample(ks, 4)
    while True:
        vs = [R.randint(2, 20) for _ in ks]
        if 100 % sum(vs) == 0 or sum(vs) in (20, 25, 40, 50, 80): break
    i = R.randrange(4); p = Fr(vs[i] * 100, sum(vs))
    if p.denominator != 1: raise Atla
    p = int(p)
    return q(f"Sıklık tablosu:<br>{tablo(ks, vs)}<br>Öğrencilerin yüzde kaçı “{ks[i]}” seçmiştir?", f"%{p}", sec(R, f"%{p}", [f"%{vs[i]}", f"%{p + 5}", f"%{p - 5}", f"%{100 - p}", f"%{p + 10}"]), f"{vs[i]}/{sum(vs)} = %{p}.")
def k1_eksik(R):
    ad, ks = R.choice(KAT); ks = R.sample(ks, 4); vs = [R.randint(2, 15) for _ in ks]; t = sum(vs); i = R.randrange(4)
    tt = "<br>".join(f"{k}: {'?' if j == i else v}" for j, (k, v) in enumerate(zip(ks, vs)))
    return q(f"Ankete katılan {t} öğrencinin cevapları:<br>{tt}<br>Soru işaretli yere hangi sayı gelmelidir?", str(vs[i]), sec(R, vs[i], yakin(R, vs[i], 5) + [t - vs[i]]), f"{t} − ({' + '.join(str(v) for j, v in enumerate(vs) if j != i)}) = {vs[i]}.")
K1_K = L([("Verileri sayarken her beş veriyi bir grup hâlinde gösteren tabloya ne ad verilir?", "Çetele tablosu", ["Sıklık tablosu", "Sütun grafiği", "Ağaç şeması"], "Çetelede 4 çizgi ve çapraz beşinci çizgiyle gruplanır."),
          ("Bir verinin kaç kez tekrar ettiğini gösteren sayıya ne denir?", "Sıklık", ["Açıklık", "Ortalama", "Toplam"], "Sıklık tekrar sayısıdır."),
          ("İki farklı grubun aynı kategorilerdeki verilerini karşılaştırmak için en uygun grafik hangisidir?", "İkili sütun grafiği", ["Tek sütun grafiği", "Çetele tablosu", "Resim"], "İkili sütun grafiği iki grubu yan yana gösterir.")])
K1_Z = L([("“Okulumuzdaki öğrenciler en çok hangi sporu seviyor?” sorusu için en uygun veri toplama yöntemi hangisidir?", "Anket", ["Deney", "Ölçüm", "Tahmin"], "Görüş ve tercihler anketle toplanır."),
          ("Hangisi bir istatistiksel araştırma sorusu değildir?", "Benim boyum kaç cm?", ["Sınıfımızdaki öğrencilerin boy uzunlukları nasıl dağılıyor?", "Okulumuzdaki öğrenciler günde kaç saat uyuyor?", "Sınıfımızda en çok hangi meyve seviliyor?"], "Tek bir kişiye ait tek cevaplı soru istatistiksel değildir; değişkenlik beklenmez.")])
K1_C = L([("Bir araştırmada yalnızca basketbol takımındaki öğrencilere “En sevdiğiniz spor hangisi?” diye sorulup sonuç tüm okul için genellenirse hangi hata yapılmış olur?", "Örneklem okulu temsil etmiyor.", ["Grafik yanlış çizilmiş.", "Veriler çok fazla.", "Soru açık değil."], "Seçilen grup taraflı olduğundan sonuç genellenemez.")])
K[1] = {
 'kolay': uret(K1_K + [k1_toplam, k1_tepe, k1_cetele], 15, tavan=4),
 'zor': uret(K1_Z + [k1_fark, k1_ikili, k1_eksik, k1_cetele, k1_toplam], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_yuzde, k1_ikili, k1_eksik, k1_fark], 15, tavan=4),
}

# ---------------- K2 Ortalama ve açıklık ----------------
def liste(R, n, lo, hi, tam=True):
    while True:
        xs = [R.randint(lo, hi) for _ in range(n)]
        if not tam or sum(xs) % n == 0: return xs
def k2_ort(R):
    n = R.randint(4, 6); xs = liste(R, n, 5, 40); o = sum(xs) // n
    return q(f"{', '.join(map(str, xs))} veri grubunun aritmetik ortalaması kaçtır?", str(o), sec(R, o, yakin(R, o, 4) + [sum(xs), max(xs) - min(xs)]), f"Toplam {sum(xs)}, veri sayısı {n}: {sum(xs)} ÷ {n} = {o}.")
def k2_acik(R):
    n = R.randint(5, 7); xs = liste(R, n, 10, 90, False); a = max(xs) - min(xs)
    return q(f"{', '.join(map(str, xs))} veri grubunun açıklığı kaçtır?", str(a), sec(R, a, yakin(R, a, 5) + [max(xs), max(xs) + min(xs)]), f"Açıklık = en büyük − en küçük = {max(xs)} − {min(xs)} = {a}.")
def k2_eksik(R):
    n = R.randint(4, 6); o = R.randint(10, 40); xs = [R.randint(o - 8, o + 8) for _ in range(n - 1)]; x = o * n - sum(xs)
    if x <= 0: raise Atla
    return q(f"{n} sayının aritmetik ortalaması {ek(o, 'dir')}. Bu sayılardan {n - 1} tanesi {', '.join(map(str, xs))} ise diğer sayı kaçtır?", str(x), sec(R, x, yakin(R, x, 5) + [o]), f"Toplam {o} × {n} = {o * n}; {o * n} − {sum(xs)} = {x}.")
def k2_yeni(R):
    n = R.randint(4, 8); o = R.randint(10, 30); y = R.randint(o + 2, o + 20); t = o * n + y
    if t % (n + 1): raise Atla
    yo = t // (n + 1)
    return q(f"{n} öğrencinin puan ortalaması {ek(o, 'dir')}. Gruba puanı {y} olan bir öğrenci katılırsa yeni ortalama kaç olur?",
             str(yo), sec(R, yo, yakin(R, yo, 4) + [(o + y) // 2]), f"Eski toplam {o} × {n} = {o * n}; yeni toplam {o * n} + {y} = {t}; {t} ÷ {n + 1} = {yo}.")
def k2_grafik(R):
    gun = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"]; xs = liste(R, 5, 8, 40)
    t = "<br>".join(f"{g}: {x} kitap" for g, x in zip(gun, xs))
    return q(f"Bir kütüphaneden bir hafta boyunca ödünç alınan kitap sayıları:<br>{t}<br>Günlük ortalama kaç kitap ödünç alınmıştır?", str(sum(xs) // 5), sec(R, sum(xs) // 5, yakin(R, sum(xs) // 5, 4) + [sum(xs)]), f"{sum(xs)} ÷ 5 = {sum(xs) // 5}.")
def k2_kiyas(R):
    a = liste(R, 5, 40, 90); b = liste(R, 5, 40, 90); ad = R.sample(["Ayşe", "Mert", "Ece", "Kaan", "Selin", "Emre"], 2)
    ra, rb = max(a) - min(a), max(b) - min(b)
    if ra == rb: raise Atla
    d = ad[0] if ra < rb else ad[1]
    return q(f"İki öğrencinin beş sınavdaki puanları:<br>{ad[0]}: {', '.join(map(str, a))}<br>{ad[1]}: {', '.join(map(str, b))}<br>Puanları daha az değişkenlik gösteren (daha istikrarlı) öğrenci kimdir?", d, [ad[1] if d == ad[0] else ad[0], "İkisi eşittir.", "Ortalaması büyük olan"],
             f"Açıklıklar: {ad[0]} {ra}, {ad[1]} {rb}. Açıklığı küçük olan daha istikrarlıdır: {d}.")
def k2_acik_eksik(R):
    xs = sorted(R.sample(range(10, 60), 4)); a = R.randint(xs[-1] - xs[0] + 3, xs[-1] - xs[0] + 25); x = xs[0] + a
    return q(f"{', '.join(map(str, xs))} ve x verilerinden oluşan grubun açıklığı {a} olup x en büyük veridir. x kaçtır?", str(x), sec(R, x, yakin(R, x, 5) + [a, xs[-1] + a]), f"x en büyük olduğundan x − {xs[0]} = {a} → x = {x}.")
def k2_iki_grup(R):
    n1, n2 = R.randint(10, 25), R.randint(10, 25); o1, o2 = R.randint(60, 90), R.randint(60, 90); t = n1 * o1 + n2 * o2
    if t % (n1 + n2): raise Atla
    o = t // (n1 + n2)
    return q(f"Puan ortalaması {o1} olan {n1} kişilik A sınıfı ile puan ortalaması {o2} olan {n2} kişilik B sınıfı birleştiriliyor. Tüm öğrencilerin puan ortalaması kaçtır?", str(o), sec(R, o, yakin(R, o, 4) + [(o1 + o2) // 2]), f"Toplam puan {n1}·{o1} + {n2}·{o2} = {t}; {t} ÷ {n1 + n2} = {o}.")
K2_K = L([("Bir veri grubundaki en büyük değer ile en küçük değer arasındaki farka ne denir?", "Açıklık", ["Aritmetik ortalama", "Sıklık", "Tepe değer"], "Açıklık = en büyük − en küçük."),
          ("Aritmetik ortalama nasıl hesaplanır?", "Veriler toplanıp veri sayısına bölünür.", ["En büyük veri en küçüğe bölünür.", "Veriler çarpılır.", "En büyük ile en küçük toplanır."], "Ortalama = toplam ÷ veri sayısı.")])
K2_C = L([("Bir veri grubundaki bütün verilere 5 eklenirse aritmetik ortalama ve açıklık nasıl değişir?", "Ortalama 5 artar, açıklık değişmez.", ["İkisi de 5 artar.", "Ortalama değişmez, açıklık 5 artar.", "İkisi de değişmez."], "Hepsi aynı miktarda kaydığı için aralarındaki fark (açıklık) değişmez."),
          ("Bir sınıfın not ortalaması 70 ise aşağıdakilerden hangisi kesinlikle doğrudur?", "Notların toplamı öğrenci sayısının 70 katıdır.", ["Herkes 70 almıştır.", "En düşük not 70'tir.", "Açıklık 70'tir."], "Ortalama, toplamın veri sayısına bölümüdür.")])
K[2] = {
 'kolay': uret(K2_K + [k2_ort, k2_acik, k2_grafik], 15, tavan=5),
 'zor': uret([k2_eksik, k2_yeni, k2_kiyas, k2_ort, k2_acik, k2_grafik], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_iki_grup, k2_acik_eksik, k2_kiyas, k2_eksik, k2_yeni], 15, tavan=4),
}

U = {
 'kolay': uret([k1_toplam, k1_tepe, k1_cetele, k2_ort, k2_acik, k2_grafik], 20, tavan=4),
 'zor': uret([k1_fark, k1_ikili, k1_eksik, k2_eksik, k2_yeni, k2_kiyas, k2_ort], 20, tavan=3),
 'cokzor': uret([k1_yuzde, k1_ikili, k1_eksik, k2_iki_grup, k2_acik_eksik, k2_kiyas, k2_eksik, k2_yeni], 20, tavan=3),
}
