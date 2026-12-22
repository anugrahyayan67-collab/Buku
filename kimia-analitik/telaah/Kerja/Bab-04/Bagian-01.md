# Kelompok 01 · §4.1–4.2 · KL-T03-R1 · cetak coba

Pelaksana dan pemeriksa ulang G1. Cakupan berdasarkan kartu Bab 4. Peninjauan ulang lokal setelah penyuntingan. Perhitungan terpisah dengan math, pembandingan dengan audit/putaran2/Bab-04.csv dan eksekusi kedua skrip hitung Bab 4. Kunci sudah tampak di konteks bersama, sehingga pemeriksaan ini tidak buta. Perbedaan pembanding dalam digit penjaga diterima bila terjelaskan oleh nilai R atau massa molar dan tidak mengubah hasil lapor.

## Temuan dan uji ulang

- G1-01 · a-dasar §4.1. Daya hantar lemah tidak membuktikan elektrolit lemah. Kendalikan suhu, konsentrasi, sel dan air pembanding. Tambah peran mobilitas, hidrasi dan entropi. Uji lawan dengan AgCl dan sukrosa, lalu pisahkan kadar label dari spesies memakai (4.1). Contoh 4.1, 0,040 M Al dan 0,060 M sulfat memberi muatan yang setara, masing-masing 0,12 mol muatan elementer per liter. Reaksi NH₃ dan asetat setara atom serta muatan. Kotak Awas, dengan 1,9 mg sebagai input ilustrasi diperoleh 0,95 % dan 0,095 %.
- G1-02 · a-dasar §4.2. Kadar konstan saja tidak membuktikan pertukaran. Tambah ilustrasi uji isotop dengan kontrol adsorpsi. Ganti anekdot biografis dan penyamaan massa aktif dengan aktivitas dengan perbandingan dua arah dari teks 1867. Cek 100 − 20 = 80 sebagai ilustrasi, bukan angka pengukuran. Batas laju muncul lagi pada pertanyaan 5.
- G1-03 · (4.2)–(4.5). Tunjukkan pangkat melalui potensial kimia, ambil ΔG = 0 sebelum membandingkan Q/K, dan bangun selisih 1/T dari kemiringan van ’t Hoff. Cek Q = K, tanda reaksi untuk Q di kedua sisi, ΔH° positif serta satuan. Otak-atik mengoreksi klaim bahwa energi ikatan sendiri menentukan kenaikan K. Pada 298,15 K, exp(5710/RT) ≈ 10 dan exp(20000/RT) ≈ 3.190.
- G1-04 · Contoh 4.2 dan Gambar 4.1 (alat/gambar/bab04.py, energi-bebas.png). ΔG° = 55,67 kJ/mol. R lama 8,314 memberi 1,76399 × 10⁻¹⁰, sedangkan R = 8,31446 memberi 1,76618 × 10⁻¹⁰, membenarkan 1,77 pada tiga angka. Samakan grafik. Garis naik 5,708 kJ/mol per dekade. Titik (log Q, ΔG dalam kJ/mol) yang diuji ialah (−12, −12,826), (−9,75297, 0), (−8, 10,006). Dua lingkaran kosong membedakan contoh, titik penuh menandai kejenuhan. Arah termodinamik menggantikan janji pengendapan langsung. Render baru dibaca dalam warna dan abu-abu, label terpisah. Ekstrapolasi ΔH° tetap 65,43 kJ/mol dengan K belum dibulatkan memberi K pada 50 dan 100 °C sebesar 1,36 × 10⁻⁹ dan 3,56 × 10⁻⁸. Faktor kelarutan 2,78 dan 14,19. Koreksi komentar skrip hitung bab.
- G1-05 · alat/hitung_soal04.py soal 9 memakai 1,766 dan 1,8 untuk dua suhu dasar. Keduanya diubah ke 1,77 × 10⁻¹⁰ sesuai soal. Tambah hasil kedua soal 7. Pembahasan 9 memisahkan ln rasio, rasio, tetapan, kelarutan dan massa. Hasil ulang di bawah.

## Butir dan tolok ukur

- Kuis 4.1. KCl, HNO₃ dan bagian BaSO₄ terlarut kuat dalam model, HCOOH dan NH₃ lemah, sukrosa nonelektrolit. Neraca N memberi jumlah dua bentuk 0,050 M.
- Kuis 4.2. Terima ungkapan aktivitas lengkap termasuk aktivitas air dan fugasitas relatif, atau bentuk ideal dengan tekanan relatif serta air beraktivitas mendekati satu. H⁺ berpangkat dua di penyebut. ΔG° negatif memberi K ≈ 99,38.
- Konsep 1. Hidrasi melepaskan energi, tetapi perlu pula energi kisi dan entropi. Pertanyaan diperjelas.
- Konsep 2. Kadar asam utuh lebih rendah karena asetat terbentuk. Jumlah kedua bentuk 0,1000 M.
- Konsep 3. Perjelas kondisi suhu dan volume. Kadar sama ketika dua gelas tetap jenuh. Bila kristal habis, gunakan jumlah tersedia dibagi volume akhir. Mungkin persis jenuh. Gelas pertama kehabisan padatan lebih dahulu.
- Konsep 4. Contoh Q = 10⁻¹² memberi ΔG negatif meskipun ΔG° positif. Terima komposisi lain yang konsisten dengan 0 < Q < K.
- Konsep 5. Ubah hafalan ke uji waktu. Terima pemantauan berkala dan pendekatan dari dua arah atau pemeriksaan Q/K dengan mempertimbangkan batas deteksi.
- Soal 1. Kuat, lemah, kuat, nonelektrolit, lemah, kuat dalam model encer. Batasi pernyataan untuk AgBr.
- Soal 2. Tegaskan anhidrat. Dengan 110,98 g/mol, 0,0400072 M dan 0,0800144 M. Audit memakai 110,978 tanpa dampak pada tiga angka.
- Soal 3. Neraca F dua spesies, P empat spesies pada model soal. Lengkapi M pada kedua ruas kiri.
- Soal 4. Bedakan jumlah larut dan derajat disosiasi. Model sesuai kuis.
- Soal 5. Periksa pangkat iodida dua, penghilangan air dalam pendekatan encer dan dua logam murni, tekanan relatif CO₂ di penyebut. Terima bentuk termodinamik lengkap.
- Soal 6. ΔG° = 56,9 kJ/mol. R = 8,314 memberi 1,07398 × 10⁻¹⁰, R audit memberi 1,07535 × 10⁻¹⁰, keduanya menjadi 1,1 × 10⁻¹⁰.
- Soal 7. K turun dari 99,381 ke 9,969 ketika ΔG° bertambah. Hasil konsisten dengan Otak-atik.
- Soal 8. ΔH° tetap diperjelas. Kedua suhu mutlak memberi +52,946 kJ/mol, tanda sesuai kenaikan K.
- Soal 9 [P]. R = 8,314 memberi ln rasio 4,110887, K₂ = 1,079714 × 10⁻⁸, s₂ = 1,03909 × 10⁻⁴ M. Batas kehilangan 0,38135 dan 2,97846 mg. Rasio 7,81, sama dengan akar rasio K.
- Soal 10. Q = 10⁻¹¹ memberi −7,115 kJ/mol. Kunci membedakan mulai larut dan habis larut.

## Bukti luar dan sisa terbuka

- [NSRDS-NBS 33, Tabel 2](https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds33.pdf#page=28), baris 25 °C memberi 78,30 (78,36), sesuai pembulatan 78.
- [Guldberg dan Waage 1867, petikan terjemahan E. Farber, 1966, hlm. 147–149](https://web.lemoyne.edu/~giunta/GuldbergWaage1867.pdf), bagian *Action of Insoluble Salts on the Soluble Ones*. Petikan dibuka, naskah Prancis lengkap belum. Keterangan biografi dan tanggal pertemuan lama tidak dipakai.
- Definisi melalui petikan terindeks IUPAC Gold Book ed. 5, [A00115](https://goldbook.iupac.org/terms/view/A00115), [C01032](https://goldbook.iupac.org/terms/view/C01032), [C01023](https://goldbook.iupac.org/terms/view/C01023), [S05915](https://goldbook.iupac.org/terms/view/S05915). Halaman langsung tidak dapat dimuat. Cek penuh rekomendasi dan sumber primer data energi AgCl (SUMBER.md merujuk Wagman dkk. 1982), ΔH° pelarutan serta BaSO₄ soal 6 masih terbuka, termasuk pencocokan skala keadaan standar. Hasil numerik di atas bersyarat pada masukan latihan. PDF dan pemenggalan halaman belum dinilai.
