// Carta organisasi: poster 26 Dis 2026, Claude (Alya) dari carta 10 Dis, dan tools yang bersambung pada 31 Dis 2026.
// Nama dalam kurungan ialah nama samaran watak.
// desk = kunci meja dalam build.js. Ayat "say" ialah contoh, dipakai hanya bila tiada sambungan. Kerja sebenar datang dari live.js.
const PEOPLE=[
{id:'nabil',smoke:1,name:'Nabil Ahnaf',role:'Founder Salam Automobile',dept:'Pengurusan',g:'m',hair:'short',hc:'#17130f',skin:'#c99468',top:'#1b1c21',trim:'#e2aa45',pants:'#1b1c21',suit:1,desk:'nabil',say:['Semak Closing Hari Ni','Luluskan Content','Call Customer Jap']},
{id:'alya',name:'Claude (Alya)',role:'Ketua Operasi AI',dept:'Pengurusan',g:'f',hair:'tudung',hc:'#d98f6a',skin:'#e0b08a',top:'#26282f',trim:'#d98f6a',pants:'#3a3c45',desk:'alya',say:['Agih Kerja Ikut Unit','Semak Hasil Team','Lapor Pada Boss Nabil']},
{id:'hyper',name:'HyperFrames (Haikal)',role:'Bina Dan Edit Video',dept:'Buat Video',g:'m',hair:'curly',hc:'#2a1a12',skin:'#a9744c',top:'#22242b',trim:'#4fb7d6',pants:'#4c5a74',vape:1,headset:1,desk:'hyper',say:['Render Video 9:16','Susun Timeline','Tambah Teks 3D']},
{id:'eleven',name:'ElevenLabs (Elly)',role:'Suara Dan Voiceover',dept:'Buat Video',g:'f',hair:'long',hc:'#3a2116',skin:'#e3b48f',top:'#22242b',trim:'#f0ead8',pants:'#2c2e36',vape:1,headset:1,desk:'eleven',say:['Rakam Voiceover','Satu, Dua, Tiga, Test','Tukar Nada Suara']},
{id:'canva',name:'Canva (Camelia)',role:'Poster Dan Template',dept:'Buat Video',g:'f',hair:'tudung',hc:'#8e6bc4',skin:'#d9a67c',top:'#22242b',trim:'#8e6bc4',pants:'#54466b',desk:'canva',say:['Siapkan Cover TikTok','Betulkan Warna Emas','Export Poster']},
{id:'zernio',name:'Zernio (Zarul)',role:'Jadual Dan Posting TikTok',dept:'Posting TikTok',g:'m',hair:'short',hc:'#1b1512',skin:'#d3a077',top:'#22242b',trim:'#ef6f56',pants:'#6b5a45',vape:1,desk:'zernio',say:['Jadualkan Post 8.30 Malam','Cari Slot Kosong','Video Dah Naik']},
{id:'live',name:'Live Calculator (Laila)',role:'Kira Loan Masa Live',dept:'Live TikTok',g:'f',hair:'tudung',hc:'#e7c9c0',skin:'#e4b590',top:'#22242b',trim:'#e7c9c0',pants:'#3a3c45',desk:'live',say:['Assalamualaikum Semua','Kira Bulanan Sekejap','Comment Model Kereta']},
{id:'ads',name:'TikTok For Business (Taufiq)',role:'Urus Iklan Dan Kempen',dept:'Iklan',g:'m',hair:'short',hc:'#120f0d',skin:'#8f5f3e',top:'#22242b',trim:'#5fd0c5',pants:'#2c2e36',glasses:1,desk:'ads',say:['Semak Bajet Iklan','Test Hook Baru','Audience Semenanjung']},
{id:'windsor',name:'Windsor.ai (Wani)',role:'Semak Dan Lapor Prestasi',dept:'Semak Dan Lapor',g:'f',hair:'bun',hc:'#24160f',skin:'#dba880',top:'#22242b',trim:'#6fa8ff',pants:'#4b4f5e',vape:1,glasses:1,desk:'windsor',say:['Siapkan Laporan','Banding Dua Akaun','Graf Minggu Ni']},
{id:'borang',name:'Borang Website (Badrul)',role:'Terima Lead Masuk',dept:'Lead Masuk',g:'m',hair:'short',hc:'#2b1b12',skin:'#b88257',top:'#22242b',trim:'#8fc46a',pants:'#6b5a45',smoke:1,desk:'borang',say:['Lead Baru Masuk','Semak Nombor Telefon','Hantar Ke Database']},
{id:'sheets',name:'Google Sheets (Syira)',role:'Rekod Customer',dept:'Rekod Customer',g:'f',hair:'tudung',hc:'#3f8f6b',skin:'#cf9a70',top:'#22242b',trim:'#3f8f6b',pants:'#32473f',desk:'sheets',say:['Kemas Kini Status','Isi Tarikh Delivery','Susun Database']},
{id:'cal',name:'Google Calendar (Tasha)',role:'Follow Up Customer',dept:'Follow Up Customer',g:'f',hair:'pony',hc:'#4a2a1a',skin:'#e6ba96',top:'#22242b',trim:'#f2c14e',pants:'#39455e',smoke:1,desk:'cal',say:['Reminder Follow Up','Jadual Live Esok','Birthday Customer']},
{id:'drive',name:'Google Drive (Danish)',role:'Simpan Semua Fail',dept:'Fail Dan Poster',g:'m',hair:'songkok',hc:'#141418',skin:'#a06d47',top:'#22242b',trim:'#f2c14e',pants:'#2c2e36',desk:'drive',say:['Simpan Fail Video','Kemas Folder','Mana Logo Rasmi Tadi']},
{id:'poster',name:'Sistem Poster Loan (Luqman)',role:'Poster Lulus Dan Delivery',dept:'Fail Dan Poster',g:'m',hair:'curly',hc:'#1c1410',skin:'#c78f63',top:'#22242b',trim:'#e2aa45',pants:'#4c5a74',desk:'poster',say:['Poster Loan Lulus Siap','Print Poster Delivery','Tukar Gambar Customer']},
{id:'gmail',name:'Gmail (Ghina)',role:'Jaga Email',dept:'Pejabat',g:'f',hair:'tudung',hc:'#b7463f',skin:'#dcab84',top:'#22242b',trim:'#b7463f',pants:'#3a3c45',desk:'gmail',say:['Balas Email','Tapis Inbox','Ada Email Bank']},
{id:'higgs',name:'Higgsfield (Hadif)',role:'Video Dan Gambar AI',dept:'Buat Video',g:'m',hair:'songkok',hc:'#141418',skin:'#b98055',top:'#22242b',trim:'#b6d94c',pants:'#54466b',desk:'higgs',say:['Jana Video AI','Tukar Sudut Kamera','Efek Baru Masuk']},
{id:'github',name:'GitHub (Ghazi)',role:'Simpan Projek Dan Kod',dept:'Buat Video',g:'m',hair:'short',hc:'#20150f',skin:'#cf9a70',top:'#22242b',trim:'#a9b1c2',pants:'#2c2e36',glasses:1,smoke:1,desk:'github',say:['Simpan Projek Video','Push Versi Baru','Backup Dah Siap']},
{id:'docs',name:'Google Docs (Dini)',role:'Skrip Dan Dokumen',dept:'Dokumen Dan Slide',g:'f',hair:'bun',hc:'#5b2f1c',skin:'#e2b38d',top:'#22242b',trim:'#5b8def',pants:'#4c5a74',smoke:1,desk:'docs',say:['Tulis Skrip Video','Kemas Dokumen','Semak Ejaan']},
{id:'slides',name:'Google Slides (Sofea)',role:'Slide Dan Laporan',dept:'Dokumen Dan Slide',g:'f',hair:'long',hc:'#17120f',skin:'#c98f66',top:'#22242b',trim:'#f0a93b',pants:'#6b5a45',vape:1,desk:'slides',say:['Susun Slide Laporan','Tukar Layout','Slide Dah Siap']},
{id:'guard',name:'Abang Guard (Razak)',role:'Jaga Lobi',dept:'Watak Tambahan',g:'m',hair:'cap',hc:'#1d2740',skin:'#8f5f3e',top:'#dfe3ea',trim:'#1d2740',pants:'#1d2740',smoke:1,desk:'guard',say:['Selamat Datang','Kereta Tu Baru Lap','Semua Selamat']},
{id:'pantry',name:'Kak Pantry (Kiah)',role:'Jaga Pantry',dept:'Watak Tambahan',g:'f',hair:'tudung',hc:'#5d7fb8',skin:'#b98459',top:'#e8dcc4',trim:'#5d7fb8',pants:'#4b4f5e',desk:'pantry',say:['Teh Tarik Siap','Jangan Lupa Basuh Cawan','Nasi Lemak Ada Lagi']}
];
const CHART=[
['Pengurusan',['Pengurusan']],
['Marketing',['Buat Video','Posting TikTok','Live TikTok','Iklan','Semak Dan Lapor']],
['Database',['Lead Masuk','Rekod Customer','Follow Up Customer','Fail Dan Poster','Dokumen Dan Slide','Pejabat']],
['Watak Tambahan',['Watak Tambahan']]];
// rect = [x0,z0,x1,z1]
const ROOMS=[
{n:'Bilik Boss Nabil',r:[0,0,7,9]},{n:'Bilik Alya',r:[7,0,11,9]},{n:'Bilik Mesyuarat',r:[11,0,18,9]},
{n:'Marketing',r:[18,0,29,9],p:3},{n:'Live TikTok',r:[29,0,33,9]},{n:'Studio Bergambar',r:[33,0,40,9]},
{n:'Database',r:[0,11.5,13,18.5],p:3},{n:'Pantry',r:[15,11.5,21,18.5]},{n:'Ruang Makan',r:[21,11.5,29,18.5]},{n:'Ruang Rehat Dan Game',r:[29,11.5,40,18.5],p:2},
{n:'Surau Lelaki',r:[0,20.5,6.5,27],p:2},{n:'Surau Perempuan',r:[6.5,20.5,13,27],p:2},{n:'Lobi',r:[13,20.5,25,27],p:2},
{n:'Tandas',r:[25,20.5,30,27]},{n:'Smoking Dan Vaping Room',r:[30,20.5,40,27],p:2}];
// Jadual ikut jam sebenar Malaysia: minit dalam hari, mod, nama
const DAY=[[0,'balik','Office Tutup'],[525,'kerja','Waktu Kerja'],[600,'mesyuarat','Mesyuarat Marketing'],[640,'kerja','Waktu Kerja'],[780,'makan','Makan Tengah Hari'],[817,'surau','Rehat Zohor'],[855,'kerja','Waktu Kerja'],[1000,'surau','Rehat Asar'],[1036,'rehat','Rehat Dan Main Game'],[1080,'malam','Shif Malam']];
const MODES=[['auto','Ikut Masa'],['kerja','Kerja','Waktu Kerja'],['mesyuarat','Mesyuarat','Mesyuarat Marketing'],['makan','Makan','Waktu Makan'],['surau','Surau','Waktu Surau'],['rehat','Rehat','Rehat Dan Main Game'],['balik','Balik','Office Tutup']];
// yang masih kerja lepas 6 petang
const NIGHT=['nabil','guard','hyper','eleven','higgs','zernio','live','windsor','slides','borang'];
// Aktiviti sama-sama: k = tempat ikut turutan (kalau penuh, guna yang seterusnya), who = siapa dipilih mula-mula
const TEAM_M=['Buat Video','Posting TikTok','Live TikTok','Iklan','Semak Dan Lapor'],TEAM_D=['Lead Masuk','Rekod Customer','Follow Up Customer','Fail Dan Poster','Dokumen Dan Slide','Pejabat'];
const ACTS=[
{id:'surau',n:'Duduk Surau',k:p=>['surau'+p.g],who:()=>1,cam:[6.5,24,24]},
{id:'smoke',n:'Lepak Rokok Dan Vape',k:()=>['smoke'],who:p=>p.smoke||p.vape,only:p=>p.smoke||p.vape,note:'Yang Tak Hisap Tak Disenaraikan.',cam:[35,23.8,19]},
{id:'makan',n:'Makan Ramai-Ramai',k:()=>['makan','kopi'],who:()=>1,cam:[24,15.3,24]},
{id:'kopi',n:'Minum Kopi',k:()=>['kopi','makan'],who:p=>p.dept==='Pengurusan'||TEAM_M.includes(p.dept),cam:[21,15,22]},
{id:'game',n:'Main Game',k:()=>['ps','karom','pingpong','arked','tonton'],who:()=>1,cam:[34.5,15.3,20]},
{id:'mesyuarat',n:'Mesyuarat Semua',k:p=>p.id==='alya'?['present','meet']:['meet','meetb'],who:()=>1,cam:[14.5,5,18]},
{id:'gambar',n:'Bergambar Di Studio',k:()=>['gambar'],who:()=>1,cam:[36.7,1.6,17.5,.4]}];
