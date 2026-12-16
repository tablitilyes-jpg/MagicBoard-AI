
import flet as ft


def create_sidebar(set_tool, clear_board):

    sidebar = ft.Container(

        content=ft.Column(
            controls=[

                ft.Text(
                    "TOOLS",
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color="#A78BFA"
                ),

                ft.Divider(color="#34354A"),

                ft.Text("Drawing Tools", color="#FFFFFF"),

                ft.IconButton(
                    icon=ft.Icons.EDIT,
                    icon_color="#A78BFA",
                    tooltip="Pen",
                    on_click=lambda e: set_tool("pen")
                ),

                ft.IconButton(
                    icon=ft.Icons.AUTO_FIX_NORMAL,
                    icon_color="#FFFFFF",
                    tooltip="Eraser",
                    on_click=lambda e: set_tool("eraser")
                ),

                ft.Divider(color="#34354A"),

                ft.Text("Shapes", color="#FFFFFF"),

                ft.IconButton(
                    icon=ft.Icons.CIRCLE_OUTLINED,
                    icon_color="#FFFFFF",
                    tooltip="Circle"
                ),

                ft.IconButton(
                    icon=ft.Icons.RECTANGLE_OUTLINED,
                    icon_color="#FFFFFF",
                    tooltip="Rectangle"
                ),

                ft.IconButton(
                    icon=ft.Icons.SHOW_CHART,
                    icon_color="#FFFFFF",
                    tooltip="Line"
                ),

                ft.Divider(color="#34354A"),

                ft.Text("Colors", color="#FFFFFF"),

                ft.Row(
                    controls=[
                        ft.Container(
                            width=25,
                            height=25,
                            bgcolor="#EF4444",
                            border_radius=50
                        ),

                        ft.Container(
                            width=25,
                            height=25,
                            bgcolor="#3B82F6",
                            border_radius=50
                        )
                    ],
                    spacing=10
                ),

                ft.Row(
                    controls=[
                        ft.Container(
                            width=25,
                            height=25,
                            bgcolor="#22C55E",
                            border_radius=50
                        ),

                        ft.Container(
                            width=25,
                            height=25,
                            bgcolor="#FACC15",
                            border_radius=50
                        )
                    ],
                    spacing=10
                ),

                ft.Divider(color="#34354A"),

                ft.TextButton(
                    "Clear Board",
                    icon=ft.Icons.DELETE,
                    style=ft.ButtonStyle(
                        color="#EF4444"
                    ),
                    on_click=lambda e: clear_board()
                )

            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12
        ),

        width=180,
        bgcolor="#191A2A",
        padding=15,
        border_radius=15
    )

    return sidebar
