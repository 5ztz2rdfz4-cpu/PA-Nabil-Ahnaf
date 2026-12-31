// Carta organisasi: poster 26 Dis 2026, ditambah carta SALAM AI TEAM 10 Dis 2026 (Alya, Canva, Gmail, Mira, Arif).
// desk = kunci meja dalam build.js. Ayat "say" ialah contoh sahaja, bukan data sebenar.
const PEOPLE=[
{id:'nabil',name:'Nabil Ahnaf',role:'Founder Salam Automobile',dept:'Pengurusan',g:'m',hair:'short',hc:'#17130f',skin:'#c99468',top:'#1b1c21',trim:'#e2aa45',pants:'#1b1c21',suit:1,desk:'nabil',say:['Semak Closing Hari Ni','Luluskan Content','Call Customer Jap']},
{id:'alya',name:'Alya (Claude)',role:'Ketua Operasi AI',dept:'Pengurusan',g:'f',hair:'tudung',hc:'#d98f6a',skin:'#e0b08a',top:'#26282f',trim:'#d98f6a',pants:'#3a3c45',desk:'alya',say:['Agih Kerja Ikut Unit','Semak Hasil Team','Lapor Pada Boss Nabil']},
{id:'hyper',name:'HyperFrames',role:'Bina Dan Edit Video',dept:'Buat Video',g:'m',hair:'curly',hc:'#2a1a12',skin:'#a9744c',top:'#22242b',trim:'#4fb7d6',pants:'#4c5a74',vape:1,headset:1,desk:'hyper',say:['Render Video 9:16','Susun Timeline','Tambah Teks 3D']},
{id:'eleven',name:'ElevenLabs',role:'Suara Dan Voiceover',dept:'Buat Video',g:'f',hair:'long',hc:'#3a2116',skin:'#e3b48f',top:'#22242b',trim:'#f0ead8',pants:'#2c2e36',headset:1,desk:'eleven',say:['Rakam Voiceover','Satu, Dua, Tiga, Test','Tukar Nada Suara']},
{id:'canva',name:'Canva',role:'Poster Dan Template',dept:'Buat Video',g:'f',hair:'tudung',hc:'#8e6bc4',skin:'#d9a67c',top:'#22242b',trim:'#8e6bc4',pants:'#54466b',desk:'canva',say:['Siapkan Cover TikTok','Betulkan Warna Emas','Export Poster']},
{id:'zernio',name:'Zernio',role:'Jadual Dan Posting TikTok',dept:'Posting TikTok',g:'m',hair:'short',hc:'#1b1512',skin:'#d3a077',top:'#22242b',trim:'#ef6f56',pants:'#6b5a45',vape:1,desk:'zernio',say:['Jadualkan Post 8.30 Malam','Cari Slot Kosong','Video Dah Naik']},
{id:'live',name:'Live Calculator',role:'Kira Loan Masa Live',dept:'Live TikTok',g:'f',hair:'tudung',hc:'#e7c9c0',skin:'#e4b590',top:'#22242b',trim:'#e7c9c0',pants:'#3a3c45',desk:'live',say:['Assalamualaikum Semua','Kira Bulanan Sekejap','Comment Model Kereta']},
{id:'ads',name:'TikTok For Business',role:'Urus Iklan Dan Kempen',dept:'Iklan',g:'m',hair:'short',hc:'#120f0d',skin:'#8f5f3e',top:'#22242b',trim:'#5fd0c5',pants:'#2c2e36',glasses:1,desk:'ads',say:['Semak Bajet Iklan','Test Hook Baru','Audience Semenanjung']},
{id:'windsor',name:'Windsor.ai',role:'Semak Dan Lapor Prestasi',dept:'Semak Dan Lapor',g:'f',hair:'bun',hc:'#24160f',skin:'#dba880',top:'#22242b',trim:'#6fa8ff',pants:'#4b4f5e',glasses:1,desk:'windsor',say:['Siapkan Laporan','Banding Dua Akaun','Graf Minggu Ni']},
{id:'borang',name:'Borang Website',role:'Terima Lead Masuk',dept:'Lead Masuk',g:'m',hair:'short',hc:'#2b1b12',skin:'#b88257',top:'#22242b',trim:'#8fc46a',pants:'#6b5a45',smoke:1,desk:'borang',say:['Lead Baru Masuk','Semak Nombor Telefon','Hantar Ke Database']},
{id:'sheets',name:'Google Sheets',role:'Rekod Customer',dept:'Rekod Customer',g:'f',hair:'tudung',hc:'#3f8f6b',skin:'#cf9a70',top:'#22242b',trim:'#3f8f6b',pants:'#32473f',desk:'sheets',say:['Kemas Kini Status','Isi Tarikh Delivery','Susun Database']},
{id:'cal',name:'Google Calendar',role:'Follow Up Customer',dept:'Follow Up Customer',g:'f',hair:'pony',hc:'#4a2a1a',skin:'#e6ba96',top:'#22242b',trim:'#f2c14e',pants:'#39455e',desk:'cal',say:['Reminder Follow Up','Jadual Live Esok','Birthday Customer']},
{id:'drive',name:'Google Drive',role:'Simpan Semua Fail',dept:'Fail Dan Poster',g:'m',hair:'songkok',hc:'#141418',skin:'#a06d47',top:'#22242b',trim:'#f2c14e',pants:'#2c2e36',desk:'drive',say:['Simpan Fail Video','Kemas Folder','Mana Logo Rasmi Tadi']},
{id:'poster',name:'Sistem Poster Loan',role:'Poster Lulus Dan Delivery',dept:'Fail Dan Poster',g:'m',hair:'curly',hc:'#1c1410',skin:'#c78f63',top:'#22242b',trim:'#e2aa45',pants:'#4c5a74',desk:'poster',say:['Poster Loan Lulus Siap','Print Poster Delivery','Tukar Gambar Customer']},
{id:'gmail',name:'Gmail',role:'Jaga Email',dept:'Pejabat',g:'f',hair:'tudung',hc:'#b7463f',skin:'#dcab84',top:'#22242b',trim:'#b7463f',pants:'#3a3c45',desk:'gmail',say:['Balas Email','Tapis Inbox','Ada Email Bank']},
{id:'mira',name:'Mira (Gemini)',role:'Direhatkan',dept:'Bangku Simpanan',g:'f',hair:'long',hc:'#5a3420',skin:'#e8bf9d',top:'#5871c9',trim:'#f6efe0',pants:'#2c2e36',say:['Turn Aku Pulak','Tunggu Kena Panggil','Rehat Dulu']},
{id:'arif',name:'Arif (ChatGPT)',role:'Direhatkan',dept:'Bangku Simpanan',g:'m',hair:'short',hc:'#1b1512',skin:'#bd8759',top:'#4b8a74',trim:'#f6efe0',pants:'#4b4f5e',smoke:1,say:['Satu Game Lagi','Bila Nak Masuk Kerja Ni','Aku Menang']},
{id:'guard',name:'Abang Guard',role:'Jaga Lobi',dept:'Watak Tambahan',g:'m',hair:'cap',hc:'#1d2740',skin:'#8f5f3e',top:'#dfe3ea',trim:'#1d2740',pants:'#1d2740',smoke:1,desk:'guard',say:['Selamat Datang','Kereta Tu Baru Lap','Semua Selamat']},
{id:'pantry',name:'Kak Pantry',role:'Jaga Pantry',dept:'Watak Tambahan',g:'f',hair:'tudung',hc:'#5d7fb8',skin:'#b98459',top:'#e8dcc4',trim:'#5d7fb8',pants:'#4b4f5e',desk:'pantry',say:['Teh Tarik Siap','Jangan Lupa Basuh Cawan','Nasi Lemak Ada Lagi']}
];
const CHART=[
['Pengurusan',['Pengurusan']],
['Marketing',['Buat Video','Posting TikTok','Live TikTok','Iklan','Semak Dan Lapor']],
['Database',['Lead Masuk','Rekod Customer','Follow Up Customer','Fail Dan Poster','Pejabat']],
['Bangku Simpanan',['Bangku Simpanan']],
['Watak Tambahan',['Watak Tambahan']]];
// rect = [x0,z0,x1,z1]
const ROOMS=[
{n:'Bilik Boss Nabil',r:[0,0,7,9]},{n:'Bilik Alya',r:[7,0,11,9]},{n:'Bilik Mesyuarat',r:[11,0,18,9]},
{n:'Marketing',r:[18,0,29,9],p:3},{n:'Live TikTok',r:[29,0,33,9]},{n:'Academy: Akan Datang',r:[33,0,40,9]},
{n:'Database',r:[0,11.5,13,18.5],p:3},{n:'Pantry',r:[15,11.5,21,18.5]},{n:'Ruang Makan',r:[21,11.5,29,18.5]},{n:'Ruang Rehat Dan Game',r:[29,11.5,40,18.5],p:2},
{n:'Surau Lelaki',r:[0,20.5,6.5,27],p:2},{n:'Surau Perempuan',r:[6.5,20.5,13,27],p:2},{n:'Lobi',r:[13,20.5,25,27],p:2},
{n:'Tandas',r:[25,20.5,30,27]},{n:'Smoking Room',r:[30,20.5,35,27],p:2},{n:'Vaping Room',r:[35,20.5,40,27],p:2}];
// minit dalam hari, mod, nama
const DAY=[[525,'kerja','Waktu Kerja'],[600,'mesyuarat','Mesyuarat Marketing'],[640,'kerja','Waktu Kerja'],[780,'makan','Makan Tengah Hari'],[817,'solat','Solat Zohor'],[855,'kerja','Waktu Kerja'],[1000,'solat','Solat Asar'],[1036,'rehat','Rehat Dan Main Game'],[1080,'balik','Office Tutup'],[1125,'next','']];
const MODES=[['kerja','Kerja',640],['mesyuarat','Mesyuarat',600],['makan','Makan',780],['solat','Solat',817],['rehat','Rehat',1036],['balik','Balik',1080]];
