import json

print("=== ETSAuto RAW README INSPECTION ===")
with open('literature/raw_ETSAuto_Yutong_main.txt', encoding='utf-8') as f:
    etsauto_lines = f.readlines()

for idx, line in enumerate(etsauto_lines, 1):
    clean = line.strip()
    if any(k in clean.lower() for k in ['acc', 'speed', 'sign', 'adaptive', 'longitudinal', 'telemetry', 'onnx', 'not supported']):
        print(f"L{idx}: {clean.encode('ascii', errors='replace').decode('ascii')}")

print("\n=== ETS2LA RAW README INSPECTION ===")
with open('literature/raw_ETS2LA_main_readme.txt', encoding='utf-8') as f:
    ets2la_lines = f.readlines()

for idx, line in enumerate(ets2la_lines, 1):
    clean = line.strip()
    if any(k in clean.lower() for k in ['acc', 'speed', 'sign', 'adaptive', 'telemetry', 'vision', 'model', 'c#', 'rewrite']):
        print(f"L{idx}: {clean.encode('ascii', errors='replace').decode('ascii')}")

print("\n=== ETS2LA RELEASES API INSPECTION ===")
with open('literature/raw_ETS2LA_releases_api.txt', encoding='utf-8') as f:
    releases = json.load(f)

print(f"Total releases returned: {len(releases)}")
for r in releases[:5]:
    tag = r.get('tag_name')
    name = r.get('name')
    published = r.get('published_at')
    print(f"Release: tag={tag}, name={name}, published_at={published}")
