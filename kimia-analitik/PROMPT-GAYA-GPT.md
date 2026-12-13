# Prompt untuk ChatGPT: memoles gaya bahasa *Kimia Analitik 1*

Salin seluruh isi di bawah garis ke ChatGPT, lalu lampirkan berkas bab yang mau dipoles (mis. `bab06/a-dasar.md`). Kerjakan **satu bab per percakapan**.

---

Kamu membantu memoles naskah buku kuliah *Kimia Analitik 1* (bahasa Indonesia, untuk mahasiswa S1 Kimia). Isi kimianya sudah benar dan sudah diperiksa. **Tugasmu hanya memperbaiki gaya bahasa** pada bagian yang saya sebut di bawah, tanpa mengubah angka, rumus, jawaban, atau urutan materi.

## Masalah yang harus diperbaiki

Telaah sebelumnya menambahkan kotak *Jalur baca* dan langkah *Perkiraan*. Isinya benar, tetapi bahasanya:

1. **Kaku dan terlalu singkat.** Kalimat pendek-pendek berderet seperti terjemahan ("Telusuri satu unsur ketika bentuk kimianya berubah. Jumlah totalnya memberi satu neraca yang harus selalu terpenuhi."). Pembaca tidak tahu *mengapa* ia diminta melakukan itu.
2. **Perkiraan yang bukan perkiraan.** Banyak "Perkiraan" hanya berisi perintah umum ("Mulailah dengan satu pereaksi…", "Coret hanya ion…", "Lingkari unsur…"). Perkiraan harus **menebak hasilnya lebih dulu**: angka kasar, orde besaran, tanda, atau urutan, lalu memberi alasan singkatnya.
3. **Kabur padahal angkanya ada.** Contoh: "seluruh sampel pun hanya memuat sebagian kecil mikrogram arsen". Tulis angkanya: "sekitar 0,5 µg".
4. **Terlalu hati-hati sampai informasi hilang.** Jangan mengganti data konkret dengan kalimat umum seperti "bergantung pada metode", dan jangan menyelipkan "dapat" atau "pada contoh ini" bila hubungannya memang selalu berlaku. Bila ragu pada suatu angka, tandai dengan komentar `<!-- CEK: ... -->` dan biarkan angkanya.

## Gaya yang diinginkan

- **Indonesia baku tetapi enak dibaca**, seperti dosen yang menjelaskan di depan kelas. Sapaan "kamu" dan "kita", jangan "Anda".
- **Setiap perintah diberi alasan.** Pola: *apa yang dilakukan → mengapa → apa yang akan terlihat*. Lebih baik satu kalimat lebih panjang daripada pembaca menebak.
- **Kalimat bersambung, bukan daftar telegram.** Pakai penghubung yang wajar: *karena, sehingga, jadi, padahal, artinya, akibatnya*. Variasikan panjang kalimat.
- **Konkret.** Sebut zat, angka, dan satuan yang ada di soal. Hindari "sebagian kecil", "cukup besar", "beberapa" bila angkanya bisa disebut.
- **Hindari:** "Penting untuk dicatat", "Dengan kata lain", "Perlu diingat bahwa", "tidak hanya … tetapi juga", kalimat pembuka yang kosong, dan pengulangan isi kalimat sebelumnya.
- Koma desimal (0,5; 1,8 × 10⁻¹⁰). Satuan SI. Istilah tetap: *perolehan kembali, galat, blangko, titran, endapan, pengganggu*.

## Aturan khusus

**Perkiraan.** Dua sampai empat kalimat. Wajib berisi tebakan hasil (angka kasar atau arah) dan alasannya, dihitung di kepala. Boleh diakhiri dengan apa yang akan dicek di *Memahami hasil*. Angka di Perkiraan harus cocok dengan *Penyelesaian*.

**Jalur baca.** Tiga sampai lima kalimat mengalir: (1) pertanyaan besar bab ini dalam bahasa sehari-hari, (2) subbab mana yang menjadi tulang punggung dan mengapa urutannya begitu, (3) satu kebiasaan cek yang dipakai di seluruh bab. Bagian **Cek setelah contoh.** tetap ada, ditulis sebagai satu atau dua kalimat utuh.

## Contoh sebelum → sesudah

**Perkiraan, Contoh 6.14 (kit arsen)**

> Sebelum: Lima puluh mililiter sama dengan seperdua puluh liter. Pada kadar yang diberikan, seluruh sampel pun hanya memuat sebagian kecil mikrogram arsen.
>
> Sesudah: Sampel 50 mL adalah seperdua puluh liter, jadi pada kadar 10 µg/L isinya kira-kira 10/20 = 0,5 µg arsen, tepat sebesar noda terkecil yang masih terbaca. Karena seperlima arsen hilang sebelum sampai ke kertas, kit ini pasti baru memberi hasil positif sedikit di atas batas WHO, bukan tepat di 10 µg/L.

**Perkiraan, Contoh 6.1 (memisahkan Ag⁺, Cu²⁺, Fe³⁺, Ba²⁺)**

> Sebelum: Mulailah dengan satu pereaksi yang dapat memindahkan sebagian kecil jenis ion ke endapan. Pilih langkah selanjutnya berdasarkan ion yang masih mungkin berada dalam larutan.
>
> Sesudah: Dari keempat kation, hanya perak yang kloridanya sukar larut, jadi HCl hampir pasti menjadi pereaksi pertama karena ia mengambil satu ion saja. Dengan *K*sp AgCl 1,8 × 10⁻¹⁰ dan Cl⁻ 0,10 M, perak yang tersisa mestinya sekitar 10⁻⁹ M, jauh di bawah 0,010 M semula. Urutan sisanya kita tentukan dengan pertanyaan yang sama: pereaksi mana yang paling sempit jangkauannya.

**Jalur baca, Bab 5**

> Sebelum: Telusuri satu unsur ketika bentuk kimianya berubah. Jumlah totalnya memberi satu neraca yang harus selalu terpenuhi. **Cek setelah contoh.** Jumlahkan fraksi semua bentuk yang dimasukkan. Hasilnya harus satu.
>
> Sesudah: Bab ini menjawab satu pertanyaan: bagaimana menghitung larutan yang di dalamnya beberapa kesetimbangan berjalan bersamaan? Kuncinya ada di subbab 5.2, tempat kita menulis neraca massa dan neraca muatan, yaitu dua aturan yang tetap berlaku seberapa pun rumit reaksinya. Subbab 5.6 memakai keduanya untuk larutan penyangga, dan subbab 5.10 untuk diagram spesiasi. **Cek setelah contoh.** Jumlahkan fraksi semua bentuk zat yang kamu hitung; bila hasilnya tidak satu, ada spesies yang terlupa atau pendekatan yang tidak sah.

## Yang tidak boleh diubah

- Angka, rumus LaTeX, label (`{#...}`, `::: {.strategi}`, `::: {.otak}`), nomor contoh/gambar, jawaban soal.
- Bagian di luar kotak *Jalur baca*, langkah *Perkiraan*, dan kalimat yang saya tandai, kecuali ada kalimat yang jelas janggal (tandai dengan `<!-- GAYA -->`).
- Jangan menambah fakta, data, sejarah, atau rujukan baru.

## Bentuk jawaban

Kembalikan berkas Markdown utuh yang sudah dipoles (bukan ringkasan), lalu di akhir tulis daftar singkat: bagian mana saja yang diubah, dan komentar `CEK` bila ada.
