const vm=require('vm'), fs=require('fs');const g={};vm.createContext(g);
for(const s of ['array','geo','topo'])vm.runInContext(fs.readFileSync(s+'.js','utf8'),g);
const {d3,topojson}=g, read=n=>JSON.parse(fs.readFileSync(n+'.json'));
const world=read('world'), us=read('states');
const wf=topojson.feature(world,world.objects.countries), all=topojson.feature(us,us.objects.states);
const sf={type:'FeatureCollection',features:all.features.filter(f=>Number(f.id)<=56)};
const map=d3.geoNaturalEarth1().scale(113).translate([475,166]).precision(.55), p=d3.geoPath(map).digits(1);
const sp=d3.geoPath(d3.geoAlbersUsa().fitExtent([[98,317],[852,730]],sf)).digits(1);
const arr=wf.features.filter(f=>f.properties.name!=='Antarctica').map(f=>[
 f.id||'',f.properties.name,p(f),map(d3.geoCentroid(f)).map(x=>+x.toFixed(1))
]);
console.log(JSON.stringify({world:arr,graticule:p(d3.geoGraticule10()),states:sf.features.map(f=>[f.id,f.properties.name,sp(f),sp.centroid(f).map(x=>+x.toFixed(1))])}));
