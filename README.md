# Zorin i3 Dotfiles

Configuração leve do **i3wm + Polybar** inspirada no **Zorin OS**, pronta para instalar em qualquer Ubuntu/Zorin OS limpo — **sem dados pessoais**.

## O que está incluído
- **i3wm (`config/i3/config`)**: janelas flutuantes movíveis ao reduzir, `floating_modifier $mod`, atalhos organizados.
- **Botões de janela (`window-controls.py`)**: minimizar, maximizar/restaurar para flutuante, menu de layouts de tiling e fechar — com sincronização em tempo real e instância única.
- **Aplicativo de Configurações (`zorin-i3-settings.py`)**: atalho `Super + I` para configurar comportamento ao reduzir janela, tamanho flutuante padrão e margem da barra.
- **Menu de Layouts Tiling (`tiling-menu.py`)**: atalho `Super + Z`.
- **Polybar estilo Zorin (`config/polybar/config.ini`)**:
  - **Rede** clicável (`nm-connection-editor`)
  - **Volume** clicável (`popup-volume.py`, slider + mudo)
  - **Relógio/Data** clicável (`popup-calendar.py`, calendário flutuante)
  - **Config** e **Sair** integrados
- **Correção do `xdg-desktop-portal` (`config/xdg-desktop-portal/portals.conf`)**: evita travamentos ao baixar arquivos no Brave/Chromium no i3/X11.

## Instalação
```bash
git clone <URL-DO-SEU-REPOSITORIO>
cd zorin-i3-dotfiles
chmod +x install.sh
./install.sh
```

## Principais Atalhos
| Atalho | Ação |
| --- | --- |
| `Super + Return` | Terminal (kitty) |
| `Super + D` | Menu de aplicativos |
| `Super + Z` | Menu de layouts de tiling |
| `Super + I` | Configurações Zorin i3 |
| `Super + Shift + Espaço` | Alternar Tiling / Flutuante |
| `Super + Arrastar (esq.)` | Mover janela flutuante |
| `Super + Arrastar (dir.)` | Redimensionar janela flutuante |
| `Super + Shift + R` | Reiniciar i3 |
| `Super + Shift + E` | Menu de energia |
