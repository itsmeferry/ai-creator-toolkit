# ChatGPT Setup

ChatGPT tidak otomatis memuat file SKILL.md hanya karena repository GitHub tersedia.

## Option A — ChatGPT Project
1. Buat Project.
2. Unggah `AGENTS.md`, `docs/SKILL-CATALOG.md`, dan skill yang dibutuhkan (file `SKILL.md`).
3. Tempel instruksi dari `AGENTS.md` ke Project instructions.
4. Mulai chat dengan menyebut nama skill yang ingin digunakan.

## Option B — Custom GPT
1. Buat/konfigurasi GPT sesuai fitur yang tersedia pada akun.
2. Masukkan ringkasan aturan ke Instructions.
3. Unggah dokumen skill sebagai Knowledge.
4. Uji menggunakan `examples/skill-smoke-tests.md`.

## Prompt starter
```text
Gunakan skill [nama-skill] dari file Knowledge. Ikuti workflow dan output contract.
Jangan mengklaim membaca sumber eksternal yang tidak tersedia. Nyatakan asumsi dan keterbatasan.
```

Batasan: unggah file dan kemampuan Projects/GPT mengikuti batas akun dan fitur produk saat digunakan. Skill di sini adalah instruksi reusable, bukan plugin/action otomatis.
