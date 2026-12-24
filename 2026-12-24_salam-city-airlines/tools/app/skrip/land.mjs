import fs from 'fs'; import {geoContains} from 'd3-geo'; import {feature} from 'topojson-client';
const w=JSON.parse(fs.readFileSync('../npm/x_world-atlas-2.0.2/package/land-110m.json')); const f=feature(w,w.objects.land); const N=16000,P=[];
for(let i=0;i<N;i++){const z=1-2*(i+.5)/N,lat=Math.asin(z)*180/Math.PI; let lon=(i*137.50776405)%360; if(lon>180)lon-=360; if(lat<-62)continue; if(geoContains(f,[lon,lat]))P.push([+lon.toFixed(2),+lat.toFixed(2)]);}
fs.writeFileSync('as/land.json',JSON.stringify(P)); console.log(P.length);
const R=6371,r=Math.PI/180,d=(a,b)=>{const [x,y]=a,[u,v]=b;return 2*R*Math.asin(Math.sqrt(Math.sin((v-y)*r/2)**2+Math.cos(y*r)*Math.cos(v*r)*Math.sin((u-x)*r/2)**2))};
const O=[101.83,2.75]; for(const [n,p] of Object.entries({Jeddah:[39.16,21.68],Madinah:[39.71,24.55],Istanbul:[28.75,41.27],London:[-.45,51.47],Tokyo:[139.78,35.55],Sydney:[151.18,-33.95],Seoul:[126.45,37.46],Perth:[115.97,-31.94]}))console.log(n,Math.round(d(O,p)));
