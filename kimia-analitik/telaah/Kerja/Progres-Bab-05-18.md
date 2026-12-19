# Progres telaah Bab 5–18 (Claude)

- Kode pekerjaan: POLES-05-18 (pemolesan kalimat + cek ulang angka)
- Versi asal: Induk 03 (commit 254247d)
- Mode: poles bahasa per subbab, angka dihitung ulang dengan Python sebelum kalimat yang memuat angka diubah; label, persamaan, dan struktur tidak diubah.
- Catatan: pemolesan Bab 4 sempat dibuat lalu dibatalkan atas permintaan penyusun (mulai dari Bab 5).

## Bab 5 — selesai dipoles
- Berkas berubah: bab05/a-sistematis.md, b-kelarutan.md, c-penyangga.md, d-poliprotik.md, e-diagram.md.
- Koreksi isi: "ion netral" → spesies tidak bermuatan; [H⁺] "sepuluh juta" → "enam juta" kali; *K*sp "ribuan" → "ratusan sampai jutaan" kali; perbandingan pengenceran vs penambahan basa kuat pada NaH₂PO₄; Perkiraan Contoh 5.20 diisi taksiran angka.
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.
- Temuan terbuka: tidak ada. Teks akhir bab (_akhir.md) belum dipoles.

## Bab 6 — selesai dipoles
- Berkas berubah: bab06/a-dasar.md, b-golongan.md, c-golongan.md, d-anion.md, e-modern.md ("coklat" → "cokelat").
- Koreksi isi: Fe³⁺ "direduksi" oleh H₂S (rumusan sempat keliru saat poles, sudah dibetulkan); Na perlu uji nyala (Contoh 6.4); Sn/Cd terbawa ke golongan III (Contoh 6.6); Mn tetap mengendap sebagai MnS; hidrolisis Al³⁺ menjelaskan pH 3; Perkiraan Contoh 6.12 ditulis ulang; ICP-MS "ribuan kali" lebih encer.
- Semua angka Contoh 6.1–6.14 yang disentuh dihitung ulang dengan Python (lihat kartu Bab-06).
- Uji: periksa.py, cocokkan_soal.py (1202 cocok), periksa_proyek.py --ulang lolos.

## Tindakan berikutnya
- Bab 7 dan seterusnya dengan cara yang sama.
