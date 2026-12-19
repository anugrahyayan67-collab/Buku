# Telaah naskah · Kimia Analitik 1

**Keputusan editorial:** pertahankan susunan 18 bab dan enam lampiran. Jilid ini cukup luas sebagai pengantar analisis klasik dan ilmu pemisahan. Fokuskan revisi lanjutan pada bukti eksperimental, batas model, pengambilan keputusan dan ketertelusuran data. Spektroskopi mendalam, spektrometri massa, sensor dan kemometrika dapat dikembangkan dalam jilid berikutnya. Peta mata kuliah cukup menjadi pendamping.

## Apa yang benar-benar diperiksa

| Ukuran | Berkas awal | Revisi |
|---|---:|---:|
| Bab / subbab bernomor | 18 / 198 | 18 / 198 |
| Contoh lengkap bernomor | 376 | 378 |
| Contoh dengan penanda Perkiraan | 306 | 378 |
| Soal akhir bab / pembahasan bertanda [P] | 1.202 / 227 | 1.202 / 227 |
| Gambar isi bernomor | 60 | 88 |
| Pembuka bergambar | 4 | 18 |
| Penanda gambar yang masih kosong | 22 | 0 |

Angka struktur diperoleh dari Markdown yang dipakai pencetak. Berkas antara tidak dihitung. Pemeriksaan mencakup urutan contoh dan kuis, pasangan nomor kuis dengan kunci, nomor gambar dan integritas PNG, serta pasangan tanda [P] dengan pembahasannya. Semua 38 skrip hitung dapat dijalankan. Setelah regenerasi pada salinan, sumber soal dan akhir bab tetap cocok. Skrip audit/uji.py memuat sedikitnya satu pemeriksaan numerik independen per bab. Angka pemeriksaan ada di hasil.txt dan struktur.txt.

Pemeriksaan ini **belum** menguji setiap jawaban, setiap tahapan penurunan, semua data lampiran, kutipan sejarah, prosedur laboratorium ataupun setiap sitasi buku acuan. Penomoran yang benar tidak menjamin bahwa sebuah rujukan menunjuk topik yang tepat. Tidak ada PDF final dalam penilaian ini. Gambar diperiksa secara visual pada lembar ikhtisar, lalu beberapa label, posisi legenda dan muatan ion diperbaiki. Keterbacaan pada ukuran cetak harus diuji kembali.

## Temuan terpenting yang sudah diperbaiki

1. **Bab 2, soal 59.** Selang 5,21 ± 0,08 dan 5,34 ± 0,06 beririsan pada 5,28–5,29. Kunci awal membacanya sebagai dua selang terpisah. Subbab 2.10 kini menunjukkan dua rerata yang selangnya beririsan sementara selang selisih tidak memuat nol. Contoh tambahan memakai galat baku yang diketahui, terpisah dari soal 59. Pada soal 4, selang yang terpisah tidak membuktikan adanya bias secara pasti. Definisi ketidakpastian dan contoh aturan keputusan juga dibenahi.
2. **Bab 4 dan 6.** Gambar pembuka pH diselaraskan dengan definisi aktivitas yang sudah benar di 4.6. Tabel pada Contoh 6.3 tetap memakai model buku. pH ambang yang ekstrem diberi batas penafsiran. Empat bagan fraksi dan satu bagan anion melengkapi grafik ambang. Skema tersebut menyederhanakan cabang pengujian, sehingga harus dibaca bersama uraian bab.
3. **Bab 8, Contoh 8.16.** Perbandingan konsentrasi adalah 100. Dua penyebutan 1.000 telah dikoreksi. Untuk jendela volume 49,9–50,1 mL pada konsentrasi 0,0001 M, persamaan lengkap masih menghasilkan lompatan pH sekitar 0,42. Empat rujukan dalam pembuat soal berpotensi kembali ke nomor contoh lama. Pembuat soal sekarang konsisten dengan naskah.
4. **Bab 11.** Operasi vektor fraksi Cu–amonia diperbaiki. Penyelesaian kurva memakai bentuk akar kuadrat yang mengurangi pengurangan dua angka hampir sama. Klaim bahwa pH tidak memengaruhi kurva sebelum ekuivalen dibatasi. Pada 24,90 mL, tabelnya sendiri menunjukkan pCa 3,98 dan 4,57 pada pH 6 dan 10. Pusat perubahan warna EBT dibedakan dari awal perubahan. Penulisan penyebut berpangkat diperjelas.
5. **Bab 13.** Perhitungan Contoh 13.19 menghindari pembulatan antara. 94,00405 mg per alikuot menjadi 94,00 mg pada empat angka penting. Simpulan kepatuhan yang tidak merujuk monografi spesifik dihapus. Contoh 13.20 menguji bias tetap lewat dua sampel buatan yang tidak dapat dibedakan dengan satu penambahan baku.
6. **Bab 14.** Model eksponensial benar dalam batasnya. Pengelompokan berdasarkan tetapan Henry saja terlalu luas. Pada H = 0,009 dan perbandingan volume 88, yang keluar dari air mencapai 54,7 %. Ini belum memperhitungkan penangkapan di alat. Nilai H dari draf awal diperlakukan sebagai data latihan. Rentang AOAC tanpa konteks spesifik dihapus dari uraian 14.2.
7. **Bab 15–16.** Tambahan neraca mol dua penampung membedakan komposisi sesaat, komposisi satu fraksi dan rerata kumulatif. Dua grafik ekstraksi dan respons instrumen pada pembuka Bab 16 serta Gambar 16.3 menyoroti alasan memakai pembanding. Contoh 16.22 memisahkan perolehan ekstraksi 80 % dan faktor matriks 80 %, sehingga respons gabungan 64 %. Contoh 16.21 tidak lagi menyimpulkan keputusan keamanan dari satu pengukuran.
8. **Bab 17.** Pada 17.3, 2,28 × 1,8 / 0,10 = 41,04. Pembulatan satu desimal menghasilkan 41,0. Pada 17.5 nilai sebelum pembulatan memberi 141,3 dan 205,2 mL. Posisi model dibulatkan ke mL terdekat secara konsisten di gambar dan ringkasan. Angka lebih terperinci merupakan posisi model, dengan ketelitian input sekitar dua angka penting. Model eksklusi diperjelas pada batas bawah dan atas.
9. **Sistem belajar.** Satu kotak Jalur baca di setiap bab memakai kelas .strategi yang sudah ada. Lima rute lintas bab di bagian depan memberi titik masuk dari kasus nyata. Semua 70 contoh lama yang tidak memuat Perkiraan kini memiliki perkiraan kuantitatif atau dugaan kualitatif. Kotak lama dipertahankan. Gambar pembuka 5–18 menggunakan grafik konsep dalam palet seri. Jika ingin lebih banyak variasi, gantilah beberapa pembuka dengan ilustrasi alat atau sampel tanpa menghapus grafik informatifnya.

## Prioritas penelaahan selanjutnya

Setiap baris memisahkan uji yang sudah dilakukan dari usulan editorial berikutnya. Kecuali dinyatakan sebagai koreksi di atas, usulan di kanan adalah pertanyaan untuk penyunting.

| Bab | Uji sampel dalam audit/uji.py | Saran revisi berikut |
|---|---|---|
| 1 | 2,50 mmol/L Ca menjadi 100,195 mg/L | Bedakan kadar massa per volume dan massa per massa pada sampel dengan densitas berbeda. Audit setiap contoh batas regulasi. |
| 2 | Irisan 5,28–5,29 | Gunakan satu data berpasangan yang juga dihitung sebagai data bebas. Rinci akibat korelasi pada ketidakpastian selisih. |
| 3 | RSD sampling sekitar 8,06 % | Tambahkan satu data kalibrasi dengan residu melengkung tetapi koefisien determinasi tinggi. Minta pembaca memilih rentang. |
| 4 | CaCl₂ sekitar 0,0400 M | Telusuri kondisi suhu dan kekuatan ion tabel tetapan. Pisahkan konsentrasi formal, bebas dan aktivitas pada satu baris contoh. |
| 5 | Ag₂CO₃ sekitar 0,000127 M dalam model awal | Satukan contoh penyelesaian numerik dengan tabel residu neraca massa, neraca muatan, dan uji konvergensi. |
| 6 | Ag⁺ bebas 3,6 × 10⁻⁹ M dalam model sederhana | Prioritas tinggi. Cocokkan paket Ka₂ dan Ksp sulfida dengan konvensi yang sama. Periksa bentuk padatan, aktivitas dan kemungkinan kompleks. Perkuat perbandingan skema non-H₂S. |
| 7 | Cl sekitar 44,66 % | Gambar lintasan analit dari endapan ke filtrat dan air cucian. Bedakan oklusi, adsorpsi dan inklusi lewat kasus dengan arah bias berlawanan. |
| 8 | Cuka 4,95 % b/v, pH di kedua sisi ekuivalen | Cek sumber konduktivitas molar dan laju netralisasi. Jelaskan kapan regresi dua segmen tidak stabil. |
| 9 | Fraksi indikator biru 0,240 | Periksa pKa sitrat sesuai kondisi medium. Tambahkan diagram tiga ekuivalen formal dibandingkan titik yang benar-benar terpisah. |
| 10 | AgNO₃ mendekati 0,10000 M | Bandingkan Mohr, Volhard dan Fajans pada satu matriks yang sama. Tandai gangguan warna, adsorpsi dan reaksi endapan. |
| 11 | ΔΔG° sekitar −56,7 kJ/mol | Audit konsistensi semua pKa EDTA, log Kf, kompleks samping dan medium. Angka fraksi dari buku berbeda belum tentu dapat langsung dipertukarkan. |
| 12 | Etanol 0,288 g per 100 mL | Tambahkan perbandingan potensial baku, formal dan aktual pada satu sel. Cek tahun dan kondisi percobaan pada kotak sejarah. |
| 13 | E pada 10 mL sekitar 0,670 V | Verifikasi kondisi yang digunakan pada contoh redoks dengan sumber metode. Bedakan hasil contoh dari spesifikasi farmakope. |
| 14 | Bias Ni +30 %, pelucutan pada tujuh H | Cek log β hidroksida Al dan Fe serta konvensi Henry. Telusuri artikel Doerner–Hoskins dan pisahkan model kristal dari data riil. |
| 15 | Titik didih etanol sekitar 62,0 °C dalam pendekatan contoh | Periksa rentang berlaku koefisien Antoine dan perubahan azeotrop dengan tekanan. Tambah skema yang membedakan distilat dari refluks. |
| 16 | Koefisien distribusi 36,56 | Jadikan kasus faktor matriks berulang pada beberapa kadar. Ukur variasi, lalu nilai apakah koreksi tunggal masuk akal. |
| 17 | Kapasitas resin 4,524 meq/g | Cek data spesifik produsen dalam basis massa kering versus volume resin mengembang. Tambah neraca aliran untuk membran nyata. |
| 18 | Waktu di fase diam 75 %, optimum 1,155 mm/s | Verifikasi rumus empiris puncak berekor. Tambah kromatogram dengan gangguan yang bertumpang tindih dan dua pilihan integrasi. |

## Bahan bukti

- **struktur.txt** menguji susunan dan regenerasi. **periksa.txt** mencatat pemeriksaan bawaan proyek. **hasil.txt** berisi uji angka mandiri dan hitungan beberapa kasus batas. Nilai saat ini berlaku bagi paket ini saja.
- **SUMBER.md** memisahkan rujukan tambahan dari catatan penulis terdahulu. Rujukan metode tidak mengesahkan semua angka contoh. Basis data, kondisi eksperimen, konvensi satuan, rujukan keselamatan, serta syarat praktikum memerlukan telaah oleh dosen atau ahli sebelum publikasi.
- Tahap selanjutnya yang paling bernilai adalah pemeriksaan ilmiah per kelompok bab. Pertahankan kerangka 1–5 karena kelompok bab lain bergantung padanya. Lanjutkan ke 6–13, kemudian 14–18. Susun daftar koreksi berdasarkan bab, subbab dan nomor contoh agar tetap berlaku setelah halaman berubah.
