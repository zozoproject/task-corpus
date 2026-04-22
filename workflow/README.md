# 📊 Corpus Analysis Workflow

## Analisis Frekuensi Kata "dapat" & "bisa" dalam Linguistik vs Pendidikan

---

## 📋 Daftar Isi

1. [Overview](#overview)
2. [Struktur Folder](#struktur-folder)
3. [Instalasi & Setup](#instalasi--setup)
4. [Cara Menggunakan](#cara-menggunakan)
5. [Output & Hasil](#output--hasil)
6. [Modul-Modul](#modul-modul)
7. [Interpretasi Hasil](#interpretasi-hasil)
8. [Rekomendasi Lanjutan](#rekomendasi-lanjutan)

---

## 📌 Overview

Workflow ini menganalisis penggunaan kata "dapat" dan "bisa" dalam dua corpus akademik:

| Aspek           | Detail                                                                        |
| --------------- | ----------------------------------------------------------------------------- |
| **Corpus A**    | PAROLE Journal of Linguistics and Education (Undip, 2022) - 5 artikel Inggris |
| **Corpus B**    | Jurnal Pendidikan Karakter (UNY, 2022) - 5 artikel Indonesia                  |
| **Target Kata** | "dapat" & "bisa"                                                              |
| **Analisis**    | Frekuensi, statistik deskriptif, confidence interval, visualisasi             |
| **Tools**       | Python 3.13, pdfplumber, matplotlib, seaborn                                  |

### Fitur Utama

✅ **Download Otomatis** - Mengunduh PDF dari URL  
✅ **Ekstraksi Teks** - Parse PDF ke teks dengan pdfplumber  
✅ **Penghitungan Frekuensi** - Regex-based word counting (case-insensitive, whole word)  
✅ **Analisis Statistik** - Mean, SD, SE, MoE, CI (95%)  
✅ **Visualisasi Komprehensif** - 9 jenis grafik dalam dashboard  
✅ **HTML Report** - Laporan interaktif dengan insight lengkap

---

## 🗂️ Struktur Folder

```
tugas corpus/
├── workflow/                          # Script Python
│   ├── corpus_analysis.py             # Script utama (full pipeline)
│   ├── corpus_visualization.py        # Modul visualisasi
│   ├── visualize_only.py              # Script visualisasi cepat
│   ├── generate_html_report.py        # Generator laporan HTML
│   └── README.md                      # File ini
├── korpus_linguistik/                 # Output Corpus A
│   ├── L1.pdf, L1.txt
│   ├── L2.pdf, L2.txt
│   ├── ... (L3-L5)
└── korpus_pendidikan/                 # Output Corpus B
│   ├── P1.pdf, P1.txt
│   ├── P2.pdf, P2.txt
│   ├── ... (P3-P5)
└── visualisasi/                       # Output visualisasi & laporan
    ├── analisis_grafik_*.png          # Dashboard comparison
    ├── ci_comparison_*.png            # Confidence interval chart
    ├── summary_stats_*.png            # Statistical summary table
    └── LAPORAN_ANALISIS_KORPUS.html   # HTML report
```

---

## 🚀 Instalasi & Setup

### 1. Persiapan Environment

```bash
# Berada di folder workflow
cd "d:\coding\tugas corpus\workflow"

# Virtual environment sudah tersedia di .venv
# Jika belum, buat dengan:
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install pdfplumber pypdf matplotlib seaborn
```

Atau gunakan requirements.txt:

```bash
pip install -r requirements.txt
```

---

## 📖 Cara Menggunakan

### Option 1: Full Pipeline (Download + Analisis + Visualisasi)

```bash
python corpus_analysis.py
```

**Waktu:** ~5-10 menit (tergantung kecepatan internet)

**Output:**

- PDF & TXT di `korpus_linguistik/` dan `korpus_pendidikan/`
- Tabel hasil di terminal
- Teks ditampilkan

### Option 2: Visualisasi Cepat (Dari Data yang Sudah Ada)

```bash
python visualize_only.py
```

**Waktu:** ~10 detik

**Output:**

- 3 file PNG di `visualisasi/`

### Option 3: Generate HTML Report

```bash
python generate_html_report.py
```

**Output:**

- File `LAPORAN_ANALISIS_KORPUS.html` yang dapat dibuka di browser

### Option 4: Jalankan Semua Langkah

```bash
# Langkah 1: Analisis (jika belum ada data)
python corpus_analysis.py

# Langkah 2: Visualisasi
python visualize_only.py

# Langkah 3: Report HTML
python generate_html_report.py

# Buka laporan di browser
start "d:\coding\tugas corpus\visualisasi\LAPORAN_ANALISIS_KORPUS.html"
```

---

## 📊 Output & Hasil

### A. Text Output (Terminal/Console)

```
============================================================
   ANALISIS KORPUS - FREKUENSI KATA 'DAPAT' DAN 'BISA'
   Dua Bidang Ilmu: Linguistik vs Pendidikan
============================================================

[Mengunduh artikel...]
[Menghitung frekuensi...]
[Menampilkan tabel hasil...]

HASIL ANALISIS: Linguistik...
HASIL ANALISIS: Pendidikan...

PERBANDINGAN CONFIDENCE INTERVAL ANTAR KORPUS

Kata       Korpus                    Mean    SD    SE    MoE    CI (95%)
─────────────────────────────────────────────────────────────────────────
'dapat'    Linguistik            0.00    0.00  0.00  0.00  [0.00, 0.00]
           Pendidikan           31.40    7.61  3.40  6.67  [24.73, 38.07]

'bisa'     Linguistik            0.00    0.00  0.00  0.00  [0.00, 0.00]
           Pendidikan            4.20    3.06  1.37  2.68  [1.52, 6.88]
```

### B. Data Files

| File      | Isi                             | Lokasi               |
| --------- | ------------------------------- | -------------------- |
| L1-L5.txt | Teks ekstrak artikel Linguistik | `korpus_linguistik/` |
| P1-P5.txt | Teks ekstrak artikel Pendidikan | `korpus_pendidikan/` |

### C. Visualisasi (PNG)

1. **analisis*grafik*\*.png** - Dashboard 9-panel
   - Perbandingan mean, perbandingan langsung, distribusi per artikel
   - Box plots per corpus, scatter plot korelasi

2. **ci*comparison*\*.png** - Confidence Interval chart
   - Perbandingan CI antar corpus untuk "dapat" dan "bisa"

3. **summary*stats*\*.png** - Tabel statistik
   - Summary Count, Mean, SD, Min, Max

### D. HTML Report

**File:** `LAPORAN_ANALISIS_KORPUS.html`

**Isi:**

- Executive summary dengan stat cards
- Deskripsi corpus lengkap
- Semua visualisasi (3 grafik)
- Tabel analisis statistik detail
- Insights dan interpretasi
- Keterbatasan dan rekomendasi
- Metodologi dan formula
- Kesimpulan

**Cara membuka:**

```bash
# Dari PowerShell
start "d:\coding\tugas corpus\visualisasi\LAPORAN_ANALISIS_KORPUS.html"

# Atau double-click file di Windows Explorer
```

---

## 🔧 Modul-Modul

### 1. corpus_analysis.py

**Fungsi Utama:**

```python
download_pdf(url, timeout)          # Download PDF dari URL
extract_text_from_pdf(pdf_bytes)    # Ekstrak teks dari PDF
count_word(text, word)              # Hitung frekuensi kata
analyze_corpus(corpus_def, output_dir)  # Analisis lengkap 1 corpus
```

**Statistik:**

```python
mean(values)                    # Rata-rata
std_dev(values)                # Standar deviasi
std_error(values)              # Standard error (SE)
margin_of_error(values, z=1.96) # Margin of error
confidence_interval(values, z=1.96) # Confidence interval
```

### 2. corpus_visualization.py

**Fungsi Utama:**

```python
create_comparison_charts(...)           # Dashboard 9-panel
create_ci_visualization(...)            # CI comparison chart
create_statistical_summary(...)         # Statistical table
create_combined_visualization_report(...) # Jalankan semua visualisasi
```

**Fitur Visualisasi:**

- Bar charts (mean comparison)
- Line plots (trend per artikel)
- Box plots (distribusi)
- Scatter plots (korelasi)
- Error bars (CI visualization)

### 3. generate_html_report.py

**Fungsi Utama:**

```python
generate_html_report(output_dir)  # Generate HTML report lengkap
```

**Konten HTML:**

- CSS styling profesional
- Responsive design (mobile-friendly)
- Embedded images PNG
- Interactive tables
- Gradient backgrounds dan visual hierarchy

---

## 💡 Interpretasi Hasil

### Temuan Utama

#### 1. Perbedaan Signifikan Antar Corpus

```
Kata "dapat":
  Linguistik:  Mean = 0.00  (Artikel Inggris)
  Pendidikan:  Mean = 31.40 (Artikel Indonesia)

Kata "bisa":
  Linguistik:  Mean = 0.00  (Artikel Inggris)
  Pendidikan:  Mean = 4.20  (Artikel Indonesia)
```

**Interpretasi:**

- Perbedaan drastis karena perbedaan **bahasa dasar**, bukan perbedaan domainilmu
- Corpus Linguistik berbahasa Inggris (tidak ada kata "dapat"/"bisa")
- Corpus Pendidikan berbahasa Indonesia (banyak kategori "dapat"/"bisa")

#### 2. "dapat" Lebih Formal dari "bisa"

```
Dalam Corpus Pendidikan:
  "dapat" : 31.40 (rata-rata 31 kali per artikel)
  "bisa"  :  4.20 (rata-rata 4 kali per artikel)
  Ratio   :  7.48x lebih banyak "dapat"
```

**Alasan:**

- "dapat" = formal, teknis (e.g., "dapat disimpulkan", "dapat diterapkan")
- "bisa" = semi-formal, kolokial (e.g., "dengan bisa memahami")
- Teks akademik lebih menyukai "dapat"

#### 3. Variabilitas Antar Artikel

```
"dapat" di Pendidikan:
  SD = 7.61, CV = 24.2% → Relatif konsisten
  Range: 19-38 (median-high)

"bisa" di Pendidikan:
  SD = 3.06, CV = 72.9% → Lebih bervariasi
  Range: 1-10 (P4 outlier tinggi)
```

#### 4. Confidence Interval Lebar

```
"dapat" di Pendidikan: CI = [24.73, 38.07]  → Lebar = 13.34
"bisa" di Pendidikan:  CI = [1.52, 6.88]    → Lebar = 5.36
```

**Alasan:** Sample size kecil (n=5)

- Semakin kecil n, semakin besar SE
- SE = σ / √n
- Dengan n=5: SE ~besar relatif → CI lebar
- Diperlukan n≥30 untuk estimasi yang presisi

#### 5. Korelasi Positif (r = 0.572)

```
Correlation antara "dapat" dan "bisa": 0.572

Interpretasi:
- Korelasi positif sedang
- Artikel dengan "dapat" banyak → "bisa" juga sedikit lebih banyak
- Hubungan tidak sangat kuat (r < 0.7)
```

---

## ⚠️ Keterbatasan

### 1. **Ukuran Sampel Kecil (n=5)**

- Terlalu kecil untuk inferensi statistik yang robust
- Confidence Interval sangat lebar → estimasi kurang presisi
- Tidak memenuhi Central Limit Theorem (n ≥ 30)
- Setiap artikel memiliki pengaruh besar terhadap statistik

### 2. **Teks Berbeda Bahasa**

- Tidak mungkin membandingkan "dapat"/"bisa" antara Inggris dan Indonesia
- Corpus Linguistik seharusnya dalam bahasa Indonesia juga untuk perbandingan valid

### 3. **Waktu Tertentu (2022)**

- Data hanya dari tahun 2022
- Tidak dapat melihat trend temporal

### 4. **Domain Spesifik**

- Linguistik vs Pendidikan = domain berbeda
- Hasil tidak dapat digeneralisasi ke domain lain (teknologi, kedokteran, dll)

### 5. **Ekstraksi Teks**

- PDF extraction tidak 100% sempurna (bisa ada artifacts)
- Kata hyphenated atau dalam formula mungkin terlewat

---

## 🎯 Rekomendasi Lanjutan

### Untuk Analisis Lebih Robust

1. **Ekspansi Corpus**

   ```
   Target: n = 30-50 artikel per bidang
   Akan mengurangi SE dan lebar CI signifikan
   ```

2. **Comparable Corpus**

   ```
   Gunakan bahasa sama (e.g., semua Inggris atau semua Indonesia)
   Atau bandingkan "can/could/be able to" di Inggris vs "dapat/bisa" di Indonesia
   ```

3. **Analisis Konteks**

   ```
   - N-gram frequency ("dapat + kata apa saja follows")
   - Collocations ("dapat digunakan", "dapat diterapkan")
   - Part-of-speech tagging
   - Sentiment analysis
   ```

4. **Uji Statistik Formal**

   ```
   - T-test: Apakah mean "dapat" signifikan berbeda antar corpus?
   - Chi-square: Test of association antara corpus dan frekuensi
   - ANOVA: Jika ada 3+ group
   ```

5. **Normalisasi**

   ```
   Standardisasi ke per 1000 kata (per mille):

   Normalized_freq = (freq / total_words) × 1000

   Ini memungkinkan perbandingan fair antara artikel sedang panjang
   ```

6. **Analisis Temporal**

   ```
   Plot frekuensi sepanjang tahun 2000-2022
   Apakah ada trend naik/turun?
   ```

7. **Geografi & Penerbit**
   ```
   Breakdown oleh universitas atau penerbit
   Apakah ada pattern regional?
   ```

---

## 📚 Referensi Statistik

### Formula yang Digunakan

#### Mean (μ)

```
μ = Σx / n
```

#### Standard Deviation (σ)

```
σ = √(Σ(x-μ)² / n)

Note: Menggunakan n (population SD), bukan n-1 (sample SD)
```

#### Standard Error (SE)

```
SE = σ / √n

Interpretasi: Ketidakpastian estimasi rata-rata
Semakin besar n → semakin kecil SE
```

#### Margin of Error (MoE)

```
MoE = z × SE

Untuk 95% CI: z = 1.96
```

#### Confidence Interval (CI)

```
CI = [μ - MoE, μ + MoE]

Interpretasi: Dengan 95% kepercayaan, rata-rata populasi
berada dalam range ini (jika sampel diambil berkali-kali)
```

#### Correlation Coefficient (r)

```
r = Σ[(x-μx)(y-μy)] / √[Σ(x-μx)² × Σ(y-μy)²]

Range: -1 to +1
- r > 0   : Positive correlation (x naik → y naik)
- r < 0   : Negative correlation
- r ≈ 0   : No correlation
- |r| > 0.7 : Strong correlation
- |r| < 0.3 : Weak correlation
```

---

## 🐛 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'pdfplumber'"

**Solusi:**

```bash
pip install pdfplumber pypdf
```

### Error: "Connection timeout saat download PDF"

**Solusi:**

```python
# Tingkatkan timeout di corpus_analysis.py
pdf_bytes = download_pdf(art["url"], timeout=60)  # 60 detik
```

### Output PNG tidak muncul

**Solusi:**

- Pastikan folder `visualisasi/` exists atau buat dengan:
  ```bash
  mkdir "d:\coding\tugas corpus\visualisasi"
  ```
- Cek disk space (grafik high-DPI memerlukan ~5MB per file)

### HTML Report blank/tidak ada gambar

**Solusi:**

- Gambar PNG harus ada di folder yang sama dengan HTML
- Jika rename folder, update path di generate_html_report.py atau move PNG

---

## 📞 Kontak & Bantuan

Jika ada pertanyaan atau bug report, silakan:

1. Periksa output di terminal (error message biasanya jelas)
2. Verifikasi internet connection (untuk download PDF)
3. Cek dependency versions: `pip list | grep -E "pdf|matplotlib|seaborn"`

---

## 📄 License & Attribution

**Corpus Sources:**

- PAROLE Journal of Linguistics and Education (Universitas Diponegoro, 2022)
- Jurnal Pendidikan Karakter (Universitas Negeri Yogyakarta, 2022)

**Tools:**

- pdfplumber: MIT License
- matplotlib: PSF
- seaborn: BSD

---

**Last Updated:** April 22, 2026  
**Version:** 1.0
