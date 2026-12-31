// Bangunan, perabot, lantai dan tempat duduk. 1 unit lebih kurang 1 meter.
const W=40,DZ=27,GZ=34,PI=Math.PI,H=PI/2;
const _c=new THREE.Color(),_m=new THREE.Matrix4(),_v=new THREE.Vector3(),_n=new THREE.Matrix3();
class Builder{
  constructor(){this.p=[];this.n=[];this.c=[];this.i=[];this.T=new THREE.Matrix4()}
  add(g,col,m){const P=g.attributes.position,N=g.attributes.normal,o=this.p.length/3,M=_m.multiplyMatrices(this.T,m);_n.getNormalMatrix(M);_c.set(col);
    for(let k=0;k<P.count;k++){_v.fromBufferAttribute(P,k).applyMatrix4(M);this.p.push(_v.x,_v.y,_v.z);_v.fromBufferAttribute(N,k).applyMatrix3(_n).normalize();this.n.push(_v.x,_v.y,_v.z);this.c.push(_c.r,_c.g,_c.b)}
    const I=g.index;for(let k=0;k<I.count;k++)this.i.push(o+I.getX(k));return this}
  at(x,y,z,ry,f){const s=this.T.clone();this.T.multiply(new THREE.Matrix4().makeRotationY(ry||0).setPosition(x,y,z));f(this);this.T.copy(s);return this}
  put(g,col,x,y,z,o={}){return this.add(g,col,new THREE.Matrix4().compose(new THREE.Vector3(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(o.rx||0,o.ry||0,o.rz||0)),new THREE.Vector3(o.sx||1,o.sy||1,o.sz||1)))}
  box(col,x,y,z,w,h,d,r=.05,o){return this.put(rbox(w,h,d,r),col,x,y+h/2,z,o)}
  cyl(col,x,y,z,r,h,r2=r,o,s=16){return this.put(new THREE.CylinderGeometry(r2,r,h,s),col,x,y+h/2,z,o)}
  sph(col,x,y,z,r,o){return this.put(new THREE.SphereGeometry(r,16,12),col,x,y,z,o)}
  geo(){const g=new THREE.BufferGeometry(),f=(a)=>new THREE.Float32BufferAttribute(a,3);g.setAttribute('position',f(this.p));g.setAttribute('normal',f(this.n));g.setAttribute('color',f(this.c));g.setIndex(this.i);return g}
}
const _rb={};
function rbox(w,h,d,r){r=Math.min(r,w/2.01,h/2.01,d/2.01);const k=[w,h,d,r].map(v=>v.toFixed(3)).join();if(_rb[k])return _rb[k];
  if(r<=.001)return _rb[k]=new THREE.BoxGeometry(w,h,d);
  const g=new THREE.BoxGeometry(1,1,1,3,3,3),P=g.attributes.position,N=g.attributes.normal,s=[w/2,h/2,d/2];
  for(let i=0;i<P.count;i++){const q=[],a=[];let l=0;for(let j=0;j<3;j++){const v=P.getComponent(i,j),sg=v<0?-1:1,out=Math.abs(v)>.4;q[j]=sg*(s[j]-r);a[j]=out?sg:0;l+=a[j]*a[j]}l=Math.sqrt(l);
    for(let j=0;j<3;j++){P.setComponent(i,j,q[j]+a[j]/l*r);N.setComponent(i,j,a[j]/l)}}
  return _rb[k]=g}

const B=new Builder(),G=new Builder(),blocks=[],SPOTS={},DESK={},DOORS=[],SCR=[];
const loc=(X,Z,r,lx,lz)=>[X+lx*Math.cos(r)+lz*Math.sin(r),Z-lx*Math.sin(r)+lz*Math.cos(r)];
function blk(x0,z0,x1,z1,soft){blocks.push([Math.min(x0,x1),Math.min(z0,z1),Math.max(x0,x1),Math.max(z0,z1),soft])}
function blkL(X,Z,r,a,b,c,d){const p=loc(X,Z,r,a,b),q=loc(X,Z,r,c,d);blk(p[0],p[1],q[0],q[1])}
function spot(kind,x,z,rot,pose,o={}){const s={kind,x,z,rot,pose,who:null,...o};(SPOTS[kind]=SPOTS[kind]||[]).push(s);return s}
const sp=[];
function screen(tile,x,y,z,w,h,ry,rx=0){const M=new THREE.Matrix4().multiplyMatrices(B.T,new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(rx,ry,0,'YXZ')).setPosition(x,y,z));
  const u=(tile%4)/4,v=1-(Math.floor(tile/4)+1)/3,e=.004;
  [[-1,-1,u+e,v+e],[1,-1,u+.25-e,v+e],[1,1,u+.25-e,v+1/3-e],[-1,1,u+e,v+1/3-e]].forEach(q=>{_v.set(q[0]*w/2,q[1]*h/2,0).applyMatrix4(M);SCR.push(_v.x,_v.y,_v.z,q[2],q[3])})}

const CREAM='#d6c7ad',CAP='#2a2c33',WOOD='#a9774a',DARK='#26282f',GOLD='#e2aa45',LEAF='#4d8a55';
// ---- dinding
function wall(x0,z0,x1,z1,h=1.25,o={}){const hz=z0===z1,L=hz?x1-x0:z1-z0,g=(o.gaps||[]).slice().sort((a,b)=>a[0]-b[0]);let s=0;const seg=[];const base=hz?x0:z0;
  g.forEach(q=>{seg.push([s,q[0]-base]);s=q[1]-base});seg.push([s,L]);
  seg.forEach(([a,b])=>{if(b-a<.05)return;const l=b-a,m=base+(a+b)/2,cx=hz?m:x0,cz=hz?z0:m,t=.16;const bx=(c,y,hh,tt,bl=B)=>bl.box(c,cx,y,cz,hz?l:tt,hh,hz?tt:l,0);
    if(o.glass){bx(CAP,0,.14,t);bx('#cfe6ee',.14,h-.2,.04,G);bx(CAP,h-.08,.08,t);for(let q=0;q<=Math.round(l/1.6);q++){const f=base+a+l*q/Math.max(1,Math.round(l/1.6));B.box(CAP,hz?f:x0,0,hz?z0:f,.09,h,.09,0)}}
    else{bx(o.c||CREAM,0,h,t);bx(o.cap||CAP,h,.07,t+.06);bx(CAP,0,.14,t+.03)}
    blk(hz?base+a:x0-.28,hz?z0-.28:base+a,hz?base+b:x0+.28,hz?z0+.28:base+b,1)});
  if(o.doors)g.forEach(q=>DOORS.push({x:hz?(q[0]+q[1])/2:x0,z:hz?z0:(q[0]+q[1])/2,w:q[1]-q[0],hz,h:h-.1}))}
const BLK='#1b1d23';wall(0,0,7,0,2.7,{c:BLK,cap:GOLD});wall(7,0,W,0,2.7);wall(0,0,0,9,2.7,{c:BLK,cap:GOLD});wall(0,9,0,DZ,2.7);
wall(W,0,W,DZ,.5);wall(0,DZ,W,DZ,.5,{gaps:[[17.5,20]],doors:0});
wall(7,0,7,9,1.25,{cap:GOLD});B.box(BLK,6.9,0,4.55,.05,1.25,8.9,0);wall(0,9,7,9,1.25,{gaps:[[4.6,6.2]],c:BLK,cap:GOLD});
wall(11,0,11,9,2,{glass:1});wall(7,9,11,9,2,{glass:1,gaps:[[8.2,9.8]]});
wall(18,0,18,9,2,{glass:1});wall(11,9,18,9,2,{glass:1,gaps:[[15.6,17.2]],doors:1});
wall(29,0,29,4.6);wall(33,0,33,9,1.25);wall(33,9,40,9,1.25,{gaps:[[35.9,37.9]]});
wall(0,20.5,13,20.5,1.25,{gaps:[[4.4,6],[10.9,12.5]],c:'#bcd0bf'});wall(6.5,20.5,6.5,27,1.5);wall(13,20.5,13,27,1.25);
wall(25,20.5,30,20.5,1.25,{gaps:[[25.6,27.1],[28,29.5]]});wall(25,20.5,25,27,1.25);wall(27.5,20.5,27.5,27,1.25);
wall(30,20.5,40,20.5,2.1,{glass:1,gaps:[[34.1,35.9]],doors:1});wall(30,20.5,30,27,2.1,{glass:1});
wall(30,27,40,27,2.1,{glass:1});wall(40,20.5,40,27,2.1,{glass:1});
// ---- perabot asas
function chair(x,z,r,c='#2d3038',h=.5){B.at(x,0,z,r,b=>{b.cyl('#4a4d57',0,0,0,.24,.05);b.cyl('#6b6e78',0,.04,0,.05,h-.12);b.box(c,0,h-.1,0,.52,.1,.5,.05);b.box(c,0,h+.08,-.25,.48,.52,.09,.04)})}
function stool(x,z,c=WOOD,h=.5){B.cyl(c,x,h-.08,z,.2,.08);B.cyl('#4a4d57',x,0,z,.13,h-.08,.06)}
function plant(x,z,s=1,c=LEAF){B.at(x,0,z,x*3+z,b=>{b.cyl('#ece0c8',0,0,0,.2*s,.42*s,.26*s);b.cyl('#4b3527',0,.4*s,0,.22*s,.03);for(let i=0;i<7;i++){const a=i*2.4,l=i<6;b.put(new THREE.SphereGeometry(.2*s,8,6),i%2?c:'#6aa56a',l?Math.cos(a)*.2*s:0,(.75+(i%3)*.17+(l?0:.28))*s,l?Math.sin(a)*.2*s:0,{sx:.55,sy:1.75,sz:.55,rx:l?Math.sin(a)*.6:0,rz:l?-Math.cos(a)*.6:0})}});blk(x-.25,z-.25,x+.25,z+.25)}
function desk(id,x,z,r,tile,o={}){B.at(x,0,z,r,b=>{const w=o.w||1.7,c=o.c||WOOD;b.box(c,0,.7,.85,w,.07,.8,.03);b.box(DARK,-w/2+.08,0,.85,.07,.7,.7,.02);b.box(DARK,w/2-.08,0,.85,.07,.7,.7,.02);b.box(DARK,0,.3,1.18,w-.2,.4,.04,.01);
  b.box('#16181c',o.two?-.38:0,.92,1.05,.74,.46,.05,.03);b.box('#3b3e47',o.two?-.38:0,.77,1.08,.08,.18,.06,.02);screen(tile,o.two?-.38:0,1.15,1.02,.68,.4,PI);
  if(o.two){b.box('#16181c',.42,.92,1.05,.74,.46,.05,.03);b.box('#3b3e47',.42,.77,1.08,.08,.18,.06,.02);screen(o.two,.42,1.15,1.02,.68,.4,PI)}
  b.box('#e8dfce',0,.77,.68,.52,.03,.17,.01);b.box('#2d3038',.38,.77,.68,.09,.03,.13,.015);
  b.cyl(o.mug||GOLD,-.62,.77,.72,.055,.12);if(!o.two){b.box('#efe6d4',.6,.77,.95,.24,.05,.32,.01);b.box('#c65b46',.6,.82,.95,.22,.04,.3,.01)}});
  chair(x,z,r,o.chair);blkL(x,z,r,-(o.w||1.7)/2,.45,(o.w||1.7)/2,1.25);blkL(x,z,r,-.25,-.3,.25,.3);DESK[id]=spot('desk',x,z,r,o.pose||'type',{id});
  const v=loc(x,z,r,-1.15,.35);spot('visit',v[0],v[1],r+1.9,'talk',{id})}
// ---- Bilik Boss Nabil
B.box(GOLD,3.5,.005,4.7,5.1,.02,4.3,.01);B.box('#2b2d35',3.5,.012,4.7,4.9,.02,4.1,.01);B.box(GOLD,3.5,.018,4.7,4.5,.02,3.7,.01);B.box('#33363f',3.5,.024,4.7,4.44,.02,3.64,.01);
desk('nabil',3.5,2.6,0,8,{w:2.5,c:'#3a2417',two:3,chair:'#17181c'});B.box(GOLD,3.5,.7,3.855,2.5,.07,.02,.005);B.box(GOLD,3.5,.36,3.81,2.1,.03,.02,0);
// rak buku kiri kanan, panel logo di tengah (logo sebenar dipasang dalam main.js)
B.at(3.5,0,.35,0,b=>{for(const s of[-2,2]){b.box('#2a1b13',s,0,0,1.6,2.35,.4,.03);b.box(GOLD,s,2.33,.02,1.62,.035,.4,.01);for(let k=0;k<4;k++){b.box('#120d0a',s,.2+k*.53,.19,1.44,.45,.06,.01);b.box('#ffd98a',s,.625+k*.53,.225,1.4,.02,.02,0);if((k+(s>0))%3===2){b.cyl(GOLD,s-.4,.21+k*.53,.24,.08,.05);b.sph(GOLD,s-.4,.38+k*.53,.24,.09);b.box('#d7b56a',s+.25,.21+k*.53,.24,.4,.27,.03,.01);b.box('#1b1d23',s+.25,.24+k*.53,.257,.33,.21,.02,0)}else for(let q=0;q<6;q++)b.box(['#8a3b33','#e2aa45','#33518a','#e8dfce','#2f6b55','#5b5f6b'][(q+k)%6],s-.52+q*.2,.21+k*.53,.23,.1,.27+((q*7+k)%3)*.04,.1,.01)}}
  b.box('#101115',0,.06,-.1,2.3,2.4,.12,.02);for(const s of[-1,1])b.box(GOLD,s*1.12,.06,-.03,.05,2.4,.05,.01);b.box(GOLD,0,2.42,-.03,2.29,.05,.05,.01);b.box(GOLD,0,.1,-.03,2.29,.05,.05,.01)});blk(.6,.1,2.4,.6);blk(4.6,.1,6.4,.6);
// dinding kiri: panel jalur kayu dan rel emas
for(let z=.75;z<8.8;z+=.23)B.box(z*100%2>1?'#33231a':'#3b291e',.12,.14,z,.06,1.05,.15,.01);B.box(GOLD,.13,1.2,4.75,.08,.04,8.2,.01);
[2.75,4.25].forEach(x=>{chair(x,4.75,PI,'#3a2417');blk(x-.28,4.45,x+.28,5)});Object.assign(SPOTS.visit.find(s=>s.id==='nabil'),{x:4.25,z:4.75,rot:PI,pose:'sit'});
// kereta model dalam kotak kaca, lampu berdiri
B.box(BLK,6.35,0,6.9,.62,.78,1.15,.03);B.box(GOLD,6.35,.76,6.9,.66,.03,1.19,.01);B.at(6.35,.79,6.9,H,b=>{b.T.scale(new THREE.Vector3(.24,.24,.24));car(b,'#b9322b')});G.box('#cfe6ee',6.35,.79,6.9,.58,.5,1.1,0);blk(6,6.3,6.7,7.5);
B.cyl(GOLD,.65,0,3.7,.2,.03);B.cyl(GOLD,.65,0,3.7,.022,1.55);B.cyl('#ffe7b0',.65,1.5,3.7,.24,.32,.17);blk(.45,3.5,.85,3.9);
function sofa(x,z,r,w=2,c='#5b4a3a',kind='sofa',n=2){B.at(x,0,z,r,b=>{b.box(c,0,.1,0,w,.35,.8,.1);b.box(c,0,.3,-.36,w,.6,.24,.1);b.box(c,-w/2+.02,.1,0,.22,.55,.8,.09);b.box(c,w/2-.02,.1,0,.22,.55,.8,.09);for(let i=0;i<n;i++)b.box(new THREE.Color(c).offsetHSL(0,0,.06),(i-(n-1)/2)*(w-.4)/n,.38,.05,(w-.45)/n,.13,.66,.06)});
  blkL(x,z,r,-w/2,-.45,w/2,.45);for(let i=0;i<n;i++){const p=loc(x,z,r,(i-(n-1)/2)*(w-.4)/n,.08);spot(kind,p[0],p[1],r,'relax')}}
sofa(1,6.2,H,2.2,'#3a3d47','bossofa',2);B.box('#5b3b26',2.4,.3,6.2,.7,.06,1.1,.03);B.box(DARK,2.4,0,6.2,.4,.3,.7,.02);blk(2.05,5.6,2.75,6.8);plant(6.3,1,1.1);plant(.7,8.2,1);
// piala
B.cyl(GOLD,2.4,.36,6,.07,.05);B.cyl(GOLD,2.4,.41,6,.02,.12);B.sph(GOLD,2.4,.58,6,.09);
// ---- Alya
desk('alya',9,2.4,0,5,{w:2.2,two:9,mug:'#d98f6a'});B.box('#7d5a4a',9,.005,5.8,2.8,.02,2.6,.01);chair(8.2,5.6,H,'#7d5a4a');chair(9.9,5.6,-H,'#7d5a4a');B.cyl(WOOD,9.05,.55,5.6,.35,.05);B.cyl(DARK,9.05,0,5.6,.05,.55);blk(7.9,5.2,10.2,6);spot('alyatamu',8.2,5.6,H,'sit');plant(10.4,.8,1.1);plant(7.6,8.2,.9);
B.box('#efe6d4',9,1.25,.12,2.2,1.1,.05,.02);['#e2aa45','#c65b46','#4fb7d6','#8fc46a','#8e6bc4','#e2aa45'].forEach((c,i)=>B.box(c,8.25+(i%3)*.72,1.4+Math.floor(i/3)*.45,.17,.42,.32,.02,.01));
// ---- Mesyuarat
B.box('#5b3b26',14.5,.7,4.9,1.7,.09,5.2,.04);B.box(DARK,14.5,0,3.4,.8,.7,.3,.03);B.box(DARK,14.5,0,6.4,.8,.7,.3,.03);blk(13.65,2.3,15.35,7.5);
for(let i=0;i<4;i++){const z=3.1+i*1.2;chair(13.1,z,H,'#3a3d47');chair(15.9,z,-H,'#3a3d47');blk(12.85,z-.25,13.35,z+.25);blk(15.65,z-.25,16.15,z+.25);spot('meet',13.1,z,H,'sit');spot('meet',15.9,z,-H,'sit');B.box('#efe6d4',14,.79,z,.24,.01,.32,0);B.box('#efe6d4',15,.79,z,.24,.01,.32,0)}
B.box('#16181c',14.5,.95,.15,3.6,1.6,.1,.04);screen(5,14.5,1.75,.21,3.4,1.45,0);spot('present',16.7,1.3,-.35,'talk');plant(11.7,8.2,1);plant(11.7,.8,1.1);
// ---- Marketing
desk('hyper',19.9,2.6,H,0,{two:0});desk('eleven',22.4,2.6,-H,1);desk('canva',19.9,6.2,H,2);desk('windsor',22.4,6.2,-H,3,{mug:'#6fa8ff'});
desk('zernio',25.1,2.6,H,4,{mug:'#ef6f56'});desk('ads',27.6,2.6,-H,3,{mug:'#5fd0c5'});
B.at(22.05,0,3.7,0,b=>{b.cyl(DARK,0,0,0,.2,.04);b.cyl('#6b6e78',0,.04,0,.02,1.2);b.sph('#16181c',0,1.3,0,.1,{sy:1.4});b.cyl(GOLD,0,1.16,0,.07,.03)});blk(21.9,3.5,22.2,3.9);
B.box('#16181c',22.3,1.1,.15,3.4,1.35,.1,.04);screen(0,22.3,1.77,.21,3.2,1.2,0);B.box('#16181c',26.4,1.1,.15,3.4,1.35,.1,.04);screen(3,26.4,1.77,.21,3.2,1.2,0);
// papan ide
B.at(26.4,0,8,0,b=>{b.box('#efe6d4',0,.75,0,2.6,1.05,.06,.02);b.box(DARK,-1.1,0,0,.07,1.7,.07,.01);b.box(DARK,1.1,0,0,.07,1.7,.07,.01);for(let i=0;i<8;i++)b.box(['#e2aa45','#4fb7d6','#ef6f56','#8fc46a'][i%4],-.9+(i%4)*.58,.9+Math.floor(i/4)*.45,.05,.36,.3,.02,.01)});blk(25,7.8,27.8,8.2);spot('board',25.9,8.75,PI,'talk');spot('board',27,8.75,PI,'stand');
desk('higgs',25.1,5.8,H,0,{mug:'#b6d94c'});desk('github',27.6,5.8,-H,1,{mug:'#a9b1c2'});
// softbox
B.at(18.8,0,8.1,2.4,b=>{b.cyl(DARK,0,0,0,.25,.04);b.cyl('#6b6e78',0,0,0,.03,1.5);b.box('#16181c',0,1.35,0,.7,.7,.2,.05);b.box('#fff3d6',0,1.4,.09,.6,.6,.06,.02)});blk(18.5,7.8,19.1,8.4);plant(28.4,8.2,1.1);plant(18.6,.7,1.1);
// ---- Live
B.box('#26282f',31,0,.3,3.5,2.3,.1,.02);B.box(GOLD,31,2.25,.3,3.6,.07,.14,.02);blk(29.2,.2,32.8,.5);
DESK.live=spot('desk',31,1.5,0,'live',{id:'live'});chair(31,1.5,0,'#7d5a4a');blk(30.75,1.2,31.25,1.8);B.box('#efe0c6',31,0,2.5,2.2,.78,.7,.05);B.box(GOLD,31,.78,2.5,2.3,.05,.8,.02);blk(29.9,2.1,32.1,2.9);spot('visit',29.7,1.6,1.4,'talk',{id:'live'});
B.box('#c65b46',30.4,.83,2.5,.55,.16,.26,.07);B.box('#2d3038',30.4,.95,2.5,.3,.11,.22,.05);B.box('#e8dfce',31.6,.83,2.4,.3,.03,.4,.01);
B.at(31,0,4.6,PI,b=>{b.cyl(DARK,0,0,0,.28,.04);b.cyl('#6b6e78',0,0,0,.03,1.3);b.put(new THREE.TorusGeometry(.38,.055,8,28),'#fff6e0',0,1.5,0);b.box('#16181c',0,1.28,0,.22,.42,.03,.02)});blk(30.7,4.4,31.3,4.8);screen(10,31,1.5,4.57,.19,.38,PI);
sofa(30.2,7.9,PI,1.8,'#7d5a4a','sofa',2);plant(32.3,8.2,1);
// ---- Studio bergambar: latar logo, pentas bertingkat, rak vest dan kot
const RISE=[[.35,1.5,.6],[1.5,2.3,.4],[2.3,3.1,.2]],STU=[33,40,9];
const floorY=(x,z)=>{if(z>27.4)return-.08;if(x>34.3&&x<39.5)for(const r of RISE)if(z>=r[0]&&z<r[1])return r[2];return 0};
B.box('#1d1f25',36.9,0,.2,5.9,3.15,.1,.02);B.box(GOLD,36.9,3.13,.2,6,.05,.14,.01);for(const s of[-2.97,2.97])B.box(GOLD,36.9+s,0,.2,.05,3.15,.14,.01);
RISE.forEach(([a,b,h])=>{B.box('#8f8677',36.9,0,(a+b)/2,5.2,h,b-a,.02);B.box(GOLD,36.9,h-.05,b,5.2,.04,.02,0)});
[[3.55,5],[2.7,6],[1.9,5],[1.05,6]].forEach(([z,n],r)=>{const l=[];for(let i=0;i<n;i++)l.push((i-(n-1)/2)*.8);l.sort((a,b)=>Math.abs(a)-Math.abs(b));l.forEach((x,i)=>spot('gambar',36.9+x,z,0,'gambar',{boss:!r&&!i}))});
// pakaian: dipakai oleh watak dan patung
function garment(b,fit,m){if(fit==='kemeja'||fit==='sublim'){const c=fit==='kemeja'?'#1c1d21':'#26282d',r=m?.216:.194;b.sph(c,0,.465,0,r+.012,{sy:.42,sz:.8});b.cyl('#17181b',0,.5,0,.125,.075,.1);for(const s of[-1,1])b.box('#202126',s*.05,.485,.1,.075,.05,.03,.01,{rz:s*-.5,rx:-.35});return}
  const r0=m?.215:.19,r1=m?.18:.2,k='#15161a',f=m?.166:.156;
  if(fit==='vest'){b.put(new THREE.CylinderGeometry(r0+.012,r1+.016,.45,18),k,0,.215,0,{sz:.79});b.box('#f3ecdd',0,.33,f+.004,.13,.13,.03,.005,{rz:PI/4});b.box(GOLD,0,.29,f+.018,.04,.13,.02,.008);
    for(const s of[-1,1])b.box(GOLD,s*.052,.27,f+.014,.018,.17,.02,.004,{rz:s*-.62});for(let q=0;q<3;q++)b.sph(GOLD,0,.21-q*.07,f+.016,.013);b.cyl(GOLD,0,-.015,0,r1+.018,.03,r1+.018,{sz:.79});b.box(GOLD,.11,.29,f-.004,.07,.05,.02,.008)}
  else{b.put(new THREE.CylinderGeometry(r0+.014,r1+.045,.62,18),k,0,.16,0,{sz:.8});b.sph(k,0,.47,0,m?.212:.19,{sy:.45,sz:.8});b.box('#f3ecdd',0,.33,f+.012,.12,.18,.03,.005);b.box(GOLD,0,.24,f+.03,.045,.24,.02,.01);
    for(const s of[-1,1])b.box('#c08f35',s*.075,.23,f+.018,.05,.26,.025,.01,{rz:s*-.28});for(let q=0;q<2;q++)b.sph(GOLD,.02,.13-q*.09,f+.03,.015);b.box('#e8dfce',.13,.32,f-.004,.06,.03,.02,.005)}}
function dummy(x,z,r,fit,m){if(fit==='kemeja'||fit==='sublim')DUMS.push([x,z,r,fit,m]);B.at(x,0,z,r,b=>{b.cyl(DARK,0,0,0,.2,.04);b.cyl('#8a8f9c',0,0,0,.022,.75);const T=b.T.clone();b.T.multiply(new THREE.Matrix4().makeTranslation(0,.72,0));b.put(new THREE.CylinderGeometry(m?.21:.185,m?.175:.195,.5,18),fit==='vest'?'#f3ecdd':'#15161a',0,.25,0,{sz:.76});b.sph(fit==='vest'?'#f3ecdd':'#15161a',0,.47,0,m?.2:.18,{sy:.45,sz:.76});garment(b,fit,m);b.cyl('#c9a36b',0,.5,0,.06,.12);b.sph(GOLD,0,.65,0,.05);b.T.copy(T)});blk(x-.25,z-.25,x+.25,z+.25)}
const DUMS=[];dummy(39.4,6.2,-.75,'vest',1);dummy(39.4,7,-.75,'kot',1);dummy(39.4,7.8,-.75,'kemeja',1);dummy(39.4,8.55,-.75,'sublim',1);
B.at(33.62,0,6,0,b=>{for(const s of[-1.35,1.35]){b.cyl(GOLD,0,0,s,.03,1.62);b.box(GOLD,0,0,s,.55,.05,.06,.02)}b.put(new THREE.CylinderGeometry(.025,.025,2.75,8),GOLD,0,1.6,0,{rx:H});b.box('#5b3b26',0,.16,0,.45,.05,2.6,.01);
  for(let q=0;q<13;q++){const z=-1.2+q*.2,v=q%2;b.box('#8a8f9c',0,1.5,z,.02,.09,.02,0);if(v){b.box('#15161a',0,.78,z,.42,.7,.1,.04);b.box(GOLD,0,.78,z,.43,.03,.105,.005);b.box('#f3ecdd',0,1.32,z,.14,.17,.105,.01)}else{b.box('#15161a',0,.55,z,.5,.94,.11,.04);for(const s of[-1,1])b.box('#c08f35',s*.09,.95,z,.06,.48,.12,.01);b.box('#f3ecdd',0,1.3,z,.1,.19,.115,.01)}}
  for(let q=0;q<4;q++)for(const s of[-.09,.09])b.box(q%2?'#101115':'#5b3b26',.02,.21,-.95+q*.62+s,.28,.09,.11,.03)});blk(33.2,4.5,33.95,7.5);
B.box(GOLD,33.3,.1,8.3,.08,1.75,.8,.03);B.box('#b9d3dc',33.36,.16,8.3,.05,1.63,.68,.01);blk(33.1,7.9,33.5,8.7);
[[34.5,4.9,-H],[34.5,5.7,-H],[34.5,6.5,-H],[34.5,7.2,-H],[34.25,8.3,-H],[38.45,6.2,H],[38.45,7,H],[38.45,7.8,H]].forEach(q=>spot('rak',q[0],q[1],q[2],'rak'));
B.at(36.9,0,6.5,PI,b=>{for(let q=0;q<3;q++)b.put(new THREE.CylinderGeometry(.018,.018,1.3,6),'#6b6e78',Math.cos(q*2.1)*.17,.6,Math.sin(q*2.1)*.17,{rz:Math.cos(q*2.1)*.26,rx:-Math.sin(q*2.1)*.26});b.box('#101115',0,1.22,0,.34,.24,.17,.04);b.box('#101115',0,1.44,0,.14,.08,.12,.02);b.put(new THREE.CylinderGeometry(.085,.085,.18,16),'#2d3038',0,1.34,.15,{rx:H});b.put(new THREE.CylinderGeometry(.065,.065,.19,16),'#4b6e8f',0,1.34,.155,{rx:H})});blk(36.6,6.2,37.2,6.8);
[[34.6,4.35,2.45],[39.45,5.2,-2.45]].forEach(([x,z,r])=>{B.at(x,0,z,r,b=>{b.cyl(DARK,0,0,0,.24,.04);b.cyl('#6b6e78',0,0,0,.025,1.6);b.box('#16181c',0,1.4,0,.75,.75,.18,.05,{rx:.15});b.box('#fff6dc',0,1.44,.1,.66,.66,.05,.02,{rx:.15})});blk(x-.25,z-.25,x+.25,z+.25)});
// ---- Database
desk('borang',2.3,13.7,H,6,{mug:'#8fc46a'});desk('sheets',4.8,13.7,-H,6,{mug:'#3f8f6b'});desk('cal',2.3,16.8,H,7);desk('gmail',4.8,16.8,-H,11,{mug:'#b7463f'});desk('drive',8,13.7,H,9);desk('poster',10.5,13.7,-H,8);
desk('docs',8,16.8,H,9,{mug:'#5b8def'});desk('slides',10.5,16.8,-H,5,{mug:'#f0a93b'});
B.at(12.4,0,15.2,-H,b=>{b.box('#e8dfce',0,0,0,1.7,.75,.65,.05);b.box('#3a3d47',0,.75,0,1.75,.25,.6,.06);b.box('#e2aa45',0,.55,-.36,1.2,.02,.2,.01)});blk(12,14.3,12.8,16.1);spot('print',11.7,15.2,H,'stand');
[5.95,6.75].forEach((x,k)=>B.at(x,0,12.3,0,b=>{b.box('#1d1f25',0,0,0,.72,1.7,.75,.03);for(let q=0;q<7;q++){b.box('#383b45',0,.15+q*.21,.37,.6,.15,.03,.01);b.box(q%2?'#7be08a':GOLD,-.2+.12*(q%3),.2+q*.21,.395,.05,.04,.01,0)}}));blk(5.5,11.9,7.2,12.7);
[12.2,12.95].forEach(z=>{B.box('#8a8f9c',.5,0,z,.6,1.25,.7,.03);for(let q=0;q<3;q++){B.box('#6d727f',.81,.12+q*.38,z,.03,.32,.6,.01);B.box(GOLD,.84,.27+q*.38,z,.03,.03,.2,0)}});blk(.2,11.85,.85,13.3);
B.box('#16181c',.15,1.15,16,.1,1.3,2.6,.04);screen(6,.22,1.8,16,2.4,1.15,H);plant(12.3,12.2,1.1);plant(12.3,18,1);
// ---- Pantry
wall(15,11.5,40,11.5,1.25,{gaps:[[26,28],[39.95,40]]});
B.box('#3a3d47',17.9,0,12,4.6,.85,.65,.03);B.box('#e8dfce',17.9,.85,12,4.7,.06,.72,.02);blk(15.5,11.6,20.3,12.35);
B.at(15.8,.91,12,0,b=>{b.box('#26282f',.3,0,0,.55,.5,.42,.05);b.box(GOLD,.3,.34,.2,.4,.06,.05,.02);b.cyl('#f6efe0',.3,.02,.18,.06,.1)});
B.box('#d0d3da',17.6,.91,12,.62,.36,.4,.04);B.box('#16181c',17.53,.96,12.2,.4,.26,.02,.01);B.box('#8a8f9c',18.7,.88,12,.7,.05,.45,.02);B.cyl('#c8ccd4',18.7,.9,11.82,.03,.35);B.cyl('#c65b46',19.5,.91,12,.13,.24,.1);B.cyl('#e8dfce',19.9,.91,12.05,.16,.05,.2);[0,1,2].forEach(k=>B.sph(['#e2aa45','#c65b46','#8fc46a'][k],19.85+k*.07,1,12+(k%2)*.1,.06));
B.box('#c65b46',20.55,0,12.05,.75,1.75,.72,.06);B.box('#a94a38',20.55,.95,12.42,.68,.03,.02,0);B.box('#e8dfce',20.28,1.1,12.44,.04,.4,.04,.01);blk(20.1,11.6,21,12.5);
B.box(WOOD,17.8,0,14.6,3.6,.86,.7,.04);B.box('#26282f',17.8,.86,14.6,3.8,.07,.95,.03);blk(15.9,14.1,19.7,15.1);DESK.pantry=spot('desk',18.6,13.5,0,'serve',{id:'pantry'});
B.cyl('#d0d3da',16.8,.93,14.6,.2,.3,.2);B.cyl('#16181c',16.8,1.23,14.6,.21,.04);[0,1,2].forEach(k=>B.cyl('#f6efe0',17.5+k*.25,.93,14.75,.07,.12));B.box('#8fc46a',18.9,.93,14.7,.5,.05,.32,.02);B.box('#efe0c6',19.2,.98,14.6,.2,.12,.2,.06);
[16.5,17.4,18.3,19.2].forEach(x=>{stool(x,15.55,GOLD,.6);spot('kopi',x,15.6,PI,'coffeesit',{h:.6});blk(x-.2,15.4,x+.2,15.8)});
spot('kopi',16.1,12.85,PI,'coffee');spot('kopi',17.2,12.85,PI,'coffee');
B.box('#dfe6ea',15.5,0,17.9,.42,1.05,.42,.05);B.cyl('#8cc3e0',15.5,1.05,17.9,.17,.42);blk(15.2,17.6,15.8,18.2);spot('air',16.2,17.6,-1.3,'coffee');plant(20.4,18,1);
// ---- Ruang Makan
[[23,13.7],[27,13.7],[23,17],[27,17]].forEach(([x,z])=>{B.cyl(WOOD,x,.68,z,.72,.07,.72,{},24);B.cyl(DARK,x,0,z,.06,.68);B.cyl(DARK,x,0,z,.35,.05);blk(x-.6,z-.6,x+.6,z+.6);B.cyl('#8fc46a',x,.75,z,.07,.18);
  for(let k=0;k<4;k++){const a=k*H+PI/4,cx=x+Math.sin(a)*1.05,cz=z+Math.cos(a)*1.05;chair(cx,cz,a+PI,'#b0683f');blk(cx-.22,cz-.22,cx+.22,cz+.22);spot('makan',cx,cz,a+PI,'eat');const px=x+Math.sin(a)*.45,pz=z+Math.cos(a)*.45;B.cyl('#f6efe0',px,.75,pz,.16,.025,.18);B.cyl(['#e2aa45','#f3ead2','#c65b46','#f3ead2'][k],px,.775,pz,.1,.05,.06)}});
// ---- Rehat Dan Game
wall(29,11.5,29,14,.9);wall(29,16.5,29,18.5,.9);
B.box('#4a301f',32,0,11.95,2.8,.45,.45,.03);B.box('#16181c',32,.6,11.9,2.6,1.45,.09,.04);screen(10,32,1.33,11.96,2.45,1.3,0);blk(30.5,11.6,33.5,12.2);B.box('#26282f',32.9,.45,12.05,.3,.1,.25,.02);
B.box('#6b3f52',32,.005,13.6,3.4,.02,2.6,.01);sofa(32,14.4,PI,2.9,'#c98a3c','ps',3);
B.sph('#4b8a74',30.2,.24,13.5,.4,{sy:.65});blk(29.9,13.2,30.5,13.8);spot('ps',30.2,13.45,PI-.35,'game',{h:.4});SPOTS.ps.forEach(s=>s.pose='game');
[35.1,36.2].forEach((x,k)=>{B.at(x,0,12.1,0,b=>{const c=k?'#5871c9':'#c65b46';b.box(c,0,0,0,.8,.95,.7,.04);b.box(c,0,.95,-.12,.8,.85,.42,.04);b.box('#16181c',0,.95,.18,.7,.08,.3,.02);b.sph('#e2aa45',-.15,1.08,.2,.05);b.box(GOLD,0,1.62,.1,.74,.18,.06,.02);screen(k?10:4,0,1.32,.1,.6,.48,0)});blk(x-.4,11.7,x+.4,12.5);spot('arked',x,12.95,PI,'arcade')});
B.at(38.6,0,12.05,0,b=>{b.box('#2f6f8f',0,0,0,1,1.8,.7,.05);b.box('#10202a',-.1,.55,.34,.66,1.1,.03,.01);for(let k=0;k<12;k++)b.box(['#c65b46','#e2aa45','#8fc46a','#f6efe0'][k%4],-.33+(k%4)*.16,.62+Math.floor(k/4)*.34,.36,.1,.2,.03,.02);b.box(GOLD,.37,.9,.35,.12,.3,.03,.01)});blk(38,11.6,39.2,12.4);
B.box('#1f6a78',36.6,.72,16,2.7,.06,1.45,.01);B.box('#f6efe0',36.6,.781,16,2.7,.004,.03,0);B.box('#f6efe0',36.6,.78,16,.03,.17,1.55,0);[[-1.2,-.6],[1.2,-.6],[-1.2,.6],[1.2,.6]].forEach(q=>B.box(DARK,36.6+q[0],0,16+q[1],.07,.72,.07,0));blk(35.2,15.2,38,16.8);
spot('pingpong',34.75,16,H,'pong');spot('pingpong',38.45,16,-H,'pong');
B.box('#5b3b26',31.4,.5,17.2,1,.08,1,.02);B.box('#d9b27a',31.4,.581,17.2,.86,.01,.86,0);B.cyl('#c65b46',31.4,.59,17.2,.05,.015);[[.15,.1],[-.1,.17],[.05,-.2],[-.2,-.08]].forEach((q,k)=>B.cyl(k%2?'#1d1f25':'#f6efe0',31.4+q[0],.59,17.2+q[1],.035,.015));B.box(DARK,31.4,0,17.2,.6,.5,.6,.02);blk(30.9,16.7,31.9,17.7);
[[0,-.95,0],[0,.95,PI],[-.95,0,H],[.95,0,-H]].forEach(q=>{stool(31.4+q[0],17.2+q[1],'#c65b46',.42);blk(31.2+q[0],17+q[1],31.6+q[0],17.4+q[1]);spot('karom',31.4+q[0],17.2+q[1],q[2],'karom',{h:.42})});plant(39.3,18,1.2);
// ---- Surau: sejadah depan untuk duduk berdoa, belakang dua barisan mengaji berdepan dengan rehal
function surau(x0,kind,c,c2){for(let k=0;k<4;k++){const x=x0+1.55,z=21.95+k*1.1;B.box(c,x,.01,z,1.35,.02,.72,.01);B.box(c2,x,.02,z,1.2,.02,.56,.01);B.box(c,x-.1,.03,z,.85,.02,.34,.01);spot(kind,x+.2,z,-H,'doa');
    for(const s of[-1,1]){const cx=x0+4.25+s*1.15,rx=x0+4.25+s*.42;B.cyl(c2,cx,.003,z,.42,.028,.41,{},28);spot(kind,cx,z,s*-H,'ngaji',{h:.05});
      B.at(rx,0,z,s*H,b=>{for(const q of[-1,1]){b.box('#8a5a34',0,.02,0,.3,.34,.03,.01,{rx:q*.62});b.box('#f8f2e2',0,.3,q*.075,.27,.025,.17,.008,{rx:q*-.42})}b.box('#2f6b55',0,.275,0,.29,.02,.3,.008)})}}
  B.box('#5b3b26',x0+.4,0,25.9,.4,1.1,1.3,.03);[0,1,2,3].forEach(k=>B.box(['#2f6b55','#8a3b3b','#e2aa45','#33518a'][k],x0+.5,.72,25.45+k*.28,.3,.3,.14,.02));blk(x0+.15,25.2,x0+.7,26.6);
  B.box('#cfd8d8',x0+4.7,0,26.55,2.3,.5,.55,.04);[-.7,0,.7].forEach(q=>{B.cyl('#8a8f9c',x0+4.7+q,.5,26.7,.03,.35);B.box('#8a8f9c',x0+4.7+q,.8,26.6,.05,.05,.25,.01)});blk(x0+3.6,26.3,x0+5.8,26.9)}
surau(0,'suraum','#2f6b55','#e2c98a');surau(6.5,'surauf','#7b4a63','#ecd3c0');
B.box('#e2aa45',.12,1.5,23.7,.06,.62,1.5,.02);B.box('#17382d',.14,1.54,23.7,.06,.54,1.4,.02);
// ---- Lobi
wall(15,20.5,22,20.5,2.9,{c:'#1d1f25',cap:GOLD});
B.box('#26282f',18.5,0,22.35,3,1.02,.6,.05);B.box(GOLD,18.5,1.02,22.35,3.15,.06,.75,.02);B.box(GOLD,18.5,.5,22.66,2.7,.04,.03,0);blk(16.9,21.9,20.1,22.75);DESK.guard=spot('desk',18.5,21.4,0,'stand',{id:'guard'});B.box('#16181c',19.4,1.08,22.35,.5,.35,.05,.02);plant(15.4,21.2,1.3);plant(21.7,21.2,1.3);
sofa(13.8,24.4,H,2.2,'#3a3d47','lobi',2);B.cyl(WOOD,15.1,.35,24.4,.35,.05);B.cyl(DARK,15.1,0,24.4,.06,.35);blk(14.8,24.1,15.4,24.7);
B.cyl('#2a2c33',22.5,0,24.6,2.15,.12,2.1,{},40);B.cyl(GOLD,22.5,.02,24.6,2.19,.05,2.19,{},40);blk(20.5,22.8,24.6,26.6);
spot('kereta',20.1,24.6,H,'stand');spot('kereta',21.4,22.5,.5,'talk');
// ---- Tandas
[25.6,28.1].forEach((x,k)=>{B.box('#e8dfce',x+.7,0,26.5,1.7,.8,.5,.04);B.cyl('#cfd8d8',x+.35,.8,26.5,.17,.06,.2);B.cyl('#cfd8d8',x+1.05,.8,26.5,.17,.06,.2);blk(x-.1,26.2,x+1.6,26.8);[0,1].forEach(j=>spot(k?'tandasf':'tandasm',x+.35+j*.7,25.95,0,'wash'));
  B.box(k?'#a76a86':'#5b7fa6',x+.7,0,22.9,.06,1.3,1.5,.01)});
// ---- Smoking dan Vaping, satu bilik bertutup dengan kerusi
[[32.6,23.9,'#8a5a3c'],[37.4,23.9,'#5f5384']].forEach(([x,z,c])=>{B.cyl('#4a301f',x,.36,z,.62,.07,.62,{},24);B.cyl(DARK,x,0,z,.07,.36);B.cyl(DARK,x,0,z,.32,.04);B.cyl('#8a8f9c',x+.12,.43,z,.12,.05,.14);B.cyl('#f6efe0',x-.2,.43,z+.2,.055,.11);blk(x-.5,z-.5,x+.5,z+.5);
  [[0,-1.3,0],[0,1.3,PI],[-1.35,0,H],[1.35,0,-H]].forEach(q=>sofa(x+q[0],z+q[1],q[2],1.05,c,'smoke',1))});
SPOTS.smoke.forEach(s=>s.pose='smoke');
sofa(35,25.6,PI,2.7,'#4a4d57','smoke',3);SPOTS.smoke.forEach(s=>s.pose='smoke');
for(let i=0;i<6;i++){spot('meetb',11.95,2.2+i*1.05,H,'stand');spot('meetb',17.25,2.6+i*1.05,-H,'stand')}
[[33.6,13.2,-2.2],[34.1,14.6,1.2],[34.9,14.5,.6],[36.6,14.5,0],[38.2,14.5,-.5],[36,17.5,PI],[37.3,17.5,PI],[33.4,16.4,-1.9],[33.2,18,-1.5],[29.9,16,.7],[34.6,17.6,2]].forEach(q=>spot('tonton',q[0],q[1],q[2],'sorak'));
for(const q of[33.3,36.7])B.box(CAP,q,2.04,23.75,.08,.06,6.5,0);G.box('#cfe6ee',35,2.05,23.75,9.9,.03,6.4,0);
for(const x of[31.2,38.8]){B.box('#8a8f9c',x,2,21.1,1,.16,.7,.04);B.cyl('#5b5f6b',x,2.16,21.1,.27,.05)}
B.box('#8a8f9c',33.4,0,26.5,.4,.75,.4,.04);B.box('#26282f',33.4,.75,26.5,.3,.03,.3,.01);blk(33.1,26.25,33.7,26.8);plant(30.6,26.4,.9);plant(39.4,26.4,.9);
// ---- Koridor
[[14.4,10.2],[24,10.2],[34,10.2],[20.5,19.5],[27.2,19.5],[39.3,10.2],[.7,10.2]].forEach(q=>plant(q[0],q[1],.95));
B.box('#26282f',.5,0,19.5,.5,.9,.9,.04);B.box(GOLD,.5,.9,19.5,.3,.3,.3,.04);blk(.2,19,.8,20);
// ---- Luar
function car(b,c,o={}){b.box(c,0,.28,0,3.9,.5,1.62,.2);b.put(rbox(2.15,.5,1.4,.2),'#1a2028',-.2,.98,0);b.box(c,-.25,1.17,0,1.6,.1,1.28,.05);b.box(c,.72,.72,0,.1,.5,1.3,.03,{rz:.7});b.box(c,-1.2,.72,0,.1,.5,1.3,.03,{rz:-.6});b.box(c,-.2,.75,0,.09,.5,1.43,.02);
  for(const x of[-1.22,1.25])for(const z of[-.74,.74]){b.put(new THREE.CylinderGeometry(.33,.33,.22,18),'#111216',x,.33,z,{rx:H});b.put(new THREE.CylinderGeometry(.2,.2,.235,10),o.rim||'#b9bdc7',x,.33,z,{rx:H})}
  for(const z of[-.55,.55]){b.box('#fff3d0',1.9,.56,z,.12,.13,.36,.04);b.box('#d0392f',-1.91,.58,z,.1,.13,.36,.04)}b.box('#16181c',1.93,.36,0,.08,.13,1,.03);b.box('#f6efe0',1.98,.42,0,.02,.1,.42,0);b.box('#f6efe0',-1.96,.42,0,.02,.1,.42,0);
  if(o.stripe){b.box(GOLD,0,.5,.815,3,.05,.02,0);b.box(GOLD,0,.5,-.815,3,.05,.02,0)}}
const SHOW=new Builder();car(SHOW,'#b9322b');
B.box('#4b4e57',20,-.28,30.6,43,.2,7.4,.1);B.box('#9a917f',20,-.2,28,43,.16,1.9,.02);B.box('#3a2e1f',20,-.3,13.6,43,.24,28.6,.1);B.box('#2a2c33',20,-.1,DZ/2,W+.4,.09,DZ+.4,.02);
B.box('#26282f',18.75,-.03,27.9,2.8,.04,1.3,.01);B.box(GOLD,17.45,0,27.15,.14,2.6,.2,.02);B.box(GOLD,20.05,0,27.15,.14,2.6,.2,.02);B.box('#1d1f25',18.75,2.45,27.15,3.1,.55,.24,.04);
for(let k=0;k<10;k++){const x=2+k*3;if(x>15&&x<23)continue;B.box('#d8d0be',x,-.09,31.6,.08,.02,4.6,0)}
[[3.5,'#17181c',{stripe:1}],[9.5,'#d9dce2'],[27.5,'#33518a'],[24.5,'#8a8f9c']].forEach(q=>{B.at(q[0],-.08,31.6,-H,b=>car(b,q[1],q[2]));blk(q[0]-1,29.5,q[0]+1,33.7)});
[[1,28.1],[7,28.1],[13,28.1],[23.5,28.1],[31,28.1],[38,28.1]].forEach(([x,z],i)=>{B.cyl('#6b4a30',x,-.1,z,.1,1.3,.07);B.sph('#3f7a4c',x,1.7,z,.75);B.sph('#5a9a5c',x+.25,2.05,z+.15,.5);blk(x-.2,z-.2,x+.2,z+.2)});
blk(0,34,40,34);

// ---- lantai dicat
function paintFloor(logo){const k=Math.min(52,Math.floor(4096/W)),c=document.createElement('canvas');c.width=W*k;c.height=DZ*k;const g=c.getContext('2d');g.scale(k,k);let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const hs=(h,d)=>'#'+_c.set(h).offsetHSL(0,0,d).getHexString();
  const plank=(x0,z0,x1,z1,h,w=.28)=>{g.save();g.beginPath();g.rect(x0,z0,x1-x0,z1-z0);g.clip();for(let z=z0;z<z1;z+=w){let x=x0-rnd()*2;while(x<x1){const l=1.5+rnd()*1.3;g.fillStyle=hs(h,(rnd()-.5)*.055);g.fillRect(x,z,l,w);g.fillStyle='#0002';g.fillRect(x,z,l,.018);g.fillRect(x,z,.018,w);x+=l}}g.restore()};
  const tile=(x0,z0,x1,z1,h,s,h2)=>{for(let x=x0,i=0;x<x1-.01;x+=s,i++)for(let z=z0,j=0;z<z1-.01;z+=s,j++){g.fillStyle=hs(h2&&(i+j)%2?h2:h,(rnd()-.5)*.02);g.fillRect(x,z,Math.min(s,x1-x),Math.min(s,z1-z));g.fillStyle='#0000001c';g.fillRect(x,z,Math.min(s,x1-x),.02);g.fillRect(x,z,.02,Math.min(s,z1-z))}};
  const rug=(x0,z0,x1,z1,h)=>{g.fillStyle=h;g.fillRect(x0,z0,x1-x0,z1-z0);for(let i=0;i<(x1-x0)*(z1-z0)*40;i++){g.fillStyle=rnd()>.5?'#ffffff0e':'#00000014';g.fillRect(x0+rnd()*(x1-x0),z0+rnd()*(z1-z0),.06,.03)}};
  tile(0,0,W,DZ,'#a99c86',1);plank(0,0,7,9,'#6b4630');plank(7,0,11,9,'#a87b50');rug(11,0,18,9,'#4d5160');plank(18,0,29,9,'#b98d5f');rug(29,0,33,9,'#6c5148');plank(33,0,40,9,'#a39684',.4);
  plank(0,11.5,13,18.5,'#b98d5f');tile(15,11.5,21,18.5,'#d5c6aa',.5,'#8d9a86');plank(21,11.5,29,18.5,'#96653f');rug(29,11.5,40,18.5,'#45607a');
  rug(0,20.5,6.5,27,'#3f7f68');rug(6.5,20.5,13,27,'#95607a');tile(13,20.5,25,27,'#2b2d34',1.2);tile(25,20.5,30,27,'#b9cdd2',.5,'#a7bec5');tile(30,20.5,40,27,'#7d7570',1);
  g.strokeStyle='#e2aa45';g.lineWidth=.07;g.strokeRect(13.35,20.95,11.3,5.75);g.beginPath();g.moveTo(0,9.35);g.lineTo(W,9.35);g.moveTo(0,20.1);g.lineTo(W,20.1);g.globalAlpha=.5;g.stroke();g.globalAlpha=1;
  // bayang lembut bawah perabot dan dinding
  g.save();g.shadowColor='#000000a8';g.shadowBlur=.42*k;g.fillStyle='#000';blocks.forEach(b=>{if(b[1]>DZ)return;const x=b[4]?(b[0]+b[2])/2-(b[2]-b[0]<.7?.08:(b[2]-b[0])/2):b[0],w=b[4]&&b[2]-b[0]<.7?.16:b[2]-b[0],z=b[4]?(b[1]+b[3])/2-(b[3]-b[1]<.7?.08:(b[3]-b[1])/2):b[1],h=b[4]&&b[3]-b[1]<.7?.16:b[3]-b[1];g.shadowOffsetX=1e4;g.fillRect(x-1e4/k,z,w,h)});g.restore();
  if(logo){g.globalAlpha=.95;g.drawImage(logo,16.2,23.1,4.05,2.73);g.globalAlpha=1}
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}

// ---- skrin komputer (satu gambar, 12 petak)
const atlas=document.createElement('canvas');atlas.width=1024;atlas.height=480;const ax=atlas.getContext('2d');
function paintScreens(t){const T=(i,f)=>{ax.save();ax.translate((i%4)*256,Math.floor(i/4)*160);ax.beginPath();ax.rect(0,0,256,160);ax.clip();f(ax);ax.restore()},R=(g,c,x,y,w,h)=>{g.fillStyle=c;g.fillRect(x,y,w,h)},X=(g,s,x,y,z,c='#fff',a='left')=>{g.fillStyle=c;g.font=`700 ${z}px Montserrat,sans-serif`;g.textAlign=a;g.fillText(s,x,y)};
  T(0,g=>{R(g,'#1b1d26',0,0,256,160);R(g,'#0c0d12',78,8,100,88);R(g,'#e2aa45',92,58+Math.sin(t)*6,72,16);R(g,'#c33',104,30,48,20);for(let r=0;r<3;r++)for(let k=0;k<5;k++)R(g,['#4fb7d6','#e2aa45','#8e6bc4'][r],8+k*50-((t*6+r*13)%50),106+r*17,44-r*6,13);R(g,'#fff',128,102,2,54)});
  T(1,g=>{R(g,'#14151a',0,0,256,160);for(let k=0;k<32;k++){const h=12+Math.abs(Math.sin(k*.7+t*2.4)*Math.cos(k*.23+t))*90;R(g,k%2?'#f0ead8':'#e2aa45',8+k*7.6,80-h/2,4.6,h)}});
  T(2,g=>{R(g,'#ece6f7',0,0,256,160);R(g,'#8e6bc4',0,0,40,160);R(g,'#16181c',84,12,110,136);R(g,'#e2aa45',96,24,86,10);R(g,'#c33',104,60+Math.sin(t*.8)*4,70,34);X(g,'SALAM',139,132,20,'#fff','center')});
  T(3,g=>{R(g,'#10182a',0,0,256,160);for(let k=0;k<8;k++){const h=20+k*9+Math.sin(t*.7+k)*8;R(g,k==7?'#e2aa45':'#6fa8ff',16+k*29,146-h,19,h)}g.strokeStyle='#5fd0c5';g.lineWidth=4;g.beginPath();for(let k=0;k<8;k++)g.lineTo(25+k*29,96-k*8+Math.cos(t*.7+k*1.4)*8);g.stroke()});
  T(4,g=>{R(g,'#1d1520',0,0,256,160);for(let k=0;k<4;k++){R(g,['#ef6f56','#5fd0c5','#e2aa45','#8e6bc4'][k],12+k*61,14,50,88);R(g,'#ffffffcc',12+k*61,110,50*((t*.12+k*.27)%1),8);R(g,'#ffffff55',12+k*61,126,36,8)}});
  T(5,g=>{R(g,'#16181c',0,0,256,160);R(g,'#e2aa45',98,14,60,24);[28,98,168].forEach((x,k)=>{R(g,'#f6efe0',x,66,60,20);R(g,['#4fb7d6','#8fc46a','#c65b46'][k],x,104,60,14);R(g,'#5b5f6b',x,126,60*(.4+.6*Math.abs(Math.sin(t*.3+k))),14);R(g,'#e2aa45',x+29,50,3,16)});R(g,'#e2aa45',57,50,143,3);R(g,'#e2aa45',126,38,3,12)});
  T(6,g=>{R(g,'#f4f7f4',0,0,256,160);R(g,'#3f8f6b',0,0,256,20);for(let r=0;r<7;r++)for(let k=0;k<5;k++){R(g,(Math.floor(t*.8)%7===r)?'#cdebd9':'#fff',4+k*50,25+r*19,47,16);R(g,k==4?['#8fc46a','#e2aa45','#ef6f56'][r%3]:'#aab4ae',9+k*50,31+r*19,k==4?34:20+((r*7+k*11)%18),5)}});
  T(7,g=>{R(g,'#fff',0,0,256,160);R(g,'#4b6fd0',0,0,256,26);for(let r=0;r<4;r++)for(let k=0;k<7;k++){R(g,'#e9edf6',6+k*35,32+r*32,32,28);if((r*7+k*3)%4==0)R(g,['#f2c14e','#5fa777','#ef6f56'][(r+k)%3],9+k*35,44+r*32,26,10)}});
  T(8,g=>{R(g,'#26282f',0,0,256,160);R(g,'#16181c',72,6,112,148);R(g,'#e2aa45',84,18,88,12);X(g,'LOAN LULUS',128,60,15,'#fff','center');R(g,'#c33',92,86,72,30);R(g,'#111',98,112,14,12);R(g,'#111',144,112,14,12);R(g,'#e2aa45',84,136,88*((t*.15)%1),6)});
  T(9,g=>{R(g,'#f6f3ea',0,0,256,160);for(let k=0;k<8;k++){const x=14+(k%4)*60,y=18+Math.floor(k/4)*70;R(g,'#d9a13a',x,y,22,8);R(g,'#f2c14e',x,y+6,46,34);R(g,'#8a8678',x+4,y+46,36,5)}});
  T(10,g=>{const o=(t*60)%80;R(g,'#7ec4e8',0,0,256,70);R(g,'#5a9a5c',0,70,256,90);g.fillStyle='#4a4d57';g.beginPath();g.moveTo(112,70);g.lineTo(144,70);g.lineTo(236,160);g.lineTo(20,160);g.fill();for(let k=0;k<4;k++){const y=((k*24+o)%92);R(g,'#fff',126-y*.03,70+y,3+y*.06,6+y*.1)}const cx=128+Math.sin(t*1.3)*30;R(g,'#c33',cx-22,118,44,24);R(g,'#1a2028',cx-15,108,30,12);R(g,'#ffe08a',cx-20,130,8,5);R(g,'#ffe08a',cx+12,130,8,5)});
  T(11,g=>{R(g,'#fff',0,0,256,160);R(g,'#b7463f',0,0,50,160);for(let k=0;k<7;k++){R(g,k==Math.floor(t*.5)%7?'#f7dcd9':'#f1f1f1',56,6+k*22,194,18);R(g,'#8a8f9c',62,12+k*22,40,6);R(g,'#c3c7d0',110,12+k*22,90+((k*31)%40),6)}})}
