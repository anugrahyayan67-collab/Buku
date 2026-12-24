# Bab 4 · kelompok 04 · §§4.7–4.8

KL-T03-R1, pemeriksa G4. Baca ulang uraian dari akhir §4.6 ke awal §4.9, pertanyaan dan kunci, bandingkan dengan Lampiran C.1, audit/putaran2/Bab-04.csv serta alat/hitung_bab04.py, hitung_contoh04b.py dan hitung_soal04.py. Hitungan ulang numerik pada 25 °C, model ideal, Kw = 10⁻¹⁴. Hasil lama sudah terlihat dalam konteks bersama, sehingga ini uji ulang dari data masukan dengan persamaan neraca yang juga digunakan audit lama. Dipakai pencarian akar positif dengan metode Brent untuk y − Kw/y − c = 0 (kuat) dan y − Kw/y − FK/(K+y) = 0 (lemah), y kadar H⁺ atau OH⁻, c kadar kelebihan ekuivalen, angka konsentrasi dalam M. Perbedaan digit terakhir diterima bila pelajar dapat menelusurinya ke pembulatan tetapan atau pendekatan yang teruji.

## Temuan dan uji ulang

- G4-01. §4.7, soal 37. Istilah efek perataan baru muncul di kunci. Ditambahkan penalaran HCl dan HClO₄ pada kadar sama. Cocok dengan IUPAC Gold Book ed. 2 v2.3.3, [L03506](https://old.goldbook.iupac.org/html/L/L03506.html), rekomendasi 1994 hlm. 1135. [Chem1, §13.7](https://chem.libretexts.org/Bookshelves/General_Chemistry/Chem1_%28Lower%29/13%3A_Acid-Base_Equilibria/13.07%3A_Exact_Calculations_and_Approximations), persamaan 1-6 dan 3-8, menguatkan bentuk neraca HCl dan anion asam lemah. Hitungan diturunkan kembali tanpa mengandalkan angka contoh di laman itu.
- G4-02. §4.7, (4.10), Contoh 4.12, tabel dan Gambar 4.5. Pada 10⁻², 10⁻⁴, 10⁻⁶, 10⁻⁸ M diperoleh pH 2,000000, 4,000000, 5,995721, 6,978294. H⁺ − OH⁻ kembali ke c. Saat c → 0, pH → 7. Diperjelas arah pengenceran, ketelitian tabel, sumbu log relatif terhadap 1 M dan legenda.
- G4-03. §4.7, Contoh 4.13, kotak Strategi. Jembatan ke campuran semula hilang. Neraca Na⁺ dan Cl⁻ menjelaskan tanda selisih dan volume akhir. Kelebihan 0,500 mmol dalam 45,00 atau 55,00 mL menghasilkan pH 1,954243 dan 11,958607. Jika sama mol, pH 7,00. Strategi kini meminta komponen kekal dan persamaan independen.
- G4-04. §4.8, (4.11)–(4.13), Contoh 4.14 dan Gambar 4.6. Bedakan x = [A⁻] dari [H⁺] serta fraksi penguraian dari galat. Asetat 0,100 dan 0,0010 M memberi pH 2,881354 dan 3,907186. Derajat penguraian 1,314 dan 12,383 %, galat akar 0,664 dan 6,833 %. Sumbu diubah menjadi konsentrasi analitis. Pada kedua grafik, kurva, label, tanda, skala dan keterangan diperiksa pada pratinjau warna awal dan abu-abu hasil regenerasi. Skrip alat/gambar/bab04.py bagian 5–6 memuat larik model. Font cadangan untuk keluarga cursive muncul dalam log skrip, tanpa kerusakan label terlihat.
- G4-05. §4.8, HCN. Diturunkan hubungan untuk autoionisasi, diuji pengabaian Ka terhadap h. Neraca lengkap memberi h = 2,6806143 × 10⁻⁷ M, pH 6,571766. Pengabaian air memberi pH 6,603804 dan merendahkan h sekitar 7,1 %. Contoh 4.15 kini menguji basa lemah dari neraca. [OH⁻] = 0,001315789 M, pH 11,119186. Galat akar 0,664 %.
- G4-06. Jawaban kuis 4.7 kini memuat perbandingan yang diminta. KOH 11,30103 dan HNO₃ 6,892527, cara sederhana untuk HNO₃ 7,30103. Kuis 4.8 dipertahankan, HF memberi pH 2,640211, α 22,898 %, galat akar 13,885 %.

## Rubrik pemeriksaan konsep dan soal

| Butir | Keputusan, pemeriksaan dan hasil |
|---|---|
| Konsep 16 | Diperjelas suhu dan sistem. Pada pH 8, [H⁺] < [OH⁻] padahal Cl⁻ menuntut selisih positif. |
| Konsep 17 | Neraca massa menetapkan jumlah komponen. Kenetralan listrik membatasi perbandingan ion. Terima contoh HCl. |
| Konsep 18 | Pengenceran dua kali kini eksplisit. Q menjadi Ka/2, α naik, [H⁺] akhir turun karena F = x + x²/Ka meningkat monoton terhadap x. |
| Konsep 19 | Pertahankan F − x bila α besar. Pulihkan OH⁻ bila air berarti. Kedua syarat bisa gagal bersamaan. |
| 34 | Satu proton vs dua OH⁻ per satuan rumus. HNO₃ 1,602060 dan Ca(OH)₂ 11,778151. |
| 35 | Diperjelas presisi. Pengenceran 1000 kali memberi pH 3,9999996. |
| 36 [P] | Dikembangkan neraca dua tanda. HCl 6,617224, NaOH 7,107473, taksiran sederhana keduanya 6,698970. |
| 37 | H₃O⁺ dalam air, efek perataan, lihat G4-01. |
| 38 | Format, pH 2,535906, α 5,823 %, galat 3,045 %. Diperjelas batas kuadrat. |
| 39 | HOCl, pH 4,614834, α 0,1214 %. Akar memadai. |
| 40 [P] | Diperjelas acuan galat, angka per langkah dan pengaruh Ka/F. HNO₂ dan kloroasetat memberi 2,806736 dan 2,512864, galat konsentrasi 20,569 dan 20,125 %. Pakai Ka cetak pada C.1. |
| 41 | Ka = 1,84458 × 10⁻⁵ dan pKa = 4,73410. Kedekatan dengan asetat tidak unik. Batas identifikasi kini ditanyakan. |
| 42 | Ditambahkan asal Kb. Dengan Ka metilamonium, pH 11,805735 dan fraksi terprotonasi 6,393 %. |
| 43 | Kunci mengakomodasi dua pembulatan. Ka piridinium 5,89 × 10⁻⁶ memberi pH 8,614981. Dengan pKa 5,23 dan air diperoleh 8,615038. |
| 44 | Fenol, pH 6,847050. OH⁻ menyeimbangkan 49,44 % muatan positif. Kunci kini memakai neraca, tanpa mengidentifikasi asal proton individu. |

**Terbuka untuk koordinator.** Angka 0,14221664 % pada audit baris 4.44 adalah 100[H⁺]/F, bukan derajat penguraian. Nilai 100[A⁻]/F = 0,07190138 %. Demikian pula kolom ketiga keluaran weak pada 38–40 dan kolom kedua keluaran base pada 42–43 perlu ditafsirkan sebagai rasio konsentrasi ion H⁺ atau OH⁻ terhadap F. Perjelas label dalam skrip bersama angka.py saat integrasi. Sumber eksperimen asli tiap tetapan C.1 dan cetak fisik belum diverifikasi. Tidak ada perubahan sumber lintas bab.
