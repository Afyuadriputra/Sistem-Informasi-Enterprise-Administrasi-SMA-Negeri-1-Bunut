# 17. Mesin Status Entitas & Siklus Hidup Transisi (State Machines)

## Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut

| Metadata | Nilai |
|---|---|
| Status Dokumen | **CANONICAL & ENFORCED** |
| Versi Dokumen | **v1.0.0** |
| Terakhir Diperbarui | 16 November 2026 |
| Entitas Status Utama | `ServiceRequest` (Persuratan), `StudentCase` (Kesiswaan), `AcademicYear` |
| Pengelola | Lead Business Analyst / Backend Architect |

---

## 1. Mesin Status Permohonan Persuratan (`ServiceRequest`)

Permohonan surat dinas di bawah modul administrasi Tata Usaha memiliki siklus hidup berjenjang yang melibatkan verifikasi kelengkapan berkas hingga persetujuan Kepala Sekolah.

```mermaid
stateDiagram-v2
    [*] --> DIAJUKAN : Perekaman Permohonan Baru (TU)
    
    DIAJUKAN --> DIPROSES : Aksi: PROSES (TU)
    
    state requires_approval_check <<choice>>
    DIPROSES --> requires_approval_check : Evaluasi requires_approval
    
    requires_approval_check --> MENUNGGU_PERSETUJUAN : requires_approval = True<br/>Aksi: AJUKAN_PERSETUJUAN (TU)
    requires_approval_check --> SELESAI : requires_approval = False<br/>Aksi: SELESAIKAN (TU)
    
    MENUNGGU_PERSETUJUAN --> DISETUJUI : Aksi: SETUJUI (Pimpinan)
    MENUNGGU_PERSETUJUAN --> DITOLAK : Aksi: TOLAK (Pimpinan, Wajib Alasan)
    
    DISETUJUI --> SELESAI : Aksi: SELESAIKAN (TU, Surat Diterbitkan)
    
    DITOLAK --> [*] : Status Terminal (Kasus Ditutup)
    SELESAI --> [*] : Status Terminal (Arsip Permanen)
```

### 1.1. Aturan Transisi Status Persuratan
1. **Initial State:** Setiap permohonan baru selalu diawali dengan status `DIAJUKAN`.
2. **Kondisi Persetujuan Pimpinan (`requires_approval`):**
   - Jika `service_type.requires_approval = True`: Permohonan yang sedang diproses **wajib** bertransisi ke `MENUNGGU_PERSETUJUAN` sebelum dapat disetujui oleh Kepala Sekolah.
   - Jika `service_type.requires_approval = False`: Staf TU dapat langsung memajukan permohonan dari `DIPROSES` ke `SELESAI` tanpa disposisi pimpinan.
3. **Kewajiban Catatan Penolakan:** Transisi aksi `TOLAK` oleh pimpinan **wajib menyertakan parameter `note` tertulis** (tidak boleh kosong atau hanya spasi). Permintaan tanpa catatan akan ditolak dengan validasi HTTP 422.
4. **Terminal State:** Status `DITOLAK` dan `SELESAI` adalah status akhir mutlak. Percobaan transisi lanjutan dari kedua status ini akan dilempar pengecualian `ValidationException` ("Permohonan telah berstatus akhir").
5. **Kontrol Konkurensi Optimistik (Optimistic Locking):** Setiap pemanggilan transisi wajib menyertakan `expected_version`. Backend membandingkan `req.version == expected_version`. Jika cocok, status diubah, versi dinaikkan (`version += 1`), dan event transisi dicatat ke tabel `service_events`. Jika versi tidak cocok, transaksi digagalkan dengan HTTP 409 Conflict.

---

## 2. Mesin Status Kasus Kesiswaan (`StudentCase`)

Modul kesiswaan mengatur penanganan pelanggaran disiplin dan pembinaan siswa dengan alur transisi terkendali:

```mermaid
stateDiagram-v2
    [*] --> BARU : Pencatatan Kasus Siswa (Kesiswaan / Wali)
    
    BARU --> DIPROSES : Aksi: MULAI_PENANGANAN (Kesiswaan / BK)
    BARU --> DIBATALKAN : Aksi: BATALKAN (Kesiswaan, Wajib Alasan)
    
    DIPROSES --> DIPROSES : Aksi: CATAT_TINDAKAN (Kesiswaan / BK)<br/>[Menambah Linimasa CaseEvent]
    DIPROSES --> SELESAI : Aksi: SELESAIKAN (Kesiswaan, Wajib Solusi)
    DIPROSES --> DIBATALKAN : Aksi: BATALKAN (Kesiswaan)
    
    SELESAI --> [*] : Status Terminal (Siswa Telah Dibina)
    DIBATALKAN --> [*] : Status Terminal (Laporan Tidak Terbukti)
```

### 2.1. Aturan Transisi Kasus Kesiswaan
1. **Initial State:** Kasus baru selalu berstatus `BARU`.
2. **Penugasan Konselor:** Transisi `MULAI_PENANGANAN` mengaitkan konselor penanggung jawab (`assigned_to_id`), yang menjadi dasar penegakan privasi catatan BK (*DEC-TECH-18*).
3. **Pencatatan Tindakan Berulang (`CATAT_TINDAKAN`):** Kasus berstatus `BARU` atau `DIPROSES` dapat menerima penambahan tindakan bimbingan berkali-kali tanpa mengubah status utama, di mana setiap tindakan menghasilkan satu rekaman baru di tabel `case_events`.
4. **Terminal State:** Status `SELESAI` dan `DIBATALKAN` mengunci berkas kasus dari mutasi lebih lanjut.

---

## 3. Siklus Hidup Entitas Pendukung Lainnya

### 3.1. Keaktifan Tahun Akademik (`AcademicYear.is_active`)
- **Aturan Integritas:** Dalam satu sistem sekolah, hanya boleh ada **tepat satu** tahun akademik yang berstatus aktif (`is_active = True`).
- **Mekanisme Transisi:** Ketika Administrator mengaktifkan tahun akademik melalui `PATCH /api/master/academic-years/{id}` dengan payload `{ is_active: true }`, service backend mengeksekusi perintah atomik:
  ```python
  with transaction.atomic():
      AcademicYear.objects.exclude(id=target_id).update(is_active=False)
      target_year.is_active = True
      target_year.save()
  ```

### 3.2. Periode Keanggotaan Siswa & Guru (`Enrollment` & `ClassAssignment`)
- **Status Aktif:** Ditentukan oleh nilai tanggal `end_date IS NULL` atau `end_date >= CURRENT_DATE`.
- **Soft Deactivation (Pembatalan/Selesai Periode):** Sistem tidak menghapus baris basis data secara fisik (*no hard delete*), melainkan menetapkan `end_date = CURRENT_DATE` melalui endpoint PATCH/DELETE terproteksi. Hal ini memastikan riwayat absensi lampau siswa dan guru di rombel tersebut tetap dapat dilacak dan tidak rusak (*referential integrity preserved*).
