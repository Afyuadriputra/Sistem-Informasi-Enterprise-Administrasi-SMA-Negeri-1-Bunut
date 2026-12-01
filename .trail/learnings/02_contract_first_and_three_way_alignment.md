# Learning: Contract-First Development & Three-Way Interface Alignment

## Context & Decision
Pengembangan sistem menerapkan paradigma **Contract-First**, di mana berkas kontrak REST API `contracts/openapi.v1.yaml` (v1.1.0, 49 operasi, 71 skema) dan skema basis data `contracts/database.dbml` (v1.0.0, 18 tabel) menjadi sumber kebenaran tunggal (*single source of truth*) yang mengikat seluruh jalur kerja (Desain, Backend, Frontend).

## Verified Implementation
- Frontend menggenerasi tipe TypeScript otomatis menggunakan `openapi-typescript` ke berkas `frontend/src/types/api.generated.ts`. Seluruh props dan panggilan Axios terikat secara ketat pada tipe hasil generasi ini.
- Backend Django Ninja memvalidasi request body dan mengembalikan response body menggunakan skema Pydantic v2 yang selaras 100% dengan skema OpenAPI.
- Audit tiga arah membuktikan 49 dari 49 operasi kontrak terimplementasi di backend dan terkonsumsi di frontend, dengan 6 endpoint utilitas operasional tambahan di backend.

## What to Watch Out For
- Dilarang keras memodifikasi endpoint backend atau tipe frontend secara sepihak. Setiap perubahan rute, parameter, atau schema wajib diajukan melalui `coordination/CONTRACT_CHANGE_REQUESTS.md` untuk disetujui Coordinator.

## References
- Contract: `contracts/openapi.v1.yaml` (SHA-256: F1618EB801...)
- Frontend: `frontend/src/types/api.generated.ts`
- Tests: `backend/tests/test_contract.py` (PASS), `frontend/tests/contract/contract-alignment.test.ts` (PASS)
- Documentation: `docs/system-knowledge/11_API_CONTRACT_CATALOG.md`, `22_CONTRACT_ALIGNMENT_AUDIT.md`
