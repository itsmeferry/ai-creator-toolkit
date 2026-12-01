---
name: prompt-architect
description: Ubah ide singkat menjadi prompt operasional dengan enam anatomi prompt.
---

# Prompt Architect


## When to use
Gunakan saat pengguna meminta prompt yang lebih jelas, lengkap, reusable, atau siap dipakai pada model/platform tertentu.

## Six-part prompt anatomy
1. **Role** — peran/kompetensi yang relevan.
2. **Task** — tindakan spesifik dan hasil utama.
3. **Context** — latar belakang, audiens, bahan, batasan, dan asumsi.
4. **Reasoning** — tahapan kerja yang dapat dijelaskan, bukan permintaan membuka chain-of-thought privat.
5. **Stop Conditions** — batas ruang lingkup, kondisi cukup, dan kapan harus bertanya.
6. **Output** — format, struktur, bahasa, dan kriteria kualitas.

## Workflow
1. Pahami tujuan dan platform target.
2. Identifikasi input yang tersedia dan detail penting yang hilang.
3. Buat prompt yang memisahkan instruksi, konteks, data, dan output.
4. Tambahkan guardrail anti-halusinasi, aturan sumber, dan penanganan ketidakpastian.
5. Sesuaikan format dengan target (Gemini, ChatGPT, Google AI Studio, atau tool lain).
6. Sertakan placeholder yang mudah diganti.
7. Tambahkan cara uji dan kriteria keberhasilan jika prompt dipakai berulang.

## Output contract
Berikan:
- Ringkasan tujuan prompt.
- Prompt final dalam code block siap salin.
- Penjelasan enam bagian.
- Placeholder yang perlu diisi.
- Test case singkat dan expected behavior.

## Example
**Input:** "Buat AI bantu bikin kalender konten kopi lokal."

**Output ringkas:** Prompt dengan Role Content Strategist; Task kalender 30 hari; Context brand/audiens/kapasitas; Reasoning berupa langkah perencanaan; Stop Conditions agar tidak mengarang data; Output tabel mingguan plus KPI asumsi.

## Quality checklist
- [ ] Instruksi dapat dieksekusi.
- [ ] Konteks dan output jelas.
- [ ] Batasan dan kondisi berhenti eksplisit.
- [ ] Tidak meminta model mengungkap chain-of-thought privat.
- [ ] Ada cara evaluasi hasil.

