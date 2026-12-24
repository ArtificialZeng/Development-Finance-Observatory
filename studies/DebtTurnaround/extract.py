import io,zipfile,hashlib,csv
from pathlib import Path as P
print(hashlib.sha256(P('IDS.zip').read_bytes()).hexdigest())
z=zipfile.ZipFile('IDS.zip')
def rows(name):
 return csv.DictReader(io.TextIOWrapper(z.open('IDS_'+name+'.csv'),encoding='utf-8-sig'))
meta={r['Code'].strip():r for r in rows('CountryMetaData')}
data={}
for r in rows('ALLCountries_Data'):
 if r['Series Code'] in ('DT.NTR.DLXF.CD','DT.NTR.DPPG.CD') and r['Counterpart-Area Code'].strip()=='WLD':
  k=r['Country Code'].strip()
  if not meta[k]['Region'].strip() and k!='LMY':continue
  data[k,r['Series Code']]=r
with open('DT01.txt','w') as f:
 for k in sorted({i[0]for i in data}):
  print(k,*[data.get((k,c),{}).get(y) or 'NA' for c in ('DT.NTR.DLXF.CD','DT.NTR.DPPG.CD')for y in ('2023','2024','2025')],file=f)
