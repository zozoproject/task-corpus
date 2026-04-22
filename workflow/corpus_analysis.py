#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Corpus Analysis Script
Tugas: Membangun korpus dari 2 bidang ilmu berbeda, menghitung frekuensi
kata "dapat" dan "bisa", lalu melakukan analisis statistik (Mean, SD, SE, MoE, CI).
"""

import os
import re
import math
import urllib.request
import pdfplumber
import io
from corpus_visualization import create_combined_visualization_report

# ============================================================
# DEFINISI ARTIKEL
# ============================================================

CORPUS_A = {
    "name": "Linguistik (PAROLE Journal - Undip, 2022)",
    "articles": [
        {
            "id": "L1",
            "title": "A corpus linguistic study of constructional equivalence for ROB and STEAL",
            "authors": "Gede Primahadi Wijaya Rajeg, I Made Rajeg",
            "journal": "PAROLE: Journal of Linguistics and Education",
            "year": 2022,
            "url": "https://ejournal.undip.ac.id/index.php/parole/article/download/43717/22516"
        },
        {
            "id": "L2",
            "title": "Augmentative and Alternative Communication (AAC) for Autism Spectrum Disorders Children's Language",
            "authors": "Luh Diah Surya Adnyani, Ahmad Munir",
            "journal": "PAROLE: Journal of Linguistics and Education",
            "year": 2022,
            "url": "https://ejournal.undip.ac.id/index.php/parole/article/download/47047/22517"
        },
        {
            "id": "L3",
            "title": "Intransitive-based Applicatives in Bahasa Indonesia",
            "authors": "Mytha Candria, F.X. Sawardi",
            "journal": "PAROLE: Journal of Linguistics and Education",
            "year": 2022,
            "url": "https://ejournal.undip.ac.id/index.php/parole/article/download/44127/22521"
        },
        {
            "id": "L4",
            "title": "The Linguistic Landscape of Accommodations in Ubud",
            "authors": "Ni Made Ariani, Ni Luh Putu Krisnawati",
            "journal": "PAROLE: Journal of Linguistics and Education",
            "year": 2022,
            "url": "https://ejournal.undip.ac.id/index.php/parole/article/download/49168/22519"
        },
        {
            "id": "L5",
            "title": "The Role of Intersubjectivity in the Production and Appreciation of Humor",
            "authors": "Surahmat Surahmat, I Dewa Putu Wijana, Suryo Baskoro",
            "journal": "PAROLE: Journal of Linguistics and Education",
            "year": 2022,
            "url": "https://ejournal.undip.ac.id/index.php/parole/article/download/47709/23995"
        },
    ]
}

CORPUS_B = {
    "name": "Pendidikan (Jurnal Pendidikan Karakter - UNY, 2022)",
    "articles": [
        {
            "id": "P1",
            "title": "Tinjauan Perspektif Behaviorisme terhadap Kegiatan Ekstrakurikuler Kepramukaan",
            "authors": "Harindra Dina Natamia, Fitria Unzurna, Endang Fauziati",
            "journal": "Jurnal Pendidikan Karakter",
            "year": 2022,
            "url": "https://journal.uny.ac.id/index.php/jpka/article/download/37591/pdf"
        },
        {
            "id": "P2",
            "title": "Analisis Pendidikan Karakter Melalui Pendekatan Agama di Era Modernisasi",
            "authors": "Febblina Daryanes",
            "journal": "Jurnal Pendidikan Karakter",
            "year": 2022,
            "url": "https://journal.uny.ac.id/index.php/jpka/article/download/47013/pdf"
        },
        {
            "id": "P3",
            "title": "Nilai-Nilai Karakter dalam Pelaksanaan Pembelajaran Tematik Berbasis Proyek",
            "authors": "Ade Putri Sarwendah, Hermanto Hermanto",
            "journal": "Jurnal Pendidikan Karakter",
            "year": 2022,
            "url": "https://journal.uny.ac.id/index.php/jpka/article/download/47299/pdf"
        },
        {
            "id": "P4",
            "title": "Implementasi Pendidikan Karakter Religius Siswa SD Muhammadiyah Karangkajen II",
            "authors": "Dwi Cahyaningrum, Suyitno Suyitno",
            "journal": "Jurnal Pendidikan Karakter",
            "year": 2022,
            "url": "https://journal.uny.ac.id/index.php/jpka/article/download/40975/pdf"
        },
        {
            "id": "P5",
            "title": "Internalisasi Sikap Hormat dan Tanggung Jawab melalui Kisah Hikmah",
            "authors": "Sri Risky Ananda, Kama Abdul Hakam, Ganjar Muhammad Ganeswara",
            "journal": "Jurnal Pendidikan Karakter",
            "year": 2022,
            "url": "https://journal.uny.ac.id/index.php/jpka/article/download/46385/pdf"
        },
    ]
}

# ============================================================
# FUNGSI DOWNLOAD & EKSTRAK PDF
# ============================================================

def download_pdf(url, timeout=20):
    """Mengunduh PDF dari URL dan mengembalikan bytes."""
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def extract_text_from_pdf(pdf_bytes):
    """Mengekstrak teks dari bytes PDF menggunakan pdfplumber."""
    text = ""
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            t = page.extract_text()
            if t:
                text += t + "\n"
    return text

def count_word(text, word):
    """Menghitung kemunculan kata (case-insensitive, whole word)."""
    pattern = r'\b' + re.escape(word.lower()) + r'\b'
    return len(re.findall(pattern, text.lower()))

# ============================================================
# FUNGSI STATISTIK
# ============================================================

def mean(values):
    return sum(values) / len(values)

def std_dev(values):
    m = mean(values)
    variance = sum((x - m)**2 for x in values) / len(values)
    return math.sqrt(variance)

def std_error(values):
    return std_dev(values) / math.sqrt(len(values))

def margin_of_error(values, z=1.96):
    return z * std_error(values)

def confidence_interval(values, z=1.96):
    m = mean(values)
    moe = margin_of_error(values, z)
    return (m - moe, m + moe)

# ============================================================
# FUNGSI ANALISIS KORPUS
# ============================================================

def analyze_corpus(corpus_def, output_dir):
    """Mengunduh, mengekstrak, dan menganalisis satu korpus."""
    print(f"\n{'='*70}")
    print(f"KORPUS: {corpus_def['name']}")
    print(f"{'='*70}")

    counts_dapat = []
    counts_bisa = []
    results = []

    for art in corpus_def["articles"]:
        print(f"\n  [{art['id']}] {art['title'][:60]}...")
        print(f"       URL: {art['url']}")
        
        try:
            # Jika file teks lokal sudah ada, gunakan itu (mempercepat pengembangan)
            txt_path = os.path.join(output_dir, f"{art['id']}.txt")
            if os.path.exists(txt_path):
                print(f"       Menggunakan file teks lokal {txt_path}...", end=" ", flush=True)
                with open(txt_path, "r", encoding="utf-8") as f:
                    text = f.read()
                print("OK")
            else:
                # Download
                print(f"       Mengunduh...", end=" ", flush=True)
                pdf_bytes = download_pdf(art["url"]) 
                print(f"OK ({len(pdf_bytes)//1024} KB)")

                # Simpan PDF lokal
                pdf_path = os.path.join(output_dir, f"{art['id']}.pdf")
                with open(pdf_path, "wb") as f:
                    f.write(pdf_bytes)

                # Ekstrak teks
                text = extract_text_from_pdf(pdf_bytes)

                # Simpan teks lokal
                with open(txt_path, "w", encoding="utf-8") as f:
                    f.write(text)

            # Hitung frekuensi
            n_dapat = count_word(text, "dapat")
            n_bisa = count_word(text, "bisa")
            total_words = len(text.split())

            counts_dapat.append(n_dapat)
            counts_bisa.append(n_bisa)

            results.append({
                "id": art["id"],
                "title": art["title"],
                "authors": art["authors"],
                "journal": art["journal"],
                "year": art["year"],
                "total_words": total_words,
                "dapat": n_dapat,
                "bisa": n_bisa,
            })

            print(f"       Total kata: {total_words:,}")
            print(f"       'dapat': {n_dapat}  |  'bisa': {n_bisa}")

        except Exception as e:
            print(f"       ERROR: {e}")
            results.append({
                "id": art["id"],
                "title": art["title"],
                "authors": art["authors"],
                "journal": art["journal"],
                "year": art["year"],
                "total_words": 0,
                "dapat": 0,
                "bisa": 0,
                "error": str(e)
            })
            counts_dapat.append(0)
            counts_bisa.append(0)

    return results, counts_dapat, counts_bisa

# ============================================================
# CETAK TABEL HASIL
# ============================================================

def print_stats_table(corpus_name, results, counts_dapat, counts_bisa):
    """Mencetak tabel hasil dan analisis statistik."""
    print(f"\n{'='*70}")
    print(f"HASIL ANALISIS: {corpus_name}")
    print(f"{'='*70}")

    # Tabel frekuensi per artikel
    print(f"\n{'No':<5} {'Artikel':<45} {'Kata':<10} {'dapat':<8} {'bisa':<8}")
    print("-" * 70)
    for r in results:
        print(f"{r['id']:<5} {r['title'][:44]:<45} {r['total_words']:<10} {r['dapat']:<8} {r['bisa']:<8}")

    print("-" * 70)

    # Statistik untuk "dapat"
    print(f"\n--- STATISTIK KATA 'DAPAT' ---")
    print(f"  Nilai per teks : {counts_dapat}")
    print(f"  Mean (μ)       : {mean(counts_dapat):.2f}")
    print(f"  Std Dev (σ)    : {std_dev(counts_dapat):.2f}")
    se_dapat = std_error(counts_dapat)
    moe_dapat = margin_of_error(counts_dapat)
    ci_dapat = confidence_interval(counts_dapat)
    print(f"  Std Error (SE) : {se_dapat:.2f}")
    print(f"  Margin of Error: {moe_dapat:.2f}  (z=1.96, 95% CI)")
    print(f"  Confidence Int : [{ci_dapat[0]:.2f}, {ci_dapat[1]:.2f}]")

    # Statistik untuk "bisa"
    print(f"\n--- STATISTIK KATA 'BISA' ---")
    print(f"  Nilai per teks : {counts_bisa}")
    print(f"  Mean (μ)       : {mean(counts_bisa):.2f}")
    print(f"  Std Dev (σ)    : {std_dev(counts_bisa):.2f}")
    se_bisa = std_error(counts_bisa)
    moe_bisa = margin_of_error(counts_bisa)
    ci_bisa = confidence_interval(counts_bisa)
    print(f"  Std Error (SE) : {se_bisa:.2f}")
    print(f"  Margin of Error: {moe_bisa:.2f}  (z=1.96, 95% CI)")
    print(f"  Confidence Int : [{ci_bisa[0]:.2f}, {ci_bisa[1]:.2f}]")

    return {
        "dapat": {
            "values": counts_dapat,
            "mean": mean(counts_dapat),
            "sd": std_dev(counts_dapat),
            "se": se_dapat,
            "moe": moe_dapat,
            "ci": ci_dapat,
        },
        "bisa": {
            "values": counts_bisa,
            "mean": mean(counts_bisa),
            "sd": std_dev(counts_bisa),
            "se": se_bisa,
            "moe": moe_bisa,
            "ci": ci_bisa,
        }
    }

# ============================================================
# MAIN
# ============================================================

def main():
    # Buat folder output
    out_dir_a = r"d:\coding\tugas corpus\korpus_linguistik"
    out_dir_b = r"d:\coding\tugas corpus\korpus_pendidikan"
    os.makedirs(out_dir_a, exist_ok=True)
    os.makedirs(out_dir_b, exist_ok=True)

    print("\n" + "="*70)
    print("   ANALISIS KORPUS - FREKUENSI KATA 'DAPAT' DAN 'BISA'")
    print("   Dua Bidang Ilmu: Linguistik vs Pendidikan")
    print("="*70)

    # Analisis Korpus A (Linguistik)
    results_a, dapat_a, bisa_a = analyze_corpus(CORPUS_A, out_dir_a)
    stats_a = print_stats_table(CORPUS_A["name"], results_a, dapat_a, bisa_a)

    # Analisis Korpus B (Pendidikan)
    results_b, dapat_b, bisa_b = analyze_corpus(CORPUS_B, out_dir_b)
    stats_b = print_stats_table(CORPUS_B["name"], results_b, dapat_b, bisa_b)

    # ============================================================
    # MEMBUAT VISUALISASI
    # ============================================================
    viz_output_dir = r"d:\coding\tugas corpus\visualisasi"
    visualization_paths = create_combined_visualization_report(
        results_a, dapat_a, bisa_a,
        results_b, dapat_b, bisa_b,
        stats_a, stats_b,
        viz_output_dir
    )

    # ============================================================
    # PERBANDINGAN DAN INTERPRETASI
    # ============================================================
    print(f"\n{'='*70}")
    print("PERBANDINGAN CONFIDENCE INTERVAL ANTAR KORPUS")
    print(f"{'='*70}")

    print(f"\n{'Kata':<10} {'Korpus':<30} {'Mean':<8} {'SD':<8} {'SE':<8} {'MoE':<8} {'CI (95%)'}")
    print("-" * 80)
    for word, sa, sb in [("'dapat'", stats_a["dapat"], stats_b["dapat"]),
                          ("'bisa'", stats_a["bisa"], stats_b["bisa"])]:
        print(f"{word:<10} {CORPUS_A['name'][:29]:<30} {sa['mean']:<8.2f} {sa['sd']:<8.2f} {sa['se']:<8.2f} {sa['moe']:<8.2f} [{sa['ci'][0]:.2f}, {sa['ci'][1]:.2f}]")
        print(f"{'':<10} {CORPUS_B['name'][:29]:<30} {sb['mean']:<8.2f} {sb['sd']:<8.2f} {sb['se']:<8.2f} {sb['moe']:<8.2f} [{sb['ci'][0]:.2f}, {sb['ci'][1]:.2f}]")
        print()

    print(f"\n{'='*70}")
    print("INTERPRETASI")
    print(f"{'='*70}")
    print("""
1. LEBAR CONFIDENCE INTERVAL:
   - CI yang lebar menunjukkan variasi tinggi antar teks dalam korpus.
   - CI yang sempit menunjukkan konsistensi penggunaan kata antar teks.
   - Dengan n=5, SE dan MoE cenderung besar, sehingga CI relatif lebar.

2. PERBANDINGAN KATA 'DAPAT' vs 'BISA':
   - Dalam teks akademik Indonesia, 'dapat' umumnya lebih sering digunakan
     karena lebih formal dibandingkan 'bisa'.
   - 'Bisa' lebih lazim dalam ragam lisan/semi-formal.

3. APAKAH n=5 CUKUP?
   - Dengan hanya 5 teks, ukuran sampel sangat kecil (n < 30).
   - SE = SD / √n, sehingga semakin kecil n, semakin besar ketidakpastian.
   - CI yang dihasilkan sangat lebar, menunjukkan estimasi yang kurang andal.
   - Idealnya, korpus diperbesar hingga 30+ teks agar:
       * SE lebih kecil
       * CI lebih sempit (lebih presisi)
       * Representasi lebih valid secara statistik
   - Sesuai Central Limit Theorem, n ≥ 30 diperlukan untuk asumsi
     distribusi normal yang valid.

4. KESIMPULAN:
   - Korpus 5 teks ini bersifat pilot/eksplorasi, bukan representatif.
   - Diperlukan ekspansi korpus minimal 30 teks per bidang untuk analisis
     yang lebih valid dan dapat digeneralisasi.
""")

    print("="*70)
    print("Analisis selesai! File tersimpan di folder korpus masing-masing.")
    print("="*70)

if __name__ == "__main__":
    main()
