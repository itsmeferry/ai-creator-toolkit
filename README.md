# ✨ AI Creator Toolkit
### A modular toolkit of AI skills, agents, prompts, and creator workflows.

[![Skills](https://img.shields.io/badge/skills-5-6C5CE7?style=flat-square)](skills/)
[![Platforms](https://img.shields.io/badge/platforms-Gemini%20%7C%20ChatGPT%20%7C%20AI%20Studio-4285F4?style=flat-square)](platforms/)
[![License](https://img.shields.io/badge/license-see%20notices-lightgrey?style=flat-square)](LICENSE-NOTICE.md)

**AI Creator Toolkit** membantu kreator mengubah ide menjadi konten yang terencana, berbasis sumber, terverifikasi, dan siap diproduksi. Repository ini mengemas lima skill modular, tiga agent kerja, prompt template, workflow YouTube/video, serta panduan integrasi lintas platform.

> Prinsip utama: AI membantu mempercepat proses; manusia tetap memeriksa fakta, hak penggunaan, kualitas, dan keputusan publikasi.

## 🚀 Apa yang ada di dalamnya?

| Komponen | Isi | Kegunaan |
|---|---|---|
| **5 Skills** | Researcher, Script Writer, Fact Checker, YouTube Content, Prompt Architect | Instruksi modular yang dapat dipakai ulang |
| **3 Agents** | Peneliti, Penulis, Pemeriksa | Alur kerja berurutan dari riset sampai pemeriksaan |
| **Platform Guides** | Gemini, ChatGPT, Google AI Studio | Cara adaptasi instruksi untuk tiap platform |
| **Creator Workflows** | YouTube, video animasi, Instagram analytics | Referensi proses produksi |
| **Prompt Library** | Master prompt template dan contoh | Mempercepat pembuatan instruksi AI |
| **Installer & Validator** | Installer lokal dan pemeriksaan struktur | Memasang skill dan memvalidasi paket |

## 🧩 Skill Catalog

### 01 — Researcher
**Riset topik, pengumpulan sumber, dan pencatatan bukti.**

- Mengubah topik menjadi pertanyaan riset yang terarah.
- Mengumpulkan sumber primer dan sekunder yang relevan.
- Mencatat klaim, tautan, tanggal, dan konteks sumber.
- Menandai informasi yang belum jelas atau saling bertentangan.
- Menghasilkan research brief yang bisa diteruskan ke Script Writer.

**Gunakan ketika:** menyiapkan video edukasi, membahas isu terkini, mencari latar belakang topik, atau membutuhkan bahan sebelum menulis.

📂 `skills/researcher/`

### 02 — Script Writer
**Mengubah brief menjadi naskah yang menarik tanpa mengarang fakta.**

- Menentukan audiens, tujuan, platform, dan durasi.
- Menyusun hook, alur isi, transisi, dan CTA.
- Menjaga gaya bahasa sesuai brief.
- Menghubungkan klaim faktual ke ID sumber dari Researcher.
- Memberi penanda visual, B-roll, atau arahan produksi bila diminta.

**Gunakan ketika:** membuat naskah YouTube, Shorts, Reels, TikTok, voice-over, atau materi presentasi.

📂 `skills/script-writer/`

### 03 — Fact Checker
**Memeriksa akurasi naskah dan menandai klaim berisiko.**

- Memecah naskah menjadi klaim yang dapat diperiksa.
- Mencocokkan klaim dengan sumber yang tersedia.
- Menandai status: didukung, sebagian didukung, tidak didukung, atau perlu sumber terbaru.
- Mendeteksi angka, tanggal, kutipan, dan generalisasi yang tidak punya dukungan.
- Memberi rekomendasi koreksi tanpa mengubah naskah diam-diam.

**Gunakan ketika:** sebelum publikasi, ketika memakai statistik, berita, kutipan, atau klaim produk/layanan.

📂 `skills/fact-checker/`

### 04 — YouTube Content
**Mendukung proses YouTube dari riset sampai evaluasi channel.**

- Ide dan analisis pola konten (`/yt-viral`).
- Perencanaan jadwal (`/yt-plan`).
- Naskah dan paket judul/thumbnail (`/yt-script`, `/yt-package`).
- Review transkrip, SEO, dan chapter (`/yt-edit`, `/yt-seo`, `/yt-chapters`).
- Ide Shorts, retensi, komentar, dan audit (`/yt-shorts`, `/yt-retention`, `/yt-comment`, `/yt-audit`).

**Gunakan ketika:** menyusun kalender konten, mengoptimalkan metadata, mengolah transkrip, atau mengevaluasi performa. Analisis metrik membutuhkan data channel yang diberikan pengguna atau konektor yang benar-benar tersedia.

📂 `skills/youtube-content/`

### 05 — Prompt Architect
**Membangun prompt terstruktur berdasarkan enam anatomi prompt.**

- **Role:** peran dan kompetensi AI.
- **Task:** tugas dan hasil yang diinginkan.
- **Context:** latar belakang, audiens, dan batasan.
- **Reasoning:** tahapan kerja yang dapat dijelaskan dan diperiksa.
- **Stop Conditions:** batas selesai dan kondisi berhenti.
- **Output:** format hasil, struktur, dan kriteria kualitas.

**Gunakan ketika:** mengubah ide singkat menjadi prompt siap pakai untuk teks, gambar, video, coding, riset, dan workflow.

📂 `skills/prompt-architect/`

## 🤖 Agent Team: Peneliti → Penulis → Pemeriksa

| Agent | Tanggung jawab | Hasil |
|---|---|---|
| **Peneliti** | Mengumpulkan bahan dan sumber; menandai ketidakpastian | Research brief |
| **Penulis** | Menyusun naskah berdasarkan brief tanpa menambah fakta | Draft naskah |
| **Pemeriksa** | Memeriksa klaim terhadap brief dan sumber | Laporan pemeriksaan |

Alur ini mengikuti konsep agent dalam panduan OpenCode yang disertakan. Lihat `agents/` untuk instruksi lengkap dan `examples/agent-pipeline.md` untuk contoh serah-terima.

## ⚡ Quick Start

### 1. Unduh repository
```bash
git clone https://github.com/itsmeferry/ai-creator-toolkit.git
cd ai-creator-toolkit
```

### 2. Lihat katalog skill
```bash
python scripts/list_skills.py
```

### 3. Validasi repository
```bash
python scripts/validate_repository.py
```

### 4. Pasang skill untuk tool yang didukung installer
```bash
python scripts/install_skills.py --target claude-code
```
Installer juga mendukung `opencode`, `agents-standard`, dan `knowledge-pack`. Lihat `docs/INSTALLATION.md`.

## 🧰 Installer: target yang tersedia

| Target | Hasil pemasangan | Catatan |
|---|---|---|
| `claude-code` | `.claude/skills/` | Format folder skill dengan `SKILL.md` |
| `opencode` | `.opencode/skills/` | Format folder skill dengan `SKILL.md` |
| `agents-standard` | `.agents/skills/` | Folder skill format terbuka; dukungan bergantung pada klien |
| `knowledge-pack` | `dist/knowledge-pack/` | Bundel Markdown untuk unggah/manual import |
| `all` | Semua target di atas | Tidak memasang aplikasi atau dependency eksternal |

Contoh memasang skill tertentu:
```bash
python scripts/install_skills.py --target claude-code --skills researcher,script-writer
```

## 🌐 Integrasi Platform

- **Gemini:** gunakan `GEMINI.md` sebagai konteks proyek pada workflow yang membacanya; panduan adaptasi ada di `platforms/gemini/`.
- **ChatGPT:** gunakan instruksi proyek atau unggah bundel knowledge ke GPT/Project yang mendukung file. Skill tidak otomatis terpasang sebagai fitur native ChatGPT.
- **Google AI Studio:** salin system instruction dari `platforms/ai-studio/` ke pengaturan instruksi sistem; sertakan file skill yang relevan sebagai konteks bila diperlukan.

Lihat [Platform Setup](platforms/README.md). Integrasi ini adalah paket instruksi dan materi; bukan koneksi otomatis ke API atau akun platform.

## 📚 Repository Map

```text
.
├── README.md
├── AGENTS.md
├── GEMINI.md
├── toolkit.json
├── skills/
│   ├── researcher/
│   ├── script-writer/
│   ├── fact-checker/
│   ├── youtube-content/
│   └── prompt-architect/
├── agents/
├── prompts/
├── examples/
├── platforms/
├── docs/
│   ├── original/       # 10 dokumen sumber, dipertahankan
│   ├── SKILL-CATALOG.md
│   ├── INSTALLATION.md
│   ├── USAGE.md
│   └── SOURCES.md
├── scripts/
└── .github/workflows/
```

## 🔒 Safety & Responsible Use

- Jangan commit API key, token, password, cookie, atau file `.env`.
- Periksa lisensi model, dataset, footage, musik, dan aset sebelum publikasi.
- Jangan menganggap output AI sebagai fakta tanpa verifikasi.
- Untuk YouTube automation, gunakan alur draft/unlisted dan tinjau hasil sebelum publish.
- Hormati privasi dan ketentuan platform ketika mengakses analytics atau data pengguna.

Baca [SECURITY.md](SECURITY.md) dan [LICENSE-NOTICE.md](LICENSE-NOTICE.md).

## 🗺️ Roadmap

- [x] Lima skill modular dengan `SKILL.md`.
- [x] Contoh input/output dan kriteria evaluasi tiap skill.
- [x] Katalog skill dan installer lokal.
- [x] Panduan Gemini, ChatGPT, dan Google AI Studio.
- [x] Validator repository dan GitHub Actions.
- [ ] Uji kompatibilitas lintas versi aplikasi AI secara berkala.
- [ ] Tambahkan adapter platform berdasarkan dukungan resmi yang terverifikasi.

## 🤝 Contributing

Pull request dan issue dipersilakan. Sertakan contoh input/output, langkah reproduksi, dan sumber bila menambahkan klaim faktual. Jangan memasukkan kredensial atau data pribadi.

---
**Built for creators who want better workflows, not just more prompts.**
