# Satu proyek yang dapat berpindah tangan

Septian mengirim **ZIP utuh**. Setiap akun bekerja pada salinan lengkapnya. Hanya bagian yang ditugaskan yang disunting. Akun baru dapat mengambil alih bab apa pun yang ditugaskan Septian. Nama pemegang di bawah membantu mencegah dua pihak mengubah naskah yang sama.

| Pemegang awal | Bab | Tanggung jawab lain |
|---|---|---|
| Akun 1 | 1–6 | Menjaga contoh penerapan di Bab 1 |
| Akun 2 | 7–9 | Lampiran C dan penelusuran data |
| Claude | 10–12 | Lampiran B, D, E, penyatuan, penyuntingan akhir, indeks, desain dan PDF ketika diminta |
| Akun 3 | 13–18 | Lampiran A dan penjelasan matematika |

## Ketika hanya satu AI yang bekerja

Selesaikan satu kelompok subbab berdekatan, baca ulang dari awal kelompok, lalu lanjutkan ke kelompok berikutnya. Tanggung jawab mencakup cakupan, penyusunan materi, penalaran, bahasa, hitungan, sumber, gambar, contoh, latihan, kunci dan sambungan. Periksa lagi bab yang disatukan. Kerja sendirian memakai standar yang sama dengan kerja tim.

## Bila Septian meminta subagen

Pakai sesedikit yang benar-benar membantu. Untuk bab biasa, AI utama dapat memegang satu kelompok dan memberi satu atau dua kelompok lain kepada paling banyak dua subagen. Untuk Bab 14–17, subagen ketiga dapat dipakai bila beban memang memerlukannya. Jika bagiannya pendek, kerjakan sendiri. Hindari pembagian berdasarkan profesi, misalnya satu orang hanya menyunting bahasa tanpa mengetahui dasar hitungannya.

Contoh Bab 3 dengan dua subagen. AI utama memegang 3.1–3.3, penulis kedua 3.4–3.5, penulis ketiga 3.6–3.8. Jika hanya satu pembantu, pertimbangkan pembagian 3.1–3.4 dan 3.5–3.8. Sesuaikan setelah melihat beban sesungguhnya. Semua membaca pedoman yang sama. Setiap penulis membaca konteks bab, akhir kelompok sebelumnya dan awal kelompok berikutnya. Jika belum ditulis, sepakati bekal pembaca, notasi, contoh pengikat, data dan nomor sementara sebelum berpisah.

Untuk menghemat pengulangan, AI utama cukup membuat satu peta sumber dan pembagian. Penulis bagian memeriksa sendiri bukti yang menopang klaimnya. Setiap penulis menuntaskan semua pekerjaan pada bagiannya dan menyerahkan bahan akhir bab beserta sumber dan hasil hitungan kepada AI utama. Hanya satu pihak yang menyunting berkas bersama. AI utama menyatukan, menyelesaikan rujukan, membaca bab utuh dan menjalankan uji ulang. Pertahankan satu gaya. Jangan memecah ZIP untuk setiap penulis.

## Berkas yang dibawa kembali

- Untuk bab NN, sunting babNN/, alat/gambar/babNN.py beserta skrip khusus gambarnya, alat/hitung_babNN.py, alat/hitung_soalNN.py, kerja/babNN.csv, sumber/babNN.md, laporan/babNN.md dan serah/babNN.md. Salin serah/MODEL.md jika catatan bab belum ada. Pakai berkas telaah tersendiri di laporan/babNN-telaah.md apabila perannya hanya menelaah.
- Untuk lampiran, gunakan lampiran/ beserta skrip, sumber dan laporan lampiran yang bersangkutan. Buat folder saat pertama diperlukan. Simpan bahan lama.
- Pada kerja paralel, penggabung yang memperbarui daftar global, aturan, peta dan LANJUT.md. Untuk satu alur berurutan, AI yang sedang memegang proyek boleh memperbarui progres global. Tulis dari versi ZIP mana pekerjaan dimulai. Pertahankan DASAR.json agar pekerjaan paralel dapat dibandingkan.
- Jika sebuah topik perlu diperbaiki di bab lain, tulis lokasi dan usulnya di laporan. Jangan menjalankan alat/nomor.py pada cabang paralel karena alat itu dapat mengubah rujukan lintas bab.

## Pemeriksaan dan pengemasan

Contoh untuk Bab 1. Jalankan dari folder yang berisi 00-MULAI.txt. Ganti 01 pada nama berkas dan 1 pada argumen angka menurut bab.

~~~sh
python3 -B alat/hitung_bab01.py
python3 -B alat/hitung_soal01.py
python3 -B alat/soal.py bab01
python3 -B alat/periksa.py 1
python3 -B alat/gerbang.py 1
python3 -B alat/oper.py
python3 -B alat/oper.py --kemas ../KF1-A06-Bab01-TINJAU-02.zip
~~~

Bila baru ada materi, gunakan gerbang.py 1 materi. Skrip hitungan dan gambar tertentu memakai paket di alat/DEPENDENSI.txt. Alat oper.py hanya memerlukan pustaka standar Python. Perintah tanpa opsi menampilkan berkas yang berubah sejak dasar Astra 06. Opsi --baca 1 mengeluarkan satu bab dalam urutan baca, termasuk akhir bab, tanpa mengubah berkas. Gambar asli ada di folder fig bab tersebut.

Jika lingkungan tak mendukung Python, buka dan cocokkan tabel kerja, gambar beserta rujukannya, sumber, nomor soal dan kuncinya secara manual. Pertahankan semua berkas lalu kompres **isi folder proyek** menjadi ZIP baru. Periksa 00-MULAI.txt ada di tingkat teratas, buka lagi sampel naskah dan satu gambar, lalu laporkan pemeriksaan yang belum dapat dijalankan. Jika tidak dapat membuat ZIP, katakan terus terang dan jangan menyatakan salinan lengkap sudah tersedia.

## Dua ZIP pulang dari akun berbeda

Ekstrak salinan utama ke folder tersendiri. Dari dalamnya jalankan perintah berikut.

~~~sh
python3 -B alat/oper.py --banding ../hasil-akun-lain.zip
~~~

Alat membandingkan isi dengan dasar Astra 06. Tidak ada berkas yang ditimpa. Jika dasar berbeda, cari versi bersama terlebih dahulu. Jika kedua pihak mulai dari versi yang lebih baru daripada Astra 06, perbandingan ini sengaja konservatif. Cocokkan juga catatan serah dan ZIP terakhir yang benar-benar dipakai bersama.

1. Simpan kedua ZIP awal. Bekerjalah pada salinan penggabungan. Pertahankan perubahan yang hanya ada di satu pihak setelah memeriksa lingkupnya.
2. Jika satu jalur berubah berbeda di kedua pihak, baca kedua perubahan dalam konteks. Satukan isi yang kompatibel. Tunda bagian yang betul-betul memerlukan keputusan dan catat lokasinya. Waktu modifikasi berkas saja tidak menentukan versi yang benar.
3. Satukan sumber, soal, skrip dan gambar bersama naskahnya. Bangkitkan ulang z-akhir.md dari kedua masukan sesudah penggabungan. Periksa sambungan bab dan berkas yang dihasilkan ulang.
4. Perbarui progres, temuan terbuka dan titik lanjut. Kemas sekali lagi sebagai **satu ZIP lengkap** dengan nama baru. Pertahankan nama asli berkas yang tidak disentuh. Tidak ada pengiriman otomatis ke pihak lain.
