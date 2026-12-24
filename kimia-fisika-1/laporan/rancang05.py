from pathlib import Path as P
import os,re
os.chdir(P(__file__).resolve().parents[1])
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as m
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from PIL import Image
for a,b in zip('rst',['Sans','Sans-Bold','Serif']):m.registerFont(TTFont(a,'/usr/share/fonts/truetype/dejavu/DejaVu'+b+'.ttf'))
ink='#3d1418';red='#aa4028';body='#322b2b';paper='#fbf1e7'
c=Canvas('Rancangan-Kimia-Fisika-1-Astra-05.pdf',pagesize=(595,842));c.setTitle('Kimia Fisika 1 • Rancangan Astra 05')
md=[]
def line(x,y,t,f='r',z=10,col=body):
 assert x+m.stringWidth(t,f,z)<565,(t,z)
 c.setFillColor(col);c.setFont(f,z);c.drawString(x,842-y,t)
def para(t,z=11.1,f='r',col=body,w=493):
 global y
 for a in simpleSplit(t,f,z,w):line(50,y,a,f,z,col);y+=z*1.43
 y+=9
def head(t):
 global y
 y+=5;line(50,y,t,'s',11,red);y+=21
def page(t,label):
 global y
 n=c.getPageNumber()
 c.bookmarkPage(str(n));c.addOutlineEntry(t,str(n))
 line(50,39,'KIMIA FISIKA 1     /     TERMODINAMIKA KIMIA','s',9,ink);line(436,39,'ASTRA     •     05','s',9,red)
 c.setStrokeColor('#d5b8aa');c.line(50,789,545,789)
 line(50,83,label.upper(),'s',10,red);y=118;para(t,22,'t',ink);y+=5
 line(50,814,'SEPTIAN ANUGRAH DWI PUTRA     /     RANCANGAN EDISI PERTAMA','s',8,ink);line(524,814,str(n).zfill(2),'s',9,red)
def end():
 if y>802:print('OVER',c.getPageNumber(),y)
 c.showPage()
def fig(path,h):
 global y
 a,b=Image.open(path).size;w=min(490,h*a/b);h=w*b/a;c.drawImage(path,(595-w)/2,842-y-h,w,h,mask='auto');y+=h+23
page('Termodinamika Kimia','Rancangan buku   /   Edisi pertama')
para('Bagaimana kita tahu bahwa sebuah model masih layak dipercaya?',17,'t',red)
fig('arsip/riwayat/dua-acuan-Astra-05.png',168)
para('Dua alat pada satu tabung memberi angka berbeda. Mahasiswa yang buru-buru mencari rumus akan segera menemui kesulitan. Mahasiswa yang lebih dahulu menelusuri saluran di belakang kedua selaput justru sudah memulai pekerjaan seorang kimiawan.',12)
para('Kebiasaan itu akan berulang. Ketika sampai di Bab 10, pembaca menemukan persoalan sebaliknya. Dua tabung dapat memberi angka tekanan yang sama meskipun massa isinya berbeda. Jarak antara kedua peristiwa itu menunjukkan apa yang harus berkembang selama membaca buku ini.')
head('Keputusan editorial')
para('Pertahankan 18 bab dan 156 subbab dalam paket Induk 02. Perluas jalur pembuktian di dalamnya. Setiap bab harus memberi pembaca kesempatan untuk mengambil keputusan yang sebelumnya belum dapat ia pertanggungjawabkan.')
para('Halaman 2–4 memuat dasar rancangan. Halaman 5–22 berisi peta per bab. Halaman 23–26 menunjukkan contoh halaman dan halaman 27 mencatat batas pemeriksaan.',10)
end()
page('Empat cara menyusun termodinamika','Dasar perbandingan   /   Buku internasional')
for h,t in [
('A   •   Atkins, de Paula dan Keeler, edisi 12','Atkins’ Physical Chemistry membuka dengan pengantar energi dan membahas gas sebelum hukum termodinamika. Di jilid ini, sisipkan pengantar energi singkat dalam Bab 1 lalu pertahankan percobaan gas. Ajak pembaca memprediksi perubahan grafik sebelum membuka panel kedua.'),
('E   •   Engel dan Reid, edisi 4','Dalam jilid Thermodynamics, Statistical Thermodynamics, and Kinetics, Bab 12–15 memisahkan peluang, distribusi Boltzmann, fungsi partisi dan penerapannya. Karena kita hanya mempunyai satu bab statistik penuh, persiapan dimulai di 3.4 dan 7.9. Bab 17 memiliki tiga sesi dengan titik berhenti yang jelas.'),
('L   •   Levine, Physical Chemistry, edisi 6','Bab 6 dan 11 membahas kesetimbangan reaksi ideal dan nonideal secara terpisah. Kita mempertahankan Bab 15 sebagai pembahasan lengkap, tetapi memajukan gagasan arah reaksi ke 9.9. Saat bertemu aktivitas, pembaca sudah tahu persoalan apa yang akan diselesaikan.'),
('D   •   DeVoe, Thermodynamics and Chemistry','Urutan Bab 8–14 memberi ruang bagi zat murni, campuran, elektrolit, kesetimbangan multikomponen, diagram dan sel. Kita gunakan satu besaran penghubung, potensial kimia. Maknanya harus dapat ditelusuri dari es yang melebur sampai ion yang berperan dalam sel.'),
('Cara membaca kode pembanding','A1 berarti Focus 1 Atkins. E, L dan D diikuti nomor bab. O9 merujuk ke OpenStax Chemistry 2e untuk bekal kimia dasar. Kode menandai topik yang dapat dibandingkan, bukan sumber semua contoh baru. Rujukan dan batas akses ada di halaman 27.')]:
 head(h);para(t)
end()
page('Jalur membaca yang bisa dipilih','Rancangan   /   Daftar isi beranotasi')
for h,t in [('01–04   •   Dari alat ukur ke model gas     /     hlm. 5–8','1 Sistem dan pengukuran → 2 Gas ideal → 3 Gerak molekul → 4 Gas nyata. Pembaca pemula boleh menunda persamaan teknik, tetapi perlu tahu cara membandingkan prediksi dan hasil ukur.'),('05–09   •   Energi dan arah perubahan     /     hlm. 9–13','5 Hukum pertama → 6 Termokimia → 7 Hukum kedua → 8 Entropi → 9 Energi bebas. Bawa satu diagram piston dari Bab 2. Tambahkan beban, lintasan dan reservoir secara bertahap agar pembaca tidak harus membayangkan alat baru setiap kali.'),('10–14   •   Dari zat murni ke campuran     /     hlm. 14–18','10 Fase → 11 Potensial kimia → 12 Larutan ideal → 13 Aktivitas → 14 Diagram campuran. Untuk fokus larutan, tinjau 9.4–9.5 dan 10.2, lalu mulai Bab 11. Berhenti jika makna kemiringan masih tertukar dengan nilai rata-rata.'),('15–16   •   Reaksi dan kerja listrik     /     hlm. 19–20','15 Kesetimbangan → 16 Sel. Setelah menguasai Bab 13, pembaca dapat menuju 15.1–15.5 dan Bab 16 sebelum menyelesaikan diagram tiga komponen di Bab 14.'),('17–18   •   Molekul dan permukaan     /     hlm. 21–22','17 Termodinamika statistik → 18 Antarmuka. Untuk memahami nukleasi, pembaca yang sudah menguasai 9–11 dapat langsung membaca 18.1–18.5. Untuk statistik, ulangi peluang di 3.4 dan 7.9 dahulu.')]:
 head(h);para(t)
end()
page('Uji sebuah bab sebelum dicetak','Standar mutu   /   Pembelajaran mandiri')
for h,t in [('Satu pengamatan, tiga kesempatan untuk berpikir','Tampilkan data awal. Minta prediksi setelah satu contoh terurai. Kemudian ubah satu kendala dan berikan data tambahan yang dapat menggugurkan jawaban pertama. Pada akhir bab, gunakan konteks lain agar mahasiswa tidak sekadar mengenali bentuk soal.'),('Matematika hadir ketika diperlukan','Gunakan luas pada histogram di Bab 3, luas bertanda di Bab 5 dan luas di bawah kurva kapasitas kalor dibagi suhu di Bab 8. Di Bab 9, tahan satu variabel saat membaca kemiringan. Lampiran matematika menyediakan latihan ulang dengan lambang yang sama.'),('Tiga pekerjaan integratif','Sesudah Bab 4, buat laporan kalibrasi dan batas model gas. Setelah Bab 14, tentukan apa yang dapat diketahui dari suhu, tekanan dan komposisi suatu sampel. Seusai Bab 18, susun pembelaan atas pilihan model dengan satu bukti yang dapat menyanggahnya.'),('Akhir buku yang perlu disiapkan','Sediakan matematika bertahap, notasi dan konversi, tabel data beserta kondisi acuan, kunci serta pembahasan, glosarium dan indeks persoalan. Entri seperti “mengapa tekanan tetap” harus menunjuk pada lebih dari satu konteks jika penyebabnya berbeda.'),('Kriteria keberhasilan','Uji halaman dengan mahasiswa yang belum membaca bab berikutnya. Catat kalimat pertama tempat ia kehilangan alasan, lalu minta ia mengerjakan satu variasi tanpa petunjuk. Jika ia hanya bisa meniru angka contoh, perbaiki jembatan penalaran sebelum menambah soal.')]:
 head(h);para(t)
end()
data=P('laporan/bahan-rancangan05.txt').read_text().splitlines()
for i,row in enumerate(data,1):
 k=P('kartu/bab%02d.md'%i).read_text();title=k.splitlines()[0].split(' ',3)[3];units=re.findall(r'^- (\d+\.\d+ .*)',k,re.M)
 sub,a,b,d,e,ref=row.split('|');page(title,'Bab %02d     /     '%i+ref)
 para(sub,14,'s',red);para(a)
 head('Urutan subbab')
 for u in units:line(55,y,u,'r',10.1);y+=16
 y+=9
 for h,t in [('Bagian yang perlu diperdalam',b),('Tugas yang menguji pemahaman',d),('Jalur baca dan sambungan',e)]:head(h);para(t)
 end()
 md.append('## Bab '+str(i)+' '+title+'\n\n'+sub+'\n\n'+a+'\n\n'+'\n'.join('- '+u for u in units)+'\n\n'+b+'\n\n'+d+'\n\n'+e+'\n\nPembanding '+ref)
P('RANCANGAN-ASTRA-05.md').write_text('# Termodinamika Kimia • Rancangan Astra 05\n\nGunakan bersama kartu, bahan lama dan Rev04. Nomor subbab dipertahankan. Baca juga PDF pendamping untuk alasan, contoh dan sumber.\n\n'+'\n\n'.join(md))
for i,title,path,a,b,t in [
(2,'Dua pengurangan yang berbeda','bab02/fig/gas-basah.png','Gelas ukur di tengah memperlihatkan air di bagian dalam lebih tinggi daripada air di luar. Bayangkan kita mulai tepat di bawah permukaan dalam, kemudian turun sampai sejajar dengan permukaan luar. Sepanjang jalan turun itu tekanan bertambah. Ketika tiba di ketinggian permukaan luar, tekanan kita baru menyamai tekanan udara.','Jika barometer menunjukkan 755 mmHg dan beda tinggi air setara 20 mmHg, tekanan di dalam gelas hanya 735 mmHg. Angka itu sudah berlaku untuk seluruh campuran gas. Kita belum tahu berapa bagian yang berasal dari oksigen.','Pada 25 °C, andaikan hanya ada oksigen dan uap air jenuh yang menyumbang 23,76 mmHg. Tekanan oksigen sekitar 711 mmHg. Jika permukaan air disamakan, koreksi tinggi kolom hilang, tetapi molekul air masih ada di ruang gas. Karena itulah koreksi kedua tetap diperlukan.'),
(4,'Ketika dua garis singgung bertemu','bab04/fig/isoterm.png','Ikuti kurva untuk suhu tereduksi 0,85 dari kiri ke kanan. Abaikan dahulu garis putus-putus. Pada satu tempat kurva berhenti menurun dan mulai mendaki. Di tempat lain kurva berhenti mendaki dan kembali menurun. Ada dua titik berbeda yang sama-sama mempunyai garis singgung mendatar.','Sekarang ikuti isoterm kritis. Kedua titik tadi telah berimpit. Tekanan menurun di kedua sisi titik itu, tetapi selama sesaat kemiringannya mencapai nol. Kemiringan yang tadinya negatif mendekati nol lalu menjadi negatif lagi. Jadi kemiringan itu sendiri mencapai maksimum.','Itulah alasan kita memerlukan dua syarat. Turunan pertama memberi kemiringan. Turunan kedua memberi tahu bagaimana kemiringan itu berubah. Pada titik kritis model van der Waals, kedua nilai tersebut nol pada suhu dan volume molar yang sama.'),
(10,'Satu garis memberi satu titik lebur','bab10/fig/es-air-tekanan.png','Di seluruh gambar ini, suhu tetap −1 °C. Pada tekanan rendah, potensial kimia air cair lebih tinggi daripada es. Tekanan yang bertambah menaikkan keduanya. Namun, satu mol es menempati volume lebih besar sehingga potensial kimianya naik lebih cepat.','Selisih awal sekitar 22 J per mol berkurang sekitar 0,163 J per mol untuk setiap tambahan satu bar. Jika kedua volume molar dianggap tetap, kita memerlukan kenaikan sekitar 135 bar. Karena kita mulai dari 1 bar, perpotongan berada di sekitar 136 bar.','Perpotongan itu hanya memberi satu pasangan suhu dan tekanan. Ulangi pada suhu lain, lalu letakkan setiap hasil pada diagram tekanan terhadap suhu. Barulah kemiringan rangkaian titik tersebut menyatakan perubahan tekanan lebur per kelvin.'),
(11,'Volume yang dibawa satu mol tambahan',None,'Dua bejana memuat pelarut yang sama banyak. Bejana pertama hanya berisi pelarut, sedangkan bejana kedua sudah mengandung sedikit zat terlarut. Pada suhu dan tekanan yang sama kita tambahkan 0,010 mol zat terlarut ke masing-masing bejana. Andaikan volumenya bertambah 0,52 mL di bejana pertama dan 0,47 mL di bejana kedua.','Setiap penambahan membawa jumlah molekul yang sama. Namun, kita mengukur perubahan volume seluruh campuran. Molekul yang baru masuk ikut mengubah susunan tetangganya, sehingga perubahan ruang yang terukur dapat bergantung pada komposisi awal.','Untuk penambahan kecil tadi kita memperoleh 52 dan 47 mL per mol. Angka ini masih merupakan rata-rata sepanjang dua selang penambahan. Kita ingin mengetahui perubahan tepat pada komposisi awal. Karena itu, ulangi pengukuran dari keadaan awal yang sama dengan penambahan yang makin kecil. Nilai yang didekati perbandingan perubahan volume terhadap jumlah mol tambahan itulah volume molar parsial zat tersebut.')]:
 page(title,'Contoh naskah   /   Bab '+str(i))
 if path:fig(path,235)
 else:
  para('Data ilustratif pada suhu dan tekanan tetap',12,'s',red)
  for z,v in enumerate(['Bejana pertama     0,52 mL','Bejana kedua         0,47 mL']):
   line(50,y+12,v,'s',10);c.setFillColor([red,ink][z]);c.rect(245,842-y-15,[270,244][z],14,fill=1,stroke=0);y+=34
  y+=15
 for z in [a,b,t]:para(z,11.8)
 if i==11:head('Menghubungkan kembali ke es dan air');para('Bila yang diikuti adalah perubahan energi Gibbs total pada suhu, tekanan dan jumlah komponen lain tetap, kita mendapatkan potensial kimia. Dalam zat murni, tidak ada komposisi campuran yang ikut berubah. Hasilnya kembali ke energi Gibbs molar yang dipakai pada Bab 10.')
 end()
page('Sumber dan batas penelaahan','Catatan penyunting   /   Rancangan 05')
para('Perbandingan ini memakai daftar isi, keterangan penerbit dan pratinjau yang tersedia. Tautan di bawah dapat diklik. Penilaian terutama menyangkut cakupan dan urutan, bukan peringkat mutu keseluruhan buku.')
for t,u in [
('A    Atkins’ Physical Chemistry, 12e  ·  Oxford University Press','https://www.oup.com.au/books/higher-education/chemistry/9780198847816'),
('A    Daftar fokus 1–19  ·  Oxford University Press Japan','https://www.oupjapan.co.jp/en/products/detail/62833?language=en'),
('E    Engel & Reid, 4e  ·  Pratinjau Pearson, daftar isi hlm. 4','https://api.pageplace.de/preview/DT0400.9781292347714_A41441286/preview-9781292347714_A41441286.pdf'),
('L    Levine, 6e  ·  McGraw Hill, daftar bab','https://www.mheducation.com/highered/product/Physical-Chemistry-Levine.html'),
('D    DeVoe  ·  Thermodynamics and Chemistry, LibreTexts','https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/DeVoes_Thermodynamics_and_Chemistry'),
('O    OpenStax  ·  Chemistry 2e, bagian 9.3','https://openstax.org/books/chemistry-2e/pages/9-3-stoichiometry-of-gaseous-substances-mixtures-and-reactions')]:
 line(50,y,t,'s',10,red);c.linkURL(u,(49,842-y-3,542,842-y+13));y+=27
head('Empat bab yang sudah memiliki naskah')
para('Bab 1 kuat pada dua acuan tekanan. Bab 2 menyambung percobaan itu dengan pengujian prediksi. Bab 4 sudah membandingkan model dan data, tetapi penurunan titik kritis perlu ruang lebih. Bab 10 punya contoh kuantitatif yang baik, dengan risiko tertukarnya kemiringan dua grafik. Keempat bagian tersebut disunting dalam salinan proyek.')
head('Yang masih perlu dibuktikan')
para('Keempat bab lolos pemeriksaan struktur. Delapan skrip hitungan berjalan. Hasil tersebut belum memeriksa setiap klaim, gambar dan jawaban secara independen. Bukti primer koefisien virial tertentu, data transisi dalam Bab 10 dan rujukan ke bab yang belum ditulis masih perlu ditinjau.')
head('Bahan kerja')
para('Sumber internal berupa paket Kimia-Fisika-1-Induk-02, kartu 01–18, rancangan Rev04 dan naskah aktif. Gambar berasal dari proyek dengan tambahan sketsa gas basah. Halaman 26 merupakan contoh baru menggunakan data ilustratif. Empat belas bab lain masih pada tahap rancangan dalam paket ini.')
end()
c.save()
