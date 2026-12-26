# 5. sınıf Matematik · 5. ünite: İstatistiksel Araştırma Süreci
# K1 Araştırma sorusu ve veri toplama · K2 Veriyi görselleştirme ve yorumlama
K = {}

KONULAR = [
 ("Sınıftaki öğrencilerin en sevdiği meyve", "Meyve", ["Elma", "Muz", "Çilek", "Portakal", "Karpuz"], "öğrenci"),
 ("Okul kütüphanesinden bir haftada alınan kitap türleri", "Tür", ["Roman", "Masal", "Bilim", "Şiir", "Tarih"], "kitap"),
 ("Öğrencilerin okula geliş biçimi", "Geliş biçimi", ["Yürüyerek", "Servisle", "Otobüsle", "Bisikletle", "Arabayla"], "öğrenci"),
 ("Öğrencilerin en sevdiği spor", "Spor", ["Futbol", "Voleybol", "Basketbol", "Yüzme", "Satranç"], "öğrenci"),
 ("Bir manavda bir günde satılan sebzeler", "Sebze", ["Domates", "Biber", "Patates", "Soğan", "Havuç"], "kasa"),
 ("Öğrencilerin evcil hayvan tercihleri", "Hayvan", ["Kedi", "Köpek", "Kuş", "Balık", "Tavşan"], "öğrenci"),
 ("Bir haftada okul kantininde satılan içecekler", "İçecek", ["Ayran", "Süt", "Meyve suyu", "Su", "Limonata"], "şişe"),
]

def veri(R, n=None):
    baslik, kat, ad, birim = R.choice(KONULAR)
    n = n or R.randint(4, 5)
    adlar = ad[:n]
    while True:
        sayilar = [R.randint(2, 15) for _ in adlar]
        if len(set(sayilar)) == len(sayilar): break
    return baslik, kat, adlar, sayilar, birim

def tablo(baslik, kat, adlar, sayilar, birim):
    sat = ''.join(f'<tr><td>{a}</td><td>{s}</td></tr>' for a, s in zip(adlar, sayilar))
    return f'<div class="tb-ad">{baslik}</div><table class="t"><tr><th>{kat}</th><th>Sıklık ({birim} sayısı)</th></tr>{sat}</table>'

def cetele(n):
    return ' '.join(['<s>||||</s>'] * (n // 5) + (['|' * (n % 5)] if n % 5 else []))

def grafik(baslik, adlar, sayilar, birim):
    """Basit SVG sütun grafiği (eksen 0'dan başlar, 2'şer artar)."""
    m = max(sayilar); ust = m + (2 - m % 2) if m % 2 else m + 2
    W, H, sol, alt = 300, 170, 30, 140
    sw = (W - sol - 10) / len(adlar)
    g = [f'<svg viewBox="0 0 {W} {H + 10}" class="gr" role="img" aria-label="{baslik}" style="max-width:340px;width:100%">']
    for v in range(0, ust + 1, 2):
        y = alt - v * (alt - 10) / ust
        g.append(f'<line x1="{sol}" y1="{y:.1f}" x2="{W - 5}" y2="{y:.1f}" stroke="#ccc" stroke-width="0.6"/><text x="{sol - 4}" y="{y + 3:.1f}" font-size="9" text-anchor="end" fill="currentColor">{v}</text>')
    for i, (a, s) in enumerate(zip(adlar, sayilar)):
        x = sol + i * sw + sw * 0.18; h = s * (alt - 10) / ust
        g.append(f'<rect x="{x:.1f}" y="{alt - h:.1f}" width="{sw * 0.64:.1f}" height="{h:.1f}" fill="#3b6fd8"/><text x="{x + sw * 0.32:.1f}" y="{alt + 12}" font-size="9" text-anchor="middle" fill="currentColor">{a}</text>')
    g.append(f'<line x1="{sol}" y1="{alt}" x2="{W - 5}" y2="{alt}" stroke="currentColor"/><line x1="{sol}" y1="10" x2="{sol}" y2="{alt}" stroke="currentColor"/></svg>')
    return f'<div class="tb-ad">{baslik} ({birim} sayısı)</div>' + ''.join(g)

def gorsel(R, d):
    b, k, a, s, u = d
    return tablo(b, k, a, s, u) if R.random() < 0.5 else grafik(b, a, s, u)

# ---------------- K1 ----------------
def k1_en_cok(R):
    d = veri(R); b, k, a, s, u = d; i = s.index(max(s))
    return q(tablo(*d) + f"<br>Tabloya göre en çok tercih edilen {k.lower()} hangisidir?", a[i], sec(R, a[i], [x for x in a if x != a[i]]),
             f"En büyük sıklık {ek(max(s), 'dir')} ve {a[i]} kategorisine aittir.")
def k1_toplam(R):
    d = veri(R); b, k, a, s, u = d
    return q(tablo(*d) + f"<br>Tabloya göre veri toplanan toplam {u} sayısı kaçtır?", str(sum(s)), sec(R, sum(s), [sum(s) - s[0], sum(s) + 2, max(s) * len(s), sum(s) - 3]),
             f"Bütün sıklıklar toplanır: {' + '.join(map(str, s))} = {sum(s)}.")
def k1_cetele(R):
    n = R.randint(6, 19)
    return q(f"Bir çetele tablosunda bir kategori için {cetele(n)} işaretleri vardır. Bu kategorinin sıklığı kaçtır?", str(n), sec(R, n, [n + 1, n - 1, n // 5 + n % 5, n + 5]),
             f"Çetelede her üstü çizili grup 5'i gösterir: {n // 5} × 5 + {n % 5} = {n}.")
def k1_fark(R):
    d = veri(R); b, k, a, s, u = d; i, j = R.sample(range(len(a)), 2)
    return q(tablo(*d) + f"<br>{a[i]} ile {a[j]} kategorilerinin sıklıkları arasındaki fark kaçtır?", str(abs(s[i] - s[j])), sec(R, abs(s[i] - s[j]), [s[i] + s[j], abs(s[i] - s[j]) + 1, max(s[i], s[j]), abs(s[i] - s[j]) + 2]),
             f"{a[i]}: {s[i]}, {a[j]}: {s[j]}. Fark {abs(s[i] - s[j])}.")
def k1_kategorik(R):
    ornek = R.choice([("Sınıftaki öğrencilerin göz renkleri", "Kategorik veri"), ("Öğrencilerin en sevdiği renk", "Kategorik veri"), ("Öğrencilerin doğdukları ay", "Kategorik veri"), ("Öğrencilerin tuttuğu takım", "Kategorik veri"), ("Öğrencilerin ayakkabı numaraları", "Sayısal veri"), ("Öğrencilerin boy uzunlukları", "Sayısal veri"), ("Öğrencilerin kardeş sayıları", "Sayısal veri"), ("Öğrencilerin evlerinin okula uzaklığı", "Sayısal veri")])
    return q(f"“{ornek[0]}” hakkında toplanan veriler hangi türdendir?", ornek[1], sec(R, ornek[1], ["Sayısal veri" if ornek[1] == "Kategorik veri" else "Kategorik veri", "Hiçbiri", "Grafik verisi"]),
             "Kategorik veri sayı değil sınıf/grup bildirir (renk, takım, ay). Sayısal veri ise ölçülebilir ya da sayılabilir niceliklerdir (boy, numara, kardeş sayısı).")
def k1_soru(R):
    iyi = R.choice(["Sınıfımızdaki öğrenciler en çok hangi meyveyi seviyor?", "Okulumuzdaki öğrenciler okula en çok hangi yolla geliyor?", "Sınıfımızdaki öğrencilerin en sevdiği ders hangisi?", "Okul kütüphanesinden en çok hangi tür kitap alınıyor?"])
    return q("Aşağıdakilerden hangisi veri toplanarak cevaplanabilecek bir araştırma sorusudur?", iyi, sec(R, iyi, ["Elma kırmızı mıdır?", "Bugün günlerden ne?", "Ali'nin adı nedir?", "Türkiye'nin başkenti neresidir?"]),
             "Araştırma sorusu birden fazla kişiden veri toplanarak cevaplanabilmelidir. Tek bir cevabı bilinen sorular araştırma sorusu değildir.")
def k1_eksik(R):
    d = veri(R); b, k, a, s, u = d; i = R.randrange(len(a)); t = sum(s)
    s2 = [str(x) if j != i else '?' for j, x in enumerate(s)]
    sat = ''.join(f'<tr><td>{x}</td><td>{y}</td></tr>' for x, y in zip(a, s2))
    tb = f'<div class="tb-ad">{b}</div><table class="t"><tr><th>{k}</th><th>Sıklık</th></tr>{sat}</table>'
    return q(tb + f"<br>Toplam {t} {u} ile yapılan bu araştırmada “?” yerine hangi sayı gelmelidir?", str(s[i]), sec(R, s[i], [s[i] + 1, s[i] - 1 if s[i] > 1 else s[i] + 3, t - s[i], s[i] + 2]),
             f"Bilinen sıklıkların toplamı {t - s[i]}. Eksik sıklık {t} − {t - s[i]} = {s[i]}.")
def k1_kat(R):
    d = veri(R); b, k, a, s, u = d
    for i in range(len(a)):
        for j in range(len(a)):
            if i != j and s[j] and s[i] == 2 * s[j]:
                return q(tablo(*d) + f"<br>Hangi kategorinin sıklığı {a[j]} kategorisinin sıklığının 2 katıdır?", a[i], sec(R, a[i], [x for x in a if x not in (a[i], a[j])]),
                         f"{a[j]}: {s[j]}, 2 katı {2 * s[j]}. Sıklığı {2 * s[j]} olan kategori {a[i]}.")
    raise Atla()
def k1_surec(R):
    return q("İstatistiksel araştırma sürecinin doğru sıralaması hangisidir?", "Soru oluştur – veri topla – düzenle – göster – yorumla", ["Veri topla – soru oluştur – yorumla – göster", "Yorumla – veri topla – soru oluştur – göster", "Göster – düzenle – veri topla – soru oluştur"],
             "Önce araştırma sorusu yazılır, sonra veri toplanır, tabloyla düzenlenir, grafikle gösterilir ve sonuçlar yorumlanır.") if R.random() < 2 else None

K1_SABIT = [
 q("Her kategorinin kaç kez görüldüğünü gösteren tabloya ne denir?", "Sıklık tablosu", ["Çarpım tablosu", "Takvim", "Ders programı"], "Sıklık tablosu, her kategori için kaç veri olduğunu gösterir."),
 q("Veri toplarken her veri için bir çizgi çizip beşer beşer grupladığımız sayma yöntemine ne denir?", "Çetele", ["Sütun grafiği", "Sayı doğrusu", "Örüntü"], "Çetele tutarken 4 dik çizginin üzerine 5. çizgi çapraz çizilerek beşli gruplar oluşturulur."),
 q("Bir sınıftaki öğrencilere “En sevdiğin renk hangisi?” diye sormak hangi veri toplama yöntemidir?", "Anket", ["Ölçme", "Tartma", "Deney"], "Kişilere soru sorarak veri toplamaya anket denir."),
]

K[1] = {
 'kolay': uret(K1_SABIT + [k1_en_cok, k1_cetele, k1_kategorik, k1_soru, k1_surec, k1_toplam], 15, tavan=3),
 'zor': uret([k1_toplam, k1_fark, k1_eksik, k1_cetele, k1_kategorik, k1_en_cok, k1_kat], 15),
 'cokzor': uret([k1_eksik, k1_kat, k1_fark, k1_toplam, k1_cetele, k1_kategorik, k1_en_cok], 15),
}

# ---------------- K2 Görselleştirme ve yorumlama ----------------
def k2_oku(R):
    d = veri(R); b, k, a, s, u = d; i = R.randrange(len(a))
    return q(grafik(b, a, s, u) + f"<br>Grafiğe göre {a[i]} kategorisinin sıklığı kaçtır?", str(s[i]), sec(R, s[i], [x for x in s if x != s[i]] + [s[i] + 1]),
             f"{a[i]} sütununun yüksekliği dikey eksende {s[i]} değerine karşılık gelir.")
def k2_en_az(R):
    d = veri(R); b, k, a, s, u = d; i = s.index(min(s))
    return q(grafik(b, a, s, u) + f"<br>Grafiğe göre en az tercih edilen {k.lower()} hangisidir?", a[i], sec(R, a[i], [x for x in a if x != a[i]]),
             f"En kısa sütun {a[i]} kategorisine aittir ({s[i]}).")
def k2_toplam_iki(R):
    d = veri(R); b, k, a, s, u = d; i, j = R.sample(range(len(a)), 2)
    return q(grafik(b, a, s, u) + f"<br>Grafiğe göre {a[i]} ve {a[j]} kategorilerinin toplam sıklığı kaçtır?", str(s[i] + s[j]), sec(R, s[i] + s[j], [abs(s[i] - s[j]), s[i] + s[j] + 2, s[i] + s[j] - 1, sum(s)]),
             f"{a[i]}: {s[i]}, {a[j]}: {s[j]}. Toplam {s[i] + s[j]}.")
def k2_yorum(R):
    d = veri(R); b, k, a, s, u = d
    srt = sorted(range(len(a)), key=lambda i: s[i])
    dogru = f"{a[srt[-1]]}, {a[srt[0]]} kategorisinden {s[srt[-1]] - s[srt[0]]} fazladır."
    return q(grafik(b, a, s, u) + "<br>Grafiğe göre aşağıdaki yorumlardan hangisi doğrudur?", dogru, sec(R, dogru, [f"{a[srt[0]]} en çok tercih edilendir.", f"{a[srt[-1]]}, {a[srt[0]]} kategorisinden {s[srt[-1]] - s[srt[0]] + 2} fazladır.", f"Bütün kategorilerin sıklığı eşittir.", f"{a[srt[1]]} en çok tercih edilendir."]),
             f"En uzun sütun {a[srt[-1]]} ({s[srt[-1]]}), en kısa sütun {a[srt[0]]} ({s[srt[0]]}). Fark {s[srt[-1]] - s[srt[0]]}.")
def k2_grafik_turu(R):
    durum = R.choice([("Sınıftaki öğrencilerin en sevdiği meyveleri karşılaştırmak", "Sütun grafiği"), ("Her öğrencinin kardeş sayısını tek tek bir sayı doğrusu üzerinde göstermek", "Nokta grafiği")])
    return q(f"“{durum[0]}” için en uygun gösterim hangisidir?", durum[1], sec(R, durum[1], ["Nokta grafiği" if durum[1] == "Sütun grafiği" else "Sütun grafiği", "Takvim", "Harita"]),
             "Sütun grafiği kategorileri sütun boylarıyla karşılaştırır. Nokta grafiği her veriyi bir sayı doğrusu üzerinde bir noktayla gösterir.")
def k2_sirala(R):
    d = veri(R, 4); b, k, a, s, u = d
    srt = [a[i] for i in sorted(range(4), key=lambda i: -s[i])]
    return q(grafik(b, a, s, u) + "<br>Kategorilerin sıklıkları çoktan aza doğru sıralanırsa hangisi elde edilir?", ', '.join(srt), sec(R, ', '.join(srt), [', '.join(srt[::-1]), ', '.join([srt[1], srt[0]] + srt[2:]), ', '.join(srt[:2] + [srt[3], srt[2]])]),
             "Sütunlar en uzundan en kısaya doğru sıralanır.")
def k2_yarisi(R):
    d = veri(R); b, k, a, s, u = d; t = sum(s)
    return q(grafik(b, a, s, u) + f"<br>Grafikteki toplam {u} sayısının yarısından fazla sıklığa sahip bir kategori var mıdır?", "Hayır, yoktur." if max(s) * 2 <= t else f"Evet, {a[s.index(max(s))]}.", sec(R, "Hayır, yoktur." if max(s) * 2 <= t else f"Evet, {a[s.index(max(s))]}.", ["Evet, " + x + "." for x in a if not (max(s) * 2 > t and x == a[s.index(max(s))])] + (["Hayır, yoktur."] if max(s) * 2 > t else [])),
             f"Toplam {t}; yarısı {t / 2:g}. En büyük sıklık {max(s)}. {'Yarıdan fazla değildir.' if max(s) * 2 <= t else 'Yarıdan fazladır.'}")
def k2_yeni_veri(R):
    d = veri(R); b, k, a, s, u = d; i = R.randrange(len(a)); e = R.randint(3, 8)
    s2 = s[:]; s2[i] += e; yeni = a[s2.index(max(s2))]
    if s2.count(max(s2)) > 1: raise Atla()
    return q(grafik(b, a, s, u) + f"<br>Araştırmaya katılan {e} kişi daha {a[i]} seçeneğini işaretlerse en çok tercih edilen kategori hangisi olur?", yeni, sec(R, yeni, [x for x in a if x != yeni]),
             f"{a[i]} sıklığı {s[i]} + {e} = {s2[i]} olur. Yeni en büyük sıklık {max(s2)} ile {yeni}.")
def k2_olcek(R):
    a = R.choice([2, 5, 10]); n = R.randint(3, 8)
    return q(f"Bir sütun grafiğinde dikey eksen {ek(a, 'er')} {ek(a, 'er')} artıyor. Bir sütunun ucu eksende {n}. çizgiye denk geliyorsa bu sütun hangi sayıyı gösterir?", str(a * n), sec(R, a * n, [n, a + n, a * (n + 1), a * n + 1]),
             f"Her çizgi {a} birimdir: {n} × {a} = {a * n}.")

K2_SABIT = [
 q("Sütun grafiğinde sütunların yüksekliği neyi gösterir?", "Kategorinin sıklığını", ["Kategorinin adını", "Grafiğin başlığını", "Verinin toplandığı günü"], "Sütun ne kadar uzunsa o kategorinin sıklığı o kadar fazladır."),
 q("Bir grafiği okurken ilk olarak neye bakılmalıdır?", "Başlığına ve eksenlerine", ["Sütunların rengine", "En uzun sütuna", "Sayfanın numarasına"], "Başlık grafiğin neyi gösterdiğini, eksenler ise ne ile ve hangi ölçekle ölçüldüğünü söyler."),
]

K[2] = {
 'kolay': uret(K2_SABIT + [k2_oku, k2_en_az, k2_grafik_turu, k2_olcek, k2_toplam_iki], 15, tavan=3),
 'zor': uret([k2_toplam_iki, k2_yorum, k2_sirala, k2_olcek, k2_oku, k2_en_az, k1_fark], 15),
 'cokzor': uret([k2_yarisi, k2_yeni_veri, k2_yorum, k2_sirala, k1_eksik, k1_kat, k2_toplam_iki], 15),
}

U = {
 'kolay': uret([k1_en_cok, k1_cetele, k1_kategorik, k1_soru, k2_oku, k2_en_az, k2_grafik_turu, k2_olcek, k1_toplam, k1_surec], 20, tavan=3),
 'zor': uret([k1_fark, k1_eksik, k1_toplam, k2_toplam_iki, k2_yorum, k2_sirala, k2_olcek, k1_cetele, k2_oku, k1_kat], 20),
 'cokzor': uret([k2_yarisi, k2_yeni_veri, k1_eksik, k1_kat, k2_yorum, k2_sirala, k1_fark, k2_toplam_iki, k1_toplam], 20, tavan=3),
}
