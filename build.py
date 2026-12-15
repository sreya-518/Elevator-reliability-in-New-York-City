"""Render the standalone page from the executed notebook and reviewed snapshot."""
import json, re, base64
from pathlib import Path
root = Path(__file__).resolve().parent
cells=json.loads((root/'analysis.ipynb').read_text(encoding='utf8'))['cells']
def output(i):
    return ''.join(''.join(o.get('text',[])) for o in cells[i]['outputs'])
def row(i,pattern):
    match=re.search(pattern,output(i),re.M)
    if not match: raise ValueError(pattern)
    return list(map(float,match.groups()))
years=[]
for y in range(2022,2026):
    series=[row(11,rf'^\s*{name}\s+{y}\s+([\d.]+)')[0] for name in ['reported','half_weighted','adjusted']]
    excluded=row(6,rf'^\s*{y}(?:\s+[\d.]+){{3}}\s+([\d.]+)\s+all elevators')[0]
    years.append([y,*series,excluded])
areas=[]
for name in ['Bronx','Brooklyn','Queens','Manhattan']:
    values=row(18,'^'+name+r'\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)')
    areas.append([name,*values])
areas.append(['Staten Island',None,None,None,None])
stations=[]
for code,name in [(604,'161 St–Yankee Stadium'),(617,'Atlantic Av / Pacific St'),(26,'DeKalb Av'),(164,'34 St–Penn Station'),(382,'Fordham Rd')]:
    share=row(16,rf'^{code}\s+.+?\s+([\d.]+)\s*$')[0]
    mta,cal=row(20,rf'^{code}\s+([\d.]+)\s+(-[\d.]+)')
    stations.append([code,name,share,cal,mta])
for i,terms in [(11,['+2.14','-3.15','-5.88','-0.53','+1.34','+3.08']),(16,['43.9%']),(20,['108 of 108','-8.05','1.18','3.06','1.34']),(18,['Staten Island','NaN'])]:
    if not all(t in output(i) for t in terms): raise ValueError('Review changed results before publishing')
img=next(o['data']['image/png'] for o in cells[18]['outputs'] if 'image/png' in o.get('data',{}))
img=''.join(''.join(img).split())
assert base64.b64decode(img).startswith(b'\x89PNG')
data=dict(years=years,areas=areas,stations=stations)
print(data)
html=(root/'story.html').read_text(encoding='utf8').replace('@@DATA@@',json.dumps(data)).replace('@@MAP@@',img)
(root/'index.html').write_text(html,encoding='utf8')

