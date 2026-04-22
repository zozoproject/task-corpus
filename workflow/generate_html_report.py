#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HTML Report Generator
Membuat laporan HTML yang comprehensive dengan visualisasi dan analisis.
"""

import os
from datetime import datetime

def generate_html_report(output_dir):
    """
    Generate comprehensive HTML report.
    """
    
    html_content = """
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Laporan Analisis Korpus Linguistik vs Pendidikan</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                line-height: 1.6;
                color: #333;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                padding: 20px;
            }
            
            .container {
                max-width: 1200px;
                margin: 0 auto;
                background: white;
                border-radius: 10px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.3);
                overflow: hidden;
            }
            
            header {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 40px;
                text-align: center;
            }
            
            header h1 {
                font-size: 2.5em;
                margin-bottom: 10px;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            }
            
            header p {
                font-size: 1.1em;
                opacity: 0.9;
            }
            
            .timestamp {
                font-size: 0.9em;
                margin-top: 10px;
                opacity: 0.8;
            }
            
            .content {
                padding: 40px;
            }
            
            section {
                margin-bottom: 50px;
            }
            
            section h2 {
                color: #667eea;
                font-size: 1.8em;
                margin-bottom: 20px;
                border-bottom: 3px solid #667eea;
                padding-bottom: 10px;
            }
            
            section h3 {
                color: #764ba2;
                font-size: 1.3em;
                margin-top: 25px;
                margin-bottom: 15px;
            }
            
            .summary-box {
                background: #f8f9fa;
                border-left: 5px solid #667eea;
                padding: 20px;
                margin: 20px 0;
                border-radius: 5px;
            }
            
            .stat-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
                margin: 20px 0;
            }
            
            .stat-card {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 8px;
                text-align: center;
                box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
            }
            
            .stat-card h4 {
                font-size: 0.9em;
                opacity: 0.9;
                margin-bottom: 10px;
                text-transform: uppercase;
            }
            
            .stat-card .value {
                font-size: 2.2em;
                font-weight: bold;
                margin: 10px 0;
            }
            
            .stat-card .unit {
                font-size: 0.8em;
                opacity: 0.8;
            }
            
            table {
                width: 100%;
                border-collapse: collapse;
                margin: 20px 0;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }
            
            table thead {
                background: #667eea;
                color: white;
            }
            
            table th {
                padding: 15px;
                text-align: left;
                font-weight: bold;
            }
            
            table td {
                padding: 12px 15px;
                border-bottom: 1px solid #ddd;
            }
            
            table tbody tr:hover {
                background: #f8f9fa;
            }
            
            table tbody tr:nth-child(even) {
                background: #f9f9f9;
            }
            
            .visualization {
                margin: 30px 0;
                text-align: center;
            }
            
            .visualization img {
                max-width: 100%;
                height: auto;
                border-radius: 8px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            }
            
            .visualization-title {
                color: #667eea;
                font-weight: bold;
                margin-top: 15px;
                font-size: 0.95em;
            }
            
            .insight-box {
                background: #e3f2fd;
                border-left: 5px solid #2196F3;
                padding: 15px;
                margin: 15px 0;
                border-radius: 5px;
                line-height: 1.8;
            }
            
            .insight-box strong {
                color: #2196F3;
            }
            
            .warning-box {
                background: #fff3e0;
                border-left: 5px solid #ff9800;
                padding: 15px;
                margin: 15px 0;
                border-radius: 5px;
                line-height: 1.8;
            }
            
            .warning-box strong {
                color: #ff9800;
            }
            
            footer {
                background: #f8f9fa;
                border-top: 1px solid #ddd;
                padding: 20px;
                text-align: center;
                color: #666;
                font-size: 0.9em;
            }
            
            .corpus-section {
                background: #f5f7ff;
                padding: 20px;
                border-radius: 8px;
                margin-bottom: 20px;
                border-left: 5px solid #667eea;
            }
            
            .corpus-section h4 {
                color: #667eea;
                margin-bottom: 10px;
            }
            
            ul, ol {
                margin: 15px 0 15px 30px;
                line-height: 1.8;
            }
            
            .highlight {
                background: #fffacd;
                padding: 2px 5px;
                border-radius: 3px;
            }
            
            @media print {
                body { background: white; }
                .container { box-shadow: none; }
                .visualization img { max-width: 100%; }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>📊 Laporan Analisis Korpus</h1>
                <p>Linguistik (PAROLE Journal) vs Pendidikan (Jurnal Pendidikan Karakter)</p>
                <p class="timestamp">Analisis Frekuensi Kata "dapat" & "bisa" dengan Statistik</p>
                <p class="timestamp">Dihasilkan: """ + datetime.now().strftime("%d %B %Y, %H:%M:%S") + """</p>
            </header>
            
            <div class="content">
                
                <!-- EXECUTIVE SUMMARY -->
                <section>
                    <h2>📌 Ringkasan Eksekutif</h2>
                    
                    <div class="stat-grid">
                        <div class="stat-card">
                            <h4>Corpus Linguistik</h4>
                            <div class="value">5</div>
                            <div class="unit">Artikel (Bahasa Inggris)</div>
                        </div>
                        <div class="stat-card">
                            <h4>Corpus Pendidikan</h4>
                            <div class="value">5</div>
                            <div class="unit">Artikel (Bahasa Indonesia)</div>
                        </div>
                        <div class="stat-card">
                            <h4>Kata "dapat"</h4>
                            <div class="value">157</div>
                            <div class="unit">Total Kemunculan</div>
                        </div>
                        <div class="stat-card">
                            <h4>Kata "bisa"</h4>
                            <div class="value">21</div>
                            <div class="unit">Total Kemunculan</div>
                        </div>
                    </div>
                    
                    <div class="summary-box">
                        <strong>🎯 Temuan Utama:</strong>
                        <ul>
                            <li>Kata <span class="highlight">"dapat"</span> muncul rata-rata <strong>31.4 kali</strong> dalam corpus Pendidikan, tetapi <strong>0 kali</strong> dalam corpus Linguistik (yang berbahasa Inggris)</li>
                            <li>Kata <span class="highlight">"bisa"</span> muncul rata-rata <strong>4.2 kali</strong> dalam corpus Pendidikan</li>
                            <li>Perbedaan signifikan dalam penggunaan kata antara dua bidang ilmu mencerminkan perbedaan bahasa dan gaya penulisan akademik</li>
                        </ul>
                    </div>
                </section>
                
                <!-- DESKRIPSI CORPUS -->
                <section>
                    <h2>📚 Deskripsi Corpus</h2>
                    
                    <h3>1. Corpus Linguistik (Linguistik)</h3>
                    <div class="corpus-section">
                        <h4>Sumber: PAROLE Journal of Linguistics and Education (Universitas Diponegoro, 2022)</h4>
                        <p><strong>Karakteristik:</strong></p>
                        <ul>
                            <li>5 artikel akademik berbahasa Inggris</li>
                            <li>Total kata: 31,208</li>
                            <li>Fokus: Linguistics, Corpus Studies, Language Acquisition</li>
                            <li>Frekuensi "dapat" & "bisa": 0 (karena teks berbahasa Inggris)</li>
                        </ul>
                    </div>
                    
                    <h3>2. Corpus Pendidikan (Pendidikan)</h3>
                    <div class="corpus-section">
                        <h4>Sumber: Jurnal Pendidikan Karakter (Universitas Negeri Yogyakarta, 2022)</h4>
                        <p><strong>Karakteristik:</strong></p>
                        <ul>
                            <li>5 artikel akademik berbahasa Indonesia</li>
                            <li>Total kata: 25,567</li>
                            <li>Fokus: Character Education, Educational Philosophy, Educational Implementation</li>
                            <li>Frekuensi "dapat": 37, 38, 19, 26, 37 (rata-rata: 31.4)</li>
                            <li>Frekuensi "bisa": 1, 3, 3, 10, 4 (rata-rata: 4.2)</li>
                        </ul>
                    </div>
                </section>
                
                <!-- VISUALISASI -->
                <section>
                    <h2>📈 Visualisasi Analisis</h2>
                    
                    <h3>Dashboard Perbandingan Lengkap</h3>
                    <div class="visualization">
                        <img src="analisis_grafik_20260422_230536.png" alt="Dashboard Analisis Korpus">
                        <p class="visualization-title">Gambar 1: Dashboard Lengkap dengan 9 Visualisasi (Perbandingan Mean, Distribusi, Box Plot, Scatter Plot)</p>
                    </div>
                    
                    <div class="insight-box">
                        <strong>📊 Interpretasi Dashboard:</strong>
                        <ul>
                            <li><strong>Row 1:</strong> Perbandingan rata-rata untuk "dapat" (Mean: 31.40 vs 0.00) dan "bisa" (Mean: 4.20 vs 0.00), menunjukkan perbedaan drastis antara dua corpus</li>
                            <li><strong>Row 2:</strong> Line chart menunjukkan "dapat" konsisten tinggi di corpus Pendidikan, sementara "bisa" lebih bervariasi (range: 1-10)</li>
                            <li><strong>Row 3:</strong> Box plot menunjukkan distribusi yang lebih terkonsentrasi untuk "dapat" (Q1-Q3: 20-38) dibanding "bisa" (Q1-Q3: 2-5)</li>
                            <li><strong>Korelasi:</strong> Correlation coefficient = 0.572, menunjukkan korelasi positif sedang antara "dapat" dan "bisa"</li>
                        </ul>
                    </div>
                    
                    <h3>Visualization Confidence Interval</h3>
                    <div class="visualization">
                        <img src="ci_comparison_20260422_230537.png" alt="Confidence Interval Comparison">
                        <p class="visualization-title">Gambar 2: Perbandingan 95% Confidence Interval antar Corpus</p>
                    </div>
                    
                    <div class="insight-box">
                        <strong>📏 Interpretasi CI:</strong>
                        <ul>
                            <li><strong>"dapat" di Pendidikan:</strong> CI [24.73, 38.07] - CI yang lebar mencerminkan variasi antar artikel</li>
                            <li><strong>"bisa" di Pendidikan:</strong> CI [1.52, 6.88] - Range lebih kecil, menunjukkan lebih konsisten</li>
                            <li><strong>"dapat" & "bisa" di Linguistik:</strong> CI [0.00, 0.00] - Tidak ada kemunculan (teks Inggris)</li>
                            <li>Dengan n=5 (sampel kecil), lebar CI mencerminkan ketidakpastian estimasi yang lebih tinggi</li>
                        </ul>
                    </div>
                    
                    <h3>Ringkasan Statistik Deskriptif</h3>
                    <div class="visualization">
                        <img src="summary_stats_20260422_230538.png" alt="Descriptive Statistics Summary">
                        <p class="visualization-title">Gambar 3: Tabel Statistik Deskriptif (Count, Mean, Std Dev, Min, Max)</p>
                    </div>
                </section>
                
                <!-- ANALISIS STATISTIK DETAIL -->
                <section>
                    <h2>🔬 Analisis Statistik Detail</h2>
                    
                    <h3>Kata "DAPAT"</h3>
                    <table>
                        <thead>
                            <tr>
                                <th>Metrik</th>
                                <th>Linguistik</th>
                                <th>Pendidikan</th>
                                <th>Interpretasi</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td><strong>Mean (μ)</strong></td>
                                <td>0.00</td>
                                <td>31.40</td>
                                <td>Rata-rata "dapat" di Pendidikan jauh lebih tinggi (karena teks Inggris vs Indonesia)</td>
                            </tr>
                            <tr>
                                <td><strong>Std Dev (σ)</strong></td>
                                <td>0.00</td>
                                <td>7.61</td>
                                <td>Variasi sedang di Pendidikan (nilai: 19, 26, 37, 37, 38)</td>
                            </tr>
                            <tr>
                                <td><strong>Std Error (SE)</strong></td>
                                <td>0.00</td>
                                <td>3.40</td>
                                <td>Estimasi ketidakpastian rata-rata, n=5 sangat kecil</td>
                            </tr>
                            <tr>
                                <td><strong>Margin of Error</strong></td>
                                <td>0.00</td>
                                <td>6.67</td>
                                <td>MoE cukup besar (±6.67) karena sampel kecil</td>
                            </tr>
                            <tr>
                                <td><strong>CI 95%</strong></td>
                                <td>[0.00, 0.00]</td>
                                <td>[24.73, 38.07]</td>
                                <td>Dengan 95% kepercayaan, rata-rata berada dalam range ini</td>
                            </tr>
                        </tbody>
                    </table>
                    
                    <h3>Kata "BISA"</h3>
                    <table>
                        <thead>
                            <tr>
                                <th>Metrik</th>
                                <th>Linguistik</th>
                                <th>Pendidikan</th>
                                <th>Interpretasi</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td><strong>Mean (μ)</strong></td>
                                <td>0.00</td>
                                <td>4.20</td>
                                <td>Rata-rata "bisa" di Pendidikan jauh lebih rendah dibanding "dapat"</td>
                            </tr>
                            <tr>
                                <td><strong>Std Dev (σ)</strong></td>
                                <td>0.00</td>
                                <td>3.06</td>
                                <td>Variasi tinggi relatif terhadap mean (nilai: 1, 3, 3, 4, 10)</td>
                            </tr>
                            <tr>
                                <td><strong>Std Error (SE)</strong></td>
                                <td>0.00</td>
                                <td>1.37</td>
                                <td>Lebih presisi dibanding "dapat" karena skala lebih kecil</td>
                            </tr>
                            <tr>
                                <td><strong>Margin of Error</strong></td>
                                <td>0.00</td>
                                <td>2.68</td>
                                <td>MoE lebih kecil (±2.68), tapi masih signifikan relatif terhadap mean</td>
                            </tr>
                            <tr>
                                <td><strong>CI 95%</strong></td>
                                <td>[0.00, 0.00]</td>
                                <td>[1.52, 6.88]</td>
                                <td>Range lebar menunjukkan ketidakpastian karena P4 (10) sebagai outlier</td>
                            </tr>
                        </tbody>
                    </table>
                </section>
                
                <!-- INSIGHT DAN INTERPRETASI -->
                <section>
                    <h2>💡 Insights dan Interpretasi</h2>
                    
                    <h3>1. Perbedaan Bahasa (Inggris vs Indonesia)</h3>
                    <div class="insight-box">
                        Perbedaan paling signifikan adalah bahasa teks. Corpus Linguistik berbahasa Inggris (0 kemunculan "dapat"/"bisa"), 
                        sementara Corpus Pendidikan berbahasa Indonesia. Ini bukan perbedaan domain ilmu, tetapi perbedaan bahasa yang fundamental.
                    </div>
                    
                    <h3>2. Distribusi Kata dalam Corpus Pendidikan</h3>
                    <div class="insight-box">
                        <strong>Kata "dapat":</strong> Sangat konsisten (SD: 7.61, CV: 24.2%) - menunjukkan penggunaan formal yang stabil dalam penulisan akademik.
                        <br><br>
                        <strong>Kata "bisa":</strong> Lebih bervariasi (SD: 3.06, CV: 72.9%) - khususnya artikel P4 memiliki frekuensi "bisa" tinggi (10), sementara lainnya rendah (1-4).
                    </div>
                    
                    <h3>3. Korelasi Positif (r = 0.572)</h3>
                    <div class="insight-box">
                        Correlation coefficient 0.572 menunjukkan korelasi positif sedang antara "dapat" dan "bisa". 
                        Artikel dengan frekuensi "dapat" tinggi juga cenderung memiliki frekuensi "bisa" sedikit lebih tinggi, 
                        meskipun hubungannya tidak sangat kuat.
                    </div>
                    
                    <h3>4. Keformalan Bahasa</h3>
                    <div class="insight-box">
                        <strong>"Dapat"</strong> lebih sering digunakan karena lebih formal dan ilmiah (digunakan dalam konteks teknis: "dapat disimpulkan", "dapat diterapkan").
                        <br><br>
                        <strong>"Bisa"</strong> lebih kolokial/semi-formal, jarang dalam teks akademik formal yang ketat.
                    </div>
                </section>
                
                <!-- KETERBATASAN DAN REKOMENDASI -->
                <section>
                    <h2>⚠️ Keterbatasan dan Rekomendasi</h2>
                    
                    <h3>Keterbatasan Analisis Saat Ini</h3>
                    <div class="warning-box">
                        <strong>🔍 Ukuran Sampel (n=5):</strong>
                        <ul>
                            <li>Ukuran sampel sangat kecil (n < 30)</li>
                            <li>Confidence Interval sangat lebar, menunjukkan estimasi kurang presisi</li>
                            <li>Standar Error besar relatif terhadap mean</li>
                            <li>Tidak memenuhi asumsi Central Limit Theorem (n ≥ 30)</li>
                            <li>Generalisasi ke populasi lebih luas tidak dapat diandalkan</li>
                        </ul>
                    </div>
                    
                    <h3>Rekomendasi untuk Analisis Lanjutan</h3>
                    <div class="summary-box">
                        <strong>✅ Saran untuk Peningkatan:</strong>
                        <ol>
                            <li><strong>Ekspansi Corpus:</strong> Tingkatkan ke minimal 30 artikel per bidang ilmu</li>
                            <li><strong>Corpus yang Comparable:</strong> Gunakan corpus dengan bahasa yang sama (baik semua Inggris atau semua Indonesia) untuk perbandingan linguistik yang valid</li>
                            <li><strong>Analisis Konteks:</strong> Analisis konteks penggunaan kata (collocations, semantic roles)</li>
                            <li><strong>Uji Statistik Inferensial:</strong> Gunakan t-test, chi-square, atau ANOVA untuk perbandingan formal antar group</li>
                            <li><strong>Normalisasi:</strong> Standardisasi berdasarkan jumlah total kata (frekuensi per 1000 kata) untuk perbandingan yang fair</li>
                            <li><strong>Analisis Temporal:</strong> Lihat apakah penggunaan berubah seiring waktu atau antar jurnal</li>
                            <li><strong>Analisis Kolokatif:</strong> Identifikasi kata-kata yang sering bersama dengan "dapat" dan "bisa"</li>
                        </ol>
                    </div>
                </section>
                
                <!-- METODOLOGI -->
                <section>
                    <h2>🔧 Metodologi</h2>
                    
                    <h3>Sumber Data</h3>
                    <ul>
                        <li><strong>Corpus A:</strong> PAROLE Journal of Linguistics and Education (Universitas Diponegoro, 2022) - 5 artikel</li>
                        <li><strong>Corpus B:</strong> Jurnal Pendidikan Karakter (Universitas Negeri Yogyakarta, 2022) - 5 artikel</li>
                    </ul>
                    
                    <h3>Prosedur Analisis</h3>
                    <ol>
                        <li>Download PDF artikel dari URL yang disediakan</li>
                        <li>Ekstrak teks menggunakan pdfplumber library</li>
                        <li>Hitung frekuensi kata "dapat" dan "bisa" menggunakan regex (case-insensitive, whole word match)</li>
                        <li>Hitung statistik deskriptif: Mean, SD, SE, Margin of Error (MoE), Confidence Interval (CI)</li>
                        <li>Buat visualisasi menggunakan matplotlib dan seaborn</li>
                    </ol>
                    
                    <h3>Formula Statistik</h3>
                    <ul>
                        <li><strong>Mean:</strong> μ = Σx / n</li>
                        <li><strong>Std Dev:</strong> σ = √(Σ(x-μ)² / n)</li>
                        <li><strong>Std Error:</strong> SE = σ / √n</li>
                        <li><strong>Margin of Error:</strong> MoE = z × SE (z=1.96 untuk 95% CI)</li>
                        <li><strong>Confidence Interval:</strong> [μ - MoE, μ + MoE]</li>
                    </ul>
                    
                    <h3>Tools dan Library</h3>
                    <ul>
                        <li>Python 3.13</li>
                        <li>pdfplumber - untuk ekstraksi teks PDF</li>
                        <li>matplotlib & seaborn - untuk visualisasi</li>
                        <li>regex (re) - untuk pattern matching kata</li>
                    </ul>
                </section>
                
                <!-- KESIMPULAN -->
                <section>
                    <h2>✨ Kesimpulan</h2>
                    
                    <div class="summary-box">
                        <h3>Ringkasan Temuan</h3>
                        <ul>
                            <li>Perbedaan penggunaan "dapat" vs "bisa" antar corpus sangat signifikan, terutama karena perbedaan bahasa dasar</li>
                            <li>Dalam corpus Pendidikan (Inggris), "dapat" digunakan rata-rata ~31 kali per artikel, jauh lebih banyak dari "bisa" (~4 kali)</li>
                            <li>Kata "dapat" lebih formal dan umum dalam teks akademik Indonesia dibanding "bisa"</li>
                            <li>Analisis dengan n=5 bersifat eksploratif; diperlukan ekspansi sampel untuk validitas statistik</li>
                        </ul>
                    </div>
                    
                    <div class="insight-box">
                        <strong>🎯 Implikasi Praktis:</strong>
                        <ul>
                            <li>Untuk penurlis akademik Inggris: Perhatikan bahwa tidak ada ekuivalen langsung "dapat"/"bisa" dalam bahasa Inggris formal</li>
                            <li>Untuk peneliti linguistik: Corpus ini menunjukkan pola penggunaan sinonim dalam konteks akademik spesifik</li>
                            <li>Untuk perancang kurikulum: Pengajaran sinonim harus mempertimbangkan register dan konteks penggunaan</li>
                        </ul>
                    </div>
                </section>
            </div>
            
            <footer>
                <p>Laporan ini dihasilkan oleh Corpus Analysis System pada """ + datetime.now().strftime("%d %B %Y") + """</p>
                <p>Data source: PAROLE Journal (Undip 2022) dan Jurnal Pendidikan Karakter (UNY 2022)</p>
                <p>© 2026 All Rights Reserved</p>
            </footer>
        </div>
    </body>
    </html>
    """
    
    # Save HTML report
    report_path = os.path.join(output_dir, "LAPORAN_ANALISIS_KORPUS.html")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    return report_path


if __name__ == "__main__":
    output_dir = r"d:\coding\tugas corpus\visualisasi"
    os.makedirs(output_dir, exist_ok=True)
    
    print("\n" + "="*70)
    print("MEMBUAT HTML REPORT")
    print("="*70 + "\n")
    
    report_path = generate_html_report(output_dir)
    
    print(f"✅ HTML Report berhasil dibuat!")
    print(f"📄 File: {report_path}")
    print(f"\n{report_path}")
    print("\n" + "="*70 + "\n")
