import json,glob,re,unicodedata
from pathlib import Path
import openpyxl
def load(f):return json.load(open(f))
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).lower())
states={f['properties']['NAME']:f['properties']['GEOID'] for f in load('states-2024.json')['features'] if int(f['properties']['GEOID'])<=56}
counties={(f['properties']['STATEFP'],norm(f['properties']['NAMELSAD'])):f['properties']['GEOID'] for f in load('counties-2024.json')['features']}
alt={'Anchorage Municipality':'02020','Baltimore city':'24510','Census Area of Anchorage':'02020','St Louis City':'29510','St. Louis City':'29510'}
m=openpyxl.load_workbook('mpi.xlsx',read_only=True,data_only=True)
sc={states.get(label,'US'):n for label,n,*_ in list(m.worksheets[0].values)[3:] if label in states or label=='United States'}
assert len(sc)==52 and sc['US']==13738000
cc={}; grouped={}
for state,label,n,_ in list(m.worksheets[1].values)[4:]:
 if state not in states or not isinstance(n,int):continue
 sid=states[state];text=label.split(',')[0].strip(); id=counties.get((sid,norm(text))) or alt.get(text)
 if id and id not in cc: cc[id]=n
 else:grouped.setdefault(sid,[]).append([re.sub(r',?\+{1,2}','',label),n])
assert cc['48201']==610000 and cc['48113']==319000
ac={}
for f in glob.glob('acs-??.json'):
 j=load(f);assert j['release']['id']=='acs2024_5yr'
 for k,v in j['data'].items():
  if not k.startswith('050'):continue
  x=v['B07007'];a=x['estimate']['B07007028']; e=x['error']['B07007028']
  if isinstance(a,(int,float)) and a>=0 and e is not None:ac[k[-5:]]=[int(a),int(e)]
ne=load('cities.geojson')['features']; city={};
for f in ne:
 p=f['properties']; ss=p['adm1name']
 if ss in states and p['iso_a2']=='US':
  city[(states[ss],norm(p['name']))]=p
# Keep city geography separate from county data. Exact ACS place codes come from Census Reporter.
aliases={'Boise City':'Boise','Nashville-Davidson metropolitan government (balance)':'Nashville','Louisville/Jefferson County metro government (balance)':'Louisville','Indianapolis city (balance)':'Indianapolis','Urban Honolulu CDP':'Honolulu','Anchorage municipality':'Anchorage','Washington city':'Washington'}
coords={'New York':(-74.006,40.713),'Phoenix':(-112.074,33.448),'Los Angeles':(-118.2437,34.0522),'Washington':(-77.0369,38.9072),'Honolulu':(-157.8583,21.3069),'El Paso':(-106.485,31.762),'San Antonio':(-98.4946,29.4252),'San Jose':(-121.8863,37.3382),'Fort Worth':(-97.3308,32.7555),'Austin':(-97.7431,30.2672),'Houston':(-95.3698,29.7604),'Dallas':(-96.7970,32.7767),'Miami':(-80.1918,25.7617),'Chicago':(-87.6298,41.8781),'Boston':(-71.0589,42.3601),'Portland':(-122.6765,45.5231),'Seattle':(-122.3321,47.6062)}
bycity={}
for f in glob.glob('place-*.json'):
 j=load(f);assert j['release']['id']=='acs2024_1yr'
 for k,v in j['data'].items():
  if not k.startswith('160'):continue
  sid=k[7:9]; name=j['geography'][k]['name'].split(',')[0]; name=aliases.get(name,name)
  n=v['B07007']['estimate']['B07007028']; e=v['B07007']['error']['B07007028']
  c=city.get((sid,norm(name))); xy=(c['longitude'],c['latitude']) if c else coords.get(name)
  if xy and isinstance(n,(int,float)) and e is not None and n>=0:bycity[k]=[sid,name,*xy,int(n),int(e)]
  else:print('not mapped place',sid,k,name)
# Keep approximate locations for city landmarks, not counts.
landmarks={}
for state,sid in states.items():
 pp=[v for (i,_),v in city.items() if i==sid]
 pp=sorted(pp,key=lambda a:-a['pop_max'])[:9]
 landmarks[sid]=[[p['name'],p['longitude'],p['latitude']] for p in pp]
print('states',len(sc),'county estimates matched',len(cc),'reported groups / not matched',sum(map(len,grouped.values())),'ACS counties',len(ac),'ACS cities',len(bycity))
print('TX groups',grouped.get('48'),'Harris',cc.get('48201'),ac.get('48201'),'Houston',bycity.get('16000US4835000'))
ny=['36005','36047','36061','36081','36085']
nyc=sum(cc[c] for c in ny) if all(c in cc for c in ny) else None
print('NYC',nyc)
o=dict(mpiStates=sc,mpiCounty=cc,groups=grouped,acsCounties=ac,acsCities=bycity,landmarks=landmarks,nyc=nyc)
Path('data.json').write_text(json.dumps(o,ensure_ascii=False,separators=(',',':')))
