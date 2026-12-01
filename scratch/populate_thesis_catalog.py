import json, shutil
from pathlib import Path

base = Path('docs/tesis/ouput_screenshot')
manifest_file = base / '00_INDEX' / 'SCREENSHOT_MANIFEST.json'
manifest = json.loads(manifest_file.read_text(encoding='utf-8'))

selected_categories = {
    '01_AUTENTIKASI': [
        ('01_PUBLIC/public__autentikasi__halaman-masuk-sistem__default__desktop.png', 'Tampilan Antarmuka Halaman Masuk (Login) Sistem', 'Halaman autentikasi tunggal (Single Sign-On) berbasis JWT dengan proteksi brute-force deny-by-default.', 'Public', 'Autentikasi', '/login', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('01_PUBLIC/public__autentikasi__validasi-form-masuk__validation-error__desktop.png', 'Validasi Input Formulir Masuk Pengguna', 'Feedback interaktif validasi form client-side mencegah pengiriman payload kosong.', 'Public', 'Autentikasi', '/login', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
    ],
    '02_DASHBOARD': [
        ('02_ADMINISTRATOR/administrator__dashboard__dashboard-administrator__default__desktop.png', 'Tampilan Antarmuka Dashboard Administrator', 'Menyajikan ringkasan metrik data induk sekolah, total siswa, rombel, guru, dan aktivitas audit.', 'Administrator', 'Dashboard', '/dashboard', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('03_GURU/guru__dashboard__dashboard-guru__default__desktop.png', 'Tampilan Antarmuka Dashboard Guru', 'Menampilkan penugasan mengajar aktif, kelas ampu, dan jalan pintas presensi harian.', 'Guru', 'Dashboard', '/dashboard', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('04_WALI_KELAS/wali-kelas__dashboard__dashboard-wali-kelas__default__desktop.png', 'Tampilan Antarmuka Dashboard Wali Kelas', 'Menyajikan statistik kehadiran kelas binaan dan pemantauan kasus kesiswaan kelas.', 'Wali Kelas', 'Dashboard', '/dashboard', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('05_KESISWAAN/kesiswaan__dashboard__dashboard-kesiswaan-bk__default__desktop.png', 'Tampilan Antarmuka Dashboard Kesiswaan & BK', 'Menampilkan grafik sebaran kasus, status pembinaan, dan indikator kedisiplinan siswa.', 'Kesiswaan', 'Dashboard', '/dashboard', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('06_TATA_USAHA/tata-usaha__dashboard__dashboard-tata-usaha__default__desktop.png', 'Tampilan Antarmuka Dashboard Tata Usaha', 'Menyajikan volume permohonan persuratan, status pemrosesan, dan antrean layanan surat.', 'Tata Usaha', 'Dashboard', '/dashboard', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('07_PIMPINAN/pimpinan__dashboard__dashboard-eksekutif-kepala-sekolah__default__desktop.png', 'Tampilan Antarmuka Dashboard Eksekutif Kepala Sekolah', 'Menyajikan KPI makro institusi, persentase kehadiran sekolah, dan disposisi pending.', 'Pimpinan', 'Dashboard', '/dashboard', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
    ],
    '03_MASTER_DATA': [
        ('02_ADMINISTRATOR/administrator__data-master__data-induk-siswa__default__desktop.png', 'Tabel Master Data Induk Siswa', 'Pengelolaan data induk siswa dengan pencarian terindeks, sorting, dan filter status aktif.', 'Administrator', 'Data Master', '/students', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('02_ADMINISTRATOR/administrator__manajemen-akun__daftar-akun-pengguna__default__desktop.png', 'Pengelolaan Akun dan Hak Akses Pengguna', 'Manajemen akun berbasis Multi-Role RBAC terintegrasi dengan data pegawai institusi.', 'Administrator', 'Manajemen Akun', '/accounts', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('02_ADMINISTRATOR/administrator__data-master__data-akademik-rombongan-belajar__classes-tab__desktop.png', 'Pengelolaan Rombongan Belajar (Kelas)', 'Data referensi rombongan belajar tingkat X, XI, XII beserta wali kelas penanggung jawab.', 'Administrator', 'Data Master', '/academic', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('02_ADMINISTRATOR/administrator__data-master__penempatan-rombel-siswa__enrollments-tab__desktop.png', 'Penempatan Rombongan Belajar Siswa (Enrollment)', 'Pencatatan penempatan siswa per tahun ajaran untuk integritas data absensi dan akademik.', 'Administrator', 'Data Master', '/assignments', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
    ],
    '04_PRESENSI': [
        ('03_GURU/guru__presensi__pencatatan-kehadiran-kelas__default__desktop.png', 'Formulir Pemilihan Kelas dan Tanggal Presensi', 'Antarmuka pemilihan kelas ampu dan tanggal pencatatan kehadiran presensi harian.', 'Guru', 'Presensi', '/attendance/record', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('03_GURU/guru__presensi__roster-presensi-siswa__roster-loaded__desktop.png', 'Roster Kehadiran Siswa Siap Input Presensi', 'Daftar nama siswa terdaftar dalam rombel yang dipilih untuk pengisian status kehadiran.', 'Guru', 'Presensi', '/attendance/record', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('03_GURU/guru__presensi__presensi-terisi-massal__marked-all__desktop.png', 'Pencatatan Presensi Massal dengan Tombol Aksi Pintas', 'Fitur percepatan entri presensi (Tandai Semua Hadir) mendukung efisiensi waktu guru.', 'Guru', 'Presensi', '/attendance/record', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('03_GURU/guru__presensi__rekapitulasi-kehadiran-siswa__default__desktop.png', 'Tabel Rekapitulasi Presensi Kehadiran Siswa', 'Tabel agregasi presensi bulanan dan semester menampilkan persentase Hadir, Sakit, Izin, Alpa.', 'Guru', 'Presensi', '/attendance/recap', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
    ],
    '05_KESISWAAN': [
        ('05_KESISWAAN/kesiswaan__kesiswaan__manajemen-kasus-kesiswaan__default__desktop.png', 'Daftar Kasus Kesiswaan & Bimbingan Konseling', 'Pencatatan dan klasifikasi kasus kesiswaan dengan perlindungan privasi catatan konseling.', 'Kesiswaan', 'Kesiswaan', '/cases', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('05_KESISWAAN/kesiswaan__kesiswaan__detail-kasus-timeline-pembinaan__default__desktop.png', 'Detail Kasus dan Timeline Pembinaan Siswa', 'Rekaman audit trail penanganan kasus terpadu antara Guru BK, Wali Kelas, dan Kesiswaan.', 'Kesiswaan', 'Kesiswaan', '/cases/1', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
    ],
    '06_PERSURATAN': [
        ('06_TATA_USAHA/tata-usaha__administrasi-persuratan__daftar-permohonan-surat__default__desktop.png', 'Daftar Layanan Permohonan Persuratan TU', 'Pelayanan administrasi persuratan sekolah dengan tracking status multi-tahap.', 'Tata Usaha', 'Administrasi Persuratan', '/requests', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('06_TATA_USAHA/tata-usaha__administrasi-persuratan__formulir-permohonan-surat-baru__form__desktop.png', 'Formulir Permohonan Surat Baru dan Unggah Berkas', 'Antarmuka pengajuan permohonan surat dinas, surat keterangan siswa, dan mutasi.', 'Tata Usaha', 'Administrasi Persuratan', '/requests/new', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('07_PIMPINAN/pimpinan__disposisi-&-persetujuan__antrean-persetujuan-surat__default__desktop.png', 'Antrean Persetujuan Disposisi Surat Kepala Sekolah', 'Daftar surat resmi yang menunggu verifikasi dan tanda tangan persetujuan pimpinan.', 'Pimpinan', 'Disposisi & Persetujuan', '/approvals', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('06_TATA_USAHA/tata-usaha__arsip-dokumen__arsip-dokumen-digital-terbit__default__desktop.png', 'Repositori Arsip Dokumen Digital Terbit', 'Penyimpanan terpusat dokumen resmi sekolah dengan nomor registrasi unik.', 'Tata Usaha', 'Arsip Dokumen', '/documents', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
    ],
    '07_PELAPORAN': [
        ('07_PIMPINAN/pimpinan__pelaporan__laporan-eksekutif-terpadu__default__desktop.png', 'Pusat Pelaporan Terpadu Sekolah', 'Modul pelaporan komprehensif mengintegrasikan data presensi, akademik, dan tata usaha.', 'Pimpinan', 'Pelaporan', '/reports', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('12_REPORTS_AND_EXPORTS/pimpinan__pelaporan__rekapitulasi-kehadiran-tingkat-sekolah__default__desktop.png', 'Rekapitulasi Kehadiran Tingkat Sekolah Siap Ekspor', 'Laporan agregat presensi dengan kontrol ekspor data tabular Microsoft Excel dan PDF.', 'Pimpinan', 'Pelaporan', '/attendance/recap', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
    ],
    '08_RESPONSIVE': [
        ('10_RESPONSIVE/desktop/administrator__dashboard__overview__default__desktop.png', 'Tata Letak Responsif Desktop (1920x1080)', 'Antarmuka web resolusi penuh desktop optimal untuk workstation staf sekolah.', 'Administrator', 'Responsif', '/dashboard', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('10_RESPONSIVE/laptop/administrator__dashboard__overview__default__laptop.png', 'Tata Letak Responsif Laptop (1440x900)', 'Adaptasi grid antarmuka pada layar laptop standar 13-15 inci.', 'Administrator', 'Responsif', '/dashboard', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('10_RESPONSIVE/tablet/administrator__dashboard__overview__default__tablet.png', 'Tata Letak Responsif Tablet (768x1024)', 'Adaptasi tata letak pada perangkat tablet dengan sidebar adaptif.', 'Administrator', 'Responsif', '/dashboard', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
        ('10_RESPONSIVE/mobile/administrator__dashboard__overview__default__mobile.png', 'Tata Letak Responsif Ponsel Pintar (390x844)', 'Desain mobile responsif dengan hamburger navigation untuk kemudahan akses guru di kelas.', 'Administrator', 'Responsif', '/dashboard', 'BAB IV — Implementasi Sistem Informasi Enterprise'),
    ],
}

catalog_rows = []
catalog_counter = 1

for folder_name, items in selected_categories.items():
    target_dir = base / '13_THESIS_SELECTED' / folder_name
    target_dir.mkdir(parents=True, exist_ok=True)
    for src_rel, title, desc, role, mod, route, bab in items:
        src_path = base / src_rel
        if src_path.exists():
            dest_name = src_path.name
            dest_path = target_dir / dest_name
            shutil.copy2(src_path, dest_path)
            
            cat_id = f"KAT-{catalog_counter:03d}"
            catalog_counter += 1
            catalog_rows.append({
                "no": cat_id,
                "folder": folder_name,
                "filename": dest_name,
                "relative_path": f"13_THESIS_SELECTED/{folder_name}/{dest_name}",
                "title": title,
                "desc": desc,
                "role": role,
                "module": mod,
                "route": route,
                "source": "Dokumentasi implementasi sistem aktual oleh peneliti",
                "placement": bab,
            })
            print(f"Copied: {folder_name}/{dest_name}")
        else:
            print(f"Warning: source not found: {src_path}")

catalog_md = [
    "# KATALOG SCREENSHOT TERPILIH UNTUK TESIS MAGISTER KOMPUTER",
    "",
    "## SISTEM INFORMASI ENTERPRISE ADMINISTRASI SMA NEGERI 1 BUNUT",
    "",
    "> **Catatan Metodologi:** Seluruh screenshot di bawah ini diambil secara otomatis dari sistem yang sedang berjalan (*live running application*) pada lingkungan pengujian terverifikasi, menggunakan data sintetis yang telah diselaraskan dengan struktur operasional nyata SMA Negeri 1 Bunut. Screenshot ini berfungsi sebagai bukti visual implementasi teknis artefak DSRM (Design Science Research Methodology).",
    "",
    "---",
    ""
]

for row in catalog_rows:
    catalog_md.append(f"### {row['no']} — {row['title']}")
    catalog_md.append(f"- **Nama Berkas:** `{row['filename']}`")
    catalog_md.append(f"- **Lokasi Relatif:** `{row['relative_path']}`")
    catalog_md.append(f"- **Kategori Tesis:** `{row['folder']}`")
    catalog_md.append(f"- **Peran Pengguna:** `{row['role']}`")
    catalog_md.append(f"- **Modul Sistem:** `{row['module']}`")
    catalog_md.append(f"- **Rute URL:** `{row['route']}`")
    catalog_md.append(f"- **Deskripsi Fungsional:** {row['desc']}")
    catalog_md.append(f"- **Sumber Gambar:** {row['source']}")
    catalog_md.append(f"- **Rekomendasi Penempatan:** {row['placement']}")
    catalog_md.append("")
    catalog_md.append(f"![{row['title']}]({row['folder']}/{row['filename']})")
    catalog_md.append("")
    catalog_md.append("---")
    catalog_md.append("")

out_file = base / '13_THESIS_SELECTED' / 'THESIS_SCREENSHOT_CATALOG.md'
out_file.write_text('\n'.join(catalog_md), encoding='utf-8')
print("Successfully wrote THESIS_SCREENSHOT_CATALOG.md with", len(catalog_rows), "curated entries")
