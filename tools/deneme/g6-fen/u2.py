# 6. sınıf Fen Bilimleri · 2. ünite: Kuvvetin Etkisinde Hareket
K = {}
YON = ["doğu", "batı"]

# ---------------- K1 Bileşke ve dengelenmiş kuvvet ----------------
def k1_ayni(R):
    a, b = R.randint(5, 60), R.randint(5, 60); y = R.choice(YON)
    d = f"{a + b} N, {y} yönünde"
    return q(f"Bir cisme aynı doğrultuda ve {y} yönünde {a} N ve {b} N büyüklüğünde iki kuvvet uygulanıyor. Bileşke kuvvet hangisidir?", d, sec(R, d, [f"{abs(a - b)} N, {y} yönünde", f"{a + b} N, {YON[1 - YON.index(y)]} yönünde", f"{a * b} N, {y} yönünde", f"{a + b + 5} N, {y} yönünde"]),
             f"Aynı yönlü kuvvetler toplanır: {a} + {b} = {a + b} N; yön {y}.")
def k1_zit(R):
    a, b = R.randint(5, 60), R.randint(5, 60)
    if a == b: raise Atla
    y = "doğu" if a > b else "batı"; d = f"{abs(a - b)} N, {y} yönünde"
    return q(f"Bir cisme doğu yönünde {a} N, batı yönünde {b} N büyüklüğünde kuvvetler uygulanıyor. Bileşke kuvvet hangisidir?", d, sec(R, d, [f"{a + b} N, {y} yönünde", f"{abs(a - b)} N, {'batı' if y == 'doğu' else 'doğu'} yönünde", "0 N", f"{abs(a - b) + 10} N, {y} yönünde"]),
             f"Zıt yönlü kuvvetlerde büyükten küçük çıkarılır: |{a} − {b}| = {abs(a - b)} N; yön büyük kuvvetin yönü ({y}).")
def k1_uc(R):
    a, b, c = R.randint(5, 40), R.randint(5, 40), R.randint(5, 60); n = a + b - c
    if n == 0: raise Atla
    y = "doğu" if n > 0 else "batı"; d = f"{abs(n)} N, {y} yönünde"
    return q(f"Bir cisme doğu yönünde {a} N ve {b} N, batı yönünde {c} N büyüklüğünde kuvvetler uygulanıyor. Bileşke kuvvet hangisidir?", d, sec(R, d, [f"{a + b + c} N, {y} yönünde", f"{abs(n)} N, {'batı' if y == 'doğu' else 'doğu'} yönünde", f"{abs(a - b - c)} N, batı yönünde" if abs(a - b - c) != abs(n) else "0 N", f"{abs(n) + 5} N, {y} yönünde"]),
             f"Doğu toplam {a + b} N, batı {c} N. Bileşke |{a + b} − {c}| = {abs(n)} N, yön {y}.")
def k1_denge(R):
    a, b = R.randint(5, 50), R.randint(5, 50)
    if a == b: raise Atla
    y = "batı" if a > b else "doğu"; d = f"{abs(a - b)} N, {y} yönünde"
    return q(f"Bir cisme doğu yönünde {a} N, batı yönünde {b} N kuvvet etki ediyor. Cisme etki eden kuvvetlerin dengelenmesi için hangi kuvvet uygulanmalıdır?", d, sec(R, d, [f"{abs(a - b)} N, {'doğu' if y == 'batı' else 'batı'} yönünde", f"{a + b} N, {y} yönünde", f"{a} N, batı yönünde" if a != abs(a - b) else "0 N", f"{abs(a - b) + 5} N, {y} yönünde"]),
             f"Bileşke {abs(a - b)} N, {'doğu' if a > b else 'batı'} yönündedir. Dengelemek için aynı büyüklükte zıt yönlü kuvvet gerekir: {d}.")
def k1_eksik(R):
    a, r = R.randint(10, 60), R.randint(5, 40); y = R.choice(["aynı", "zıt"])
    if y == "zıt" and r >= a: raise Atla
    x = r - a if y == "aynı" else a - r
    if x <= 0: raise Atla
    return q((f"Bir cisme doğu yönünde {a} N ve yine doğu yönünde F kuvveti uygulanıyor. Bileşke kuvvet {r} N ise F kaç N'dur?" if y == "aynı" else f"Bir cisme doğu yönünde {a} N, batı yönünde F kuvveti uygulanıyor. Bileşke kuvvet doğu yönünde {r} N ise F kaç N'dur?"),
             str(x), sec(R, x, [a + r, abs(a - r) + 5, r, a, x + 10, abs(x - 5)]), f"{'F = ' + str(r) + ' − ' + str(a) if y == 'aynı' else 'F = ' + str(a) + ' − ' + str(r)} = {x} N.")
def k1_halat(R):
    A = [R.randint(100, 300) for _ in range(R.randint(2, 3))]; B = [R.randint(100, 300) for _ in range(R.randint(2, 3))]
    if sum(A) == sum(B): raise Atla
    k = "A takımı" if sum(A) > sum(B) else "B takımı"
    return q(f"Halat çekme oyununda A takımındaki öğrenciler {', '.join(f'{x} N' for x in A)}; B takımındaki öğrenciler {', '.join(f'{x} N' for x in B)} kuvvet uyguluyor. Hangi takım kazanır ve bileşke kuvvet kaç N'dur?",
             f"{k}, {abs(sum(A) - sum(B))} N", sec(R, f"{k}, {abs(sum(A) - sum(B))} N", [f"{'B takımı' if k == 'A takımı' else 'A takımı'}, {abs(sum(A) - sum(B))} N", f"{k}, {sum(A) + sum(B)} N", "Kimse kazanamaz, 0 N", f"{k}, {abs(sum(A) - sum(B)) + 20} N"]),
             f"A: {sum(A)} N, B: {sum(B)} N. Bileşke {abs(sum(A) - sum(B))} N, {k} yönünde.")
F1 = [("Bileşke kuvvet", "Bir cisme etki eden kuvvetlerin yaptığı etkiyi tek başına yapabilen kuvvet"), ("Dengelenmiş kuvvetler", "Bileşkesi sıfır olan kuvvetler"),
      ("Dengelenmemiş kuvvetler", "Bileşkesi sıfırdan farklı olan kuvvetler"), ("Newton (N)", "Kuvvetin birimi"), ("Dinamometre", "Kuvvetin büyüklüğünü ölçen araç"),
      ("Kuvvetin doğrultusu", "Kuvvetin üzerinde bulunduğu çizgi (yatay, düşey gibi)")]
DUR = {"Dengelenmiş kuvvetler": ["Masada duran kitap", "Tavanda asılı duran avize", "Sabit süratle düz yolda giden araç", "İpte asılı duran, kıpırdamayan çanta", "Eşit güçteki takımların halatı oynatamaması"],
       "Dengelenmemiş kuvvetler": ["Harekete geçen otobüs", "Fren yapıp yavaşlayan bisiklet", "Ağaçtan düşen elma", "Viraj alan araba", "Hızlanan koşucu"]}
S1 = [("Dengelenmiş kuvvetlerin etkisindeki duran cisim hareketsiz kalır.", True, ""), ("Bileşke kuvvet sıfır ise cisim kesinlikle duruyordur.", False, "sabit süratle hareket de edebilir"),
      ("Aynı yönlü kuvvetlerin bileşkesi kuvvetlerin toplamına eşittir.", True, ""), ("Zıt yönlü kuvvetlerin bileşkesi büyük kuvvet yönündedir.", True, ""),
      ("Dengelenmemiş kuvvetler cismin süratini ya da yönünü değiştirir.", True, ""), ("Zıt yönlü iki kuvvetin bileşkesi toplamlarına eşittir.", False, "farklarına eşittir"),
      ("Kuvvet yönü ve büyüklüğü olan bir niceliktir.", True, ""), ("Bileşke kuvvet sıfırdan farklı olursa cisimde hareket değişikliği olur.", True, ""),
      ("Sabit süratle düz yolda giden bir araca etki eden kuvvetler dengelenmemiştir.", False, "sürat ve yön değişmiyorsa kuvvetler dengelenmiştir"),
      ("Kuvvetin birimi kilogramdır.", False, "newtondur"), ("Eşit büyüklükte zıt yönlü iki kuvvetin bileşkesi sıfırdır.", True, "")]
K1_K = L([("Bir cismin üzerine etki eden kuvvetlerin bileşkesi sıfır ise bu kuvvetlere ne denir?", "Dengelenmiş kuvvetler", ["Dengelenmemiş kuvvetler", "Sürtünme kuvveti", "Kütle çekim kuvveti"], "Bileşke sıfır → dengelenmiş."),
          ("Kuvvetin birimi nedir?", "Newton (N)", ["Kilogram (kg)", "Metre (m)", "Saniye (s)"], "Kuvvet newton ile ölçülür."),
          ("Kuvveti ölçmek için kullanılan araç hangisidir?", "Dinamometre", ["Terazi", "Termometre", "Cetvel"], "Dinamometre esnek bir yayla kuvvet ölçer.")])
K1_Z = L([("Düz bir yolda sabit süratle giden bir otomobile etki eden kuvvetler için ne söylenebilir?", "Dengelenmiştir; bileşke kuvvet sıfırdır.", ["Dengelenmemiştir.", "Yalnızca motor kuvveti etki eder.", "Bileşke kuvvet hareket yönündedir."], "Sürat ve yön değişmiyorsa net kuvvet sıfırdır."),
          ("Duran bir cisme dengelenmemiş kuvvetler etki ederse ne olur?", "Cisim bileşke kuvvet yönünde harekete geçer.", ["Cisim hareketsiz kalır.", "Cisim yok olur.", "Cisim bileşkenin tersine gider."], "Net kuvvet hareket değişikliği oluşturur.")])
K1_C = L([("Hareket hâlindeki bir cisme etki eden kuvvetler dengelenirse cisim için ne söylenebilir?", "Sabit süratle aynı doğrultuda hareketine devam eder.", ["Hemen durur.", "Hızlanır.", "Geri döner."], "Net kuvvet sıfırsa hareket durumu değişmez."),
          ("Bir cisme 30 N ve 50 N büyüklüğünde, aynı doğrultudaki iki kuvvet etki ediyor. Bileşke kuvvet hangisi olamaz?", "90 N", ["80 N", "20 N", "Hem 20 N hem 80 N olabilir."], "Bileşke 20 N (zıt) ile 80 N (aynı yön) değerlerini alabilir; 90 N olamaz.")])
K[1] = {
 'kolay': uret(K1_K + [k1_ayni, k1_zit, tanim_s(F1, bol=(0, 4)), gs(DUR, "“{x}” durumunda cisme etki eden kuvvetler nasıldır?", ekstra=["Kuvvet etki etmez", "Yalnızca sürtünme vardır"])], 15, tavan=4),
 'zor': uret(K1_Z + [k1_uc, k1_denge, k1_eksik, dogru_s(S1, DS("Bileşke kuvvet")), gh(DUR, "Aşağıdakilerden hangisinde {g} etki eder?")], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_halat, k1_eksik, k1_uc, oncul_s(S1), dogru_s(S1, YS("Kuvvet ve denge"), yanlis=True)], 15, tavan=3),
}

# ---------------- K2 Sürat ve hız ----------------
def k2_surat(R):
    t = R.randint(2, 20); v = R.randint(2, 30); x = v * t
    return q(f"Bir koşucu {x} metrelik yolu {t} saniyede alıyor. Koşucunun sürati kaç m/s'dir?", str(v), sec(R, v, [x * t, x - t, v + 2, v - 1, t]), f"Sürat = yol ÷ zaman = {x} ÷ {t} = {v} m/s.")
def k2_yol(R):
    v = R.choice(range(40, 121, 10)); t = R.randint(2, 6)
    return q(f"Sürati {v} km/h olan bir araç {t} saatte kaç km yol alır?", str(v * t), sec(R, v * t, [v + t, v * t + v, v * (t - 1), v // t if v % t == 0 else v * t - 15, v * t * 2]), f"Yol = sürat × zaman = {v} × {t} = {v * t} km.")
def k2_zaman(R):
    v = R.choice(range(30, 121, 10)); t = R.randint(2, 8); x = v * t
    return q(f"Sürati {v} km/h olan bir otobüs {x} km'lik yolu kaç saatte alır?", str(t), sec(R, t, [x * v, t + 1, t - 1, t + 2, v // 10]), f"Zaman = yol ÷ sürat = {x} ÷ {v} = {t} saat.")
def k2_cevir(R):
    k = R.randint(1, 8); kmh = 18 * k; ms = 5 * k
    if R.random() < 0.5:
        return q(f"{kmh} km/h kaç m/s'dir?", str(ms), sec(R, ms, [kmh, kmh * 10, ms * 2, ms + 5, kmh // 2]), f"1 m/s = 3,6 km/h; {kmh} ÷ 3,6 = {ms} m/s.")
    return q(f"{ms} m/s kaç km/h'tir?", str(kmh), sec(R, kmh, [ms, ms * 10, kmh + 18, kmh // 2, ms * 6]), f"{ms} × 3,6 = {kmh} km/h.")
def k2_kiyas(R):
    ad = R.sample(["Ali", "Ece", "Mert", "Zeynep", "Kaan", "Nil"], 3); vs = R.sample(range(2, 12), 3); ts = [R.randint(10, 40) for _ in ad]
    xs = [v * t for v, t in zip(vs, ts)]; i = vs.index(max(vs))
    t = "<br>".join(f"{a}: {x} m yolu {t} saniyede" for a, x, t in zip(ad, xs, ts))
    return q(f"Üç öğrencinin koşu sonuçları:<br>{t}<br>En süratli öğrenci kimdir?", ad[i], [a for j, a in enumerate(ad) if j != i] + ["Üçü de eşit süratlidir."], f"Süratler: {', '.join(f'{a} {v} m/s' for a, v in zip(ad, vs))}. En büyük {ad[i]}.")
def k2_ort(R):
    x1, t1, x2, t2 = R.choice(range(20, 201, 20)), R.randint(1, 4), R.choice(range(20, 201, 20)), R.randint(1, 4)
    if (x1 + x2) % (t1 + t2): raise Atla
    o = (x1 + x2) // (t1 + t2)
    return q(f"Bir araç önce {x1} km yolu {t1} saatte, sonra {x2} km yolu {t2} saatte alıyor. Aracın tüm yol boyunca ortalama sürati kaç km/h'tir?", str(o), sec(R, o, [(x1 // t1 + x2 // t2) // 2 if x1 % t1 == 0 and x2 % t2 == 0 and (x1 // t1 + x2 // t2) // 2 != o else o + 10, x1 + x2, o + 5, o - 5, (x1 + x2) // 2]),
             f"Ortalama sürat = toplam yol ÷ toplam zaman = {x1 + x2} ÷ {t1 + t2} = {o} km/h.")
def k2_tablo(R):
    v = R.randint(2, 9); ts = [1, 2, 3, 4]; n = R.randint(6, 12)
    t = "<br>".join(f"{x}. saniye: {v * x} m" for x in ts)
    return q(f"Sabit süratle giden bir oyuncak arabanın yol-zaman tablosu:<br>{t}<br>Araba bu süratle {n}. saniyenin sonunda başlangıçtan kaç m uzakta olur?", str(v * n), sec(R, v * n, [v * n + v, v + n, v * (n - 1), v * 4 + n, v * n * 2]), f"Sürat {v} m/s; {v} × {n} = {v * n} m.")
def k2_karsi(R):
    v1, v2, t = R.choice(range(40, 101, 10)), R.choice(range(40, 101, 10)), R.randint(2, 5); x = (v1 + v2) * t
    return q(f"Aralarında {x} km bulunan iki araç birbirine doğru aynı anda {v1} km/h ve {v2} km/h süratle hareket ediyor. Kaç saat sonra karşılaşırlar?", str(t), sec(R, t, [t + 1, t - 1 if t > 1 else t + 2, x // v1 if x % v1 == 0 else t + 3, t * 2]), f"Her saat aradaki uzaklık {v1} + {v2} = {v1 + v2} km azalır: {x} ÷ {v1 + v2} = {t} saat.")
HZ = {"Yalnızca sürat bildirir": ["Araç 60 km/h ile gidiyor.", "Koşucu 8 m/s ile koşuyor.", "Uçak saatte 900 km yol alıyor.", "Kaplumbağa saniyede 5 cm ilerliyor."],
      "Hız bildirir (yön de var)": ["Araç kuzeye doğru 60 km/h ile gidiyor.", "Gemi batı yönünde 30 km/h ile ilerliyor.", "Bisikletli doğuya 5 m/s ile gidiyor.", "Asansör yukarı doğru 2 m/s ile çıkıyor."]}
F2 = [("Sürat", "Birim zamanda alınan yol"), ("Hız", "Belirli bir yöndeki sürat"), ("Ortalama sürat", "Toplam yolun toplam zamana bölümü"), ("m/s", "Sürat birimi: saniyede metre"), ("km/h", "Sürat birimi: saatte kilometre")]
S2 = [("Sürat = alınan yol ÷ geçen zaman bağıntısıyla bulunur.", True, ""), ("Hız ve sürat aynı kavramdır.", False, "hızda yön de belirtilir"), ("Sürat birimi m/s ya da km/h olabilir.", True, ""),
      ("Sabit süratle giden bir aracın yol-zaman grafiği eğik bir doğrudur.", True, ""), ("Daha kısa sürede aynı yolu alan cisim daha süratlidir.", True, ""),
      ("Hız bildirilirken yön belirtilmez.", False, "hızda yön belirtilir"), ("Sürati artan bir cisim eşit zamanlarda giderek daha fazla yol alır.", True, ""),
      ("36 km/h, 36 m/s'ye eşittir.", False, "36 km/h = 10 m/s"), ("Ortalama sürat toplam yolun toplam zamana bölümüdür.", True, ""),
      ("Sürat ölçmek için dinamometre kullanılır.", False, "dinamometre kuvvet ölçer")]
K2_K = L([("Birim zamanda alınan yola ne ad verilir?", "Sürat", ["Kuvvet", "Kütle", "Ağırlık"], "Sürat = yol ÷ zaman."),
          ("Hangisi bir sürat birimidir?", "km/h", ["N", "kg", "m²"], "km/h saatteki kilometre; N kuvvet, kg kütle birimidir.")])
K2_Z = L([("Sürat ile hız arasındaki fark nedir?", "Hızda hareketin yönü de belirtilir.", ["Sürat yön bildirir.", "Hız yalnızca araçlar için kullanılır.", "Aralarında fark yoktur."], "Hız = yönlü sürat.")])
K2_C = L([("İki araç aynı yolu gidiyor. Birincisi yolun yarısında 60 km/h, diğer yarısında 120 km/h ile; ikincisi tüm yolda 90 km/h ile gidiyor. Hangisi önce varır?", "İkincisi", ["Birincisi", "Aynı anda varırlar.", "Bilinemez."], "Örneğin yol 240 km: birinci 2 + 1 = 3 saat, ikinci 240 ÷ 90 ≈ 2,7 saat. Birincinin ortalaması 80 km/h'tir."),
          ("Yol-zaman grafiği zaman eksenine paralel bir doğru olan cisim için ne söylenebilir?", "Duruyordur.", ["Sabit süratle gidiyordur.", "Hızlanıyordur.", "Yavaşlıyordur."], "Zaman geçtiği hâlde konum değişmiyor.")])
K[2] = {
 'kolay': uret(K2_K + [k2_surat, k2_yol, k2_zaman, tanim_s(F2, bol=(0, 3))], 15, tavan=4),
 'zor': uret(K2_Z + [k2_cevir, k2_kiyas, k2_tablo, gs(HZ, "“{x}” ifadesi için hangisi doğrudur?", ekstra=["Kuvvet bildirir", "Kütle bildirir"]), dogru_s(S2, DS("Sürat ve hız"))], 15, tavan=3),
 'cokzor': uret(K2_C + [k2_ort, k2_karsi, k2_cevir, oncul_s(S2), dogru_s(S2, YS("Sürat ve hız"), yanlis=True)], 15, tavan=3),
}

SU = S1 + S2
U = {
 'kolay': uret([k1_ayni, k1_zit, k2_surat, k2_yol, k2_zaman, gh(DUR, "Hangi durumda {g} vardır?", ad='ghU'), tn(F1 + F2, "“{t}” hangi kavramın tanımıdır?", 'tnU')], 20, tavan=3),
 'zor': uret(L([("Bir cisme etki eden kuvvetler dengelendiğinde cismin sürati nasıl değişir?", "Değişmez.", ["Artar.", "Azalır.", "Sıfır olur."], "Net kuvvet sıfırsa sürat değişmez.")]) +
             [k1_uc, k1_denge, k2_cevir, k2_kiyas, k2_tablo, oncul_s(SU, 3, "Kuvvet ve hareketle ilgili verilenlerden hangileri doğrudur?")], 20, tavan=3),
 'cokzor': uret(L([("Bir araç 20 m/s süratle 5 dakika gidiyor. Araç kaç km yol almıştır?", "6", ["100", "1,2", "60"], "5 dk = 300 s; 20 × 300 = 6 000 m = 6 km.")]) +
                [k1_halat, k1_eksik, k2_ort, k2_karsi, oncul_s(SU, 4), dogru_s(SU, YS("Kuvvet ve hareket"), yanlis=True)], 20, tavan=4),
}
