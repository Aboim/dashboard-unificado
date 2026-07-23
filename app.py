import flet as ft
import os
import subprocess
from config import COLORS, PROJECTOS


def _border(color):
    s = ft.border.BorderSide(1, color)
    return ft.border.Border(top=s, bottom=s, left=s, right=s)


def contar_por_tipo(tipo):
    return sum(1 for p in PROJECTOS if p["tipo"] == tipo)


def main(page: ft.Page):
    page.title = "Hub de Projectos"
    page.bgcolor = COLORS["bg"]
    page.padding = 30
    page.window.width = 1200
    page.window.height = 800
    page.window.min_width = 900
    page.window.min_height = 600
    page.window.center = True

    page.fonts = {
        "Outfit": "https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap",
    }
    page.theme = ft.Theme(font_family="Outfit")

    projetos_visiveis = PROJECTOS.copy()

    def criar_stat_card(icone, valor, label, cor):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Text(icone, size=20),
                    ft.Text(str(valor), size=28, weight="bold", color=COLORS["white"]),
                    ft.Text(label, size=12, color=COLORS["text_dim"]),
                ],
                spacing=4,
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor=COLORS["card_bg"],
            border_radius=12,
            padding=16,
            expand=True,
            border=_border(COLORS["card_border"]),
        )

    def criar_projeto_card(proj):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Text(proj["icone"], size=28),
                            ft.Column(
                                [
                                    ft.Text(
                                        proj["nome"],
                                        size=16,
                                        weight="bold",
                                        color=COLORS["white"],
                                    ),
                                    ft.Text(
                                        proj["stack"],
                                        size=11,
                                        color=COLORS["text_dim"],
                                    ),
                                ],
                                spacing=2,
                                expand=True,
                            ),
                        ],
                        spacing=12,
                    ),
                    ft.Text(
                        proj["descricao"],
                        size=12,
                        color=COLORS["text_dim"],
                        max_lines=2,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                    ft.Divider(height=1, color=COLORS["card_border"]),
                    ft.Row(
                        [
                            ft.Button(
                                content=ft.Text("Abrir Projecto"),
                                icon=ft.Icons.PLAY_ARROW,
                                on_click=lambda e, p=proj: abrir_projecto(p),
                                style=ft.ButtonStyle(
                                    bgcolor=COLORS["blue"],
                                    color=COLORS["white"],
                                    shape=ft.RoundedRectangleBorder(radius=8),
                                    padding=ft.padding.Padding(16, 8, 16, 8),
                                ),
                            ),
                            ft.IconButton(
                                icon=ft.Icons.FOLDER_OPEN,
                                tooltip="Abrir pasta",
                                icon_color=COLORS["text_dim"],
                                on_click=lambda e, p=proj: abrir_pasta(p),
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                ],
                spacing=10,
            ),
            bgcolor=COLORS["card_bg"],
            border_radius=16,
            padding=20,
            border=_border(COLORS["card_border"]),
            animate=ft.Animation(200, ft.AnimationCurve.EASE),
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=8,
                color="#00000030",
                offset=ft.Offset(0, 2),
            ),
        )

    def abrir_projecto(proj):
        try:
            base = os.path.dirname(os.path.abspath(__file__))
            pasta = os.path.abspath(os.path.join(base, "..", proj["pasta"]))
            if not os.path.isdir(pasta):
                page.snack_bar = ft.SnackBar(
                    ft.Text(f"Pasta nao encontrada: {pasta}"),
                    bgcolor=COLORS["red"],
                )
                page.snack_bar.open = True
                page.update()
                return
            if os.name == "nt":
                comando = proj.get("comando", "")
                if comando:
                    if comando.startswith('start "" '):
                        ficheiro_rel = comando[len('start "" '):].strip().strip('"')
                        ficheiro = os.path.abspath(os.path.join(base, ficheiro_rel))
                        os.startfile(ficheiro)
                    else:
                        subprocess.Popen(
                            comando,
                            shell=True,
                            cwd=pasta,
                            creationflags=subprocess.CREATE_NO_WINDOW,
                        )
                    page.snack_bar = ft.SnackBar(
                        ft.Text(f"{proj['nome']} a abrir..."),
                        bgcolor=COLORS["green"],
                    )
                else:
                    os.startfile(pasta)
                    page.snack_bar = ft.SnackBar(
                        ft.Text(f"{proj['nome']} nao tem comando de arranque. Pasta aberta."),
                        bgcolor=COLORS["gold"],
                    )
            page.snack_bar.open = True
            page.update()
        except Exception as e:
            page.snack_bar = ft.SnackBar(
                ft.Text(f"Erro: {e}"), bgcolor=COLORS["red"]
            )
            page.snack_bar.open = True
            page.update()

    def abrir_pasta(proj):
        base = os.path.dirname(os.path.abspath(__file__))
        pasta = os.path.abspath(os.path.join(base, "..", proj["pasta"]))
        if os.path.isdir(pasta):
            os.startfile(pasta)
        else:
            page.snack_bar = ft.SnackBar(
                ft.Text(f"Pasta nao encontrada: {pasta}"),
                bgcolor=COLORS["red"],
            )
            page.snack_bar.open = True
            page.update()

    chip_todos = ft.Chip(
        label=ft.Text("Todos", size=12),
        on_click=lambda e: filtrar("todos"),
        bgcolor=COLORS["blue"],
        selected=True,
    )
    chip_web = ft.Chip(
        label=ft.Text("Web", size=12),
        on_click=lambda e: filtrar("web"),
    )
    chip_desktop = ft.Chip(
        label=ft.Text("Desktop", size=12),
        on_click=lambda e: filtrar("desktop"),
    )
    chip_utility = ft.Chip(
        label=ft.Text("Utilitarios", size=12),
        on_click=lambda e: filtrar("utility"),
    )
    chip_mobile = ft.Chip(
        label=ft.Text("Mobile", size=12),
        on_click=lambda e: filtrar("mobile"),
    )
    chip_jogo = ft.Chip(
        label=ft.Text("Jogos", size=12),
        on_click=lambda e: filtrar("jogo"),
    )
    chips = {
        "todos": chip_todos,
        "web": chip_web,
        "desktop": chip_desktop,
        "utility": chip_utility,
        "mobile": chip_mobile,
        "jogo": chip_jogo,
    }

    def filtrar(tipo):
        nonlocal projetos_visiveis
        for k, c in chips.items():
            c.selected = (k == tipo)
        if tipo == "todos":
            projetos_visiveis = PROJECTOS.copy()
        else:
            projetos_visiveis = [p for p in PROJECTOS if p["tipo"] == tipo]
        montar_grid()

    def montar_grid():
        grid.controls.clear()
        for p in projetos_visiveis:
            grid.controls.append(criar_projeto_card(p))
        page.update()

    total = len(PROJECTOS)
    web_count = contar_por_tipo("web")
    desktop_count = contar_por_tipo("desktop")
    utility_count = contar_por_tipo("utility")
    mobile_count = contar_por_tipo("mobile")
    jogo_count = contar_por_tipo("jogo")

    stats_row = ft.Row(
        [
            criar_stat_card("\U0001f4e6", total, "Total Projectos", COLORS["blue"]),
            criar_stat_card("\U0001f310", web_count, "Web", COLORS["orange"]),
            criar_stat_card("\U0001f5a5\ufe0f", desktop_count, "Desktop", COLORS["green"]),
            criar_stat_card("\U0001f527", utility_count, "Utilitarios", COLORS["gold"]),
            criar_stat_card("\U0001f4f1", mobile_count, "Mobile", COLORS["cyan"]),
            criar_stat_card("\U0001f3ae", jogo_count, "Jogos", COLORS["purple"]),
        ],
        spacing=16,
    )

    filtros = ft.Row(
        [chip_todos, chip_web, chip_desktop, chip_utility, chip_mobile, chip_jogo],
        spacing=8,
    )

    header = ft.Row(
        [
            ft.Column(
                [
                    ft.Text(
                        "Hub de Projectos",
                        size=32,
                        weight="bold",
                        color=COLORS["white"],
                    ),
                    ft.Text(
                        "Dashboard unificado para todos os projectos pessoais",
                        size=14,
                        color=COLORS["text_dim"],
                    ),
                ],
                spacing=2,
                expand=True,
            ),
            ft.Text(
                "v2.0",
                size=12,
                color=COLORS["text_dim"],
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    grid = ft.ResponsiveRow(
        controls=[],
        spacing=16,
        run_spacing=16,
        col={"sm": 12, "md": 6, "lg": 4},
    )

    montar_grid()

    page.add(
        ft.Column(
            [
                header,
                ft.Divider(height=1, color=COLORS["card_border"]),
                stats_row,
                ft.Divider(height=1, color=COLORS["card_border"]),
                filtros,
                grid,
            ],
            spacing=20,
            expand=True,
            scroll=ft.ScrollMode.AUTO,
        )
    )


if __name__ == "__main__":
    ft.run(main)
