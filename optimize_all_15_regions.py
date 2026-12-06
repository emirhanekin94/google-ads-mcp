import os
import re

BASE = r'C:\Users\emirh\Desktop\iş\kuzeymarmara-cekici\bolgeler'

CONFIGS = {
    'cayirova-oto-cekici.html': {
        'title': 'Çayırova Oto Çekici 7/24 | Çayırova Yol Yardım &amp; En Yakın Çekici - 0536 769 43 24',
        'desc': "Çayırova çekici, Çayırova oto çekici, Çayırova yol yardım ve Akse Mahallesi çekici hattı. TOSB, Şekerpınar ve E-5'te 10 dk acil oto kurtarıcı: 0536 769 43 24.",
        'h1_line1': 'Çayırova Oto Çekici &amp; 7/24',
        'h1_span1': 'Çayırova Yol Yardım',
        'h1_span2': 'En Yakın Çekici',
        'hero_p': 'Çayırova çekici, Çayırova oto kurtarma ve Çayırova oto kurtarıcı filomuzla Akse Mahallesi çekici, TOSB, Şekerpınar ve E-5 hattında 7/24 acil çekici &amp; en yakın oto çekici hizmeti. 10 dakikada adrese varış.',
        'h2': '🚗 Çayırova Oto Çekici, Çayırova Yol Yardım &amp; Acil Çekici Hatları',
        'callout_h4': '💡 Çayırova Çekici Numarası &amp; 7/24 Çayırova Oto Kurtarıcı Hattı',
        'callout_prefix': '7/24 Çayırova çekici numarası <strong>0536 769 43 24</strong> ile Çayırova acil çekici, Akse Mahallesi çekici ve Çayırova yol yardım ekibimize tek tıkla ulaşabilirsiniz. '
    },
    'darica-oto-cekici.html': {
        'title': 'Darıca Oto Çekici 7/24 | Darıca Yol Yardım &amp; Bayramoğlu Çekici - 0536 769 43 24',
        'desc': "Darıca çekici, Darıca oto çekici, Darıca yol yardım ve Bayramoğlu çekici hattı. Sahil, İstasyon ve Nenehatun'da 10 dk acil oto kurtarıcı: 0536 769 43 24.",
        'h1_line1': 'Darıca Oto Çekici &amp; 7/24',
        'h1_span1': 'Darıca Yol Yardım',
        'h1_span2': 'Bayramoğlu Çekici',
        'hero_p': 'Darıca çekici, Darıca oto kurtarma ve Darıca oto kurtarıcı filomuzla Bayramoğlu çekici, Darıca Sahil, İstasyon ve Nenehatun noktalarında 7/24 acil çekici &amp; en yakın çekici hizmeti. 10 dakikada yanınızdayız.',
        'h2': '🚗 Darıca Oto Çekici, Bayramoğlu Çekici &amp; Darıca Yol Yardım',
        'callout_h4': '💡 Darıca Çekici Numarası &amp; 7/24 Darıca Oto Kurtarıcı Hattı',
        'callout_prefix': '7/24 Darıca çekici numarası <strong>0536 769 43 24</strong> üzerinden Darıca acil çekici, Bayramoğlu çekici ve en yakın oto çekici ekibimize anında ulaşabilirsiniz. '
    },
    'dilovasi-oto-cekici.html': {
        'title': 'Dilovası Oto Çekici 7/24 | Dilovası Yol Yardım &amp; Osmangazi Çekici - 0536 769 43 24',
        'desc': "Dilovası çekici, Dilovası oto çekici, Dilovası viyadük çekici, Mermerciler çekici ve Osmangazi Köprüsü çekici hattı. 7/24 acil oto kurtarma: 0536 769 43 24.",
        'h1_line1': 'Dilovası Oto Çekici &amp; 7/24',
        'h1_span1': 'Dilovası Yol Yardım',
        'h1_span2': 'Osmangazi Köprüsü Çekici',
        'hero_p': 'Dilovası çekici, Dilovası oto kurtarma ve Dilovası oto kurtarıcı filomuzla Dilovası viyadük çekici, Mermerciler çekici ve Osmangazi Köprüsü çekici hattında 7/24 acil çekici &amp; en yakın çekici hizmeti.',
        'h2': '🚗 Dilovası Oto Çekici, Viyadük &amp; Osmangazi Köprüsü Çekici',
        'callout_h4': '💡 Dilovası Çekici Numarası &amp; 7/24 Dilovası Yol Yardım Hattı',
        'callout_prefix': '7/24 Dilovası çekici numarası <strong>0536 769 43 24</strong> ile Dilovası viyadük çekici, Mermerciler çekici ve Osmangazi Köprüsü çekici ekiplerimize anında ulaşabilirsiniz. '
    },
    'gebze-oto-cekici.html': {
        'title': 'Gebze Oto Çekici 7/24 | Gebze Yol Yardım &amp; En Yakın Çekici - 0536 769 43 24',
        'desc': "Gebze çekici, Gebze oto çekici, Gebze yol yardım ve Gebze OSB çekici hattı. Gebze oto kurtarma ve 7/24 acil Gebze oto kurtarıcı: 0536 769 43 24.",
        'h1_line1': 'Gebze Oto Çekici &amp; 7/24',
        'h1_span1': 'Gebze Yol Yardım',
        'h1_span2': 'En Yakın Çekici',
        'hero_p': 'Gebze çekici, Gebze oto kurtarma ve Gebze oto kurtarıcı filomuzla Gebze OSB çekici, E-5, TEM ve KMO gişelerinde 7/24 Gebze acil çekici &amp; en yakın oto çekici hizmeti. 10-15 dakikada konumunuzda.',
        'h2': '🚗 Gebze Oto Çekici, Gebze OSB Çekici &amp; Gebze Yol Yardım',
        'callout_h4': '💡 Gebze Çekici Numarası &amp; 7/24 Gebze Oto Kurtarıcı Hattı',
        'callout_prefix': '7/24 Gebze çekici numarası <strong>0536 769 43 24</strong> üzerinden Gebze acil çekici, Gebze OSB çekici ve Gebze yol yardım ekibimize tek tıkla ulaşabilirsiniz. '
    },
    'kartal-oto-cekici.html': {
        'title': 'Kartal Oto Çekici 7/24 | Kartal Yol Yardım &amp; En Yakın Çekici - 0536 769 43 24',
        'desc': "Kartal çekici, Kartal oto çekici, Kartal yol yardım, Yakacık çekici ve Soğanlık çekici hattı. Samandıra KMO ve E-5'te 10 dk acil oto kurtarıcı: 0536 769 43 24.",
        'h1_line1': 'Kartal Oto Çekici &amp; 7/24',
        'h1_span1': 'Kartal Yol Yardım',
        'h1_span2': 'En Yakın Çekici',
        'hero_p': 'Kartal çekici, Kartal oto kurtarma ve Kartal oto kurtarıcı filomuzla Yakacık çekici, Soğanlık çekici, Samandıra KMO çekici ve E-5 hattında 7/24 Kartal acil çekici &amp; en yakın oto çekici hizmeti.',
        'h2': '🚗 Kartal Oto Çekici, Yakacık &amp; Soğanlık Çekici Hatları',
        'callout_h4': '💡 Kartal Çekici Numarası &amp; 7/24 Kartal Oto Kurtarıcı Hattı',
        'callout_prefix': '7/24 Kartal çekici numarası <strong>0536 769 43 24</strong> ile Kartal acil çekici, Yakacık çekici, Soğanlık çekici ve Samandıra KMO çekici ekibimize anında ulaşabilirsiniz. '
    },
    'korfez-hereke-oto-cekici.html': {
        'title': 'Körfez &amp; Hereke Oto Çekici 7/24 | Hereke Tüneli &amp; KMO Çekici - 0536 769 43 24',
        'desc': "Körfez çekici, Hereke çekici, Hereke oto çekici, Hereke Tüneli çekici ve KMO Körfez çekici hattı. 7/24 Körfez oto kurtarma &amp; yol yardım: 0536 769 43 24.",
        'h1_line1': 'Körfez &amp; Hereke Oto Çekici &amp; 7/24',
        'h1_span1': 'Hereke Tüneli Çekici',
        'h1_span2': 'KMO Körfez Çekici',
        'hero_p': 'Körfez çekici, Hereke çekici, Körfez oto kurtarma ve Hereke oto çekici filomuzla Hereke Tüneli çekici ve KMO Körfez çekici hattında 7/24 acil yol yardım &amp; en yakın çekici hizmeti.',
        'h2': '🚗 Körfez Çekici, Hereke Oto Çekici &amp; KMO Tünel Hattı',
        'callout_h4': '💡 Körfez &amp; Hereke Çekici Numarası — 7/24 Oto Kurtarıcı Hattı',
        'callout_prefix': '7/24 Körfez &amp; Hereke çekici numarası <strong>0536 769 43 24</strong> ile Hereke Tüneli çekici, KMO Körfez çekici ve Körfez oto kurtarma ekibimize anında ulaşabilirsiniz. '
    },
    'kurnakoy-mecidiye-oto-cekici.html': {
        'title': 'Kurnaköy &amp; Mecidiye Oto Çekici 7/24 | KMO Gişeler Çekici - 0536 769 43 24',
        'desc': "Kurnaköy çekici, Kurnaköy gişeler çekici, Mecidiye çekici ve KMO Mecidiye dinlenme tesisi çekici hattı. 7/24 Kurnaköy oto kurtarma: 0536 769 43 24.",
        'h1_line1': 'Kurnaköy &amp; Mecidiye Oto Çekici &amp; 7/24',
        'h1_span1': 'Kurnaköy Gişeler Çekici',
        'h1_span2': 'KMO Oto Kurtarma',
        'hero_p': 'Kurnaköy çekici, Mecidiye çekici ve Kurnaköy oto kurtarma filomuzla Kurnaköy gişeler çekici ve KMO Mecidiye dinlenme tesisi çekici noktalarında 7/24 acil yol yardım &amp; en yakın çekici hizmeti.',
        'h2': '🚗 Kurnaköy Çekici, Mecidiye Çekici &amp; KMO Gişeler Hattı',
        'callout_h4': '💡 Kurnaköy &amp; Mecidiye Çekici Numarası — 7/24 KMO Kurtarıcı',
        'callout_prefix': '7/24 Kurnaköy çekici numarası <strong>0536 769 43 24</strong> üzerinden Kurnaköy gişeler çekici, Mecidiye çekici ve KMO Mecidiye dinlenme tesisi çekici ekibimize tek tıkla ulaşabilirsiniz. '
    },
    'maltepe-oto-cekici.html': {
        'title': 'Maltepe Oto Çekici 7/24 | Maltepe Yol Yardım &amp; En Yakın Çekici - 0536 769 43 24',
        'desc': "Maltepe çekici, Maltepe oto çekici, Başıbüyük çekici, Küçükyalı çekici ve Zümrütevler çekici hattı. 7/24 Maltepe oto kurtarma &amp; yol yardım: 0536 769 43 24.",
        'h1_line1': 'Maltepe Oto Çekici &amp; 7/24',
        'h1_span1': 'Maltepe Yol Yardım',
        'h1_span2': 'En Yakın Çekici',
        'hero_p': 'Maltepe çekici, Maltepe oto kurtarma ve Maltepe oto kurtarıcı filomuzla Başıbüyük çekici, Küçükyalı çekici, Zümrütevler çekici ve E-5 hattında 7/24 acil çekici &amp; en yakın oto çekici hizmeti.',
        'h2': '🚗 Maltepe Oto Çekici, Başıbüyük &amp; Küçükyalı Çekici Hatları',
        'callout_h4': '💡 Maltepe Çekici Numarası &amp; 7/24 Maltepe Oto Kurtarıcı Hattı',
        'callout_prefix': '7/24 Maltepe çekici numarası <strong>0536 769 43 24</strong> ile Maltepe yol yardım, Başıbüyük çekici, Küçükyalı çekici ve Zümrütevler çekici ekibimize anında ulaşabilirsiniz. '
    },
    'omerli-resadiye-oto-cekici.html': {
        'title': 'Ömerli &amp; Reşadiye Oto Çekici 7/24 | KMO &amp; Şile Yolu Çekici - 0536 769 43 24',
        'desc': "Ömerli çekici, Reşadiye çekici, Reşadiye gişeler çekici, KMO Reşadiye çekici ve Şile Yolu çekici hattı. 7/24 Ömerli oto kurtarma: 0536 769 43 24.",
        'h1_line1': 'Ömerli &amp; Reşadiye Oto Çekici &amp; 7/24',
        'h1_span1': 'KMO Reşadiye Çekici',
        'h1_span2': 'Şile Yolu Çekici',
        'hero_p': 'Ömerli çekici, Reşadiye çekici ve Ömerli oto kurtarma filomuzla Reşadiye gişeler çekici, KMO Reşadiye çekici ve Şile Yolu çekici hattında 7/24 acil yol yardım &amp; en yakın çekici hizmeti.',
        'h2': '🚗 Ömerli Çekici, Reşadiye Gişeler &amp; Şile Yolu Çekici',
        'callout_h4': '💡 Ömerli &amp; Reşadiye Çekici Numarası — 7/24 KMO Kurtarıcı',
        'callout_prefix': '7/24 Ömerli çekici numarası <strong>0536 769 43 24</strong> üzerinden Reşadiye çekici, Reşadiye gişeler çekici, KMO Reşadiye çekici ve Şile Yolu çekici ekibimize anında ulaşabilirsiniz. '
    },
    'sabiha-gokcen-oto-cekici.html': {
        'title': 'Sabiha Gökçen Oto Çekici 7/24 | Sabiha Gökçen Yol Yardım &amp; Çekici - 0536 769 43 24',
        'desc': "Sabiha Gökçen çekici, Sabiha Gökçen oto çekici, Sabiha Gökçen yol yardım ve Sabiha Gökçen otopark çekici hattı. Havalimanı çekici Kurtköy: 0536 769 43 24.",
        'h1_line1': 'Sabiha Gökçen Oto Çekici &amp; 7/24',
        'h1_span1': 'Sabiha Gökçen Yol Yardım',
        'h1_span2': 'Havalimanı Çekici',
        'hero_p': 'Sabiha Gökçen çekici, Sabiha Gökçen oto kurtarma ve Sabiha Gökçen otopark çekici filomuzla havalimanı çekici Kurtköy ve terminal yollarında 7/24 acil oto kurtarıcı &amp; en yakın çekici hizmeti.',
        'h2': '🚗 Sabiha Gökçen Oto Çekici, Otopark Çekici &amp; Yol Yardım',
        'callout_h4': '💡 Sabiha Gökçen Çekici Numarası &amp; 7/24 Havalimanı Yol Yardım',
        'callout_prefix': '7/24 Sabiha Gökçen çekici numarası <strong>0536 769 43 24</strong> ile Sabiha Gökçen oto çekici, Sabiha Gökçen otopark çekici, havalimanı çekici Kurtköy ve Sabiha Gökçen yol yardım ekibimize anında ulaşabilirsiniz. '
    },
    'sancaktepe-oto-cekici.html': {
        'title': 'Sancaktepe Oto Çekici 7/24 | Sancaktepe Yol Yardım &amp; Samandıra Çekici - 0536 769 43 24',
        'desc': "Sancaktepe çekici, Sancaktepe oto çekici, Sancaktepe yol yardım, Samandıra çekici, Paşaköy çekici ve Sarıgazi çekici hattı. 7/24 oto kurtarma: 0536 769 43 24.",
        'h1_line1': 'Sancaktepe Oto Çekici &amp; 7/24',
        'h1_span1': 'Sancaktepe Yol Yardım',
        'h1_span2': 'Samandıra &amp; Paşaköy Çekici',
        'hero_p': 'Sancaktepe çekici, Sancaktepe oto kurtarma ve Sancaktepe oto kurtarıcı filomuzla Samandıra çekici, Paşaköy çekici ve Sarıgazi çekici noktalarında 7/24 acil çekici &amp; en yakın oto çekici hizmeti.',
        'h2': '🚗 Sancaktepe Oto Çekici, Samandıra &amp; Paşaköy Çekici Hatları',
        'callout_h4': '💡 Sancaktepe Çekici Numarası &amp; 7/24 Sancaktepe Oto Kurtarıcı',
        'callout_prefix': '7/24 Sancaktepe çekici numarası <strong>0536 769 43 24</strong> ile Sancaktepe yol yardım, Samandıra çekici, Paşaköy çekici ve Sarıgazi çekici ekibimize tek tıkla ulaşabilirsiniz. '
    },
    'sekerpinar-oto-cekici.html': {
        'title': 'Şekerpınar Oto Çekici 7/24 | Şekerpınar Yol Yardım &amp; Gişeler Çekici - 0536 769 43 24',
        'desc': "Şekerpınar çekici, Şekerpınar oto çekici, Şekerpınar gişeler çekici, Şekerpınar otoban çekici ve Şekerpınar yol yardım hattı. 7/24 oto kurtarma: 0536 769 43 24.",
        'h1_line1': 'Şekerpınar Oto Çekici &amp; 7/24',
        'h1_span1': 'Şekerpınar Yol Yardım',
        'h1_span2': 'Şekerpınar Gişeler Çekici',
        'hero_p': 'Şekerpınar çekici, Şekerpınar oto kurtarma ve Şekerpınar otoban çekici filomuzla Şekerpınar gişeler çekici, TOSB ve TEM/KMO kavşağında 7/24 acil oto kurtarıcı &amp; en yakın çekici hizmeti.',
        'h2': '🚗 Şekerpınar Oto Çekici, Gişeler &amp; Şekerpınar Otoban Çekici',
        'callout_h4': '💡 Şekerpınar Çekici Numarası &amp; 7/24 Şekerpınar Yol Yardım',
        'callout_prefix': '7/24 Şekerpınar çekici numarası <strong>0536 769 43 24</strong> ile Şekerpınar oto çekici, Şekerpınar gişeler çekici, Şekerpınar otoban çekici ve Şekerpınar yol yardım ekibimize anında ulaşabilirsiniz. '
    },
    'sultanbeyli-oto-cekici.html': {
        'title': 'Sultanbeyli Oto Çekici 7/24 | Sultanbeyli Yol Yardım &amp; En Yakın Çekici - 0536 769 43 24',
        'desc': "Sultanbeyli çekici, Sultanbeyli oto çekici, Sultanbeyli yol yardım, Fatih Bulvarı çekici ve Sultanbeyli acil çekici hattı. 7/24 oto kurtarma: 0536 769 43 24.",
        'h1_line1': 'Sultanbeyli Oto Çekici &amp; 7/24',
        'h1_span1': 'Sultanbeyli Yol Yardım',
        'h1_span2': 'En Yakın Çekici',
        'hero_p': 'Sultanbeyli çekici, Sultanbeyli oto kurtarma ve Sultanbeyli oto kurtarıcı filomuzla Fatih Bulvarı çekici, TEM ve KMO bağlantılarında 7/24 Sultanbeyli acil çekici &amp; en yakın oto çekici hizmeti.',
        'h2': '🚗 Sultanbeyli Oto Çekici, Fatih Bulvarı &amp; Sultanbeyli Yol Yardım',
        'callout_h4': '💡 Sultanbeyli Çekici Numarası &amp; 7/24 Sultanbeyli Oto Kurtarıcı',
        'callout_prefix': '7/24 Sultanbeyli çekici numarası <strong>0536 769 43 24</strong> üzerinden Sultanbeyli acil çekici, Fatih Bulvarı çekici ve Sultanbeyli yol yardım ekibimize tek tıkla ulaşabilirsiniz. '
    },
    'tem-otoyolu-oto-cekici.html': {
        'title': 'TEM Otoyolu Çekici 7/24 | TEM Çekici &amp; TEM Otoban Yol Yardım - 0536 769 43 24',
        'desc': "TEM Otoyolu çekici, TEM çekici, TEM oto kurtarma, TEM Kurtköy çekici, TEM Gebze çekici ve TEM otoban yol yardım hattı. 10-15 dk acil kurtarıcı: 0536 769 43 24.",
        'h1_line1': 'TEM Otoyolu Çekici &amp; 7/24',
        'h1_span1': 'TEM Otoban Yol Yardım',
        'h1_span2': 'TEM Oto Kurtarma',
        'hero_p': 'TEM çekici, TEM Otoyolu çekici ve TEM oto kurtarma filomuzla TEM Kurtköy çekici, TEM Gebze çekici ve tüm gişe bağlantılarında 7/24 TEM otoban yol yardım &amp; en yakın çekici hizmeti.',
        'h2': '🚗 TEM Otoyolu Çekici, TEM Kurtköy &amp; TEM Gebze Çekici Hattı',
        'callout_h4': '💡 TEM Otoyolu Çekici Numarası &amp; 7/24 TEM Otoban Yol Yardım',
        'callout_prefix': '7/24 TEM çekici numarası <strong>0536 769 43 24</strong> ile TEM Kurtköy çekici, TEM Gebze çekici, TEM oto kurtarma ve TEM otoban yol yardım ekibimize anında ulaşabilirsiniz. '
    },
    'tuzla-oto-cekici.html': {
        'title': 'Tuzla Oto Çekici 7/24 | Tuzla Yol Yardım &amp; En Yakın Tuzla Çekici - 0536 769 43 24',
        'desc': "Tuzla çekici, Tuzla oto çekici, Tuzla yol yardım, İçmeler çekici, Aydınlı çekici, Tepeören çekici ve Deri OSB çekici hattı. 7/24 oto kurtarma: 0536 769 43 24.",
        'h1_line1': 'Tuzla Oto Çekici &amp; 7/24',
        'h1_span1': 'Tuzla Yol Yardım',
        'h1_span2': 'En Yakın Tuzla Çekici',
        'hero_p': 'Tuzla çekici, Tuzla oto kurtarma ve Tuzla oto kurtarıcı filomuzla İçmeler çekici, Aydınlı çekici, Tepeören çekici ve Deri OSB çekici noktalarında 7/24 acil çekici &amp; en yakın oto çekici hizmeti.',
        'h2': '🚗 Tuzla Oto Çekici, İçmeler, Aydınlı &amp; Deri OSB Çekici',
        'callout_h4': '💡 Tuzla Çekici Numarası &amp; 7/24 Tuzla Oto Kurtarıcı Hattı',
        'callout_prefix': '7/24 Tuzla çekici numarası <strong>0536 769 43 24</strong> üzerinden Tuzla yol yardım, İçmeler çekici, Aydınlı çekici, Tepeören çekici ve Deri OSB çekici ekibimize tek tıkla ulaşabilirsiniz. '
    }
}

def update_file(fname, cfg):
    path = os.path.join(BASE, fname)
    with open(path, encoding='utf-8') as f:
        html = f.read()

    orig = html

    # 1. Title
    html, n1 = re.subn(r'<title>.*?</title>', f"<title>{cfg['title']}</title>", html, count=1, flags=re.S)
    # 2. Meta description
    html, n2 = re.subn(r'<meta name="description" content=".*?">', f'<meta name="description" content="{cfg["desc"]}">', html, count=1, flags=re.S)
    # 3. H1
    h1_repl = (
        '<h1 style="font-size: clamp(1.85rem, 4.5vw, 2.7rem); font-weight: 900; color: #ffffff; line-height: 1.25; margin: 0 0 20px; text-shadow: 0 2px 10px rgba(0,0,0,0.9);">\n'
        f'        {cfg["h1_line1"]}<br>\n'
        f'        <span style="color: #ff5500;">{cfg["h1_span1"]}</span> | <span style="color: #ff5500;">{cfg["h1_span2"]}</span>\n'
        '      </h1>'
    )
    html, n3 = re.subn(r'<h1 style="font-size: clamp\(1\.85rem, 4\.5vw, 2\.7rem\)[^>]*>.*?</h1>', h1_repl, html, count=1, flags=re.S)
    # 4. Hero description card <p>
    html, n4 = re.subn(
        r'(<!-- Açıklama Kartı[^>]*-->\s*<div[^>]*>\s*<p[^>]*>)(.*?)(</p>)',
        lambda m: f"{m.group(1)}\n          {cfg['hero_p']}\n        {m.group(3)}",
        html, count=1, flags=re.S
    )
    # 5. First H2 inner-card-title
    html, n5 = re.subn(
        r'(<h2 class="inner-card-title">)(.*?)(</h2>)',
        lambda m: f"{m.group(1)}\n              {cfg['h2']}\n            {m.group(3)}",
        html, count=1, flags=re.S
    )
    # 6. Operator callout box H4 & P prefix
    html, n6 = re.subn(
        r'(<div class="operator-callout-box">\s*<h4>)(.*?)(</h4>\s*<p>\s*)(.*?)(\s*</p>)',
        lambda m: f"{m.group(1)}{cfg['callout_h4']}{m.group(3)}{cfg['callout_prefix']}{m.group(4)}{m.group(5)}",
        html, count=1, flags=re.S
    )

    assert all(x == 1 for x in (n1, n2, n3, n4, n5, n6)), f"{fname} replacement mismatch: {(n1, n2, n3, n4, n5, n6)}"
    assert html != orig, f"{fname} unchanged!"

    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(html)

    # Verify all MetaKW terms exist in visible text now
    meta_kw_m = re.search(r'<meta name="keywords" content="(.*?)">', html, re.I)
    kws = [k.strip() for k in meta_kw_m.group(1).split(',') if k.strip()] if meta_kw_m else []
    text_only = ' '.join(re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>|<[^>]+>', ' ', html).split())
    missing = [k for k in kws if len(re.findall(re.escape(k), text_only, re.I)) == 0]
    print(f"OK {fname:38s} | MetaKW covered: {len(kws)-len(missing)}/{len(kws)} | Missing: {missing}")

def main():
    for fname, cfg in CONFIGS.items():
        update_file(fname, cfg)
    print(f"\nToplam {len(CONFIGS)} bölge sayfası başarıyla güncellendi!")

if __name__ == '__main__':
    main()
