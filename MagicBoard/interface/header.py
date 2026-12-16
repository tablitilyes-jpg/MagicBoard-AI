
import flet as ft


def create_header():

    header = ft.Container(

        content=ft.Row(
            controls=[

                ft.Row(
                    controls=[
                        ft.Icon(
                            ft.Icons.DRAW,
                            color="#A78BFA",
                            size=30
                        ),

                        ft.Text(
                            "MagicBoard AI",
                            size=24,
                            weight=ft.FontWeight.BOLD,
                            color="#FFFFFF"
                        )
                    ],
                    spacing=10
                ),

                ft.Container(expand=True),

                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Icon(
                                ft.Icons.CAMERA_ALT,
                                color="#EF4444"
                            ),

                            ft.Text(
                                "Camera OFF",
                                color="#FFFFFF",
                                size=14
                            )
                        ],
                        spacing=8
                    ),

                    bgcolor="#252638",
                    padding=12,
                    border_radius=10
                )

            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        ),

        bgcolor="#191A2A",
        padding=20,
        border_radius=15
    )

    return header
