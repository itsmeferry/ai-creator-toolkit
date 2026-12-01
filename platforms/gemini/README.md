# Gemini Setup

## Project context
1. Buka folder proyek yang akan dikerjakan.
2. Gunakan `GEMINI.md` di root sebagai instruksi konteks untuk workflow/klien yang membaca file tersebut.
3. Salin skill relevan dari `skills/<nama>/SKILL.md` ke konteks percakapan atau file proyek.
4. Sertakan sumber/dokumen yang diperlukan; jangan menganggap Gemini telah mengakses isi repository hanya karena URL disebutkan.

## Suggested prompt
```text
Gunakan instruksi proyek GEMINI.md. Untuk tugas ini, ikuti skill:
[researcher | script-writer | fact-checker | youtube-content | prompt-architect]
Baca SKILL.md yang relevan jika file tersedia. Nyatakan keterbatasan akses dan jangan mengarang sumber.
```

## Compatibility note
`GEMINI.md` adalah file instruksi proyek yang dapat digunakan pada workflow yang mendukung konteks file. Dukungan otomatis bergantung pada aplikasi/agent Gemini yang dipakai. Untuk Gemini web, tempel instruksi atau unggah file sebagai konteks.
