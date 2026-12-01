#!/usr/bin/env bash
set -e

REPO_URL="https://github.com/itsmeferry/ai-creator-toolkit.git"
INSTALL_DIR="$HOME/.ai-creator-toolkit"
READY_DIR="$HOME/ai-creator-toolkit-ready"

echo "=== Menginstall AI Creator Toolkit ==="

if [ -d "$INSTALL_DIR/.git" ]; then
  git -C "$INSTALL_DIR" pull -q origin main
else
  rm -rf "$INSTALL_DIR"
  git clone -q "$REPO_URL" "$INSTALL_DIR"
fi

# Install otomatis ke Claude Code, Gemini CLI, dan OpenCode
mkdir -p "$HOME/.claude/skills" "$HOME/.gemini" "$HOME/.config/opencode"
cp -r "$INSTALL_DIR/skills/"* "$HOME/.claude/skills/"
cp "$INSTALL_DIR/GEMINI.md" "$HOME/.gemini/GEMINI.md"
cp "$INSTALL_DIR/AGENTS.md" "$HOME/.config/opencode/AGENTS.md"

# Siapkan bundle 1-file untuk Gemini Web, ChatGPT, dan AI Studio
mkdir -p "$READY_DIR"
cp "$INSTALL_DIR/bundles/"* "$READY_DIR/"

echo "Selesai! Terpasang otomatis di:"
echo "- Claude Code  : ~/.claude/skills/"
echo "- Gemini CLI   : ~/.gemini/GEMINI.md"
echo "- OpenCode     : ~/.config/opencode/AGENTS.md"
echo "- Web Platform : ~/ai-creator-toolkit-ready/"
