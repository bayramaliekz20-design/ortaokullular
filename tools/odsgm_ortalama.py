"""LGS Türkiye ortalamaları: Lemma Akademi, 'LGS ODSGM raporları dağılımlar' veri seti (CC BY 4.0,
doi:10.5281/zenodo.24841657), kaynağı MEB ODSGM merkezî sınav raporları.
Sınava girenlerin test başına doğru cevap ortalaması; yalnızca güçlük (p) verilen yıllarda p × soru sayısı.
Kullanım: python3 -I tools/odsgm_ortalama.py <odsgm-tablolar.csv>"""
import csv, json, os, sys
AD = {'turkce': ('tr', 20), 'inkilap_tarihi': ('ink', 10), 'din_kulturu': ('din', 10), 'yabanci_dil': ('ing', 10), 'matematik': ('mat', 20), 'fen_bilimleri': ('fen', 20)}
dog, guc = {}, {}
for r in csv.DictReader(open(sys.argv[1], encoding='utf-8-sig')):
    if r['populasyon'] != 'sinava_giren' or r['alt_kirilim'] not in AD: continue
    d, n = AD[r['alt_kirilim']]
    if r['olcut'] == 'dogru_cevap_ortalamasi': dog.setdefault(r['yil'], {})[d] = float(r['deger'])
    if r['olcut'] == 'gucluk': guc.setdefault(r['yil'], {})[d] = round(float(r['deger']) * n, 2)
out = {'kaynak': 'Lemma Akademi, LGS ODSGM raporları veri seti (CC BY 4.0), MEB ODSGM raporlarından', 'url': 'https://huggingface.co/datasets/lemmaakademi/lgs-odsgm-raporlar-dagilimlar',
       'lgs': {y: {'yaklasik': y not in dog, 'dogru': dog.get(y) or guc[y]} for y in sorted(set(dog) | set(guc))}}
kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json.dump(out, open(f'{kok}/data/ortalama.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out['lgs'], ensure_ascii=False))
