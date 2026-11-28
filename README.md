# PERSAMAAN DIFERENSIAL BIASAUNTUK PEMODELAN DAN PREDIKSI PERTUMBUHAN PENDUDUK JAWA TENGAH PERIODE 2020 HINGGA 2030

## Kelompok 5
- Firli Syawala (L0325025)
- Tyasastri Hning Kurniasih (L0325034)
- Nirina Ariftiyanti (L0325041)
- Alivia Lailatunikmah (L0325044)

## Deskripsi Proyek

Proyek ini merupakan implementasi metode numerik untuk memodelkan dan memprediksi pertumbuhan jumlah penduduk Provinsi Jawa Tengah menggunakan **Persamaan Diferensial Biasa (PDB)** dengan model pertumbuhan eksponensial Malthus.

Pemodelan menggunakan data jumlah penduduk Provinsi Jawa Tengah periode 2020–2025 yang diperoleh dari Badan Pusat Statistik (BPS). Data historis tersebut digunakan untuk menentukan rata-rata laju pertumbuhan penduduk sebagai parameter dalam model matematika.

Penyelesaian PDB dilakukan menggunakan tiga metode numerik, yaitu:

1. **Metode Runge-Kutta Orde 4 (RK4)** sebagai metode utama.
2. **Metode Euler** sebagai metode pembanding.
3. **Metode Heun** sebagai metode pembanding.

Proyek dibagi menjadi dua periode perhitungan, yaitu:
- **Periode 2020–2025:** Menghitung pendekatan jumlah penduduk menggunakan ketiga metode, kemudian membandingkan hasilnya dengan data empiris BPS untuk menganalisis galat dan akurasi.
- **Periode 2026–2030:** Melakukan prediksi jumlah penduduk menggunakan ketiga metode dengan jumlah penduduk empiris tahun 2025 sebagai nilai awal.

Hasil perhitungan disajikan dalam bentuk tabel dan grafik untuk memudahkan perbandingan hasil setiap metode.

## Tujuan

- Memodelkan pertumbuhan jumlah penduduk Provinsi Jawa Tengah menggunakan model eksponensial Malthus.
- Menerapkan metode Euler, Heun, dan Runge-Kutta Orde 4 dalam penyelesaian PDB.
- Membandingkan hasil perhitungan numerik dengan data empiris BPS periode 2020–2025.
- Menganalisis galat absolut dan galat relatif dari setiap metode.
- Memprediksi jumlah penduduk Provinsi Jawa Tengah periode 2026–2030.

## Model Matematika

Model pertumbuhan penduduk yang digunakan adalah model eksponensial Malthus, yang dinyatakan dalam bentuk Persamaan Diferensial Biasa:

\[
\frac{dP(t)}{dt}=rP(t)
\]

Dengan fungsi:

\[
f(t,P)=rP
\]

Keterangan:
- \(P(t)\) = jumlah penduduk pada waktu ke-\(t\).
- \(r\) = rata-rata laju pertumbuhan penduduk.
- \(t\) = waktu atau periode pengamatan.

### Parameter Pemodelan

| Parameter | Nilai |
|---|---:|
| Tahun awal | 2020 |
| Jumlah penduduk awal (\(P_0\)) | 36.516.035 jiwa |
| Rata-rata laju pertumbuhan (\(r\)) | 0,00924 per tahun |
| Ukuran langkah (\(h\)) | 1 tahun |
| Periode perhitungan | 2020–2025 |
| Periode prediksi | 2026–2030 |

Rata-rata laju pertumbuhan penduduk diperoleh dari persentase pertumbuhan tahunan selama 2021–2025:

\[
r=\frac{0,62\%+0,79\%+1,37\%+0,94\%+0,90\%}{5}
\]

\[
r=0,924\%=0,00924
\]

Dengan demikian, model PDB yang digunakan dalam program adalah:

\[
\boxed{\frac{dP}{dt}=0,00924P(t)}
\]

## Data Penduduk

Data jumlah penduduk Provinsi Jawa Tengah yang digunakan sebagai dasar pemodelan adalah sebagai berikut.

| Tahun | Jumlah Penduduk |
|---|---:|
| 2020 | 36.516.035 |
| 2021 | 36.742.501 |
| 2022 | 37.032.410 |
| 2023 | 37.540.962 |
| 2024 | 37.892.283 |
| 2025 | 38.233.930 |

**Sumber data:** Badan Pusat Statistik (BPS) Provinsi Jawa Tengah.

## Metode Numerik

### 1. Metode Euler

Metode Euler merupakan metode numerik sederhana yang menggunakan nilai turunan pada titik awal interval untuk memperkirakan nilai fungsi pada titik berikutnya.

Rumus:

\[
P_{i+1}=P_i+hf(t_i,P_i)
\]

### 2. Metode Heun

Metode Heun merupakan pengembangan dari metode Euler yang menggunakan rata-rata dua nilai turunan, yaitu turunan pada awal interval dan perkiraan turunan pada akhir interval.

Rumus:

\[
k_1=f(t_i,P_i)
\]

\[
k_2=f(t_i+h,P_i+hk_1)
\]

\[
P_{i+1}=P_i+\frac{h}{2}(k_1+k_2)
\]

### 3. Metode Runge-Kutta Orde 4 (RK4)

Metode Runge-Kutta Orde 4 merupakan metode numerik yang menggunakan empat nilai pendekatan turunan untuk memperoleh estimasi solusi yang lebih teliti.

Rumus:

\[
k_1=f(t_i,P_i)
\]

\[
k_2=f\left(t_i+\frac{h}{2},P_i+\frac{hk_1}{2}\right)
\]

\[
k_3=f\left(t_i+\frac{h}{2},P_i+\frac{hk_2}{2}\right)
\]

\[
k_4=f(t_i+h,P_i+hk_3)
\]

Rumus pembaruan nilai:

\[
P_{i+1}=P_i+\frac{h}{6}(k_1+2k_2+2k_3+k_4)
\]

## Analisis Galat

Pada periode 2020–2025, hasil perhitungan numerik dibandingkan dengan data empiris BPS untuk mengetahui tingkat kedekatan hasil setiap metode terhadap data aktual.

Dua ukuran galat yang digunakan adalah:

**1. Galat Absolut**

\[
E_a=|P_{\text{empiris}}-P_{\text{numerik}}|
\]

**2. Galat Relatif Persentase**

\[
E_r=\frac{|P_{\text{empiris}}-P_{\text{numerik}}|}
{|P_{\text{empiris}}|}\times100\%
\]

Rata-rata galat dihitung berdasarkan hasil perbandingan pada tahun 2021–2025.

## Implementasi Program

Program dibuat menggunakan bahasa pemrograman Python dengan bantuan beberapa pustaka untuk perhitungan numerik, pengolahan data, dan visualisasi.

### Library yang Digunakan

| Library | Kegunaan |
|---|---|
| NumPy | Operasi numerik, array, dan perhitungan iterasi |
| Pandas | Pengolahan data serta penyajian tabel hasil perhitungan |
| Matplotlib | Pembuatan grafik hasil perhitungan dan prediksi |

### Fitur Program

Program memiliki beberapa fungsi utama:

- `euler_method()` — Menghitung pendekatan solusi menggunakan metode Euler.
- `heun_method()` — Menghitung pendekatan solusi menggunakan metode Heun serta nilai \(k_1\) dan \(k_2\).
- `rk4_method()` — Menghitung pendekatan solusi menggunakan metode RK4 serta nilai \(k_1\), \(k_2\), \(k_3\), dan \(k_4\).
- `tabel_galat_empiris()` — Menghitung galat absolut dan galat relatif terhadap data empiris BPS.
- `tabel_pertambahan()` — Menghitung pertambahan jumlah penduduk setiap tahun.
- `grafik_validasi()` — Menampilkan perbandingan hasil numerik dengan data empiris serta grafik galat absolut.
- `grafik_prediksi()` — Menampilkan grafik perbandingan hasil prediksi ketiga metode.
- `grafik_batang_prediksi()` — Menampilkan perbandingan prediksi dalam bentuk diagram batang.

Program juga menerapkan pembulatan jumlah penduduk ke bilangan jiwa terdekat. Perhitungan galat dan pertambahan jumlah penduduk menggunakan nilai yang telah dibulatkan.

## Hasil dan Keluaran Program

Program menghasilkan dua kelompok keluaran utama.

### 1. Perhitungan Periode 2020–2025

- Tabel perhitungan metode Euler.
- Tabel perhitungan metode Heun.
- Tabel perhitungan metode RK4.
- Tabel galat absolut dan relatif setiap metode terhadap data empiris BPS.
- Tabel rata-rata galat masing-masing metode.
- Tabel pertambahan jumlah penduduk per tahun.
- Grafik perbandingan hasil numerik dengan data empiris.
- Grafik perbandingan galat absolut.

### 2. Prediksi Periode 2026–2030

Prediksi dilakukan dengan menggunakan jumlah penduduk empiris tahun 2025 sebesar 38.233.930 jiwa sebagai nilai awal untuk ketiga metode.

Hasil prediksi yang diperoleh:

| Tahun | RK4 | Euler | Heun |
|---|---:|---:|---:|
| 2026 | 38.588.849 | 38.587.212 | 38.588.844 |
| 2027 | 38.947.062 | 38.943.757 | 38.947.052 |
| 2028 | 39.308.601 | 39.303.698 | 39.308.585 |
| 2029 | 39.673.495 | 39.666.763 | 39.673.475 |
| 2030 | 40.041.777 | 40.033.284 | 40.041.751 |

Program juga menghasilkan:
- Tabel pertambahan jumlah penduduk periode 2026–2030.
- Grafik garis perbandingan prediksi ketiga metode.
- Grafik batang perbandingan prediksi ketiga metode.

**Catatan:** Hasil prediksi 2026–2030 merupakan estimasi berdasarkan model dan parameter yang digunakan, bukan data aktual BPS. Oleh karena itu, periode tersebut digunakan untuk membandingkan hasil estimasi antarmetode, bukan untuk menghitung galat terhadap data empiris.

## Hasil Analisis

Berdasarkan perhitungan periode 2021–2025, diperoleh rata-rata galat absolut sebagai berikut:

| Metode | Rata-rata Galat Absolut |
|---|---:|
| RK4 | 57.753,20 jiwa |
| Euler | 56.845,60 jiwa |
| Heun | 57.746,60 jiwa |

Berdasarkan hasil tersebut, metode Euler menghasilkan rata-rata galat absolut paling rendah terhadap data empiris BPS pada periode pengujian.

Sementara itu, pada periode prediksi 2026–2030, RK4 menghasilkan estimasi jumlah penduduk sedikit lebih tinggi dibandingkan Heun dan Euler. Hasil RK4 dan Heun juga terlihat berdekatan.

Perbedaan hasil tersebut berkaitan dengan karakteristik pendekatan numerik masing-masing metode. Selain itu, model menggunakan rata-rata laju pertumbuhan tetap, sedangkan pertumbuhan penduduk aktual dapat berubah dari tahun ke tahun.

## Cara Menjalankan Program

### 1. Persyaratan

Pastikan Python telah terinstal pada komputer. Program membutuhkan library berikut:

```bash
pip install numpy pandas matplotlib
```

### 2. Menyiapkan File

Simpan source code program dengan nama:

```text
main.py
```

### 3. Menjalankan Program

Buka terminal pada direktori tempat file disimpan, kemudian jalankan:

```bash
python main.py
```

Program akan menjalankan perhitungan numerik, menampilkan tabel hasil, dan membuka grafik visualisasi menggunakan Matplotlib.

### 4. Menjalankan Melalui Google Colab

Program juga dapat dijalankan melalui Google Colab menggunakan tautan berikut:

[Google Colab - Perhitungan Pertumbuhan Penduduk Jawa Tengah](https://colab.research.google.com/drive/1dvKVm2KjZ6MBhGc1-3r6uP_R36bUxQ_8)

## Struktur Repository

```text
Pemodelan-Penduduk-Jawa-Tengah/
│
├── README.md
├── main.py
└── requirements.txt
```

Isi file `requirements.txt`:

```text
numpy
pandas
matplotlib
```

## Sumber Referensi

1. Badan Pusat Statistik Provinsi Jawa Tengah. Data jumlah penduduk menurut kelompok umur dan jenis kelamin di Provinsi Jawa Tengah. [BPS Jawa Tengah](https://jateng.bps.go.id/id/statistics-table/2/MTg3MyMy/jumlah-penduduk-menurut-kelompok-umur-dan-jenis-kelamin-di-provinsi-jawa-tengah.html).
2. Kurniawan, A., Holisin, I., & Kristanti, F. (2017). Aplikasi persamaan diferensial biasa model eksponensial dan logistik pada pertumbuhan penduduk Kota Surabaya. *MUST: Journal of Mathematics Education, Science and Technology, 2*(1).
3. Mangobi, J. U. L., Salajang, S. M., & Goguyu, J. (2024). Penerapan model populasi kontinu pada perhitungan proyeksi penduduk (studi kasus di Kecamatan Sinonsayang). *SOSCIED, 7*(2).

---

## Identitas Proyek

**Mata Kuliah:** Metode Numerik  
**Program Studi:** S1 Informatika PSDKU Kebumen  
**Fakultas:** Teknologi Informasi dan Sains Data  
**Universitas:** Universitas Sebelas Maret  
**Tahun:** 2026

**Kelompok 5:**
- Firli Syawala (L0325025)
- Tyasastri Hning Kurniasih (L0325034)
- Nirina Ariftiyanti (L0325041)
- Alivia Lailatunikmah (L0325044)

---

*Proyek ini disusun untuk memenuhi tugas Project Tahap 3 mata kuliah Metode Numerik.*
