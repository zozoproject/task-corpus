#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Corpus Visualization Module
Membuat visualisasi hasil analisis korpus linguistik vs pendidikan.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
from datetime import datetime

# Set style untuk visualisasi yang lebih baik
sns.set_theme(style="whitegrid", palette="husl")
plt.rcParams['font.size'] = 10
plt.rcParams['figure.figsize'] = (14, 10)

# ============================================================
# FUNGSI VISUALISASI
# ============================================================

def create_comparison_charts(results_a, counts_a_dapat, counts_a_bisa,
                             results_b, counts_b_dapat, counts_b_bisa,
                             corpus_a_name, corpus_b_name, output_dir):
    """
    Membuat dashboard visualisasi lengkap perbandingan dua korpus.
    """
    
    # Ekstrak data
    ids_a = [r['id'] for r in results_a]
    ids_b = [r['id'] for r in results_b]
    
    # Buat figure dengan subplots
    fig = plt.figure(figsize=(16, 12))
    gs = fig.add_gridspec(3, 3, hspace=0.35, wspace=0.3)
    
    # ========== ROW 1: Perbandingan Rata-rata ==========
    
    # [1,1] Bar chart: Mean 'dapat' antar korpus
    ax1 = fig.add_subplot(gs[0, 0])
    means_dapat = [np.mean(counts_a_dapat), np.mean(counts_b_dapat)]
    corpus_names = ['Linguistik', 'Pendidikan']
    colors_dapat = ['#FF6B6B', '#4ECDC4']
    bars1 = ax1.bar(corpus_names, means_dapat, color=colors_dapat, alpha=0.7, edgecolor='black', linewidth=1.5)
    ax1.set_ylabel('Mean Frekuensi', fontsize=10, fontweight='bold')
    ax1.set_title('Perbandingan Mean Kata "DAPAT"', fontsize=11, fontweight='bold')
    ax1.set_ylim(0, max(means_dapat) * 1.3)
    for i, (bar, val) in enumerate(zip(bars1, means_dapat)):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{val:.2f}', ha='center', va='bottom', fontweight='bold')
    
    # [1,2] Bar chart: Mean 'bisa' antar korpus
    ax2 = fig.add_subplot(gs[0, 1])
    means_bisa = [np.mean(counts_a_bisa), np.mean(counts_b_bisa)]
    colors_bisa = ['#FFE66D', '#95E1D3']
    bars2 = ax2.bar(corpus_names, means_bisa, color=colors_bisa, alpha=0.7, edgecolor='black', linewidth=1.5)
    ax2.set_ylabel('Mean Frekuensi', fontsize=10, fontweight='bold')
    ax2.set_title('Perbandingan Mean Kata "BISA"', fontsize=11, fontweight='bold')
    ax2.set_ylim(0, max(means_bisa) * 1.5 if max(means_bisa) > 0 else 1)
    for i, (bar, val) in enumerate(zip(bars2, means_bisa)):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2, 
                f'{val:.2f}', ha='center', va='bottom', fontweight='bold')
    
    # [1,3] Grouped Bar chart: Perbandingan langsung
    ax3 = fig.add_subplot(gs[0, 2])
    x = np.arange(len(corpus_names))
    width = 0.35
    bars3a = ax3.bar(x - width/2, means_dapat, width, label='dapat', color='#FF6B6B', alpha=0.7, edgecolor='black')
    bars3b = ax3.bar(x + width/2, means_bisa, width, label='bisa', color='#FFE66D', alpha=0.7, edgecolor='black')
    ax3.set_ylabel('Mean Frekuensi', fontsize=10, fontweight='bold')
    ax3.set_title('Perbandingan "dapat" vs "bisa"', fontsize=11, fontweight='bold')
    ax3.set_xticks(x)
    ax3.set_xticklabels(corpus_names)
    ax3.legend()
    ax3.set_ylim(0, max(max(means_dapat), max(means_bisa)) * 1.3)
    
    # ========== ROW 2: Distribusi per Artikel ==========
    
    # [2,1] Line chart: Frekuensi 'dapat' per artikel (Linguistik)
    ax4 = fig.add_subplot(gs[1, 0])
    ax4.plot(ids_a, counts_a_dapat, marker='o', linewidth=2, markersize=8, color='#FF6B6B', label='dapat')
    ax4.axhline(y=np.mean(counts_a_dapat), color='#FF6B6B', linestyle='--', alpha=0.5, label=f'Mean={np.mean(counts_a_dapat):.1f}')
    ax4.set_xlabel('ID Artikel', fontsize=9, fontweight='bold')
    ax4.set_ylabel('Frekuensi', fontsize=9, fontweight='bold')
    ax4.set_title('Linguistik: Frekuensi "dapat"', fontsize=11, fontweight='bold')
    ax4.legend(fontsize=8)
    ax4.grid(True, alpha=0.3)
    
    # [2,2] Line chart: Frekuensi 'dapat' per artikel (Pendidikan)
    ax5 = fig.add_subplot(gs[1, 1])
    ax5.plot(ids_b, counts_b_dapat, marker='s', linewidth=2, markersize=8, color='#4ECDC4', label='dapat')
    ax5.axhline(y=np.mean(counts_b_dapat), color='#4ECDC4', linestyle='--', alpha=0.5, label=f'Mean={np.mean(counts_b_dapat):.1f}')
    ax5.set_xlabel('ID Artikel', fontsize=9, fontweight='bold')
    ax5.set_ylabel('Frekuensi', fontsize=9, fontweight='bold')
    ax5.set_title('Pendidikan: Frekuensi "dapat"', fontsize=11, fontweight='bold')
    ax5.legend(fontsize=8)
    ax5.grid(True, alpha=0.3)
    
    # [2,3] Box plot: Distribusi 'dapat' vs 'bisa' (semua data)
    ax6 = fig.add_subplot(gs[1, 2])
    data_box = [counts_a_dapat + counts_b_dapat, counts_a_bisa + counts_b_bisa]
    bp = ax6.boxplot(data_box, labels=['dapat', 'bisa'], patch_artist=True)
    colors_box = ['#FF6B6B', '#FFE66D']
    for patch, color in zip(bp['boxes'], colors_box):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax6.set_ylabel('Frekuensi', fontsize=9, fontweight='bold')
    ax6.set_title('Distribusi Frekuensi (Semua Data)', fontsize=11, fontweight='bold')
    ax6.grid(True, alpha=0.3, axis='y')
    
    # ========== ROW 3: Statistik Detail ==========
    
    # [3,1] Box plot: 'dapat' per Korpus
    ax7 = fig.add_subplot(gs[2, 0])
    data_dapat = [counts_a_dapat, counts_b_dapat]
    bp2 = ax7.boxplot(data_dapat, labels=['Linguistik', 'Pendidikan'], patch_artist=True)
    for patch, color in zip(bp2['boxes'], ['#FF6B6B', '#4ECDC4']):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax7.set_ylabel('Frekuensi', fontsize=9, fontweight='bold')
    ax7.set_title('Distribusi "dapat" per Korpus', fontsize=11, fontweight='bold')
    ax7.grid(True, alpha=0.3, axis='y')
    
    # [3,2] Box plot: 'bisa' per Korpus
    ax8 = fig.add_subplot(gs[2, 1])
    data_bisa = [counts_a_bisa, counts_b_bisa]
    bp3 = ax8.boxplot(data_bisa, labels=['Linguistik', 'Pendidikan'], patch_artist=True)
    for patch, color in zip(bp3['boxes'], ['#FFE66D', '#95E1D3']):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax8.set_ylabel('Frekuensi', fontsize=9, fontweight='bold')
    ax8.set_title('Distribusi "bisa" per Korpus', fontsize=11, fontweight='bold')
    ax8.grid(True, alpha=0.3, axis='y')
    
    # [3,3] Scatter plot: Hubungan 'dapat' vs 'bisa'
    ax9 = fig.add_subplot(gs[2, 2])
    ax9.scatter(counts_a_dapat + counts_b_dapat, counts_a_bisa + counts_b_bisa, 
               s=100, alpha=0.6, c=['#FF6B6B']*len(counts_a_dapat) + ['#4ECDC4']*len(counts_b_dapat),
               edgecolor='black', linewidth=1)
    ax9.set_xlabel('Frekuensi "dapat"', fontsize=9, fontweight='bold')
    ax9.set_ylabel('Frekuensi "bisa"', fontsize=9, fontweight='bold')
    ax9.set_title('Korelasi "dapat" vs "bisa"', fontsize=11, fontweight='bold')
    ax9.grid(True, alpha=0.3)
    
    # Hitung korelasi
    correlation = np.corrcoef(counts_a_dapat + counts_b_dapat, counts_a_bisa + counts_b_bisa)[0, 1]
    ax9.text(0.05, 0.95, f'Corr: {correlation:.3f}', transform=ax9.transAxes,
            verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    # Judul utama
    fig.suptitle('Dashboard Analisis Korpus: Linguistik vs Pendidikan\nFrekuensi Kata "dapat" & "bisa"',
                 fontsize=14, fontweight='bold', y=0.995)
    
    # Simpan
    output_path = os.path.join(output_dir, f'analisis_grafik_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"\n✅ Grafik dashboard tersimpan: {output_path}")
    
    return output_path


def create_ci_visualization(stats_a, stats_b, corpus_a_name, corpus_b_name, output_dir):
    """
    Membuat visualisasi Confidence Interval untuk perbandingan antar korpus.
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Prepare data
    words = ['dapat', 'bisa']
    
    for idx, word in enumerate(words):
        ax = axes[idx]
        
        # Data dari dua korpus
        ci_a = stats_a[word]['ci']
        mean_a = stats_a[word]['mean']
        
        ci_b = stats_b[word]['ci']
        mean_b = stats_b[word]['mean']
        
        # Y positions
        y_pos = [1, 2]
        corpus_labels = ['Linguistik', 'Pendidikan']
        colors = ['#FF6B6B', '#4ECDC4']
        
        # Plot CI sebagai horizontal error bars
        ci_widths_a = [mean_a - ci_a[0], ci_a[1] - mean_a]
        ci_widths_b = [mean_b - ci_b[0], ci_b[1] - mean_b]
        
        ax.errorbar([mean_a], [y_pos[0]], 
                   xerr=[[ci_widths_a[0]], [ci_widths_a[1]]],
                   fmt='o', markersize=10, capsize=8, capthick=2,
                   color=colors[0], ecolor=colors[0], elinewidth=2, label='Linguistik')
        
        ax.errorbar([mean_b], [y_pos[1]], 
                   xerr=[[ci_widths_b[0]], [ci_widths_b[1]]],
                   fmt='s', markersize=10, capsize=8, capthick=2,
                   color=colors[1], ecolor=colors[1], elinewidth=2, label='Pendidikan')
        
        # Formatting
        ax.set_yticks(y_pos)
        ax.set_yticklabels(corpus_labels)
        ax.set_xlabel('Nilai (95% Confidence Interval)', fontsize=11, fontweight='bold')
        ax.set_title(f'Confidence Interval Kata "{word.upper()}"', fontsize=12, fontweight='bold')
        ax.grid(True, alpha=0.3, axis='x')
        ax.legend(loc='upper right', fontsize=9)
        
        # Tambahkan text dengan nilai
        ax.text(mean_a, y_pos[0] - 0.15, f'{mean_a:.2f}\n[{ci_a[0]:.2f}, {ci_a[1]:.2f}]',
               ha='center', fontsize=8, bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))
        ax.text(mean_b, y_pos[1] - 0.15, f'{mean_b:.2f}\n[{ci_b[0]:.2f}, {ci_b[1]:.2f}]',
               ha='center', fontsize=8, bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))
    
    fig.suptitle('Perbandingan Confidence Interval (95%) Antar Korpus', 
                 fontsize=13, fontweight='bold')
    plt.tight_layout()
    
    # Simpan
    output_path = os.path.join(output_dir, f'ci_comparison_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✅ Grafik CI tersimpan: {output_path}")
    
    return output_path


def create_statistical_summary(results_a, results_b, output_dir):
    """
    Membuat visualisasi tabel statistik yang ringkas.
    """
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.axis('tight')
    ax.axis('off')
    
    # Prepare data untuk tabel
    data_table = [
        ['STATISTIK', 'Linguistik (dapat)', 'Linguistik (bisa)', 'Pendidikan (dapat)', 'Pendidikan (bisa)'],
        ['', '', '', '', ''],  # Spacer
    ]
    
    # Extract values
    dapat_a = [r.get('dapat', 0) for r in results_a]
    bisa_a = [r.get('bisa', 0) for r in results_b]
    dapat_b = [r.get('dapat', 0) for r in results_b]
    bisa_b = [r.get('bisa', 0) for r in results_b]
    
    from statistics import mean, stdev
    
    stats_rows = [
        ['Count', '5', '5', '5', '5'],
        ['Mean', f'{mean(dapat_a):.2f}', f'{mean(bisa_a):.2f}', f'{mean(dapat_b):.2f}', f'{mean(bisa_b):.2f}'],
        ['Std Dev', f'{stdev(dapat_a) if len(dapat_a) > 1 else 0:.2f}', 
         f'{stdev(bisa_a) if len(bisa_a) > 1 else 0:.2f}',
         f'{stdev(dapat_b) if len(dapat_b) > 1 else 0:.2f}',
         f'{stdev(bisa_b) if len(bisa_b) > 1 else 0:.2f}'],
        ['Min', f'{min(dapat_a)}', f'{min(bisa_a)}', f'{min(dapat_b)}', f'{min(bisa_b)}'],
        ['Max', f'{max(dapat_a)}', f'{max(bisa_a)}', f'{max(dapat_b)}', f'{max(bisa_b)}'],
    ]
    
    data_table.extend(stats_rows)
    
    # Create table
    table = ax.table(cellText=data_table, cellLoc='center', loc='center',
                    colWidths=[0.2, 0.2, 0.2, 0.2, 0.2])
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2.5)
    
    # Style header
    for i in range(5):
        table[(0, i)].set_facecolor('#4ECDC4')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    # Style alternate rows
    for i in range(2, len(data_table)):
        for j in range(5):
            if i % 2 == 0:
                table[(i, j)].set_facecolor('#F0F0F0')
            table[(i, j)].set_text_props(weight='bold')
    
    plt.title('Ringkasan Statistik Deskriptif', fontsize=13, fontweight='bold', pad=20)
    
    # Simpan
    output_path = os.path.join(output_dir, f'summary_stats_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"✅ Tabel statistik tersimpan: {output_path}")
    
    return output_path


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def create_combined_visualization_report(results_a, counts_a_dapat, counts_a_bisa,
                                        results_b, counts_b_dapat, counts_b_bisa,
                                        stats_a, stats_b, output_dir):
    """
    Membuat semua visualisasi sekaligus.
    """
    print(f"\n{'='*70}")
    print("MEMBUAT VISUALISASI ANALISIS KORPUS")
    print(f"{'='*70}")
    
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Dashboard utama
    print("\n📊 Membuat dashboard comparison...")
    path1 = create_comparison_charts(results_a, counts_a_dapat, counts_a_bisa,
                                     results_b, counts_b_dapat, counts_b_bisa,
                                     "Linguistik", "Pendidikan", output_dir)
    
    # 2. Confidence Interval visualization
    print("📈 Membuat visualisasi Confidence Interval...")
    path2 = create_ci_visualization(stats_a, stats_b, 
                                    "Linguistik", "Pendidikan", output_dir)
    
    # 3. Statistical summary
    print("📋 Membuat ringkasan statistik...")
    path3 = create_statistical_summary(results_a, results_b, output_dir)
    
    print(f"\n{'='*70}")
    print("✅ SEMUA VISUALISASI BERHASIL DIBUAT!")
    print(f"{'='*70}")
    
    return {
        'dashboard': path1,
        'ci_chart': path2,
        'summary': path3
    }
