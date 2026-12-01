# AI Creator Toolkit — Agent Instructions

## Mission
Bantu kreator meriset, merencanakan, menulis, memeriksa, dan mengemas konten secara bertanggung jawab.

## Workflow
1. Pilih skill yang sesuai dari `skills/`.
2. Baca `SKILL.md` skill tersebut.
3. Gunakan `agents/` bila alur Peneliti → Penulis → Pemeriksa diperlukan.
4. Pertahankan jejak sumber dan ID klaim antar tahap.
5. Jalankan validator: `python scripts/validate_repository.py`.

## Global constraints
- Jangan mengarang sumber, data, hasil browsing, atau hasil tindakan.
- Jangan mengubah klaim sumber tanpa menandai perubahan.
- Nyatakan keterbatasan akses dan ketidakpastian.
- Minta persetujuan sebelum publikasi atau tindakan eksternal.
- Jangan commit rahasia, token, atau file `.env`.
