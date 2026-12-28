# 8. sınıf Matematik · 5. ünite: Basit Olayların Olma Olasılığı
K = {}
RENK = ["kırmızı", "mavi", "yeşil", "sarı", "beyaz", "siyah", "mor"]
def torba(R, k=3):
    rs_ = R.sample(RENK, k); ns = [R.randint(1, 9) for _ in rs_]
    return rs_, ns, ", ".join(f"{n} {r}" for r, n in zip(rs_, ns)) + " bilye"
# ---------------- K1 Olası durumlar ve eşit şans ----------------
def o_durum(R):
    t = R.choice([("Bir zar atılıyor.", "1, 2, 3, 4, 5, 6", ["1, 2, 3, 4, 5", "2, 4, 6", "0, 1, 2, 3, 4, 5, 6"]), ("Bir madeni para atılıyor.", "Yazı, Tura", ["Yazı", "Tura", "Yazı, Tura, Dik"]),
                  ("1'den 5'e kadar numaralı kartlardan biri çekiliyor.", "1, 2, 3, 4, 5", ["1, 3, 5", "2, 4", "0, 1, 2, 3, 4, 5"]), ("Haftanın günlerinden biri rastgele seçiliyor.", "7 gün", ["5 gün", "6 gün", "12 gün"]),
                  ("“OKUL” kelimesinin harflerinden biri rastgele seçiliyor.", "O, K, U, L", ["O, U", "K, L", "O, K, U, L, A"]), ("Yılın aylarından biri rastgele seçiliyor.", "12 ay", ["4 ay", "10 ay", "11 ay"])])
    if ('od', t[0]) in KUL: raise Atla
    KUL.add(('od', t[0]))
    return q(f"{t[0]} Tüm olası durumlar hangisidir?", t[1], t[2], f"Olası durumlar: {t[1]}.")
def o_sayi(R):
    rs_, ns, ac = torba(R); n = sum(ns)
    return q(f"Bir torbada {ac} vardır. Torbadan rastgele bir bilye çekildiğinde kaç farklı olası durum (bilye) vardır?", str(n), sec(R, str(n), [str(len(rs_)), str(n - 1), str(n + 1), str(max(ns))]), f"Her bilye bir olası durumdur: {' + '.join(map(str, ns))} = {n}.")
def o_esit(R):
    rs_, ns, ac = torba(R); tip = len(set(ns)) == 1
    v = "Eşit şanslıdır" if tip else "Eşit şanslı değildir"
    return q(f"Bir torbada {ac} vardır. Rastgele çekilen bir bilyenin her renkten olma olayları için ne söylenebilir?", v, ["Eşit şanslıdır" if not tip else "Eşit şanslı değildir", "Hiçbir rengin çekilme olasılığı yoktur", "Yalnızca kırmızı çekilebilir"] if True else [], f"Renk sayıları {'eşit' if tip else 'farklı'}; bu yüzden {v.lower()}.")
def o_enaz(R):
    rs_, ns, ac = torba(R, 4)
    if len(set(ns)) < 4: raise Atla
    tip = R.choice(['en çok', 'en az']); i = ns.index(max(ns) if tip == 'en çok' else min(ns))
    return q(f"Bir torbada {ac} vardır. Rastgele çekilen bir bilyenin hangi renkte olma olasılığı {tip}tır?", rs_[i], [r for j, r in enumerate(rs_) if j != i], f"Sayısı {tip} olan renk: {rs_[i]} ({ns[i]} tane).")
def o_ekle(R):
    a, b = R.sample(range(2, 12), 2); r1, r2 = R.sample(RENK, 2); m, n = max(a, b), min(a, b)
    if m == n: raise Atla
    v = m - n
    return q(f"Bir torbada {m} {r1} ve {n} {r2} bilye vardır. Torbaya en az kaç {r2} bilye eklenirse iki rengin çekilme olasılıkları eşit olur?", str(v), sec(R, str(v), [str(m), str(m + n), str(v + 1), str(v * 2)]), f"Sayılar eşit olmalı: {m} − {n} = {v}.")
GU1 = {"kesin olay": ["Bir zar atıldığında 7'den küçük bir sayı gelmesi", "Ocak ayının 31 gün çekmesi", "Bir madeni para atıldığında yazı ya da tura gelmesi"],
       "imkânsız olay": ["Bir zar atıldığında 7 gelmesi", "Şubat ayının 32 gün çekmesi", "Yalnızca kırmızı bilye olan torbadan mavi bilye çekilmesi"],
       "eşit şanslı olay": ["Madeni para atıldığında yazı gelmesi", "Zar atıldığında 3 gelmesi", "Eşit sayıda kırmızı ve mavi bilye olan torbadan kırmızı çekilmesi"]}
NE1 = [("Bir olayın olasılığı 0 ile 1 arasındadır (0 ve 1 dahil).", True, ""), ("Kesin olayın olasılığı 1'dir.", True, ""), ("İmkânsız olayın olasılığı 0'dır.", True, ""),
       ("Hilesiz bir zarda her sayının gelme olasılığı eşittir.", True, ""), ("Bir olayın olasılığı 1'den büyük olabilir.", False, "en çok 1'dir"), ("Olasılık negatif olabilir.", False, "en az 0'dır"),
       ("Bir madeni para atıldığında yazı gelmesi kesin olaydır.", False, "eşit şanslı bir olaydır"), ("Olası durumların her biri bir çıktıdır.", True, ""), ("Bir torbadaki bilye sayısı arttıkça olası durum sayısı azalır.", False, "artar")]
K[1] = {
 'kolay': uret([o_durum, o_sayi, gs(GU1, "“{x}” hangi tür olaydır?", ekstra=["bağımlı olay", "sürekli olay"]), dogru_s(NE1, DS("Olası durumlar"))], 15, tavan=5),
 'zor': uret([o_enaz, o_esit, o_ekle, gh(GU1, "Aşağıdakilerden hangisi {g}dır?"), dogru_s(NE1, YS("Olasılık kavramları"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("Bir torbada yalnızca kırmızı ve mavi bilyeler vardır. Kırmızı bilye sayısı mavinin 2 katıdır. Torbaya 6 mavi bilye eklenince iki rengin çekilme olasılıkları eşit oluyor. Başlangıçta torbada kaç bilye vardır?", "18", ["12", "24", "9"], "Mavi x, kırmızı 2x; x + 6 = 2x → x = 6; toplam 18.")])
                + [o_ekle, o_enaz, gh(GU1, "Aşağıdakilerden hangisi {g} değildir?", degil=True, ad='ghd'), oncul_s(NE1, 4)], 15, tavan=5),
}
# ---------------- K2 Olasılık hesaplama ----------------
def p_torba(R):
    rs_, ns, ac = torba(R); i = R.randrange(3); n = sum(ns); v = Fr(ns[i], n)
    return q(f"Bir torbada {ac} vardır. Rastgele çekilen bir bilyenin {rs_[i]} olma olasılığı kaçtır?", kesF(v), sec(R, kesF(v), [kes(ns[i], n - ns[i]) if n - ns[i] else kes(1, 2), kesF(Fr(1, 3)), kesF(1 - v), kes(1, ns[i]) if ns[i] > 1 else kes(ns[i] + 1, n)]), f"İstenen durum {ns[i]}, tüm durumlar {n}: {kesF(v)}.")
def p_zar(R):
    t = R.choice([("çift sayı", [2, 4, 6]), ("asal sayı", [2, 3, 5]), ("3'ten büyük sayı", [4, 5, 6]), ("5'ten küçük sayı", [1, 2, 3, 4]), ("3'ün katı", [3, 6]), ("tek sayı", [1, 3, 5]), ("6'nın böleni", [1, 2, 3, 6]), ("2'den küçük ya da eşit sayı", [1, 2])])
    if ('pz', t[0]) in KUL: raise Atla
    KUL.add(('pz', t[0])); v = Fr(len(t[1]), 6)
    return q(f"Hilesiz bir zar atıldığında üst yüze {t[0]} gelme olasılığı kaçtır?", kesF(v), sec(R, kesF(v), [kesF(Fr(len(t[1]) + 1, 6)), kesF(Fr(len(t[1]) - 1, 6)) if len(t[1]) > 1 else kes(1, 3), kesF(1 - v), kes(1, len(t[1]))]), f"Uygun durumlar {t[1]} ({len(t[1])} tane) / 6 = {kesF(v)}.")
def p_kart(R):
    n = R.randint(10, 30); t = R.choice(['çift', 'tek', 'asal', "3'ün katı", "5'in katı", "4'ün katı"])
    f = {'çift': lambda x: x % 2 == 0, 'tek': lambda x: x % 2, 'asal': asal, "3'ün katı": lambda x: x % 3 == 0, "5'in katı": lambda x: x % 5 == 0, "4'ün katı": lambda x: x % 4 == 0}[t]
    k = sum(1 for x in range(1, n + 1) if f(x)); v = Fr(k, n)
    return q(f"1'den {n}'e kadar numaralandırılmış {n} karttan rastgele biri çekiliyor. Çekilen kartın {t} bir sayı olma olasılığı kaçtır?", kesF(v), sec(R, kesF(v), [kes(k, n - k) if n - k else kes(1, 2), kesF(Fr(k + 1, n)), kesF(Fr(max(k - 1, 1), n)), kesF(1 - v)]), f"Uygun durum {k}, tüm durum {n}: {kes(k, n)}" + (f" = {kesF(v)}." if v.denominator != n else "."))
def p_degil(R):
    rs_, ns, ac = torba(R); i = R.randrange(3); n = sum(ns); v = Fr(n - ns[i], n)
    return q(f"Bir torbada {ac} vardır. Rastgele çekilen bir bilyenin {rs_[i]} olmama olasılığı kaçtır?", kesF(v), sec(R, kesF(v), [kesF(Fr(ns[i], n)), kesF(Fr(n - ns[i], n + 1)), kes(n - ns[i], ns[i]) if ns[i] else kes(1, 2), kesF(Fr(1, 2)) if v != Fr(1, 2) else kes(1, 3)]), f"1 − {kes(ns[i], n)} = {kesF(v)}.")
def p_geri(R):
    k = R.randint(2, 8); n = k * R.randint(2, 6); v = Fr(k, n); r = R.choice(RENK)
    return q(f"Bir torbadaki bilyelerden {k} tanesi {r} renklidir. Rastgele çekilen bir bilyenin {r} olma olasılığı {kesF(v)} olduğuna göre torbada kaç bilye vardır?", str(n), sec(R, str(n), [str(n + k), str(n - k), str(k * v.denominator + 1), str(2 * n)]), f"{k} / n = {kesF(v)} → n = {n}.")
def p_ekle(R):
    a, b = R.randint(2, 6), R.randint(3, 8); r1, r2 = R.sample(RENK, 2); x = R.randint(1, 6)
    v = Fr(a + x, a + b + x)
    return q(f"Bir torbada {a} {r1} ve {b} {r2} bilye vardır. Torbaya {x} {r1} bilye daha eklenirse rastgele çekilen bir bilyenin {r1} olma olasılığı kaç olur?", kesF(v), sec(R, kesF(v), [kesF(Fr(a, a + b)), kesF(Fr(a + x, a + b)) if a + x < a + b else kes(a + x, a + b + 2 * x), kesF(Fr(b, a + b + x)), kesF(1 - v)]), f"{r1.capitalize()} {a + x}, toplam {a + b + x}: {kesF(v)}.")
def p_kelime(R):
    w = R.choice(["MATEMATİK", "OLASILIK", "ANKARA", "KARADENİZ", "İSTANBUL", "BAŞARI", "KİTAPLIK", "ÖĞRETMEN"])
    if ('pk', w) in KUL: raise Atla
    KUL.add(('pk', w)); h = R.choice(sorted(set(w))); k = w.count(h); v = Fr(k, len(w))
    return q(f"“{w}” kelimesinin harfleri ayrı kartlara yazılıp bir torbaya atılıyor. Rastgele çekilen kartta “{h}” harfi yazma olasılığı kaçtır?", kesF(v), sec(R, kesF(v), [kes(1, len(w)) if k > 1 else kes(2, len(w)), kes(k, len(set(w))), kesF(1 - v), kes(k, len(w) - k) if len(w) - k else kes(1, 2)]), f"{len(w)} harfin {k} tanesi “{h}”: {kesF(v)}.")
NE2 = [("Olasılık = istenen durum sayısı ÷ tüm olası durum sayısı.", True, ""), ("Bir olayın olma ve olmama olasılıklarının toplamı 1'dir.", True, ""), ("Zar atıldığında 7 gelme olasılığı 1/7'dir.", False, "imkânsız olaydır, olasılığı 0'dır"),
       ("Bir torbadaki bütün bilyeler maviyse mavi çekme olasılığı 1'dir.", True, ""), ("Bir olayın olasılığı 3/2 olabilir.", False, "1'den büyük olamaz"), ("Madeni para atıldığında tura gelme olasılığı 1/2'dir.", True, ""),
       ("Olası durumların olasılıkları toplamı 1'dir.", True, ""), ("Bir olayın olma olasılığı 1/4 ise olmama olasılığı 1/4'tür.", False, "3/4'tür"), ("Torbaya bir renkten bilye eklemek o rengin olasılığını artırır.", True, "")]
K[2] = {
 'kolay': uret([p_torba, p_zar, p_kart, dogru_s(NE2, DS("Olasılık hesaplama"))], 15, tavan=5),
 'zor': uret([p_degil, p_kart, p_kelime, p_geri, p_torba, dogru_s(NE2, YS("Olasılık"), yanlis=True)], 15, tavan=3),
 'cokzor': uret(L([("Bir torbada 4 kırmızı, 6 mavi bilye vardır. Torbadan bir mavi bilye çekilip dışarı alındıktan sonra ikinci kez çekilen bilyenin mavi olma olasılığı kaçtır?", "{{5/9}}", ["{{6/10}}", "{{3/5}}", "{{4/9}}"], "Kalan 9 bilyenin 5'i mavi: 5/9.")])
                + [p_ekle, p_geri, p_kelime, p_degil, oncul_s(NE2, 4)], 15, tavan=4),
}
NEU = NE1 + NE2
U = {
 'kolay': uret([o_durum, o_sayi, p_torba, p_zar, p_kart, gs(GU1, "Olay: “{x}”<br>Bu hangi tür olaydır?", 'guU', ekstra=["bağımlı olay", "sürekli olay"])], 20, tavan=4),
 'zor': uret([o_enaz, o_ekle, p_degil, p_kelime, p_geri, dogru_s(NEU, YS("Olasılık"), yanlis=True)], 20, tavan=4),
 'cokzor': uret([p_ekle, p_geri, p_kelime, o_ekle, p_degil, oncul_s(NEU, 4)], 20, tavan=4),
}
