# 7. sınıf Matematik · 7. ünite: Veriden Olasılığa
# K1 Olay, tümleyen ve eş olasılık · K2 Ayrık olan ve olmayan olaylar
K = {}
RENK = ["kırmızı", "mavi", "yeşil", "sarı", "beyaz", "mor"]
def _torba(R, n=3):
    r = R.sample(RENK, n); s = [R.randint(1, 9) for _ in r]
    return r, s
def _tstr(r, s): return ", ".join(f"{a} {b}" for a, b in zip(s, r))

# ---------------- K1 ----------------
def k1_top(R):
    r, s = _torba(R); i = R.randint(0, 2); t = sum(s); p = Fr(s[i], t)
    return q(f"Bir torbada {_tstr(r, s)} top vardır. Rastgele çekilen bir topun {r[i]} olma olasılığı kaçtır?", kesF(p), sec(R, kesF(p), [kes(s[i], t - s[i]) if t - s[i] else "1", kesF(1 - p), kes(1, len(r)), kesF(Fr(s[(i + 1) % 3], t))]), f"İstenen {s[i]}, tüm durumlar {t}: {kes(s[i], t)}" + (f" = {kesF(p)}." if p.denominator != t else "."))
def k1_tum(R):
    r, s = _torba(R); i = R.randint(0, 2); t = sum(s); p = Fr(t - s[i], t)
    return q(f"Bir torbada {_tstr(r, s)} top vardır. Rastgele çekilen bir topun {r[i]} olmama olasılığı kaçtır?", kesF(p), sec(R, kesF(p), [kesF(1 - p), kes(2, 3), kes(t - s[i], s[i]) if s[i] else "1", kesF(Fr(s[(i + 1) % 3], t))]), f"Tümleyen olay: 1 − {kes(s[i], t)} = {kesF(p)}.")
def k1_zar(R):
    tip = R.choice([("asal sayı", [2, 3, 5]), ("çift sayı", [2, 4, 6]), ("4'ten büyük sayı", [5, 6]), ("3'ün katı", [3, 6]), ("6'dan küçük sayı", [1, 2, 3, 4, 5]), ("tek sayı", [1, 3, 5]), ("7", []), ("1'den büyük sayı", [2, 3, 4, 5, 6])])
    p = Fr(len(tip[1]), 6); d = kesF(p) if 0 < p < 1 else str(int(p))
    return q(f"Hilesiz bir zar atıldığında üst yüze {tip[0]} gelme olasılığı kaçtır?", d, sec(R, d, [kesF(Fr(x, 6)) if 0 < x < 6 else str(x // 6) for x in range(0, 7) if Fr(x, 6) != p] + [kes(len(tip[1]), 5)]), f"Olası durumlar 6; istenen: {', '.join(map(str, tip[1])) or 'yok'} → {kes(len(tip[1]), 6)}" + (f" = {d}." if d != kes(len(tip[1]), 6) else "."))
def k1_kart(R):
    n = R.choice([10, 12, 15, 20]); tip = R.choice([("çift", lambda x: x % 2 == 0), ("3'ün katı", lambda x: x % 3 == 0), ("asal", lambda x: asal(x)), ("5'ten büyük", lambda x: x > 5), ("4'ün katı", lambda x: x % 4 == 0)])
    c = sum(tip[1](x) for x in range(1, n + 1)); p = Fr(c, n)
    return q(f"1'den {n}'e kadar numaralandırılmış kartlardan rastgele biri çekiliyor. Çekilen kartın {tip[0]} bir sayı olma olasılığı kaçtır?".replace(f"1'den {n}'e", f"1'den {ek(n, 'e')}"), kesF(p), sec(R, kesF(p), [kesF(1 - p), kes(c, n - c) if n - c else "1", kesF(Fr(c + 1, n)), kesF(Fr(c - 1, n)) if c > 1 else kesF(Fr(c + 2, n))]), f"{tip[0].capitalize()} sayılar {c} tane; {kes(c, n)} = {kesF(p)}.")
def k1_eksik(R):
    r, s = _torba(R, 2); t = sum(s); k = R.randint(1, 6)
    p = Fr(s[0], t)
    x = R.randint(1, 8); t2 = s[0] + x; p2 = Fr(s[0], t2)
    return q(f"Bir torbada {s[0]} {r[0]} top ve bir miktar {r[1]} top vardır. Rastgele çekilen bir topun {r[0]} olma olasılığı {kesF(p2)} ise torbada kaç {r[1]} top vardır?", str(x), sec(R, str(x), [str(x + 1), str(x - 1) if x > 1 else str(x + 3), str(t2), str(p2.denominator)]), f"{s[0]} / (toplam) = {kesF(p2)} → toplam {t2}; {r[1]}: {t2} − {s[0]} = {x}.")
def k1_ekle(R):
    r, s = _torba(R, 2); t = sum(s); e = R.randint(1, 5); p = Fr(s[0] + e, t + e)
    return q(f"Bir torbada {_tstr(r, s)} top vardır. Torbaya {e} {r[0]} top daha eklenirse rastgele çekilen bir topun {r[0]} olma olasılığı kaç olur?", kesF(p), sec(R, kesF(p), [kesF(Fr(s[0], t)), kesF(Fr(s[0] + e, t)), kesF(Fr(s[1], t + e)), kesF(Fr(e, t + e))]), f"Yeni durumda {s[0] + e} {r[0]}, toplam {t + e}: {kes(s[0] + e, t + e)}" + (f" = {kesF(p)}." if p.denominator != t + e else "."))
OT = {"kesin olay": ["Zar atıldığında 7'den küçük bir sayı gelmesi", "Yalnızca mavi top bulunan torbadan mavi top çekilmesi", "Bir haftada 7 gün olması"],
      "imkânsız olay": ["Zar atıldığında 7 gelmesi", "Yalnızca mavi top bulunan torbadan kırmızı top çekilmesi", "Madenî para atıldığında hem yazı hem tura gelmesi"],
      "eş olasılıklı çıktılar": ["Hilesiz madenî paranın yazı ya da tura gelmesi", "Hilesiz zarın 1, 2, 3, 4, 5 ya da 6 gelmesi", "Eş büyüklükteki 4 bölmeli çarkta her bölmenin gelmesi"]}
K1_K = L([("Bir olayın olasılığı hangi aralıktadır?", "0 ile 1 arasında (0 ve 1 dahil)", ["−1 ile 1 arasında", "1 ile 10 arasında", "0'dan büyük her sayı"], "0 ≤ P(A) ≤ 1."),
          ("Bir olay ile tümleyeninin olasılıkları toplamı kaçtır?", "1", ["0", "{{1/2}}", "2"], "P(A) + P(A') = 1.")])
K1_C = L([("Bir olayın olma olasılığı tümleyeninin olma olasılığının 3 katıdır. Bu olayın olma olasılığı kaçtır?", "{{3/4}}", ["{{1/4}}", "{{1/3}}", "{{2/3}}"], "P + P/3 = 1 → P = 3/4.")])
K[1] = {
 'kolay': uret(K1_K + [k1_top, k1_zar, gs(OT, "“{x}” hangisine örnektir?", ekstra=["ayrık olmayan olay"])], 15, tavan=5),
 'zor': uret([k1_tum, k1_kart, k1_ekle, k1_top, k1_zar, gh(OT, "Aşağıdakilerden hangisi “{g}” örneğidir?")], 15, tavan=3),
 'cokzor': uret(K1_C + [k1_eksik, k1_ekle, k1_kart, k1_tum, gh(OT, "Aşağıdakilerden hangisi “{g}” değildir?", degil=True)], 15, tavan=3),
}

# ---------------- K2 Ayrık olaylar ----------------
SAY = [("çift sayı", lambda x: x % 2 == 0), ("tek sayı", lambda x: x % 2 == 1), ("asal sayı", lambda x: asal(x)), ("3'ün katı", lambda x: x % 3 == 0),
       ("4'ten büyük sayı", lambda x: x > 4), ("3'ten küçük sayı", lambda x: x < 3), ("5", lambda x: x == 5), ("6'nın böleni", lambda x: 6 % x == 0)]
def _ayrik(A, B, n=6): return not any(A[1](x) and B[1](x) for x in range(1, n + 1))
def k2_ayrik_mi(R):
    A, B = R.sample(SAY, 2); a = _ayrik(A, B); d = "Ayrık olaylardır." if a else "Ayrık olmayan olaylardır."
    ort = [x for x in range(1, 7) if A[1](x) and B[1](x)]
    return q(f"Bir zar atılıyor. “{A[0]} gelmesi” ve “{B[0]} gelmesi” olayları için hangisi doğrudur?", d, ["Ayrık olmayan olaylardır." if a else "Ayrık olaylardır.", "Tümleyen olaylardır." if not (a and all(A[1](x) != B[1](x) for x in range(1, 7))) else "İmkânsız olaylardır.", "Kesin olaylardır."],
             "Ortak çıktı yok, aynı anda gerçekleşemezler." if a else f"Ortak çıktı(lar): {', '.join(map(str, ort))}; aynı anda gerçekleşebilirler.")
def k2_veya(R):
    while True:
        A, B = R.sample(SAY, 2)
        if _ayrik(A, B): break
    pa = sum(A[1](x) for x in range(1, 7)); pb = sum(B[1](x) for x in range(1, 7)); p = Fr(pa + pb, 6)
    return q(f"Bir zar atılıyor. Üst yüze {A[0]} veya {B[0]} gelme olasılığı kaçtır?", kesF(p) if p < 1 else "1", sec(R, kesF(p) if p < 1 else "1", [kesF(Fr(pa * pb, 36)) if pa * pb else "0", kesF(Fr(pa, 6)), kesF(Fr(pb, 6)), kesF(Fr(pa + pb - 1, 6)) if pa + pb > 1 else "{{1/3}}"]), f"Ayrık olaylar: {kes(pa, 6)} + {kes(pb, 6)} = {kes(pa + pb, 6)}.")
def k2_veya_ortak(R):
    while True:
        A, B = R.sample(SAY, 2)
        if not _ayrik(A, B) and A[0] != B[0]: break
    S = [x for x in range(1, 7) if A[1](x) or B[1](x)]; pa = sum(A[1](x) for x in range(1, 7)); pb = sum(B[1](x) for x in range(1, 7))
    p = Fr(len(S), 6); d = kesF(p) if p < 1 else "1"; yanl = Fr(pa + pb, 6)
    return q(f"Bir zar atılıyor. Üst yüze {A[0]} veya {B[0]} gelme olasılığı kaçtır?", d, sec(R, d, [kesF(yanl) if yanl < 1 else ("1" if yanl == 1 else kes(pa + pb, 6)), kesF(Fr(pa, 6)), kesF(Fr(pb, 6)), kesF(Fr(len(S) - 1, 6))]), f"Olaylar ayrık değil; ortak çıktılar bir kez sayılır: {{{', '.join(map(str, S))}}} → {kes(len(S), 6)}.")
def k2_top_veya(R):
    r, s = _torba(R, 3); t = sum(s); i, j = R.sample(range(3), 2); p = Fr(s[i] + s[j], t)
    return q(f"Bir torbada {_tstr(r, s)} top vardır. Rastgele çekilen bir topun {r[i]} veya {r[j]} olma olasılığı kaçtır?", kesF(p), sec(R, kesF(p), [kesF(Fr(s[i], t)), kesF(Fr(s[i] * s[j], t * t)), kesF(1 - p), kesF(Fr(s[i] + s[j], t + 1))]), f"Ayrık olaylar: {kes(s[i], t)} + {kes(s[j], t)} = {kes(s[i] + s[j], t)}.")
def k2_kart(R):
    n = R.choice([10, 12, 15, 20]); A = ("çift", lambda x: x % 2 == 0); B = R.choice([("5'in katı", lambda x: x % 5 == 0), ("3'ün katı", lambda x: x % 3 == 0)])
    S = [x for x in range(1, n + 1) if A[1](x) or B[1](x)]; pa = sum(A[1](x) for x in range(1, n + 1)); pb = sum(B[1](x) for x in range(1, n + 1))
    p = Fr(len(S), n)
    return q(f"1'den {ek(n, 'e')} kadar numaralı kartlardan biri çekiliyor. Kartın çift sayı veya {B[0]} olma olasılığı kaçtır?", kesF(p), sec(R, kesF(p), [kesF(Fr(pa + pb, n)), kesF(Fr(pa, n)), kesF(Fr(len(S) - 1, n)), kesF(1 - p)]), f"Çift: {pa}, {B[0]}: {pb}, ikisi birden: {pa + pb - len(S)}; {pa} + {pb} − {pa + pb - len(S)} = {len(S)} → {kes(len(S), n)}.")
AY = [("Ayrık olaylar aynı anda gerçekleşemez.", True, ""), ("Bir olay ile tümleyeni ayrık olaylardır.", True, ""), ("Ayrık olaylarda “veya” olasılığı olasılıkların toplamıdır.", True, ""),
      ("Ayrık olmayan iki olayın ortak çıktısı yoktur.", False, "ortak çıktısı vardır"), ("Ayrık olmayan olaylarda ortak çıktılar iki kez sayılmalıdır.", False, "bir kez sayılır"),
      ("Zarın çift ve asal gelmesi ayrık olaylardır.", False, "2 ortak çıktıdır"), ("Zarın tek ve çift gelmesi ayrık olaylardır.", True, ""), ("İki ayrık olayın olasılıkları toplamı 1'i geçemez.", True, "")]
K2_K = L([("Aynı anda gerçekleşemeyen olaylara ne ad verilir?", "Ayrık olaylar", ["Kesin olaylar", "Eş olasılıklı olaylar", "Ayrık olmayan olaylar"], "Ortak çıktıları yoktur.")])
K[2] = {
 'kolay': uret(K2_K + [k2_ayrik_mi, k2_top_veya, k2_veya, dogru_s(AY, DS("Ayrık olaylar"))], 15, tavan=4),
 'zor': uret([k2_veya, k2_veya_ortak, k2_ayrik_mi, k2_top_veya, dogru_s(AY, YS("Ayrık olaylar"), yanlis=True)], 15, tavan=4),
 'cokzor': uret([k2_veya_ortak, k2_kart, oncul_s(AY), oncul_s(AY, 4), k2_veya, k1_eksik], 15, tavan=4),
}
U = {
 'kolay': uret([k1_top, k1_zar, k1_tum, k2_ayrik_mi, k2_top_veya, gs(OT, "“{x}” nasıl bir olaydır?", 'otU', ekstra=["ayrık olmayan olay"])], 20, tavan=4),
 'zor': uret([k1_kart, k1_ekle, k1_tum, k2_veya, k2_veya_ortak, k2_top_veya, gh(OT, "Hangisi “{g}” örneğidir?", ad='otUg')], 20, tavan=4),
 'cokzor': uret([k1_eksik, k1_ekle, k2_kart, k2_veya_ortak, k1_kart, oncul_s(AY, 4), dogru_s(AY, YS("Olasılık"), yanlis=True)], 20, tavan=4),
}
