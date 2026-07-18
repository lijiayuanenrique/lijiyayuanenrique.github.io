import re
with open('index.html','r',encoding='utf-8') as f:
    c = f.read()
m = re.search(r'<img src="(data:image/png;base64,[^"]+)"', c)
if m:
    with open('/tmp/portrait_src.txt','w') as pf:
        pf.write(m.group(1))
    print(f'OK: {len(m.group(1))} chars')
else:
    print('NOT FOUND')
    # Debug: show part of img tag
    img_match = re.search(r'<img[^>]+>', c)
    if img_match:
        print('IMG found:', img_match.group()[:120])
