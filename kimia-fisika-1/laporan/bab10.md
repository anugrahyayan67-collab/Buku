**Astra 07 · TINJAU.** Angka dan nomor gambar terbaru tersedia di laporan/ASTRA-07.md, log di laporan/cek-07/. Waktu muncul kristal, habisnya cairan, pembacaan balik garis fase, skala grafik, komposisi fase dan luas puncak.

## Laporan terdahulu

# Bab 10 · Astra 06 · TINJAU

Naskah dan soal versi Astra 05 dipertahankan. Kartu memperoleh contoh tambahan untuk menguji penalaran. Hasil pemeriksaan ulang otomatis berada di cek-06. Untuk bukti sumber dan telaah mandiri yang masih terbuka, gunakan serah/bab10.md dan sumber/bab10.md. Arahan di bawah merupakan riwayat pengerjaan.

---

**Perkembangan Astra 05** — Lihat laporan/ASTRA-05.md dan cek-astra/struktur.txt. Status TINJAU. 

---

## Riwayat Induk 02

# Laporan Bab 10 (dikerjakan Claude)

## Hasil membaca (diperbarui 22 Desember 2026, putaran kedua)

| Sumber | Status |
|---|---|
| `PANDUAN-SEPTIAN.md`, termasuk kedua lampiran | dibaca utuh, sesudah putaran pertama selesai. Lampiran dibaca sebagai salinan Markdown; dokumen Word aslinya dibaca lewat konversi teks |
| `RANCANGAN-Rev04.txt` | dibaca utuh sebelum putaran kedua; pada putaran pertama hanya kartunya |
| Standar narasi, audit, visual, gaya bahasa, cara mengajar | dibaca utuh; bagian awal cara mengajar baru dibaca pada pendalaman |
| Bahan lama Bab 8 (isi, soal, kunci, pembahasan) | dibaca utuh |
| Gambar lama Bab 8 | skripnya dibaca; gambarnya tidak dibuka satu per satu karena semuanya digambar ulang |
| Bab 9 dan Bab 11 | hanya kartunya; naskah barunya belum ada. Rujukan ke 9.4, 9.5, 9.6, 9.9 perlu dicek setelah Bab 9 jadi |
| Riwayat telaah Analitik | dibaca sebagian; nomor soal dan statusnya tidak diimpor |

**Keputusan dari rancangan yang tidak terlihat di kartu.** Halaman 13 menanyakan apakah di titik potong jumlah mol uap dan cairan harus sama. Itu menjadi "Berapa banyak zat dalam setiap fase?" dan Contoh 10.5 di 10.2. Halaman 14 meminta penutup bab menyebut data yang masih diperlukan. Itu diterapkan di "Menuju bab berikutnya".

**Penerapan contoh 4.12.** Versi B dan C mengikuti satu percobaan dan menyatakan sampai di mana kesimpulan berlaku. Di "Dari titik potong ke garis pada peta" (10.2) kita sekarang tetap pada CO₂ 217 K, menurunkan tekanannya, dan menghitung perubahan setiap potensial kimia sebelum menyimpulkan mengapa cairan hilang.

## Evaluasi terhadap PANDUAN-SEPTIAN.md

| Temuan pada naskah putaran pertama | Bagian panduan | Tindakan |
|---|---|---|
| Penjelasan Gambar 10.3 memakai $RT\ln(p_2/p_1)$ tanpa asal-usul dan meloncat ke kesimpulan | 4 | ditulis ulang dengan perubahan padatan, cairan, dan gas pada satu suhu |
| Penalaran Clapeyron belum menyebut basis per mol pada langkah penentu, belum dikaitkan dengan gambar, dan belum menjelaskan arah untuk zat yang memuai | 5, 10 | satuan dibawa, dicek pada Gambar 10.4, arah sebaliknya dijelaskan |
| Pertanyaan titik didih di gunung membuka 10.4 tetapi baru dijawab setelah tiga topik lain | 4 | urutan 10.4 diubah |
| Contoh tabung CO₂ menarik kesimpulan tentang batas pengisian yang aman | 6, 10 | diubah menjadi latihan membaca massa jenis, dengan batas pemakaiannya |
| Anjuran operasional batu didih | 6 | dibatasi pada penjelasan sebabnya |
| Turunan parsial, logaritma, $dp/p = d\ln p$, dan turunan kedua $G_\text{m}$ dianggap sudah dikuasai | 3 | bekal singkat di Prasyarat dan penjelasan di tempat |
| Jalur baca belum membedakan pembacaan pertama, pendalaman, dan pencarian | 3 | tiga jalur ditulis |
| Zat "memilih" fase dan cairan "ingin" memuai | lampiran 1 | diganti dengan perubahan yang dapat diamati |
| Pengurangan "satu persamaan menghapus satu pilihan" tanpa alasan | 5 | dijelaskan lewat garis didih |
| Model pada Gambar 10.11 tidak disebut persamaannya | 6 | persamaan ditulis |

**Yang masih terbuka.** (1) Volume lebur benzena 10,3 cm³ mol⁻¹ belum ditemukan sumbernya; dampaknya pada Contoh 10.8 dan satu soal. (2) ΔH timah 2,09 kJ mol⁻¹ hanya didukung tabel pengajaran, dan nilai kalorimetri baru mungkin berbeda; dampaknya pada Contoh 10.3 dan satu soal. (3) Data raksa, iodin, eter, toluena, dan grafit–intan (ΔS) pada soal belum dicek. (4) Massa jenis CO₂ padat hanya memengaruhi kemiringan garis leleh Gambar 10.8. (5) Bab ini diuji mandiri oleh penulisnya, belum ditelaah pihak lain. Status: **TINJAU**, belum LULUS.

## Catatan putaran pertama

**Peta.** Bab lama 8.1–8.9 menjadi 10.1–10.8. Subbab air dan CO₂ disatukan di 10.5. Rincian 242 butir ada di `kerja/bab10.csv`.

**Ditulis baru.** Pembuka dua silinder es kering (kartu), Gambar 10.1, Gambar 10.2 (es dan air dihitung), Gambar 10.3 (pasangan μ–T dan p–T dengan sumbu suhu sama), Jalur baca, Jejak ilmuwan Thomson, dua Otak-atik, kotak Awas tentang pemanasan dan pendidihan, serta baris transisi λ pada Gambar 10.10. Semua gambar digambar ulang dari data dengan palet buku ini.

**Pendalaman di luar kartu.** Cairan lewat panas dan batu didih; polimorf obat; jumlah zat tiap fase dalam wadah tertutup; pengaruh tekanan pada tekanan uap; penalaran Clapeyron dengan angka sebelum diferensial; grafit–intan; entalpi penguapan yang berubah beserta tabel galat; persamaan Antoine; cara mengukur tekanan uap; kelembapan dan titik embun; batas pengisian tabung CO₂; tabel titik tripel dan kritis enam zat; kekecualian helium; kompresibilitas di titik kritis; cara menghitung komponen; penurunan persamaan Ehrenfest; parameter keteraturan. Jumlah akhir: 25 contoh, 11 gambar, 87 soal, 11 pembahasan.

**Yang dikoreksi dari naskah lama**
- Rujukan "persamaan (8.4)" untuk Clapeyron di bagian orde kedua seharusnya (8.3).
- "Urutan padat, cair, gas selalu sama" tidak berlaku di bawah tekanan titik tripel. Kalimatnya diganti.
- Es pada −5 °C meleleh di sekitar 600 bar, bukan 670 bar. Garis lurus sudah meleset 12 % di sana dan 22 % pada −10 °C.
- Tekanan Hellas 1155 Pa tidak ditemukan sumbernya, diganti sekitar 1200 Pa. Ditambahkan bahwa hitungan itu hanya menyangkut pendidihan.
- Kesesuaian suhu kritis van der Waals dengan data tidak dapat dipakai sebagai bukti, karena *a* dan *b* dihitung dari data kritis.
- Soal benzena memakai ΔH 10,59, sedangkan contohnya 9,87. NIST memberi 9,87.
- Jawaban kuis tentang titik kritis diperbaiki. Titik itu adalah ujung sinambung garis orde pertama.
- Perbandingan 220 J mol⁻¹ dengan *RT* sebagai alasan air dingin-lewat bertahan dihapus. Penghalangnya adalah pembentukan inti.

**Dikeluarkan.** Es VII di bulan-bulan planet, penyemaian awan dengan perak iodida, porsi hujan Bergeron menurut wilayah, aturan "laju dua kali setiap 10 °C", dan nilai "terukur" yang tidak ditemukan sumbernya.

**Usul untuk bab lain.** Bab 9: pertanyaan lama nomor 11, "mengapa setiap zat akhirnya menguap", perlu diganti sesuai kartu Bab 10. Bab 9 harus memberi $\Delta_\text{vap}G^\circ = 8{,}55$ kJ mol⁻¹ untuk air di 9.9. Bab 18: ukuran inti kritis dirujuk dari 10.1.

**Uji.** `gerbang.py 10` lolos. Angka materi di `alat/hitung_bab10.py`, kunci soal di `alat/hitung_soal10.py`. Ini uji ulang mandiri, belum pemeriksaan oleh orang lain.

**Lanjut dari sini.** Dibaca Septian. Data berstatus "belum terverifikasi" di `sumber/bab10.md` dicek bersama Lampiran C.

## Polesan 22 Desember 2026 (atas permintaan Septian)

| Lokasi | Simpulan keliru atau kekurangan | Alasan yang ditambahkan | Keadaan yang diubah |
|---|---|---|---|
| 10.5 | "Tarikan CO₂ lemah" dipakai sebagai alasan tekanan tripel yang tinggi. Argon, yang tarikannya lebih lemah, membantahnya | Letak titik leleh terhadap suhu kritis zat itu sendiri | Enam zat dalam tabel |
| Akhir bab | 24 pertanyaan konsep tanpa alasan jawaban | Alasan untuk semuanya | disebut di tiap jawaban |

Data timah, raksa, toluena, eter, entropi es dan air, grafit–intan diperiksa. Rinciannya di sumber/bab10.md. Pemeriksaan mandiri. Status tetap TINJAU.
