import flet as ft

from interface.header import create_header
from interface.sidebar import create_sidebar
from interface.canvas import create_canvas
from interface.camera_view import create_camera_view
from interface.camera import Camera


def main(page: ft.Page):
    page.title = "MagicBoard AI"
    page.window.width = 1200
    page.window.height = 750
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#10111B"
    page.padding = 15

    header = create_header()
    canvas, set_tool, clear_board, hand_callback = create_canvas()
    sidebar = create_sidebar(set_tool, clear_board)

    camera = Camera()
    camera_view = create_camera_view(camera, page, hand_callback)

    page.add(
        ft.Column(
            controls=[
                header,
                ft.Row(
                    controls=[sidebar, canvas, camera_view],
                    expand=True,
                    spacing=15,
                ),
            ],
            expand=True,
            spacing=15,
        )
    )


ft.run(main)
