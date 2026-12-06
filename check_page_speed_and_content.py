import urllib.request
import re
import time

url = 'https://marmaracekici.com/bolgeler/pendik-oto-cekici'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)'})

t0 = time.time()
try:
    with urllib.request.urlopen(req, timeout=10) as r:
        html = r.read().decode('utf-8', errors='ignore')
        t1 = time.time()
        print(f"Fetch time: {t1 - t0:.2f}s | Size: {len(html)} bytes | Status: {r.status}")
        
        title = re.findall(r'<title>(.*?)</title>', html, re.I)
        h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.I | re.S)
        print("Title:", title)
        print("H1:", [re.sub(r'<[^>]+>', '', x).strip() for x in h1])
        
        # Meta description
        meta_desc = re.findall(r'<meta[^>]*name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.I)
        print("Meta description:", meta_desc)
        
        # Check keyword occurrences
        for term in ['pendik oto çekici', 'pendik çekici', 'oto kurtarma', 'yol yardım', 'kurtköy']:
            cnt = len(re.findall(re.escape(term), html, re.I))
            print(f"Term '{term}': {cnt} times")
            
except Exception as e:
    print("Error:", e)
