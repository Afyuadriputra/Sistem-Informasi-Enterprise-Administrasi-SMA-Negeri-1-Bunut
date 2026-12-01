# 14. Inventori Komponen UI Frontend (Component Inventory)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Desain Sistem | **Atomic Design (Atoms, Molecules, Organisms, Templates)** |
| Acuan Kode Sumber | [frontend/src/components/](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/components/) |
| Pengelola | Senior UI/UX Engineer / Frontend Architect |

---

## 1. Inventori Tingkat 1: Atoms (`components/atoms/`)

Komponen atom adalah elemen blok antarmuka terkecil yang tidak dapat dipecah lagi tanpa kehilangan fungsinya:

### 1.1. `Button.tsx`
- **Lokasi:** `src/components/atoms/Button.tsx`
- **Fungsi:** Komponen tombol interaktif standar dengan dukungan status memuat (*loading state*).
- **Varian Desain (`variant`):**
  - `primary`: Latar navy `#1B365D`, teks putih (aksi utama: Simpan, Masuk, Buat).
  - `secondary`: Latar teal `#008080`, teks putih (aksi konfirmasi sekunder).
  - `outline`: Garis batas abu-abu dengan latar transparan (Batal, Kembali).
  - `ghost`: Tanpa garis batas, efek hover halus (ikon, tautan datar).
  - `danger`: Latar merah tua `#DC2626` (aksi destruktif: Tolak, Nonaktifkan, Batalkan).
- **Ukuran (`size`):** `sm` (tinggi 32px), `md` (tinggi 40px, default), `lg` (tinggi 48px).
- **Properti Kunci:** `isLoading?: boolean`, `leftIcon?: React.ReactNode`, `rightIcon?: React.ReactNode`.

### 1.2. `Input.tsx`
- **Lokasi:** `src/components/atoms/Input.tsx`
- **Fungsi:** Elemen input teks, kata sandi, tanggal, dan angka yang terintegrasi penuh dengan atribut aksesibilitas `aria-invalid` dan outline fokus institusional.
- **Properti Kunci:** `error?: boolean`, `sizeVariant?: "sm" | "md" | "lg"`.

### 1.3. `Label.tsx`
- **Lokasi:** `src/components/atoms/Label.tsx`
- **Fungsi:** Label teks formulir semantik yang mendukung penanda wajib diisi (*required indicator asterisk* merah).
- **Properti Kunci:** `required?: boolean`, `htmlFor: string`.

### 1.4. `StatusBadge.tsx`
- **Lokasi:** `src/components/atoms/StatusBadge.tsx`
- **Fungsi:** Lencana visual penanda status untuk presensi (`HADIR`, `SAKIT`, `IZIN`, `ALPA`), status kasus (`BARU`, `DIPROSES`, `SELESAI`, `DIBATALKAN`), dan status permohonan surat (`DIAJUKAN`, `MENUNGGU_PERSETUJUAN`, `DISETUJUI`, `DITOLAK`).
- **Aksesibilitas:** Memadukan warna kontras tinggi dengan ikon Lucide penjelas status.

### 1.5. `Spinner.tsx` & `Skeleton.tsx`
- **Lokasi:** `src/components/atoms/Spinner.tsx` & `Skeleton.tsx`
- **Fungsi:** Indikator pemuatan data (*loading state*). `Spinner` digunakan pada tombol aksi mutasi, sedangkan `Skeleton` digunakan pada pemuatan data tabel dan kartu metrik dasbor.

---

## 2. Inventori Tingkat 2: Molecules (`components/molecules/`)

Komponen molekul adalah kombinasi dari beberapa atom yang membentuk satu kesatuan fungsional mandiri:

### 2.1. `FormField.tsx`
- **Lokasi:** `src/components/molecules/FormField.tsx`
- **Fungsi:** Membungkus `Label`, komponen masukan (`Input` / `Select` / `Textarea`), teks bantuan (*helper text*), dan pesan kesalahan validasi merah (*error message*).

### 2.2. `MetricCard.tsx`
- **Lokasi:** `src/components/molecules/MetricCard.tsx`
- **Fungsi:** Kartu indikator kinerja utama (*KPI*) pada dasbor pengguna.
- **Properti Kunci:**
  - `title: string` (contoh: "Tingkat Kehadiran Hari Ini")
  - `value: string | number` (contoh: "98.5%")
  - `icon: LucideIcon` (ikon tema)
  - `subtitle?: string` (keterangan pembanding atau rombel)
  - `trend?: { value: number; isPositive: boolean }`

### 2.3. `PaginationControl.tsx`
- **Lokasi:** `src/components/molecules/PaginationControl.tsx`
- **Fungsi:** Komponen navigasi halaman pada tabel data: tombol Sebelumnya/Berikutnya, nomor halaman aktif, dan pemilih ukuran halaman (*page size*: 10, 20, 50, 100).

### 2.4. `SearchBar.tsx`
- **Lokasi:** `src/components/molecules/SearchBar.tsx`
- **Fungsi:** Kotak pencarian data terpadu dengan ikon kaca pembesar dan tombol reset silang (x).

### 2.5. `EmptyState.tsx` & `ErrorState.tsx`
- **Lokasi:** `src/components/molecules/*.tsx`
- **Fungsi:**
  - `EmptyState`: Tampilan ramah saat data kueri kosong (menampilkan ikon ilustratif, judul penjelasan, dan tombol aksi tambah).
  - `ErrorState`: Kotak peringatan saat terjadi kegagalan jaringan atau server, dilengkapi tombol coba lagi (*retry button*).

---

## 3. Inventori Tingkat 3: Organisms (`components/organisms/`)

Komponen organisme adalah blok antarmuka kompleks yang menggabungkan berbagai atom dan molekul untuk membentuk bagian utama dari antarmuka pengguna:

### 3.1. `AppHeader.tsx`
- **Lokasi:** `src/components/organisms/AppHeader.tsx`
- **Fungsi:** Bagian atas antarmuka aplikasi:
  - Menampilkan identitas resmi sistem: *SMA Negeri 1 Bunut*.
  - Indikator peran aktif (*Active Role Badge*).
  - Menu ganti konteks peran (*Switch Role Dropdown*) bagi staf dengan peran ganda.
  - Profil pengguna dan tombol keluar sistem (*Logout*).

### 3.2. `AppSidebar.tsx`
- **Lokasi:** `src/components/organisms/AppSidebar.tsx`
- **Fungsi:** Bilah navigasi samping yang adaptif:
  - Menyaring daftar menu navigasi secara dinamis hanya untuk peran yang berwenang.
  - Menandai tautan rute yang sedang aktif dengan latar navy lembut dan garis aksen teal.
  - Mendukung mode responsif lipat (*collapsible*) pada layar tablet dan perangkat mobile.

### 3.3. `DataTable.tsx`
- **Lokasi:** `src/components/organisms/DataTable.tsx`
- **Fungsi:** Komponen tabel generik kelas enterprise yang mendukung:
  - Header kolom dengan penataan rata kiri/kanan/tengah.
  - Tampilan *zebra-striping* untuk kemudahan membaca baris data panjang.
  - Integrasi otomatis dengan `PaginationControl`.
  - Integrasi *Skeleton loader* saat kueri data sedang berjalan.

### 3.4. `ConfirmDialog.tsx`
- **Lokasi:** `src/components/organisms/ConfirmDialog.tsx`
- **Fungsi:** Modal dialog konfirmasi untuk tindakan krusial atau destruktif:
  - Konfirmasi persetujuan surat resmi oleh pimpinan.
  - Dialog penolakan surat dengan kewajiban mengisi alasan tertulis.
  - Konfirmasi deaktivasi akun staf oleh administrator.

---

## 4. Inventori Tingkat 4: Templates (`components/templates/`)

### 4.1. `AppLayout.tsx`
- **Lokasi:** `src/components/templates/AppLayout.tsx`
- **Fungsi:** Kerangka tata letak terpadu seluruh halaman privat aplikasi. Menyusun `AppSidebar` di sisi kiri, `AppHeader` di bagian atas, dan kontainer utama `<main>` di bagian tengah yang menyajikan halaman anak (`<Outlet />`).

### 4.2. `AuthLayout.tsx`
- **Lokasi:** `src/components/templates/AuthLayout.tsx`
- **Fungsi:** Tata letak minimalis dan terpusat (*centered card layout*) khusus untuk halaman autentikasi masuk sistem `/login`.

---

## 5. Komponen Otorisasi Rute: `ProtectedRoute.tsx`

- **Lokasi:** `src/components/ProtectedRoute.tsx`
- **Props:** `children: React.ReactNode`, `allowedRoles?: string[]`.
- **Alur Kerja Logis:**
  1. Jika pengguna belum login (`!isAuthenticated`), arahkan ke `/login`.
  2. Jika properti `allowedRoles` didefinisikan dan peran pengguna tidak cocok, tampilkan komponen `AccessDenied` (HTTP 403 Forbidden).
  3. Jika terotorisasi, render komponen anak secara normal.
