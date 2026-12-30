#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "==> Instalando pacotes necessários (Ubuntu / Zorin OS)..."
sudo apt update
sudo apt install -y \
    i3-wm polybar rofi dunst picom feh kitty \
    python3 python3-gi gir1.2-gtk-3.0 \
    pulseaudio-utils network-manager-gnome \
    xdg-desktop-portal xdg-desktop-portal-gtk

echo "==> Fazendo backup das configurações antigas (se existirem)..."
BACKUP_DIR="$HOME/.config/zorin-i3-backup-$(date +%Y%m%d%H%M%S)"
mkdir -p "$BACKUP_DIR"
for dir in i3 polybar xdg-desktop-portal; do
    if [ -d "$HOME/.config/$dir" ]; then
        cp -r "$HOME/.config/$dir" "$BACKUP_DIR/"
    fi
done

echo "==> Copiando arquivos de configuração..."
mkdir -p "$HOME/.config/i3/scripts" "$HOME/.config/polybar" "$HOME/.config/xdg-desktop-portal"
cp -r "$REPO_DIR/config/i3/"* "$HOME/.config/i3/"
cp -r "$REPO_DIR/config/polybar/"* "$HOME/.config/polybar/"
cp -r "$REPO_DIR/config/xdg-desktop-portal/"* "$HOME/.config/xdg-desktop-portal/"

# Substitui $HOME literal por caminho real do usuário na config do Polybar
sed -i "s|\$HOME|$HOME|g" "$HOME/.config/polybar/config.ini"

chmod +x "$HOME/.config/i3/scripts/"* "$HOME/.config/polybar/launch.sh"

echo "==> Reiniciando xdg-desktop-portal..."
systemctl --user restart xdg-desktop-portal xdg-desktop-portal-gtk 2>/dev/null || true

echo ""
echo "Pronto! Faça logout e entre na sessão 'i3' (ou pressione Super+Shift+R se já estiver no i3)."
echo "Backup anterior salvo em: $BACKUP_DIR"
