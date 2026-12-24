#!/bin/sh
# Gabung a.css + a.js ke dalam index.html
cd "$(dirname "$0")" && { cat <<'H'
<!DOCTYPE html>
<html lang="ms">
<head>
<meta charset="utf-8">
<title>Duit kita</title>
<meta name="claude:search" content="Buku duit peribadi untuk dua orang, dibuat untuk telefon: rekod duit masuk, duit keluar dan pindahan antara akaun, tengok baki setiap bank, bil bulan ini, komisen yang belum masuk dan boleh belanja berapa sehari. Papan nombor dengan butang wang kertas ringgit, carta aliran duit dan hasil enam bulan. Money tracker, expense tracker, budget app, personal finance dashboard in Malay.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;700;800&display=swap">
<style>
H
cat a.css; cat <<'H'
</style>
</head>
<body>
<div id="app"></div>
<nav hidden aria-label="Menu utama"><div><button data-a="tab" data-v="utama"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>Utama</button><button data-a="tab" data-v="rekod"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h.01M3 18h.01M3 6h.01M8 12h13M8 18h13M8 6h13"/></svg>Rekod</button><button class="add" data-a="add"><i><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M12 5v14"/></svg></i>Tambah</button><button data-a="tab" data-v="hasil"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 3v16a2 2 0 0 0 2 2h16M18 17V9M13 17V5M8 17v-3"/></svg>Hasil</button><button data-a="tab" data-v="akaun"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/></svg>Akaun</button></div></nav>
<dialog aria-label="Isi maklumat"></dialog>
<div id="toast" role="status" hidden></div>
<script>
H
cat a.js; printf '</script>\n</body>\n</html>\n'; } > index.html
