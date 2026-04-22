#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Visualization Only Script
Script untuk membuat visualisasi dari data yang sudah diunduh dan disimpan.
"""

import os
from corpus_visualization import create_combined_visualization_report

# Data dari analisis sebelumnya
RESULTS_A = [
    {"id": "L1", "title": "A corpus linguistic study...", "dapat": 0, "bisa": 0, "total_words": 9519},
    {"id": "L2", "title": "Augmentative and Alternative...", "dapat": 0, "bisa": 0, "total_words": 4571},
    {"id": "L3", "title": "Intransitive-based...", "dapat": 0, "bisa": 0, "total_words": 4654},
    {"id": "L4", "title": "The Linguistic Landscape...", "dapat": 0, "bisa": 0, "total_words": 5198},
    {"id": "L5", "title": "The Role of...", "dapat": 0, "bisa": 0, "total_words": 7266},
]

COUNTS_A_DAPAT = [0, 0, 0, 0, 0]
COUNTS_A_BISA = [0, 0, 0, 0, 0]

RESULTS_B = [
    {"id": "P1", "title": "Tinjauan Perspektif...", "dapat": 37, "bisa": 1, "total_words": 5996},
    {"id": "P2", "title": "Analisis Pendidikan...", "dapat": 38, "bisa": 3, "total_words": 5365},
    {"id": "P3", "title": "Nilai-Nilai Karakter...", "dapat": 19, "bisa": 3, "total_words": 4564},
    {"id": "P4", "title": "Implementasi Pendidikan...", "dapat": 26, "bisa": 10, "total_words": 5074},
    {"id": "P5", "title": "Internalisasi Sikap...", "dapat": 37, "bisa": 4, "total_words": 4568},
]

COUNTS_B_DAPAT = [37, 38, 19, 26, 37]
COUNTS_B_BISA = [1, 3, 3, 10, 4]

# Stats A
STATS_A = {
    "dapat": {
        "values": COUNTS_A_DAPAT,
        "mean": 0.00,
        "sd": 0.00,
        "se": 0.00,
        "moe": 0.00,
        "ci": (0.00, 0.00),
    },
    "bisa": {
        "values": COUNTS_A_BISA,
        "mean": 0.00,
        "sd": 0.00,
        "se": 0.00,
        "moe": 0.00,
        "ci": (0.00, 0.00),
    }
}

# Stats B
STATS_B = {
    "dapat": {
        "values": COUNTS_B_DAPAT,
        "mean": 31.40,
        "sd": 7.61,
        "se": 3.40,
        "moe": 6.67,
        "ci": (24.73, 38.07),
    },
    "bisa": {
        "values": COUNTS_B_BISA,
        "mean": 4.20,
        "sd": 3.06,
        "se": 1.37,
        "moe": 2.68,
        "ci": (1.52, 6.88),
    }
}

if __name__ == "__main__":
    print("\n" + "="*70)
    print("MEMBUAT VISUALISASI ANALISIS KORPUS")
    print("="*70 + "\n")
    
    output_dir = r"d:\coding\tugas corpus\visualisasi"
    
    # Buat folder jika belum ada
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate visualisasi
    viz_paths = create_combined_visualization_report(
        RESULTS_A, COUNTS_A_DAPAT, COUNTS_A_BISA,
        RESULTS_B, COUNTS_B_DAPAT, COUNTS_B_BISA,
        STATS_A, STATS_B,
        output_dir
    )
    
    print("\n" + "="*70)
    print("✅ VISUALISASI BERHASIL DIBUAT!")
    print("="*70)
    print(f"\n📊 File yang dihasilkan:")
    print(f"  1. Dashboard: {viz_paths['dashboard']}")
    print(f"  2. CI Chart: {viz_paths['ci_chart']}")
    print(f"  3. Summary: {viz_paths['summary']}")
    print("\n" + "="*70 + "\n")
