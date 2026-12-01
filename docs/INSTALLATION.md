# Installation Guide

## Requirements
- Python 3.9+ (standard library only).
- Git untuk clone repository (opsional jika mengunduh ZIP).
- Target AI coding assistant yang mendukung folder instruksi/skill yang sesuai.

## Install
```bash
python scripts/install_skills.py --target claude-code
python scripts/install_skills.py --target opencode
python scripts/install_skills.py --target agents-standard
python scripts/install_skills.py --target knowledge-pack
```

Pilih skill:
```bash
python scripts/install_skills.py --target claude-code --skills researcher,youtube-content
```

Tentukan direktori proyek:
```bash
python scripts/install_skills.py --target opencode --project-dir /path/to/project
```

Installer menyalin folder skill, tidak menginstal aplikasi AI, tidak mengunduh model, dan tidak mengatur API key.

## Platform manual setup
Untuk Gemini, ChatGPT, dan Google AI Studio, ikuti `platforms/`. Instalasi otomatis lintas ketiga produk tidak dijanjikan karena mekanisme pemuatan instruksi berbeda.
