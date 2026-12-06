import os, re

root = r'C:\Users\emirh\Desktop\iş\gebze\gebze-cekici'
print("=== 1. DIRECTORY STRUCTURE ===")
for item in sorted(os.listdir(root)):
    if item not in ('node_modules', '.git'):
        print(" ", item)

# Scan all HTML/JS/CSS files for tel: links, gtag/AW tags, mobile menu CSS, broken local links
html_files = []
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if d not in ('node_modules', '.git')]
    for f in fn:
        if f.endswith('.html'):
            html_files.append(os.path.join(dp, f))

print(f"\nTotal HTML files: {len(html_files)}")
tel_links = {}
aw_tags = set()
ga_tags = set()
broken_links = []
href_re = re.compile(r'href=["\']([^"\']+)["\']')
for p in html_files:
    rel = os.path.relpath(p, root)
    with open(p, encoding='utf-8', errors='ignore') as fp:
        t = fp.read()
    for m in re.findall(r'tel:[^"\'\s<>]+', t):
        tel_links[m] = tel_links.get(m, 0) + 1
    for m in re.findall(r'AW-[0-9A-Za-z_/-]+', t):
        aw_tags.add(m)
    for m in re.findall(r'G-[0-9A-Za-z]+', t):
        ga_tags.add(m)
    for m in href_re.findall(t):
        if m.startswith(('http', 'tel:', 'mailto:', '#', 'javascript:')):
            continue
        clean = m.split('#')[0].split('?')[0]
        if not clean:
            continue
        target = os.path.join(root, clean.lstrip('/')) if clean.startswith('/') else os.path.join(os.path.dirname(p), clean)
        if os.path.isdir(target):
            target = os.path.join(target, 'index.html')
        if not os.path.exists(target):
            broken_links.append((rel, m))

print("tel: links found:", tel_links)
print("AW tags in HTML:", aw_tags)
print("GA4 tags in HTML:", ga_tags)
print(f"Broken local links ({len(broken_links)}):", broken_links[:10])

# Check gebze-merkez-cekici.html keyword coverage
target_page = os.path.join(root, 'bolgeler', 'gebze-merkez-cekici.html')
if os.path.exists(target_page):
    with open(target_page, encoding='utf-8') as fp:
        html = fp.read()
    text_only = ' '.join(re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>|<[^>]+>', ' ', html).split())
    title = re.findall(r'<title>(.*?)</title>', html, re.I)
    h1 = [re.sub(r'<[^>]+>', ' ', x).strip() for x in re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.I | re.S)]
    print("\n=== 2. LANDING PAGE: bolgeler/gebze-merkez-cekici.html ===")
    print("Title:", title)
    print("H1:", h1)
    print("Visible words:", len(text_only.split()))
    for term in ['gebze çekici', 'gebze oto çekici', 'gebze oto kurtarma', 'gebze oto kurtarıcı', 'gebze yol yardım', 'gebze acil çekici', 'en yakın çekici', 'en yakın oto çekici', 'gebze çekici numarası', 'gebze çekici fiyatları', 'şekerpınar çekici', 'gosb çekici']:
        c = len(re.findall(re.escape(term), text_only, re.I))
        mark = ' <<< ZERO!' if c == 0 else ''
        print(f"  {term:28s}: vis={c}{mark}")

# Check JS files for AW tags, preventDefault on tel:, setTimeout, mobile menu
print("\n=== 3. JS CHECK ===")
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if d not in ('node_modules', '.git')]
    for f in fn:
        if f.endswith('.js') and not dp.endswith('scripts'):
            p = os.path.join(dp, f)
            with open(p, encoding='utf-8', errors='ignore') as fp:
                jt = fp.read()
            print(f"  JS: {os.path.relpath(p, root)} ({len(jt)} bytes) | AW={set(re.findall(r'AW-[0-9A-Za-z_/-]+', jt))} | has preventDefault={('preventDefault' in jt)} | has gtag_report={('gtag_report' in jt)} | has menu-open={('menu-open' in jt)}")
