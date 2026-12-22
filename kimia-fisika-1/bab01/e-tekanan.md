## 1.5 Tekanan absolut dan tekanan ukur

Kembali ke Gambar 1.1. Bayangkan tekanan gas di dalam tabung tepat sama dengan tekanan udara di ruangan. Gas mendorong selaput alat pertama ke atas. Pada luas yang sama, udara ruangan mendorongnya ke bawah dengan gaya yang sama besar. Kedua gaya itu saling mengimbangi. Alat pertama menunjuk nol meskipun gas tetap menekan selaput dan dinding tabung.

Untuk permukaan datar yang ditekan merata, **tekanan** $p$ menyatakan besar gaya tegak lurus $F$ per satuan luas $A$,

$$
p=\frac{F}{A}. \qquad \text{(1.5)}
$$

Pada selaput datar seluas $A$, gaya ke atas sebesar $pA$ dan gaya ke bawah akibat udara sebesar $p_\text{luar}A$. Selisih gaya per satuan luas memberi **tekanan ukur** $p_\text{ukur}$. Alat kedua memakai vakum sebagai acuan sehingga membaca **tekanan absolut** $p$. Kita menyatakan tekanan gas dan tekanan udara luar terhadap vakum sebelum mengambil selisihnya. Hasilnya adalah

$$
p_\text{ukur}=p-p_\text{luar}. \qquad \text{(1.6)}
$$

Jika tekanan gas lebih rendah daripada tekanan udara, tekanan ukur bernilai negatif. Dalam buku ini lambang $p$ tanpa keterangan menyatakan tekanan absolut.

::: {.contoh}
**Contoh 1.5 · Dua angka untuk satu keadaan**

Barometer, alat untuk mengukur tekanan udara, menunjukkan 1,00 bar. Apakah bacaan 2,00 bar dan 3,00 bar pada Gambar 1.1 konsisten?

**Perkiraan.** Alat pertama semestinya membaca lebih rendah sebesar tekanan udara yang ikut menekan sisi belakang selaputnya.

**Penyelesaian.** Kita kembalikan tekanan yang telah dikurangkan oleh alat pertama.

$$
p=p_\text{ukur}+p_\text{luar}
=2{,}00\ \mathrm{bar}+1{,}00\ \mathrm{bar}=3{,}00\ \mathrm{bar}.
$$

**Memahami hasil.** Kedua pengukuran konsisten. Ketika kita kelak menghitung jumlah gas dari tekanan, volume, dan suhu, nilai yang kita perlukan adalah 3,00 bar. Jika kita memakai 2,00 bar, pergantian cuaca di luar tabung seolah-olah dapat mengubah jumlah gas dalam tabung kaku yang tertutup rapat dan bersuhu tetap.
:::

Jika tekanan udara turun menjadi 0,98 bar dan keadaan gas tetap, alat pertama membaca $3{,}00\ \mathrm{bar}-0{,}98\ \mathrm{bar}=2{,}02\ \mathrm{bar}$. Kenaikan 0,02 bar itu berasal dari berkurangnya tekanan di sisi luar selaput. Alat kedua tetap membaca 3,00 bar.

### Satuan tekanan

Satuan SI untuk tekanan adalah **pascal**, dengan 1 Pa = 1 N m⁻² dan 1 kPa = 1 000 Pa. Simbol N menyatakan newton, satuan gaya yang setara dengan kg m s⁻². Untuk membayangkan besar tekanan itu, gunakan percepatan gravitasi 9,81 m s⁻². Bayangkan selembar kertas yang massanya 100 g untuk setiap meter persegi. Bila kertas itu terhampar rata, tekanan tambahan akibat beratnya adalah $(0{,}100\ \mathrm{kg})(9{,}81\ \mathrm{m\,s^{-2}})/(1\ \mathrm{m^2})=0{,}981\ \mathrm{Pa}$, hampir 1 Pa. Untuk tekanan gas di laboratorium kita sering memakai satuan yang lebih besar.

| Satuan | Nilai dalam pascal | Hubungan penting |
|---|---:|---|
| bar | 100 000 tepat | Tekanan standar buku ini $p^\circ=1\ \mathrm{bar}$. |
| atmosfer standar (atm) | 101 325 tepat | 1 atm = 1,01325 bar |
| torr | $101\,325/760\approx133{,}322$ | 760 torr = 1 atm |
| milimeter raksa (mmHg) | $\approx133{,}322$ | Pada ketelitian contoh kita, 1 mmHg ≈ 1 torr. |

Sejak 1982 IUPAC menganjurkan **tekanan standar** $p^\circ=1\ \mathrm{bar}$ untuk tabel data termodinamika. Sejumlah tabel lama memakai 1 atm. Periksa judul dan catatan tabel sebelum menggabungkan data. Mengubah satuan 1 atm menjadi 1,01325 bar mempertahankan tekanan semula. Memindahkan keadaan acuan ke 1 bar mengubah kondisi yang dimaksud. Besar pengaruhnya terhadap suatu sifat bergantung pada cara sifat itu berubah terhadap tekanan.

Satu atmosfer standar sekitar 1,3% lebih besar daripada satu bar. Keduanya mempunyai nilai tetap. Tekanan udara setempat perlu diukur bila kita hendak mengubah tekanan ukur menjadi tekanan absolut.

### Membaca tinggi kolom cairan

Bayangkan sebuah kolom cairan diam setinggi $h$ dengan luas alas $A$ dan massa jenis seragam $\rho$. Volumenya $Ah$, sehingga beratnya $\rho Ahg$, dengan $g$ percepatan gravitasi. Tekanan di dasar harus mengimbangi tekanan di bagian atas serta berat cairan per satuan luas. Karena itu,

$$
p_\text{dasar}-p_\text{atas}=\frac{\rho Ahg}{A}=\rho gh. \qquad \text{(1.7)}
$$

Pada **barometer** raksa, tabung kaca berisi raksa dibalik ke dalam bak raksa. Di atas kolom hanya ada sedikit uap raksa. Jika tekanannya diabaikan, tekanan udara pada permukaan bak sama dengan $\rho gh$. Untuk tekanan yang sama, cairan yang lebih ringan memerlukan kolom lebih tinggi. Misalnya, dengan massa jenis air yang dibulatkan menjadi $1{,}00\times10^3\ \mathrm{kg\,m^{-3}}$ dan mengabaikan tekanan uap, tinggi yang setara dengan 1 atm adalah

$$
h=\frac{101\,325\ \mathrm{Pa}}{(1{,}00\times10^3\ \mathrm{kg\,m^{-3}})(9{,}81\ \mathrm{m\,s^{-2}})}
\approx10{,}3\ \mathrm{m}.
$$

Massa jenis raksa sekitar 13,6 kali massa jenis air. Pada tekanan dan percepatan gravitasi yang sama, tinggi kolom berbanding terbalik dengan massa jenisnya. Dengan mempertahankan angka tambahan dalam hitungan air tadi, kita peroleh

$$
h_\text{raksa}=\frac{10{,}3287\ \mathrm{m}}{13{,}6}\approx0{,}759\ \mathrm{m}.
$$

Jadi kolom setinggi sekitar 760 mm sudah cukup. Jika kita mengalikan kembali $13\,600\ \mathrm{kg\,m^{-3}}$, $9{,}81\ \mathrm{m\,s^{-2}}$, dan $0{,}760\ \mathrm{m}$, kita memperoleh 101 396,16 Pa. Selisih relatif dari 101 325 Pa hanya sekitar 0,070%. Uji ini menunjukkan pengaruh gabungan pembulatan besaran yang dipakai.

::: {.ilmuwan}
**Jejak ilmuwan · Evangelista Torricelli, 1644**

Dalam surat kepada Michelangelo Ricci bertanggal 11 Juni 1644, Torricelli menceritakan apa yang terjadi ketika ia membalik tabung berisi raksa dengan ujung terbukanya terendam di dalam bak raksa. Sebagian raksa turun, lalu berhenti. Mengapa sisa raksa tidak ikut turun padahal bagian atas tabung tampak kosong?

Torricelli mengarahkan perhatian pada permukaan raksa di bak. Udara menekan permukaan itu. Tekanan yang diteruskan melalui raksa dapat menahan berat kolom di dalam tabung. Kita dapat mengikuti penalaran ini pada sisi kiri Gambar 1.2 dengan membandingkan dua tempat yang sama tinggi di dalam dan di luar tabung.

*Pelajaran untuk kita:* Ketika sebuah kolom cairan berhenti bergerak, telusuri kedua permukaan yang terhubung. Tekanan yang mengimbangi berat kolom dapat bekerja jauh dari bagian yang menarik perhatian kita.
:::

::: {.dalam}
**Lebih dalam · Apa akibatnya bila ruang atas masih berisi uap?**

Pada ketinggian permukaan bak, tekanan di luar tabung adalah $p_\text{luar}$. Di dalam tabung, tekanan pada ketinggian yang sama adalah tekanan uap di bagian atas, $p_\text{uap}$, ditambah $\rho gh$. Maka

$$
h=\frac{p_\text{luar}-p_\text{uap}}{\rho g}.
$$

Jika kita mengabaikan uap dan hanya melaporkan $\rho gh$, tekanan yang dilaporkan terlalu rendah sebesar $p_\text{uap}$. Misalkan dalam suatu barometer cairan, tekanan luar 100,0 kPa dan tekanan uap 2,0 kPa. Kolom hanya menyumbang $100{,}0\ \mathrm{kPa}-2{,}0\ \mathrm{kPa}=98{,}0\ \mathrm{kPa}$. Galatnya sebesar $(2{,}0\ \mathrm{kPa}/100{,}0\ \mathrm{kPa})\times100\%=2{,}0\%$. Ketika tekanan uap mendekati nol, kita memperoleh kembali rumus barometer sederhana. Angka ini ilustrasi untuk cairan hipotetis.
:::

Pada **manometer** ujung terbuka, satu kaki tabung U tersambung ke gas dan kaki lainnya terbuka ke udara. Selisih tinggi kedua permukaan kita tulis $\Delta h$, dengan nilai positif untuk besar beda tinggi. Perhatikan garis mendatar bertitik pada bagian kanan Gambar 1.2. Pada ketinggian itu tekanan dalam cairan yang sama dan saling terhubung harus sama selama cairan diam. Di kiri, gas langsung menekan permukaan raksa. Di kanan, udara dan kolom raksa tambahan bersama-sama mengimbanginya.

![Gambar 1.2 Sketsa barometer dan manometer ujung terbuka. Pada barometer, ruang di atas raksa dianggap hampa. Pada manometer, kaki terbuka lebih tinggi karena tekanan gas lebih besar daripada tekanan udara.](fig/manometer.png){width=92%}

::: {.contoh}
**Contoh 1.6 · Manometer ujung terbuka**

Sebuah labu gas disambungkan ke manometer raksa yang ujung lainnya terbuka ke udara. Raksa di kaki yang terbuka berdiri 125 mm lebih tinggi daripada di kaki yang tersambung ke labu. Barometer di laboratorium menunjukkan 755 mmHg. Berapa tekanan gas dalam mmHg dan kPa? Gunakan pendekatan bahwa tiap milimeter beda tinggi raksa setara dengan 1 mmHg.

**Perkiraan.** Gas menekan raksa lebih kuat daripada udara luar sehingga tekanan gas harus melebihi 755 mmHg.

**Rencana.** Tentukan tanda selisih dari letak kedua permukaan, lalu jumlahkan tekanan dalam mmHg. Dengan cara ini kita cukup mengubah satuan sekali.

**Penyelesaian.** Selisih tekanan 125 mmHg menambah tekanan udara pada sisi terbuka di ketinggian yang kita bandingkan.

$$
\begin{aligned}
p&=755\ \mathrm{mmHg}+125\ \mathrm{mmHg}=880\ \mathrm{mmHg},\\
p&\approx880\ \mathrm{mmHg}\times\frac{0{,}1333224\ \mathrm{kPa}}{1\ \mathrm{mmHg}}
\approx117{,}3\ \mathrm{kPa}.
\end{aligned}
$$

**Memahami hasil.** Bila kaki yang tersambung ke labu justru lebih tinggi, tekanan gas lebih rendah daripada tekanan atmosfer dan selisih itu dikurangkan. Untuk menentukan tanda, lihat sisi mana yang permukaan raksanya lebih rendah. Sisi itulah yang menerima tekanan lebih besar.
:::

::: {.awas}
**Luas permukaan ikut menentukan gaya.** Pada tekanan yang sama, gas memberikan gaya dua kali lebih besar pada bidang datar yang luasnya dua kali lipat. Pada dinding melengkung, arah gaya berubah dari titik ke titik. Untuk mencari resultan gaya, kita perlu memperhitungkan arah itu.
:::

::: {.kuis}
**Kuis cepat 1.5** Alat pertama pada Gambar 1.1 menunjuk nol saat barometer menunjukkan 0,98 bar. Jelaskan gaya yang bekerja pada kedua sisi selaput sebelum menentukan bacaan alat kedua. Mengapa barometer biasanya menunjukkan tekanan lebih rendah di puncak gunung daripada di pantai? Pikirkan berat udara di atas setiap satuan luas.
:::

