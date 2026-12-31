// Pandangan, cahaya, jam office, label dan butang.
const $=q=>document.querySelector(q),esc=s=>s.replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
function start(logo,back){paintUniform(logo,back);document.fonts&&document.fonts.load('700 46px Montserrat').then(()=>paintUniform(logo,back)).catch(()=>0);
const R=new THREE.WebGLRenderer({canvas:$('#gl'),antialias:true,powerPreference:'high-performance'}),scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(26,1,4,220);
scene.background=new THREE.Color('#16181c');let dpr=Math.min(devicePixelRatio||1,2);
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.shadowMap.autoUpdate=false;
const hemi=new THREE.HemisphereLight('#fff4e0','#6b5a4a',1.9),sun=new THREE.DirectionalLight('#ffe9c4',2.3);sun.position.set(46,40,30);sun.target.position.set(18,0,15);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-27,right:27,top:24,bottom:-24,near:5,far:110});sun.shadow.bias=-.0006;sun.shadow.normalBias=.05;scene.add(hemi,sun,sun.target);
const st=new THREE.Mesh(B.geo(),MAT);st.castShadow=st.receiveShadow=true;scene.add(st);
const glass=new THREE.Mesh(G.geo(),new THREE.MeshLambertMaterial({vertexColors:true,transparent:true,opacity:.17,depthWrite:false}));glass.renderOrder=3;scene.add(glass);
const fl=new THREE.Mesh(new THREE.PlaneGeometry(W,DZ),new THREE.MeshLambertMaterial({map:paintFloor(logo)}));fl.rotation.x=-H;fl.position.set(W/2,.002,DZ/2);fl.receiveShadow=true;scene.add(fl);
// skrin
const aT=new THREE.CanvasTexture(atlas);aT.colorSpace=THREE.SRGBColorSpace;const sg=new THREE.BufferGeometry(),pp=[],uu=[],ii=[];for(let k=0;k<SCR.length;k+=5){pp.push(SCR[k],SCR[k+1],SCR[k+2]);uu.push(SCR[k+3],SCR[k+4])}for(let k=0;k<pp.length/3;k+=4)ii.push(k,k+1,k+2,k,k+2,k+3);
sg.setAttribute('position',new THREE.Float32BufferAttribute(pp,3));sg.setAttribute('uv',new THREE.Float32BufferAttribute(uu,2));sg.setIndex(ii);const sm=new THREE.MeshBasicMaterial({map:aT});scene.add(new THREE.Mesh(sg,sm));paintScreens(0);
// logo rasmi pada dinding
const lc=document.createElement('canvas');lc.width=1024;lc.height=690;lc.getContext('2d').drawImage(logo,0,0,1024,690);const lt=new THREE.CanvasTexture(lc);lt.colorSpace=THREE.SRGBColorSpace;lt.anisotropy=8;const lm=new THREE.MeshBasicMaterial({map:lt,transparent:true});
const sign=(x,y,z,h,ry)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(h*1024/690,h),lm);m.position.set(x,y,z);m.rotation.y=ry;scene.add(m)};
sign(18.5,1.98,20.6,1.62,0);sign(3.5,1.47,.35,1.4,0);sign(36.9,2.25,.27,1.45,0);{const b=new Builder();b.box('#1d1f25',.12,.95,13.9,.05,1.7,2.5,.02);const m=new THREE.Mesh(b.geo(),MAT);scene.add(m);sign(.16,1.8,13.9,1.45,H)}
DUMS.forEach(([x,z,r,f,m])=>{const s=new THREE.Mesh(shellG(m),UMAT[f]);s.position.set(x,.72,z);s.rotation.y=r;scene.add(s)});
// kereta showroom
const show=new THREE.Mesh(SHOW.geo(),MAT);show.position.set(22.5,.12,24.6);scene.add(show);
// pintu kaca
const dm=new THREE.MeshLambertMaterial({color:'#bfe0ea',transparent:true,opacity:.38,depthWrite:false});DOORS.forEach(d=>{d.o=0;d.m=new THREE.Mesh(new THREE.BoxGeometry(d.hz?d.w:.06,d.h,d.hz?.06:d.w),dm);d.m.position.set(d.x,d.h/2,d.z+(d.hz?.12:0));scene.add(d.m)});
// bayang, cincin, asap, bola
const soft=(a,b)=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),q=g.createRadialGradient(32,32,2,32,32,31);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,64,64);return new THREE.CanvasTexture(c)};
const bg=new THREE.PlaneGeometry(1,1);bg.rotateX(-H);const bm=new THREE.MeshBasicMaterial({map:soft('#000000a0','#00000000'),transparent:true,depthWrite:false});agents.forEach(a=>{a.sh=new THREE.Mesh(bg,bm);a.sh.scale.setScalar(a.cat?.6:.95);a.sh.renderOrder=1;scene.add(a.sh)});
const ring=new THREE.Mesh(new THREE.RingGeometry(.42,.54,36).rotateX(-H),new THREE.MeshBasicMaterial({color:'#e2aa45',depthTest:false,transparent:true}));ring.renderOrder=2;ring.visible=false;scene.add(ring);
// cahaya belakang logo bilik Boss, lukisan dinding, dan lampu kamera studio
{const m=new THREE.Mesh(new THREE.PlaneGeometry(2.2,2.3),new THREE.MeshBasicMaterial({map:soft('#e2aa4570','#e2aa4500'),transparent:true,depthWrite:false}));m.position.set(3.5,1.4,.325);scene.add(m)}
{const c=document.createElement('canvas');c.width=1024;c.height=192;const g=c.getContext('2d');g.fillStyle='#101115';g.fillRect(0,0,1024,192);g.fillStyle='#e2aa45';const R2=(x,y,w,h,r=0)=>{g.beginPath();g.roundRect(x,y,w,h,r);g.fill()},O=(x,y,r,c2='#e2aa45')=>{g.fillStyle=c2;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle='#e2aa45'};
  R2(38,92,180,38,14);g.beginPath();g.moveTo(74,94);g.lineTo(98,62);g.lineTo(158,62);g.lineTo(186,94);g.fill();[80,176].forEach(x=>{O(x,130,20,'#101115');O(x,130,14)});
  R2(288,56,192,74,12);g.fillStyle='#101115';for(let k=0;k<5;k++)g.fillRect(300+k*35,68,27,24);g.fillStyle='#e2aa45';[326,442].forEach(x=>{O(x,130,19,'#101115');O(x,130,13)});
  g.save();g.translate(640,98);g.rotate(-.22);R2(-88,-11,176,22,11);g.beginPath();g.moveTo(-16,4);g.lineTo(18,4);g.lineTo(-22,58);g.lineTo(-40,58);g.fill();g.beginPath();g.moveTo(-10,-6);g.lineTo(16,-6);g.lineTo(-14,-42);g.lineTo(-28,-42);g.fill();g.beginPath();g.moveTo(-84,-4);g.lineTo(-58,-4);g.lineTo(-80,-38);g.lineTo(-96,-38);g.fill();g.restore();
  [[790,70],[826,104],[856,54],[890,128],[928,82],[964,60]].forEach(([x,h],k)=>{R2(x,152-h,28,h,k===3?14:2)});R2(780,152,220,5);
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;const mt=new THREE.MeshBasicMaterial({map:t}),fb=new Builder();for(let k=0;k<4;k++){const z=7.6-k*1.55,q=new THREE.PlaneGeometry(1.2,.9),u=q.attributes.uv;for(let i=0;i<4;i++)u.setX(i,(k+u.getX(i))/4);const m=new THREE.Mesh(q,mt);m.position.set(.175,1.9,z);m.rotation.y=H;scene.add(m);fb.box(GOLD,.13,1.41,z,.06,.98,1.28,.01)}scene.add(new THREE.Mesh(fb.geo(),MAT))}
const pt=soft('#ffffffff','#ffffff00');const flash=new THREE.Sprite(new THREE.SpriteMaterial({map:pt,transparent:true,depthWrite:false,opacity:0}));flash.position.set(36.9,1.5,6.3);flash.scale.setScalar(3.2);flash.renderOrder=4;scene.add(flash);for(let i=0;i<70;i++){const m=new THREE.Sprite(new THREE.SpriteMaterial({map:pt,transparent:true,depthWrite:false,color:'#eef0f4'}));m.visible=false;m.renderOrder=2;scene.add(m);PUFF.push({life:0,m})}
const ball=new THREE.Mesh(new THREE.SphereGeometry(.05,10,8),new THREE.MeshBasicMaterial({color:'#ffffff'}));scene.add(ball);scene.add(world);

// ---- kamera
let VW=1,VH=1,yaw=.75,pitch=.86,dist=60,fit=60;const tg=new THREE.Vector3(20,0,14),goal={x:20,z:14,d:60,y:.75,on:false};let follow=false,sel=null,yawTo=null;
const placeCam=()=>{cam.position.set(tg.x+Math.sin(yaw)*Math.cos(pitch)*dist,tg.y+Math.sin(pitch)*dist,tg.z+Math.cos(yaw)*Math.cos(pitch)*dist);cam.lookAt(tg);cam.updateMatrixWorld()};
const C8=[];for(const x of[0,W])for(const y of[0,2.4])for(const z of[0,1])C8.push(new THREE.Vector3(x,y,z));
function solve(y){const s=[yaw,dist,tg.x,tg.z];yaw=y;tg.x=20;tg.z=14;const top=VH>480?84:50,bot=78,uw=1-24/VW,ut=1-2*top/VH,ub=1-2*bot/VH;let lo=10,hi=200,cxn,cyn;for(let i=0;i<22;i++){dist=(lo+hi)/2;placeCam();let a=9,b=-9,c=9,d=-9;C8.forEach(p=>{_v.copy(p).project(cam);a=Math.min(a,_v.x);b=Math.max(b,_v.x);c=Math.min(c,_v.y);d=Math.max(d,_v.y)});if(b-a<=2*uw&&d-c<=ut+ub)hi=dist;else lo=dist;cxn=(a+b)/2;cyn=(c+d)/2-(ut-ub)/2}
  const k=hi*Math.tan(cam.fov*PI/360),ox=cxn*k*cam.aspect,oz=cyn*k/Math.sin(pitch),r={d:hi,y,x:20+ox*Math.cos(y)-oz*Math.sin(y),z:14-ox*Math.sin(y)-oz*Math.cos(y)};[yaw,dist,tg.x,tg.z]=s;return r}
let homeV;function resize(){VW=innerWidth;VH=innerHeight;const tall=VH>VW*1.2;pitch=tall?1:.86;C8.forEach((p,i)=>p.z=i%2?(tall?27:28.5):0);R.setPixelRatio(dpr);R.setSize(VW,VH,false);cam.aspect=VW/VH;cam.updateProjectionMatrix();homeV=null;for(let y=.2;y<=1.45;y+=.05){const s=solve(y);if(!homeV||s.d<homeV.d-.2)homeV=s}fit=homeV.d}
function goHome(now0){follow=false;Object.assign(goal,homeV,{on:true});if(now0){yaw=goal.y;dist=goal.d;tg.x=goal.x;tg.z=goal.z;goal.on=false}}
resize();goHome(true);placeCam();let sized=[innerWidth,innerHeight];addEventListener('resize',()=>{const w=innerWidth!==sized[0];sized=[innerWidth,innerHeight];resize();if(w)goHome(true)});
const clampT=()=>{tg.x=Math.min(41,Math.max(-1,tg.x));tg.z=Math.min(33,Math.max(-1,tg.z))},near0=8.5;
const zoom=(f)=>{goal.on=false;dist=Math.min(fit*1.15,Math.max(near0,dist*f))};
const pan=(dx,dy)=>{const k=2*dist*Math.tan(cam.fov*PI/360)/VH;const ax=-dx*k,az=-dy*k/Math.sin(pitch);tg.x+=ax*Math.cos(yaw)+az*Math.sin(yaw);tg.z+=-ax*Math.sin(yaw)+az*Math.cos(yaw);clampT();goal.on=false;follow=false};
const cv=$('#gl'),pts=new Map();let moved=0;
cv.addEventListener('pointerdown',e=>{cv.setPointerCapture(e.pointerId);pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size===1)moved=0;else moved=99});
cv.addEventListener('pointermove',e=>{const p=pts.get(e.pointerId);if(!p)return;const n=[e.clientX,e.clientY];if(pts.size===1){moved+=Math.hypot(n[0]-p[0],n[1]-p[1]);if(moved>7)pan(n[0]-p[0],n[1]-p[1])}
  else{const o=[...pts.entries()].find(q=>q[0]!==e.pointerId)[1],d0=Math.hypot(p[0]-o[0],p[1]-o[1]),d1=Math.hypot(n[0]-o[0],n[1]-o[1]);let da=Math.atan2(n[1]-o[1],n[0]-o[0])-Math.atan2(p[1]-o[1],p[0]-o[0]);if(da>PI)da-=2*PI;if(da<-PI)da+=2*PI;zoom(d0/Math.max(20,d1));yaw=Math.min(1.45,Math.max(.12,yaw+da));const f=follow;pan((n[0]-p[0])/2,(n[1]-p[1])/2);follow=f}pts.set(e.pointerId,n)});
const up=e=>{if(!pts.delete(e.pointerId))return;if(e.type==='pointerup'&&moved<=7)tap(e.clientX,e.clientY)};cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
cv.addEventListener('wheel',e=>{e.preventDefault();zoom(Math.exp(e.deltaY*.0012))},{passive:false});
const P2=(x,y,z)=>{_v.set(x,y,z).project(cam);return[(_v.x+1)/2*VW,(1-_v.y)/2*VH]};
function tap(x,y){let b=null,d=34;agents.forEach(a=>{if(a.st==='gone')return;const q=P2(a.x,a.cat?.3:.9,a.z),e=Math.hypot(q[0]-x,q[1]-y);if(e<d){d=e;b=a}});b?select(b):close()}

// ---- panel
const put=(e,t)=>{if(e.textContent!==t)e.textContent=t};
const card=$('#card');
function select(a){sel=a;follow=true;goal.on=false;yawTo=.72;$('#team').hidden=$('#act').hidden=$('#dress').hidden=$('#kerja').hidden=true;card.hidden=false;card.querySelector('h2').textContent=a.p.name;card.querySelector('.d').textContent=a.p.role+' · '+a.p.dept;card.querySelector('.row').style.display=a.cat?'none':'';$('#doWork').style.display=a.p.desk?'':'none';info()}
function close(){sel=null;follow=false;card.hidden=true}
function info(){if(sel){const t=sel.st==='gone'?'Dah Balik Rumah':(sel.st==='walk'?'Tengah Jalan: ':'')+sel.now.replace(/^Di Meja: /,sel.st==='walk'?'Ke Meja Kerja':'Di Meja: ').replace(/Ke Meja Kerja.*/,'Ke Meja Kerja');const p=card.querySelector('p');if(p.textContent!==t)p.textContent=t;const w=KERJA[sel.p.id],k=w?w.say.join('\n')+`\nSumber: ${w.src}, ${jam(w.at)}`:sel.cat||/guard|pantry/.test(sel.p.id)?'':LIVE.state==='contoh'?'Contoh Sahaja':LIVE.state==='tunggu'?'Tengah Baca Kerja Sebenar':'Belum Bersambung Dengan Data';put(card.querySelector('.k'),k)}if(!$('#team').hidden)document.querySelectorAll('#list button').forEach(b=>{const a=agents[b.dataset.i];b.lastChild.textContent=a.st==='gone'?'Dah Balik':where(a)})}
const where=a=>{const r=roomAt(a.x,a.z);return a.st==='walk'?'Berjalan':r<0?'Koridor':ROOMS[r].n};
const order=o=>()=>{if(!sel||sel.cat)return;lepas(sel);sel.order=o;interrupt(sel)};
const lepas=a=>{if(group){group.who.delete(a.p.id);if(!group.who.size)stopAct()}};
$('#doWork').onclick=order('kerja');$('#doRest').onclick=order('rehat');
$('#list').innerHTML=CHART.map(([t,ds])=>`<h3>${esc(t)}</h3>`+ds.map(d=>(d!==t?`<h4>${esc(d)}</h4>`:'')+agents.map((a,i)=>a.p.dept===d?`<button data-i="${i}"><i style="background:${a.p.trim}"></i><b>${esc(a.p.name)}</b><span></span></button>`:'').join('')).join('')).join('');
$('#list').onclick=e=>{const b=e.target.closest('button');if(b){select(agents[b.dataset.i]);}};
document.querySelectorAll('.x').forEach(b=>b.onclick=()=>b.dataset.x==='card'?close():$('#'+b.dataset.x).hidden=true);
$('#teamBtn').onclick=()=>{card.hidden=true;$('#act').hidden=$('#dress').hidden=$('#kerja').hidden=true;$('#team').hidden=!$('#team').hidden;info()};
$('#zin').onclick=()=>{goal.on=true;Object.assign(goal,{x:tg.x,z:tg.z,y:yaw,d:Math.max(near0,dist*.68)})};$('#zout').onclick=()=>{goal.on=true;Object.assign(goal,{x:tg.x,z:tg.z,y:yaw,d:Math.min(fit*1.15,dist/.68)})};
$('#rot').onclick=()=>{goal.on=true;Object.assign(goal,{x:tg.x,z:tg.z,d:dist,y:yaw>.78?.35:1.22})};$('#home').onclick=()=>{close();goHome()};
let run=!matchMedia('(prefers-reduced-motion:reduce)').matches;const pb=()=>{$('#play path').setAttribute('d',run?'M8 5v14M16 5v14':'M8 5l11 7-11 7z')};pb();$('#play').onclick=()=>{run=!run;pb()};

// ---- aktiviti sama-sama
let act=ACTS[0],who=new Set();const staff=PEOPLE;
const elig=p=>!act.only||act.only(p),setWho=f=>{who=new Set(staff.filter(p=>elig(p)&&f(p)).map(p=>p.id));drawAct()};
$('#acts').innerHTML=ACTS.map((a,i)=>`<button data-i="${i}">${esc(a.n)}</button>`).join('');
const PRE=[['Semua',()=>1],['Marketing',p=>TEAM_M.includes(p.dept)],['Database',p=>TEAM_D.includes(p.dept)],['Lelaki',p=>p.g==='m'],['Perempuan',p=>p.g==='f'],['Kosongkan',()=>0]];
$('#pre').innerHTML=PRE.map((q,i)=>`<button data-i="${i}">${q[0]}</button>`).join('');
$('#whoList').innerHTML=staff.map(p=>`<button data-id="${p.id}"><i style="background:${p.trim}"></i>${esc(p.name)}</button>`).join('');
function drawAct(){document.querySelectorAll('#acts button').forEach((b,i)=>{b.classList.toggle('on',ACTS[i]===act);b.setAttribute('aria-pressed',ACTS[i]===act)});document.querySelectorAll('#whoList button').forEach(b=>{const o=who.has(b.dataset.id);b.classList.toggle('on',o);b.setAttribute('aria-pressed',o);b.hidden=!elig(staff.find(p=>p.id===b.dataset.id))});$('#note').hidden=!act.note;$('#note').textContent=act.note||'';$('#wearBox').hidden=act.id!=='gambar';document.querySelectorAll('#wear button').forEach((b,i)=>{const o=WEAR[i][0]===baju;b.classList.toggle('on',o);b.setAttribute('aria-pressed',o)});$('#go').textContent=who.size?`Jom, ${who.size} Orang`:'Pilih Siapa Ikut';$('#go').disabled=!who.size}
const WEAR=[['campur','Campur'],['vest','Vest'],['kot','Kot'],['biasa','Tak Tukar']];$('#wear').innerHTML=WEAR.map((q,i)=>`<button data-i="${i}">${q[1]}</button>`).join('');$('#wear').onclick=e=>{const b=e.target.closest('button');if(b){baju=WEAR[b.dataset.i][0];drawAct()}};
$('#acts').onclick=e=>{const b=e.target.closest('button');if(b){act=ACTS[b.dataset.i];setWho(act.who)}};
$('#pre').onclick=e=>{const b=e.target.closest('button');if(b)setWho(PRE[b.dataset.i][1])};
$('#whoList').onclick=e=>{const b=e.target.closest('button');if(b){const i=b.dataset.id;who.has(i)?who.delete(i):who.add(i);drawAct()}};setWho(act.who);
// ---- baju seragam
const DRESS=[['','Baju Biasa','Ikut Gaya Masing-Masing'],['kemeja','Kemeja Salam','Kelabu Arang, Bahu Hitam Dan Garis Emas'],['sublim','Sublimation Salam','Hitam, Panel Emas Dan TikTok Di Belakang']];
$('#dressList').innerHTML=DRESS.map((q,i)=>`<button data-i="${i}"><b>${q[1]}</b><span>${q[2]}</span></button>`).join('');
const setDress=v=>{UNI.v=v;document.querySelectorAll('#dressList button').forEach((b,i)=>{const o=DRESS[i][0]===v;b.classList.toggle('on',o);b.setAttribute('aria-pressed',o)});try{localStorage.setItem('salam-baju',v)}catch(e){}};
{let v='';try{v=localStorage.getItem('salam-baju')||''}catch(e){}setDress(DRESS.some(q=>q[0]===v)?v:'')}
$('#dressList').onclick=e=>{const b=e.target.closest('button');if(b){setDress(DRESS[b.dataset.i][0]);$('#dress').hidden=true}};
$('#dressBtn').onclick=()=>{card.hidden=$('#team').hidden=$('#act').hidden=$('#kerja').hidden=true;$('#dress').hidden=!$('#dress').hidden};
$('#actBtn').onclick=()=>{card.hidden=true;$('#team').hidden=$('#dress').hidden=$('#kerja').hidden=true;$('#act').hidden=!$('#act').hidden};
function stopAct(){if(!group)return;endGroup();$('#together').hidden=true;$('#liveBtn').hidden=false}
$('#stop').onclick=stopAct;
$('#go').onclick=()=>{if(act.id==='gambar')agents.forEach(a=>who.has(a.p.id)&&a.b.wear(UNI.v));startGroup(act,[...who]);close();$('#act').hidden=true;$('#together').hidden=false;$('#liveBtn').hidden=true;const c=act.cam;Object.assign(goal,{on:true,x:c[0],z:c[1],y:c[3]||.6,d:c[2]*(VW<600?1.45:1)});if(!run){run=true;pb()}tick()};
// ---- jam
// Waktu sebenar Malaysia (UTC+8, tiada waktu musim panas). Butang bawah menukar aktiviti sahaja, jam kekal sebenar.
let clock=0,man='',fake=null,txt='';
const mb=MODES.map(([m,n])=>{const b=document.createElement('button');b.textContent=n;b.onclick=()=>{stopAct();man=m==='auto'?'':m;tick();if(!run){run=true;pb()}};$('#modes').append(b);return[m,b]});
function tick(){if(group){const n=arrived();put($('#together b'),group.act.n+' Sama-Sama');put($('#together span'),n<group.who.size?`${n} Daripada ${group.who.size} Dah Sampai`:`Semua ${n} Orang Dah Ada`)}
  clock=fake===null?((Date.now()/6e4+480)%1440):fake;let d=DAY[0];for(const q of DAY)if(clock>=q[0])d=q;const m=man||d[1],h=Math.floor(clock/60);setMode(m);put($('#clock b'),`${(h+11)%12+1}:${String(Math.floor(clock%60)).padStart(2,'0')} ${h<12?'Pagi':h<19?'Petang':'Malam'}`);put($('#clock span'),man?MODES.find(q=>q[0]===man)[2]:d[2]);
  if(txt!==(man||'auto')){txt=man||'auto';mb.forEach(([k,b])=>{b.classList.toggle('on',k===txt);b.setAttribute('aria-pressed',k===txt)})}}
// ---- kerja sebenar
const RALAT={needs_reauth:'Sambungan Dah Tamat, Sambung Semula Dalam Tetapan Claude',server_not_connected:'Belum Disambung Pada Akaun Ini',selection_required:'Ada Dua Sambungan, Pilih Satu Bila Claude Tanya',approval_required:'Belum Dibenarkan',consent_required:'Belum Dibenarkan',not_granted:'Belum Dibenarkan',tiada_fail:'Database Tak Dijumpai',rate_limited:'Terlalu Kerap, Cuba Sekejap Lagi'};
function lukis(){const S=LIVE.state,l=Math.max(0,...Object.values(LIVE.at)),b=$('#liveBtn');b.className=S;put(b.lastChild,S==='sebenar'?'Kerja Sebenar, '+jam(l):S==='contoh'?'Kerja Contoh':S==='gagal'?'Belum Bersambung':'Tengah Sambung');
  if($('#kerja').hidden)return;const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e},box=$('#kerjaIn'),y=box.scrollTop,o=[];
  if(S==='contoh')o.push(el('p','',"Page ini belum dapat baca sambungan akaun Claude, jadi ayat watak ialah contoh sahaja. Buka dalam akaun Claude Boss Nabil untuk tengok kerja sebenar."));
  if(S!=='contoh'){o.push(el('h3','','Baru Berlaku Hari Ini'));if(!LIVE.feed.length)o.push(el('p','',S==='tunggu'?'Tengah baca data.':'Belum ada apa-apa lagi.'));
    LIVE.feed.forEach(x=>{const r=el('div','f'),a=agents.find(q=>q.p.id===x.id);r.append(el('time','',jam(x.t)),el('span','',x.x+' ('+a.p.name.replace(/^.*\(|\)$/g,'')+')'));o.push(r)});
    o.push(el('h3','','Kerja Setiap Orang'));PEOPLE.filter(p=>!/guard|pantry/.test(p.id)).forEach(p=>{const w=KERJA[p.id],r=el('button','o');r.append(el('i',w?'b'+w.busy:'bx'),el('b','',p.name),el('span','',w?w.say[0]:S==='tunggu'?'Tengah Dibaca':'Belum Bersambung Dengan Data'));r.onclick=()=>select(agents.find(a=>a.p===p));o.push(r)});
    const E=new Map;JOBS.forEach(j=>{if(LIVE.err[j.k])E.set(j.s,RALAT[LIVE.err[j.k]]||'Tak Dapat Dibaca Sekarang')});if(E.size){o.push(el('h3','','Sambungan Bermasalah'));E.forEach((v,k)=>o.push(el('p','',k+': '+v)))}
    const g=el('button','go2','Semak Semula Sekarang');g.onclick=()=>LIVE.semak&&LIVE.semak();o.push(g,el('p','','Page ini baca sahaja dan tak ubah apa-apa. Nama dan nombor customer tak dipaparkan.'))}
  box.replaceChildren(...o);box.scrollTop=y}
$('#liveBtn').onclick=()=>{card.hidden=$('#team').hidden=$('#act').hidden=$('#dress').hidden=true;$('#kerja').hidden=!$('#kerja').hidden;lukis()};
LIVE.onChange=()=>{agents.forEach(a=>{if(a.spot&&a.spot.kind==='desk'&&a.st==='do'&&!(a.tugas&&a.tugas.length))a.now='Di Meja: '+katanya(a.p);if(a.st==='gone'&&KERJA[a.p.id]&&KERJA[a.p.id].busy>1)a.until=Math.min(a.until,now+rnd(0,3))});lukis()};
function gerak(id,x,d,lapor){const a=agents.find(q=>q.p.id===id);if(!a)return;if(!(group&&group.who.has(id))){a.tugas=[{meja:1,x,d},...(lapor?[{ke:'alya',x,d:9}]:[])];if(a.spot!==DESK[a.p.desk]||a.st!=='do')interrupt(a,0);else a.until=now}cakap(a,x,7)}
LIVE.onEvent=x=>{gerak(x.id,x.x,14,true);if(x.then)setTimeout(()=>gerak(x.then,'Rekod Lead Baru Dalam Database',16),9e3)};
const cA=new THREE.Color('#ffe9c4'),cB=new THREE.Color('#ff9d5c'),cN=new THREE.Color('#6f86c9'),hA=new THREE.Color('#fff4e0'),hN=new THREE.Color('#7d8fc4');let night=0;

// ---- label
const tags=$('#tags'),mk=(t,c,s)=>{const e=document.createElement(t);e.className=c;e.textContent=s;tags.append(e);return e};
ROOMS.forEach(r=>{r.e=mk('button','room',r.n);r.w=r.e.offsetWidth;r.h=25;const[x0,z0,x1,z1]=r.r;r.c=[(x0+x1)/2,(z0+z1)/2];r.e.onclick=()=>{close();Object.assign(goal,{on:true,x:r.c[0],z:r.c[1]+.4,y:yaw,d:Math.min(dist*.9,Math.max(x1-x0,z1-z0)*(VW<600?3.6:2.7))})}});
agents.forEach(a=>{a.e=mk('div','who off',a.p.name);a.w=a.e.offsetWidth;a.s=mk('div','say off','Hai')});
document.fonts&&document.fonts.ready.then(()=>{ROOMS.forEach(r=>r.w=r.e.offsetWidth);agents.forEach(a=>a.w=a.e.offsetWidth)});
const cakap=(a,t,d)=>{a.s.textContent=t;a.sw=a.s.offsetWidth;a.sv=a.s.offsetHeight;a.say=d};
let sayT=1,cull=0;const talk=[];
function chat(dt){sayT-=dt;if(sayT<0){sayT=VW<600?2.1:1.3;const l=agents.filter(a=>!a.say&&a.st==='do'&&a.b.g.visible&&!(a.spot&&/doa|ngaji|wash/.test(a.spot.pose))&&a!==talk[0]);if(l.length){const a=sel&&!sel.say&&l.includes(sel)&&Math.random()<.6?sel:pick(l);const ay=ayat(a.p);let t=ay.length?pick(ay):'';if(a.spot){const k=a.spot.kind;if(k==='makan')t=pick(['Sedap Kak','Tambah Nasi','Siapa Belanja Ni']);if(k==='kopi')t=pick(['Kopi O Satu','Kopi Dulu Baru Kerja','Kurang Manis Kak']);if(k==='gambar')t=pick(['Senyum Semua','1, 2, 3','Boss Berdiri Tengah','Sekali Lagi']);if(k==='tonton')t=pick(['Jangan Kalah','Cepat, Cepat','Aku Lawan Pemenang']);if(k==='meetb')t='Setuju Boss';if(k==='rak')t=pick(['Yang Ni Kena Dengan Aku','Saiz Mana Ni','Segak Tak']);if(k==='smoke')t=pick(a.p.vape?['Perisa Mangga','Awan Tebal Ni']:['Sebatang Je','Lepas Ni Sambung Kerja']);if(k==='meet')t=pick(['Setuju','Hook Kena Kuat','Post Pukul Berapa']);if(/ps|arked|karom|pingpong/.test(k))t=pick(['Gol','Turn Aku','Kalah Belanja Teh','Rematch']);if(k==='kereta')t='Cantik Kilat Kereta Ni'}if(!t)return;cakap(a,t,t.length>26?5:3.4);talk.unshift(a);talk.length=Math.min(talk.length,2)}}
  agents.forEach(a=>{if(a.say&&(a.say-=dt)<=0)a.say=0})}
const foto=a=>group&&group.act.id==='gambar'&&a.st==='do'&&a.spot&&a.spot.kind==='gambar'; // masa bergambar, nama disorok supaya muka nampak
function labels(dt){cull-=dt;const re=cull<=0;if(re)cull=.18;const used=[],top=VH>480?80:46,hit=(x,y,w,h)=>{if(x<4||x+w>VW-4||y<top||y+h>VH-74)return true;for(const u of used)if(x<u[0]+u[2]&&x+w>u[0]&&y<u[1]+u[3]&&y+h>u[1])return true;used.push([x,y,w,h]);return false};
  const show=(o,e,x,y,w,h,want,force)=>{if(re){const ok=want&&(force||!hit(x,y,w,h));if(o!==ok)e.classList.toggle('off',!ok);if(ok)e.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;return ok}if(o)e.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;return o};
  if(sel&&sel.st!=='gone'){const q=P2(sel.x,1.95,sel.z);used.push([q[0]-sel.w/2,q[1]-24,sel.w,24])}
  agents.forEach(a=>{const q=P2(a.x,(a.cat?.75:1.95)+(a.fy||0),a.z);a.q=q;a.so=show(a.so,a.s,q[0]-14,q[1]-(a===sel||a.no?30:6)-(a.sv||32),a.sw||60,a.sv||32,!!a.say&&a.b.g.visible)});
  ROOMS.forEach(r=>{const q=P2(r.c[0],.2,r.r[3]-.45);r.o=show(r.o===undefined?true:r.o,r.e,q[0]-r.w/2,q[1]-12,r.w,r.h,dist>13)});
  const nm=dist<(VW<600?27:33);agents.forEach(a=>{const s=a===sel;if(re)a.e.classList.toggle('on',s);a.no=show(a.no,a.e,a.q[0]-a.w/2,a.q[1]-24,a.w,22,a.b.g.visible&&((nm&&!foto(a))||s),s)})}

// ---- gelung utama
let last=performance.now(),slow=0,cnt=0,scrT=0,infT=0;R.shadowMap.needsUpdate=true;
function frame(ts){requestAnimationFrame(frame);let raw=(ts-last)/1000;last=ts;if(document.hidden)return;const dt=Math.min(.05,Math.max(0,raw)),sd=run?dt:0;
  if(raw<.3){slow+=raw;if(++cnt===90){if(slow/90>.027&&dpr>1){dpr=Math.max(1,dpr*.8);R.setPixelRatio(dpr);R.setSize(VW,VH,false)}slow=cnt=0}}
  if(sd){step(sd);chat(sd);show.rotation.y+=sd*.25;
    DOORS.forEach(d=>{const op=agents.some(a=>a.st!=='gone'&&Math.abs(a.x-d.x)<1.3&&Math.abs(a.z-d.z)<1.3)?1:0;d.o+=(op-d.o)*(1-Math.exp(-8*sd));if(d.hz)d.m.position.x=d.x+d.o*d.w*.92;else d.m.position.z=d.z+d.o*d.w*.92});
    PUFF.forEach(p=>{if(p.life<=0){p.m.visible=false;return}p.life-=sd;const u=1-p.life/p.max;p.x+=p.vx*sd;p.y=Math.min(1.95,p.y+p.vy*sd);p.z+=p.vz*sd;p.vx*=.985;p.vz*=.985;p.m.visible=true;p.m.position.set(p.x,p.y,p.z);p.m.scale.setScalar(p.s0+(p.s1-p.s0)*Math.sqrt(u));p.m.material.opacity=p.o*(1-u)});
    {const u=now%5;flash.material.opacity=u<.35&&SPOTS.gambar.some(s=>s.who&&s.who.st==='do')?.75*(1-u/.35):0}
    ball.visible=pong.on;if(pong.on){const u=pong.u*2%2,v=u<1?u:2-u,q=u%1;ball.position.set(35.4+v*2.4,.82+Math.abs(Math.sin(q*PI*1.5+.6))*.4,16+Math.sin(now*1.7)*.35)}
    if((scrT+=sd)>.2){scrT=0;paintScreens(now);aT.needsUpdate=true}
    const tn=clock>1155||clock<435?(mode==='balik'?1:.5):0;night+=(tn-night)*(1-Math.exp(-.8*sd));const e=Math.min(1,Math.max(0,(clock-1050)/100))*(1-night);sun.color.copy(cA).lerp(cB,e*.6).lerp(cN,night);sun.intensity=2.3-1.7*night;hemi.color.copy(hA).lerp(hN,night);hemi.intensity=1.9-1.2*night;sm.color.setScalar(1-.65*night)}
  agents.forEach(a=>{a.sh.visible=a.b.g.visible;a.sh.position.set(a.x,(a.fy||0)+.055,a.z)});
  if(sel&&sel.b.g.visible){ring.visible=true;ring.position.set(sel.x,(sel.fy||0)+.07,sel.z)}else ring.visible=false;
  const k=1-Math.exp(-5*dt);if(follow&&sel&&sel.st!=='gone'){const off=VW<600?2.2:0;const gx=sel.x+Math.sin(yaw)*off,gz=sel.z+Math.cos(yaw)*off;tg.x+=(gx-tg.x)*k;tg.z+=(gz-tg.z)*k;const fd=VW<600?21:17;if(dist>fd+.2&&!goal.on)dist+=(fd-dist)*k;if(yawTo!==null){yaw+=(yawTo-yaw)*k;if(Math.abs(yawTo-yaw)<.01)yawTo=null}}else yawTo=null;
  if(goal.on){tg.x+=(goal.x-tg.x)*k;tg.z+=(goal.z-tg.z)*k;dist+=(goal.d-dist)*k;yaw+=(goal.y-yaw)*k;if(Math.abs(goal.d-dist)<.05&&Math.abs(goal.y-yaw)<.003&&Math.hypot(goal.x-tg.x,goal.z-tg.z)<.03)goal.on=false}
  placeCam();labels(dt);if((infT+=dt)>.4){infT=0;tick();info()}R.render(scene,cam)}
tick();agents.forEach(a=>{if(pulang(a)){leave(a);a.st='gone';a.until=1e9}});if(clock>1155||clock<435)night=mode==='balik'?1:.5;step(.016);requestAnimationFrame(frame);sambung();lukis();
self.OFFICE={select,agents,jump:(m)=>mb.find(q=>q[0]===m)[1].click(),cam:(x,z,d,y)=>{goal.on=false;follow=false;tg.x=x;tg.z=z;dist=d;if(y!==undefined)yaw=y},ff:s=>{for(let i=0;i<s*20;i++){step(.05);if(i%8===0)tick()}},at:m=>{fake=m;tick()},R};
const L=$('#load');L.style.opacity=0;setTimeout(()=>L.remove(),500)}
{const i=new Image();const fail=e=>{$('#msg').textContent='Telefon Atau Browser Ni Tak Dapat Buka Paparan 3D. Cuba Buka Dalam Safari Atau Chrome Terbaru.';console.error(e)};const j=new Image(),ok=()=>{if(--n)return;setTimeout(()=>{try{start(i,j)}catch(e){fail(e)}},30)};let n=2;i.onload=j.onload=ok;i.onerror=j.onerror=fail;i.src='logo.svg';j.src='baju-belakang.svg'}
