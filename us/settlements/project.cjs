const fs=require('fs'),vm=require('vm');const t={};vm.createContext(t);for(const x of ['array','geo'])vm.runInContext(fs.readFileSync(x+'.js','utf8'),t);
const read=x=>JSON.parse(fs.readFileSync(x+'.json','utf8')),d=t.d3;
const valid=f=>+f.properties.GEOID.slice(0,2)<=56;
function normalize(f){
 if(d.geoArea(f)>Math.PI*2){
   if(f.geometry.type==='Polygon')f.geometry.coordinates.forEach(r=>r.reverse());
   else if(f.geometry.type==='MultiPolygon')f.geometry.coordinates.forEach(poly=>poly.forEach(r=>r.reverse()));
 }
 return f;
}
const sf=read('states-2024').features.filter(valid).map(normalize),
 cf=read('counties-2024').features.filter(valid).map(normalize),
 data=read('data');
const fc=features=>({type:'FeatureCollection',features});
const np=d.geoAlbersUsa().fitExtent([[30,35],[910,574]],fc(sf));
const npath=d.geoPath(np).digits(0), round=xy=>xy?.map(n=>Math.round(n))||null;
const width=930,height=600;
let national=[], countyXY={};
for(const c of cf)countyXY[c.properties.GEOID]=round(np(d.geoCentroid(c)));
for(const st of sf){
 const p=st.properties, center=d.geoCentroid(st);
 const proj=d.geoConicConformal().rotate([-center[0],0]).center([0,center[1]]).parallels([Math.max(14,center[1]-5),center[1]+5]).fitExtent([[85,40],[858,561]],st);
 const geo=d.geoPath(proj).digits(0), c=cf.filter(f=>f.properties.STATEFP===p.GEOID);
 const locations=c.map(x=>[x.properties.GEOID,x.properties.NAMELSAD,geo(x),round(geo.centroid(x))]);
 const marks=(data.landmarks[p.GEOID]||[]).map(([name,lng,lat])=>[name,round(proj([lng,lat]))]);
 const cities=Object.entries(data.acsCities).filter(([,a])=>a[0]===p.GEOID).map(([id,a])=>[id,a[1],round(proj(a.slice(2,4))),a[4],a[5]]);
 if(!npath(st)||locations.some(x=>!x[2]||!x[3].every(Number.isFinite)))throw Error(p.NAME);
 national.push([p.GEOID,p.NAME,p.STUSPS,npath(st)]);
 fs.writeFileSync('built/settlements/geo/'+p.GEOID+'.js','window.addStateGeometry('+JSON.stringify({id:p.GEOID,outline:geo(st),counties:locations,marks,cities})+');\n');
}
delete data.landmarks;
const geo={national,countyXY,cityXY:Object.fromEntries(Object.entries(data.acsCities).map(([id,a])=>[id,round(np(a.slice(2,4)))]))};
fs.writeFileSync('built/settlements/data.js','const SOURCE='+JSON.stringify(data)+';\nconst GEO='+JSON.stringify(geo)+';\n');
