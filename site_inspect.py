import urllib.request
import re

url = "https://mutfakdolabiniz.com.tr/mutfak-dolaplari"
headers = {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)"}
req = urllib.request.Request(url, headers=headers)
html = urllib.request.urlopen(req).read().decode("utf-8", errors="ignore")

gtags = re.findall(r"AW-\d+|G-[A-Z0-9]+|GTM-[A-Z0-9]+", html)
print("Tracking IDs found on page:", set(gtags))

# Check for fixed/sticky
fixed_classes = re.findall(r'class="[^"]*(?:fixed|sticky|float|bottom-bar|wp-btn)[^"]*"', html, re.I)
print("Fixed/sticky classes found:", set(fixed_classes))

# Check conversion tracking events on onclick
onclicks = re.findall(r'onclick="[^"]*"', html, re.I)
print("Total elements with onclick:", len(onclicks))
for oc in onclicks[:5]:
    print("  ", oc)

