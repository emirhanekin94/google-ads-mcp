import os, re, sys, urllib.request
sys.path.append(r'C:\Users\emirh\Desktop\google-ads-mcp')
from server import get_google_ads_client

client = get_google_ads_client()
ga = client.get_service('GoogleAdsService')
cid = '5413577815'
camp_id = '24411438386'

print('=== 1. ACTIVE KEYWORDS BY AD GROUP & CROSS-NEGATIVES ===')
q = f"""
    SELECT ad_group.id, ad_group.name, ad_group_criterion.keyword.text,
           ad_group_criterion.keyword.match_type, ad_group_criterion.negative
    FROM ad_group_criterion
    WHERE campaign.id = {camp_id} AND ad_group.status = 'ENABLED'
      AND ad_group_criterion.status = 'ENABLED' AND ad_group_criterion.type = 'KEYWORD'
"""
by_ag = {}
for r in ga.search(customer_id=cid, query=q):
    ag = r.ad_group.name
    by_ag.setdefault(ag, {'pos': [], 'neg': []})
    entry = f"[{r.ad_group_criterion.keyword.match_type.name}] {r.ad_group_criterion.keyword.text}"
    key = 'neg' if r.ad_group_criterion.negative else 'pos'
    by_ag[ag][key].append(entry)

for ag, d in by_ag.items():
    print(f"\n--- {ag}: {len(d['pos'])} pos, {len(d['neg'])} ad-group negs ---")
    print("  POS:", sorted(d['pos']))
    if d['neg']:
        print("  NEG:", sorted(d['neg']))

print('\n=== 2. GOOGLE ADS RECOMMENDATIONS ===')
try:
    recs = list(ga.search(customer_id=cid, query="SELECT recommendation.type FROM recommendation"))
    print("Recs:", [r.recommendation.type_.name for r in recs])
except Exception as e:
    print("Recs err:", e)

print('\n=== 3. SITE BROKEN LINKS & PHONE CONSISTENCY ===')
root = r'C:\Users\emirh\Desktop\iş\kuzeymarmara-cekici'
broken = []
wrong_phones = []
href_re = re.compile(r'href=["\']([^"\']+)["\']')
phone_re = re.compile(r'(?:05\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}|905\d{9})')
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if d not in ('node_modules', '.git')]
    for f in fn:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, root)
        with open(p, encoding='utf-8', errors='ignore') as fp:
            t = fp.read()
        for m in href_re.findall(t):
            if m.startswith(('http', 'tel:', 'mailto:', '#', 'javascript:')):
                continue
            clean = m.split('#')[0].split('?')[0]
            if not clean:
                continue
            target = os.path.join(root, clean.lstrip('/')) if clean.startswith('/') else os.path.join(dp, clean)
            if os.path.isdir(target):
                target = os.path.join(target, 'index.html')
            if not os.path.exists(target):
                broken.append((rel, m))
        for ph in phone_re.findall(t):
            digits = re.sub(r'\D', '', ph)
            if not digits.endswith('5367694324'):
                wrong_phones.append((rel, ph))
print('Broken local hrefs:', len(broken), broken[:15])
print('Other phone numbers:', len(wrong_phones), wrong_phones[:10])

print('\n=== 4. SITELINK REDIRECT CHECK ===')
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None
opener = urllib.request.build_opener(NoRedirect)
for u in [
    'https://marmaracekici.com/bolgeler/pendik-oto-cekici',
    'https://marmaracekici.com/bolgeler/pendik-oto-cekici.html',
    'https://marmaracekici.com/bolgeler/kurtkoy-oto-cekici',
    'https://marmaracekici.com/bolgeler/kuzey-marmara-otoyolu-oto-cekici',
    'https://marmaracekici.com/bolgeler/sabiha-gokcen-oto-cekici.html'
]:
    try:
        r = opener.open(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=5)
        print('URL:', u, '-> Status:', r.status)
    except urllib.error.HTTPError as e:
        print('URL:', u, '-> HTTP', e.code, 'Location:', e.headers.get('Location'))
    except Exception as e:
        print('URL:', u, '-> Err:', e)
