# Bab 11 · Potensial kimia dan komposisi

**Status dan versi.** Dasar Astra 06, 22 Desember 2026, Claude. **PROSES.** Pembuka dan subbab 11.1–11.4 sudah ditulis, belum dibaca ulang. Subbab 11.5–11.9 dan akhir bab belum ada.

**Hasil yang perlu dipertahankan.** `bab11/a-komposisi.md` dan `b-singgung.md`. Volume etanol–air dihitung ulang dari tabel massa jenis (`sumber/etanol-air.csv`), karena kurva lama tidak memuat nilai terendah etanol di dekat x = 0,06. Label contoh, gambar, dan persamaan masih sementara (`11.nA`, `11.gA`, `11.eA`); nomori dengan `alat/nomor.py` setelah semua subbab ada. Tiga belas gambar sudah dibuat di `bab11/fig` dan dilihat sekali; empat di antaranya diubah letak labelnya sesudah itu dan perlu dilihat lagi.

**Bukti dan batas pemeriksaan.** Angka dari `alat/hitung_bab11.py`, uji mandiri. Volume pencampuran pada x = 0,082 memberi −0,420 cm³/mol, sama dengan Marsh dan Richards 1980 (dari ringkasan pencarian). Selisih etanol pada x = 0,038 memberi −5,31, di sana −5,23.

**Sumber yang sudah ditelusuri, belum disusun menjadi sumber/bab11.md.**
- Tabel etanol–air 25 °C: Wikipedia, Ethanol (data page), dibuka; asal primernya belum dicek.
- V° MgSO₄ −7,38 dan NaCl 16,619 cm³/mol: Krumgalz dkk. 1996, srd.nist.gov/jpcrdreprint/1.555981.pdf, dibuka. Nilai lama −1,4 diganti.
- Aktivitas air laut 0,9813: water.lsbu.ac.uk, dari ringkasan pencarian.
- Gas paru-paru 100/40/40/45 mmHg: pressbooks.lib.vt.edu, dari ringkasan.
- Asam sulfat: tabel kalor integral (Felder Tabel B.11), hanya dari salinan pihak ketiga; belum primer.
- Albumin v̄ 0,733: lembar produk Sigma, dari ringkasan. IgG, mioglobin, dan iodin 85 belum terverifikasi.
- Gibbs dan Lewis 1901: halaman Wikipedia dibuka.

**Lanjut dari sini.** Tulis 11.5 (Gambar lintasan), 11.6 (jelaskan mengapa titik ekstrem kedua kurva pada Gambar 11.gD berimpit), 11.7 (membran, mu-komposisi, phi, mu-fugasitas; van der Waals salah arah untuk N₂ pada 200 bar, φ 0,93 lawan acuan 1,008), 11.8 (entalpi-model, asam-sulfat), 11.9 (sentrifus), Menuju bab berikutnya. Label contoh 11.nR dirujuk Jalur baca untuk pemeriksaan data Gibbs–Duhem di 11.6. Lalu akhir bab, `kerja/bab11.csv`, sumber, laporan dengan catatan hasil membaca, dan gerbang.
