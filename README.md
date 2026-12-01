# AI Creator Toolkit

Kumpulan panduan, prompt, dan agent modular untuk riset, penulisan konten, pemeriksaan fakta, dan produksi konten YouTube. Repository ini mengemas materi sumber `Ai_skill.zip` dan menambahkan adapter penggunaan untuk Gemini, ChatGPT, serta Google AI Studio.

> Bahasa utama: Indonesia. Materi sumber asli dipertahankan di `docs/original/` agar konteks, istilah, atribusi, dan tautannya tidak hilang.

## Mulai cepat

1. Baca [panduan penggunaan](docs/USAGE.md).
2. Pilih platform:
   - [Gemini](platforms/gemini/README.md)
   - [ChatGPT](platforms/chatgpt/README.md)
   - [Google AI Studio](platforms/ai-studio/README.md)
3. Pilih agent atau skill yang sesuai.
4. Berikan bahan/sumber kepada AI. Jangan meminta AI mengarang data yang tidak tersedia.

## Isi repository

| Lokasi | Isi |
|---|---|
| `docs/original/` | 10 dokumen asli dari arsip yang diberikan |
| `agents/` | Agent Peneliti, Penulis, Pemeriksa |
| `skills/` | Skill modular dengan format `SKILL.md` |
| `prompts/` | Master prompt dan template |
| `platforms/` | Panduan adaptasi per platform |
| `examples/` | Contoh alur kerja |

## Kompatibilitas

- **Gemini:** gunakan `GEMINI.md` sebagai konteks proyek pada workflow yang mendukung file instruksi; atau salin instruksi ke Gemini Gem / percakapan.
- **ChatGPT:** unggah file relevan ke Project atau Knowledge Custom GPT, atau tempel `AGENTS.md`/prompt terkait. ChatGPT tidak otomatis membaca repository GitHub hanya karena URL repository diberikan.
- **Google AI Studio:** gunakan prompt sistem dan file relevan di `platforms/ai-studio/`. AI Studio adalah lingkungan eksperimen prompt/model; ia tidak otomatis memasang struktur skill lokal.

Format `SKILL.md` dalam repository ini adalah format modular yang mudah diadaptasi. Dukungan pemanggilan skill otomatis bergantung pada host/agent yang digunakan. Tidak semua platform memiliki mekanisme skill native yang sama.

## Catatan integrasi penting

1. API key dan token harus disimpan di environment variable atau secret manager, bukan di prompt, source code, atau Git.
2. Periksa lisensi dan dokumentasi upstream sebelum memasang tool pihak ketiga.
3. Panduan sumber dapat berubah seiring waktu. Verifikasi versi, harga, kuota, dan persyaratan terbaru pada situs resmi.
4. Otomatisasi upload konten sebaiknya membuat Draft/Unlisted untuk pemeriksaan manusia sebelum publikasi.

## Validasi lokal

Jalankan:

```bash
python scripts/validate_repository.py
```

## Sumber dan atribusi

Materi asli disusun/dibagikan oleh Tinton Setiawan sesuai keterangan pada masing-masing dokumen. Lihat [indeks sumber](docs/SOURCES.md).

## Status

Versi awal hasil pengemasan dan adaptasi materi yang diberikan. Bukan afiliasi resmi Google, OpenAI, Anthropic, atau proyek open-source yang ditautkan.
