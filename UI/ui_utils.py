import flet as ft
from Engine.library import Library
from Engine.query import Query
from Engine.engine import Engine
from dataclasses import dataclass

@dataclass
class UI_Utils:
    def show_results(page:ft.Page, lib:Library, q:Query) -> None:
        if len(q.terms.keys()) == 0:
            UI_Utils.show_alert(page, "Void Query", "The query is empty")
            return
        try:
            eng = Engine(lib, q)
            result = eng.find_result()
            show_result:list[ft.Card] = []
            for r in result:
                card = ft.Card(
                    expand=True,
                    elevation=3,
                    margin=10,              
                    content=ft.Container(
                        padding=15,
                        content=ft.Column(
                            controls=[
                                ft.Text(r[0].name, size=18, weight=ft.FontWeight.BOLD),
                                ft.Divider(height=1),
                                ft.Text(
                                    UI_Utils._get_context(max(q.terms, key=q.terms.get), r[0].content),
                                    size=14,
                                    color = ft.Colors.GREY_700
                                )
                            ],
                            spacing=10,
                        )
                    )
                )
                show_result.append(card)
            result_column = ft.Column(
                    controls=show_result,
                    scroll=ft.ScrollMode.AUTO,
                    expand=True,
                    spacing=5
                )
            result_container = None
            for c in page.controls:
                if hasattr(c, "data") and c.data == "results_area":
                    result_container = c
                    break

            if result_container:
                result_container.content = result_column
            else:
                result_container = ft.Container(
                    data="results_area",
                    expand=True,
                    content=result_column,
                    padding=20,
                )
                page.add(result_container)
            page.update()
        except:
            print("No se pueden mostrar los resultados")
            UI_Utils.show_alert(page, "Error", "An error occurred while processing the query")

    @staticmethod
    def _get_context(w:str, txt:str) -> str | None:
        if not w or not txt:
            return None
        try:
            index:int = txt.lower().index(w.lower())
            context:str = ""

            if 50 <= index < len(txt) - 50:
                context = txt[index - 50: index + 50]
            elif index - 50 < 0 and index + 50 > len(txt):
                context = txt
            elif index - 50 < 0 and index + 50 < len(txt):
                context = txt[:index + 50]            
            elif 0 <= index - 50 and index + 50 > len(txt):
                context = txt[index - 50:]
            
            return '...' + context + '...' if context else None
        except ValueError as v:
            print(f"Error in _get_context: {v}")

    @staticmethod
    def show_alert(page:ft.Page, title:str, txt:str) -> None:
        dlg = ft.AlertDialog(
            title=ft.Text(title),
            content=ft.Text(txt),
            actions=[
                ft.TextButton("Aceptar", on_click=lambda e: UI_Utils.close_dlg(page)),
            ],
            actions_alignment=ft.MainAxisAlignment.END
        )
        page.dialog = dlg
        dlg.open = True
        page.add(dlg)

    @staticmethod
    def close_dlg(page:ft.Page) -> None:
        if page.dialog:
            page.dialog.open = False
            page.update()

    @staticmethod
    def clear_results(page:ft.Page) -> None:
        for c in page.controls:
            if hasattr(c, "data") and c.data == "results_area":
                c.content.controls.clear()
                break
        page.update()