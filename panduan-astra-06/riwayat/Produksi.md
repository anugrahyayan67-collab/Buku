# Pedoman produksi 1.0   /   Satu bab, satu penyunting akhir

## 1. Tentukan ruang kerja

Target satu sesi ialah satu bab lengkap. Dua bab dipertimbangkan hanya untuk revisi ringan yang berdekatan, sesudah bab pertama lolos dan sumber daya masih cukup. Topik padat boleh mengambil lebih dari satu sesi. Pertahankan kedalaman ketika waktu terbatas. Catat titik lanjut dan selesaikan bab aktif lebih dahulu.

Koordinator membuka kartu bab dan sumber aslinya. Baca pembuka, semua bagian relevan, gambar, tabel, soal, jawaban, serta uraian sebelum dan sesudah batas yang dipindahkan. Bila PDF dipakai, lihat gambarnya juga. Di Analitik ekstrak salinan ke folder kerja, periksa sumber pembangkit soal dan gunakan alat audit proyek. Simpan arsip asal tanpa perubahan.

Sebelum membagi pekerjaan, koordinator menetapkan berkas Kesepakatan.md. Isinya memuat tujuan, pengetahuan masuk dan keluar, contoh pengikat, daftar istilah dan simbol, nomor tiap bagian, data beserta kondisi, batas materi, serta pemilik contoh dan gambar. Tentukan bagian yang harus diperluas, dipertahankan, dipindahkan atau digabung. Catat alasan bagi apa pun yang dikeluarkan. Bila temuan mengubah rencana, perbarui versi kesepakatan dan beri tahu pemilik terkait.

## 2. Samakan gaya sebelum menulis

Seluruh agen membaca seluruh dokumen Standar, Kesepakatan.md dan potongan contoh di standar narasi. Koordinator menulis contoh pembuka, satu paragraf sulit dan transisi menuju bagian berikutnya menggunakan materi bab. Setiap penulis menyampaikan garis besar dan satu paragraf pertama sebelum menyelesaikan seluruh bagiannya. Koordinator menyelaraskan kedalaman dan menyelesaikan perbedaan istilah pada tahap ini tanpa meminta keputusan rutin kepada Septian.

Gunakan bahasa Indonesia baku yang alami. Pertahankan istilah Indonesia dan padanan internasional saat pertama kali berguna. Pakai koma desimal, simbol unsur baku, muatan yang jelas, satuan konsisten, dan argumen logaritma tanpa dimensi. Untuk Markdown sumber pakai LaTeX untuk persamaan dan ikuti format pengolah jilid apabila sudah ada. Definisikan simbol yang dapat ambigu. Jangan mengganti konvensi antarhalaman tanpa penjelasan.

## 3. Bagi pekerjaan dalam gelombang

- P01 dan seterusnya mengerjakan satu atau dua unit yang bersebelahan. Satu unit sulit boleh berdiri sendiri. Tiga unit ringan boleh digabung agar alur tidak pecah. Anggap pembagian pada kartu sebagai titik awal. Jangan membuat satu agen menulis seluruh bab kedua ketika bab pertama belum diuji.
- Setiap penulis memiliki folder sendiri dan hanya menyunting bagiannya. Kirim kepada penyunting uraian utuh, rumus, contoh yang sudah dibahas, perkiraan yang beralasan, catatan sumber, soal beserta kunci, kebutuhan gambar, gagasan yang sudah dijelaskan dan bekal menuju bagian berikut. Hindari pembukaan bab dan ringkasan lokal yang sama di setiap bagian.
- Agen visual mengerjakan diagram akurat berdasarkan spesifikasi bersama. Agen latihan menggabungkan soal dari penulis dan membuat latihan lintas subbab. Kedua peran boleh dirangkap bila pekerjaan ringan. Sesuaikan jumlah gelombang dengan kapasitas yang tersedia.
- Setelah naskah digabung, pemeriksa ilmiah independen memeriksa seluruh bab. Pemeriksa bahasa membaca dari awal sampai akhir sebagai mahasiswa baru. Pemeriksa soal menyelesaikan soal dari awal tanpa melihat kunci. Hindari penulis menjadi satu-satunya pemeriksa bagiannya. Semua pemeriksa mengirim catatan, tanpa mengubah naskah induk secara bersamaan.
- Bila agen paralel tidak tersedia, pisahkan pekerjaan menjadi tahap berurutan dengan daftar uji sama. Ungkapkan keterbatasan independensi dan catat pemeriksaan kedua yang masih dibutuhkan.

## 4. Satukan suara dan selesaikan temuan

Penyunting utama memiliki naskah induk. Baca tiap sambungan mulai dua paragraf sebelum hingga dua paragraf sesudah batas subbab. Periksa apakah kesimpulan lama menjadi alasan untuk langkah baru, istilah tidak diperkenalkan dua kali, narasi tidak berubah menjadi daftar, dan tidak ada pertanyaan yang hanya menjadi hiasan. Baca seluruh bab tanpa catatan agen. Kembalikan pembaca ke fenomena pembuka. Tambahkan jalur baca, ringkasan untuk mencatat, kuis setelah contoh, latihan bertingkat, kunci, pembahasan yang diperlukan untuk belajar mandiri, bacaan, indeks dan rujukan silang.

Catat tiap masalah sekali di Temuan.csv. Jika beberapa agen menemukan masalah sama, gabungkan buktinya pada satu baris. Dahulukan salah konsep, angka, gambar dan kunci, kemudian alur dan penyeragaman. Koreksi di sumber, perbarui semua turunannya dan uji ulang bagian yang terkait. Bila reviewer berbeda pendapat, gunakan bukti yang dapat dilacak, catat alasan pilihan dan pertahankan status terbuka jika belum dapat diputuskan.

Jika dua bab memakai definisi bersama, tetapkan definisi induk dan rujukan internal per jilid. Catat perubahan di Keputusan.md. Hindari menulis ulang bab yang sudah lulus ketika persoalan hanya menyangkut satu tabel. Perubahan data atau konsep dasar membuka kembali seluruh bagian yang bergantung padanya.

## 5. Gerbang penyerahan

Status per bab dan unit memakai BELUM, AKTIF, TINJAU, TERTAHAN atau LULUS. LULUS berarti naskah siap ditata. Cetak final memerlukan pemeriksaan setelah tata letak. Simpan versi lama terlebih dahulu. Jalankan dari akar paket, misalnya:

    python Alat/periksa.py
    python Alat/periksa.py KF-01 --siapkan
    python Alat/periksa.py KF-01

Perintah siapkan tidak menimpa berkas lama. Isi Kerja/KF-01 dengan Naskah.md, Gambar, Inventaris.csv, Bukti.csv, Temuan.csv, Kesepakatan.md dan Serah.md. Naskah boleh menjadi berkas pengantar yang menautkan semua bagian dan hasil bab gabungan. Isi Tinjauan.csv untuk tiap pemeriksaan. Rekam bukti spesifik yang dapat dibuka, identitas pemeriksa dan versi. Semua unit memerlukan hasil serta bukti uji. Jika berkas yang dinilai berubah, perbarui nomor versi dan tinjau kembali dampaknya.

Serahkan ZIP progres kumulatif berisi semua hasil Kerja sejauh ini, standar, tugas, alat, tabel terbaru, Keputusan.md dan LANJUT.md. Pertahankan Sumber dan Rancangan dalam paket induk terpisah untuk menghemat unggah. Sertakan pratinjau bila membantu. Beri Claude naskah bersih, sumber gambar dan keterangan serta catatan bagian yang belum siap. Setelah tata letak, cocokkan simbol, gambar, tabel, kunci serta nomor rujukan terhadap naskah yang lulus. Simpan catatan cetak terpisah.
