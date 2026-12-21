"""Açık lisanslı ek soru havuzu: Matematik.ai (ZONTROY YAZILIM A.Ş.) Hugging Face veri setleri, CC BY 4.0.
  https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-meb-maarif
  https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-lgs
Yapılan değişiklikler (CC BY 4.0 gereği belirtilir): yalnızca 5-8. sınıf, çoktan seçmeli, görselsiz,
çözümlü, tek doğru cevaplı sorular alındı; LaTeX ve metin tabloları HTML'ye çevrildi; seçenek harfleri
ayrıştırıldı. Soru, seçenek ve çözüm metinleri değiştirilmedi; seçenek sırası korunur.
Kullanım: python3 tools/acik_havuz.py <parquet klasörü>"""
import glob, html, json, os, re, sys, collections
import pandas as pd

D = sys.argv[1]
kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{kok}/data/acik'
DERS = {'Matematik': 'mat', 'Fen Bilimleri': 'fen', 'Türkçe': 'tr', 'Sosyal Bilgiler': 'sos', 'İngilizce': 'ing',
        'Din Kültürü ve Ahlak Bilgisi': 'din', 'İnkılap Tarihi': 'ink', 'T.C. İnkılap Tarihi ve Atatürkçülük': 'ink'}
SEMBOL = {r'\times': '×', r'\cdot': '·', r'\div': '÷', r'\circ': '°', r'\pi': 'π', r'\Omega': 'Ω', r'\le': '≤', r'\ge': '≥',
          r'\Delta': 'Δ', r'\triangle': '△', r'\neq': '≠', r'\Rightarrow': '⇒', r'\cong': '≅', r'\square': '□', r'\bigcirc': '◯',
          r'\left': '', r'\right': '', r'\,': ' ', r'\;': ' ', r'\%': '%'}

def latex(m):
    t = m.group(1)
    for _ in range(3):
        t = re.sub(r'\\text\{([^{}]*)\}', r'\1', t)
        t = re.sub(r'\\(?:overline|widehat)\{([^{}]*)\}', r"<span class='ovl'>\1</span>", t)
        t = re.sub(r'\\sqrt\{([^{}]*)\}', lambda x: '√' + (x.group(1) if len(x.group(1)) <= 2 else f'({x.group(1)})'), t)
        t = re.sub(r'\\frac\{([^{}/]*)\}\{([^{}/]*)\}', r'{{\1/\2}}', t)
        t = re.sub(r'\^\{([^{}]*)\}', r'<sup>\1</sup>', t)
        t = re.sub(r'_\{([^{}]*)\}', r'<sub>\1</sub>', t)
    t = re.sub(r'\^(\w)', r'<sup>\1</sup>', t)
    t = re.sub(r'_(\w)', r'<sub>\1</sub>', t)
    for k, v in sorted(SEMBOL.items(), key=lambda x: -len(x[0])):
        t = t.replace(k, v)
    return t

def tablolar(satirlar):
    out, blok = [], []
    def bitir():
        if not blok: return
        if len(blok) >= 2:
            hucre = [[h.strip() for h in s.strip().strip('|').split('|')] for s in blok]
            h = "<table class='t'><tr>" + ''.join(f'<th>{x}</th>' for x in hucre[0]) + '</tr>'
            h += ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in hucre[1:] if not set(''.join(r)) <= set('-: '))
            out.append(h + '</table>')
        else: out.extend(blok)
        blok.clear()
    for s in satirlar:
        if s.count('|') >= 2: blok.append(s)
        else: bitir(); out.append(s)
    bitir()
    return out

def cevir(t):
    t = html.escape(str(t), quote=False)
    t = re.sub(r'\\\((.*?)\\\)', latex, t, flags=re.S)
    t = re.sub(r'\\\[(.*?)\\\]', latex, t, flags=re.S)
    if '\\' in t or '$' in t: return None
    sat = [s for s in t.split('\n')]
    sat = tablolar(sat)
    t = '<br>'.join(s for s in sat if s.strip() != '' or True)
    t = re.sub(r'(<br>\s*){2,}', '<br>', t).strip()
    t = re.sub(r'^(<br>)+|(<br>)+$', '', t)
    return t

fr = []
for f in glob.glob(f'{D}/*.parquet'):
    df = pd.read_parquet(f)
    df['g'] = 8 if os.path.basename(f).startswith('lgs') else df.grade
    fr.append(df)
df = pd.concat(fr)
say = collections.Counter()
havuz = collections.defaultdict(lambda: collections.defaultdict(list))
gor = set()
for r in df.itertuples():
    say['toplam'] += 1
    if not (5 <= int(r.g) <= 8) or r.format != 'multichoice' or r.subject not in DERS: continue
    say['5-8 çoktan seçmeli'] += 1
    if 'media_dependency' in list(r.checks) or len(r.choices) != 4 or len(r.correct_indices) != 1 or len(str(r.solution)) < 40:
        say['eleme: görsel/seçenek/çözüm'] += 1; continue
    if r.content_group in gor: say['eleme: tekrar'] += 1; continue
    d = int(r.correct_indices[0])
    m = re.search(r'[Dd]oğru (?:cevap|yanıt)[^A-E]{0,25}\b([A-E])\b', str(r.solution))
    if m and 'ABCD'.index(m.group(1)) != d if m and m.group(1) in 'ABCD' else False:
        say['eleme: çözüm-anahtar çelişkisi'] += 1; continue
    o = [re.sub(r'^\s*[A-D]\)\s*', '', str(x)) for x in r.choices]
    s, c, o = cevir(r.question), cevir(r.solution), [cevir(x) for x in o]
    if s is None or c is None or None in o or len(set(o)) != 4 or not all(o):
        say['eleme: biçim'] += 1; continue
    gor.add(r.content_group)
    konu = r.topic if isinstance(r.topic, str) and r.topic.strip() else 'Karışık'
    konu = re.split(r'[:.]', konu.strip())[0].strip()[:70] or 'Karışık'
    havuz[(int(r.g), DERS[r.subject])][konu].append({'s': s, 'o': o, 'd': d, 'c': c, 'u': r.source_url})
    say['alındı'] += 1

os.makedirs(OUT, exist_ok=True)
for f in glob.glob(f'{OUT}/*.json'): os.remove(f)
idx = []
for (g, d), konular in sorted(havuz.items()):
    # az sorulu konuları "Karışık" altında topla
    birles = collections.defaultdict(list)
    for k, qs in konular.items(): birles[k if len(qs) >= 5 else 'Karışık'].extend(qs)
    kl = sorted(birles.items(), key=lambda x: (x[0] == 'Karışık', -len(x[1])))
    json.dump({'konular': [{'ad': k, 'qs': qs} for k, qs in kl]}, open(f'{OUT}/g{g}-{d}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    idx.append({'sinif': str(g), 'ders': d, 'soru': sum(len(q) for _, q in kl), 'konular': [[k, len(q)] for k, q in kl]})
json.dump({'kaynak': 'Matematik.ai (ZONTROY YAZILIM A.Ş.)', 'lisans': 'CC BY 4.0', 'tarih': '2026-12-18',
           'veri': ['https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-meb-maarif', 'https://huggingface.co/datasets/zontroy/matematik-ai-qa-tr-lgs'],
           'dersler': idx}, open(f'{OUT}/index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(dict(say))
for x in idx: print(x['sinif'], x['ders'], x['soru'], len(x['konular']), 'konu')
