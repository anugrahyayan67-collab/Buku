## 1.5 Tekanan absolut dan tekanan ukur

Kita sudah memakai tekanan terhadap vakum untuk membaca suhu. Kini kembali ke alat di sebelah kiri Gambar 1.1 dan bayangkan tekanan gas kita turunkan perlahan sampai sama dengan tekanan udara di ruangan. Jarum alat itu menunjuk nol. Jika kita bisa meniadakan udara di atas selaput tanpa mengubah keadaan gas di bawahnya, jarum akan bergerak lagi. Dorongan gas yang sejak tadi ada di bawah selaput kini tidak lagi diimbangi oleh dorongan udara dari atas.

Untuk menghitung pengaruh kedua dorongan itu, bayangkan kita membandingkan dua selaput datar yang satu di antaranya dua kali lebih luas. Pada tekanan yang sama, selaput yang luas menerima gaya dua kali lebih besar. Agar kita dapat membandingkan keadaan gas tanpa bergantung pada ukuran selaput, kita membagi besar gaya tegak lurus $F$ dengan luas $A$ yang menerimanya. Untuk gaya yang tersebar merata, hasil bagi ini adalah **tekanan** $p$.

$$
p=\frac{F}{A}. \qquad \text{(1.5)}
$$

Pada sisi bawah selaput pertama, gas memberikan gaya $pA$ ke atas. Pada sisi atas, udara memberikan gaya $p_\text{luar}A$ ke bawah. Kita kurangkan kedua gaya karena arahnya berlawanan. Ketika selisih itu dibagi dengan luas selaput, faktor $A$ hilang dari kedua suku. Inilah besaran yang dilaporkan alat pertama sebagai **tekanan ukur** $p_\text{ukur}$. Baik $p$ maupun $p_\text{luar}$ diukur terhadap vakum.

$$
p_\text{ukur}=p-p_\text{luar}. \qquad \text{(1.6)}
$$

Di alat kedua, tekanan di balik selaput begitu kecil sehingga dapat kita abaikan. Selisih yang dibaca alat ini praktis sama dengan **tekanan absolut** gas. Dalam buku ini lambang $p$ tanpa keterangan menyatakan tekanan absolut.

Lihat lagi kedua ruas pada Gambar 1.1. Ujung kanannya sama karena gas yang kita ukur sama. Menggeser titik awal dari vakum ke tekanan udara memendekkan ruas sebesar $p_\text{luar}$. Jika tekanan gas turun hingga lebih kecil daripada tekanan udara, arah selisih berbalik dan tekanan ukur menjadi negatif. Tanda itu memberi tahu sisi mana yang menekan lebih kuat.

::: {.contoh}
**Contoh 1.5 · Dua angka untuk satu keadaan**

Barometer, alat untuk mengukur tekanan udara, menunjukkan 1,00 bar. Apakah bacaan 2,00 bar dan 3,00 bar pada Gambar 1.1 konsisten?

**Perkiraan.** Alat pertama semestinya membaca lebih rendah sebesar tekanan udara yang ikut menekan sisi belakang selaputnya.

**Penyelesaian.** Kita kembalikan tekanan yang telah dikurangkan oleh alat pertama.

$$
p=p_\text{ukur}+p_\text{luar}
=2{,}00\ \mathrm{bar}+1{,}00\ \mathrm{bar}=3{,}00\ \mathrm{bar}.
$$

**Memahami hasil.** Barometer memberi tepat selisih yang kita perkirakan di awal bab. Kita sekarang tahu apa yang harus ditulis di kolom tekanan gas, yaitu 3,00 bar absolut. Rata-rata 2,50 bar tidak mewakili salah satu acuan yang kita gunakan. Jika kita hendak mempertahankan catatan asli alat pertama, kita dapat menulis “2,00 bar di atas tekanan udara 1,00 bar”. Keterangan sesingkat itu memungkinkan orang lain memperoleh kembali tekanan absolut tanpa harus berada di ruangan yang sama.
:::

Untuk menguji penjelasan ini, bayangkan tekanan udara turun menjadi 0,98 bar sementara tabung tetap kaku, rapat, dan bersuhu tetap. Alat pertama akan membaca $3{,}00\ \mathrm{bar}-0{,}98\ \mathrm{bar}=2{,}02\ \mathrm{bar}$. Kini kenaikan bacaan alat pertama justru memberi tahu kita bahwa dorongan udara dari atas berkurang. Alat kedua tetap membaca 3,00 bar. Di subbab 1.7 kita akan mencoba mengenali perubahan seperti ini dari data yang mengandung ketidakpastian.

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

Pada alat yang baru kita bahas, dua tekanan bekerja pada sisi-sisi selaput. Kita bisa mengganti selaput itu dengan cairan dan membaca beda tekanannya dari ketinggian permukaan. Untuk memahami caranya, pilih sepotong kolom cairan yang diam, setinggi $h$ dengan luas penampang $A$. Tekanan di dasar mendorong kolom ke atas, sedangkan tekanan di bagian atas dan berat cairan sama-sama bekerja ke bawah.

Jika massa jenis cairan seragam dan bernilai $\rho$, massa kolom sama dengan $\rho$ dikali volumenya, $Ah$. Dengan $g$ sebagai percepatan gravitasi, keseimbangan gaya pada kolom itu memberi

$$
p_\text{dasar}A=p_\text{atas}A+\rho Ahg.
$$

Kolom yang lebih lebar memang lebih berat, tetapi dorongan akibat tiap tekanan juga bekerja pada bidang yang lebih luas. Kita dapat membagi semua suku dengan $A$. Setelah mengurangkan tekanan di bagian atas, kita memperoleh selisih tekanan dalam pascal bila $\rho$, $g$, dan $h$ dinyatakan dalam kg m⁻³, m s⁻², dan m.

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

Torricelli mengarahkan perhatian pada permukaan raksa di bak. Udara menekan permukaan itu. Tekanan yang diteruskan melalui raksa dapat menahan berat kolom di dalam tabung. Kita dapat mengikuti penalaran ini pada sisi kiri Gambar 1.3 dengan membandingkan dua tempat yang sama tinggi di dalam dan di luar tabung.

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

Pada **manometer** ujung terbuka, satu kaki tabung U tersambung ke gas dan kaki lainnya terbuka ke udara. Ada cara membaca gambar ini tanpa menghafal kapan harus menambah atau mengurangi. Mulailah dari permukaan raksa yang lebih rendah, lalu tarik garis mendatar ke kaki yang lain seperti pada Gambar 1.3. Sepanjang garis itu, tekanan dalam cairan diam yang sama dan saling terhubung harus sama. Seandainya berbeda, selisih tekanan akan menggerakkan cairan.

Di sebelah kiri garis, gas langsung menekan permukaan raksa. Di sebelah kanan, agar sampai ke garis tadi dari permukaan terbuka, kita harus turun sejauh $\Delta h$. Karena tekanan bertambah saat kita turun dalam cairan, tekanan di kanan sama dengan tekanan udara ditambah $\rho g\Delta h$. Kedua sisi garis harus memberi angka yang sama. Dengan demikian kita sudah tahu sisi mana yang bertekanan lebih tinggi sebelum memasukkan angka.

![Gambar 1.3 Sketsa barometer dan manometer ujung terbuka. Pada barometer, ruang di atas raksa dianggap hampa. Pada manometer, kaki terbuka lebih tinggi karena tekanan gas lebih besar daripada tekanan udara.](fig/manometer.png){width=92%}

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

**Memahami hasil.** Balik kedudukan kedua permukaan raksa sambil mempertahankan beda tinggi 125 mm dan tekanan udara 755 mmHg. Kali ini garis mendatar berawal di permukaan sebelah udara. Di sisi labu, kita harus turun melewati kolom raksa agar sampai ke garis itu. Jadi tekanan gas bersama tambahan 125 mmHg harus menghasilkan 755 mmHg. Tekanan gasnya $755-125=630$ mmHg. Pada kedua susunan, permukaan yang lebih rendah selalu berada di sisi yang menerima tekanan lebih besar.
:::

::: {.awas}
**Luas permukaan ikut menentukan gaya.** Kita bisa memeriksa kembali Gambar 1.1 dengan menghitung gaya pada selaput datar seluas 1,00 cm². Karena 1 cm = 0,01 m, luas itu sama dengan $1{,}00\times10^{-4}\ \mathrm{m^2}$. Dengan $F=pA$, pascal dikali meter persegi menghasilkan newton. Tekanan gas 3,00 bar memberi dorongan 30,0 N ke atas, sedangkan udara 1,00 bar memberi dorongan 10,0 N ke bawah. Selisih 20,0 N itu diimbangi gaya pemulih mekanisme alat ketika selaput sudah diam.

Pada dinding yang melengkung, arah gaya berubah dari titik ke titik. Untuk menghitung resultan gaya pada seluruh dinding, kita harus ikut memperhitungkan arah itu.
:::

::: {.kuis}
**Kuis cepat 1.5** Alat pertama pada Gambar 1.1 menunjuk nol saat barometer menunjukkan 0,98 bar. Jelaskan gaya yang bekerja pada kedua sisi selaput sebelum menentukan bacaan alat kedua. Mengapa barometer biasanya menunjukkan tekanan lebih rendah di puncak gunung daripada di pantai? Pikirkan berat udara di atas setiap satuan luas.
:::

