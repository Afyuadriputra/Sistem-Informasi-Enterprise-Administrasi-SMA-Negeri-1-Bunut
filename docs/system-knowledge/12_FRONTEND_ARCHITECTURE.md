# 12. Arsitektur Frontend Web SPA & Desain Sistem

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Kerangka Kerja UI | **React 18 + Vite 5.4 + TypeScript 5.x (Strict)** |
| Pola Desain Antarmuka | **Atomic Design (Atoms, Molecules, Organisms, Templates, Pages)** |
| Desain Sistem | **Institutional Navy & Teal (Tailwind CSS, WCAG 2.1 AA)** |
| Pengelola | Lead Frontend Engineer / UI Architect |

---

## 1. Filosofi & Pola Atomic Design Frontend

Frontend dibangun dengan arsitektur **Atomic Design** yang memisahkan elemen antarmuka dari tingkat paling sederhana hingga halaman terintegrasi:

```mermaid
graph TD
    subgraph ATOMIC_LEVELS ["Tingkatan Atomic Design"]
        ATOMS["1. Atoms<br/>(Button, Input, Label, StatusBadge, Spinner, Skeleton)"]
        MOLECULES["2. Molecules<br/>(FormField, MetricCard, PaginationControl, SearchBar, EmptyState, ErrorState)"]
        ORGANISMS["3. Organisms<br/>(AppHeader, AppSidebar, DataTable, ConfirmDialog)"]
        TEMPLATES["4. Templates<br/>(AppLayout, AuthLayout)"]
        PAGES["5. Pages<br/>(18 Halaman Alur Kerja Fungsional)"]
        
        ATOMS --> MOLECULES
        MOLECULES --> ORGANISMS
        ORGANISMS --> TEMPLATES
        TEMPLATES --> PAGES
    end
```

### Keunggulan Arsitektur:
1. **Dapat Digunakan Kembali Secara Konsisten (*High Reusability*):** Seluruh tombol, input, dan tabel data menggunakan komponen atom dan molekul yang sama, menjamin konsistensi interaksi visual di seluruh 18 halaman aplikasi.
2. **Kepatuhan Tipe Ketat (*Strict TypeScript*):** Komponen dideklarasikan dengan antarmuka props eksplisit, mencegah kesalahan operasional data saat build.
3. **Anti-AI Slop:** Tidak ada card bertumpuk tanpa fungsi, efek animasi dekoratif berlebih, atau teks placeholder generik. Desain berorientasi utilitas fungsional sekolah sesuai spesifikasi `UID.md`.

---

## 2. Token Desain & Tema Visual (Institutional Navy & Teal)

Tema visual sistem mencerminkan wibawa institusi pendidikan formal negeri dengan palet warna terstandarisasi pada `tailwind.config.js`:

| Token Desain | Kode Warna Hex | Peruntukan Semantik |
|---|:---:|---|
| `brand-primary` | `#1B365D` (Navy) | Warna utama institusional: header, tombol aksi primer, sidebar aktif. |
| `brand-primary-hover`| `#142947` (Dark Navy)| Status hover tombol dan tautan aktif. |
| `brand-primary-subtle`| `#E8EEF5` (Soft Blue)| Latar belakang badge peran aktif dan tag informasi. |
| `brand-secondary` | `#008080` (Teal) | Aksen sekunder: status sukses, indikator data valid, tombol konfirmasi. |
| `surface` | `#FFFFFF` | Latar belakang kartu (*card*) dan panel data utama. |
| `surface-muted` | `#F8FAFC` | Latar belakang tabel zebra striping dan kontainer non-fokus. |
| `border` | `#E2E8F0` | Garis batas pemisah kolom, tabel, dan kartu. |
| `text-foreground` | `#0F172A` | Teks utama dengan rasio kontras tinggi (>= 7:1 terhadap putih). |
| `text-muted` | `#64748B` | Teks keterangan bantuan, timestamp, dan placeholder. |

### Standar Aksesibilitas (WCAG 2.1 AA):
- Seluruh elemen interaktif memiliki outline fokus yang terlihat jelas (`focus-visible:ring-2 focus-visible:ring-brand-primary`).
- Elemen form selalu dipasangkan dengan `<label>` yang memiliki atribut `htmlFor` yang cocok dengan `id` input.
- Status presensi dan permohonan menggunakan kombinasi warna dan ikon grafis (`CheckCircle2`, `AlertCircle`, `Clock`), tidak semata-mata mengandalkan warna bagi pengguna dengan gangguan penglihatan warna (*color-blind safe*).

---

## 3. Manajemen State Klien (State Management Strategy)

Frontend membedakan tiga jenis state dengan penanganan khusus:

```mermaid
flowchart TD
    subgraph STATE_TYPES ["Tiga Pilar State Management"]
        RAM_AUTH["1. Session & Auth State<br/>(Zustand useAuthStore)<br/>*RAM Memory Only (No LocalStorage)*"]
        SERVER_CACHE["2. Server Data Cache<br/>(TanStack React Query v5)<br/>*Stale Time 2 Menit, Auto Refetch*"]
        LOCAL_UI["3. Local UI State<br/>(React useState & useReducer)<br/>*Form Inputs, Modal Toggles, Filter*"]
    end
```

### 3.1. Zustand Auth Store Berbasis Memori (`RAM Memory-Only`)
- Berkas sumber: [frontend/src/stores/auth-store.ts](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/stores/auth-store.ts)
- **Zero LocalStorage Policy:** Kredensial `access_token` dan `refresh_token` disimpan dalam variabel memori JavaScript terisolasi. Jika tab peramban ditutup, token otomatis terhapus dari RAM.
- Menyediakan fungsi manajemen sesi: `login()`, `logout()`, `fetchCurrentUser()`, `setActiveRole()`, `hasRole()`, dan `hasAnyRole()`.

### 3.2. Server Cache Data (TanStack Query v5)
- Seluruh pengambilan data dari API dibungkus dalam hook `useQuery` atau `useMutation`.
- Konfigurasi default:
  - `staleTime: 1000 * 60 * 2` (Data dianggap segar selama 2 menit, mencegah spam kueri).
  - `retry: 1` (Maksimal 1 kali percobaan ulang jika terjadi kegagalan jaringan sementara).
  - `refetchOnWindowFocus: false` (Mencegah refetch tak terkendali saat pengguna berpindah tab peramban).

---

## 4. Lapisan Klien HTTP (Axios API Client & Interceptors)

Berkas sumber: [frontend/src/lib/api-client.ts](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/lib/api-client.ts)

### 4.1. Request Interceptor
- Secara otomatis menyuntikkan header `Authorization: Bearer <token>` dari memori RAM.
- Menyematkan header `X-Request-ID` dan `Content-Type: application/json`.

### 4.2. Response Interceptor (Single-Flight Refresh Token Queue)
Ketika salah satu permintaan menerima respon HTTP 401 Unauthorized:
1. Permintaan yang gagal tidak langsung memicu logout pengguna.
2. Interceptor mengaktifkan flag `isRefreshing = true` dan memasukkan seluruh permintaan gagal berikutnya ke dalam antrean `failedQueue`.
3. Interceptor mengeksekusi panggilan tunggal ke endpoint `POST /api/auth/refresh` membawa `refresh_token`.
4. Jika refresh token berhasil:
   - Pasangan token baru disimpan di memori RAM.
   - Seluruh permintaan yang tertahan di `failedQueue` diputar ulang (*replayed*) secara transparan.
5. Jika refresh token gagal atau sudah dibatalkan:
   - Antrean `failedQueue` ditolak.
   - Memori token dibersihkan (`clearAuthTokens()`).
   - Callback `onAuthFailureCallback()` dipicu, mengarahkan pengguna kembali ke halaman `/login`.

### 4.3. Idempotent Safe-Retry Guard
Penyelamatan permintaan otomatis hanya dilakukan untuk metode HTTP idempoten (`GET`, `HEAD`, `OPTIONS`, `PUT`, `DELETE`) atau permintaan mutasi yang secara eksplisit disematkan header `X-Safe-Retry: true`, guna mencegah transaksi non-idempoten (seperti mutasi surat atau pemotongan saldo) terulang dua kali.

---

## 5. Pelindung Rute & Otorisasi Antarmuka (`ProtectedRoute`)

Berkas sumber: [frontend/src/components/ProtectedRoute.tsx](file:///d:/Kuliah/joki/radit/PROJEK%20istri%20bg%20givo/frontend/src/components/ProtectedRoute.tsx)

Komponen ini membungkus setiap rute privat dalam aplikasi:
1. **Pemeriksaan Autentikasi:** Jika `isAuthenticated = false`, pengguna dialihkan seketika ke rute `/login`.
2. **Pemeriksaan Hak Akses Peran (`allowedRoles`):**
   - Rute memeriksa apakah peran aktif pengguna (`activeRole`) atau salah satu dari peran yang dimilikinya (`user.roles`) tercantum dalam array `allowedRoles`.
   - Jika pengguna tidak memiliki peran yang diizinkan (misal Guru mencoba membuka `/accounts`), komponen menampilkan layar penolakan akses *Akses Ditolak (403 Forbidden)* dengan tombol kembali ke dasbor utama, tanpa melakukan crash aplikasi.
