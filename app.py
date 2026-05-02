import streamlit as st

# Konfigurasi Halaman
st.set_page_config(page_title="Tes Verbal Sulit (HOTS)", page_icon="🧠", layout="centered")

st.title("🧠 Simulasi Tes Verbal Tingkat Sulit (HOTS)")
st.write("Uji perbendaharaan kata tingkat lanjut (akademis/KBBI), analogi kompleks, silogisme multi-premis, dan pemahaman bacaan tingkat analitis. Tekan **Kumpulkan Jawaban** di akhir untuk melihat skor.")

# Data 100 Soal Verbal Sulit (Format: Pertanyaan|OpsiA|OpsiB|OpsiC|OpsiD|OpsiE|IndexJawabanBenar)
raw_data = """1. Ontologi : Hakikat = Aksiologi : ...|Wujud|Nilai/Manfaat|Pengetahuan|Keindahan|Moral|1
2. Lebah : Apikultur = Burung : ...|Akuakultur|Serikultur|Avikultur|Hortikultur|Silvikultur|2
3. Pedagogi : Anak = Andragogi : ...|Hewan|Tanaman|Orang Dewasa|Masyarakat|Lansia|2
4. Fobia : Ketakutan = Kleptomania : ...|Pencurian|Kebohongan|Kebakaran|Makan|Tidur|0
5. Ceteris Paribus : Konstan = Mutatis Mutandis : ...|Hukum Alam|Dengan Perubahan Seperlunya|Fakta Lapangan|Tanpa Syarat|Batal Demi Hukum|1
6. Epistemologi : Pengetahuan = Estetika : ...|Logika|Seni/Keindahan|Etika|Kebaikan|Kebenaran|1
7. Geologi : Batuan = Patologi : ...|Penyakit|Cuaca|Bintang|Bakteri|Fosil|0
8. Hermeneutika : Tafsir = Heuristik : ...|Penulisan|Penemuan/Pencarian|Penyimpanan|Pembacaan|Penguraian|1
9. Eksekusi : Terpidana = Kurasi : ...|Pasien|Seniman|Karya Seni|Hakim|Kurator|2
10. Aporia : Keraguan = Eufemisme : ...|Kekasaran|Penghalusan Kata|Kebohongan|Pertanyaan|Pernyataan|1
11. Padi : Lumbung = Dokumen : ...|Kertas|Arsip|Lemari|Buku|Perpustakaan|1
12. Aksioma : Terbukti = Hipotesis : ...|Teori|Hukum|Dugaan|Fakta|Data|2
13. Filantropi : Dermawan = Misanotropi : ...|Kikir|Pembenci Manusia|Cinta Damai|Koruptor|Penyendiri|1
14. Otodidak : Guru = Swadaya : ...|Uang|Bantuan|Tenaga|Modal|Koperasi|1
15. Deforestasi : Pohon = Dekadensi : ...|Hutan|Moral|Pajak|Hukum|Uang|1
16. Hidung : Anosmia = Mata : ...|Miopi|Katarak|Buta|Silinder|Glaukoma|2
17. Otokrasi : Satu Orang = Oligarki : ...|Banyak Orang|Rakyat|Agamawan|Sekelompok Kecil|Militer|3
18. Empiris : Pengalaman = Rasional : ...|Pikiran/Akal|Perasaan|Tindakan|Dugaan|Keyakinan|0
19. Kartografi : Peta = Leksikografi : ...|Buku|Kamus|Huruf|Tulisan|Sejarah|1
20. Air : Menetes = Gunung : ...|Meletus|Batu|Tinggi|Erupsi|Lava|0
21. Sinonim dari kata **Esoteris** adalah...|Terbuka|Umum|Bersifat Khusus/Rahasia|Berharga|Luar biasa|2
22. Sinonim dari kata **Demagogi** adalah...|Demokrasi|Penghasutan|Keadilan|Pemerintahan|Perwakilan|1
23. Sinonim dari kata **Paripurna** adalah...|Sebagian|Sempurna/Lengkap|Akhir|Permulaan|Tertinggi|1
24. Sinonim dari kata **Konundrum** adalah...|Teka-teki|Kepastian|Kebenaran|Masalah|Solusi|0
25. Sinonim dari kata **Prolog** adalah...|Akhir|Kesimpulan|Pendahuluan|Isi|Dialog|2
26. Sinonim dari kata **Ekletik** adalah...|Menyebar|Memilih yang Terbaik|Menyatukan|Membagi|Menolak|1
27. Sinonim dari kata **Evokasi** adalah...|Penggugah rasa/Daya Gugah|Penghapusan|Pembatalan|Penolakan|Pengampunan|0
28. Sinonim dari kata **Tansenden** adalah...|Masuk Akal|Nyata|Melampaui Batas Pengalaman|Terbatas|Biasa|2
29. Sinonim dari kata **Anekdot** adalah...|Cerita Lucu/Singkat|Sejarah|Fakta|Laporan|Berita|0
30. Sinonim dari kata **Manifestasi** adalah...|Persembunyian|Perwujudan/Pernyataan|Penghancuran|Rahasia|Pembatalan|1
31. Sinonim dari kata **Eskalasi** adalah...|Penurunan|Peningkatan/Pertambahan|Pemerataan|Pengurangan|Penundaan|1
32. Sinonim dari kata **Klandestin** adalah...|Terang-terangan|Rahasia/Gelap|Sah|Bebas|Berbahaya|1
33. Sinonim dari kata **Tendon** adalah...|Tulang|Otot|Urat Daging|Darah|Sendi|2
34. Sinonim dari kata **Hibrida** adalah...|Murni|Asli|Bastar/Campuran|Buatan|Palsu|2
35. Sinonim dari kata **Insinuasi** adalah...|Tuduhan|Pujian|Sindiran Terselubung|Kritik Terbuka|Sanjungan|2
36. Antonim dari kata **Pejal** adalah...|Padat|Keras|Rongga/Berongga|Berat|Kuat|2
37. Antonim dari kata **Skeptis** adalah...|Ragu|Curiga|Gampang Percaya/Yakin|Pesimis|Sinik|2
38. Antonim dari kata **Sporadis** adalah...|Jarang|Tersebar|Kerap/Teratur|Kadang-kadang|Acak|2
39. Antonim dari kata **Nadir** adalah...|Puncak/Zenit|Bawah|Dasar|Samping|Tengah|0
40. Antonim dari kata **Makar** adalah...|Khianat|Tipu|Setia/Jujur|Bohong|Pemberontak|2
41. Antonim dari kata **Cendekia** adalah...|Pintar|Jenius|Bebal/Bodoh|Kritis|Tajam|2
42. Antonim dari kata **Sumbang** adalah...|Palsu|Miring|Tepat/Selaras|Cacat|Salah|2
43. Antonim dari kata **Ennui** (Kebosanan) adalah...|Kelesuan|Kejemuan|Antusiasme/Gairah|Kesedihan|Kehampaan|2
44. Antonim dari kata **Kolektif** adalah...|Bersama|Gabungan|Individual|Massal|Kelompok|2
45. Antonim dari kata **Nomadik** adalah...|Berpindah|Berkelana|Menetap|Teratur|Liar|2
46. Antonim dari kata **Anomali** adalah...|Penyimpangan|Aneh|Normalitas|Ganjil|Beda|2
47. Antonim dari kata **Absolut** adalah...|Mutlak|Pasti|Relatif|Tetap|Teguh|2
48. Antonim dari kata **Deduksi** adalah...|Reduksi|Induksi|Konklusi|Silogisme|Asumsi|1
49. Antonim dari kata **Konservatif** adalah...|Kuno|Tradisional|Progresif|Lama|Kolot|2
50. Antonim dari kata **Antagonis** adalah...|Lawan|Musuh|Protagonis/Kawan|Penjahat|Pemeran|2
51. (Logika) Semua A adalah B. Tidak ada B yang C. Kesimpulan...|Semua A adalah C.|Sebagian A adalah C.|Tidak ada A yang C.|Sebagian C adalah A.|Tidak dapat disimpulkan.|2
52. (Logika) Jika suku bunga naik (P), maka investasi turun (Q). Investasi tidak turun (~Q). Kesimpulan...|Suku bunga naik.|Suku bunga tidak naik (~P).|Suku bunga mungkin turun.|Investasi stabil.|Tidak ada hubungan.|1
53. (Logika) Tidak ada pahlawan yang korupsi. Sebagian pejabat adalah koruptor. Kesimpulan...|Sebagian pejabat bukan pahlawan.|Semua pejabat bukan pahlawan.|Sebagian pahlawan adalah pejabat.|Semua koruptor adalah pejabat.|Semua pejabat adalah pahlawan.|0
54. (Logika) Jika cuaca buruk, penerbangan ditunda. Jika penerbangan ditunda, turis kecewa. Cuaca buruk. Kesimpulan...|Turis marah.|Turis kecewa.|Penerbangan dibatalkan.|Cuaca membaik.|Turis tidak kecewa.|1
55. (Logika) Semua filsuf pemikir. Hanya sebagian filsuf yang kaya. Kesimpulan...|Semua pemikir itu kaya.|Sebagian pemikir adalah filsuf yang tidak kaya.|Semua yang kaya adalah filsuf.|Hanya pemikir yang kaya.|Tidak ada filsuf yang miskin.|1
56. (Logika) Tidak ada ikan yang bernapas dengan paru-paru. Paus bernapas dengan paru-paru. Kesimpulan...|Paus adalah ikan.|Sebagian ikan bernapas dengan paru-paru.|Paus bukan ikan.|Paus adalah mamalia.|Semua ikan adalah paus.|2
57. (Logika) Jika deflasi terjadi, harga barang turun. Jika harga barang turun, daya beli masyarakat seolah naik. Ternyata daya beli masyarakat tidak seolah naik. Kesimpulan...|Deflasi terjadi.|Harga barang turun.|Deflasi tidak terjadi.|Inflasi terjadi.|Harga barang naik.|2
58. (Logika) Semua perawat ramah. Beberapa wanita adalah perawat. Kesimpulan...|Semua wanita ramah.|Semua wanita adalah perawat.|Beberapa wanita ramah.|Semua perawat wanita.|Tidak ada wanita yang ramah.|2
59. (Logika) Setiap hari hujan, jalanan macet. Hari ini jalanan tidak macet. Kesimpulan...|Hari ini tidak hujan.|Hari ini hujan.|Jalanan sedang sepi.|Hujan baru saja reda.|Besok akan hujan.|0
60. (Logika) Semua mahasiswa lulus ujian. Budi tidak lulus ujian. Kesimpulan...|Budi mahasiswa yang malas.|Budi bukan mahasiswa.|Budi mungkin mahasiswa.|Sebagian mahasiswa tidak lulus.|Budi akan mengulang.|1
61. (Logika) Jika permintaan naik dan penawaran tetap, maka harga naik. Harga tidak naik. Penawaran tetap. Kesimpulan...|Permintaan naik.|Permintaan tidak naik.|Penawaran naik.|Permintaan dan penawaran turun.|Harga turun.|1
62. (Logika) Ada cendekiawan yang sombong. Tidak ada orang sombong yang disenangi. Kesimpulan...|Semua cendekiawan disenangi.|Semua orang yang disenangi bukan cendekiawan.|Ada cendekiawan yang tidak disenangi.|Semua cendekiawan tidak disenangi.|Tidak ada cendekiawan yang sombong.|2
63. (Logika) Semua zat padat memuai jika dipanaskan. Kayu adalah zat padat. Kesimpulan...|Kayu menyusut jika dipanaskan.|Kayu memuai jika didinginkan.|Kayu memuai jika dipanaskan.|Kayu tidak memuai.|Kayu akan terbakar jika dipanaskan.|2
64. (Logika) Hanya jika lulus sertifikasi, karyawan bisa naik jabatan. Andi tidak lulus sertifikasi. Kesimpulan...|Andi tetap naik jabatan.|Andi tidak bisa naik jabatan.|Andi mungkin naik jabatan.|Andi harus ujian lagi.|Andi dipecat.|1
65. (Logika) Sebagian A adalah B. Semua B adalah C. Kesimpulan...|Semua A adalah C.|Semua C adalah A.|Sebagian A adalah C.|Tidak ada A yang C.|Sebagian B bukan C.|2
66. (Logika) Jika hari libur, bank tutup. Hari ini bank tutup. Kesimpulan...|Hari ini pasti hari libur.|Hari ini belum tentu hari libur (bisa jadi tutup karena alasan lain).|Hari ini bukan hari libur.|Besok bank buka.|Bank bangkrut.|1
67. (Logika) Tidak ada mamalia yang bertelur, KECUALI Platipus dan Echidna. X adalah mamalia yang bertelur. Kesimpulan...|X pasti Platipus.|X pasti Echidna.|X adalah Platipus atau Echidna.|X bukan mamalia.|Semua mamalia bertelur.|2
68. (Logika) P atau Q. Tidak P. Kesimpulan...|P.|Q.|Tidak Q.|P dan Q.|Tidak dapat disimpulkan.|1
69. (Logika) Jika X > Y dan Y > Z, maka...|X < Z|X = Z|X > Z|Y < Z|X = Y|2
70. (Logika) Semua dokter memakai jas putih. Anto memakai jas putih. Kesimpulan...|Anto adalah dokter.|Anto mungkin dokter, mungkin juga bukan.|Anto perawat.|Anto bukan dokter.|Jas putih milik Anto.|1
71. (Logika) Barang siapa melanggar hukum, akan dihukum. Tito tidak melanggar hukum. Kesimpulan...|Tito pasti dihukum.|Tito belum tentu tidak dihukum (bisa dihukum karena hal lain/salah tangkap dalam logika formal).|Tito pasti tidak dihukum.|Hukum tidak adil.|Tito melarikan diri.|1
72. (Logika) Semua X adalah Y. Semua Y adalah Z. Kesimpulan...|Semua X adalah Z.|Sebagian Z adalah X.|Semua Z adalah X.|Tidak ada X yang Z.|Jawaban A dan B benar.|4
73. (Logika) Jika tanaman disiram, ia tumbuh. Tanaman tidak tumbuh. Kesimpulan...|Tanaman disiram.|Tanaman tidak disiram.|Tanaman mati.|Pupuk kurang.|Sinar matahari kurang.|1
74. (Logika) Ada siswa yang mendapat nilai 100. Semua siswa yang mendapat nilai 100 diberi beasiswa. Kesimpulan...|Semua siswa diberi beasiswa.|Ada siswa yang diberi beasiswa.|Tidak ada siswa yang diberi beasiswa.|Hanya satu siswa yang diberi beasiswa.|Beasiswa dihapuskan.|1
75. (Logika) Tidak satu pun kucing suka berenang. Garfield suka berenang. Kesimpulan...|Garfield adalah kucing yang aneh.|Garfield bukan kucing.|Sebagian kucing suka berenang.|Kucing bisa diajari berenang.|Garfield adalah anjing.|1
76. (Logika) Jika mesin rusak, produksi berhenti. Jika produksi berhenti, buruh dipulangkan. Buruh tidak dipulangkan. Kesimpulan...|Mesin rusak.|Produksi berhenti.|Mesin tidak rusak.|Buruh mogok.|Pabrik tutup.|2
77. (Logika) Sebagian mobil berwarna merah. Semua yang merah itu mencolok. Kesimpulan...|Semua mobil mencolok.|Sebagian mobil mencolok.|Tidak ada mobil yang mencolok.|Semua yang mencolok adalah mobil.|Mobil merah tidak mencolok.|1
78. (Logika) Semua pejabat negara harus lapor LHKPN. Tuan A tidak lapor LHKPN. Kesimpulan...|Tuan A adalah pejabat yang korup.|Tuan A bukan pejabat negara.|Tuan A lupa lapor.|LHKPN tidak wajib.|Tuan A akan ditangkap.|1
79. (Logika) Jika korupsi merajalela, negara hancur. Negara tidak hancur. Kesimpulan...|Korupsi merajalela.|Korupsi tidak merajalela.|Korupsi dihapuskan.|Negara aman.|Koruptor ditangkap.|1
80. (Logika) Sebagian besi berkarat. Semua yang berkarat rapuh. Kesimpulan...|Semua besi rapuh.|Sebagian besi rapuh.|Tidak ada besi yang rapuh.|Semua yang rapuh adalah besi.|Besi tidak bisa rapuh.|1
81. Ide sentral dari Teks 1 adalah...|A. Definisi hiperrealitas dalam budaya modern|B. Dampak positif media massa|C. Perbedaan antara TV dan Radio|D. Cara memanipulasi masyarakat|E. Sejarah penemuan televisi|0
82. Makna "Simulacrum" menurut Teks 1 adalah...|A. Salinan dari objek yang asli|B. Ilusi dari sesuatu yang aslinya tidak ada|C. Kenyataan yang pahit|D. Alat simulasi digital|E. Kebenaran yang tertutupi|1
83. Antonim dari kata "Eksistensi" pada teks tersebut adalah...|A. Keberadaan|B. Ketiadaan|C. Kenyataan|D. Kehidupan|E. Kemajuan|1
84. Berdasarkan Teks 1, hubungan antara tanda dan realitas di era postmodern adalah...|A. Tanda mewakili realitas 100%|B. Realitas mengalahkan tanda|C. Tanda terlepas dari referensi aslinya dan menjadi realitas itu sendiri|D. Tidak ada tanda di era postmodern|E. Realitas hanya ada di pedesaan|2
85. Kesimpulan yang sejalan dengan paradigma Baudrillard di Teks 1 adalah...|A. Masyarakat lebih peduli pada substansi daripada citra|B. Citra (image) di media dianggap lebih nyata daripada kenyataan faktual (Hiperrealitas)|C. Media sosial mengurangi kepalsuan|D. Berita di TV selalu benar|E. Manusia modern sangat rasional|1
86. Fokus utama kajian pada Teks 2 adalah...|A. Kenaikan harga sembako|B. Peran bank sentral dalam menjaga stabilitas makroekonomi melalui kebijakan makroprudensial|C. Cara menabung di bank|D. Sejarah mata uang|E. Hukum perbankan internasional|1
87. Kata "Sistemik" dalam frasa "risiko sistemik" bermakna...|A. Ringan|B. Menyeluruh dan berdampak pada seluruh sistem|C. Terisolasi di satu bank|D. Mudah diselesaikan|E. Tidak terlihat|1
88. Menurut teks, instrumen *Countercyclical Capital Buffer* (CCyB) digunakan untuk...|A. Membangun gedung bank baru|B. Memaksa bank tutup saat krisis|C. Menambah modal bank saat ekonomi ekspansi agar siap menghadapi krisis|D. Membayar gaji direktur|E. Mengurangi pajak masyarakat|2
89. Sinonim dari kata "Pro-siklikalitas" dalam konteks teks 2 adalah...|A. Melawan arus|B. Mengikuti dan memperkuat siklus yang sedang terjadi|C. Netral terhadap ekonomi|D. Menstabilkan secara otomatis|E. Menghentikan siklus|1
90. Inferensi yang tepat dari Teks 2 adalah...|A. Kebijakan makroprudensial tidak berguna saat ekonomi stabil|B. Bank sentral hanya peduli pada inflasi barang|C. Stabilitas sistem keuangan membutuhkan langkah preventif sebelum krisis benar-benar terjadi|D. Bank komersial boleh mengambil risiko tak terbatas|E. Masyarakat tidak terpengaruh oleh krisis bank|2
91. Teks 3 secara esensial mendiskusikan tentang...|A. Cara membuat roket canggih|B. Kontradiksi antara besarnya probabilitas kehidupan alien dengan ketiadaan bukti empiris (Paradoks Fermi)|C. Sejarah alien mendarat di bumi|D. Film fiksi ilmiah|E. Perang bintang|1
92. Frasa "Bukti Empiris" dalam Teks 3 bersinonim dengan...|A. Bukti berdasarkan nalar|B. Bukti berdasarkan pengalaman/pengamatan nyata|C. Teori konspirasi|D. Dugaan sementara|E. Rumus matematika|1
93. Apa yang dimaksud dengan hipotesis *Great Filter* menurut bacaan?|A. Alat penyaring udara di luar angkasa|B. Lensa teleskop mutakhir|C. Hambatan evolusioner ekstrem yang menghalangi peradaban mencapai tahap perjalanan antarbintang|D. Batas ujung tata surya|E. Nama planet yang hilang|2
94. Asumsi dasar munculnya Paradoks Fermi adalah...|A. Alam semesta masih sangat muda|B. Hanya bumi yang memiliki air|C. Usia dan luasnya alam semesta seharusnya memungkinkan banyak peradaban maju|D. Alien takut pada manusia|E. Teknologi komunikasi kita sudah paling canggih|2
95. Antonim dari kata "Sunyi" dalam konteks "The Great Silence" di alam semesta adalah...|A. Diam|B. Hampa|C. Bising/Penuh Sinyal|D. Senyap|E. Gelap|2
96. Teks 4 mengangkat wacana mengenai...|A. Hukum pidana murni|B. Penerapan *Restorative Justice* (Keadilan Restoratif) sebagai alternatif pemidanaan|C. Cara kerja hakim di pengadilan|D. Membangun lebih banyak penjara|E. Menghapus kepolisian|1
97. Dalam paradigma keadilan retributif, fokus utamanya adalah...|A. Pemulihan kerugian korban|B. Pembalasan dan penghukuman pelaku|C. Mediasi damai|D. Pembayaran ganti rugi|E. Rehabilitasi psikologis|1
98. Makna kata "Stigmatisasi" adalah...|A. Pemberian cap buruk/negatif|B. Penghargaan|C. Penyembuhan|D. Pengadilan|E. Penjara|0
99. Menurut Teks 4, *Restorative Justice* menitikberatkan pada...|A. Penjara seumur hidup bagi pelaku|B. Mengabaikan hak korban|C. Mediasi, rekonsiliasi, dan pemulihan keadaan kepada semula|D. Eksekusi mati|E. Denda untuk negara|2
100. Kesimpulan pragmatis dari Teks 4 adalah...|A. Keadilan restoratif mengurangi beban penjara (overcrowding) dan lebih manusiawi bagi kejahatan ringan|B. Semua penjahat harus dimaafkan tanpa syarat|C. Pengadilan tidak lagi dibutuhkan di masa depan|D. Keadilan hanya milik yang kaya|E. Hukuman fisik adalah solusi terbaik|0"""

# Teks Bacaan untuk soal Pemahaman Bacaan
teks_bacaan = {
    80: "**Teks 1 (Untuk Soal 81-85)**\nDalam kajian filsafat postmodern, Jean Baudrillard memperkenalkan konsep 'Simulacrum' dan 'Hiperrealitas'. Ia berargumen bahwa dalam masyarakat konsumen kontemporer, media massa dan teknologi informasi telah memproduksi tanda dan citra secara masif hingga tanda tersebut kehilangan referensinya pada realitas objektif. Simulacrum bukan sekadar salinan dari yang asli, melainkan 'kebenaran' ilusi yang menyembunyikan fakta bahwa tidak ada realitas asli di baliknya. Ketika batasan antara yang nyata dan yang fiktif melebur menjadi satu entitas simulasi, saat itulah masyarakat hidup di dalam cengkeraman hiperrealitas.",
    85: "**Teks 2 (Untuk Soal 86-90)**\nStabilitas makroekonomi tidak cukup hanya dijaga dengan pengendalian inflasi (kebijakan moneter), melainkan membutuhkan Kebijakan Makroprudensial. Kebijakan ini diadopsi bank sentral untuk memitigasi risiko sistemik di sektor perbankan yang dapat memicu krisis finansial. Salah satu instrumen utamanya adalah *Countercyclical Capital Buffer* (CCyB). Mekanisme ini mewajibkan bank untuk menambah pencadangan modal pada saat ekonomi sedang mengalami ekspansi pesat (boom), guna meredam laju pro-siklikalitas kredit yang berlebihan, sehingga bank memiliki 'bantalan' kerugian yang cukup ketika siklus ekonomi berbalik menurun (bust).",
    90: "**Teks 3 (Untuk Soal 91-95)**\nAlam semesta memiliki miliaran galaksi dengan triliunan bintang yang usianya jauh lebih tua dari matahari kita. Secara statistik, sangat rasional untuk mengasumsikan bahwa peradaban cerdas ekstraterestrial (alien) jumlahnya melimpah. Namun, kenyataannya hingga hari ini umat manusia tidak menemukan satu pun bukti empiris atau sinyal komunikasi dari mereka. Kontradiksi antara probabilitas matematis yang tinggi dengan ketiadaan bukti faktual inilah yang dikenal sebagai 'Paradoks Fermi'. Salah satu hipotesis untuk menjawab paradoks ini adalah adanya *Great Filter*, yakni rintangan evolusioner mutlak yang selalu memusnahkan peradaban sebelum mereka mampu melakukan penjelajahan antarbintang.",
    95: "**Teks 4 (Untuk Soal 96-100)**\nParadigma hukum pidana modern perlahan bergeser dari keadilan retributif (pembalasan) menuju keadilan restoratif (*Restorative Justice*). Berbeda dengan sistem peradilan konvensional yang berfokus pada penghukuman pelaku semata guna memberikan efek jera, keadilan restoratif menitikberatkan pada dialog komprehensif antara pelaku, korban, dan elemen masyarakat. Tujuannya adalah rekonsiliasi, pemulihan kerugian korban, dan reintegrasi sosial pelaku tanpa meninggalkan stigmatisasi abadi. Pendekatan ini dinilai sangat esensial untuk mengatasi dekadensi sistem pemasyarakatan, khususnya isu *overcrowding* di lembaga pemasyarakatan akibat over-kriminalisasi pada tindak pidana ringan."
}

# Parsing data soal ke dalam list of dictionaries
questions = []
for line in raw_data.strip().split("\n"):
    parts = line.split("|")
    if len(parts) == 7:
        questions.append({
            "q": parts[0],
            "opts": parts[1:6],
            "ans_idx": int(parts[6])
        })

# Membuat Form Kuis
with st.form("quiz_verbal_sulit"):
    user_answers = []
    
    for i, item in enumerate(questions):
        # Pembagian Kategori Soal
        if i == 0:
            st.subheader("Bagian 1: Analogi Akademis (Soal 1-20)")
            st.caption("Membutuhkan pemahaman korelasi istilah ilmiah, filsafat, dan sastra.")
        elif i == 20:
            st.markdown("---")
            st.subheader("Bagian 2: Sinonim KBBI Tingkat Lanjut (Soal 21-35)")
        elif i == 35:
            st.markdown("---")
            st.subheader("Bagian 3: Antonim KBBI Tingkat Lanjut (Soal 36-50)")
        elif i == 50:
            st.markdown("---")
            st.subheader("Bagian 4: Silogisme Kompleks & Logika Kuantor (Soal 51-80)")
            st.caption("Pahami aturan kontraposisi. Kesalahan penarikan premis akan menghasilkan logika cacat (fallacy).")
        elif i == 80:
            st.markdown("---")
            st.subheader("Bagian 5: Pemahaman Bacaan Analitis (Soal 81-100)")
            
        # Menampilkan Teks Bacaan Jika Ada
        if i in teks_bacaan:
            st.info(teks_bacaan[i])
            
        options_with_labels = [opt if opt.startswith(("A.", "B.", "C.", "D.", "E.")) else f"{chr(65+j)}. {opt}" for j, opt in enumerate(item["opts"])]
        
        ans = st.radio(item["q"], options_with_labels, index=None, key=f"v_hard_{i}")
        user_answers.append(ans)
        st.write("") 

    st.markdown("---")
    submitted = st.form_submit_button("Kumpulkan Jawaban & Cek Skor")

# Logika Penilaian
if submitted:
    score = 0
    salah = []
    
    for i, item in enumerate(questions):
        opt_text = item['opts'][item['ans_idx']]
        correct_option_label = opt_text if opt_text.startswith(("A.", "B.", "C.", "D.", "E.")) else f"{chr(65+item['ans_idx'])}. {opt_text}"
        
        if user_answers[i] == correct_option_label:
            score += 1
        else:
            salah.append({
                "no": i + 1,
                "kategori": "Analogi" if i < 20 else ("Sinonim" if i < 35 else ("Antonim" if i < 50 else ("Logika Silogisme" if i < 80 else "Pemahaman Bacaan"))),
                "jawaban_user": user_answers[i] if user_answers[i] else "Tidak diisi",
                "jawaban_benar": correct_option_label
            })
            
    st.success(f"🧠 Skor Tes Verbal Sulit Kamu: {score} / 100")
    
    if score < 100:
        with st.expander("Lihat Soal yang Dijawab Salah & Kunci Jawabannya"):
            for err in salah:
                st.write(f"**Soal {err['no']}** ({err['kategori']})")
                st.write(f"❌ Jawabanmu: {err['jawaban_user']}")
                st.write(f"✅ Seharusnya: {err['jawaban_benar']}")
                st.write("---")
