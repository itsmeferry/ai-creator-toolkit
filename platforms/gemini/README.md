# Gemini

## Cara pakai
1. Buka Gemini atau lingkungan pengembangan yang mendukung instruksi proyek.
2. Untuk percakapan biasa, unggah `GEMINI.md`, `AGENTS.md`, dan skill yang relevan sebagai konteks atau tempel instruksinya.
3. Untuk Gemini CLI/workspace yang mendukung `GEMINI.md`, letakkan file tersebut di root proyek.
4. Berikan bahan sumber dan minta output sesuai skill.

## Prompt awal
Baca instruksi proyek pada `GEMINI.md` dan `AGENTS.md`. Pilih skill yang paling sesuai dari folder `skills/`. Sebelum menyusun jawaban, jelaskan bahan yang tersedia dan informasi yang masih kurang. Jangan mengarang fakta atau sumber.

## API
Untuk aplikasi berbasis Gemini API, gunakan dokumentasi resmi Google AI for Developers. Simpan kredensial di environment variable `GEMINI_API_KEY`; jangan commit file `.env`.
