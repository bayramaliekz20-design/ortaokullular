# 7. sınıf İngilizce denemeleri için ortak yardımcılar (6. sınıftan)

def L(rows):
    """[(soru, doğru, [3 yanlış], açıklama)] → soru listesi"""
    return [q(a, b, c, d) for a, b, c, d in rows]

def ing(v):
    if v in ('swim', 'run', 'sit', 'get', 'cut', 'shop', 'stop', 'put', 'jog', 'plan', 'dig', 'chat', 'skip', 'hit', 'begin', 'win'): return v + v[-1] + 'ing'
    if v.endswith('ie'): return v[:-2] + 'ying'
    if v.endswith('e') and not v.endswith(('ee', 'ye', 'oe')): return v[:-1] + 'ing'
    return v + 'ing'

def s3(v):
    if v == 'have': return 'has'
    if v in ('go', 'do'): return v + 'es'
    if v.endswith(('s', 'sh', 'ch', 'x', 'z', 'o')): return v + 'es'
    if v.endswith('y') and v[-2] not in 'aeiou': return v[:-1] + 'ies'
    return v + 's'

DUZ = {'good': ('better', 'best'), 'bad': ('worse', 'worst'), 'far': ('farther', 'farthest')}
UZUN = {'beautiful', 'dangerous', 'expensive', 'comfortable', 'interesting', 'crowded', 'modern', 'famous', 'peaceful', 'delicious', 'colourful', 'popular', 'traditional', 'intelligent', 'boring', 'exciting', 'difficult', 'important', 'careful', 'useful'}
def comp(a):
    if a in DUZ: return DUZ[a][0]
    if a in UZUN: return 'more ' + a
    if a in ('big', 'hot', 'thin', 'fat', 'sad', 'wet'): return a + a[-1] + 'er'
    if a.endswith('y'): return a[:-1] + 'ier'
    if a.endswith('e'): return a + 'r'
    return a + 'er'
def sup(a):
    if a in DUZ: return 'the ' + DUZ[a][1]
    if a in UZUN: return 'the most ' + a
    if a in ('big', 'hot', 'thin', 'fat', 'sad', 'wet'): return 'the ' + a + a[-1] + 'est'
    if a.endswith('y'): return 'the ' + a[:-1] + 'iest'
    if a.endswith('e'): return 'the ' + a + 'st'
    return 'the ' + a + 'est'
def comp_yanlis(a):
    """Bir sıfatın karşılaştırmasında öğrencilerin yaptığı tipik hatalar"""
    c = comp(a); yan = {'more ' + a, a + 'er', 'most ' + a, a + 'est', 'the ' + a + 'er', 'more ' + c if not c.startswith('more') else a + 'er'}
    if a.endswith('y'): yan |= {a + 'er', 'more ' + a}
    if a in DUZ: yan |= {a + 'er', 'more ' + a, 'the ' + DUZ[a][1]}
    yan.discard(c)
    return sorted(yan)

def kelime_tr(V, soru=None, bol=None):
    """İngilizce kelime → Türkçe anlam"""
    return kavram_s(V, soru or ["“{k}” kelimesinin Türkçe anlamı hangisidir?", "What does “{k}” mean in Turkish?", "“{k}” sözcüğünün Türkçe karşılığı hangisidir?"], bol=bol)

def kelime_en(V, soru=None, bol=None):
    """Türkçe anlam → İngilizce kelime"""
    return tanim_s(V, soru or ["“{t}” anlamına gelen İngilizce sözcük hangisidir?", "Which word means “{t}”?", "“{t}” İngilizcede nasıl söylenir?"], bol=bol)

def bosluk(cumle, dogru, yan, acik):
    return q(cumle, dogru, yan, acik)

def _s(R, soru): return R.choice(soru) if isinstance(soru, list) else soru
def gh(G, soru, degil=False, ad='gh'):
    """G: {grup adı: [öğeler]}. Gruptan bir öğe (ya da 'değil' biçiminde gruba girmeyen öğe) sorar. Grup adı olduğu gibi yazılır."""
    def f(R):
        g = R.choice(list(G)); diger = [x for h in G if h != g for x in G[h]]
        if degil:
            if len(G[g]) < 3: raise Atla()
            x = R.choice(_bos(diger, lambda x: (ad + 'd', x))); KUL.add((ad + 'd', x)); yan = R.sample(G[g], 3)
            gx = [h for h in G if x in G[h]][0]
            return q(_s(R, soru).format(g=g), x, yan, f"{', '.join(yan)} → {g}. “{x}” ise {gx} grubundadır.")
        x = R.choice(_bos(G[g], lambda x: (ad, x))); KUL.add((ad, x)); yan = R.sample(diger, 3)
        return q(_s(R, soru).format(g=g), x, yan, f"“{x}” → {g}. Öteki seçenekler başka gruba aittir.")
    f.__name__ = 'gh'; return f
def gs(G, soru, ad='gs', ekstra=()):
    """Bir öğenin hangi gruba girdiğini sorar (grup adları olduğu gibi)."""
    def f(R):
        g = R.choice(list(G)); x = R.choice(_bos(G[g], lambda x: (ad, x))); KUL.add((ad, x))
        return q(_s(R, soru).format(x=x), g, sec(R, g, [h for h in G if h != g] + list(ekstra)), f"“{x}” → {g}.")
    f.__name__ = 'gs'; return f
def tn(F, soru, ad='tn', bol=None):
    """tanim_s gibi, ama ayrı anahtar: aynı listeyi başka kademede yeniden kullanmaya izin verir."""
    def f(R):
        k, t = R.choice(_bos(F[slice(*bol)] if bol else F, lambda x: (ad, x[0]))); KUL.add((ad, k))
        return q(_s(R, soru).format(t=t, k=k), k, sec(R, k, [x for x, _ in F if x != k]), f"{k}: {t}")
    f.__name__ = 'tn'; return f
def kv(F, soru, ad='kv', bol=None):
    def f(R):
        k, t = R.choice(_bos(F[slice(*bol)] if bol else F, lambda x: (ad, x[0]))); KUL.add((ad, k))
        return q(_s(R, soru).format(t=t, k=k), t, sec(R, t, [y for x, y in F if x != k]), f"{k}: {t}")
    f.__name__ = 'kv'; return f

IRR = {'go': 'went', 'see': 'saw', 'make': 'made', 'take': 'took', 'swim': 'swam', 'ride': 'rode', 'eat': 'ate', 'have': 'had', 'buy': 'bought', 'drink': 'drank',
       'come': 'came', 'catch': 'caught', 'sleep': 'slept', 'run': 'ran', 'write': 'wrote', 'find': 'found', 'fly': 'flew', 'do': 'did', 'get': 'got', 'build': 'built', 'sing': 'sang', 'give': 'gave', 'become': 'became', 'begin': 'began', 'win': 'won', 'grow': 'grew', 'leave': 'left', 'teach': 'taught', 'meet': 'met', 'know': 'knew', 'think': 'thought', 'send': 'sent', 'tell': 'told', 'lose': 'lost', 'wear': 'wore', 'speak': 'spoke', 'break': 'broke', 'choose': 'chose', 'fall': 'fell', 'feel': 'felt', 'bring': 'brought', 'read': 'read', 'say': 'said', 'sell': 'sold', 'spend': 'spent', 'draw': 'drew', 'hold': 'held', 'keep': 'kept', 'hear': 'heard', 'understand': 'understood', 'forget': 'forgot'}
def past(v):
    if v in IRR: return IRR[v]
    if v in ('stop', 'plan', 'shop', 'drop', 'hug', 'jog', 'chat', 'travel'): return v + v[-1] + 'ed'
    if v.endswith('e'): return v + 'd'
    if v.endswith('y') and v[-2] not in 'aeiou': return v[:-1] + 'ied'
    return v + 'ed'
def past_yanlis(v):
    p = past(v); yan = {v + 'ed', v + 'd', v, v + 's', v + 'ing', p + 'ed'}
    if v.endswith('y'): yan |= {v + 'ed'}
    yan.discard(p)
    return sorted(yan)

def bs(C, havuz, ad, acik=None):
    """Boşluk doldurma: C = [(cümle, doğru[, açıklama])]; şıklar havuzdan. Her cümle dosyada bir kez."""
    def f(R):
        i = R.randrange(len(C)); c, d = C[i][0], C[i][1]
        if (ad, i) in KUL: raise Atla
        KUL.add((ad, i))
        a = C[i][2] if len(C[i]) > 2 else (acik(d) if callable(acik) else acik) or f"Doğru cevap: {d}."
        bas = d[:1].isupper() and c.startswith("___")
        uy = lambda x: (x[:1].upper() + x[1:]) if bas else (x[:1].lower() + x[1:] if x[:1].isupper() and x.split(" ")[0] not in ("I", "Hiking") else x)
        alt = []
        for x in havuz:
            y = uy(x) if x != "Hiking" or bas else "hiking"
            if y.lower() != d.lower() and y not in alt: alt.append(y)
        return q(c, d, sec(R, d, alt), a)
    f.__name__ = ad
    return f
