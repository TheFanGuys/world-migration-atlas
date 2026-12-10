from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess,urllib.parse,json
states=['%02d'%i for i in range(1,57) if i not in (3,7,14,43,52)]
cities='4835000 4819000 4805000 4827000 4865000 4824000 0644000 3651000 1714000 1245000 0455000 5363000 0666000 0668000 0653000 0820000 1304000 1213330 1271000 2507000 4260000 2451000 1100000 2950000 1608830 3251810 4935000 4752006 4770000 3712000 5176000 4055000 1836003 3900000 4105900 4159000 2235000 2306050 5527500 2724300 1919000 2631230 2622000 3103915 3101805 0274530 1571550'.split()
jobs=[('acs-'+s,'acs2024_5yr','050|04000US'+s) for s in states]+[('place-'+p,'acs2024_1yr','16000US'+p) for p in cities]
def get(spec):
 name,year,geo=spec; path=Path(name+'.json')
 if path.exists():return
 try:
  r=subprocess.run(['curl','-fsSL','--max-time','14','https://api.censusreporter.org/1.0/data/show/'+year+'?'+urllib.parse.urlencode(dict(table_ids='B07007',geo_ids=geo))],capture_output=True)
  d=json.loads(r.stdout)
  if r.returncode==0 and d.get('release',{}).get('id')==year:path.write_text(json.dumps(d,separators=(',',':')))
  else:print(name,r.returncode,flush=True)
 except Exception as e:print(name,type(e).__name__,flush=True)
with ThreadPoolExecutor(9) as e:list(e.map(get,jobs))
