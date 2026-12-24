# Telaah dan pengembangan Astra 05

Salinan ini dibuat dari ZIP Induk 02 yang diunggah. Rancangan jilid menggunakan 18 kartu bab dan pembanding internasional pada halaman 27. Pertahankan versi lama di arsip. File rancangan PDF memuat perbandingan dan contoh, sedangkan Markdown memuat keputusan untuk tiap bab. Sumber tata letak di laporan/rancang05.py memakai bahan-rancangan05.txt dan gambar dalam paket.

## Titik perubahan naskah

- Bab 1. Pertahankan percobaan dua alat. Di 1.4 ditambahkan tabel ilustratif agar rasio tekanan memiliki alasan sebelum (1.4). Data ilustrasi tidak diperlakukan sebagai hasil laboratorium.
- Bab 2. Pembuka memisahkan dugaan dari pengukuran. Gambar 2.4 baru menunjukkan koreksi tekanan gas. Jalankan alat/gambar/gas_basah.py untuk membuat ulang. Akhir bab baru memetakan 38 butir tertunda, termasuk pengembangan 28 soal lama menjadi 45 soal. Uji kembali angka sebelum cetak. Beberapa latihan sengaja memakai model abstrak untuk membatasi tafsir operasional.
- Bab 4. Di 4.6 dua kondisi turunan dihubungkan dengan bentuk kurva. Penurunan dibagi menjadi penghilangan suhu, substitusi kembali dan uji rasio tanpa dimensi. Catatan tahun publikasi ada di sumber/bab04.md.
- Bab 10. Di 10.2 dibedakan arah termodinamik dan kecepatan. Di 10.3 kedua grafik dipisahkan dan perhitungan memakai satu acuan sekitar 1 bar. Di 10.5 satu koordinat jenuh tidak menentukan jumlah fase. Di 10.7–10.8 ditambahkan perkiraan untuk tiga contoh.

## Cakupan pemeriksaan

Pemeriksaan terarah pada struktur empat bab, bagian teks yang diubah, gambar, hitungan melalui skrip, rujukan internal dan pemetaan butir. Belum ada pembacaan independen setiap paragraf dan penyelesaian ulang seluruh 271 soal tanpa kunci. Belum seluruh rujukan primer dibuka. Tanda 18.5 dari alat/periksa.py merujuk ke subbab nukleasi. Lihat keluaran dalam laporan/cek-astra. Ketergantungan hitungan mencakup NumPy, SciPy dan CoolProp 8.1.0.

## Penyatuan

Jangan ganti seluruh repo dengan ZIP bila ada pekerjaan lebih baru. Bandingkan dengan DASAR.json dan daftar perubahan. Catatan yang lebih lama di laporan masing-masing bab menjelaskan putaran sebelumnya. Tidak ada perubahan pada nomor bab, pembagian pemegang, atau bahan sumber lama.
