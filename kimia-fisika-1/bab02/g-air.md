## 2.7 Gas yang dikumpulkan di atas air

Bayangkan sebuah gelas ukur yang mula-mula penuh air dibalik dengan mulutnya tetap terendam. Ketika gelembung oksigen masuk, permukaan air di dalam gelas turun. Kita dapat membaca volume ruang gas dari skala gelas. Ada dua hal yang belum kita ketahui dari volume itu. Berapa tekanan di dalam gelas, dan berapa bagiannya yang berasal dari oksigen?

Perhatikan dahulu permukaan air di dalam dan di luar gelas. Jika keduanya sama tinggi dan air diam, tekanan total gas di dalam sama dengan tekanan udara luar. Bila permukaan di dalam lebih tinggi, udara luar menahan kolom air tambahan. Seperti pada manometer, tekanan gas di dalam lebih rendah daripada tekanan udara luar. Jika permukaan di dalam lebih rendah, tanda koreksinya berbalik.

![Gambar 2.4 Tiga posisi air dalam gelas terbalik. Bandingkan tinggi permukaan di dalam dengan permukaan luar. Garis putus-putus memindahkan tinggi permukaan dalam ke sebelah kanan agar selisihnya terlihat. Sketsa untuk air diam dengan pengaruh kapiler diabaikan.](fig/gas-basah.png){width=100%}

Pada panel tengah, bayangkan bergerak dari permukaan dalam ke bawah sejauh $h$. Tekanan air bertambah sebesar $ρgh$. Sesampainya di ketinggian permukaan luar, tekanannya harus sama dengan tekanan udara karena air di kedua sisi terhubung dan diam. Jadi tekanan gas di bagian atas kolom tadi lebih kecil daripada tekanan udara. Pada panel kanan, kita justru turun dari permukaan luar untuk mencapai tinggi permukaan dalam. Itulah asal tanda tambah pada panel tersebut.

Setelah mengetahui tekanan total, kita masih perlu memperhatikan apa yang mengisi ruang di atas permukaan air. Sebagian molekul air meninggalkan cairan dan sebagian kembali. Jika masih ada air cair murni dan tercapai kesetimbangan pada suhu tetap, tekanan parsial uap air mencapai **tekanan uap jenuh** pada suhu itu. Kita gunakan lambang $p_\text{uap}$ untuk nilai tersebut.

Jika semula tidak ada udara yang terperangkap, ruang gas hanya berisi oksigen dan uap air. Dalam pendekatan campuran ideal, tekanan keduanya menjumlah menjadi tekanan total. Dengan menuliskan tekanan parsial gas yang ingin ditentukan sebagai $p_\text{kering}$, kita peroleh

$$
p_\text{kering}=p_\text{total}-p_\text{uap},\qquad
n_\text{gas}=\frac{p_\text{kering}V}{RT}. \qquad \text{(2.10)}
$$

Istilah “kering” di sini menunjuk bagian tekanan setelah kontribusi uap air dikeluarkan dari hitungan. Volume $V$ tetap seluruh ruang gas karena kedua jenis molekul menempati ruang yang sama.

::: {.contoh}
**Contoh 2.10 · Massa oksigen di dalam gelas ukur**

Oksigen hasil penguraian kalium klorat, KClO₃, ditampung di atas air pada 25 °C. Permukaan air di dalam dan di luar sama tinggi. Volume ruang gas 250 mL dan barometer menunjukkan 755 mmHg. Gas jenuh dengan uap air yang tekanan jenuhnya 23,76 mmHg pada suhu ini. Berapa massa oksigen di ruang gas? Gunakan massa molar O₂ sebesar 32,00 g mol⁻¹ dan baca volume sampai 1 mL.

**Perkiraan.** Pada suhu kamar dan tekanan hampir satu atmosfer, 250 mL adalah sekitar seperseratus volume satu mol. Massanya seharusnya dekat dengan 0,32 g. Karena sebagian tekanan berasal dari uap air, hasilnya akan sedikit lebih kecil.

**Rencana.** Gunakan kesamaan tinggi permukaan untuk menentukan tekanan total. Kurangi tekanan uap sebelum mengubah mmHg ke pascal. Gunakan volume dalam meter kubik agar $pV$ bersatuan joule.

**Penyelesaian.** Dengan angka tambahan untuk langkah berikutnya,

$$
\begin{aligned}
p_{\mathrm{O_2}}&=755\ \mathrm{mmHg}-23{,}76\ \mathrm{mmHg}=731{,}24\ \mathrm{mmHg},\\
p_{\mathrm{O_2}}&\approx731{,}24\ \mathrm{mmHg}\times\frac{133{,}3224\ \mathrm{Pa}}{1\ \mathrm{mmHg}}
\approx97\,491\ \mathrm{Pa}.
\end{aligned}
$$

Volume 250 mL sama dengan $2{,}50\times10^{-4}\ \mathrm{m^3}$. Dengan suhu 298,15 K, kita peroleh

$$
\begin{aligned}
n_{\mathrm{O_2}}&\approx
\frac{(97\,491\ \mathrm{Pa})(2{,}50\times10^{-4}\ \mathrm{m^3})}
{(8{,}314\ \mathrm{J\,K^{-1}\,mol^{-1}})(298{,}15\ \mathrm{K})}
\approx9{,}83\times10^{-3}\ \mathrm{mol},\\
m_{\mathrm{O_2}}&\approx(9{,}8324\times10^{-3}\ \mathrm{mol})(32{,}00\ \mathrm{g\,mol^{-1}})
\approx0{,}315\ \mathrm{g}.
\end{aligned}
$$

**Memahami hasil.** Jika seluruh tekanan diberikan kepada oksigen, massa hitungan menjadi sekitar 0,325 g. Pada volume dan suhu tetap, massa gas tertentu sebanding dengan tekanannya. Jadi kita dapat menghitung besar galat tanpa mengulangi seluruh penyelesaian. Kita bandingkan kelebihan tekanan dengan tekanan oksigen yang benar dalam model,

$$
\frac{p_\text{total}-p_{\mathrm{O_2}}}{p_{\mathrm{O_2}}}\times100\%
=\frac{23{,}76\ \mathrm{mmHg}}{731{,}24\ \mathrm{mmHg}}\times100\%
\approx3{,}25\%.
$$

Membagi dengan tekanan total akan memberi persentase tekanan yang disumbangkan uap air, yang menjawab pertanyaan berbeda.
:::

::: {.dalam}
**Lebih dalam · Apa yang sebenarnya diperoleh dari penampungan gas?**

Andaikan ada gelembung udara tertinggal di dalam gelas sebelum oksigen masuk. Sesudah koreksi uap air, kita memperoleh jumlah semua gas kering, termasuk udara awal. Jika ingin menentukan oksigen yang baru masuk, kita perlu mengurangi jumlah mol gas kering awal. Mengurangi dua volume secara langsung hanya sah bila keduanya dibandingkan pada suhu dan tekanan gas kering yang sama.

Sebaliknya, sebagian oksigen hasil reaksi mungkin larut dalam air. Massa di ruang gas kemudian lebih kecil daripada seluruh massa oksigen yang dihasilkan. Untuk mengetahui selisihnya kita memerlukan data tambahan tentang gas terlarut. Jika campuran belum jenuh dengan uap air, mengurangkan tekanan jenuh penuh juga membuat hasil terlalu rendah. Ketiga persoalan ini tidak dapat diselesaikan hanya dengan membaca skala volume lebih teliti.
:::

::: {.otak}
**Otak-atik · Lebih berat mana, udara kering atau udara lembap?**

Kita baru saja mengurangkan sumbangan uap air dari tekanan total. Sekarang gunakan pembagian tekanan yang sama untuk satu liter udara pada 25 °C dan 1,00 atm. Udara lembap berisi air, jadi mudah untuk menduga bahwa satu liternya lebih berat. Tentukan dugaanmu sebelum melanjutkan.

Pada suhu dan tekanan total yang sama, satu liter gas ideal berisi jumlah mol yang sama, apa pun campurannya. Uap air yang masuk karena itu menggantikan sebagian molekul udara. Massa molar air 18,02 g mol⁻¹, sedangkan rata-rata udara kering 28,97 g mol⁻¹. Bila udara jenuh dengan uap air bertekanan 3,17 kPa, fraksi mol airnya $3{,}17/101{,}325=0{,}0313$ dan massa molar rata-ratanya

$$
M=(0{,}9687)(28{,}97\ \mathrm{g\,mol^{-1}})+(0{,}0313)(18{,}02\ \mathrm{g\,mol^{-1}})\approx28{,}63\ \mathrm{g\,mol^{-1}}.
$$

Menurut persamaan (2.6), massa jenisnya sekitar 1,170 g L⁻¹, sedangkan udara kering 1,184 g L⁻¹. Udara lembap lebih ringan sekitar 1,2%.

Dugaan awal akan benar untuk keadaan lain. Bila uap yang sama dimasukkan ke dalam botol tertutup yang sudah berisi udara, tidak ada udara yang keluar. Massa isinya bertambah dan tekanan totalnya ikut naik. Sebelum menjawab, periksa dahulu apakah yang dijaga tetap adalah tekanan total atau jumlah udara di dalam ruang.
:::

::: {.kuis}
**Kuis cepat 2.7** Pada Contoh 2.10, misalkan permukaan air di dalam gelas lebih tinggi dan beda tinggi air itu setara dengan tekanan 20 mmHg. Barometer dan suhu tetap. Berapa tekanan total dan tekanan parsial oksigen sekarang? Jelaskan mengapa kedua pengurangan dalam hitunganmu mempunyai alasan yang berbeda.
:::

## Menuju bab berikutnya

Pada silinder pembuka, kita membiarkan suhu pulih agar perubahan tekanan dapat dikaitkan dengan perubahan volume pada jumlah gas tetap. Ketika volume tinggal separuh, tekanan absolut naik dari 3,00 menjadi 6,00 bar. Setelah tekanan udara 1,00 bar dikurangkan dari keduanya, bacaan alat pertama menjadi 2,00 dan 5,00 bar. Kedua alat merekam perubahan yang sama.

Pada 1,20 L kedua alat diperkirakan menunjukkan 4,00 bar dan 5,00 bar. Pada 1,50 L, prediksi 4,00 bar masih terpisah dari bacaan 4,20 bar bahkan setelah ketidakpastian diperhitungkan. Untuk menilai penyebabnya kita perlu mengulangi pengukuran. Ketika pengaruh suhu ingin dipelajari tersendiri, piston berbeban memungkinkan volume berubah pada tekanan tetap. Ketika kita ingin menghitung massa, kita juga memerlukan identitas gas atau massa molarnya. Pada gas basah, kita harus memisahkan dahulu tekanan yang disumbangkan uap air.

Persamaan gas memberi kita angka tekanan tanpa mengharuskan kita mengikuti setiap molekul. Namun, dinding menerima dorongan melalui tumbukan yang berlangsung singkat. Bagaimana tumbukan sesaat dapat menghasilkan bacaan yang tampak tetap? Di subbab 3.1 kita akan mengikuti satu molekul saat menumbuk dinding. Gagasan yang sama kelak membantu menjelaskan mengapa molekul pewangi yang bergerak cepat masih memerlukan waktu untuk mencapai seberang ruangan.
