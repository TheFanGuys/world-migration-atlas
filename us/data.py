import xlrd,csv,re,os,json,glob
geo=json.load(open('geo-data.json'))
sid={a[1]:a[0] for a in geo['states']}
abbr=dict(r.split(':') for r in '01:AL 02:AK 04:AZ 05:AR 06:CA 08:CO 09:CT 10:DE 11:DC 12:FL 13:GA 15:HI 16:ID 17:IL 18:IN 19:IA 20:KS 21:KY 22:LA 23:ME 24:MD 25:MA 26:MI 27:MN 28:MS 29:MO 30:MT 31:NE 32:NV 33:NH 34:NJ 35:NM 36:NY 37:NC 38:ND 39:OH 40:OK 41:OR 42:PA 44:RI 45:SC 46:SD 47:TN 48:TX 49:UT 50:VT 51:VA 53:WA 54:WV 55:WI 56:WY'.split())
assert set(abbr)==set(sid.values())
years={}; routes={}; xls=xlrd.open_workbook('history.xls').sheet_by_index(0)
for header in [4,88,172]:
 for c in [1,5]:
  y=xls.cell_value(header,c).rstrip('*')
  out={}
  for k in range(header+4,header+84):
   r=xls.row_values(k); name=r[0].strip('. \u00a0')
   name=re.sub(r'\d+$','',name).strip('. \u00a0')
   if name not in sid and name!='United States':continue
   if not isinstance(r[c+2],(float,int)):continue
   out[sid.get(name,'us')]=[int(r[c+2]),int(r[c])]
  us=out.pop('us');assert len(out)==(49 if y=='1950' else 51),(y,len(out),list(set(abbr)-set(out)))
  assert abs(sum(a[0] for a in out.values())-us[0])<50
  years[y]={'states':out,'total':us}
raw=open('h2010.txt').read().split('Foreign-Born Population by Period of Entry by State and for Puerto Rico: 2010')[1]
out={}
for k in ['United States',*sid]:
 m=re.search(r'^\s*'+re.escape(k)+r'(?=\s+\.)[ .]+([\d,]+)\s+',raw,re.M)
 if m:out[sid.get(k,'us')]=[int(m[1].replace(',',''))*1000]
assert len(out)==52,(len(out),set(sid.values())-set(out))
years['2010']={'total':out.pop('us'),'states':out}
# Census numeric prior-residence codes matched to Natural Earth ISO numeric IDs.
cn={
'303':(484,'Mexico'),'210':(356,'India'),'207':(156,'China group'),'327':(192,'Cuba'),'373':(862,'Venezuela'),'301':(124,'Canada'),'364':(170,'Colombia'),'332':(332,'Haiti'),'329':(214,'Dominican Rep.'),'362':(76,'Brazil'),'314':(340,'Honduras'),'313':(320,'Guatemala'),'365':(218,'Ecuador'),'233':(608,'Philippines'),'217':(410,'Korea'),'215':(392,'Japan'),'312':(222,'El Salvador'),'333':(388,'Jamaica'),'200':(4,'Afghanistan'),'134':(724,'Spain'),'138':(826,'United Kingdom*'),'163':(643,'Russia'),'110':(276,'Germany'),'247':(704,'Vietnam'),'240':(158,'Taiwan'),'109':(250,'France'),'120':(380,'Italy')}
bycode={}; flow24=[]
for r in csv.DictReader(open('ACS-2024-origin-to-state.csv')):
 code=r['prior_residence_census_recode']; name=r['prior_residence_label'];bycode[code]=name
 if r['state_link_meets_sampling_rule']=='True':flow24.append([code,name,r['state_fips'],int(r['weighted_population_estimate']),int(r['90_percent_margin_of_error'])])
routes['2024']=flow24
for f in sorted(glob.glob('derived-*.json')):
 y=f[8:12]; j=json.load(open(f)); states=j['states'];assert len(states)==51
 years[y]={'states':states,'total':[sum(a[i] for a in states.values()) for i in range(3)]}
 routes[y]=[[c,bycode.get(c,'Census prior-residence code '+c),s,n,m] for c,s,n,m in j['routes']]
rep=json.load(open('reporter-acs2024_1yr.json'))
assert rep['release']['id']=='acs2024_1yr'
cx=[8,11,18,26,29,36]
all24={k[-2:] if k!='01000US' else 'us':[
 int(a['B05002']['estimate']['B05002013']),
 int(a['B05002']['estimate']['B05002001']),
 int(a['B07007']['estimate']['B07007028']),
 sum(int(a['B05009']['estimate']['B05009%03d'%i]) for i in cx)
 ] for k,a in rep['data'].items()}
years['2024']={'total':all24.pop('us'),'states':all24}
assert len(all24)==51 and years['2024']['total'][2]==1825015
f={'geo':geo,'years':years,'routes':routes,'countries':cn,'abbr':abbr}
json.dump(f,open('atlas-data.json','w'),separators=(',',':'),ensure_ascii=False)
print([(k,len(v['states']),v['total']) for k,v in sorted(years.items())]); print('links',[(y,len(v)) for y,v in routes.items()])
