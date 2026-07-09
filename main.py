import flet as ft
from Engine.document import Document


def main(page:ft.Page):
    page.title = 'Moogle'
    page.theme_mode = ft.ThemeMode.DARK

    prueba = Document('F:/cibernetica/1er_Año_Repitencia/Programacion/Conferencias/Conf_Python/Proyectos_Extra_Agno/Moogle/Content/Casa de muñecas.txt')
    page.add(ft.Text(prueba.__repr__()))

ft.app(main)