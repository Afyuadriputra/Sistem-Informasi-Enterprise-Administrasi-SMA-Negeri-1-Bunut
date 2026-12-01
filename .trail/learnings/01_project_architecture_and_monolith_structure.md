# Learning: Modular Monolith Architecture & Granian ASGI Runner

## Context & Decision
Sistem Informasi Enterprise Administrasi SMA Negeri 1 Bunut dikembangkan menggunakan pola arsitektur **Modular Monolith Django Ninja** di backend dan **SPA React TypeScript (Atomic Design)** di frontend.
Arsitektur modular monolith dipilih daripada microservices karena sekolah membutuhkan integritas transaksi basis data lokal tingkat tinggi (`@transaction.atomic`), ketiadaan overhead jaringan antar-layanan, serta kemudahan pemeliharaan pada server on-premise atau VPS tunggal.

## Verified Implementation
- Backend terbagi menjadi 7 modul domain terisolasi di `backend/apps/`: `core`, `accounts`, `master_data`, `attendance`, `student_affairs`, `administration`, `reports`.
- Server HTTP backend menggunakan **Granian 2.8.8 ASGI Runner** (berbasis Rust) dengan antarmuka `asginl`, memberikan konkurensi tinggi dan latensi sub-milidetik.
- Seluruh endpoint API dipusatkan di `backend/config/api.py` dengan penanganan exception terstandarisasi (`ApiErrorEnvelope`).

## What to Watch Out For
- Jangan pernah mengimpor model ORM atau service secara melingkar (*circular imports*). Modul transaksional (`attendance`, `student_affairs`, `administration`) hanya boleh bergantung pada entitas inti `core`, `accounts`, dan `master_data`.
- Selalu gunakan Granian sebagai default runner lokal. Server bawaan Django (`runserver`) hanya diizinkan sebagai fallback sementara.

## References
- Source: `backend/config/settings.py`, `backend/config/api.py`
- Test: `backend/tests/test_real_http_granian.py` (PASS)
- Documentation: `docs/system-knowledge/03_SYSTEM_ARCHITECTURE.md`, `07_BACKEND_ARCHITECTURE.md`
