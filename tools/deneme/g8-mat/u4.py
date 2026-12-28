# 8. sınıf Matematik · 4. ünite: Veri Analizi
K = {}
VK = [("Bir kırtasiyenin aylık defter satışı", ["Oca", "Şub", "Mar", "Nis", "May"], "adet"), ("Bir okul kantininin günlük tost satışı", ["Pzt", "Sal", "Çrş", "Prş", "Cum"], "adet"),
      ("Bir okul kütüphanesinden ödünç alınan kitap", ["1. hf", "2. hf", "3. hf", "4. hf", "5. hf"], "kitap"), ("Bir fidanlığın yıllık fidan üretimi (yüz)", ["2020", "2021", "2022", "2023", "2024"], "yüz fidan"),
      ("Bir sitenin günlük ziyaretçisi (bin)", ["Pzt", "Sal", "Çrş", "Prş", "Cum"], "bin"), ("Bir çiftliğin aylık süt üretimi (ton)", ["Haz", "Tem", "Ağu", "Eyl", "Eki"], "ton")]
def svg(et, v, tip='sutun', v2=None):
    W, H, p = 300, 190, 26; mx = max(v + (v2 or [])); mx = ((mx + 9) // 10) * 10 or 10; n = len(v); bw = (W - p - 8) / n
    y = lambda t: H - 20 - (H - 34) * t / mx
    s = [f"<svg viewBox='0 0 {W} {H}' width='{W}' height='{H}' style='max-width:100%;font:10px sans-serif'>"]
    for k in range(0, mx + 1, 5):
        s.append(f"<line x1='{p}' x2='{W - 4}' y1='{y(k):.1f}' y2='{y(k):.1f}' stroke='#bbb' stroke-width='{'.6' if k % 10 == 0 else '.3'}'/>" + (f"<text x='{p - 3}' y='{y(k) + 3:.1f}' text-anchor='end' fill='currentColor'>{k}</text>" if k % 10 == 0 else ""))
    for i, (e, a) in enumerate(zip(et, v)):
        x = p + 4 + i * bw
        if tip == 'sutun':
            w = bw * (.35 if v2 else .6)
            s.append(f"<rect x='{x:.1f}' y='{y(a):.1f}' width='{w:.1f}' height='{H - 20 - y(a):.1f}' fill='#4f7cff'/>")
            if v2: s.append(f"<rect x='{x + w:.1f}' y='{y(v2[i]):.1f}' width='{w:.1f}' height='{H - 20 - y(v2[i]):.1f}' fill='#ff9f43'/>")
        s.append(f"<text x='{x + bw * .3:.1f}' y='{H - 6}' text-anchor='middle' fill='currentColor'>{e}</text>")
    if tip == 'cizgi':
        pts = " ".join(f"{p + 4 + i * bw + bw * .3:.1f},{y(a):.1f}" for i, a in enumerate(v))
        s.append(f"<polyline points='{pts}' fill='none' stroke='#4f7cff' stroke-width='2'/>" + "".join(f"<circle cx='{p + 4 + i * bw + bw * .3:.1f}' cy='{y(a):.1f}' r='3' fill='#4f7cff'/>" for i, a in enumerate(v)))
    s.append("</svg>"); return "".join(s)
def _veri(R, tip=None):
    b, et, bir = R.choice(VK); v = [R.randrange(10, 60, 5) for _ in et]
    if len(set(v)) < 4: raise Atla
    tip = tip or R.choice(['sutun', 'cizgi'])
    ad = 'sütun' if tip == 'sutun' else 'çizgi'
    return b, et, v, bir, f"Aşağıdaki {ad} grafiğinde “{b}” gösterilmiştir.<br>{svg(et, v, tip)}<br>"
def v_oku(R):
    b, et, v, bir, g = _veri(R); i = R.randrange(5)
    return q(g + f"Grafiğe göre {et[i]} değeri kaçtır?", f"{v[i]} {bir}", sec(R, f"{v[i]} {bir}", [f"{v[i] + d} {bir}" for d in (-10, -5, 5, 10)]), f"{et[i]} sütununun/noktasının hizasındaki değer {v[i]}.")
def v_fark(R):
    b, et, v, bir, g = _veri(R); i, j = sorted(R.sample(range(5), 2)); d = abs(v[i] - v[j])
    if d == 0: raise Atla
    return q(g + f"Grafiğe göre {et[i]} ile {et[j]} arasındaki fark kaçtır?", f"{d} {bir}", sec(R, f"{d} {bir}", [f"{x} {bir}" for x in [d + 5, d + 10, abs(d - 5) or 15, v[i] + v[j]]]), f"{max(v[i], v[j])} − {min(v[i], v[j])} = {d}.")
def v_ort(R):
    b, et, v, bir, g = _veri(R); t = sum(v)
    if t % 5: raise Atla
    o = t // 5
    return q(g + "Grafikteki değerlerin aritmetik ortalaması kaçtır?", f"{o} {bir}", sec(R, f"{o} {bir}", [f"{x} {bir}" for x in [o + 2, o - 2, o + 5, t, (max(v) + min(v)) // 2]]), f"Toplam {t}; {t} ÷ 5 = {o}.")
def v_artis(R):
    b, et, v, bir, g = _veri(R, 'cizgi'); ds = [v[i + 1] - v[i] for i in range(4)]
    tip = R.choice(['artış', 'azalış']); m = max(ds) if tip == 'artış' else min(ds)
    if (tip == 'artış' and m <= 0) or (tip == 'azalış' and m >= 0) or ds.count(m) > 1: raise Atla
    i = ds.index(m); ar = [f"{et[k]} – {et[k + 1]}" for k in range(4)]
    return q(g + f"En fazla {tip} hangi iki ardışık dönem arasında olmuştur?", ar[i], [a for k, a in enumerate(ar) if k != i], "Ardışık farklar: " + ", ".join(f"{ar[k]}: {ts(ds[k])}" for k in range(4)) + ".")
def v_yuzde(R):
    b, et, v, bir, g = _veri(R, 'sutun'); i = R.randrange(1, 5); a, c = v[i - 1], v[i]
    if a == c or (c - a) * 100 % a: raise Atla
    y = (c - a) * 100 // a
    return q(g + f"“{et[i - 1]}” döneminden “{et[i]}” dönemine değer yüzde kaç {'artmıştır' if y > 0 else 'azalmıştır'}?", f"%{abs(y)}", sec(R, f"%{abs(y)}", [f"%{abs(c - a)}", f"%{abs(y) + 10}", f"%{abs(y) * 2}", f"%{abs(y) // 2 if y % 2 == 0 else abs(y) + 5}"]), f"Değişim {ts(c - a)}; {abs(c - a)} ÷ {a} · 100 = %{abs(y)}.")
def v_ikili(R):
    b, et, bir = R.choice(VK); v = [R.randrange(10, 50, 5) for _ in et]; w = [R.randrange(10, 50, 5) for _ in et]
    ds = [abs(x - y) for x, y in zip(v, w)]; m = max(ds)
    if ds.count(m) > 1 or m == 0: raise Atla
    i = ds.index(m)
    g = f"Aşağıdaki ikili sütun grafiğinde iki şubenin “{b.lower()}” değerleri verilmiştir (mavi: A şubesi, turuncu: B şubesi).<br>{svg(et, v, 'sutun', w)}<br>"
    return q(g + "İki şube arasındaki fark en çok hangi dönemdedir?", et[i], [e for k, e in enumerate(et) if k != i][:3], "Farklar: " + ", ".join(f"{e}: {d}" for e, d in zip(et, ds)) + ".")
NE1 = [("Çizgi grafiği zamana bağlı değişimi göstermek için uygundur.", True, ""), ("Sütun grafiğinde sütunların yüksekliği değerleri gösterir.", True, ""), ("İkili sütun grafiği iki veri grubunu karşılaştırmaya yarar.", True, ""),
       ("Çizgi grafiğinde iki nokta arasındaki çizginin dikliği değişimin büyüklüğünü gösterir.", True, ""), ("Grafikte eksenlerin ölçeği önemsizdir.", False, "ölçek değerlerin doğru okunması için gereklidir"), ("Sütun grafiğinde sütunların genişliği değeri gösterir.", False, "yükseklik gösterir"),
       ("Aritmetik ortalama, verilerin toplamının veri sayısına bölümüdür.", True, ""), ("Bir grafikteki artışın sebebi grafikten kesin olarak bulunur.", False, "grafik yalnızca veriyi gösterir"), ("Grafik başlığı verinin ne olduğunu açıklar.", True, ""),
       ("Çizgi grafiği yalnızca azalan veriler için kullanılır.", False, "her türlü değişim için kullanılır")]
K[1] = {
 'kolay': uret([v_oku, v_fark, dogru_s(NE1, DS("Çizgi ve sütun grafikleri"))], 15, tavan=6),
 'zor': uret([v_artis, v_ort, v_fark, v_ikili, dogru_s(NE1, YS("Grafikler"), yanlis=True)], 15, tavan=4),
 'cokzor': uret([v_yuzde, v_ikili, v_artis, v_ort, oncul_s(NE1, 4)], 15, tavan=4),
}
# ---------------- K2 Grafikler arası dönüşüm ----------------
def d_aci(R):
    n = R.choice([36, 60, 72, 90, 120, 180, 360]); k = R.randint(1, n - 1)
    if 360 * k % n: raise Atla
    a = 360 * k // n; tip = R.choice(["öğrenci", "kişi"])
    return q(f"{n} {tip} ile yapılan bir ankette {k} {tip} “basketbol” cevabını vermiştir. Bu veri daire grafiğinde gösterilirse basketbolu gösteren daire diliminin merkez açısı kaç derece olur?", f"{a}°", sec(R, f"{a}°", [f"{x}°" for x in [k, a * 2, a // 2 if a % 2 == 0 else a + 10, 360 - a, a + 30] if 0 < x < 360]), f"{k} / {n} · 360° = {a}°.")
def d_geri(R):
    n = R.choice([24, 36, 40, 48, 60, 72, 90, 120]); a = R.choice([30, 45, 60, 90, 120, 135, 150, 180])
    if n * a % 360: raise Atla
    k = n * a // 360
    return q(f"{n} kişinin katıldığı bir ankete ait daire grafiğinde “yüzme” dilimi {a}° ile gösterilmiştir. Yüzmeyi seçen kaç kişidir?", str(k), sec(R, str(k), [str(x) for x in [a, k * 2, k + 2, n - k, a // 10] if x > 0]), f"{a}/360 · {n} = {k} kişi.")
def d_yuzde(R):
    a = R.choice([36, 72, 90, 108, 144, 180, 54, 18, 126, 162, 198, 216, 252, 270, 288])
    y = Fr(a * 100, 360)
    if y.denominator != 1: raise Atla
    y = int(y)
    return q(f"Daire grafiğinde merkez açısı {a}° olan dilim, verilerin yüzde kaçını gösterir?", f"%{y}", sec(R, f"%{y}", [f"%{x}" for x in [a // 2, y + 10, y - 5, 100 - y, a] if 0 < x < 100 or x == a]), f"{a} / 360 · 100 = %{y}.")
def d_tablo(R):
    sp = R.sample(["Futbol", "Voleybol", "Basketbol", "Yüzme", "Tenis", "Satranç"], 4); n = R.choice([60, 72, 90, 120, 180])
    cs = R.sample(range(1, 9), 4); t = sum(cs)
    if n % t: raise Atla
    vals = [c * n // t for c in cs]; i = R.randrange(4); a = 360 * vals[i] // n
    if 360 * vals[i] % n: raise Atla
    tb = "<table class='t'><tr><th>Spor</th>" + "".join(f"<th>{s_}</th>" for s_ in sp) + "</tr><tr><td>Kişi</td>" + "".join(f"<td>{x}</td>" for x in vals) + "</td></tr></table>"
    return q(f"Tabloda bir sınıftaki öğrencilerin tercih ettiği sporlar verilmiştir.{tb}Bu veriler daire grafiğine dönüştürülürse “{sp[i]}” diliminin merkez açısı kaç derece olur?", f"{a}°", sec(R, f"{a}°", [f"{x}°" for x in [vals[i], a + 20, a * 2, 360 - a, a // 2 if a % 2 == 0 else a + 15] if 0 < x < 360]), f"Toplam {n} kişi; {vals[i]} / {n} · 360° = {a}°.")
GU = {"Çizgi grafiği": ["Bir hastanın gün içindeki ateşinin değişimi", "Bir şehrin yıllara göre nüfus değişimi", "Bir bitkinin haftalara göre boy uzaması"],
      "Daire grafiği": ["Bir sınıftaki öğrencilerin en sevdiği renklerin bütüne oranı", "Aile bütçesinin harcama kalemlerine dağılımı", "Bir seçimde oyların partilere göre yüzde dağılımı"],
      "Sütun grafiği": ["Beş farklı meyvenin pazar satış miktarları", "Sınıfların topladığı kâğıt miktarları", "Farklı ülkelerin olimpiyat madalya sayıları"]}
NE2 = [("Daire grafiğinde dilimlerin merkez açıları toplamı 360°'dir.", True, ""), ("Daire grafiği bütünün parçalarını göstermek için uygundur.", True, ""), ("Daire grafiği zamana göre değişimi göstermek için en uygun grafiktir.", False, "bunun için çizgi grafiği uygundur"),
       ("Verilerin %25'i daire grafiğinde 90° ile gösterilir.", True, ""), ("Daire grafiğinde %50, 120° ile gösterilir.", False, "180° ile gösterilir"), ("Tablodaki veriler sütun grafiğine dönüştürülebilir.", True, ""),
       ("Merkez açısı 72° olan dilim verilerin %20'sidir.", True, ""), ("Her veri her grafik türüyle aynı derecede anlaşılır gösterilir.", False, "verinin türüne uygun grafik seçilmelidir"), ("Daire grafiği oluşturmak için önce toplam bulunur.", True, "")]
K[2] = {
 'kolay': uret([d_aci, d_yuzde, gs(GU, "“{x}” verisini göstermek için en uygun grafik hangisidir?", ekstra=["Resim grafiği", "Sıklık tablosu"]), dogru_s(NE2, DS("Grafikler arası dönüşüm"))], 15, tavan=5),
 'zor': uret([d_geri, d_tablo, d_aci, gh(GU, "Aşağıdaki verilerden hangisi en uygun biçimde {g} ile gösterilir?"), dogru_s(NE2, YS("Grafikler arası dönüşüm"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("Bir daire grafiğinde dört dilimin merkez açıları 2x, 3x, 4x ve 3x'tir. En büyük dilim 120 kişiyi gösteriyorsa toplam kaç kişi vardır?", "360", ["240", "480", "300"], "12x = 360° → x = 30°; en büyük dilim 4x = 120°, yani bütünün 1/3'ü = 120 kişi → toplam 360 kişi.")])
                + [d_tablo, d_geri, d_yuzde, gh(GU, "Aşağıdaki verilerden hangisi {g} ile gösterilmeye en az uygundur?", degil=True), oncul_s(NE2, 4)], 15, tavan=4),
}
NEU = NE1 + NE2
U = {
 'kolay': uret([v_oku, v_fark, d_aci, d_yuzde, gs(GU, "Veri: “{x}”<br>En uygun grafik hangisidir?", 'guU', ekstra=["Resim grafiği", "Sıklık tablosu"]), dogru_s(NEU, DS("Veri analizi"))], 20, tavan=4),
 'zor': uret([v_artis, v_ort, v_ikili, d_geri, d_tablo, dogru_s(NEU, YS("Veri analizi"), yanlis=True)], 20, tavan=4),
 'cokzor': uret([v_yuzde, v_ikili, d_tablo, d_geri, v_ort, oncul_s(NEU, 4)], 20, tavan=4),
}
