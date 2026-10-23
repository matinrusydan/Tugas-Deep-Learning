import xml.etree.ElementTree as ET

for name in ['alhindawi2024evaluation', 'alsiyeu2024enhancing']:
    tree = ET.parse(f'literature/api_responses/{name}_arxiv.xml')
    ns = {'atom': 'http://www.w3.org/2005/Atom'}
    title = tree.find('atom:entry/atom:title', ns).text.strip().replace('\n', ' ')
    print(f'{name} -> arXiv title: "{title}"')
