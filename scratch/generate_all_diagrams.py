import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import shutil

# Color palette: Institutional Navy, Teal, Slate, Amber, Soft Blue
NAVY = '#1E3A8A'
TEAL = '#0D9488'
SLATE = '#334155'
LIGHT_BG = '#F8FAFC'
BOX_BG_BLUE = '#EFF6FF'
BOX_BORDER_BLUE = '#3B82F6'
BOX_BG_TEAL = '#F0FDFA'
BOX_BORDER_TEAL = '#14B8A6'
BOX_BG_AMBER = '#FFFBEB'
BOX_BORDER_AMBER = '#F59E0B'
BOX_BG_SLATE = '#F1F5F9'
BOX_BORDER_SLATE = '#64748B'
WHITE = '#FFFFFF'
GREEN = '#16A34A'
BOX_BG_GREEN = '#F0FDF4'
BOX_BORDER_GREEN = '#22C55E'

def draw_box(ax, x, y, w, h, title, lines=None, bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=10, text_size=8.5, radius=0.015):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.01,rounding_size={radius}",
                                facecolor=bg_color, edgecolor=border_color, linewidth=1.5, zorder=2)
    ax.add_patch(box)
    
    t_y = y + h - 0.03
    if lines:
        ax.text(x + w/2, t_y, title, ha='center', va='top', fontsize=title_size, fontweight='bold', color=title_color, zorder=3)
        curr_y = t_y - 0.035
        for line in lines:
            ax.text(x + 0.02, curr_y, line, ha='left', va='top', fontsize=text_size, color=SLATE, zorder=3)
            curr_y -= 0.028
    else:
        ax.text(x + w/2, y + h/2, title, ha='center', va='center', fontsize=title_size, fontweight='bold', color=title_color, zorder=3)

def draw_arrow(ax, x1, y1, x2, y2, color=SLATE, lw=1.5, label=''):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(facecolor=color, edgecolor=color, arrowstyle="-|>", lw=lw, mutation_scale=12),
                zorder=4)
    if label:
        mx, my = (x1 + x2)/2, (y1 + y2)/2
        ax.text(mx, my + 0.015, label, ha='center', va='bottom', fontsize=8, color=color, fontweight='bold',
                bbox=dict(boxstyle="square,pad=0.2", facecolor=WHITE, edgecolor="none", alpha=0.8), zorder=5)

out_dirs = ['docs/tesis/assets/diagrams', 'docs/tesis/assets/figures']
for d in out_dirs:
    os.makedirs(d, exist_ok=True)

# -------------------------------------------------------------
# 1. DIAGRAM 01: KERANGKA PEMIKIRAN PENELITIAN
# -------------------------------------------------------------
def make_diag_01():
    fig, ax = plt.subplots(figsize=(12, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "KERANGKA PEMIKIRAN PENELITIAN SISTEM INFORMASI ENTERPRISE", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Efisiensi Tata Kelola Administrasi SMA Negeri 1 Bunut Berbasis DSRM dan TOGAF ADM", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # Level 1: Identifikasi Masalah
    draw_box(ax, 0.05, 0.76, 0.90, 0.14, "1. IDENTIFIKASI MASALAH & GEJALA EMPIRIS (BASELINE AS-IS)",
             ["• Fragmentasi dan silo data administratif antar unit (Kurikulum, Kesiswaan, Tata Usaha, BK).",
              "• Pencatatan dan rekap manual kehadiran siswa (11.000+ data per semester) memicu keterlambatan pelaporan.",
              "• Disparitas pencatatan poin pelanggaran & prestasi siswa serta lambatnya disposisi surat manual."],
             bg_color=BOX_BG_AMBER, border_color=BOX_BORDER_AMBER, title_color='#B45309')

    # Level 2: Landasan Teori & Metodologi
    draw_box(ax, 0.05, 0.54, 0.43, 0.17, "2A. METODOLOGI PENELITIAN",
             ["• Design Science Research Methodology (DSRM):",
              "  6 Tahapan (Peffers et al., 2007).",
              "• TOGAF ADM 9.2 (Iterasi Fase A s/d G):",
              "  Architecture Vision, Business, Data, App, Tech.",
              "• Business Process Modeling (BPMN 2.0 To-Be)."],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY)

    draw_box(ax, 0.52, 0.54, 0.43, 0.17, "2B. LANDASAN TEORITIS ENTERPRISE",
             ["• Enterprise Architecture (4 Domain Integrasi).",
              "• Role-Based Access Control (RBAC 6 Aktor).",
              "• Single Source of Truth & Database Normalization (3NF).",
              "• Optimistic Concurrency Control (Version Locking).",
              "• Fail-Closed Security Policy (Redis Token Revocation)."],
             bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL)

    # Level 3: Perancangan & Implementasi Artefak
    draw_box(ax, 0.05, 0.32, 0.90, 0.17, "3. PERANCANGAN & IMPLEMENTASI ARTEFAK SISTEM (DSRM PHASE 3 & TOGAF B-D)",
             ["• Backend: Django 5.x & Django Ninja REST API, Granian High-Performance ASGI Engine, 49 Business Endpoints.",
              "• Frontend: React 18 TypeScript Single Page Application (SPA), Atomic Design Pattern, TanStack Query v5.",
              "• Database & Cache: PostgreSQL 17 (18 Domain Tables, Referential Integrity), Redis 7 (In-Memory Blacklist & Cache).",
              "• Layanan Modul: Otentikasi Terpadu, Presensi Massal Siswa/Guru, Kesiswaan & BK, Persuratan & Disposisi, Laporan."],
             bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=NAVY)

    # Level 4: Evaluasi & Hasil
    draw_box(ax, 0.05, 0.12, 0.43, 0.15, "4A. METODE EVALUASI (DSRM PHASE 5)",
             ["• Black Box Testing (49 Endpoints, 18 Screens).",
              "• User Acceptance Testing (UAT Likert Scale 6 Roles).",
              "• System Usability Scale (SUS 10 Pertanyaan).",
              "• Uji Efisiensi Waktu (Paired t-test / Wilcoxon).",
              "• Uji Integritas & Konsistensi Data Lintas Modul."],
             bg_color=BOX_BG_GREEN, border_color=BOX_BORDER_GREEN, title_color=GREEN)

    draw_box(ax, 0.52, 0.12, 0.43, 0.15, "4B. LUARAN & DAMPAK STRATEGIS",
             ["• Terwujudnya Sistem Informasi Enterprise Terintegrasi.",
              "• Peniadaan Duplikasi Pencatatan & Redundansi Data.",
              "• Reduksi Waktu Proses Administrasi Sekolah > 50%.",
              "• Akuntabilitas, Transparansi, & Single Source of Truth.",
              "• Publikasi Ilmiah & Kontribusi Bidang Rekayasa SIE."],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY)

    # Arrows
    draw_arrow(ax, 0.50, 0.76, 0.50, 0.71)
    draw_arrow(ax, 0.27, 0.54, 0.27, 0.49)
    draw_arrow(ax, 0.73, 0.54, 0.73, 0.49)
    draw_arrow(ax, 0.27, 0.32, 0.27, 0.27)
    draw_arrow(ax, 0.73, 0.32, 0.73, 0.27)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_01_kerangka_pemikiran.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_01_kerangka_pemikiran.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 2. DIAGRAM 02: HUBUNGAN DSRM DAN TOGAF ADM
# -------------------------------------------------------------
def make_diag_02():
    fig, ax = plt.subplots(figsize=(11, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "PEMETAAN INTEGRASI DSRM DAN TOGAF ADM", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Penyelarasan Tahapan Ilmiah DSRM dengan Siklus Arsitektur TOGAF 9.2 ADM", ha='center', fontsize=9.5, style='italic', color=SLATE)

    dsrm_steps = [
        ("DSRM-1: Problem Identification & Motivation", ["• Identifikasi kelemahan tata kelola as-is", "• Analisis keterlambatan rekap & silo data"]),
        ("DSRM-2: Define Objectives of a Solution", ["• Menetapkan sasaran efisiensi administrasi", "• Spesifikasi kebutuhan fungsional 6 aktor"]),
        ("DSRM-3: Design and Development", ["• Perancangan 4 domain arsitektur enterprise", "• Implementasi Django Ninja & React SPA"]),
        ("DSRM-4: Demonstration", ["• Deployment pada server lokal SMAN 1 Bunut", "• Simulasi operasional presensi, kesiswaan, persuratan"]),
        ("DSRM-5: Evaluation", ["• Black Box, UAT, SUS, Efisiensi Waktu", "• Verifikasi konsistensi data & audit trail"]),
        ("DSRM-6: Communication", ["• Penulisan naskah tesis & jurnal ilmiah", "• Presentasi dan sosialisasi ke pimpinan sekolah"])
    ]

    togaf_phases = [
        ("Preliminary Phase & Phase A: Architecture Vision", ["• Menentukan ruang lingkup organisasi & stakeholder", "• Pemetaan visi arsitektur enterprise sekolah"]),
        ("Requirements Management & Phase A", ["• Matriks penelusuran kebutuhan bisnis & kepatuhan", "• Penentuan kapabilitas arsitektur to-be"]),
        ("Phase B, C, D: Business, Data, App, Tech Architecture", ["• Pemodelan proses BPMN To-Be (Bisnis)", "• Skema relasional 18 tabel 3NF (Data)", "• Komponen UI React & API Ninja (App/Tech)"]),
        ("Phase E & F: Opportunities & Solutions, Migration Plan", ["• Transisi arsitektur & implementasi bertahap", "• Migrasi data master siswa, rombel, guru"]),
        ("Phase G: Implementation Governance", ["• Pengawasan kesesuaian implementasi terhadap desain", "• Verifikasi keamanan, RBAC, dan integritas data"]),
        ("Phase H: Architecture Change Management & Dissemination", ["• Dokumentasi baseline sistem dan tata kelola", "• Transfer knowledge & rekomendasi pengembangan"])
    ]

    y_start = 0.84
    h_box = 0.10
    gap = 0.03

    for i in range(6):
        y = y_start - i * (h_box + gap)
        # Left box: DSRM
        draw_box(ax, 0.04, y, 0.42, h_box, dsrm_steps[i][0], dsrm_steps[i][1],
                 bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=9, text_size=7.5)
        # Right box: TOGAF
        draw_box(ax, 0.54, y, 0.42, h_box, togaf_phases[i][0], togaf_phases[i][1],
                 bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=9, text_size=7.5)
        # Connecting bidirectional/alignment arrow
        draw_arrow(ax, 0.46, y + h_box/2, 0.54, y + h_box/2, color=SLATE, lw=1.2)
        draw_arrow(ax, 0.54, y + h_box/2, 0.46, y + h_box/2, color=SLATE, lw=1.2)
        # Step label in middle
        ax.text(0.50, y + h_box/2 + 0.015, f"Fase {i+1}", ha='center', va='bottom', fontsize=7.5, fontweight='bold', color=SLATE)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_02_dsrm_togaf_adm.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_02_dsrm_togaf_adm.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 3. DIAGRAM 03: MODEL KONSEPTUAL PENELITIAN
# -------------------------------------------------------------
def make_diag_03():
    fig, ax = plt.subplots(figsize=(11, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "MODEL KONSEPTUAL SISTEM INFORMASI ENTERPRISE SEKOLAH", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Interaksi Input, Proses Enterprise Terintegrasi, Kontrol Tata Kelola, dan Output Strategis", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # Top Control: Governance & Security
    draw_box(ax, 0.22, 0.77, 0.56, 0.12, "TATA KELOLA & PENGENDALIAN ARSITEKTUR (CONTROLS)",
             ["• Role-Based Access Control (RBAC 6 Aktor) & Deny-by-Default Policy",
              "• Optimistic Concurrency Control (Version Locking) & Audit Logging",
              "• Fail-Closed Security Policy (Redis JWT Revocation & Rate Limiting)"],
             bg_color=BOX_BG_AMBER, border_color=BOX_BORDER_AMBER, title_color='#B45309', title_size=9.5, text_size=8)

    # Left: Inputs
    draw_box(ax, 0.03, 0.38, 0.24, 0.34, "DATA MASUKAN (INPUTS)",
             ["• Data Master Siswa (533)",
              "• Data Master Pegawai/GTK (50)",
              "• Data Rombongan Belajar (51)",
              "• Kalender Akademik & Jam",
              "• Input Presensi Harian Guru",
              "• Catatan Kejadian Pelanggaran",
              "• Pengajuan Dokumen Surat",
              "• Catatan Konseling Siswa BK"],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=9.5, text_size=8)

    # Center: Core Engine
    draw_box(ax, 0.32, 0.34, 0.36, 0.38, "CORE ENTERPRISE ENGINE (PROCESS)",
             ["• MODUL PRESENSI TERPADU",
              "  Pencatatan massal atomik, agregasi otomatis,",
              "  kalkulasi persentase kehadiran per rombel.",
              "• MODUL KESISWAAN & BK",
              "  Poin pelanggaran kumulatif, threshold alert,",
              "  registrasi prestasi, riwayat konseling terpadu.",
              "• MODUL PERSURATAN & DISPOSISI",
              "  Verifikasi berkas, persetujuan digital Kepsek,",
              "  penomoran otomatis, ekspor dokumen resmi.",
              "• MODUL PELAPORAN EKSEKUTIF",
              "  Dashboard real-time, ekspor rekap PDF/XLSX."],
             bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=9.5, text_size=7.8)

    # Right: Outputs
    draw_box(ax, 0.73, 0.38, 0.24, 0.34, "KELUARAN (OUTPUTS)",
             ["• Single Source of Truth Data",
              "• Rekap Presensi Real-Time",
              "• Dashboard Eksekutif Kepsek",
              "• Kartu Kendali Kedisiplinan Siswa",
              "• Surat Resmi Terverifikasi",
              "• Laporan Mutasi & Kesiswaan",
              "• Audit Trail Aktivitas Pengguna",
              "• Arsip Digital Terproteksi"],
             bg_color=BOX_BG_GREEN, border_color=BOX_BORDER_GREEN, title_color=GREEN, title_size=9.5, text_size=8)

    # Bottom: Outcomes
    draw_box(ax, 0.15, 0.12, 0.70, 0.14, "DAMPAK & MANFAAT STRATEGIS (OUTCOMES)",
             ["• Efisiensi Operasional: Reduksi durasi pengerjaan administrasi sekolah hingga > 50%.",
              "• Akuntabilitas & Transparansi: Rekam jejak seluruh mutasi data terdokumentasi secara permanen.",
              "• Peniadaan Redundansi: Integrasi lintas unit menghilangkan pencatatan berulang pada buku manual."],
             bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=NAVY, title_size=9.5, text_size=8)

    # Arrows
    draw_arrow(ax, 0.27, 0.55, 0.32, 0.55)
    draw_arrow(ax, 0.68, 0.55, 0.73, 0.55)
    draw_arrow(ax, 0.50, 0.77, 0.50, 0.72)
    draw_arrow(ax, 0.50, 0.34, 0.50, 0.26)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_03_model_konseptual.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_03_model_konseptual.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 4. DIAGRAM 04: ENTERPRISE ARCHITECTURE EMPAT DOMAIN
# -------------------------------------------------------------
def make_diag_04():
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "ARSITEKTUR ENTERPRISE EMPAT DOMAIN (TOGAF 9.2)", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Keterpaduan Domain Bisnis, Data, Aplikasi, dan Teknologi pada SMA Negeri 1 Bunut", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # 1. Business Architecture
    draw_box(ax, 0.05, 0.73, 0.90, 0.17, "1. ARSITEKTUR BISNIS (BUSINESS ARCHITECTURE)",
             ["• Peran Aktor (6): Admin Sistem, Kepala Sekolah, Kurikulum, Kesiswaan, Wali Kelas/Guru, Tata Usaha.",
              "• Layanan Bisnis: Manajemen Master Data, Presensi Harian Siswa & Guru, Tata Tertib & Bimbingan Konseling,",
              "  Pelayanan Persuratan & Disposisi Digital, Pelaporan Eksekutif, Manajemen Akun Terpusat.",
              "• Alur Proses: Standarisasi alur kerja digital (BPMN To-Be) menggantikan 7 buku administrasi fisik konvensional."],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=10, text_size=8)

    # 2. Data Architecture
    draw_box(ax, 0.05, 0.51, 0.90, 0.17, "2. ARSITEKTUR DATA (DATA ARCHITECTURE)",
             ["• Entitas Basis Data: 18 Domain Tables (users, roles, permissions, students, classes, attendances, violations, letters, audit_logs).",
              "• Model Relasional: Normalisasi Bentuk Ketiga (3NF), Enforced Foreign Keys, Unique Constraints pada NISN & NIP.",
              "• Integritas & Keamanan Data: Single Source of Truth, Optimistic Concurrency Control, Private Encrypted Media Root."],
             bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=10, text_size=8)

    # 3. Application Architecture
    draw_box(ax, 0.05, 0.29, 0.90, 0.17, "3. ARSITEKTUR APLIKASI (APPLICATION ARCHITECTURE)",
             ["• Frontend SPA: React 18, TypeScript, Tailwind CSS, Shadcn/UI, Atomic Design Pattern (Atoms, Molecules, Organisms).",
              "• State Management & Network: TanStack Query v5, Axios HTTP Client with JWT Interceptors, Client-side Zod Validation.",
              "• Backend Framework: Modular Monolith Django 5.x, Django Ninja REST API Router, Pydantic Schema Validation (49 Endpoints)."],
             bg_color=BOX_BG_AMBER, border_color=BOX_BORDER_AMBER, title_color='#B45309', title_size=10, text_size=8)

    # 4. Technology Architecture
    draw_box(ax, 0.05, 0.07, 0.90, 0.17, "4. ARSITEKTUR TEKNOLOGI (TECHNOLOGY ARCHITECTURE)",
             ["• Server Eksekusi: Granian High-Performance ASGI Engine (Multi-worker, HTTP/1.1 & HTTP/2 Support).",
              "• Basis Data Utama: PostgreSQL 17 Relational Database Management System (Port 5432, UTF-8, ACID Enforced).",
              "• In-Memory Cache: Redis 7 Engine (Port 6379, Session Blacklist, Rate Limiting, Fail-Closed Security Policy).",
              "• Platform Deployment: Windows Server 2022 / Ubuntu Linux LTS, Local Area Network (LAN) SMA Negeri 1 Bunut."],
             bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=NAVY, title_size=10, text_size=8)

    # Connectors
    draw_arrow(ax, 0.5, 0.73, 0.5, 0.68)
    draw_arrow(ax, 0.5, 0.51, 0.5, 0.46)
    draw_arrow(ax, 0.5, 0.29, 0.5, 0.24)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_04_ea_empat_domain.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_04_ea_empat_domain.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 5. DIAGRAM 05: FLOWCHART TAHAPAN PENELITIAN DSRM
# -------------------------------------------------------------
def make_diag_05():
    fig, ax = plt.subplots(figsize=(10, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.97, "FLOWCHART TAHAPAN PENELITIAN BERBASIS DSRM", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.94, "Alur Metodologis 6 Tahap Design Science Research Methodology (Peffers et al., 2007)", ha='center', fontsize=9.5, style='italic', color=SLATE)

    steps = [
        ("Mulai: Observasi & Wawancara Awal", 0.86, BOX_BG_SLATE, BOX_BORDER_SLATE, SLATE),
        ("Tahap 1: Problem Identification & Motivation\n(Analisis Masalah Fragmentasi & Buku Administrasi Manual)", 0.73, BOX_BG_AMBER, BOX_BORDER_AMBER, '#B45309'),
        ("Tahap 2: Define Objectives of a Solution\n(Perumusan Target Efisiensi & Spesifikasi Kebutuhan 6 Aktor)", 0.59, BOX_BG_BLUE, BOX_BORDER_BLUE, NAVY),
        ("Tahap 3: Design and Development\n(Pemodelan 4 Domain EA, Django Ninja API & React TypeScript SPA)", 0.45, BOX_BG_TEAL, BOX_BORDER_TEAL, TEAL),
        ("Tahap 4: Demonstration\n(Demonstrasi Operasional Sistem pada Lingkungan Uji SMAN 1 Bunut)", 0.31, BOX_BG_BLUE, BOX_BORDER_BLUE, NAVY),
        ("Tahap 5: Evaluation\n(Black Box, UAT Likert, SUS, Uji Paired t-test Efisiensi, Uji Konsistensi)", 0.17, BOX_BG_GREEN, BOX_BORDER_GREEN, GREEN),
        ("Tahap 6: Communication & Selesai\n(Penulisan Tesis, Publikasi Jurnal, dan Laporan Hasil)", 0.04, BOX_BG_SLATE, BOX_BORDER_SLATE, SLATE)
    ]

    for title, y, bg, border, tc in steps:
        h = 0.08
        draw_box(ax, 0.18, y, 0.64, h, title, bg_color=bg, border_color=border, title_color=tc, title_size=9, radius=0.012)

    # Normal down arrows
    for i in range(len(steps)-1):
        draw_arrow(ax, 0.50, steps[i][1], 0.50, steps[i+1][1] + 0.08)

    # Iteration feedback arrow from Evaluation (Tahap 5) back to Design (Tahap 3) if needed
    # Draw curved arrow on right side
    ax.annotate('', xy=(0.82, 0.49), xytext=(0.82, 0.21),
                arrowprops=dict(arrowstyle="-|>", color='#EF4444', lw=1.5, connectionstyle="arc3,rad=-0.4"), zorder=5)
    ax.text(0.92, 0.35, "Iterasi Perbaikan\n(Jika kriteria evaluasi\nbelum tercapai)", ha='center', va='center',
            fontsize=7.5, color='#EF4444', fontweight='bold',
            bbox=dict(boxstyle="round,pad=0.2", facecolor='#FEF2F2', edgecolor='#EF4444', lw=1))

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_05_flowchart_dsrm.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_05_flowchart_dsrm.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 6. DIAGRAM 06: STAKEHOLDER MAP
# -------------------------------------------------------------
def make_diag_06():
    fig, ax = plt.subplots(figsize=(10, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "STAKEHOLDER POWER / INTEREST GRID SMA NEGERI 1 BUNUT", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Klasifikasi Pemangku Kepentingan Berdasarkan Tingkat Pengaruh dan Kepentingan", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # 4 Quadrants
    # Top-Left: High Power, Low Interest (Keep Satisfied)
    draw_box(ax, 0.08, 0.52, 0.40, 0.38, "KEEP SATISFIED\n(Tinggi Pengaruh, Rendah Keterlibatan Langsung)",
             ["• Dinas Pendidikan Provinsi Riau",
              "• Komite Sekolah",
              "• Pengawas Sekolah Pembina",
              "",
              "Strategi:",
              "Penyampaian laporan berkala kepatuhan",
              "dan akuntabilitas tata kelola sekolah."],
             bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=SLATE, title_size=9, text_size=8)

    # Top-Right: High Power, High Interest (Manage Closely)
    draw_box(ax, 0.52, 0.52, 0.40, 0.38, "MANAGE CLOSELY\n(Tinggi Pengaruh, Tinggi Kepentingan - Key Players)",
             ["• Kepala Sekolah SMAN 1 Bunut",
              "• Wakil Kepala Sekolah (Kurikulum)",
              "• Wakil Kepala Sekolah (Kesiswaan)",
              "• Kepala Tata Usaha",
              "",
              "Strategi:",
              "Keterlibatan aktif dalam validasi arsitektur,",
              "approval workflow, dan pengujian UAT."],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=9, text_size=8)

    # Bottom-Left: Low Power, Low Interest (Monitor)
    draw_box(ax, 0.08, 0.10, 0.40, 0.38, "MONITOR\n(Rendah Pengaruh, Rendah Kepentingan Langsung)",
             ["• Vendor Penyedia Infrastruktur Jaringan",
              "• Komunitas Alumni",
              "• Masyarakat Sekitar Sekolah",
              "",
              "Strategi:",
              "Pemantauan pasif dan pemeliharaan",
              "hubungan eksternal secara berkala."],
             bg_color='#F9FAFB', border_color='#D1D5DB', title_color='#6B7280', title_size=9, text_size=8)

    # Bottom-Right: Low Power, High Interest (Keep Informed)
    draw_box(ax, 0.52, 0.10, 0.40, 0.38, "KEEP INFORMED\n(Rendah Pengaruh Wewenang, Tinggi Kepentingan Operasional)",
             ["• Guru Kelas & Wali Kelas (50 GTK)",
              "• Guru Bimbingan Konseling (BK)",
              "• Staf Administrasi Tata Usaha",
              "• Siswa (533) dan Orang Tua / Wali Siswa",
              "",
              "Strategi:",
              "Pelatihan operasional, kemudahan UI/UX,",
              "sosialisasi SOP sistem presensi & persuratan."],
             bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=9, text_size=8)

    # Axis Labels
    ax.text(0.04, 0.70, "PENGARUH (POWER) TINGGI", rotation=90, va='center', ha='center', fontsize=9, fontweight='bold', color=NAVY)
    ax.text(0.04, 0.30, "PENGARUH (POWER) RENDAH", rotation=90, va='center', ha='center', fontsize=9, fontweight='bold', color=SLATE)
    ax.text(0.28, 0.05, "KEPENTINGAN (INTEREST) RENDAH", va='center', ha='center', fontsize=9, fontweight='bold', color=SLATE)
    ax.text(0.72, 0.05, "KEPENTINGAN (INTEREST) TINGGI", va='center', ha='center', fontsize=9, fontweight='bold', color=NAVY)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_06_stakeholder_map.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_06_stakeholder_map.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 7. DIAGRAM 07: USE CASE DIAGRAM SISTEM
# -------------------------------------------------------------
def make_diag_07():
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "USE CASE DIAGRAM SISTEM INFORMASI ENTERPRISE", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Interaksi Aktor Pengguna Terhadap 7 Modul Layanan Bisnis Utama", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # Left: Actors
    actors_left = [
        ("Admin Sistem", 0.76),
        ("Kepala Sekolah", 0.53),
        ("Wali Kelas / Guru", 0.30)
    ]
    actors_right = [
        ("Kesiswaan & BK", 0.76),
        ("Staf Tata Usaha", 0.53),
        ("Pengguna Umum", 0.30)
    ]

    for name, y in actors_left:
        draw_box(ax, 0.02, y, 0.18, 0.12, f"«actor»\n{name}", bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=NAVY, title_size=9)
    for name, y in actors_right:
        draw_box(ax, 0.80, y, 0.18, 0.12, f"«actor»\n{name}", bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=NAVY, title_size=9)

    # Center: System Boundary
    box_sys = patches.FancyBboxPatch((0.23, 0.10), 0.54, 0.80, boxstyle="round,pad=0.01,rounding_size=0.015",
                                    facecolor=WHITE, edgecolor=BOX_BORDER_BLUE, linewidth=2, zorder=1)
    ax.add_patch(box_sys)
    ax.text(0.50, 0.88, "Batasan Sistem SIE SMAN 1 Bunut", ha='center', fontsize=10, fontweight='bold', color=NAVY)

    # Use Cases (Ellipses / Rounded Boxes)
    use_cases = [
        ("UC-01: Otentikasi & Kelola Profil (JWT)", 0.80, [0, 1, 2, 3, 4, 5]),
        ("UC-02: Manajemen Master Siswa, GTK, Rombel", 0.70, [0]),
        ("UC-03: Pencatatan Presensi Massal Siswa", 0.60, [2]),
        ("UC-04: Pencatatan Kasus & Konseling BK", 0.50, [2, 3]),
        ("UC-05: Pengajuan & Verifikasi Persuratan", 0.40, [4, 5]),
        ("UC-06: Persetujuan Digital Surat (Approval)", 0.30, [1]),
        ("UC-07: Monitoring Dashboard & Laporan Terpadu", 0.20, [0, 1, 3, 4]),
        ("UC-08: Audit Log Transaksi & Keamanan", 0.12, [0])
    ]

    for uc_title, uc_y, actor_indices in use_cases:
        draw_box(ax, 0.26, uc_y, 0.48, 0.07, uc_title, bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=8.5, radius=0.02)

    # Connect some major actors to use cases
    # Admin to UC-02, UC-08
    draw_arrow(ax, 0.20, 0.80, 0.26, 0.735, color=SLATE, lw=1)
    draw_arrow(ax, 0.20, 0.77, 0.26, 0.155, color=SLATE, lw=1)
    # Kepsek to UC-06, UC-07
    draw_arrow(ax, 0.20, 0.58, 0.26, 0.335, color=SLATE, lw=1)
    draw_arrow(ax, 0.20, 0.55, 0.26, 0.235, color=SLATE, lw=1)
    # Guru to UC-03, UC-04
    draw_arrow(ax, 0.20, 0.36, 0.26, 0.635, color=SLATE, lw=1)
    # Kesiswaan/BK to UC-04, UC-07
    draw_arrow(ax, 0.80, 0.80, 0.74, 0.535, color=SLATE, lw=1)
    # TU to UC-05, UC-07
    draw_arrow(ax, 0.80, 0.58, 0.74, 0.435, color=SLATE, lw=1)
    # General to UC-01
    draw_arrow(ax, 0.80, 0.36, 0.74, 0.835, color=SLATE, lw=1)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_07_use_case_sistem.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_07_use_case_sistem.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 8. DIAGRAM 08: BPMN TO-BE ABSENSI
# -------------------------------------------------------------
def make_diag_08():
    fig, ax = plt.subplots(figsize=(11, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "BPMN 2.0 TO-BE: PROSES BISNIS PRESENSI KELAS MASSAL", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Alur Transaksi Atomik Pencatatan Kehadiran Siswa dan Agregasi Real-time", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # 3 Swimlanes
    # Lane 1: Guru / Wali Kelas (0.65 to 0.89)
    # Lane 2: Sistem Enterprise (0.35 to 0.65)
    # Lane 3: Kepala Sekolah (0.08 to 0.35)
    ax.axhspan(0.65, 0.89, facecolor='#F8FAFC', edgecolor=SLATE, lw=1.2)
    ax.axhspan(0.38, 0.65, facecolor='#F0FDFA', edgecolor=SLATE, lw=1.2)
    ax.axhspan(0.11, 0.38, facecolor='#EFF6FF', edgecolor=SLATE, lw=1.2)

    ax.text(0.02, 0.77, "GURU /\nWALI KELAS", rotation=90, va='center', ha='center', fontsize=9, fontweight='bold', color=NAVY)
    ax.text(0.02, 0.51, "SISTEM ENTERPRISE\n(DJANGO NINJA)", rotation=90, va='center', ha='center', fontsize=9, fontweight='bold', color=TEAL)
    ax.text(0.02, 0.24, "KEPALA SEKOLAH", rotation=90, va='center', ha='center', fontsize=9, fontweight='bold', color=NAVY)

    # Tasks in Lane 1
    draw_box(ax, 0.06, 0.71, 0.14, 0.12, "Mulai:\nPilih Rombel & Tgl", bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=8)
    draw_box(ax, 0.40, 0.71, 0.16, 0.12, "Input Presensi Massal\n(H/S/I/A & Catatan)", bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=8)
    draw_box(ax, 0.60, 0.71, 0.14, 0.12, "Kirim Transaksi\n(Submit Form)", bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=8)

    # Tasks in Lane 2
    draw_box(ax, 0.23, 0.45, 0.14, 0.12, "Muat Roster Siswa\n(Redis Cache)", bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=8)
    draw_box(ax, 0.60, 0.45, 0.18, 0.14, "Validasi & Transaksi\nAtomik Database\n(bulk_create_history)", bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=7.5)
    draw_box(ax, 0.81, 0.45, 0.16, 0.14, "Hitung Agregasi Kehadiran &\nInvalidasi Cache", bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=7.5)

    # Tasks in Lane 3
    draw_box(ax, 0.81, 0.18, 0.16, 0.14, "Pantau Dashboard\nEksekutif Real-time", bg_color=BOX_BG_GREEN, border_color=BOX_BORDER_GREEN, title_color=GREEN, title_size=8)

    # Sequence Flow
    draw_arrow(ax, 0.20, 0.77, 0.23, 0.51, label="Fetch")
    draw_arrow(ax, 0.37, 0.51, 0.40, 0.77, label="Display")
    draw_arrow(ax, 0.56, 0.77, 0.60, 0.77)
    draw_arrow(ax, 0.67, 0.71, 0.67, 0.59, label="POST /attendances")
    draw_arrow(ax, 0.78, 0.52, 0.81, 0.52)
    draw_arrow(ax, 0.89, 0.45, 0.89, 0.32, label="Auto Update")

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_08_bpmn_tobe_absensi.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_08_bpmn_tobe_absensi.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 9. DIAGRAM 09: BPMN TO-BE KESISWAAN
# -------------------------------------------------------------
def make_diag_09():
    fig, ax = plt.subplots(figsize=(11, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "BPMN 2.0 TO-BE: MANAJEMEN KESISWAAN & KONSELING BK", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Alur Registrasi Pelanggaran, Peringatan Ambang Batas Poin, dan Sesi Bimbingan", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # 3 Swimlanes
    ax.axhspan(0.65, 0.89, facecolor='#F8FAFC', edgecolor=SLATE, lw=1.2)
    ax.axhspan(0.38, 0.65, facecolor='#F0FDFA', edgecolor=SLATE, lw=1.2)
    ax.axhspan(0.11, 0.38, facecolor='#EFF6FF', edgecolor=SLATE, lw=1.2)

    ax.text(0.02, 0.77, "GURU PIKET /\nWALI KELAS", rotation=90, va='center', ha='center', fontsize=9, fontweight='bold', color=NAVY)
    ax.text(0.02, 0.51, "SISTEM ENTERPRISE\n(CORE LOGIC)", rotation=90, va='center', ha='center', fontsize=9, fontweight='bold', color=TEAL)
    ax.text(0.02, 0.24, "GURU BK &\nUNIT KESISWAAN", rotation=90, va='center', ha='center', fontsize=9, fontweight='bold', color=NAVY)

    draw_box(ax, 0.06, 0.71, 0.16, 0.12, "Input Kejadian\nPelanggaran / Prestasi", bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=8)
    draw_box(ax, 0.26, 0.45, 0.18, 0.14, "Kalkulasi Akumulasi\nPoin Siswa Real-time", bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=8)
    draw_box(ax, 0.48, 0.45, 0.18, 0.14, "Cek Ambang Batas\n(Threshold Poin >= 30)", bg_color=BOX_BG_AMBER, border_color=BOX_BORDER_AMBER, title_color='#B45309', title_size=8)
    draw_box(ax, 0.70, 0.45, 0.16, 0.14, "Kirim Notifikasi Kasus\nke Dashboard BK", bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=8)

    draw_box(ax, 0.70, 0.18, 0.16, 0.14, "Jadwalkan & Catat\nSesi Konseling BK", bg_color=BOX_BG_GREEN, border_color=BOX_BORDER_GREEN, title_color=GREEN, title_size=8)
    draw_box(ax, 0.88, 0.18, 0.10, 0.14, "Selesai:\nKasus Ditutup", bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=SLATE, title_size=8)

    draw_arrow(ax, 0.22, 0.77, 0.26, 0.52)
    draw_arrow(ax, 0.44, 0.52, 0.48, 0.52)
    draw_arrow(ax, 0.66, 0.52, 0.70, 0.52, label="Poin >= 30")
    draw_arrow(ax, 0.78, 0.45, 0.78, 0.32)
    draw_arrow(ax, 0.86, 0.25, 0.88, 0.25)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_09_bpmn_tobe_kesiswaan.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_09_bpmn_tobe_kesiswaan.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 10. DIAGRAM 10: BPMN TO-BE PERSURATAN
# -------------------------------------------------------------
def make_diag_10():
    fig, ax = plt.subplots(figsize=(11, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "BPMN 2.0 TO-BE: PELAYANAN PERSURATAN & DISPOSISI DIGITAL", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Alur Pengajuan Online, Verifikasi TU, Persetujuan Kepsek, dan Penomoran Otomatis", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # 4 Swimlanes
    ax.axhspan(0.70, 0.89, facecolor='#F8FAFC', edgecolor=SLATE, lw=1.2)
    ax.axhspan(0.48, 0.70, facecolor='#EFF6FF', edgecolor=SLATE, lw=1.2)
    ax.axhspan(0.26, 0.48, facecolor='#F0FDFA', edgecolor=SLATE, lw=1.2)
    ax.axhspan(0.06, 0.26, facecolor='#FFFBEB', edgecolor=SLATE, lw=1.2)

    ax.text(0.02, 0.79, "PEMOHON\n(SISWA/GURU)", rotation=90, va='center', ha='center', fontsize=8, fontweight='bold', color=NAVY)
    ax.text(0.02, 0.59, "TATA USAHA\n(OPERATOR)", rotation=90, va='center', ha='center', fontsize=8, fontweight='bold', color=NAVY)
    ax.text(0.02, 0.37, "KEPALA SEKOLAH", rotation=90, va='center', ha='center', fontsize=8, fontweight='bold', color=TEAL)
    ax.text(0.02, 0.16, "SISTEM\nENTERPRISE", rotation=90, va='center', ha='center', fontsize=8, fontweight='bold', color='#B45309')

    draw_box(ax, 0.06, 0.73, 0.15, 0.12, "Ajukan Surat Online\n& Unggah Dokumen", bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=7.5)
    draw_box(ax, 0.25, 0.52, 0.16, 0.13, "Verifikasi Berkas &\nKelengkapan Data", bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=7.5)
    draw_box(ax, 0.45, 0.30, 0.16, 0.13, "Telaah & Persetujuan\n(Digital Approval)", bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=7.5)
    draw_box(ax, 0.65, 0.09, 0.18, 0.14, "Penerbitan Nomor Resmi &\nGenerate PDF Dokumen", bg_color=BOX_BG_AMBER, border_color=BOX_BORDER_AMBER, title_color='#B45309', title_size=7.5)
    draw_box(ax, 0.86, 0.73, 0.12, 0.12, "Unduh Dokumen\nResmi (PDF/QR)", bg_color=BOX_BG_GREEN, border_color=BOX_BORDER_GREEN, title_color=GREEN, title_size=7.5)

    draw_arrow(ax, 0.21, 0.79, 0.25, 0.58)
    draw_arrow(ax, 0.41, 0.58, 0.45, 0.36)
    draw_arrow(ax, 0.61, 0.36, 0.65, 0.16)
    draw_arrow(ax, 0.83, 0.16, 0.86, 0.79, label="Ready")

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_10_bpmn_tobe_persuratan.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_10_bpmn_tobe_persuratan.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 11. DIAGRAM 11: WORKFLOW PELAPORAN TERPADU
# -------------------------------------------------------------
def make_diag_11():
    fig, ax = plt.subplots(figsize=(11, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "WORKFLOW PELAPORAN EKSEKUTIF DAN ADMINISTRASI TERPADU", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Agregasi Data Multi-Sumber Menjadi Laporan Formal Berstandar Pendidikan", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # Level 1: Multi-source operational records
    draw_box(ax, 0.05, 0.70, 0.20, 0.18, "LOG PRESENSI",
             ["• 11.376 Presensi Siswa", "• Presensi Mengajar Guru", "• Status Kehadiran (H/S/I/A)"],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=9, text_size=7.5)

    draw_box(ax, 0.28, 0.70, 0.20, 0.18, "LOG KESISWAAN",
             ["• 74 Kasus Pelanggaran", "• Poin Kedisiplinan", "• Rekam Konseling BK"],
             bg_color=BOX_BG_AMBER, border_color=BOX_BORDER_AMBER, title_color='#B45309', title_size=9, text_size=7.5)

    draw_box(ax, 0.51, 0.70, 0.20, 0.18, "LOG PERSURATAN",
             ["• 170 Permohonan Surat", "• 130 Dokumen Privat", "• Disposisi & Status"],
             bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=9, text_size=7.5)

    draw_box(ax, 0.74, 0.70, 0.21, 0.18, "MASTER AKADEMIK",
             ["• 533 Siswa Aktif", "• 50 Pegawai / Guru", "• 51 Rombel Terdaftar"],
             bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=SLATE, title_size=9, text_size=7.5)

    # Level 2: Core Reporting Engine
    draw_box(ax, 0.15, 0.40, 0.70, 0.18, "CORE REPORTING & ANALYTICS ENGINE (DJANGO SERVICES)",
             ["• Aggregation Querysets (ORM Group-By, Filtering, Date Range Truncation)",
              "• Statistical Indicators (Persentase Kehadiran Kelas, Tren Pelanggaran Bulanan, Throughput Persuratan)",
              "• Export Document Generators (PDF Report Layout via Template & Excel XLSX Formatter)"],
             bg_color=BOX_BG_GREEN, border_color=BOX_BORDER_GREEN, title_color=GREEN, title_size=10, text_size=8.5)

    # Level 3: Deliverables
    draw_box(ax, 0.08, 0.12, 0.38, 0.18, "DASHBOARD MONITORING EKSEKUTIF",
             ["• Visual KPI Kehadiran Real-time",
              "• Monitoring Kasus Kritis & Peringatan Dini",
              "• Akses Cepat Kepala Sekolah & Pimpinan"],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=9, text_size=8)

    draw_box(ax, 0.54, 0.12, 0.38, 0.18, "DOKUMEN RESMI PELAPORAN BERKALA",
             ["• Buku Induk Administrasi & Mutasi Siswa",
              "• Laporan Pertanggungjawaban ke Dinas Pendidikan",
              "• Arsip Digital Akreditasi Sekolah"],
             bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=9, text_size=8)

    # Arrows
    for x in [0.15, 0.38, 0.61, 0.84]:
        draw_arrow(ax, x, 0.70, 0.50, 0.58)
    draw_arrow(ax, 0.35, 0.40, 0.27, 0.30)
    draw_arrow(ax, 0.65, 0.40, 0.73, 0.30)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_11_workflow_pelaporan.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_11_workflow_pelaporan.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 12. DIAGRAM 12: ERD AKTUAL (18 DOMAIN TABLES)
# -------------------------------------------------------------
def make_diag_12():
    fig, ax = plt.subplots(figsize=(12, 9), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.97, "ENTITY RELATIONSHIP DIAGRAM (ERD) AKTUAL BASIS DATA", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.94, "Skema Relasional 18 Tabel Domain Sistem Informasi Enterprise SMA Negeri 1 Bunut", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # 4 Groups
    # 1. Core & Auth (Top Left)
    draw_box(ax, 0.04, 0.66, 0.44, 0.24, "MODUL AUTORISASI & PENGGUNA (RBAC)",
             ["• users (id, username, email, password_hash, is_active)",
              "• roles (id, name, code, description)",
              "• permissions (id, code, module, description)",
              "• user_roles (id, user_id [FK], role_id [FK])",
              "• role_permissions (id, role_id [FK], permission_id [FK])"],
             bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=NAVY, title_size=9, text_size=7.5)

    # 2. Master Akademik (Top Right)
    draw_box(ax, 0.52, 0.66, 0.44, 0.24, "MODUL DATA MASTER AKADEMIK",
             ["• academic_years (id, name, semester, is_active)",
              "• teachers (id, user_id [FK], nip, full_name, subject)",
              "• classes (id, name, grade_level, academic_year_id [FK])",
              "• students (id, nisn, full_name, gender, status)",
              "• student_enrollments (id, student_id [FK], class_id [FK])"],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=9, text_size=7.5)

    # 3. Presensi & Kesiswaan (Bottom Left)
    draw_box(ax, 0.04, 0.36, 0.44, 0.26, "MODUL PRESENSI & KESISWAAN",
             ["• attendance_sessions (id, class_id [FK], date, session_type)",
              "• student_attendances (id, session_id [FK], student_id [FK], status)",
              "• teacher_attendances (id, teacher_id [FK], date, status, check_in)",
              "• violation_types (id, name, category, point_deduction)",
              "• student_violations (id, student_id [FK], type_id [FK], date, status)",
              "• counseling_sessions (id, student_id [FK], counselor_id [FK], notes)"],
             bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=9, text_size=7.5)

    # 4. Persuratan & Audit (Bottom Right)
    draw_box(ax, 0.52, 0.36, 0.44, 0.26, "MODUL PERSURATAN & AUDIT TRAIL",
             ["• letter_templates (id, code, name, format_content)",
              "• letters (id, reference_no, template_id [FK], status, requester_id [FK])",
              "• letter_attachments (id, letter_id [FK], file_path, file_size)",
              "• letter_dispositions (id, letter_id [FK], from_user [FK], to_user [FK])",
              "• audit_logs (id, user_id [FK], action, entity_name, entity_id, timestamp)"],
             bg_color=BOX_BG_AMBER, border_color=BOX_BORDER_AMBER, title_color='#B45309', title_size=9, text_size=7.5)

    # Bottom Note
    draw_box(ax, 0.04, 0.08, 0.92, 0.22, "KARAKTERISTIK INTEGRITAS DATA RELASIONAL",
             ["• Relasi Referensial: Seluruh relasi entitas ditegakkan melalui Foreign Key dengan ON DELETE PROTECT / RESTRICT.",
              "• Normalisasi: Seluruh tabel memenuhi Third Normal Form (3NF) guna menjamin konsistensi dan meniadakan anomali update.",
              "• Optimistic Locking: Kolom version diimplementasikan pada entitas transaksi mutasi untuk mendeteksi konflik konkurensi."],
             bg_color=BOX_BG_GREEN, border_color=BOX_BORDER_GREEN, title_color=GREEN, title_size=9.5, text_size=8)

    # Relationship connectors
    draw_arrow(ax, 0.48, 0.78, 0.52, 0.78, label="1:N User-Teacher")
    draw_arrow(ax, 0.52, 0.66, 0.48, 0.55, label="Student-Attendance")
    draw_arrow(ax, 0.26, 0.66, 0.26, 0.62)
    draw_arrow(ax, 0.74, 0.66, 0.74, 0.62)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_12_erd_aktual.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_12_erd_aktual.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 13. DIAGRAM 13: ARSITEKTUR APLIKASI
# -------------------------------------------------------------
def make_diag_13():
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "ARSITEKTUR APLIKASI MODULAR MONOLITH", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Struktur Lapisan Logika Sistem Informasi Enterprise SMA Negeri 1 Bunut", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # 5 Layers
    layers = [
        ("1. PRESENTATION LAYER (CLIENT-SIDE SPA)",
         ["• React 18, TypeScript, Tailwind CSS, Shadcn/UI Components",
          "• Atomic Design Hierarchy (Atoms, Molecules, Organisms, Templates, Pages)",
          "• Client Routing (React Router v6), State & Cache Management (TanStack Query v5)"],
         BOX_BG_BLUE, BOX_BORDER_BLUE, NAVY),

        ("2. API GATEWAY & ROUTING LAYER (DJANGO NINJA)",
         ["• Granian ASGI Interface Worker, HTTP/1.1 & HTTP/2 Support",
          "• Django Ninja Router v1 (/api/v1), 49 Endpoint Operasional Bisnis",
          "• JWT Bearer Token Security Guard & Request Validation (Pydantic v2 Models)"],
         BOX_BG_TEAL, BOX_BORDER_TEAL, TEAL),

        ("3. DOMAIN APPLICATION SERVICES (BUSINESS LOGIC LAYER)",
         ["• Authentication Service, Academic Master Service, Attendance Batch Service",
          "• Student Affairs & Counseling Service, Letter Processing Service, Reporting Service",
          "• Transaction Management (@transaction.atomic) & Optimistic Concurrency Control"],
         BOX_BG_AMBER, BOX_BORDER_AMBER, '#B45309'),

        ("4. DATA ACCESS & ORM SELECTOR LAYER",
         ["• Django ORM Models with Strict Type Annotations & Custom QuerySets",
          "• Query Optimizations: select_related() & prefetch_related() (Anti-N+1 Problem)",
          "• Historical Audit Logger (django-simple-history & audit_logs)"],
         BOX_BG_SLATE, BOX_BORDER_SLATE, SLATE),

        ("5. PERSISTENCE & STORAGE INFRASTRUCTURE",
         ["• PostgreSQL 17 Relational Database (18 Domain Tables, ACID Transactions)",
          "• Redis 7 In-Memory Store (Fail-Closed Token Blacklist & Rate Limiting)",
          "• Private Media Root (Secure File Storage with Access Control Checks)"],
         BOX_BG_GREEN, BOX_BORDER_GREEN, GREEN)
    ]

    y_pos = 0.77
    h_box = 0.13
    gap = 0.035

    for title, lines, bg, border, tc in layers:
        draw_box(ax, 0.06, y_pos, 0.88, h_box, title, lines, bg_color=bg, border_color=border, title_color=tc, title_size=9.5, text_size=8)
        if y_pos < 0.77:
            # draw arrow from above
            draw_arrow(ax, 0.50, y_pos + h_box + gap, 0.50, y_pos + h_box)
        y_pos -= (h_box + gap)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_13_arsitektur_aplikasi.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_13_arsitektur_aplikasi.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 14. DIAGRAM 14: ARSITEKTUR FRONTEND DAN BACKEND
# -------------------------------------------------------------
def make_diag_14():
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "DIAGRAM INTEGRASI FRONTEND SPA DAN BACKEND API", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Interaksi Komponen Client React, Vite Proxy, Django Ninja Router, dan ORM", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # Left: Frontend
    draw_box(ax, 0.04, 0.10, 0.42, 0.80, "FRONTEND: REACT 18 SPA (PORT 5173)",
             ["1. ATOMIC DESIGN UI",
              "   • Atoms: Button, Input, Badge, Dialog",
              "   • Molecules: FormField, SearchBar, StatusTag",
              "   • Organisms: AttendanceTable, CaseCard",
              "   • Templates: DashboardLayout, AuthLayout",
              "   • Pages: 18 Screen Groups (6 Roles)",
              "",
              "2. CLIENT STATE & NETWORK",
              "   • TanStack Query Client (Server State Cache)",
              "   • Custom Hooks (useAuth, useAttendance)",
              "   • Axios HTTP Client with Interceptors:",
              "     - Attach Authorization: Bearer <Token>",
              "     - Auto-refresh Token on 401 Unauthorized",
              "",
              "3. VITE DEV SERVER REVERSE PROXY",
              "   • /api/v1 -> Forward to Backend 127.0.0.1:8000"],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=10, text_size=8)

    # Right: Backend
    draw_box(ax, 0.54, 0.10, 0.42, 0.80, "BACKEND: DJANGO NINJA API (PORT 8000)",
             ["1. GRANIAN ASGI RUNNER",
              "   • Multi-worker Asynchronous Engine",
              "   • Static & Media Routing",
              "",
              "2. DJANGO NINJA ROUTERS (/api/v1)",
              "   • /auth (Login, Refresh, Me)",
              "   • /academic (Years, Classes, Teachers)",
              "   • /attendance (Bulk Class Presensi)",
              "   • /student-affairs (Violations, BK)",
              "   • /letters (Requests, Dispositions)",
              "   • /reports (Consolidated Exports)",
              "",
              "3. SECURITY & MIDDLEWARE",
              "   • JWT Auth Bearer & RBAC Authorization",
              "   • Rate Limiting & Fail-Closed Redis Policy",
              "",
              "4. PERSISTENCE ENGINE",
              "   • PostgreSQL 17 (18 Domain Tables)",
              "   • Redis 7 (Token Blacklist & Cache)"],
             bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=10, text_size=8)

    # Interconnecting arrows
    draw_arrow(ax, 0.46, 0.50, 0.54, 0.50, label="REST API (JSON)")
    draw_arrow(ax, 0.54, 0.45, 0.46, 0.45, label="Response (DTO)")

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_14_arsitektur_fe_be.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_14_arsitektur_fe_be.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 15. DIAGRAM 15: ARSITEKTUR TEKNOLOGI
# -------------------------------------------------------------
def make_diag_15():
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "ARSITEKTUR TEKNOLOGI DAN INFRASTRUKTUR DEPLOYMENT", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Topologi Hardware, Jaringan Lokal, Web Server, Runtime, dan Database Engine", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # Tier 1: Client Devices
    draw_box(ax, 0.05, 0.75, 0.90, 0.15, "TIER 1: PERANGKAT PENGGUNA (CLIENT TIER)",
             ["• PC Desktop Tata Usaha & Administrator (Google Chrome / Edge)",
              "• Laptop Guru & Wali Kelas (Pencatatan Presensi & Pelaporan Nilai)",
              "• Tablet / Smartphone Guru Piket & Pimpinan Sekolah (Monitoring Real-time)"],
             bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=NAVY, title_size=10, text_size=8.5)

    # Tier 2: Network & Gateway
    draw_box(ax, 0.05, 0.54, 0.90, 0.15, "TIER 2: JARINGAN & GATEWAY TIER",
             ["• Local Area Network (LAN) & Secure Wi-Fi SMA Negeri 1 Bunut",
              "• HTTPS / TLS 1.3 Encryption, Reverse Proxy, Firewall Inspection",
              "• CORS & Security Headers (X-Content-Type-Options, HSTS, CSP)"],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=10, text_size=8.5)

    # Tier 3: Application Server
    draw_box(ax, 0.05, 0.33, 0.90, 0.15, "TIER 3: APLIKASI & RUNTIME TIER",
             ["• Granian ASGI Web Server (High-Performance Rust-based HTTP Engine)",
              "• Python 3.12 Runtime Environment & Django 5.x Framework Core",
              "• Django Ninja 1.3 REST API Engine & Pydantic v2 Schema Serializer"],
             bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=10, text_size=8.5)

    # Tier 4: Data & Storage
    draw_box(ax, 0.05, 0.10, 0.90, 0.17, "TIER 4: BASIS DATA & PENYIMPANAN PRIVAT",
             ["• PostgreSQL 17 Database Engine: Port 5432, ACID Enforced, 18 Domain Tables, 3NF Normalized",
              "• Redis 7 In-Memory Engine: Port 6379, Fail-Closed Token Blacklist, Dynamic Rate Limiter",
              "• Encrypted Private Media Storage: Penyimpanan Berkas Persuratan & Lampiran Bukti Pelanggaran"],
             bg_color=BOX_BG_GREEN, border_color=BOX_BORDER_GREEN, title_color=GREEN, title_size=10, text_size=8.5)

    # Arrows
    draw_arrow(ax, 0.5, 0.75, 0.5, 0.69)
    draw_arrow(ax, 0.5, 0.54, 0.5, 0.48)
    draw_arrow(ax, 0.5, 0.33, 0.5, 0.27)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_15_arsitektur_teknologi.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_15_arsitektur_teknologi.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 16. DIAGRAM 16: SEQUENCE DIAGRAM WORKFLOW UTAMA
# -------------------------------------------------------------
def make_diag_16():
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.97, "SEQUENCE DIAGRAM: PENCATATAN PRESENSI KELAS MASSAL", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.94, "Urutan Pesan Antar Objek Sistem pada Skenario Pencatatan Presensi Atomik", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # Lifelines
    lifelines = [
        ("Guru / Wali Kelas", 0.10),
        ("React UI (SPA)", 0.28),
        ("Ninja Router", 0.46),
        ("Attendance Service", 0.64),
        ("PostgreSQL 17", 0.82),
        ("Redis Cache", 0.94)
    ]

    for name, x in lifelines:
        draw_box(ax, x - 0.07, 0.84, 0.14, 0.06, name, bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=NAVY, title_size=7.5)
        ax.plot([x, x], [0.10, 0.84], color='#94A3B8', linestyle='--', lw=1.2, zorder=1)

    # Message arrows
    messages = [
        (0.10, 0.28, 0.78, "1. Buka Form Presensi Rombel", 'call'),
        (0.28, 0.46, 0.74, "2. GET /academic/classes/{id}/students", 'call'),
        (0.46, 0.94, 0.70, "3. Cek Roster Cache", 'call'),
        (0.94, 0.28, 0.66, "4. Return Student List DTO", 'return'),
        (0.10, 0.28, 0.60, "5. Submit Presensi Massal (36 Siswa)", 'call'),
        (0.28, 0.46, 0.55, "6. POST /attendance/bulk (Bearer Token)", 'call'),
        (0.46, 0.64, 0.50, "7. Validate & Execute Service Transaction", 'call'),
        (0.64, 0.82, 0.44, "8. @atomic bulk_create_with_history()", 'call'),
        (0.82, 0.64, 0.38, "9. Commit OK & Audit Log Created", 'return'),
        (0.64, 0.94, 0.32, "10. Invalidate Attendance Aggregates", 'call'),
        (0.64, 0.46, 0.26, "11. Return BulkAttendanceResponse", 'return'),
        (0.46, 0.28, 0.20, "12. HTTP 201 Created (Success Payload)", 'return'),
        (0.28, 0.10, 0.14, "13. Tampilkan Notifikasi Sukses Simpan", 'return')
    ]

    for x1, x2, y, text, mtype in messages:
        color = NAVY if mtype == 'call' else GREEN
        draw_arrow(ax, x1, y, x2, y, color=color, lw=1.2)
        mx = (x1 + x2) / 2
        ax.text(mx, y + 0.012, text, ha='center', va='bottom', fontsize=7, color=color, fontweight='bold',
                bbox=dict(boxstyle="square,pad=0.15", facecolor=WHITE, edgecolor="none", alpha=0.85))

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_16_sequence_diagram.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_16_sequence_diagram.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 17. DIAGRAM 17: MODEL INTEGRASI DATA LINTAS MODUL
# -------------------------------------------------------------
def make_diag_17():
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "MODEL INTEGRASI DATA ENTERPRISE LINTAS MODUL", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Single Source of Truth Mencegah Redundansi dan Inkonsistensi Data", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # Center Hub: Master Data (Single Source of Truth)
    draw_box(ax, 0.34, 0.40, 0.32, 0.26, "SINGLE SOURCE OF TRUTH\n(DATA MASTER PUSAT)",
             ["• MASTER SISWA (533)",
              "  NISN, NIK, Nama, Gender, Status",
              "• MASTER PEGAWAI (50)",
              "  NIP, Nama, Tugas Pokok, Jabatan",
              "• MASTER ROMBEL (51)",
              "  Tingkat Kelas, Wali Kelas, Th Ajaran"],
             bg_color=BOX_BG_BLUE, border_color=BOX_BORDER_BLUE, title_color=NAVY, title_size=10, text_size=8)

    # 4 Surrounding Modules
    # Top: Modul Presensi
    draw_box(ax, 0.30, 0.74, 0.40, 0.16, "MODUL PRESENSI TERPADU",
             ["• Memvalidasi ID Siswa & Rombel Aktif",
              "• Mencegah Presensi Ganda pada Tanggal Sama",
              "• Konsumsi Data Langsung dari Master Siswa"],
             bg_color=BOX_BG_TEAL, border_color=BOX_BORDER_TEAL, title_color=TEAL, title_size=9.5, text_size=8)

    # Right: Modul Kesiswaan & BK
    draw_box(ax, 0.70, 0.42, 0.28, 0.22, "MODUL KESISWAAN & BK",
             ["• Tautkan NISN Siswa ke Kasus",
              "• Agregasi Poin Kumulatif",
              "• Integrasi Status Konseling",
              "• Riwayat Rekam Jejak Terpusat"],
             bg_color=BOX_BG_AMBER, border_color=BOX_BORDER_AMBER, title_color='#B45309', title_size=9.5, text_size=8)

    # Bottom: Modul Pelaporan Eksekutif
    draw_box(ax, 0.30, 0.12, 0.40, 0.16, "MODUL PELAPORAN EKSEKUTIF",
             ["• Konsolidasi Multi-Modul (Presensi + Kasus + Surat)",
              "• Output Lembar Rekap Resmi (PDF/XLSX)",
              "• Peniadaan Disparitas Data Antar Unit Kerja"],
             bg_color=BOX_BG_GREEN, border_color=BOX_BORDER_GREEN, title_color=GREEN, title_size=9.5, text_size=8)

    # Left: Modul Persuratan
    draw_box(ax, 0.02, 0.42, 0.28, 0.22, "MODUL PERSURATAN & TU",
             ["• Ambil Biodata Siswa/Guru Otomatis",
              "• Bebas Kesalahan Input Manual",
              "• Nomor Surat Unik & Terurut",
              "• Penyimpanan Berkas Privat"],
             bg_color=BOX_BG_SLATE, border_color=BOX_BORDER_SLATE, title_color=SLATE, title_size=9.5, text_size=8)

    # Connectors to center
    draw_arrow(ax, 0.50, 0.66, 0.50, 0.74, label="Relasi FK")
    draw_arrow(ax, 0.66, 0.53, 0.70, 0.53, label="Relasi FK")
    draw_arrow(ax, 0.50, 0.40, 0.50, 0.28, label="Relasi FK")
    draw_arrow(ax, 0.34, 0.53, 0.30, 0.53, label="Relasi FK")

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_17_integrasi_data_lintas_modul.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_17_integrasi_data_lintas_modul.png', dpi=300)
    plt.close()

# -------------------------------------------------------------
# 18. DIAGRAM 18: DESAIN EVALUASI PENELITIAN
# -------------------------------------------------------------
def make_diag_18():
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    ax.text(0.5, 0.96, "DESAIN METODOLOGI EVALUASI PENELITIAN (DSRM PHASE 5)", ha='center', fontsize=12, fontweight='bold', color=NAVY)
    ax.text(0.5, 0.93, "Struktur Pengujian Fungsional, Akseptansi Pengguna, Kebergunaan, Efisiensi, dan Konsistensi", ha='center', fontsize=9.5, style='italic', color=SLATE)

    # 5 Evaluation Pillars
    pillars = [
        ("1. BLACK BOX TESTING",
         ["• Objek: 49 Endpoint API & 18 Screen Groups",
          "• Metode: Boundary Value Analysis & Equivalence",
          "• Indikator: Kesesuaian respon HTTP & data model",
          "• Kriteria Sukses: 100% Skenario Valid & Lulus"],
         BOX_BG_SLATE, BOX_BORDER_SLATE, SLATE),

        ("2. USER ACCEPTANCE TESTING (UAT)",
         ["• Responden: Perwakilan 6 Peran Pengguna",
          "• Metode: Task-based Scenarios & 5-point Likert",
          "• Indikator: Kelayakan operasional alur kerja",
          "• Kriteria Sukses: Rata-rata Skor >= 80% (Sangat Layak)"],
         BOX_BG_BLUE, BOX_BORDER_BLUE, NAVY),

        ("3. SYSTEM USABILITY SCALE (SUS)",
         ["• Responden: 30 Pengguna Representatif",
          "• Metode: 10 Instrumen Baku Skala Likert",
          "• Indikator: Skor Usability Standar Industri (0-100)",
          "• Kriteria Sukses: Rata-rata Skor SUS >= 70 (Acceptable)"],
         BOX_BG_TEAL, BOX_BORDER_TEAL, TEAL),

        ("4. UJI EFISIENSI WAKTU KERJA",
         ["• Komparasi: Durasi Pengerjaan As-Is vs To-Be",
          "• Metode: Paired Samples t-test / Wilcoxon Test",
          "• Indikator: Nilai signifikansi p < 0.05",
          "• Kriteria Sukses: Reduksi waktu administrasi > 50%"],
         BOX_BG_AMBER, BOX_BORDER_AMBER, '#B45309'),

        ("5. PENGUJIAN KONSISTENSI DATA",
         ["• Objek: Propagasi entitas data lintas 7 modul",
          "• Metode: Automated Assertion & Manual Cross-Check",
          "• Indikator: Zero Disparity pada data siswa & presensi",
          "• Kriteria Sukses: 100% Data Konsisten & Terintegritasi"],
         BOX_BG_GREEN, BOX_BORDER_GREEN, GREEN)
    ]

    # Draw in a nice layout: Top 3, Bottom 2
    # Top 3
    x_positions_top = [0.04, 0.36, 0.68]
    w_top = 0.28
    for i in range(3):
        title, lines, bg, border, tc = pillars[i]
        draw_box(ax, x_positions_top[i], 0.52, w_top, 0.36, title, lines,
                 bg_color=bg, border_color=border, title_color=tc, title_size=9, text_size=7.5)

    # Bottom 2
    x_positions_bottom = [0.18, 0.54]
    w_bottom = 0.34
    for i in range(2):
        title, lines, bg, border, tc = pillars[3+i]
        draw_box(ax, x_positions_bottom[i], 0.10, w_bottom, 0.36, title, lines,
                 bg_color=bg, border_color=border, title_color=tc, title_size=9, text_size=7.5)

    plt.tight_layout()
    plt.savefig('docs/tesis/assets/diagrams/diagram_18_desain_evaluasi.png', dpi=300)
    plt.savefig('docs/tesis/assets/figures/diagram_18_desain_evaluasi.png', dpi=300)
    plt.close()

# Execute all
print("Generating Diagram 01...")
make_diag_01()
print("Generating Diagram 02...")
make_diag_02()
print("Generating Diagram 03...")
make_diag_03()
print("Generating Diagram 04...")
make_diag_04()
print("Generating Diagram 05...")
make_diag_05()
print("Generating Diagram 06...")
make_diag_06()
print("Generating Diagram 07...")
make_diag_07()
print("Generating Diagram 08...")
make_diag_08()
print("Generating Diagram 09...")
make_diag_09()
print("Generating Diagram 10...")
make_diag_10()
print("Generating Diagram 11...")
make_diag_11()
print("Generating Diagram 12...")
make_diag_12()
print("Generating Diagram 13...")
make_diag_13()
print("Generating Diagram 14...")
make_diag_14()
print("Generating Diagram 15...")
make_diag_15()
print("Generating Diagram 16...")
make_diag_16()
print("Generating Diagram 17...")
make_diag_17()
print("Generating Diagram 18...")
make_diag_18()

# Copy script to docs/tesis/assets/diagram-sources/
shutil.copy('scratch/generate_all_diagrams.py', 'docs/tesis/assets/diagram-sources/generate_diagrams.py')
print("All 18 academic diagrams generated successfully!")
