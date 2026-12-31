// Watak: badan, gerak, cari jalan (A*), dan keputusan nak buat apa.
const MAT=new THREE.MeshLambertMaterial({vertexColors:true});
const rnd=(a,b)=>a+Math.random()*(b-a),pick=a=>a[Math.floor(Math.random()*a.length)];
// ---- baju seragam: kemeja (FINAL-1-Design-Kemeja) dan sublimation (BS24600, Pilihan Aku). Corak dilukis sekali, dikongsi semua watak
const UNI={v:''},UW=1536,UH=760,UC={},UMAT={},uCan=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c},uTex=c=>{const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t};
for(const d of['kemeja','sublim'])for(const l of['','L']){const c=UC[d+l]=uCan(UW,UH);UMAT[d+l]=new THREE.MeshLambertMaterial({map:uTex(c)})}
const NC=uCan(1024,448),NMAT=new THREE.MeshLambertMaterial({map:uTex(NC),transparent:true,depthWrite:false}),nick=p=>p.id==='nabil'?'Nabil Ahnaf':(p.name.match(/\((.+)\)/)||[,p.name])[1];
const _sg={};function shellG(m){const k=m?1:0;if(_sg[k])return _sg[k];const g=new THREE.CylinderGeometry((m?.215:.19)+.016,(m?.18:.2)+.045,.58,28,3,true,PI,PI*2);g.translate(0,.18,0);g.scale(1,1,.8);return _sg[k]=g}
// jalur nama melengkung ikut dada. side 1 = kanan bila dilihat dari depan
function nameG(i,side,y,m){const N=6,g=new THREE.BufferGeometry(),P=[],U=[],I=[],Q=[],k=(.47-y)/.58,r=((m?.231:.206)*(1-k)+(m?.225:.245)*k)+.004,u0=(i%3)/3,v1=1-Math.floor(i/3)/8;for(let a=0;a<=N;a++){const t=side*.6+(a/N-.5)*.92,x=Math.sin(t),z=Math.cos(t);for(const h of[0,1]){P.push(x*r,y+(h-.5)*.054,z*r*.8);Q.push(x,0,z);U.push(u0+a/N/3,v1-(1-h)/8)}if(a<N){const o=a*2;I.push(o,o+2,o+1,o+1,o+2,o+3)}}
  const f=(a,n)=>new THREE.Float32BufferAttribute(a,n);g.setAttribute('position',f(P,3));g.setAttribute('normal',f(Q,3));g.setAttribute('uv',f(U,2));g.setIndex(I);return g}
function paintUniform(logo,back){const X=u=>u*UW,Y=y=>(.47-y)*1310,M=1172;
  for(const d of['kemeja','sublim'])for(const low of['','L']){const g=UC[d+low].getContext('2d'),ch=low?.175:.285,img=(im,s,u,y,w,h)=>{const W=w*M,H2=h*1310;im&&g.drawImage(im,...s,X(u)-W/2,Y(y)-H2/2,W,H2)},R=(c,u,y,w,h)=>{g.fillStyle=c;g.fillRect(X(u)-w*M/2,Y(y),w*M,h*1310)},poly=(c,q)=>{g.fillStyle=c;g.beginPath();q.forEach(([u,y])=>g.lineTo(X(u),Y(y)));g.fill()},line=(c,w,q)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.beginPath();q.forEach(([u,y])=>g.lineTo(X(u),Y(y)));g.stroke()};
    const full=[0,0,logo.naturalWidth,logo.naturalHeight*.9];
    if(d==='kemeja'){const yk=low?.085:.265;g.fillStyle='#34353b';g.fillRect(0,0,UW,UH);for(const o of[0,1]){poly('#1c1d21',[[o-.24,.47],[o+.24,.47],[o+.24,yk+.012],[o,yk-.004],[o-.24,yk+.012]]);line('#e2aa45',9,[[o-.23,yk+.012],[o,yk-.004],[o+.23,yk+.012]]);
        const a=logo.naturalHeight;g.drawImage(logo,logo.naturalWidth*.05,a*.6,logo.naturalWidth*.9,a*.4,X(o)-.15*M,Y(yk+.135),.32*M,.096*1310)}
      for(const s of[-1,1]){poly('#1c1d21',[[.5+s*.05,.47],[.5+s*.25,.47],[.5+s*.25,.36],[.5+s*.21,.37]]);line('#e2aa45',9,[[.5+s*.055,.465],[.5+s*.215,.37]])}
      R('#292a2f',.5,.47,.05,.6);for(let k=0;k<5;k++){g.fillStyle='#777a84';g.beginPath();g.arc(X(.5),Y(.37-k*.1),9,0,7);g.fill()}
      img(logo,full,.41,ch,.14,.09);g.strokeStyle='#50525b';g.lineWidth=4;g.strokeRect(X(.6)-.045*M,Y(ch-.03),.09*M,.1*1310)}
    else{g.fillStyle='#191a1e';g.fillRect(0,0,UW,UH);g.strokeStyle='#3c3e4499';for(const c of[.5,0,1])for(const s of[-1,1])for(let k=0;k<4;k++){g.lineWidth=16-k*2;g.beginPath();g.moveTo(X(c+s*(.07+k*.045)),0);g.bezierCurveTo(X(c+s*(.2+k*.02)),Y(.4),X(c+s*(.03+k*.03)),Y(.3),X(c+s*(.12+k*.02)),Y(.16-k*.02));g.stroke()}
      for(const u of[.25,.75]){poly('#e2aa45',[[u-.02,.31],[u+.02,.31],[u+.045,.2],[u+.05,.07],[u-.05,.07],[u-.045,.2]]);poly('#4a4c52',[[u-.05,.075],[u+.05,.075],[u+.075,-.12],[u-.075,-.12]])}
      line('#0b0c0e',7,[[.5,.47],[.5,.34]]);for(const y of[.44,.39]){g.fillStyle='#777a84';g.beginPath();g.arc(X(.5),Y(y),7,0,7);g.fill()}
      img(logo,full,.59,ch,.14,.09);for(const o of[0,1])img(back,[0,0,back.naturalWidth,back.naturalHeight],o,low?.13:.29,low?.24:.29,low?.2:.243)}
    UMAT[d+low].map.needsUpdate=true}
  const g=NC.getContext('2d');g.fillStyle='#fff';g.textAlign='center';g.textBaseline='middle';g.clearRect(0,0,1024,448);PEOPLE.forEach((p,i)=>{g.font='700 46px Montserrat,sans-serif';g.fillText(nick(p),(i%3+.5)*1024/3,(Math.floor(i/3)+.5)*56,320)});NMAT.map.needsUpdate=true}
function makeBody(p){const geo=f=>{const b=new Builder();f(b);return b.geo()},part=f=>new THREE.Mesh(geo(f),MAT);const tud=p.hair==='tudung',m=p.g==='m';
  const torsoG=fit=>geo(b=>{const top=fit==='vest'?'#f3ecdd':fit==='kemeja'||fit==='sublim'?'#1c1d21':p.top;b.put(new THREE.CylinderGeometry(m?.215:.19,m?.18:.2,.5,18),top,0,.25,0,{sz:.76});b.sph(top,0,.47,0,m?.2:.18,{sy:.45,sz:.76});b.cyl(p.skin,0,.46,0,.075,.14);
    if(!tud&&!/kemeja|sublim/.test(fit||''))b.cyl(fit?'#f3ecdd':p.trim,0,.5,0,.115,.055,.1);if(fit)garment(b,fit,m);else{b.box(p.trim,0,.2,m?.158:.146,.035,.26,.02,.005);b.cyl(p.suit?GOLD:'#121317',0,-.01,0,m?.184:.204,.05,m?.184:.204,{sz:.77});
    if(p.suit){b.box('#f6efe0',0,.27,.15,.15,.22,.025,.01);b.box(GOLD,0,.2,.168,.045,.27,.02,.01)}else b.box(GOLD,-.1,.33,.148,.06,.04,.015,.005)}
    if(tud){b.put(new THREE.CylinderGeometry(.17,.285,.24,20),p.hc,0,.46,.01,{sz:.84});b.put(new THREE.SphereGeometry(.15,12,10),p.hc,0,.37,.12,{sx:1.1,sy:1.05,sz:.75})}
    if(p.hair==='long')b.box(p.hc,0,.34,-.17,.4,.32,.13,.06)}),torso=new THREE.Mesh(torsoG(),MAT);
  const head=part(b=>{b.put(new THREE.SphereGeometry(.29,36,26),p.skin,0,0,0,{sy:.98});for(const s of[-1,1]){b.sph('#17130f',s*.1,.0,.262,.036,{sy:1.25,sz:.6});b.sph('#ffffff',s*.1+.012,.018,.284,.011);b.box(tud?'#3a2a20':p.hair==='cap'?'#17130f':p.hc,s*.1,.075,.264,.085,.018,.02,.008,{rz:s*-.12});b.sph('#e58f78',s*.17,-.075,.215,.035,{sz:.4});if(!tud)b.sph(p.skin,s*.285,-.01,0,.055)}
    b.box('#8a3f35',0,-.115,.258,.075,.02,.02,.008);b.sph(p.skin,0,-.045,.285,.026);
    if(tud){b.put(new THREE.SphereGeometry(.336,36,26),p.hc,0,.012,-.072);b.put(new THREE.TorusGeometry(.238,.036,10,30),new THREE.Color(p.hc).offsetHSL(0,0,-.07),0,.005,.165)}
    else{const cap=(r,rx,th=1.55)=>b.put(new THREE.SphereGeometry(r,20,12,0,PI*2,0,th),p.hc,0,.015,-.012,{rx});
      if(p.hair==='short'){cap(.312,-.42);b.box(p.hc,.04,.2,.17,.34,.1,.14,.05,{rz:-.12})}
      if(p.hair==='curly'){cap(.305,-.42);for(let i=0;i<13;i++){const a=i*2.4,y=.1+.2*(i/13),r=Math.sqrt(Math.max(.01,.1-y*y))*1;b.sph(p.hc,Math.cos(a)*r,y,Math.sin(a)*r*.9-.05,.095)}}
      if(p.hair==='songkok'){cap(.302,-.5);b.cyl('#141418',0,.13,-.02,.285,.2,.262)}
      if(p.hair==='cap'){cap(.3,-.6);b.cyl(p.hc,0,.11,-.01,.3,.15,.27);b.box('#11182a',0,.11,.28,.34,.03,.2,.015);b.box(GOLD,0,.16,.285,.08,.07,.02,.01)}
      if(p.hair==='long'){cap(.318,-.5,1.75);b.box(p.hc,0,-.32,-.19,.5,.46,.2,.09);for(const s of[-1,1])b.box(p.hc,s*.27,-.25,-.02,.09,.36,.2,.04)}
      if(p.hair==='bun'){cap(.314,-.48,1.7);b.sph(p.hc,0,.26,-.2,.14)}
      if(p.hair==='pony'){cap(.314,-.48,1.7);b.sph(p.hc,0,.1,-.33,.1);b.put(new THREE.SphereGeometry(.11,12,10),p.hc,0,-.1,-.39,{sy:2,rx:.2});b.sph(GOLD,0,.1,-.29,.06)}}
    if(p.glasses){for(const s of[-1,1])b.put(new THREE.TorusGeometry(.066,.012,6,18),'#111',s*.1,0,.288);b.box('#111',0,-.006,.294,.07,.014,.01,0)}
    if(p.headset){b.put(new THREE.TorusGeometry(.325,.026,8,20,PI),'#111318',0,.0,-.02);for(const s of[-1,1])b.cyl(p.trim,s*.32,-.045,-.02,.085,.07,.085,{rz:H})}});
  const armG=(s,fit,long)=>geo(b=>{if(fit==='kemeja'||fit==='sublim'){const k=fit==='kemeja',c=k?'#34353b':'#222429',at=(y,r,h,col,r2=r)=>b.cyl(col,s*(.02+(-.02-y)*.05),y,0,r,h,r2,{rz:s*.07});b.put(new THREE.CapsuleGeometry(.055,.27,4,10),long?'#0e0f12':p.skin,s*.02,-.16,0,{rz:s*.07});b.sph(k?'#1c1d21':c,s*.004,-.01,0,.073);at(-.2,.082,.19,c,.071);
      if(!k){at(-.186,.0845,.02,'#f3ecdd');at(-.208,.0855,.024,GOLD)}b.sph(p.skin,s*.04,-.375,0,.063);return}
    b.put(new THREE.CapsuleGeometry(.062,.27,4,10),fit==='vest'?'#f3ecdd':fit?'#15161a':p.top,s*.02,-.16,0,{rz:s*.07});b.cyl(fit?GOLD:p.trim,s*.035,-.32,0,.066,.03);b.sph(p.skin,s*.04,-.375,0,.063)});
  const thigh=()=>part(b=>{b.put(new THREE.CapsuleGeometry(.092,.17,4,10),p.pants,0,-.13,0)}),shin=()=>part(b=>{b.put(new THREE.CapsuleGeometry(.08,.14,4,10),p.pants,0,-.09,0)});
  const feet=[],foot=k=>{const s=part(b=>b.box(p.suit?'#0f1013':'#e9e4da',0,-.275,.045,.145,.1,.26,.045)),f=part(b=>b.box(p.skin,0,-.27,.035,.105,.07,.21,.035));f.visible=false;k.add(s,f);feet.push([s,f])};
  const g=new THREE.Group(),hip=new THREE.Group(),up=new THREE.Group();g.add(hip);hip.add(up);up.add(torso,head);head.position.y=.8;
  const aL=new THREE.Mesh(armG(1),MAT),aR=new THREE.Mesh(armG(-1),MAT);aL.position.set(.235,.43,0);aR.position.set(-.235,.43,0);up.add(aL,aR);const L=[1,-1].map(s=>{const t=thigh(),k=shin();t.position.set(s*.1,0,0);k.position.y=-.27;t.add(k);foot(k);hip.add(t);return[t,k]});
  const cup=part(b=>{b.cyl('#f6efe0',0,-.06,0,.055,.12);b.cyl('#6b3f24',0,.05,0,.047,.012)}),stick=part(b=>b.put(new THREE.CylinderGeometry(.013,.013,.16,6),'#f6efe0',0,0,.08,{rx:H})),pod=part(b=>b.box('#8e6bc4',0,0,0,.05,.15,.05,.02)),bat=part(b=>{b.cyl('#c65b46',0,-.18,0,.12,.025,.12,{rx:H});b.box(WOOD,0,-.09,0,.035,.12,.035,.01)}),pad=part(b=>b.box('#16181c',.24,0,.03,.26,.05,.14,.025));
  [cup,stick,pod,bat,pad].forEach(q=>{q.position.set(-.04,-.41,.05);q.visible=false;aR.add(q)});
  // perempuan free hair pakai tudung bila masuk surau
  let tel=null;if(p.g==='f'&&!tud){const q=makeBody({...p,of:p,hair:'tudung',hc:'#e6d3b8',headset:0}),qt=q.torso;q.head.position.y=.8;q.head.visible=qt.visible=false;up.add(q.head,qt);tel=v=>{if(tel.v===v)return;tel.v=v;q.head.visible=qt.visible=v;head.visible=torso.visible=!v;tel.arms()};tel.head=q.head;tel.wear=q.wear}
  const bare=v=>{if(bare.v===v)return;bare.v=v;feet.forEach(([s,f])=>{s.visible=!v;f.visible=v})};
  // vest atau kot untuk bergambar; wear(null) pulang ke baju biasa
  const kit={'':torso.geometry},akit={'':[aL.geometry,aR.geometry]},low=tud||p.hair==='long'?'L':'',shell=new THREE.Mesh(shellG(m),UMAT['kemeja'+low]),name=new THREE.Mesh(undefined,NMAT);shell.visible=name.visible=false;torso.add(shell,name);const ni=PEOPLE.indexOf(p.of||p),ng={};
  const arms=()=>{const v=wear.v||'',l=/kemeja|sublim/.test(v)&&(tud||(tel&&tel.v))?'L':'',k=akit[v+l]||(akit[v+l]=[armG(1,v,l),armG(-1,v,l)]);[aL.geometry,aR.geometry]=k};
  const wear=v=>{v=v||'';if((wear.v||'')===v)return;wear.v=v;torso.geometry=kit[v]||(kit[v]=torsoG(v));const u=v==='kemeja'||v==='sublim';shell.visible=name.visible=u;if(u){shell.material=UMAT[v+low];name.geometry=ng[v]||(ng[v]=nameG(ni,v==='kemeja'?1:-1,low?.175:v==='kemeja'?.29:.285,m))}if(!p.of)arms();if(tel)tel.wear(v)};if(tel)tel.arms=arms;
  return{wear,g,hip,up,torso,head,aL,aR,L,tel,bare,props:{cup,stick,pod,bat,pad}}}
function makeCat(){const b=new Builder(),c='#d98a3a',l='#f3d6a8';b.box(c,0,.14,0,.2,.2,.46,.09);b.sph(c,0,.4,.25,.15);b.sph(l,0,.36,.37,.06);for(const s of[-1,1]){b.put(new THREE.ConeGeometry(.055,.11,4),c,s*.085,.54,.24);b.sph('#17130f',s*.055,.42,.385,.02);b.box(l,s*.065,0,.15,.06,.17,.07,.02);b.box(c,s*.065,0,-.15,.06,.17,.07,.02)}for(let k=0;k<3;k++)b.box('#a9612a',0,.3,-.13+k*.12,.21,.05,.04,.02);
  const g=new THREE.Group(),m=new THREE.Mesh(b.geo(),MAT),t=new Builder();t.put(new THREE.CapsuleGeometry(.035,.3,4,8),c,0,.17,0);const tail=new THREE.Mesh(t.geo(),MAT);tail.position.set(0,.28,-.21);tail.rotation.x=-.5;g.add(m,tail);return{g,m,tail}}

// ---- grid laluan
const NX=W*2,NZ=GZ*2,grid=new Uint8Array(NX*NZ),reach=new Uint8Array(NX*NZ);
const ci=(x,z)=>Math.floor(z*2)*NX+Math.floor(x*2),cx=i=>(i%NX)/2+.25,cz=i=>Math.floor(i/NX)/2+.25,inb=(x,z)=>x>=0&&z>=0&&x<W&&z<GZ;
for(let i=0;i<NX*NZ;i++){const x=cx(i),z=cz(i);if(blocks.some(b=>x>b[0]&&x<b[2]&&z>b[1]&&z<b[3]))grid[i]=1}
{const q=[ci(18.75,25.5)];reach[q[0]]=1;while(q.length){const i=q.pop(),x=i%NX;[[x>0,-1],[x<NX-1,1],[i>=NX,-NX],[i<NX*(NZ-1),NX]].forEach(([k,d])=>{if(k&&!grid[i+d]&&!reach[i+d]){reach[i+d]=1;q.push(i+d)}})}}
const roomAt=(x,z)=>ROOMS.findIndex(o=>x>o.r[0]&&x<o.r[2]&&z>o.r[1]&&z<o.r[3]);
function near(x,z,room=roomAt(x,z)){let b=-1,d=1e9;for(let i=0;i<NX*NZ;i++)if(reach[i]&&roomAt(cx(i),cz(i))===room){const e=(cx(i)-x)**2+(cz(i)-z)**2;if(e<d){d=e;b=i}}return{i:b,d:Math.sqrt(d)}}
const badSpots=[];for(const k in SPOTS)SPOTS[k].forEach(s=>{const n=near(s.x,s.z);s.ap=[cx(n.i),cz(n.i)];if(n.d>1.7)badSpots.push([k,s.x,s.z,n.d])});
function clear(a,b){const L=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.ceil(L/.12);for(let i=0;i<=n;i++){const x=a[0]+(b[0]-a[0])*i/n,z=a[1]+(b[1]-a[1])*i/n;if(!inb(x,z)||grid[ci(x,z)])return false}return true}
function route(a,b){const S=ci(a[0],a[1]),E=ci(b[0],b[1]);if(S===E||clear(a,b))return[b];const g=new Float32Array(NX*NZ).fill(1e9),f=new Int32Array(NX*NZ).fill(-1),done=new Uint8Array(NX*NZ),hp=[];
  const push=(i,k)=>{hp.push([k,i]);let c=hp.length-1;while(c){const p=(c-1)>>1;if(hp[p][0]<=hp[c][0])break;[hp[p],hp[c]]=[hp[c],hp[p]];c=p}},pop=()=>{const t=hp[0],l=hp.pop();if(hp.length){hp[0]=l;let c=0;for(;;){let m=c,q=2*c+1;if(q<hp.length&&hp[q][0]<hp[m][0])m=q;if(q+1<hp.length&&hp[q+1][0]<hp[m][0])m=q+1;if(m===c)break;[hp[m],hp[c]]=[hp[c],hp[m]];c=m}}return t[1]};
  const h=i=>Math.hypot(cx(i)-b[0],cz(i)-b[1])*2;g[S]=0;push(S,h(S));while(hp.length){const i=pop();if(i===E)break;if(done[i])continue;done[i]=1;const x=i%NX,z=(i/NX)|0;for(let dz=-1;dz<2;dz++)for(let dx=-1;dx<2;dx++){if(!dx&&!dz)continue;const X=x+dx,Z=z+dz;if(X<0||Z<0||X>=NX||Z>=NZ)continue;const j=Z*NX+X;if(grid[j]||(dx&&dz&&(grid[z*NX+X]||grid[Z*NX+x])))continue;const c=g[i]+(dx&&dz?1.414:1);if(c<g[j]){g[j]=c;f[j]=i;push(j,c+h(j))}}}
  if(f[E]<0)return[b];const P=[b];for(let i=f[E];i!==S&&i>=0;i=f[i])P.unshift([cx(i),cz(i)]);const O=[];let cur=a,k=0;while(k<P.length){let j=P.length-1;while(j>k&&!clear(cur,P[j]))j--;O.push(P[j]);cur=P[j];k=j+1}return O}

// ---- watak hidup
const world=new THREE.Group(),agents=[],PUFF=[];let now=0,mode='kerja';
const dayProto=PEOPLE.map(p=>{const b=makeBody(p),a={p,b,x:0,z:0,ry:0,st:'do',until:0,spot:null,path:null,now:'',ph:Math.random()*9,sp:rnd(1.9,2.4),last:'',c:{}};world.add(b.g);agents.push(a);return a});
const cat={p:{id:'oyen',name:'Oyen',role:'Kucing Office',dept:'Watak Tambahan',trim:'#d98a3a',say:['Meow','Mana Ikan','Tidur Dulu']},b:makeCat(),cat:1,x:16,z:19.5,ry:0,st:'do',until:3,now:'Tidur Tepi Koridor',ph:0,sp:1.3,c:{}};world.add(cat.b.g);agents.push(cat);
const ACT={kopi:'Minum Kopi Di Pantry',air:'Ambil Air Masak',tandasm:'Pergi Tandas',tandasf:'Pergi Tandas',smoke:'Lepak Di Smoking Dan Vaping Room',ps:'Main PS Dengan Geng',arked:'Main Arked',karom:'Main Karom',pingpong:'Main Ping Pong',meet:'Mesyuarat Marketing',present:'Bentang Hasil Kerja',makan:'Makan Tengah Hari',sofa:'Rehat Atas Sofa',bossofa:'Rehat Dalam Bilik',lobi:'Rehat Di Lobi',kereta:'Tengok Kereta Showroom',board:'Bincang Idea Di Papan',print:'Print Poster',rak:'Pilih Vest Dan Kot',gambar:'Bergambar Di Studio',alyatamu:'Jumpa Alya'};
const free=k=>(SPOTS[k]||[]).filter(s=>!s.who);
function leave(a){if(a.spot){a.spot.who=null;a.spot=null}}
function go(a,s,dur,txt){const from=a.spot&&a.st==='do'?a.spot.ap:null;leave(a);s.who=a;a.spot=s;a.dur=dur;a.now=txt||ACT[s.kind]||'';a.last=s.kind;a.mode=mode;a.path=route(from||[a.x,a.z],s.ap);if(from)a.path.unshift(from);a.st='walk'}
function tryGo(a,k,d0,d1,txt){const l=free(k);if(!l.length)return false;const s=pick(l);go(a,s,rnd(d0,d1),txt||(s.pose==='doa'?'Berdoa Di Surau':s.pose==='ngaji'?'Mengaji Di Surau':''));return true}
function toDesk(a,d0=20,d1=48){const s=a.p.desk&&DESK[a.p.desk];if(!s||(s.who&&s.who!==a))return false;const t='Di Meja: '+katanya(a.p);if(a.spot===s&&a.st==='do'){a.until=now+rnd(d0,d1);a.now=t;return true}go(a,s,rnd(d0,d1),t);return true}
const MEET=['nabil','hyper','eleven','canva','higgs','zernio','live','ads','windsor'];
function fun(a){const o=['ps','arked','karom','pingpong','karom','ps','pingpong','kopi','sofa'];if(a.p.smoke||a.p.vape)o.push('smoke','smoke');for(let i=0;i<8;i++){const k=pick(o);if(k!==a.last&&tryGo(a,k,14,26))return}tryGo(a,'lobi',10,20)||tryGo(a,'makan',10,18,'Lepak Di Ruang Makan')||(a.until=now+3)}
// aktiviti sama-sama yang Boss pilih
let group=null,baju='campur';const fitOf=a=>baju==='campur'||(!group&&baju==='biasa')?(agents.indexOf(a)%2?'vest':'kot'):baju,segak=a=>/vest|kot/.test(a.b.wear.v||'');
function interrupt(a,t=0){if(a.st==='gone'){a.until=now+t;return}if(a.st==='do'){a.until=now+t;return}a.path=[];leave(a);a.exit=0;a.st='do';if(grid[ci(a.x,a.z)]){const n=near(a.x,a.z);a.x=cx(n.i);a.z=cz(n.i)}a.until=now+t}
function startGroup(act,ids){endGroup(true);group={act,who:new Set(ids)};agents.forEach(a=>{if(group.who.has(a.p.id)){a.order=null;a.joined=0;interrupt(a,a.p.id==='nabil'?0:rnd(.1,1.6))}else if(a.spot&&a.st!=='gone'&&PEOPLE.some(p=>ids.includes(p.id)&&act.k(p).includes(a.spot.kind)))interrupt(a,0)})}
function endGroup(q){if(!group)return;const w=group.who;group=null;agents.forEach(a=>{if(w.has(a.p.id)&&!q)interrupt(a,rnd(0,3))})}
const arrived=()=>group?agents.filter(a=>group.who.has(a.p.id)&&a.joined&&a.st==='do').length:0;
function decide(a){if(group&&!a.cat&&group.who.has(a.p.id)){if(a.joined&&a.spot){a.until=now+30;return}
    if(a.spot&&a.spot.kind!=='gambar'&&group.act.k(a.p).includes(a.spot.kind)){a.joined=1;a.now=group.act.n+' Sama-Sama';a.until=now+30;return}
    if(group.act.id==='gambar'&&baju!=='biasa'&&!segak(a)){if(a.spot&&a.spot.kind==='rak')a.b.wear(fitOf(a));else{const l=free('rak');if(l.length){go(a,pick(l),1.1);return}}}
    for(const k of group.act.k(a.p)){const l=free(k).filter(s=>!s.boss||a.p.id==='nabil'||!group.who.has('nabil'));if(l.length){a.joined=1;const s=/^(gambar|meet|smoke)$/.test(k)?l[0]:pick(l);go(a,s,30,group.act.n+' Sama-Sama');return}}a.until=now+2;return}if(a.cat){for(let i=0;i<30;i++){const q=Math.floor(Math.random()*NX*54);if(reach[q]){leave(a);a.path=route([a.x,a.z],[cx(q),cz(q)]);a.st='walk';a.dur=rnd(5,14);a.now=pick(['Ronda Office','Cari Makanan','Tidur Tepi Koridor','Tengok Orang Kerja']);return}}return}
  const p=a.p,g=p.g,stay=p.id==='guard'||p.id==='pantry';
  if(a.order){const o=a.order;a.order=null;if(o==='kerja'&&toDesk(a))return;fun(a);return}
  // kerja sebenar yang baru berlaku: siapkan di meja, kemudian lapor pada Alya
  if(a.tugas&&a.tugas.length){const q=a.tugas.shift();if(q.meja){const s=DESK[p.desk];if(s&&(!s.who||s.who===a)){if(a.spot===s){a.until=now+q.d;a.now='Di Meja: '+q.x}else go(a,s,q.d,'Di Meja: '+q.x);return}}else{const l=(SPOTS.visit||[]).filter(s=>s.id===q.ke&&!s.who);if(l.length){go(a,l[0],q.d,'Lapor Pada Alya: '+q.x);return}}}
  const bz=KERJA[p.id]?KERJA[p.id].busy:-1;if(bz>1&&toDesk(a,25,45))return;
  if(pulang(a)){leave(a);a.path=route([a.x,a.z],[18.75+rnd(-.5,.5),28.2]).concat([[rnd(17,20),30.5]]);a.st='walk';a.exit=1;a.now='Balik Rumah';return}
  if(mode==='mesyuarat'){if(p.id==='alya'&&tryGo(a,'present',20,30))return;if(MEET.includes(p.id)&&tryGo(a,'meet',20,30))return}
  if(mode==='makan'&&p.id!=='pantry'){if(a.last!=='makan'&&tryGo(a,'makan',16,24))return;if(tryGo(a,pick(['kopi','air']),6,12))return;if((p.smoke||p.vape)&&tryGo(a,'smoke',8,14))return;if(tryGo(a,'makan',10,16))return}
  if(mode==='surau'){if(a.last!=='surau'+g&&Math.random()<.75&&tryGo(a,'surau'+g,22,34))return;if(Math.random()<.4){fun(a);return}if(a.last!=='desk'&&toDesk(a,10,18))return;if(tryGo(a,'kopi',8,14))return}
  if(mode==='rehat'&&!stay){if(p.id==='nabil'&&Math.random()<.5&&tryGo(a,'bossofa',12,20))return;fun(a);return}
  // ada kerja hari ini: lebih lama di meja. Tiada kerja: lebih banyak lepak
  if(bz===1&&a.last==='desk'&&Math.random()<.55&&toDesk(a,25,50))return;if(!bz&&a.last==='desk'&&Math.random()<.5){fun(a);return}
  if(a.last!=='desk'&&toDesk(a,stay?40:bz?20:9,stay?70:bz?48:18))return;
  const r=Math.random();if(r<.24&&tryGo(a,'kopi',9,16))return;if(r<.32&&tryGo(a,'air',4,7))return;if(r<.42&&tryGo(a,'tandas'+g,4,7))return;
  if(r<.62){if((p.smoke||p.vape)&&tryGo(a,'smoke',12,20))return}
  if(r<.65&&tryGo(a,'print',5,9))return;if(r<.7&&tryGo(a,'board',10,16))return;if(r<.74&&!stay){const l=free('gambar').slice(0,5);if(l.length){go(a,l[0],rnd(9,14));return}}if(p.id==='nabil'&&r<.8&&tryGo(a,'kereta',8,14))return;
  if(r<.9){const l=free('visit').filter(s=>s.id!==p.id&&DESK[s.id].who&&DESK[s.id].who.st==='do');if(l.length){const s=pick(l);go(a,s,rnd(8,14),'Bincang Dengan '+DESK[s.id].who.p.name);return}}
  if(r<.97){fun(a);return}toDesk(a)||(a.until=now+4)}
const pulang=a=>!a.cat&&a.p.id!=='guard'&&!(KERJA[a.p.id]&&KERJA[a.p.id].busy>1)&&!(a.tugas&&a.tugas.length)&&(mode==='balik'||(mode==='malam'&&!NIGHT.includes(a.p.id)));
function setMode(m){if(m===mode)return;mode=m;agents.forEach(a=>{if(a.cat||(group&&group.who.has(a.p.id)))return;if(a.st==='gone'){a.until=pulang(a)?1e9:now+rnd(0,9)}else if(a.st==='do')a.until=Math.min(a.until,now+rnd(.2,4.5))})}
function place(id,s,d){const a=agents.find(q=>q.p.id===id);if(!s)return;s.who=a;a.spot=s;a.x=s.x;a.z=s.z;a.ry=s.rot;a.st='do';a.last=s.kind;a.until=d;a.mode='kerja';a.now=s.kind==='desk'?'Di Meja: '+katanya(a.p):ACT[s.kind]}
PEOPLE.forEach(p=>p.desk&&place(p.id,DESK[p.desk],rnd(5,34)));
[['windsor','smoke'],['slides','smoke'],['borang','smoke'],['cal','smoke'],['gmail','kopi'],['poster','kopi'],['canva','karom'],['higgs','karom']].forEach(([i,k])=>{const a=agents.find(q=>q.p.id===i);leave(a);place(i,SPOTS[k].find(s=>!s.who),rnd(7,20))});

// ---- gerak badan
const Z0={y:.55,lean:0,hx:0,hy:0,al:0,alz:.08,ar:0,arz:-.08,tl:0,tr:0,kl:0,kr:0,tz:0,kz:0};
function pose(a,t,dt){const o={...Z0},s=Math.sin,ph=a.ph+t;let prop=null;const kind=a.st==='walk'?'walk':a.st==='do'?a.spot&&a.spot.pose:a.spot&&a.spot.pose;
  const sit=(h=.5)=>{o.y=h+.09;o.tl=o.tr=-1.5;o.kl=o.kr=h<.45?1.1:1.45};const sip=(T,arm=-2.05)=>{const u=(ph%T)/T;o.ar=u<.3?arm:-1.05;o.arz=u<.3?.42:.12;return u};
  switch(kind){
  case'walk':{const w=t*a.sp*4.2+a.ph;o.tl=s(w)*.62;o.tr=-s(w)*.62;o.kl=Math.max(0,-s(w+.9))*.8;o.kr=Math.max(0,s(w+.9))*.8;o.al=-s(w)*.5;o.ar=s(w)*.5;o.y=.55+Math.abs(s(w))*.025;break}
  case'type':sit();o.lean=.07;o.al=-1.12+s(ph*13)*.07;o.ar=-1.12+s(ph*11+1)*.07;o.alz=-.16;o.arz=.16;o.hy=s(ph*.5)*.16;o.hx=s(ph*.9)*.05;break;
  case'live':sit();o.al=-1.2+s(ph*2.1)*.35;o.ar=-1.3+s(ph*1.7+1)*.45;o.alz=.25;o.arz=-.25;o.hy=s(ph*.8)*.22;o.hx=s(ph*2.3)*.06;break;
  case'serve':o.al=-1.05+s(ph*4)*.18;o.ar=-1.05+s(ph*4+2)*.18;o.alz=-.1;o.arz=.1;o.hy=s(ph*.6)*.35;break;
  case'sit':sit();o.al=o.ar=-.95;o.alz=-.2;o.arz=.2;o.hy=s(ph*.7)*.3;if((ph%11)<3){o.ar=-1.7+s(ph*5)*.2;o.arz=-.1}break;
  case'relax':sit();o.lean=-.12;o.al=o.ar=-.7;o.hy=s(ph*.4)*.35;break;
  case'talk':o.al=-.75+s(ph*2.3)*.35;o.ar=-1+s(ph*1.9+1)*.45;o.alz=.1;o.arz=-.1;o.hy=s(ph*.9)*.2;o.hx=s(ph*2.6)*.05;break;
  case'coffee':sip(5);prop='cup';break;case'coffeesit':sit(a.spot.h);o.kl=o.kr=1.3;sip(6);prop='cup';break;
  case'eat':{sit();const u=(ph%2.6)/2.6;o.ar=u<.4?-1.95:-1.05;o.arz=u<.4?.4:.1;o.al=-1;o.alz=-.15;o.hx=u<.4?0:.2;break}
  case'smoke':{const vp=!!a.p.vape;sit();o.lean=-.08;const u=sip(5.5);prop=vp?'pod':'stick';o.al=-.8;o.hy=s(ph*.4)*.25;o.hx=u>.36&&u<.6?-.18:0;if(u>.4&&u<(vp?.62:.55)&&(a.pf=(a.pf||0)+dt)>(vp?.07:.13)){a.pf=0;puff(a,vp?'vape':'smoke')}break}
  case'game':sit(a.spot.h||.5);o.lean=.12+s(ph*1.3)*.07;o.al=o.ar=-1;o.alz=-.3;o.arz=.3;o.hy=s(ph*1.1)*.08;o.y+=Math.max(0,s(ph*.8)-.93)*1.2;prop='pad';break;
  case'arcade':o.al=-1.35+s(ph*9)*.12;o.ar=-1.35+s(ph*14)*.1;o.lean=.1;o.y+=Math.abs(s(ph*3))*.015;break;
  case'karom':{sit(a.spot.h);o.lean=.3;const u=ph%4;o.ar=u<.25?-1.75:-1.25;o.arz=.15;o.al=-.6;o.hx=.15;break}
  case'gambar':{const v=(Math.round(a.x*7)+Math.round(a.z*3))%3;if(v===0){o.ar=-2.75+s(ph*6)*.12;o.arz=-.35}else if(v===1){o.ar=-2.2;o.arz=.1;o.al=-.2}else{o.al=o.ar=-2.8;o.alz=.45+s(ph*5)*.08;o.arz=-.45-s(ph*5)*.08}o.hx=-.16;o.y+=Math.max(0,s(ph*2.4)-.8)*.18;break}
  case'rak':o.al=-1.5+s(ph*3)*.3;o.ar=-1.4+s(ph*3+2)*.35;o.alz=-.05;o.arz=.05;o.hy=s(ph*1.4)*.25;break;
  case'sorak':o.al=-1.3+s(ph*5)*.9;o.ar=-1.3+s(ph*5+.6)*.9;o.alz=.2;o.arz=-.2;o.y+=Math.abs(s(ph*4))*.05;o.hy=s(ph*.8)*.25;break;
  case'pong':{const w=pong.on?s(pong.u*PI*2+(a.spot.rot>0?0:PI)):0;o.ar=-1.35+w*.5;o.arz=-.35-w*.4;o.al=-.7;o.lean=.12;o.tl=.12;o.tr=-.12;o.y=.53+Math.abs(s(ph*6))*.03;prop='bat';break}
  case'wash':o.al=o.ar=-1.15+s(ph*8)*.06;o.alz=-.25;o.arz=.25;o.lean=.2;o.hx=.25;break;
  case'doa':case'ngaji':{const d=kind==='doa';o.y=.17+(a.spot.h||0);o.tl=o.tr=-1.42;o.tz=.95;o.kz=2.15;if(d){o.al=o.ar=-1.75;o.alz=-.3;o.arz=.3;o.hx=.22+s(ph*.5)*.03}else{o.lean=.12+s(ph*1.1)*.05;o.al=o.ar=-1;o.alz=-.12;o.arz=.12;o.hx=.3;if(ph%9<1.2)o.ar=-1.25}break}
  default:o.hy=s(ph*.5)*.3;o.al=s(ph)*.04;o.ar=-s(ph)*.04}
  const c=a.c,k=1-Math.exp(-(kind==='walk'?16:11)*dt);for(const q in o)c[q]=c[q]===undefined?o[q]:c[q]+(o[q]-c[q])*k;
  const b=a.b;b.hip.position.y=c.y;b.up.rotation.x=c.lean;b.head.rotation.set(c.hx,c.hy,0);if(b.tel){b.tel(a.x>6.5&&a.x<13&&a.z>20.5&&a.z<27);b.tel.head.rotation.copy(b.head.rotation)}b.aL.rotation.set(c.al,0,c.alz);b.aR.rotation.set(c.ar,0,c.arz);b.L[0][0].rotation.x=c.tl;b.L[1][0].rotation.x=c.tr;b.L[0][1].rotation.x=c.kl;b.L[1][1].rotation.x=c.kr;b.L[0][0].rotation.z=c.tz;b.L[1][0].rotation.z=-c.tz;b.L[0][1].rotation.z=-c.kz;b.L[1][1].rotation.z=c.kz;for(const q in b.props)b.props[q].visible=q===prop}
const pong={on:false,u:0};
const turn=(a,b,k)=>{let d=(b-a)%(PI*2);if(d>PI)d-=PI*2;if(d<-PI)d+=PI*2;return a+d*k};
function step(dt){now+=dt;
  for(const a of agents){
    if(a.st==='gone'){if(now>a.until){a.st='do';a.x=rnd(17.5,20);a.z=30;a.exit=0;a.last='';a.until=now}else{a.b.g.visible=false;continue}}
    a.b.g.visible=true;
    if(a.st==='walk'){const q=a.path[0];if(!q){if(a.exit){a.st='gone';a.exit=0;a.until=pulang(a)?1e9:now+2;continue}a.st=a.cat?'do':'in';a.until=now+(a.cat?a.dur:0)}else{const dx=q[0]-a.x,dz=q[1]-a.z,d=Math.hypot(dx,dz),m=a.sp*dt;if(d<=m){a.x=q[0];a.z=q[1];a.path.shift()}else{a.x+=dx/d*m;a.z+=dz/d*m;a.ry=turn(a.ry,Math.atan2(dx,dz),1-Math.exp(-10*dt))}}}
    else if(a.st==='in'){const s=a.spot;if(!s){a.st='do';a.until=now;continue}const k=1-Math.exp(-7*dt);a.x+=(s.x-a.x)*k;a.z+=(s.z-a.z)*k;a.ry=turn(a.ry,s.rot,k);if(Math.hypot(s.x-a.x,s.z-a.z)<.02){a.x=s.x;a.z=s.z;a.st='do';a.until=now+(a.mode!==mode?1:a.dur)}}
    else{if(a.spot)a.ry=turn(a.ry,a.spot.rot,1-Math.exp(-7*dt));if(now>a.until)decide(a)}
    if(a.cat){a.b.tail.rotation.z=Math.sin(now*2.2)*.5;a.b.m.position.y=a.st==='walk'?Math.abs(Math.sin(now*9))*.03:0;a.b.g.scale.y=a.st==='walk'?1:.82}else{pose(a,now,dt);if(a.x>STU[0]&&a.x<STU[1]&&a.z<STU[2]){if(!segak(a))a.b.wear(a.st==='do'&&a.spot&&a.spot.kind==='gambar'&&!(group&&baju==='biasa')?fitOf(a):UNI.v)}else a.b.wear(UNI.v);a.b.bare(a.x<13&&a.z>20.5&&a.z<27)}
    {const f=floorY(a.x,a.z);a.fy=a.fy===undefined?f:a.fy+(f-a.fy)*(1-Math.exp(-14*dt))}a.b.g.position.set(a.x,a.fy,a.z);a.b.g.rotation.y=a.ry}
  const P=SPOTS.pingpong;pong.on=P.every(s=>s.who&&s.who.st==='do');if(pong.on)pong.u=(pong.u+dt*.75)%1}
function puff(a,k){const p=PUFF.find(q=>q.life<=0);if(!p)return;const v=k==='vape';p.life=p.max=v?rnd(2.6,3.8):rnd(1.8,2.8);p.s0=v?.22:.1;p.s1=v?rnd(1.1,1.7):rnd(.45,.75);p.o=v?.2:.2;p.x=a.x+Math.sin(a.ry)*.36;p.z=a.z+Math.cos(a.ry)*.36;p.y=1.3;const e=v?.55:.25;p.vx=Math.sin(a.ry)*e+rnd(-.12,.12);p.vz=Math.cos(a.ry)*e+rnd(-.12,.12);p.vy=v?rnd(.18,.34):rnd(.3,.45)}
