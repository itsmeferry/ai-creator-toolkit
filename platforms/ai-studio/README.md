# Google AI Studio Setup

1. Buka Google AI Studio dan buat prompt/project baru.
2. Salin isi `system-instructions.md` ke bagian System Instructions.
3. Tambahkan file `SKILL.md` yang relevan sebagai konteks bila fitur file tersedia; atau tempel instruksinya.
4. Uji dengan contoh dari `examples/skill-smoke-tests.md`.
5. Simpan prompt/configuration sesuai opsi ekspor yang tersedia pada UI saat ini.

Batasan: repository ini tidak membuat API key, tidak menghubungkan project Google Cloud, dan tidak mengaktifkan deployment. Untuk penggunaan API, kelola key melalui secret manager/environment variable dan jangan commit ke Git.
