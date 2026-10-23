import json, sys
sys.stdout.reconfigure(encoding='utf-8')
data = json.load(open('literature/metadata_p1_dump.json', encoding='utf-8'))
for item in data:
    if 'status' in item:
        print(f"{item['id']}: {item['status']} - {item['details']}")
    else:
        print(f"ID: {item['id']}")
        print(f"  Metadata: {item['meta_penulis']} ({item['meta_tahun']}) - {item['meta_title']}")
        print(f"  PDF File: {item['pdf_file']} ({item['pages']} pages)")
        print(f"  P1 Sample: {item['p1_sample']}")
        print("-" * 60)
