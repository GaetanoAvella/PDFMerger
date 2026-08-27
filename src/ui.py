import flet as ft
from logic import PdfManager

def build_ui(page: ft.Page):
    manager = PdfManager()

    page.title = "PDF Merger"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0d1117"
    page.padding = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    header = ft.Container(
        content = ft.Column(
            controls=[
                ft.Text(
                    "PDF Merger",
                    size=32,
                    weight=ft.FontWeight.BOLD,
                    color="#e6edf3"
                ),
                ft.Text(
                    "Seleziona i PDF che vuoi unire.",
                    size=14,
                    color="#8b949e",
                )
            ],
            spacing=4,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        ),
        padding=ft.Padding(top=40, bottom=24, left=20, right=20)
    )

    empty_state = ft.Container(
        content=ft.Column(
            controls=[
                ft.Icon(ft.Icons.PICTURE_AS_PDF_OUTLINED, size=56, color="#30363d"),
                ft.Text("Nessun PDF aggiunto", size=14, color="#6e7681"),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
        ),
        alignment=ft.Alignment.CENTER,
        expand=True,
        visible=True
    )
    
    pdf_grid = ft.GridView(
        expand=True,
        max_extent=100,
        child_aspect_ratio=1.0,
        spacing=14,
        run_spacing=14,
        padding=ft.Padding(left=24, right=24, top=0, bottom=24),
        controls=[],
        visible=False
    )

    list_area = ft.Container(
        content=ft.Stack(controls=[empty_state, pdf_grid]), 
        expand=True
    )

    file_picker = ft.FilePicker()

    def refresh_list_area():
        has_pdfs = len(pdf_grid.controls) > 0
        empty_state.visible = not has_pdfs
        pdf_grid.visible = has_pdfs
        page.update()

    def make_pdf_card(name: str, full_path: str):
        def remove_clicked(e):
            manager.remove(full_path)

            if card in pdf_grid.controls:
                pdf_grid.controls.remove(card)

            refresh_list_area()

        card = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Stack(
                        controls=[
                            ft.Container(
                                content=ft.Icon(ft.Icons.PICTURE_AS_PDF, size=34, color="#f85149"),
                                alignment=ft.Alignment.CENTER,
                                padding=ft.Padding(top=8, bottom=0, left=0, right=0)
                            ),
                            ft.Container(
                                content=ft.IconButton(
                                    icon=ft.Icons.CLOSE,
                                    icon_size=14,
                                    icon_color="#8b949e",
                                    on_click=remove_clicked,
                                    tooltip="Remove",
                                    width=24,
                                    height=24,
                                    padding=0
                                ),
                                alignment=ft.Alignment.TOP_RIGHT,
                            ),
                        ]
                    ),
                    ft.Text(
                        name,
                        size=10,
                        color="#c9d1d9",
                        text_align=ft.TextAlign.CENTER,
                        max_lines=2,
                        overflow=ft.TextOverflow.ELLIPSIS,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=2,
            ),
            bgcolor="#161b22",
            border=ft.Border.all(1, "#30363d"),
            border_radius=10,
            padding=ft.Padding(top=2, bottom=4, left=4, right=4),
        )
        return card

    async def clicked_add_button(e):
        files = await file_picker.pick_files(
            allow_multiple=True,
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["pdf"],
        )

        if files:
            for f in files:
                if manager.add(f.path):
                    pdf_grid.controls.append(make_pdf_card(f.name, f.path))
                    refresh_list_area()

    async def clicked_merge_button(e):
        save_path = await file_picker.save_file(
            file_name="PDFMerger.pdf",
            file_type=ft.FilePickerFileType.CUSTOM,
            allowed_extensions=["pdf"],
        )
        
        if save_path:
            if manager.lenght() > 0:
                manager.merge(save_path)
                manager.clear()
                pdf_grid.controls.clear()
                refresh_list_area()
                page.update()

    add_button = ft.Button(
        content=ft.Row(
            controls=[
                ft.Icon(ft.Icons.ADD_CIRCLE_OUTLINE, size=18),
                ft.Text("Add PDF", weight=ft.FontWeight.W_500),
            ],
            spacing=6,
            tight=True,
        ),
        on_click=clicked_add_button,
        style=ft.ButtonStyle(
            bgcolor="#21262d",
            color="#c9d1d9",
            shape=ft.RoundedRectangleBorder(radius=8),
            padding=ft.Padding(left=18, right=18, top=14, bottom=14),
        ),
    )

    merge_button = ft.Button(
        content=ft.Row(
            controls=[
                ft.Icon(ft.Icons.MERGE_TYPE, size=18),
                ft.Text("Merge & Save", weight=ft.FontWeight.W_600),
            ],
            spacing=6,
            tight=True,
        ),
        on_click=clicked_merge_button,
        style=ft.ButtonStyle(
            bgcolor="#238636",
            color="#ffffff",
            shape=ft.RoundedRectangleBorder(radius=8),
            padding=ft.Padding(left=22, right=22, top=16, bottom=16),
        ),
    )

    footer = ft.Container(
        content=merge_button,
        alignment=ft.Alignment.CENTER,
        padding=ft.Padding(top=16, bottom=32, left=20, right=20),
    )
    
    page.add(
        ft.Column(
            controls=[
                header,
                add_button,
                ft.Container(height=20),
                list_area,
                footer,
            ],
            expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

    page.services.append(file_picker)
    page.update()