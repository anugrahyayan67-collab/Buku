# Bab 2 • Gas ideal sebagai model yang dapat diuji

23 Desember 2026 • Edisi Pertama • Astra 09 • TINJAU

## Hasil susun ulang

| Bagian | Draf masuk | Sekarang |
|---|---:|---:|
| Subbab | 7 | 7 |
| Contoh terurai | 10 | 19 |
| Ilustrasi | 5 | 11 |
| Latihan berkunci | 45 | 70 |
| Pembahasan pilihan | 9 | 14 |

Setiap subbab mempunyai 10 soal dan 2 pembahasan terperinci. Ada juga tujuh kuis cepat beserta jawaban dan 14 pertanyaan konsep beserta alasan. Lihat cek-09/susunan.txt untuk sebarannya. Naskah lain tetap seperti pada ZIP masuk. Word tersedia terpisah untuk membaca. Penyuntingan berikutnya menggunakan naskah sumber di bab02/.

## Alur penyelidikan

- **2.1.** Dua alat mengukur kenaikan yang sama tetapi memberikan rasio berbeda. Dua titik cocok dengan dua pola. Data baru, selang simpangan dan arah pengaruh saluran membedakan prediksi.
- **2.2.** Langkah khayal dari isobar ke isoterm menjelaskan isokor. Dari 4,20 bar diperoleh hipotesis suhu 315 K.
- **2.3.** Satu pasangan atom dihitung satu partikel. Neraca volume setara memisahkan produk dari pereaksi tersisa.
- **2.4.** Pembaca menilai lima data baru pada suhu acuan yang sama. Pengulangan menguji suatu penjelasan tanpa mengubah dugaan menjadi fakta tentang percobaan pertama.
- **2.5.** Selisih 0,20 bar diterjemahkan menjadi perubahan massa yang perlu dibedakan neraca. Dua pengisian memberi massa molar tanpa menimbang labu hampa.
- **2.6.** Dua sistem dengan fraksi mol sama memberi tekanan parsial berbeda. Volume yang dijangkau dalam campuran dibedakan dari volume gas setelah dipisahkan.
- **2.7.** Dua koreksi hampir meniadakan satu sama lain. Dua volume yang diukur pada kondisi berbeda dikembalikan ke jumlah mol sebelum dikurangkan. Bab ditutup dengan kesimpulan untuk catatan asli dan pertanyaan tentang gerak helium dan nitrogen.

## Uji ulang mandiri

Jalankan perintah berikut di akar proyek menggunakan Python 3. Hasil tersimpan di laporan/cek-09/.

~~~sh
python -B alat/soal.py bab02
python -B alat/hitung_bab02.py
python -B alat/hitung_soal02.py
python -B alat/uji_bab02_09.py
python -B alat/uji_pendalaman07.py
python -B alat/periksa.py 1 2 4 10 11
python -B alat/gerbang.py 2
~~~

Alat hitung memeriksa hasil terpilih dari 19 contoh. Skrip kunci memuat uji angka langsung lewat fungsi cek untuk 57 nomor berbeda, beberapa pemeriksaan logika tambahan dan pengecekan penanda pada seluruh 70 kunci. Pemeriksaan penanda tidak membuktikan isi jawaban. Nomor latihan terpilih, gambar, rujukan dan urutan diperiksa kembali. Peta lokasi lama disesuaikan di kerja/bab02.csv. Semua 47 halaman Word diperiksa pada pratinjau. Jumlah halaman dapat bergeser di perangkat lain.

Sebelum penetapan cetak, mintakan telaah independen untuk asumsi, kunci dan asal data lama. Uji baca terutama pada Contoh 2.10, 2.16 dan 2.19. Tidak ada PDF edisi baru di dalam proyek.
