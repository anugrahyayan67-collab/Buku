# Progres telaah Bab 5–18 (Claude)

- Kode pekerjaan: POLES-05-18 (pemolesan kalimat + cek ulang angka)
- Versi asal: Induk 03 (commit 254247d)
- Mode: poles bahasa per subbab, angka dihitung ulang dengan Python sebelum kalimat yang memuat angka diubah; label, persamaan, dan struktur tidak diubah.
- Catatan: pemolesan Bab 4 sempat dibuat lalu dibatalkan atas permintaan penyusun (mulai dari Bab 5).

## Bab 5 — selesai dipoles
- Berkas berubah: bab05/a-sistematis.md, b-kelarutan.md, c-penyangga.md, d-poliprotik.md, e-diagram.md.
- Koreksi isi: "ion netral" → spesies tidak bermuatan; [H⁺] "sepuluh juta" → "enam juta" kali; *K*sp "ribuan" → "ratusan sampai jutaan" kali; perbandingan pengenceran vs penambahan basa kuat pada NaH₂PO₄; Perkiraan Contoh 5.20 diisi taksiran angka.
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.
- Temuan terbuka: tidak ada. Teks akhir bab (_akhir.md) belum dipoles.

## Bab 6 — selesai dipoles
- Berkas berubah: bab06/a-dasar.md, b-golongan.md, c-golongan.md, d-anion.md, e-modern.md ("coklat" → "cokelat").
- Koreksi isi: Fe³⁺ "direduksi" oleh H₂S (rumusan sempat keliru saat poles, sudah dibetulkan); Na perlu uji nyala (Contoh 6.4); Sn/Cd terbawa ke golongan III (Contoh 6.6); Mn tetap mengendap sebagai MnS; hidrolisis Al³⁺ menjelaskan pH 3; Perkiraan Contoh 6.12 ditulis ulang; ICP-MS "ribuan kali" lebih encer.
- Semua angka Contoh 6.1–6.14 yang disentuh dihitung ulang dengan Python (lihat kartu Bab-06).
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.

## Bab 7 — selesai dipoles
- Berkas berubah: bab07/a-dasar.md, b-endapan.md, c-prosedur.md, d-pengendap.md.
- Koreksi isi: volume DMG untuk 0,2 g Ni (≈ 120 mL dengan kelebihan 50 %, bukan "mendekati 150 mL"); rasio pencucian 3 × 20 mL vs 1 × 60 mL ≈ 570 kali (bukan 560); urea 0,90 g dinyatakan batas bawah; tambahan alasan AlCl₃ tidak dipakai sebagai penggumpal, alasan O dihitung dari selisih, dan catatan metode alternatif untuk sulfat kadar rendah.
- Semua angka Contoh 7.1–7.19 yang disentuh dihitung ulang dengan Python.
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.

## Bab 8 — selesai dipoles
- Berkas berubah: bab08/a-gagasan.md, b-baku.md, c-kurva.md.
- Koreksi isi: κ pada 12 mL (Contoh 8.17) 1,572 → 1,571 (1,57148); butir Inti Bab 8 tentang waktu paruh yang tercantum dua kali digabung; Contoh 8.12 menyatakan 100,10 % mustahil; Contoh 8.16 menyebut pH 9 baru tercapai 2 % lewat ekuivalen pada larutan encer; Contoh 8.18 menyebut titik lengkungan yang tidak dipakai regresi dan arah galat kedua perpotongan.
- Semua angka Contoh 8.1–8.21 yang disentuh dihitung ulang dengan Python (termasuk penyelesaian numerik neraca muatan Contoh 8.18).
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.

## Bab 9 — selesai dipoles
- Berkas berubah: bab09/a-indikator.md, b-lemah.md, c-poliprotik.md, d-terapan.md.
- Koreksi isi: contoh indikator untuk titrasi NaOH dengan HCl (jingga metil diganti merah metil/biru bromtimol karena titik akhirnya ±0,3 mL terlambat); penangkap asam borat diberi alasan K ≈ 1; tambahan penjelasan efek perataan/pembeda (HClO₄ > HCl dalam asam asetat) dan muai asam asetat; kalimat azeotrop HCl dirujuk ke Bab 15.
- Semua angka Contoh 9.1–9.20, tabel kurva, dan Kuis 9.6 dihitung ulang dengan Python (persamaan induk neraca muatan, pelarut brentq); tidak ditemukan galat angka.
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.

## Bab 10 — selesai dipoles
- Berkas berubah: bab10/a-kurva.md, b-metode.md.
- Koreksi isi: taksiran galat Mohr tanpa neraca amonia (Contoh 10.13) +20 % → +19 % (dihitung 18,9 %); ditambah batas pH praktis Mohr (±10, ±7 bila ada amonium), alasan Mohr tidak dipakai pada kecap, peran nitrat yang lemah teradsorpsi, asal faktor klorinitas 1940, dan perbandingan ketelitian titrasi langsung vs balik.
- Semua angka Contoh 10.1–10.23, tabel Otak-atik, dan regresi Gran dihitung ulang dengan Python; tidak ditemukan galat angka di teks utama.
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.

## Bab 11 — selesai dipoles
- Berkas berubah: bab11/a-kelat.md, b-kurva.md, c-terapan.md.
- Koreksi isi: tidak ada angka yang salah. Ditambahkan penjelasan bahwa β₄ dan β₂ mempunyai pangkat konsentrasi berbeda (perbandingan efek kelat perlu konsentrasi ligan bebas), alasan AgI tetap mengendap pada perbaikan Denigès, alasan mengencerkan alikuot sebelum pH 12,5 (Ca(OH)₂), arah galat sulfat tidak langsung, peran laju pada titrasi balik Al dengan Zn, dan penjelasan mengapa Mg mengambil 23 % EDTA (bukan ±6 % seperti perkiraan kasar). "lebih … dari" diganti "lebih … daripada", "ialah" → "adalah".
- Semua angka Contoh 11.1–11.22, tabel Otak-atik, tabel log αY⁴⁻ dan pH minimum, serta kuis yang diacu dihitung ulang dengan Python (neraca lengkap, persamaan kuadrat, brentq).
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.

## Bab 12 — selesai dipoles
- Berkas berubah: bab12/a-sel.md, b-formal.md, c-ise.md.
- Koreksi isi: tidak ada angka yang salah. Alasan SO₂ dalam sari lemon dibetulkan (bereaksi di permukaan platina, bukan sekadar "mengganggu"). Ditambahkan: mengapa *E*°′ boleh dipakai langsung dengan konsentrasi analitik dan batasnya; bahwa γ saja hanya menggeser 0,02 V sehingga penurunan 0,33 V di H₃PO₄ berasal dari kompleks Fe(III)–fosfat; selisih 0,8 mV ≈ 3 % pada *K*sp; galat 1 mV = 4 % (ion +1) / 8 % (ion +2); keterbatasan persamaan Lewis–Sargent untuk KCl pekat; kepekaan adisi standar Ca²⁺ (±12 % per mV); batas deteksi ≠ batas kuantitasi; asal lapisan difusi dan peluruhan orde pertama pada kulometri; 1 C ≈ 93 μg air pada Karl Fischer. "ialah" → "adalah", "lebih … dari" → "daripada".
- Semua angka Contoh 12.1–12.28 (Nernst, ΔG/ΔS/ΔH, potensial formal, *K*′ Ce/Fe 10¹²·⁸⁵, *K*sp AgCl, Lewis–Sargent 26,86/31,22 mV, kalibrasi pH, galat Na, ATC 37 °C, regresi fluorida, adisi standar, Nikolsky, batas deteksi, CO₂ Severinghaus, Cu/Pb, kuningan, kulometri eksponensial, As₂O₃, Karl Fischer) dihitung ulang dengan Python.
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.

## Bab 13 — selesai dipoles
- Berkas berubah: bab13/a-kurva.md, b-pereaksi.md, c-iodo.md.
- Koreksi isi: kalimat rusak di awal "Titrasi Karl Fischer volumetri" ("Dalam titrasi Ketika kadar air…") diperbaiki dan dilengkapi alasan mengapa air perlu dititrasi; rujukan "metil sulfit yang baru kita bahas" (padahal dibahas sesudahnya) dibetulkan. Ditambahkan: mengapa titik ekuivalen permanganat tidak di tengah lonjakan (12 vs 59 mV per dekade), arah galat Contoh 13.4 (negatif, melampaui 0,1 %), posisi dikromat di antara Fe³⁺/Fe²⁺ dan Cl₂/Cl⁻, peran amalgam, Ti³⁺ dan udara, alasan KMnO₄ bukan baku primer, Zimmermann–Reinhardt, peran iodida berlebih, hipoiodit, CuSCN, nitrit pada Winkler, Ag⁺ dan klorida pada COD, makna 200 mL/0,025 M pada Winkler, BOD₅ vs COD, perolehan kembali buta terhadap galat tetap. "ialah" → "adalah".
- Semua angka Contoh 13.1–13.20 (kurva Ce/Fe dan MnO₄/Fe, akar kuadrat Otak-atik 0,817/0,863 V, E_ek bergantung pH, dikromat 1,252 V, galat indikator, Fe/Ti, Mn baja, oksalat–CaO, nitrit, dikromat–bijih, fumarat, KIO₃, kuningan, CuI 0,86 V, arsen–pH, fenol, KF, COD, DO, BOD, vitamin C) dihitung ulang dengan Python; tidak ada galat angka.
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.

## Bab 14 — selesai dipoles
- Berkas berubah: a-dasar.md (38 pasang), b-endap.md (35), c-pekat.md (32), ditambah penyeragaman "ialah" → "adalah" dan "lebih … dari" → "lebih … daripada".
- Koreksi isi: tidak ada angka yang salah. Ditambahkan kalimat "mengapa/apa artinya": dua pertanyaan setiap pemisahan (berapa pengganggu tersingkir, berapa analit tertahan); galat bergantung pada *k*I dan nisbah kadar; gangguan aditif vs multiplikatif; hasil benar karena dua galat saling menutupi tidak dapat diandalkan; *S* terbaik belum tentu galat terkecil; tiga cara mempercepat pengendapan (Stokes); RCF bergantung *r*; sentrifus memisahkan fase, bukan zat terlarut; *H* menjawab "ke mana", Stokes menjawab "berapa lama"; pengulangan pencucian; lebar jendela pH Fe/Mg (> 6 satuan) vs Cd/Zn (± 0,25 satuan); pengendapan ulang; perolehan kembali vs kemurnian; pemekatan juga memekatkan blangko.
- Angka dihitung ulang: Contoh 14.1–14.18, tabel pencucian, tabel pH hidroksida (Fe, Mg), tabel kelarutan Al(OH)₃, tabel sulfida (CuS, CdS, ZnS), tabel pelucutan, tabel ekstraksi, tabel tahap pengayaan, tabel homogen/logaritmik, Otak-atik.
- Uji: periksa.py (Bab 14: 16613 kata, 18 contoh, 55 soal), cocokkan_soal.py 1202 cocok, periksa_proyek.py --ulang lolos.

## Bab 15 — selesai dipoles
- Berkas berubah: a-uap.md (31 pasang), b-kolom.md (34), c-analisis.md (30), ditambah penyeragaman "ialah" → "adalah" dan "lebih … dari" → "lebih … daripada".
- Koreksi isi: kalimat rancu "17,30 mol di labu" yang berulang di Contoh 15.6 diperbaiki; tidak ada angka yang salah. Ditambahkan penjelasan makna: titik didih bergantung tekanan; arti penyimpangan Trouton ke atas/bawah; bahaya semburan bagi distilat; mengapa uap pada 1 atm kurang kaya benzena daripada pada 25 °C; aturan tuas sebagai jungkat-jungkit; nisbah lebih jujur daripada fraksi mol di dekat ujung; pertukaran perolehan kembali vs kemurnian; dua batas refluks; *N*min ∝ 1/ln α; batu didih tak berguna dalam vakum; protein 16 % N vs melamin 67 % N; 1 g melamin tampil seperti > 4 g protein; arah pH sianida berlawanan dengan amonia.
- Angka dihitung ulang: Antoine (empat zat), titik gelembung/embun, tabel *T–x–y*, Rayleigh (tabel 10–90 %), Contoh 15.7 (*f* = 0,324), tangga pelat Contoh 15.9, Fenske/Underwood/Eduljee, azeotrop, distilasi uap, Clevenger, Kjeldahl langsung/balik, Contoh 15.21–15.22.
- Uji: periksa.py (Bab 15: 18390 kata, 22 contoh, 63 soal), cocokkan_soal.py 1202 cocok, periksa_proyek.py --ulang lolos.

## Bab 16 — selesai dipoles
- Berkas berubah: `bab16/a-partisi.md`, `b-logam.md`, `c-modern.md`.
- Koreksi isi: tidak ada galat angka. Ditambahkan penjelasan makna: KD sifat pasangan zat–pelarut vs perolehan sifat prosedur, batas exp(−a) pada ekstraksi berulang, mekanisme penggaraman, mengapa ion logam perlu pengkelat, kemiringan log D–pH sebagai uji model, aturan praktis selisih pH½ ≈ 4/n, peran penopeng, kenetralan listrik pasangan ion, mengapa sebaran Craig akhirnya terpisah, Soxhlet dibatasi difusi, SPE sebagai kolom pendek, SPME tanpa ukur volume, pengaruh berurutan dikalikan (36 % bukan 40 %).
- Angka dihitung ulang: Contoh 16.1–16.22, tabel pH 8,3, Craig (binomial 100/300 pemindahan), Chrastil, Soxhlet, SPME, kafein, QuEChERS.
- Uji: periksa.py (Bab 16: 19341 kata, 22 contoh, 60 soal), cocokkan_soal.py 1202 cocok, periksa_proyek.py --ulang lolos.

## Bab 17 — selesai dipoles
- Berkas berubah: `bab17/a-resin.md` (44 pasang), `b-membran.md` (31), `c-osmosis.md` (49).
- Koreksi isi: tidak ada galat angka. Rujukan yang meragukan ke Bab 5 dihapus. Ditambahkan penjelasan makna: potensial kimia dan arah osmosis, tekanan hanya memengaruhi fluks air dan bukan fluks garam, energi minimum sebagai batas bawah, pH 5,6 sebagai tanda air tanpa penyangga, mengapa muatan kation dan anion tidak dijumlahkan pada elektrodialisis, satu elektron dipakai di setiap pasangan sel.
- Angka dihitung ulang: Contoh 17.1–17.21, eksklusi Donnan (200/20/4,2), pH air setimbang CO₂, TDS.
- Uji: periksa.py (Bab 17: 18236 kata, 21 contoh, 59 soal), cocokkan_soal.py 1202 cocok, periksa_proyek.py --ulang lolos.

## Bab 18 — selesai dipoles
- Berkas berubah: `bab18/a-retensi.md` (31 pasang), `b-resolusi.md` (34), `c-teknik.md` (30).
- Koreksi isi: kemiringan van ’t Hoff pada Contoh 18.6 dibetulkan dari 2230 K menjadi 2240 K (hasil akhir −18,6 kJ/mol dan *k* = 4,7 tetap); *H* pada 0,3 mm/s "hampir 1,6 kali" menjadi "sekitar 1,6 kali" *H*min (1,61). Ditambahkan penjelasan makna: difusi dan perpindahan massa menuntut kecepatan berlawanan, jarak pita tumbuh lebih cepat daripada lebar, resolusi 1,5 hanya patokan untuk puncak sebanding, indeks 846 menyatakan letak dan bukan susunan, *split* membuang 98 % analit renik, yang dikurangkan mobilitas dan bukan waktu migrasi, 6,04 vs 6,36 µg/mL bila respons dianggap setara.
- Angka dihitung ulang: Contoh 18.1–18.25.
- Uji: periksa.py (Bab 18: 17056 kata, 25 contoh, 67 soal), cocokkan_soal.py 1202 cocok, periksa_proyek.py --ulang lolos.

## Bab 4 — telaah ChatGPT digabung, lalu dipoles
- Dasar: paket ChatGPT KA1-04-08-r01 (Induk 02). Isi, soal, gambar 4.1–4.10, gambar pembuka, skrip hitung, dan berkas bukti diambil; Bab 5–8 di paket itu belum diubah sehingga tidak diambil.
- Kalimat dipoles: `a-dasar.md` (36 pasang), `b-kelarutan.md` (18), `c-asambasa.md` (27), `d-kompleks-aktivitas.md` (27). Kalimat berputar dipersingkat, pertanyaan ditempatkan sebelum jawaban, akibat praktis ditambahkan. "Inti bab" dikembalikan ke bentuk daftar bernomor seperti bab lain.
- Uji: periksa.py, cocokkan_soal.py 1202 cocok, periksa_proyek.py --ulang lolos.

## Poles akhir seluruh buku (22 Desember 2026)
- Akhir bab: ringkasan, jawaban kuis, dan pembahasan soal di `_akhir.md` Bab 5–18 dipoles. Bagian "Cara berpikir" kini menjelaskan mengapa hasilnya masuk akal dan kesalahan apa yang sering terjadi. Pada Bab 1–3 hanya beberapa bagian yang perlu diubah.
- Materi Bab 1–3 dibaca ulang seluruhnya. Bab 1 sudah lancar, sehingga hanya istilah yang disamakan. Di Bab 2 dan 3, kotak Jejak ilmuwan, daftar asam, pengawetan sampel, blangko, baku primer, dan validasi ditulis ulang menjadi kalimat penuh.
- Bab 4–18 dipindai untuk mencari daftar telegrafis yang tersisa ("istilah: potongan kalimat") dan prasyarat yang hanya berupa deretan titik koma. Semua yang ditemukan ditulis ulang.
- Istilah disamakan: "adalah" (bukan "ialah"), "renik" (bukan "kelumit"), "dibandingkan dengan". Pada 18 soal, kata yang sama juga diganti di berkas audit. Angka dan makna soal tidak berubah.
- Koreksi tata letak rumus: *n*(CaCO₃) pada Contoh 2.11 semula memakai subskrip ganda.
- Uji: periksa.py, cocokkan_soal.py 1202 cocok, periksa_proyek.py --ulang lolos.

## Tindakan berikutnya
- Tinjau usul 04-A sampai 04-C di `Lintas.md`.
- Cek sumber primer yang tertunda, lampiran A–F, dan indeks sebelum label "cetak coba" dilepas.

## Perbaikan tata letak cetakan (22 Desember 2026)
- `edisi/cetak.py`: lambang seperti *K*sp, *V*R, αM, dan [HA]org kini tercetak dengan subskrip; lebar kolom tabel mengikuti isinya.
- Contoh 16.4: rumus *K*a = [H⁺] × (*K*D/*D* − 1) sebelumnya terpotong karena `](` terbaca sebagai tautan. Pola yang sama tidak ditemukan di bab lain.
- Ejaan "blangko" diseragamkan.
