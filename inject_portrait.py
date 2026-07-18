import os
base = r'C:\Users\jiayuanLI\AppData\Local\Temp\lijiayuanenrique.github.io'
portrait_path = r'C:\Users\jiayuanLI\AppData\Local\Temp\portrait_data.txt'

with open(os.path.join(base, 'index_new.html'), 'r', encoding='utf-8') as f:
    html = f.read()

with open(portrait_path, 'r', encoding='utf-8') as pf:
    portrait = pf.read().strip()

html = html.replace('PORTRAIT_PLACEHOLDER', portrait)

with open(os.path.join(base, 'index_new.html'), 'w', encoding='utf-8') as f:
    f.write(html)

print(f'Done. File size: {len(html)} bytes')
