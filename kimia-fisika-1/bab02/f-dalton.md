## 2.6 Campuran gas, fraksi mol, dan hukum Dalton

Udara yang kita timbang dalam labu mengandung nitrogen, oksigen, argon, dan sejumlah kecil gas lain. Alat pengukur tekanan hanya memberi satu angka untuk seluruh campuran. Untuk mengetahui berapa bagian tekanan yang berasal dari oksigen, bayangkan kita dapat mengeluarkan gas lain tanpa mengubah suhu, volume, ataupun jumlah oksigen.

Oksigen yang tertinggal tetap menempati seluruh labu. Jika jumlahnya $n_{\mathrm{O_2}}$ mol, tekanannya dalam model ideal adalah $n_{\mathrm{O_2}}RT/V$. Kita dapat melakukan percobaan pikiran yang sama untuk setiap komponen. Tekanan yang akan diberikan komponen $J$ jika menempati sendiri seluruh volume campuran pada suhu yang sama disebut **tekanan parsial** dalam model gas ideal,

$$
p_J=\frac{n_JRT}{V}. \qquad \text{(2.7)}
$$

Ketika semua gas berada bersama, molekul setiap komponen menumbuk dinding. Dalam model ideal, pada suhu dan volume tetap sumbangan satu komponen tidak berubah karena kehadiran komponen lain selama jumlah molekul komponen itu tetap. Karena gaya yang diberikan pada bidang yang sama dapat dijumlahkan, kita peroleh **hukum Dalton**,

$$
p=p_A+p_B+\cdots=(n_A+n_B+\cdots)\frac{RT}{V}. \qquad \text{(2.8)}
$$

Perhatikan bahwa penyebut setiap suku adalah volume seluruh wadah. Menyediakan sebagian volume tersendiri untuk tiap gas akan menggambarkan keadaan lain, misalnya dua gas yang masih dipisahkan sekat.

Di subbab 1.2 kita membandingkan jumlah mol satu komponen dengan jumlah mol seluruh campuran. Perbandingan ini disebut **fraksi mol**. Jika jumlah zat total $n=n_A+n_B+\cdots$, pembagian persamaan (2.7) dengan (2.8) menghapus faktor $RT/V$ yang sama pada pembilang dan penyebut.

::: {.inti}
**Dari komposisi ke tekanan parsial**

$$
x_J=\frac{n_J}{n},\qquad \frac{p_J}{p}=x_J,\qquad p_J=x_Jp. \qquad \text{(2.9)}
$$

Fraksi mol $x_J$ tidak bersatuan. Jumlah semua fraksi mol sama dengan satu karena setiap mol dihitung tepat sekali. Dalam campuran ideal, penjumlahan semua tekanan parsial mengembalikan tekanan total.
:::

Jika hanya ada satu jenis gas, fraksi molnya satu dan tekanannya sama dengan tekanan total. Jika suatu komponen tidak ada, tekanan parsialnya nol. Untuk campuran nyata, interaksi antarjenis molekul dapat membuat tekanan yang diperoleh dengan mengisolasi komponen berbeda dari nilai $x_Jp$.

::: {.contoh}
**Contoh 2.8 · Tekanan parsial udara kering**

Gunakan komposisi udara kering ilustratif dengan fraksi mol N₂ sebesar 0,7808, O₂ sebesar 0,2095, dan Ar sebesar 0,0093. Sisanya adalah gas lain. Hitung tekanan parsial setiap bagian pada tekanan total 1,00 atm.

**Perkiraan.** Hampir empat perlima tekanan berasal dari nitrogen dan sekitar seperlima dari oksigen. Argon menyumbang kurang dari seperseratus atmosfer.

**Penyelesaian.** Jumlah ketiga fraksi mol adalah 0,9996. Sisanya $1-0{,}9996=0{,}0004$. Untuk oksigen, $p_{\mathrm{O_2}}=0{,}2095(1{,}00\ \mathrm{atm})$. Dalam kilopascal kita peroleh

$$
p_{\mathrm{O_2}}=(0{,}2095)(1{,}00\ \mathrm{atm})
\frac{101{,}325\ \mathrm{kPa}}{1\ \mathrm{atm}}\approx21{,}2\ \mathrm{kPa}.
$$

Kita lakukan perkalian serupa untuk setiap komponen. Kolom atm memuat angka antara sebelum pembulatan. Untuk tabel ini gunakan 1 atm ≈ 760 mmHg.

| Komponen | $p_J$ (atm) | $p_J$ (mmHg) | $p_J$ (kPa) |
|---|---:|---:|---:|
| N₂ | 0,7808 | 593 | 79,1 |
| O₂ | 0,2095 | 159 | 21,2 |
| Ar | 0,0093 | 7,1 | 0,94 |
| Gas lain | 0,0004 | 0,3 | 0,04 |

**Memahami hasil.** Gunakan angka sebelum pembulatan untuk menjumlahkan kembali tekanan. Sekarang bayangkan kita membawa sampel udara dengan komposisi yang sama ke tempat tinggi dan membiarkannya mengembang hingga tekanan total 0,500 atm pada suhu tetap. Tekanan parsial oksigen menjadi $0{,}2095(0{,}500\ \mathrm{atm})\approx0{,}105\ \mathrm{atm}$, sekitar separuh nilai awal. Penurunan tekanan parsial oksigen di tempat tinggi dapat mengurangi ketersediaan oksigen untuk pernapasan meskipun persentase oksigennya hampir sama.
:::

::: {.contoh}
**Contoh 2.9 · Tekanan parsial oksigen di bawah air**

Dalam model hidrostatik, tekanan campuran gas yang dihirup penyelam sama dengan tekanan air di sekelilingnya. Gunakan $x_{\mathrm{O_2}}=0{,}2095$, tekanan permukaan 101 325 Pa, massa jenis air laut tetap 1 025 kg m⁻³ dan $g=9{,}807\ \mathrm{m\,s^{-2}}$. Berapa tekanan parsial oksigen pada kedalaman 30 m? Pada kedalaman berapa persamaan ini menghasilkan angka pembanding 1,4 atm untuk oksigen?

**Perkiraan.** Setiap 10 m air menambah sekitar satu atmosfer. Pada 30 m tekanan total sekitar empat atmosfer, sehingga tekanan parsial oksigen mendekati 0,8 atm. Untuk mencapai 1,4 atm diperlukan tekanan total lebih besar lagi.

**Rencana.** Pada bagian pertama, hitung tekanan absolut dari kedalaman lalu ambil bagian oksigen. Pada bagian kedua balik urutannya. Nilai pembanding dipakai untuk latihan aljabar dan tidak menetapkan kedalaman aman.

**Penyelesaian.** Seperti pada subbab 1.5, tekanan di permukaan ikut menekan kolom air. Pada kedalaman $h$ diperoleh

$$
\begin{aligned}
p&=p_\text{permukaan}+\rho gh\\
&=101\,325\ \mathrm{Pa}+(1\,025\ \mathrm{kg\,m^{-3}})(9{,}807\ \mathrm{m\,s^{-2}})(30\ \mathrm{m})\\
&\approx4{,}03\times10^5\ \mathrm{Pa}\approx3{,}98\ \mathrm{atm},\\
p_{\mathrm{O_2}}&\approx0{,}2095(3{,}9762\ \mathrm{atm})\approx0{,}83\ \mathrm{atm}.
\end{aligned}
$$

Untuk bagian kedua, tekanan total yang diperlukan dalam model adalah $1{,}4\ \mathrm{atm}/0{,}2095\approx6{,}68\ \mathrm{atm}$ atau sekitar $6{,}7711\times10^5\ \mathrm{Pa}$ sebelum pembulatan akhir. Kurangi tekanan di permukaan agar hanya tekanan akibat kolom air yang tersisa.

$$
h=\frac{p-p_\text{permukaan}}{\rho g}
\approx\frac{677\,112\ \mathrm{Pa}-101\,325\ \mathrm{Pa}}
{(1\,025\ \mathrm{kg\,m^{-3}})(9{,}807\ \mathrm{m\,s^{-2}})}
\approx57\ \mathrm{m}.
$$

**Memahami hasil.** Angka 57 m hanya menjawab kapan model menghasilkan tekanan parsial yang dipilih. Risiko toksisitas oksigen, termasuk kejang, dipengaruhi juga oleh lama paparan dan kondisi penyelaman. Tidak ada batas keselamatan tunggal yang dapat dihitung dari hukum Dalton. Pada tekanan total yang sama, campuran helium dan oksigen dengan fraksi mol oksigen lebih rendah akan memberikan tekanan parsial oksigen lebih rendah. Pemilihan campuran untuk penyelaman nyata memerlukan pertimbangan lain di luar model ini.
:::

::: {.kuis}
**Kuis cepat 2.6** Wadah berisi 2,0 g H₂ dan 32 g O₂ yang dianggap tidak bereaksi. Tekanan totalnya 3,0 atm. Gunakan massa molar latihan 2,0 dan 32 g mol⁻¹. Berapa tekanan parsial masing-masing gas? Mengapa perbandingan massa dapat menyesatkan di sini?
:::

