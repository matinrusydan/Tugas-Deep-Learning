import urllib.request
import json

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

urls_to_test = [
    ("ETSAuto_Yutong_main", "https://raw.githubusercontent.com/Yutong-gannis/ETSAuto/main/README.md"),
    ("ETSAuto_Yutong_master", "https://raw.githubusercontent.com/Yutong-gannis/ETSAuto/master/README.md"),
    ("ETSAuto_Lyric_main", "https://raw.githubusercontent.com/Lyric0620/ETSAuto/main/README.md"),
    ("ETSAuto_Lyric_master", "https://raw.githubusercontent.com/Lyric0620/ETSAuto/master/README.md"),
    ("ETS2LA_main_readme", "https://raw.githubusercontent.com/ETS2LA/ETS2LA/main/README.md"),
    ("ETS2LA_master_readme", "https://raw.githubusercontent.com/ETS2LA/ETS2LA/master/README.md"),
    ("ETS2LA_releases_api", "https://api.github.com/repos/ETS2LA/ETS2LA/releases?per_page=5")
]

for label, url in urls_to_test:
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            content = resp.read().decode('utf-8', errors='replace')
            print(f"[{label}] SUCCESS! Length: {len(content)}")
            with open(f"literature/raw_{label}.txt", "w", encoding="utf-8") as f:
                f.write(content)
    except Exception as e:
        print(f"[{label}] FAILED: {e}")
