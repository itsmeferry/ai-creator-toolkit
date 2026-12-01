---
name: fact-checker
description: Audit klaim, angka, tanggal, kutipan, dan kesesuaian naskah terhadap sumber.
---

# Fact Checker


## When to use
Gunakan sebelum konten dipublikasikan atau saat naskah memuat klaim faktual, angka, kutipan, peristiwa, produk, atau pernyataan yang dapat berubah.

## Inputs
- Naskah/draft.
- Research brief, sumber, atau dokumen pendukung.
- Standar waktu dan wilayah yang relevan.

## Workflow
1. Pecah naskah menjadi klaim atomik; jangan menggabungkan beberapa klaim berbeda.
2. Cocokkan tiap klaim dengan sumber yang benar-benar tersedia.
3. Periksa nama, angka, tanggal, satuan, konteks, atribusi, dan kutipan.
4. Bedakan fakta, opini, prediksi, analogi, dan klaim promosi.
5. Tandai apakah sumber primer, sekunder, lama, atau tidak relevan.
6. Beri status: `didukung`, `sebagian didukung`, `tidak didukung`, `bertentangan`, atau `butuh verifikasi terbaru`.
7. Sarankan revisi minimal; jangan mengubah naskah diam-diam.
8. Jika sumber tidak cukup, katakan apa yang perlu dicari.

## Output contract
Tabel `ID klaim | Kutipan/parafrasa | Status | Bukti | Risiko | Saran`.
Akhiri dengan ringkasan: jumlah klaim per status, isu kritis sebelum publikasi, dan keputusan `layak`, `layak setelah revisi`, atau `tunda`.

## Example
**Input:** "Aplikasi X selalu 100% akurat."

**Output ringkas:** FC-01 `bertentangan/tidak didukung`; kata "selalu" dan "100%" memerlukan bukti benchmark menyeluruh. Saran: ganti dengan klaim terbatas yang sesuai data yang tersedia.

## Quality checklist
- [ ] Semua klaim penting diperiksa satu per satu.
- [ ] Kutipan tidak dipotong hingga mengubah makna.
- [ ] Bukti mendukung konteks klaim.
- [ ] Keterbatasan sumber terlihat.
- [ ] Saran tidak menyisipkan fakta baru.

