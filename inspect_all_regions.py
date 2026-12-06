import os, re

base = r'C:\Users\emirh\Desktop\iş\kuzeymarmara-cekici\bolgeler'
done = {'index.html', 'pendik-oto-cekici.html', 'kurtkoy-oto-cekici.html', 'kuzey-marmara-otoyolu-oto-cekici.html'}
files = sorted([f for f in os.listdir(base) if f.endswith('.html') and f not in done])
print(f"Remaining region pages ({len(files)}): {files}")

for f in files:
    with open(os.path.join(base, f), encoding='utf-8') as fp:
        h = fp.read()
    title = re.findall(r'<title>(.*?)</title>', h, re.I)
    kw = re.findall(r'<meta name="keywords" content="(.*?)">', h, re.I)
    h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.I | re.S)
    h2 = re.findall(r'<h2 class="inner-card-title"[^>]*>(.*?)</h2>', h, re.I | re.S)
    callout = re.findall(r'<div class="operator-callout-box">\s*<h4>(.*?)</h4>', h, re.I | re.S)
    print(f"\n--- {f} ---")
    print("  Title:", title[0] if title else '')
    print("  MetaKW:", kw[0] if kw else '')
    print("  H1:", ' '.join(re.sub(r'<[^>]+>', ' ', h1[0]).split()) if h1 else '')
    print("  H2:", ' '.join(h2[0].split()) if h2 else '')
    print("  CalloutH4:", callout[0].strip() if callout else '')
