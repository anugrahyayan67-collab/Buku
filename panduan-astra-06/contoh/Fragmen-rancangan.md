# Contoh gaya dari rancangan (Bab 1 dan Bab 9)

Fragmen ini menunjukkan tahap rancangan. Untuk naskah Bab 1 dan penomoran terbaru, lihat contoh/bab01/ dan standar/ASTRA-06.md. Nomor contoh serta gambar di fragmen Bab 9 masih sementara. Tata letak kotak mengikuti ATURAN.md.


Bab 1 / Membaca sebuah pengukuran

Contoh naskah pembuka dan subbab 1.5 • Data ilustratif

Pada sebuah tabung gas terpasang dua alat pengukur tekanan. Selama beberapa menit, angka pada keduanya tidak berubah. Alat pertama menunjukkan 2,00 bar, sedangkan alat kedua menunjukkan 3,00 bar. Seorang mahasiswa yang mencatat hasil percobaan itu menuliskan kedua angka tersebut di buku kerjanya, lalu menambahkan satu keterangan yang kelak menentukan seluruh perhitungannya. Bagian belakang selaput alat pertama terbuka ke udara luar.

Apa yang menekan selaput alat ukur

Gas di dalam tabung menekan salah satu sisi selaput. Di sisi lain, udara ruangan juga memberikan tekanan, tetapi arahnya berlawanan. Seandainya tekanan gas di dalam tabung tepat sama dengan tekanan udara luar, kedua pengaruh itu akan saling mengimbangi. Jarum alat pertama akan menunjuk nol, meskipun di kedua sisi selaput masih ada gas. Ketika alat itu menunjukkan 2,00 bar, kita tahu seberapa besar tekanan gas melebihi tekanan udara luar. Selisih ini disebut tekanan ukur. Alat kedua menggunakan acuan vakum dan menyatakan tekanan absolut. Untuk membandingkan pembacaan kedua alat, kita perlu mengetahui tekanan udara di ruangan ketika pengukuran dilakukan.

Contoh 1.5 / Dua angka untuk satu keadaan

Barometer di ruangan menunjukkan 1,00 bar. Jika kedua alat bekerja dengan baik, kita mengharapkan angka pada alat pertama lebih kecil tepat sebesar tekanan udara yang ikut menekan sisi belakang selaputnya.

Karena tekanan ukur adalah selisih antara tekanan absolut dan tekanan udara luar, penjumlahan berikut mengembalikan bagian yang telah dikurangkan oleh alat pertama. Semua suku menyatakan gaya per satuan luas dan dinyatakan dalam satuan yang sama.

p absolut = p ukur + p udara = 2,00 bar + 1,00 bar = 3,00 bar

Kedua pengukuran itu konsisten. Ketika kita kelak menghitung jumlah gas dari tekanan, volume, dan suhu, nilai yang kita perlukan adalah 3,00 bar. Jika kita memakai 2,00 bar, pergantian cuaca di luar tabung seolah-olah dapat mengubah jumlah gas dalam tabung kaku yang tertutup rapat dan bersuhu tetap.

Cek setelah contoh

Tekanan udara turun menjadi 0,98 bar, sedangkan keadaan gas di dalam tabung tetap. Alat pertama kini membaca 2,02 bar. Kenaikan 0,02 bar itu berasal dari berkurangnya tekanan pada sisi luar selaput. Alat kedua tetap membaca 3,00 bar.


Bab 9 / Membaca kurva energi Gibbs

Contoh naskah 9.5 • Dari makna turunan menuju stabilitas fase

Bayangkan kita memanaskan cairan murni di bawah piston yang menjaga tekanannya tetap. Kita memilih tekanan yang memungkinkan cairan dan uap berada dalam kesetimbangan, lalu memusatkan perhatian pada selang suhu sempit di sekitar titik didih. Dalam selang ini zat tetap utuh dan kita cukup membandingkan dua fase.

Untuk menentukan fase mana yang lebih stabil, kita membandingkan energi Gibbs dari jumlah zat yang sama pada suhu dan tekanan yang sama. Itulah alasan kita memakai energi Gibbs molar, Gₘ. Pada suhu tertentu, fase dengan Gₘ lebih rendah lebih stabil di antara kedua pilihan itu.

Gambar 9.1 Sketsa lokal tanpa skala. Garis putus-putus mewakili uap. Perpanjangan garis menunjukkan perbandingan dua fase di sekitar titik didih.

Perhatikan garis tegak pada T₁. Jika kita mengikutinya dari bawah ke atas, kita akan menjumpai garis cairan lebih dahulu. Pada T₂ urutannya terbalik. Untuk menjelaskan perubahan urutan itu, kita perlu membaca satu informasi lagi dari gambar, yakni seberapa cepat masing-masing garis turun ketika suhu dinaikkan.

Untuk satu mol zat murni dalam satu fase, pada tekanan tetap, persamaan fundamental memberi hubungan berikut.

(∂Gₘ/∂T)ₚ = −Sₘ

Ruas kiri menyatakan perubahan energi Gibbs molar per kenaikan suhu yang sangat kecil. Satuannya joule per mol per kelvin, sama dengan satuan entropi molar. Di sekitar titik didih biasa, entropi molar uap lebih besar daripada entropi molar cairan. Akibatnya, untuk kenaikan suhu yang sama, energi Gibbs molar uap turun lebih banyak.

Di titik perpotongan, memindahkan sedikit zat dari cairan ke uap tidak mengubah energi Gibbs total pada suhu dan tekanan tersebut. Kedua fase dapat berdampingan dalam kesetimbangan. Bila tekanan diubah, kita perlu membandingkan kedua kurva lagi pada tekanan yang baru.


Dari grafik ke pengujian model

Contoh 9.1 / Apakah selisihnya membesar?

Pada suhu T₁, energi Gibbs molar uap suatu zat lebih tinggi 120 J/mol daripada cairannya. Di sekitar suhu itu, entropi molar uap melebihi entropi molar cairan sebesar 80 J/(mol K). Perkirakan selisih energi Gibbs molar setelah kenaikan suhu 1,0 K pada tekanan tetap. Angka ini dibuat untuk latihan dan tidak mewakili zat tertentu.

Perkiraan

Garis uap turun lebih curam. Selisih awal positif akan menyusut, tetapi penurunan sekitar 80 J/mol selama satu kelvin masih lebih kecil daripada selisih awal. Jadi cairan semestinya tetap lebih stabil.

Penyelesaian

Ambil selisih dengan urutan uap dikurangi cairan dan sebut hasilnya D. Karena kemiringan setiap kurva sama dengan negatif entropi molarnya, kemiringan D sama dengan negatif selisih entropi molar. Dalam selang suhu kecil ini kita anggap kedua kemiringan tetap. Kita lalu dapat menghitung perubahan tinggi dari kemiringan dikalikan lebar selang suhu.

D akhir ≈ 120 J/mol − 80 J/(mol K) × 1,0 K = 40 J/mol

Kelvin saling menghapus sehingga hasilnya kembali menyatakan energi per mol. Tanda positif berarti uap masih memiliki energi Gibbs molar yang lebih tinggi. Nilai 40 J/mol menyatakan selisih kedua fase pada suhu akhir, sedangkan 80 J/mol menyatakan besarnya penyusutan selisih selama pemanasan.

Latihan lanjutan dan pembahasan

1. Perkirakan kenaikan suhu dari T₁ sampai kedua fase setimbang. Dengan pendekatan yang sama, selisih 120 J/mol habis pada 120 dibagi 80, yaitu 1,5 K. Perkiraan ini masuk akal selama selisih entropi hampir tetap dalam rentang tersebut.

2. Seorang pembaca memperpanjang kedua garis lurus sejauh 200 K. Informasi apa yang ia perlukan? Ia perlu mengetahui perubahan entropi terhadap suhu, misalnya melalui kapasitas kalor, serta memastikan bahwa fase yang dibandingkan masih relevan dan zat tetap stabil secara kimia.

3. Pada titik potong, apakah jumlah mol uap harus sama dengan jumlah mol cairan? Kesamaan energi Gibbs molar menentukan syarat koeksistensi. Untuk mengetahui banyaknya masing-masing fase diperlukan informasi lain, misalnya volume total, jumlah zat, dan volume molar setiap fase.
