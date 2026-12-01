# AI Creator Toolkit

Kumpulan sistem **AI Agent**, **Modular Skills**, dan **Master Prompt** siap pakai untuk mempercepat riset, penulisan skrip, pengecekan fakta, hingga otomatisasi konten di **Google Gemini**, **ChatGPT**, **Google AI Studio**, dan **Terminal CLI**.

---

## Daftar Skill & Agent di Dalam Toolkit

### 1. Modular Skills (`skills/`)
* **`youtube-content` (`skills/youtube-content/SKILL.md`)** — Merancang konsep video YouTube dari nol: ide judul click-worthy, hook 15 detik pertama, struktur pembahasan, deskripsi SEO, hingga strategi retensi penonton.
* **`researcher` (`skills/researcher/SKILL.md`)** — Melakukan riset mendalam pada suatu topik, mengumpulkan sudut pandang unik, data pendukung, dan merangkum referensi terstruktur sebelum penulisan dimulai.
* **`script-writer` (`skills/script-writer/SKILL.md`)** — Mengubah hasil riset menjadi naskah video atau konten narasi yang mengalir alami, engaging, dan sesuai gaya bahasa target audiens.
* **`fact-checker` (`skills/fact-checker/SKILL.md`)** — Memverifikasi klaim, angka, tanggal, dan sumber informasi di dalam draf skrip untuk mencegah misinformasi sebelum konten dipublikasikan.
* **`prompt-architect` (`skills/prompt-architect/SKILL.md`)** — Menyusun, mengoptimalkan, dan merakit ulang prompt kompleks menggunakan kerangka Master Prompt agar output AI lebih presisi dan konsisten.

### 2. Multi-Agent Roles (`agents/`)
* **Agent Peneliti (`agents/peneliti.md`)** — Bertugas menggali data mentah, tren topik, dan referensi utama.
* **Agent Penulis (`agents/penulis.md`)** — Bertugas menyusun kerangka dan menulis draf penuh berdasarkan laporan dari Peneliti.
* **Agent Pemeriksa (`agents/pemeriksa.md`)** — Bertugas mengaudit akurasi fakta, alur logika, dan kualitas akhir sebelum rilis.

### 3. Arsip Panduan & Referensi (`docs/original/`)
* **Master Prompt & Otomatisasi:** Panduan lengkap Master Prompt Gemini, YouTube Agent Skill, dan alur otomatisasi YouTube.
* **Produksi Video & AI Tools:** Panduan 7 tahap pembuatan video animasi AI, OpenJarvis, serta daftar 7 tools AI open-source pilihan.
* **Integrasi CLI & MCP:** Panduan instalasi skill di Claude Code (Windows/Linux), pembuatan 3 agent di OpenCode, dan integrasi MCP Instagram.

---

## Cara Install & Penggunaan per Platform

### Opsi 1: Install Otomatis 1-Baris (Termux / Linux / macOS)
Jalankan perintah ini di terminal untuk otomatis meng-clone repositori, memasang skill ke **Claude Code**, **Gemini CLI**, dan **OpenCode**, sekaligus menyiapkan file siap tempel di folder `~/ai-creator-toolkit-ready/`:

```bash
curl -fsSL https://raw.githubusercontent.com/itsmeferry/ai-creator-toolkit/main/install.sh | bash
```

---

### Opsi 2: Install Manual via `git clone` (Semua Terminal & OS)

1. **Clone repositori ini ke perangkat kamu:**
   ```bash
   git clone https://github.com/itsmeferry/ai-creator-toolkit.git
   cd ai-creator-toolkit
   ```

2. **Pasang ke masing-masing CLI sesuai yang kamu pakai:**
   * **Claude Code (Linux / macOS / Termux):**
     ```bash
     mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/
     ```
   * **Claude Code (Windows PowerShell):**
     ```powershell
     New-Item -ItemType Directory -Force -Path "$HOME\.claude\skills"
     Copy-Item -Recurse -Force "skills\*" "$HOME\.claude\skills\"
     ```
   * **Gemini CLI:**
     ```bash
     mkdir -p ~/.gemini && cp GEMINI.md ~/.gemini/GEMINI.md
     ```
   * **OpenCode:**
     ```bash
     mkdir -p ~/.config/opencode && cp AGENTS.md ~/.config/opencode/AGENTS.md
     ```

---

### Opsi 3: Google Gemini (Gemini Gems & Gemini Web)

* **Cara Cepat via `git clone` (1-File Bundle):**
  1. Clone repositori di terminal, lalu buka file `bundles/gemini-gems-all-in-one.md`.
  2. Buka [gemini.google.com](https://gemini.google.com) > **Explore Gems** > **New Gem**.
  3. Tempel seluruh isi `bundles/gemini-gems-all-in-one.md` ke kolom **Instructions**, lalu klik **Save**.
* **Cara Tanpa Terminal:**
  1. Buka folder [`bundles/gemini-gems-all-in-one.md`](bundles/gemini-gems-all-in-one.md) langsung di GitHub ini dan klik tombol **Copy raw file**.
  2. Tempel ke kolom **Instructions** di Gemini Gems baru kamu.

---

### Opsi 4: ChatGPT (Custom GPT & ChatGPT Projects)

1. Clone repositori (`git clone https://github.com/itsmeferry/ai-creator-toolkit.git`) atau buka file [`bundles/chatgpt-gpt-all-in-one.md`](bundles/chatgpt-gpt-all-in-one.md) di browser.
2. **Untuk Custom GPT:** Buka **Explore GPTs** > **Create** > tab **Configure**, lalu tempel isi file tersebut ke kolom **Instructions**.
3. **Untuk ChatGPT Projects:** Buat **New Project** > **Add instructions**, lalu tempel isi file yang sama.
4. *(Opsional)* Unggah seluruh file `.md` dari folder `skills/` dan `agents/` ke bagian **Knowledge / Files** agar ChatGPT bisa membaca tiap modul secara terpisah.

---

### Opsi 5: Google AI Studio

1. Clone repositori atau salin isi file [`bundles/ai-studio-system-prompt.md`](bundles/ai-studio-system-prompt.md).
2. Buka [aistudio.google.com](https://aistudio.google.com) > **Create new prompt**.
3. Klik kotak **System instructions** di bagian atas, tempel seluruh isi file tadi, lalu klik **Save**.
4. **Rekomendasi Pengaturan Temperature:**
   * `0.2 – 0.4` saat memakai skill `researcher` dan `fact-checker` agar hasil akurat.
   * `0.7 – 0.9` saat memakai skill `script-writer` dan `youtube-content` agar ide lebih kreatif.
