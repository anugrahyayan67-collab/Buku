# Bab 15 • Distilasi

Penyunting akun B. Naskah dan salinan baca selesai. Tahap berikutnya Bab 16, Ekstraksi.

## Inventaris dan alur

Sebelum dan sesudah penyuntingan terdapat 10 subbab, 22 contoh, 13 persamaan bernomor, 10 kuis cepat, 39 pertanyaan, 63 soal beserta kunci, 12 pembahasan terpilih, dua gambar isi, tiga Otak-atik dan satu Jejak ilmuwan. Urutan judul subbab, penanda kotak, nomor persamaan, jalur gambar dan ID soal dipertahankan. Gambar pembuka edisi juga disertakan di Word. Aset bersama tetap di proyek induk.

Pada setiap contoh, pembaca diajak menyusun rencana, membuat perkiraan, menyelesaikan persoalan dan memahami hasilnya. Saat membaca ulang paragraf, periksa khususnya hubungan kalimat pertama dengan kalimat kedua. Misalnya, di Contoh 15.9 cairan yang baru dihitung komposisinya turun dan berpapasan dengan uap dari bawah. Perjumpaan ini menjelaskan mengapa langkah berikut memakai garis operasi. Pola ini juga dipakai untuk mengikuti perubahan penyebut dari mol distilat ke mol benzena awal serta perubahan bentuk nitrogen dari sampel ke penampung.

## Temuan dan keputusan

- 15.1–15.3. Suhu mutlak diperlukan untuk Clausius–Clapeyron. Koefisien Antoine di sini memakai °C dan mmHg. Pada 25 °C, campuran ekuimolar ideal memberi 95,2/(95,2 + 28,4) ≈ 0,770 untuk fraksi benzena dalam uap kedua pelarut. Ketika jumlah tekanan parsial mencapai 760 mmHg pada 92,11 °C, fraksinya 0,71363. Titik embun untuk y = 0,50 terletak pada 98,77 °C. Bandingkan komposisi kedua fase pada suhu yang sama.
- 15.4. Untuk memeriksa integral Rayleigh secara terpisah, misalkan u bagian komponen kurang atsiri yang tersisa. Dengan α tetap, bagian komponen lebih atsiri yang tersisa adalah u pangkat α. Cari u dari jumlah kedua sisa melalui pembagian dua selang. Pada 50 % tertampung, x residu 0,345955. Dari 50 mol benzena awal, 32,70 mol masuk ke 50 mol distilat. Karena penyebutnya kebetulan sama, kedua kurva berpotongan di 65,4 %. Pada 80 % tertampung, kadar 58,4 % dan perolehan 93,5 %. Batas kadar 0,680 memberi bagian maksimum 0,324008 pada model ini. Angka 30 % adalah pilihan pada tabel.
- 15.5–15.6. Bedakan aliran yang meninggalkan pelat yang sama dan yang berpapasan di antara pelat. Pada refluks total, x kedua dan keempat sekitar 0,752 dan 0,327. Fenske untuk 99/1 menghasilkan 10,02983 sehingga perlu 11 tahap utuh. Labu setimbang dihitung satu kali. Pendingin total tidak memberi tahap tambahan. Untuk umpan cair jenuh, cek R minimum dari perpotongan garis umpan dan kurva. Pada soal 38 pembulatan dini menggeser 16,36 ke 16,32. Korelasi empiris hanya dipakai di daerah kerja.
- 15.7–15.9. Bedakan % massa, mol dan volume. Angka 96,5 % v/v di soal 39 mengandaikan volume aditif. Soal 43 membutuhkan 88,44 g secara teoretis sehingga diperlukan 89 g jika ditimbang dalam gram utuh. Pada soal 50 tekanan bulat memberi 0,291 g/g dan perhitungan kontinu sekitar 0,293 g/g. Keduanya berasal dari model. Pada rendemen periksa pula basis basah dan kering.
- 15.10. Reaksi penangkap menyeimbangkan atom dan muatan melalui NH₄⁺ dan B(OH)₄⁻. Koreksi blangko dan sisa asam pada titrasi balik memiliki dasar berbeda. Soal 60 memakai pKa 9,25 sesuai soal, sedangkan lampiran memberi 9,244. Batas fraksi ion kurang dari 0,1 % membutuhkan pH > 12,249565 dengan data soal. Faktor protein mengikuti matriks atau nilai yang diberikan dalam soal.
- Contoh 15.21–15.22 diubah menjadi penyelidikan selisih N. Angka sampel merupakan data ilustratif. Setelah koreksi pengenceran, N nonprotein yang diharapkan 0,020 % sedangkan yang terukur 0,136 %. Selisih 1,16 g N/kg cocok dengan neraca pertama. Identitas zat dan kesengajaan penambahan memerlukan bukti lain. Soal 61 menggunakan pasangan sampel tersendiri.

## Berkas dan pemeriksaan ulang

- Sumber bab15 meliputi a-uap.md, b-kolom.md, c-analisis.md, _akhir.md, _soal.txt dan hasil pembangkitan z-akhir.md. Kedua PNG di fig digambar ulang. Gambar 15.1 memuat garis ikat dan pengembunan berturut-turut. Gambar 15.2 membedakan kedua besaran dengan garis penuh dan putus-putus.
- Dari akar Buku/kimia-analitik jalankan perintah berikut. Skrip hitung hanya menulis ke layar. Nomor biasa untuk soal, C untuk contoh dan K untuk kuis. Bab-15.csv memuat 40 pemeriksaan numerik dan 23 pemeriksaan konsep. Angka pembanding menyimpan digit tambahan untuk pelacakan pembulatan.

```
python3 -B audit/akun-B/hitung15.py
python3 -B audit/akun-B/gambar15.py
python3 alat/soal.py bab15
python3 audit/periksa_proyek.py
```

- Skrip gambar memerlukan Matplotlib dan hitung15.py di direktori yang sama. Tren suhu, urutan x dan y serta arah kedua kurva distilat diuji secara numerik. Kedua gambar diperiksa secara visual. Pembangkitan 63 soal dan pemeriksaan struktur serta tautan gambar lolos. Teks soal dan kunci dicocokkan per nomor dengan hasil pembangkitan, termasuk 12 pasangan [P] dan pembahasan. Salinan Word dibuka dan dirender menjadi 57 halaman uji dengan tiga gambar dan sepuluh tabel. Jumlah halaman dapat berubah menurut fon dan aplikasi.
- Rujukan silang diperiksa terhadap konsep kesetimbangan asam–basa dan titrasi Bab 8–9, hubungan elektrokimia di Bab 12, pembahasan pemisahan Bab 14 dan pengantar kopi pada Bab 16. Pertahankan perbedaan antara pengayaan satu tahap dan perolehan total saat menyunting Bab 16. Untuk penggabungan, hindari menjalankan alat/hitung_soal15.py versi lama karena dapat menimpa bank soal suntingan. Panduan, status, lampiran, alat bersama, edisi dan bab lain tidak diubah.

## Rujukan dan batas pemeriksaan

Daftar berikut melengkapi SUMBER.md. Keterangan di setiap entri membatasi bagian yang diperiksa.

- Penulis WHO, laporan insiden melamin, Tabel 3. Angka laporan per 1 Desember 2008 sekitar 294 000 anak dan enam kematian. [Sumber](https://pmc.ncbi.nlm.nih.gov/articles/PMC2799451/)
- Dansk Biografisk Leksikon, J. Kjeldahl. Pengumuman metode 7 Maret 1883. [Sumber](https://biografiskleksikon.lex.dk/J._Kjeldahl/)
- NIST Chemistry WebBook, benzena, entalpi penguapan 30,72 kJ/mol pada 353,3 K. [Sumber](https://webbook.nist.gov/cgi/cbook.cgi?Name=benzene&cTP=on)
- NIST, asam asetat, 23,7 kJ/mol pada 391,1 K. [Sumber](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64197&Mask=1ACCE)
- Tabel A-2, koefisien Antoine benzena dan toluena. Tabel pembanding mencetak C toluena sampai 219,48. Perhitungan memakai 219,482 seperti naskah. [Sumber](https://downloads.regulations.gov/EPA-R02-OAR-2024-0494-0006/content.pdf#page=39)
- University of Manchester, Bab 3. Bentuk pendekatan Eduljee (1975) untuk korelasi Gilliland. [Sumber](https://pure.manchester.ac.uk/ws/files/31674213/FULL_TEXT.PDF#page=62)
- LearnChemE, McCabe–Thiele, garis operasi bagian pengayaan. [Sumber](https://learncheme.com/quiz-yourself/interactive-self-study-modules/mccabe-thiele-diagrams/mccabe-thiele-diagrams-summary/)
- LibreTexts, tekanan total dan komposisi uap di atas dua cairan yang tidak saling melarutkan. [Sumber](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Supplemental_Modules_%28Physical_and_Theoretical_Chemistry%29/Equilibria/Physical_Equilibria/Immiscible_Liquids_and_Steam_Distillation)
- BÜCHI, pedoman beda suhu pada penguap putar. [Sumber](https://www.buchi.com/id/pengetahuan/aplikasi/your-evaporation-guide-temperature-difference)
- Cornell EHS, bagian 16.11 tentang distilasi dan risiko lewat panas. [Sumber](https://ehs.cornell.edu/research-safety/chemical-safety/laboratory-safety-manual/chapter-16-physical-hazards/1611)
- LibreTexts UC Davis, tabel azeotrop HCl–air, sekitar 20,2 % massa dan 108,6 °C. [Sumber](https://chem.libretexts.org/Courses/University_of_California_Davis/Chem_4B%3A_General_Chemistry_for_Majors_II/02%3A_Physical_Equilibria/2.04%3A_Solutions/2.4.06%3A_Separating_Volatile_Solutions_-_Distillation)
- Georgia Tech, data etanol–air sekitar 95,6 % massa dan 78,15 °C. [Sumber](https://repository.gatech.edu/server/api/core/bitstreams/fa4c021a-1c0f-4483-b348-78bc02575b81/content#page=20)
- Abstrak tentang pemisahan THF–air dengan perubahan tekanan. Tidak digunakan untuk menentukan ambang tekanan. [Sumber](https://www.sciencedirect.com/science/article/pii/S0098135421000570)
- BASF, lembar data penyaring molekul 3 Å. Pengeringan etanol dan kondisi uji kapasitas. [Sumber](https://download.basf.com/p1/8a8082048fa5910c018fc44dbb346534/en/3A_Molecular_Sieve_Datasheet_Technical_Data_Sheet_English.pdf#page=1)
- BÜCHI, Kjeldahl Knowledge Base, penangkapan amonia oleh asam borat dan titrasi borat. [Sumber](https://d3pcsg2wjq9izr.cloudfront.net/files/11510/download/800997/11595478_Kjeldahl_Knowledge_Base_Guide_en.pdf#page=50)
- Pratinjau ISO 8968-4:2016, pengendapan protein dengan asam trikloroasetat dan N pada filtrat. [Sumber](https://cdn.standards.iteh.ai/samples/60386/8267c36badc242ea93ba1e3695683747/ISO-8968-4-2016.pdf#page=7)
- FAO, pedoman pemeriksaan data komposisi pangan, faktor Jones 6,38 untuk susu. [Sumber](https://www.fao.org/fileadmin/templates/food_composition/documents/Guidelines_data_checking_02.pdf#page=47)
- EPA 9010C, lingkup dan interferensi sulfida serta klorin pada analisis sianida. [Sumber](https://www.epa.gov/sites/production/files/2015-12/documents/9010c.pdf#page=1)
- USGS, abstrak tentang gangguan Al dan silika pada pemisahan fluorida menurut Willard–Winter. [Sumber](https://pubs.usgs.gov/publication/70010723)
- EPA 351.2, definisi nitrogen Kjeldahl dan keterbatasan destruksi. [Sumber](https://www.epa.gov/sites/production/files/2015-08/documents/method_351-2_1993.pdf#page=3)
- ISO 3757:2002, ruang lingkup publik standar minyak nilam. [Sumber](https://www.iso.org/standard/32035.html)
- Repositori Kementerian Pertanian, abstrak tentang fraksionasi dan kadar alkohol nilam. [Sumber](https://repository.pertanian.go.id/handle/123456789/11215)
- FDA LIB 4421, identifikasi melamin dengan LC-MS/MS pada matriks yang dicakup. [Sumber](https://www.fda.gov/food/laboratory-methods-food/laboratory-information-bulletin-lib-4421-melamine-and-cyanuric-acid-residues-infant-formula)

Belum diverifikasi untuk alat atau sampel tertentu adalah HETP aktual, kapasitas kerja penyaring, massa jenis pada setiap suhu, kondisi destruksi dan katalis optimum tiap matriks. Nilai latihan adalah masukan perhitungan. Tekanan pasti hilangnya azeotrop tidak ditetapkan. Pratinjau standar dan abstrak hanya mendukung bagian yang disebut di atas. Naskah belum diuji sebagai prosedur laboratorium. Tata letak PDF dan HTML edisi induk tetap menjadi bagian pekerjaan penggabungan.
