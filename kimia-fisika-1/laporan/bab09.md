# Bab 9 · Energi bebas dan hubungan Maxwell

**23 Desember 2026 · Selesai ditulis dan diuji mandiri.** Dikerjakan Claude atas penugasan langsung Septian.

## Hasil membaca

| Sumber | Status |
|---|---|
| bahan/bab09 (isi, akhir, soal) dan kartu | Dipakai sebagai dasar; setiap butir dipetakan di kerja/bab09.csv |
| Bab 7, Bab 8, dan catatan serahnya | Dipakai untuk pembagian isi dan rujukan |
| Sumber sejarah dan data | Bagian yang tercatat di sumber/bab09.md |

Keputusan: kendala percobaan mendahului definisi. Helmholtz dan Gibbs digabung dalam 9.2 supaya syarat keduanya dapat dibandingkan. Pemuaian dan kompresibilitas mendapat subbab sendiri.

## Alur

Insinyur baterai seng bertanya apakah 350,5 kJ dapat seluruhnya menjadi listrik. Batasnya dihitung dengan entropi total di 9.1, lalu tanpa menghitung lingkungan di 9.2 dan 9.3. Kemiringan energi Gibbs (9.4 dan 9.5) memberi entropi dari voltmeter, membuka hubungan Maxwell (9.6), dan sampai ke botol air serta katup (9.7). Sel yang sama kembali di tempat dingin (9.8) dan di udara (9.9). Tabel penutup menjawab pertanyaan pembuka.

## Isi

9 subbab, 57 contoh, 22 gambar, 21 persamaan bernomor, 123 soal berkunci, 15 pembahasan, dan 29 pertanyaan konsep beserta alasan jawabannya. Naskah lama memuat 20 contoh, 8 gambar, dan 78 soal. Semua 221 butir lama mempunyai status di kerja/bab09.csv.

## Perubahan terhadap naskah lama

- Contoh Ellingham memakai seng menggantikan besi, sehingga terhubung dengan pembuka.
- Data amonia, seng, dan metana dihitung ulang. Hasil dengan Δ*H* tetap dibandingkan dengan tabel JANAF.
- Titik balik penguraian metana ditampilkan bersama kesalahannya, 927 K dibandingkan dengan sekitar 820 K.
- Kestabilan termodinamika dan kinetik diperluas dengan hidrogen peroksida, yang stabil terhadap unsurnya tetapi tidak terhadap air dan oksigen.

## Pemeriksaan

alat/hitung_bab09.py menghitung angka contoh dan alat/hitung_soal09.py menghitung kunci. Gambar dilihat satu per satu dan pratinjau 57 halaman dilihat dalam ukuran kecil. gerbang.py, periksa.py, dan oper.py dijalankan. Pembacaan ulang dilakukan oleh penulis yang sama. Telaah independen dan uji pembaca belum ada.
