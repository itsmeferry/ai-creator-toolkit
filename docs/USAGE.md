# Panduan Penggunaan

## Alur umum
1. Tentukan tujuan: riset, naskah, audit fakta, strategi YouTube, atau pembuatan prompt.
2. Sediakan bahan: tautan, transkrip, catatan, data analitik, atau dokumen.
3. Pilih skill terkait di `skills/`.
4. Jalankan agent secara berurutan bila tugas membutuhkan beberapa tahap.
5. Tinjau semua fakta, hak penggunaan media, dan output akhir.

## Pipeline Peneliti → Penulis → Pemeriksa
- Peneliti: kumpulkan fakta, catat sumber, dan tulis hal yang belum diketahui.
- Penulis: ubah bahan terverifikasi menjadi draft tanpa menambahkan klaim baru.
- Pemeriksa: cocokkan klaim draft terhadap bahan dan tandai yang tidak didukung.

## Menggunakan skill
Setiap direktori skill berisi `SKILL.md`. Pada host yang mendukung skill, pasang sesuai dokumentasi host. Pada host yang tidak mendukung pemuatan skill, unggah atau tempel isi file tersebut sebagai instruksi.

## Penanganan data
- Jangan masukkan data pribadi sensitif yang tidak diperlukan.
- Hapus kredensial dari dokumen sebelum mengunggah.
- Simpan API key di environment variable, misalnya `GEMINI_API_KEY`, bukan di repository.
