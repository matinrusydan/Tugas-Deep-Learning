import urllib.request
import re

url = 'https://etasr.com/index.php/ETASR/article/view/10741'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        print('HTTP Status:', resp.status)
        pdf_links = re.findall(r'href=["\']([^"\']*pdf[^"\']*)["\']', html, re.I)
        print('PDF links found:', pdf_links)
        dl = re.findall(r'href=["\']([^"\']*download[^"\']*)["\']', html, re.I)
        print('Download links:', dl[:5])
        title = re.findall(r'<title>(.*?)</title>', html, re.I)
        print('Page title:', title)
except Exception as e:
    print('Error:', e)
