
# Additional checks for tracking and sticky buttons
with open("site_inspect.py", "w", encoding="utf-8") as f:
    f.write('''
import urllib.request
import re

url = "https://mutfakdolabiniz.com.tr/mutfak-dolaplari"
headers = {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)"}
req = urllib.request.Request(url, headers=headers)
html = urllib.request.urlopen(req).read().decode("utf-8", errors="ignore")

gtags = re.findall(r"AW-\d+|G-[A-Z0-9]+|GTM-[A-Z0-9]+", html)
print("Tracking IDs found on page:", set(gtags))

# Check for fixed or sticky elements
floating = re.findall(r"<a[^>]*href=[^>]*wa\.me[^>]*>.*?</a>", html, re.S | re.I)
print("Total WhatsApp anchors:", len(floating))
for idx, a in enumerate(floating[:5]):
    print(f"WhatsApp button {idx}:", a[:150])
''')

