import flet as ft
from Engine.library import Library
from Engine.engine import Engine
from Engine.query import Query
from UI.ui_utils import UI_Utils
from pathlib import Path


FOLDER = Path('F:/cibernetica/1er_Año_Repitencia/Programacion/Conferencias/Conf_Python/Proyectos_Extra_Agno/Moogle/Content')

def main(page:ft.Page):
    page.title = 'Moogle'
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.padding = 40

    lib = Library(list(FOLDER.iterdir()))

    moogle_text = ft.ShaderMask(
        content=ft.Text(
            "Moogle",
            size=120,
            weight=ft.FontWeight.BOLD,
            text_align=ft.TextAlign.CENTER,
        ),
        shader=ft.LinearGradient(
            begin=ft.alignment.top_left,
            end = ft.alignment.bottom_right,
            colors=[
                ft.Colors.BLUE_700,
                ft.Colors.BLUE_400,
                ft.Colors.GREY_800,
                ft.Colors.GREY_500
            ],
            stops=[0.0, 0.4, 0.7, 1.0]
        ),
        blend_mode=ft.BlendMode.SRC_IN,
    )
    
    separator = ft.Container(height=40)

    moogle_text_field = ft.TextField(
            height=58,
            border_radius=30,
            border_color=ft.Colors.GREY_400,
            focused_border_color=ft.Colors.BLUE_600,
            focused_border_width=2,
            prefix_icon=ft.Icons.SEARCH,
            hint_text='Search',
            hint_style=ft.TextStyle(
                color=ft.Colors.GREY_500,
                size=18
            ),
            text_style=ft.TextStyle(size=18),
            content_padding=ft.padding.symmetric(horizontal=25, vertical=25),
        )

    moogle_text_field_container = ft.Container(
        width=620,
        content=moogle_text_field,
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=12,
            color=ft.Colors.with_opacity(0.15, ft.Colors.BLACK),
            offset=ft.Offset(0,4)
        )
    )

    search_btn = ft.ElevatedButton(
        'Search',
        icon=ft.Icons.SEARCH,
        bgcolor=ft.Colors.GREEN_500,
        color=ft.Colors.WHITE,
        height=50,
        width=100,
        on_click=lambda e:UI_Utils.show_results(page, lib, Query(moogle_text_field.value))
    )

    clear_btn = ft.ElevatedButton(
        'Clear',
        bgcolor=ft.Colors.RED_300,
        color=ft.Colors.WHITE,
        icon=ft.Icons.CLEAR,
        height=50,
        width=100,
        on_click=lambda e:UI_Utils.clear_results(page)   
    )

    btn_container = ft.Container(
        content=ft.Row(
            controls=[
                clear_btn,
                search_btn
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER
        ),
    )

    separator_1 = ft.Container(height=40)

    main_container = ft.Container(
        content=ft.Column(
            controls=[
                moogle_text,
                separator,
                moogle_text_field_container,
                separator_1,
                btn_container
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10
        ),
        expand=True
    )

    page.add(
        main_container
    )

ft.app(main)