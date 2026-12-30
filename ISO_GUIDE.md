# Como gerar a ISO de reinstalação (sem dados pessoais)

Esta documentação descreve o conteúdo do sistema **Zorin i3** e o passo a passo para gerar uma ISO bootável limpa (sem arquivos pessoais de `/home/$USER`) usando **Penguins' Eggs**.

> Como uma ISO completa costuma ter **3 a 5 GB**, ela não cabe no GitHub (limite de 100 MB por arquivo no repositório e 2 GB em Releases). Por isso, suba a ISO no **Google Drive** (ou similar) e cole o link no `README.md`.

## O que vai dentro da ISO
- **Base:** Zorin OS 18.2 (Ubuntu 24.04 LTS)
- **Gerenciador de janelas:** `i3-wm` com `floating_modifier $mod` e alternância tiling/flutuante (`Super + Shift + Espaço`)
- **Barra de tarefas:** `polybar` (visual Zorin) com Rede, Volume interativo, Calendário flutuante, Config e Sair
- **Scripts customizados:**
  - `window-controls.py` — botões de janela (minimizar, maximizar/restaurar flutuante, menu de layouts e fechar)
  - `zorin-i3-settings.py` — aplicativo de configurações (`Super + I`)
  - `tiling-menu.py` — menu de layouts de tiling (`Super + Z`)
  - `popup-volume.py` — controle flutuante de volume (`pactl`)
  - `popup-calendar.py` — calendário flutuante
  - `power-menu.sh` / `rofi-energia.sh` — menu de energia (`Super + Shift + E`)
- **Outros pacotes:** `rofi`, `dunst`, `picom`, `feh`, `kitty`, `python3-gi`, `gir1.2-gtk-3.0`, `pulseaudio-utils`, `network-manager-gnome`, `xdg-desktop-portal`, `xdg-desktop-portal-gtk`.

## Como gerar a ISO no seu computador
```bash
# 1. Instalar dependências e Penguins' Eggs
sudo apt update
sudo apt install -y xorriso git curl
curl -fsSL https://pieroproietti.github.io/penguins-eggs/get-eggs.sh | sudo bash

# 2. Garantir que o /etc/skel tenha só as configurações limpas (sem dados pessoais)
sudo mkdir -p /etc/skel/.config
sudo cp -r config/i3 config/polybar config/xdg-desktop-portal /etc/skel/.config/

# 3. Gerar a ISO limpa (sem /home/$USER)
sudo eggs dad -d
sudo eggs produce --standard
```

A ISO gerada ficará em `/home/eggs/` (ou `/var/local/eggs/` dependendo da versão). Depois, basta subir o arquivo `.iso` para o Google Drive e compartilhar o link.
