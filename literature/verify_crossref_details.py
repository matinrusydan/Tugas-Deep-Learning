import urllib.request
import json
import urllib.parse

dois_to_check = [
    ('kuppers', '10.1109/IV48863.2021.9575855'),
    ('lee_faust', '10.1016/j.neunet.2022.09.035'),
    ('farzipour', '10.1109/ICCKE60553.2023.10326227'),
    ('komisarenko', '10.3233/FAIA240614'),
    ('gao', '10.1016/j.cose.2025.104245'),
    ('sielemann', '10.1109/ITSC55384.2024.10920436'),
    ('hu', '10.1109/TIV.2023.3329241'),
    ('chen_yolo', '10.1109/TIM.2024.3412586'),
    ('liang', '10.1109/LCSYS.2024.3409848')
]

for name, doi in dois_to_check:
    url = f'https://api.crossref.org/works/{doi}'
    req = urllib.request.Request(url, headers={'User-Agent': 'ResearchAudit/1.0 (mailto:audit@univ.ac.id)'})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode('utf-8'))['message']
            title = data.get('title', [''])[0]
            authors = data.get('author', [])
            fa = authors[0].get('family', '') if authors else ''
            print(f'{name} ({doi}) -> OK: {title} | FA: {fa}')
    except Exception as e:
        print(f'{name} ({doi}) -> ERR: {e}')
