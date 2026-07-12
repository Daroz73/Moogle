import flet as ft
from Engine.library import Library
from Engine.engine import Engine
from Engine.query import Query
from pathlib import Path


FOLDER = Path('F:/cibernetica/1er_Año_Repitencia/Programacion/Conferencias/Conf_Python/Proyectos_Extra_Agno/Moogle/Content')

def main(page:ft.Page):
    page.title = 'Moogle'
    page.theme_mode = ft.ThemeMode.DARK

    lib = Library(list(FOLDER.iterdir()))
    s = ""
    for doc in lib.documents:
        s += f"{doc.name}\n"
    
    q = Query("La Casa de Nora esta en un Gran Valle en el centro de la Nada")
    eng = Engine(lib, q)
    page.add(ft.Text(s))

ft.app(main)