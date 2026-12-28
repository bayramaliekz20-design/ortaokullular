# 8. sınıf Matematik · 8. ünite: Eşitsizlikler
K = {}
ISR = {'<': '<', '>': '>', '≤': '≤', '≥': '≥'}
TERS = {'<': '>', '>': '<', '≤': '≥', '≥': '≤'}
def sd(a, op, b=None, op2=None):
    """Sayı doğrusu SVG: x op a (tek taraflı) ya da a op x op2 b (iki taraflı)."""
    W, H = 300, 46; lo, hi = (a - 5, a + 5) if b is None else (a - 3, b + 3)
    X = lambda v: 14 + (W - 28) * (v - lo) / (hi - lo)
    s = [f"<svg viewBox='0 0 {W} {H}' width='{W}' height='{H}' style='max-width:100%;font:10px sans-serif'><line x1='4' x2='{W - 4}' y1='22' y2='22' stroke='currentColor'/>"
         f"<path d='M{W - 4},22 l-6,-4 v8z M4,22 l6,-4 v8z' fill='currentColor'/>"]
    for v in range(lo, hi + 1):
        s.append(f"<line x1='{X(v):.1f}' x2='{X(v):.1f}' y1='18' y2='26' stroke='currentColor'/><text x='{X(v):.1f}' y='40' text-anchor='middle' fill='currentColor'>{ts(v)}</text>")
    def nok(v, dolu): s.append(f"<circle cx='{X(v):.1f}' cy='22' r='4' fill='{'#e8590c' if dolu else 'white'}' stroke='#e8590c' stroke-width='2'/>")
    if b is None:
        x2 = W - 6 if op in '>≥' else 6
        s.append(f"<line x1='{X(a):.1f}' x2='{x2}' y1='22' y2='22' stroke='#e8590c' stroke-width='4'/>"); nok(a, op in '≤≥')
    else:
        s.append(f"<line x1='{X(a):.1f}' x2='{X(b):.1f}' y1='22' y2='22' stroke='#e8590c' stroke-width='4'/>"); nok(a, op == '≤'); nok(b, op2 == '≤')
    s.append("</svg>"); return "".join(s)
# ---------------- K1 İfade etme ve sayı doğrusu ----------------
SOZ = [("Bir asansöre en fazla 8 kişi binebilir.", "x ≤ 8", ["x < 8", "x ≥ 8", "x > 8"]), ("Bu filmi 13 yaşından büyükler izleyebilir.", "x > 13", ["x ≥ 13", "x < 13", "x ≤ 13"]),
       ("Bir köprüden en az 3,5 m yüksekliğindeki araçlar geçemez.", "x ≥ 3,5", ["x > 3,5", "x ≤ 3,5", "x < 3,5"]), ("Otoyolda hız 120 km/sa'ten az olmalıdır.", "x < 120", ["x ≤ 120", "x > 120", "x ≥ 120"]),
       ("Sınavı geçmek için en az 50 puan almak gerekir.", "x ≥ 50", ["x > 50", "x < 50", "x ≤ 50"]), ("Bir bavulun ağırlığı 23 kg'ı geçmemelidir.", "x ≤ 23", ["x < 23", "x ≥ 23", "x > 23"]),
       ("Bu oyuncak 3 yaşından küçük çocuklar için uygun değildir.", "x ≥ 3", ["x > 3", "x < 3", "x ≤ 3"]), ("Bir otoparka 2 m'den yüksek araçlar giremez.", "x ≤ 2", ["x < 2", "x > 2", "x ≥ 2"]),
       ("Bir sınıfın mevcudu 30'dan fazladır.", "x > 30", ["x ≥ 30", "x < 30", "x ≤ 30"]), ("Bir yarışmaya en çok 5 kişilik takımlar katılabilir.", "x ≤ 5", ["x < 5", "x > 5", "x ≥ 5"])]
def s_soz(R):
    t = R.choice(_bos(SOZ, lambda x: ('ss', x[0]))); KUL.add(('ss', t[0]))
    return q(f"“{t[0]}” ifadesini x ile gösteren eşitsizlik hangisidir?", t[1], t[2], f"Doğru gösterim {t[1]}.")
def s_ciz(R):
    a = R.randint(-4, 6); op = R.choice(list(ISR))
    secs = [f"x {o} {ts(a)}" for o in ISR]
    return q(f"Sayı doğrusunda gösterilen eşitsizlik hangisidir?<br>{sd(a, op)}", f"x {op} {ts(a)}", [x for x in secs if x != f"x {op} {ts(a)}"], "İçi dolu daire sayının dahil olduğunu, boş daire dahil olmadığını gösterir; ok yönü büyük ya da küçük olmayı belirtir.")
def s_iki(R):
    a = R.randint(-5, 2); b = a + R.randint(3, 6); o1, o2 = R.choice(['<', '≤']), R.choice(['<', '≤'])
    d = f"{ts(a)} {o1} x {o2} {ts(b)}"
    yan = [f"{ts(a)} {'≤' if o1 == '<' else '<'} x {o2} {ts(b)}", f"{ts(a)} {o1} x {'≤' if o2 == '<' else '<'} {ts(b)}", f"{ts(a)} {'≤' if o1 == '<' else '<'} x {'≤' if o2 == '<' else '<'} {ts(b)}"]
    return q(f"Sayı doğrusunda gösterilen eşitsizlik hangisidir?<br>{sd(a, o1, b, o2)}", d, yan, "Uçlardaki dairelerin dolu ya da boş olmasına dikkat edilir.")
def s_tam(R):
    a = R.randint(-6, 3); b = a + R.randint(2, 7); o1, o2 = R.choice(['<', '≤']), R.choice(['<', '≤'])
    v = (b - a + 1) - (o1 == '<') - (o2 == '<')
    return q(f"{ts(a)} {o1} x {o2} {ts(b)} eşitsizliğini sağlayan kaç tam sayı vardır?", str(v), sec(R, str(v), yakin(R, v, 3)), f"Tam sayılar {ts(a + (o1 == '<'))} ile {ts(b - (o2 == '<'))} arası: {v} tane.")
def s_enk(R):
    a = R.randint(-8, 8); op = R.choice(['>', '≥', '<', '≤'])
    if op in '>≥': v = a + 1 if op == '>' else a; tip = 'en küçük'
    else: v = a - 1 if op == '<' else a; tip = 'en büyük'
    return q(f"x {op} {ts(a)} eşitsizliğini sağlayan {tip} tam sayı kaçtır?", ts(v), sec(R, ts(v), [ts(x) for x in [a, a + 1, a - 1, a + 2, a - 2] if x != v]), f"x {op} {ts(a)} → {tip} tam sayı {ts(v)}.")
NE1 = [("Sayı doğrusunda içi dolu daire, sayının çözüme dahil olduğunu gösterir.", True, ""), ("“En az” ifadesi ≥ ile gösterilir.", True, ""), ("“En fazla” ifadesi < ile gösterilir.", False, "≤ ile gösterilir"),
       ("x > 3 eşitsizliğinde 3 çözüme dahildir.", False, "dahil değildir"), ("Eşitsizliğin çözüm kümesinde sonsuz sayıda gerçek sayı olabilir.", True, ""), ("“-den fazla” ifadesi > ile gösterilir.", True, ""),
       ("Boş daire, sayının çözüme dahil olmadığını gösterir.", True, ""), ("x ≤ 5 eşitsizliğini sağlayan en büyük tam sayı 4'tür.", False, "5'tir"), ("−2 < x < 3 eşitsizliğini sağlayan 4 tam sayı vardır.", True, "")]
K[1] = {
 'kolay': uret([s_soz, s_ciz, s_enk, dogru_s(NE1, DS("Eşitsizlikler"))], 15, tavan=5),
 'zor': uret([s_iki, s_tam, s_ciz, s_soz, dogru_s(NE1, YS("Eşitsizlikler"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("x tam sayısı için −3 ≤ x < 4 ve x ≠ 0 olduğuna göre x'in alabileceği değerlerin toplamı kaçtır?", "0", ["3", "6", "−3"], "x ∈ {−3, −2, −1, 1, 2, 3}; toplam (−3) + (−2) + (−1) + 1 + 2 + 3 = 0.")]) + [s_tam, s_iki, s_enk, oncul_s(NE1, 4)], 15, tavan=4),
}
# ---------------- K2 Eşitsizlikleri çözme ----------------
def c_basit(R):
    a = R.choice([2, 3, 4, 5]); x0 = R.randint(-5, 8); b = R.randint(-9, 9); op = R.choice(list(ISR)); c = a * x0 + b
    if b == 0: raise Atla
    d = f"x {op} {ts(x0)}"
    return q(f"{lin(a, b)} {op} {ts(c)} eşitsizliğinin çözümü hangisidir?", d, sec(R, d, [f"x {TERS[op]} {ts(x0)}", f"x {op} {ts(x0 + 1)}", f"x {op} {ts(-x0) if x0 else '1'}", f"x {op} {ts(c - b)}"]), f"{a}x {op} {ts(c - b)} → x {op} {ts(x0)}.")
def c_neg(R):
    a = R.choice([-2, -3, -4, -5]); x0 = R.randint(-5, 6); b = R.randint(-9, 9); op = R.choice(list(ISR)); c = a * x0 + b
    d = f"x {TERS[op]} {ts(x0)}"
    return q(f"{lin(a, b)} {op} {ts(c)} eşitsizliğinin çözümü hangisidir?", d, sec(R, d, [f"x {op} {ts(x0)}", f"x {TERS[op]} {ts(-x0) if x0 else '1'}", f"x {op} {ts(-x0) if x0 else '−1'}", f"x {TERS[op]} {ts(x0 + 1)}"]), f"{ts(a)}x {op} {ts(c - b)}; negatif sayıya bölünce yön değişir: x {TERS[op]} {ts(x0)}.")
def c_iki(R):
    x0 = R.randint(-4, 6); a, c = R.sample(range(2, 9), 2); b = R.randint(-8, 8); op = R.choice(['<', '>']); d_ = a * x0 + b - c * x0
    o = op if a > c else TERS[op]
    return q(f"{lin(a, b)} {op} {lin(c, d_)} eşitsizliğinin çözüm kümesi hangisidir?", f"x {o} {ts(x0)}", [f"x {TERS[o]} {ts(x0)}", f"x {o} {ts(x0 + 1)}", f"x {o} {ts(-x0) if x0 else '2'}"], f"{ts(a - c)}x {op} {ts(d_ - b)} → x {o} {ts(x0)}" + (" (negatife bölündüğü için yön değişti)." if a < c else "."))
def c_prob(R):
    s_ = R.randint(5, 12) * 10; f = R.randint(2, 8) * 5; B = s_ + f * R.randint(3, 10) + R.randint(1, f - 1); n = (B - s_) // f
    return q(f"Bir spor salonu üyelik için {s_} TL, her ders için {f} TL almaktadır. Bütçesi {B} TL olan Ece en fazla kaç ders alabilir?", str(n), sec(R, str(n), [str(n + 1), str(n - 1), str(B // f), str(n + 2)]), f"{s_} + {f}x ≤ {B} → x ≤ {kesF(Fr(B - s_, f))} → en fazla {n} ders.")
def c_tam(R):
    x0 = R.randint(-3, 5); a = R.choice([2, 3]); b = R.randint(1, 7); w = R.randint(3, 6)
    lo, hi = a * x0 + b, a * (x0 + w) + b
    v = w - 1
    return q(f"{ts(lo)} < {lin(a, b)} < {ts(hi)} eşitsizliğini sağlayan kaç tam sayı vardır?", str(v), sec(R, str(v), yakin(R, v, 3)), f"Her taraftan {b} çıkarıp {a}'ye böleriz: {ts(x0)} < x < {ts(x0 + w)} → {v} tam sayı.")
NE2 = [("Eşitsizliğin iki tarafı negatif bir sayıyla çarpılırsa yön değişir.", True, ""), ("Eşitsizliğin iki tarafına aynı sayı eklenirse yön değişir.", False, "değişmez"),
       ("Eşitsizliğin iki tarafı pozitif sayıya bölünürse yön değişmez.", True, ""), ("−2x > 6 ise x > −3'tür.", False, "x < −3'tür"), ("3x ≤ 12 ise x ≤ 4'tür.", True, ""),
       ("Eşitsizlik çözümünde bulunan değerler kontrol edilebilir.", True, ""), ("Bir eşitsizliğin her zaman tek bir çözümü vardır.", False, "çözüm bir aralıktır"), ("x − 5 < 2 ise x < 7'dir.", True, "")]
K[2] = {
 'kolay': uret([c_basit, c_prob, dogru_s(NE2, DS("Eşitsizlik çözme"))], 15, tavan=6),
 'zor': uret([c_neg, c_iki, c_prob, c_basit, dogru_s(NE2, YS("Eşitsizlik çözme"), yanlis=True)], 15, tavan=4),
 'cokzor': uret(L([("Bir dikdörtgenin kısa kenarı x cm, uzun kenarı (x + 4) cm'dir. Çevresi 40 cm'den az ise x en fazla kaç olabilir? (x tam sayı)", "7", ["8", "18", "9"], "2(x + x + 4) < 40 → 4x + 8 < 40 → x < 8 → en fazla 7.")]) + [c_tam, c_iki, c_neg, oncul_s(NE2, 4)], 15, tavan=4),
}
NEU = NE1 + NE2
U = {
 'kolay': uret([s_soz, s_ciz, s_enk, c_basit, c_prob, dogru_s(NEU, DS("Eşitsizlikler"))], 20, tavan=4),
 'zor': uret([s_iki, s_tam, c_neg, c_iki, c_prob, dogru_s(NEU, YS("Eşitsizlikler"), yanlis=True)], 20, tavan=4),
 'cokzor': uret([c_tam, c_iki, s_tam, c_neg, s_iki, oncul_s(NEU, 4)], 20, tavan=4),
}
