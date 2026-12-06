import urllib.request
import re

url = "https://mutfakdolabiniz.com.tr/mutfak-dolaplari"
headers = {'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1'}
req = urllib.request.Request(url, headers=headers)

try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        print(f"Fetched {len(html)} bytes")
        
        # Extract title and h1
        title = re.findall(r'<title>(.*?)</title>', html, re.I)
        h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', html, re.I | re.S)
        print("Title:", title)
        print("H1:", [re.sub(r'<[^>]+>', '', x).strip() for x in h1])
        
        # Phone and WhatsApp
        phones = re.findall(r'tel:([^\s"\'<>]+)', html)
        wa = re.findall(r'(https?://(?:api\.)?whatsapp\.com/send[^\s"\'<>]+|https?://wa\.me/[^\s"\'<>]+)', html)
        print("Phone links:", phones)
        print("WhatsApp links count:", len(wa))
        if wa:
            print("First WhatsApp link:", wa[0])
            
        # Form check
        forms = re.findall(r'<form[^>]*>', html, re.I)
        print("Forms count:", len(forms))
        
        # Check first 1500 chars of body
        body_start = html.find('<body')
        if body_start != -1:
            clean_body = re.sub(r'<script.*?</script>', '', html[body_start:body_start+4000], flags=re.S | re.I)
            clean_body = re.sub(r'<style.*?</style>', '', clean_body, flags=re.S | re.I)
            clean_body = re.sub(r'<[^>]+>', ' ', clean_body)
            clean_body = ' '.join(clean_body.split())
            print("\nBody text preview (First 500 chars):")
            print(clean_body[:500])
except Exception as e:
    print("Error:", e)

