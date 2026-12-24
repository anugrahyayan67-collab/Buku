# Bab 6 · Entalpi, kalorimetri, dan termokimia

**24 Desember 2026 · Selesai ditulis dan diuji mandiri.** Dikerjakan Claude atas penugasan langsung Septian, setelah Bab 5 digabung.

## Hasil membaca

| Sumber | Status |
|---|---|
| PANDUAN-SEPTIAN.md | Dibaca utuh sampai penanda akhir pada sesi yang sama, sebelum Bab 7 sampai 9 diperdalam |
| standar/ASTRA-08.md | Dibaca utuh pada sesi yang sama |
| Kartu Bab 6, bahan/bab06 isi dan soal | Dibaca |
| bahan/bab06 akhir | Dibaca. Pembahasan baru ditulis dari hitungan sendiri. |
| Bab 5 | Dibaca ketika ditelaah |
| Rujukan Bab 4, 7, 8, 9, dan 10 ke Bab 6 | Dibaca pada bagian yang merujuk |

Keputusan dari panduan itu: satu percobaan (5,00 g seng dari Contoh 5.6) dipakai untuk melahirkan entalpi; rumus baru muncul setelah pembaca melihat ke mana energinya pergi; teka-teki katup dari Bab 4 diselesaikan dengan neraca aliran sebelum koefisien Joule–Thomson diperkenalkan; dan setiap contoh memuat perkiraan serta makna hasilnya.

## Alur

Dua bak kalorimeter tidak sepakat karena udara ikut menerima energi (6.1). Entalpi lalu dilacak terhadap suhu (6.2), diukur (6.3), diikuti melalui perubahan fase (6.4), dicatat (6.5), dijumlahkan (6.6), dipindahkan ke suhu lain (6.7), dan dipakai (6.8). Di 6.9 entalpi muncul lagi pada zat yang mengalir. Penutup menunjukkan bahwa tanda ΔH tidak memberi arah, lalu menyerahkan pertanyaan itu ke Bab 7.

## Isi

9 subbab, 70 contoh, 19 gambar, 22 persamaan bernomor, 5 tabel data, 114 soal berkunci, 18 pembahasan, dan 25 pertanyaan konsep dengan alasan jawabannya. Semua 262 butir lama mempunyai status di kerja/bab06.csv.

## Koreksi terhadap naskah lama

- Amonium nitrat: naskah lama menyebut +28,1 kJ mol⁻¹ sebagai nilai sangat encer dan 25,7 sebagai nilai larutan pekat. Dengan data ion CODATA hasilnya +25,45, dan 25,69 sendiri adalah nilai pengenceran tak hingga.
- Hidrogen yang bocor: naskah lama menyebut pemanasan Joule–Thomson sebagai bahaya nyala tambahan. Hitungan pada entalpi tetap memberi kenaikan hanya 7 K dari 200 bar dan 31 K dari 700 bar.
- Suhu balik helium 40 K dan karbon dioksida diganti dengan nilai dari persamaan keadaan acuan.
- Entalpi sintesis amonia −91,88 kJ mol⁻¹ mengikuti CODATA (dulu −92,22), sama dengan bab lain.
- Perubahan suhu CO₂ di katup dari 50 bar −78 K. Taksiran linear −54 K diberi keterangan batasnya.

## Pemeriksaan

alat/hitung_bab06.py memeriksa angka contoh, termasuk yang berasal dari CoolProp dan tetapan Shomate. alat/hitung_soal06.py menghitung ulang kunci soal hitungan. Gambar dilihat satu per satu. gerbang.py dan periksa.py dijalankan. Seluruh uraian 6.1 sampai 6.9 dibaca ulang dari awal sampai akhir setelah selesai, dan pratinjau 59 halaman dilihat. Pada pembacaan itu diperbaiki antara lain suhu keluar hidrogen dari 700 bar (318 menjadi 329 K) dan kalimat keliru yang menyebut kapur hampir tidak memanaskan air. Pembacaan ulang dilakukan oleh penulis yang sama. Telaah independen dan uji pembaca belum ada.
