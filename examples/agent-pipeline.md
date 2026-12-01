# Example — Agent Pipeline

Topik contoh: "Mengapa subtitle otomatis bisa salah mengenali ucapan?"

1. **Peneliti** mencari sumber tentang automatic speech recognition, noise, aksen, dan kualitas audio. Hasilkan ID R-01 dst. dengan sumber.
2. **Penulis** membuat naskah sesuai durasi dan audiens, mempertahankan ID sumber.
3. **Pemeriksa** memecah klaim dan menilai dukungan sumber. Jika tidak ada bukti, tandai; jangan mengarang.

Contoh serah-terima:

```text
Research brief:
R-01: [klaim] — [sumber]
R-02: [klaim] — [sumber]
Open questions: [hal yang belum terjawab]
```

```text
Draft:
[Hook]
[Isi dengan penanda R-01/R-02]
[CTA]
```

```text
Review:
FC-01 | R-01 | Didukung | [bukti] | Risiko rendah
FC-02 | klaim tanpa sumber | Tidak didukung | — | Hapus atau cari sumber
```
