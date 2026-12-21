"""MEB resmî kitapçıklarından (PDF) cevap anahtarını okuyup data/cikmis.json üretir.
Soru metinleri kopyalanmaz: uygulama kitapçığı MEB'in kendi adresinden açar,
öğrenci optik formda işaretler, burada çıkarılan anahtarla puanlanır.
Kullanım: python3 tools/cikmis_anahtar.py <pdf klasörü>"""
import json, re, subprocess, sys, os

D = sys.argv[1]
OD = 'https://odsgm.meb.gov.tr'
CDN = 'https://cdn.eba.gov.tr/yardimcikaynaklar'
IOK = ['tr', 'mat', 'fen', 'sos']
SOZ = ['tr', 'ink', 'din', 'ing']
SAY = ['mat', 'fen']
# dosya, sınav, yıl, sınıf, oturum, resmî pdf adresi, duyuru sayfası, süre (dk)
K = []
def iok(dosya, yil, g, url, sayfa, sure):
    K.append(dict(dosya=dosya, sinav='iokbs', yil=yil, sinif=g, oturum='tek', url=url, sayfa=sayfa, sure=sure, dersler=IOK))
P18 = f'{OD}/www/x/icerik/319'
for g, f in [('5', '05142454_5_SINIF_A'), ('6', '06150023_6_SINIF_A'), ('7', '05142454_7_SINIF_A'), ('8', '05142454_8_SINIF_A_')]:
    iok(f'319_{f}.pdf', 2018, g, f'{OD}/meb_iys_dosyalar/2018_06/{f}.pdf', P18, 120)
for g, f in [('5', '10205923_5_SINIF_A'), ('6', '10205924_6_SINIF_A'), ('7', '10205924_7_SINIF_A'), ('8', '11145528_8_SINIF_A')]:
    iok(f'466_{f}.pdf', 2019, g, f'{OD}/meb_iys_dosyalar/2019_06/{f}.pdf', f'{OD}/www/x/icerik/466/tr', 120)
for g, f in [('5', '05173504_5_SINIF_A'), ('6', '05173504_6_SINIF_A'), ('7', '05173504_7_SINIF_A'), ('8', '05173504_8_SINIF_VE_HAZIRLIK_SINIFI_A')]:
    iok(f'832_{f}.pdf', 2022, g, f'{OD}/meb_iys_dosyalar/2022_09/{f}.pdf', f'{OD}/www/x/icerik/832/tr', 120)
for g, f in [('5', '04171811_5_SINIF_YOKBS'), ('6', '04171811_6_SINIF_YOKBS'), ('7', '04171811_7_SINIF_YOKBS'), ('8', '04171811_8_SINIF_VE_HAZIRLIK_SINIFI_YOKBS')]:
    iok(f'1004_{f}.pdf', 2023, g, f'{OD}/meb_iys_dosyalar/2023_09/{f}.pdf', f'{OD}/www/x/icerik/1004/tr', 120)
for g, f in [('5', '22174119_5_sinif_a_24'), ('6', '22174119_6_sinif_a_24'), ('7', '22174119_7_sinif_a_24'), ('8', '22174119_8_sinif_ve_hazirlik_sinifi_a_24')]:
    iok(f'1211_{f}.pdf', 2024, g, f'{OD}/meb_iys_dosyalar/2024_04/{f}.pdf', f'{OD}/www/x/icerik/1211/tr', 100)
for g, f in [('5', '28174038_5_sinif_a_25'), ('6', '28174050_6_sinif_a_25'), ('7', '28174101_7_sinif_a_25'), ('8', '28174111_8_sinif_ve_hazirlik_sinifi_a_25')]:
    iok(f'x_{f}.pdf', 2025, g, f'{OD}/meb_iys_dosyalar/2025_04/{f}.pdf', f'{OD}/www/x/icerik/1432/tr', 100)
for g in '5678':
    iok(f'x_{g}_sinifA_26.pdf', 2026, g, f'{CDN}/2026/04/bursluluk/{g}_sinifA_26.pdf', f'{OD}/www/x/icerik/1615/tr', 100)
def lgs(dosya, yil, ot, url, sayfa):
    K.append(dict(dosya=dosya, sinav='lgs', yil=yil, sinif='8', oturum=ot, url=url, sayfa=sayfa,
                  sure=75 if ot == 'sozel' else 80, dersler=SOZ if ot == 'sozel' else SAY))
MB = 'https://www.meb.gov.tr'
lgs('y_02125953_2019_SOZEL_BOLUM.pdf', 2019, 'sozel', f'{MB}/meb_iys_dosyalar/2019_06/02125953_2019_SOZEL_BOLUM.pdf', f'{MB}/x/haber/18777/tr')
lgs('y_02130019_2019_SAYISAL_BOLUM.pdf', 2019, 'sayisal', f'{MB}/meb_iys_dosyalar/2019_06/02130019_2019_SAYISAL_BOLUM.pdf', f'{MB}/x/haber/18777/tr')
lgs('y_21195531_2020_sozel_bolum_a.pdf', 2020, 'sozel', f'{MB}/meb_iys_dosyalar/2020_06/21195531_2020_sozel_bolum_a.pdf', f'{MB}/x/duyuru/21169/tr')
lgs('y_21195513_2020_sayisal_bolum_a.pdf', 2020, 'sayisal', f'{MB}/meb_iys_dosyalar/2020_06/21195513_2020_sayisal_bolum_a.pdf', f'{MB}/x/duyuru/21169/tr')
lgs('y_2021_SOZEL_BOLUM_A_.pdf', 2021, 'sozel', 'https://cdn.eba.gov.tr/icerik/lgs/2021_SOZEL_BOLUM_A_.pdf', f'{MB}/x/haber/23363/tr')
lgs('y_2021_SAYISAL_BOLUM_A_.pdf', 2021, 'sayisal', 'https://cdn.eba.gov.tr/icerik/lgs/2021_SAYISAL_BOLUM_A_.pdf', f'{MB}/x/haber/23363/tr')
for g in '78':
    K.append(dict(dosya=f'y_sbs2011_{g}a.pdf', sinav='sbs', yil=2011, sinif=g, oturum='tek', sure=120,
                  url=f'{MB}/duyurular/duyurular2011/EGITEK/SBS2011/sbs2011_{g}a.pdf', sayfa=f'{MB}/duyurular/duyurular2011/EGITEK/SBS2011/sbs2011_{g}a.pdf',
                  dersler=['tr', 'mat', 'fen', 'sos', 'ing']))
lgs('z_2023_sozel.pdf', 2023, 'sozel', f'{CDN}/2023/06/2023_sozel.pdf', f'{OD}/www/x/icerik/983/tr')
lgs('z_2023_sayisal.pdf', 2023, 'sayisal', f'{CDN}/2023/06/2023_sayisal.pdf', f'{OD}/www/x/icerik/983/tr')
lgs('822_2022_sozel_bolum_a_kitapcigi_ve_cevap_anahtari.pdf', 2022, 'sozel', 'https://cdn.eba.gov.tr/icerik/lgs/2022_sozel_bolum_a_kitapcigi_ve_cevap_anahtari.pdf', f'{OD}/www/x/icerik/822/tr')
lgs('822_2022_sayisal_bolum_a_kitapcigi_ve_cevap_anahtari.pdf', 2022, 'sayisal', 'https://cdn.eba.gov.tr/icerik/lgs/2022_sayisal_bolum_a_kitapcigi_ve_cevap_anahtari.pdf', f'{OD}/www/x/icerik/822/tr')
lgs('1245_2024sozel.pdf', 2024, 'sozel', f'{CDN}/2024/06/lgs/2024sozel.pdf', 'https://www.meb.gov.tr/x/haber/33944/tr')
lgs('1245_2024sayisal.pdf', 2024, 'sayisal', f'{CDN}/2024/06/lgs/2024sayisal.pdf', 'https://www.meb.gov.tr/x/haber/33944/tr')
lgs('x_2025sozel.pdf', 2025, 'sozel', f'{CDN}/2025/06/lgs/2025sozel.pdf', 'https://www.meb.gov.tr/x/haber/37522/tr')
lgs('x_2025sayisal.pdf', 2025, 'sayisal', f'{CDN}/2025/06/lgss/2025sayisal.pdf', 'https://www.meb.gov.tr/x/haber/37522/tr')
lgs('x_a_2026_sozel.pdf', 2026, 'sozel', f'{CDN}/2026/06/trlgs/a_2026_sozel.pdf', 'https://www.meb.gov.tr/x/haber/41055/tr')
lgs('x_a_2026_sayisal.pdf', 2026, 'sayisal', f'{CDN}/2026/06/trlgs/a_2026_sayisal.pdf', 'https://www.meb.gov.tr/x/haber/41055/tr')

def text(f):
    return subprocess.run(['pdftotext', '-layout', os.path.join(D, f), '-'], capture_output=True, text=True).stdout

def kapak(t):
    """Kapaktaki ders başına soru sayıları (sırasıyla)."""
    bas = t.split('\f')[0]
    return [int(x) for x in re.findall(r'^\s*(?:TÜRKÇE|MATEMATİK|FEN BİLİMLERİ|SOSYAL BİL\w+|DİN KÜLTÜRÜ VE AHLAK BİLGİSİ|YABANCI DİL \(İNGİLİZCE\))\s+(\d{2})\b', bas, re.M)]

def anahtar(t, n):
    i = t.rfind('CEVAP ANAHTARI')
    cols = [[] for _ in range(n)]
    for line in t[i:].splitlines():
        for no, h in re.findall(r'(\d{1,2})\.\s+([A-E])\b', line):
            no = int(no)
            for c in cols:
                if len(c) == no - 1:
                    c.append(h); break
    return [''.join(c) for c in cols]

out, hata = [], []
for k in K:
    t = text(k['dosya'])
    keys = anahtar(t, len(k['dersler']))
    kp = kapak(t)
    sayi = [len(x) for x in keys]
    # LGS sözel kapağında İnkılap satırı iki satıra bölündüğü için okunamayabilir: 20/10/10/10 beklenir
    bek = {'sozel': [20, 10, 10, 10], 'sayisal': [20, 20]}.get(k['oturum'])
    if bek is None and k['sinav'] == 'sbs':
        top = int(re.search(r'Soru Sayısı:\s*(\d+)', t).group(1))
        bek = sayi if sum(sayi) == top and len(set(sayi[1:4])) == 1 else []
    if bek is None:
        bek = kp
    if sayi != bek or any(len(set(x)) < 3 for x in keys):
        hata.append((k['dosya'], sayi, kp)); continue
    out.append(dict(id=f"{k['sinav']}-{k['yil']}-{k['sinif']}-{k['oturum']}", sinav=k['sinav'], yil=k['yil'], sinif=k['sinif'],
                    oturum=k['oturum'], sure=k['sure'], url=k['url'], sayfa=k['sayfa'], kitapcik='A',
                    testler=[dict(ders=d, anahtar=a) for d, a in zip(k['dersler'], keys)]))
for h in hata: print('HATA', h)
out.sort(key=lambda x: (x['sinav'], -x['yil'], x['sinif'], x['oturum'] != 'sozel'))
json.dump({'kaynak': 'MEB Ölçme, Değerlendirme ve Sınav Hizmetleri Genel Müdürlüğü', 'kitapciklar': out},
          open('data/cikmis.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'kitapçık;', sum(len(t['anahtar']) for o in out for t in o['testler']), 'soru anahtarı')
