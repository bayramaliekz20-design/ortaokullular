# 5. sınıf İngilizce denemeleri için ortak yardımcılar (her ünite dosyasından önce çalışır)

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
