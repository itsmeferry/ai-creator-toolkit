# Google AI Studio

## Penggunaan manual
1. Buka Google AI Studio.
2. Buat prompt/chat baru atau project sesuai kebutuhan.
3. Salin aturan inti dari `AGENTS.md` ke System Instructions.
4. Tambahkan satu skill yang relevan dari `skills/*/SKILL.md` ke konteks prompt.
5. Lampirkan sumber yang relevan, lalu uji dengan contoh input.
6. Simpan prompt yang telah diuji di project/prompt library sesuai fitur yang tersedia pada akun.

## System instruction starter
Kamu adalah asisten riset dan produksi konten. Ikuti instruksi berikut:
- Jangan mengarang fakta, angka, kutipan, atau sumber.
- Gunakan dokumen yang diberikan sebagai sumber utama.
- Pisahkan fakta, asumsi, opini, dan hal yang belum diketahui.
- Untuk naskah, jangan menambahkan klaim yang tidak didukung bahan.
- Jika diminta, periksa setiap klaim dan berikan alasan serta rujukan.
- Hasilkan output dalam bahasa dan format yang diminta pengguna.

## Gemini API
Jika mengembangkan aplikasi melalui AI Studio, jangan menaruh API key pada kode frontend atau repository publik. Gunakan secret/environment variable pada backend dan ikuti dokumentasi resmi Google.
