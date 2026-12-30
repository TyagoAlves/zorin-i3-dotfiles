#!/usr/bin/env python3
import json
import os
import subprocess
import gi

gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk

SETTINGS_PATH = os.path.expanduser("~/.config/i3/zorin-settings.json")
DEFAULT_SETTINGS = {
    "restore_mode": "floating",  # "floating" ou "tiling"
    "float_width_pct": 72,
    "float_height_pct": 78,
    "bar_bottom": 40,
    "show_controls": True,
}

def load_settings():
    data = dict(DEFAULT_SETTINGS)
    try:
        with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
            data.update(json.load(f))
    except Exception:
        pass
    return data

def save_settings(data):
    os.makedirs(os.path.dirname(SETTINGS_PATH), exist_ok=True)
    with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

class SettingsApp(Gtk.Window):
    def __init__(self):
        super().__init__(title="Configurações — Zorin i3")
        self.set_default_size(520, 440)
        self.set_position(Gtk.WindowPosition.CENTER)
        self.set_resizable(False)
        self.settings = load_settings()

        css = Gtk.CssProvider()
        css.load_from_data(b"""
            window {
                background-color: #181a24;
                color: #e6edf3;
            }
            notebook > header {
                background-color: #12141c;
                border-bottom: 1px solid rgba(255,255,255,0.08);
            }
            notebook > header tab {
                padding: 8px 16px;
                color: #9ba4b5;
            }
            notebook > header tab:checked {
                color: #ffffff;
                border-bottom: 2px solid #3584e4;
            }
            label.section {
                font-weight: bold;
                font-size: 13px;
                color: #79b8ff;
                margin-top: 6px;
            }
            button.primary {
                background: #3584e4;
                color: #ffffff;
                border: none;
                border-radius: 6px;
                padding: 6px 14px;
                font-weight: bold;
            }
            button.primary:hover {
                background: #4a95ee;
            }
            button.secondary {
                background: rgba(255,255,255,0.08);
                color: #e6edf3;
                border: 1px solid rgba(255,255,255,0.12);
                border-radius: 6px;
                padding: 6px 12px;
            }
            button.secondary:hover {
                background: rgba(255,255,255,0.16);
            }
        """)
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        outer.set_margin_top(14)
        outer.set_margin_bottom(14)
        outer.set_margin_start(16)
        outer.set_margin_end(16)
        self.add(outer)

        header = Gtk.Label()
        header.set_markup("<span size='large' weight='bold'>Configurações do Ambiente i3 (estilo Zorin)</span>")
        header.set_xalign(0)
        outer.pack_start(header, False, False, 0)

        notebook = Gtk.Notebook()
        outer.pack_start(notebook, True, True, 0)

        # Aba 1: Janelas
        win_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        win_box.set_margin_top(14)
        win_box.set_margin_bottom(14)
        win_box.set_margin_start(14)
        win_box.set_margin_end(14)

        lbl_mode = Gtk.Label(label="Comportamento ao reduzir janela maximizada:")
        lbl_mode.set_xalign(0)
        lbl_mode.get_style_context().add_class("section")
        win_box.pack_start(lbl_mode, False, False, 0)

        self.combo_mode = Gtk.ComboBoxText()
        self.combo_mode.append("floating", "Flutuante movível (estilo Zorin OS)")
        self.combo_mode.append("tiling", "Voltar para o Tiling padrão do i3")
        self.combo_mode.set_active_id(self.settings["restore_mode"])
        win_box.pack_start(self.combo_mode, False, False, 0)

        lbl_size = Gtk.Label(label="Tamanho padrão ao ficar flutuante (% da tela):")
        lbl_size.set_xalign(0)
        lbl_size.get_style_context().add_class("section")
        win_box.pack_start(lbl_size, False, False, 0)

        grid = Gtk.Grid(column_spacing=12, row_spacing=10)
        win_box.pack_start(grid, False, False, 0)

        grid.attach(Gtk.Label(label="Largura (%):", xalign=0), 0, 0, 1, 1)
        self.spin_w = Gtk.SpinButton.new_with_range(30, 98, 2)
        self.spin_w.set_value(self.settings["float_width_pct"])
        grid.attach(self.spin_w, 1, 0, 1, 1)

        grid.attach(Gtk.Label(label="Altura (%):", xalign=0), 0, 1, 1, 1)
        self.spin_h = Gtk.SpinButton.new_with_range(30, 98, 2)
        self.spin_h.set_value(self.settings["float_height_pct"])
        grid.attach(self.spin_h, 1, 1, 1, 1)

        grid.attach(Gtk.Label(label="Margem da barra (px):", xalign=0), 0, 2, 1, 1)
        self.spin_bar = Gtk.SpinButton.new_with_range(0, 120, 2)
        self.spin_bar.set_value(self.settings["bar_bottom"])
        grid.attach(self.spin_bar, 1, 2, 1, 1)

        self.status_lbl = Gtk.Label(label="")
        self.status_lbl.set_xalign(0)
        win_box.pack_end(self.status_lbl, False, False, 0)

        notebook.append_page(win_box, Gtk.Label(label="Janelas"))

        # Aba 2: Atalhos
        keys_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        keys_box.set_margin_top(12)
        keys_box.set_margin_bottom(12)
        keys_box.set_margin_start(12)
        keys_box.set_margin_end(12)

        shortcuts = [
            ("Super + Arrastar (esq.)", "Mover janela flutuante"),
            ("Super + Arrastar (dir.)", "Redimensionar janela flutuante"),
            ("Super + Shift + Espaço", "Alternar Tiling / Flutuante"),
            ("Super + Z", "Menu de layouts de Tiling"),
            ("Super + I", "Abrir estas Configurações"),
            ("Super + D", "Menu de aplicativos (Zorin)"),
            ("Super + Shift + R", "Reiniciar i3"),
            ("Super + Shift + E", "Menu de energia"),
        ]
        kgrid = Gtk.Grid(column_spacing=18, row_spacing=8)
        for idx, (k, desc) in enumerate(shortcuts):
            kl = Gtk.Label()
            kl.set_markup(f"<b>{k}</b>")
            kl.set_xalign(0)
            dl = Gtk.Label(label=desc, xalign=0)
            kgrid.attach(kl, 0, idx, 1, 1)
            kgrid.attach(dl, 1, idx, 1, 1)
        keys_box.pack_start(kgrid, False, False, 0)
        notebook.append_page(keys_box, Gtk.Label(label="Atalhos"))

        # Aba 3: Sistema
        sys_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        sys_box.set_margin_top(14)
        sys_box.set_margin_bottom(14)
        sys_box.set_margin_start(14)
        sys_box.set_margin_end(14)

        actions = [
            ("Abrir menu de layouts de Tiling", ["python3", os.path.expanduser("~/.config/i3/scripts/tiling-menu.py")]),
            ("Recarregar configuração do i3", ["i3-msg", "reload"]),
            ("Reiniciar i3 (aplica botões e config)", ["i3-msg", "restart"]),
        ]
        for label, cmd in actions:
            b = Gtk.Button(label=label)
            b.get_style_context().add_class("secondary")
            b.connect("clicked", lambda _btn, c=cmd: subprocess.Popen(c, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
            sys_box.pack_start(b, False, False, 0)
        notebook.append_page(sys_box, Gtk.Label(label="Sistema"))

        # Rodapé
        btn_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        outer.pack_start(btn_row, False, False, 0)

        btn_save = Gtk.Button(label="Salvar e Aplicar")
        btn_save.get_style_context().add_class("primary")
        btn_save.connect("clicked", self.on_save)

        btn_close = Gtk.Button(label="Fechar")
        btn_close.get_style_context().add_class("secondary")
        btn_close.connect("clicked", Gtk.main_quit)

        btn_row.pack_end(btn_save, False, False, 0)
        btn_row.pack_end(btn_close, False, False, 0)

    def on_save(self, *_):
        self.settings["restore_mode"] = self.combo_mode.get_active_id() or "floating"
        self.settings["float_width_pct"] = int(self.spin_w.get_value())
        self.settings["float_height_pct"] = int(self.spin_h.get_value())
        self.settings["bar_bottom"] = int(self.spin_bar.get_value())
        save_settings(self.settings)
        subprocess.Popen(["i3-msg", "restart"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.status_lbl.set_markup("<span foreground='#3fb950'>✓ Salvo e aplicado!</span>")

if __name__ == "__main__":
    app = SettingsApp()
    app.connect("destroy", Gtk.main_quit)
    app.show_all()
    Gtk.main()
