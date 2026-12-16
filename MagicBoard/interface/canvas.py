import base64

import cv2
import flet as ft
import numpy as np


def create_canvas():
    # Canvas dimensions
    width = 650
    height = 500

    # White drawing surface
    drawing = np.full((height, width, 3), 255, dtype=np.uint8)

    current_tool = "pen"
    previous_mouse_point = None
    previous_hand_point = None

    def update_image():
        success, buffer = cv2.imencode(".png", drawing)
        if success:
            image.src = "data:image/png;base64," + base64.b64encode(buffer).decode("utf-8")
            image.update()

    def get_drawing_style():
        if current_tool == "eraser":
            return (255, 255, 255), 28
        return (0, 0, 0), 4

    # Mouse drawing
    def start_drawing(e):
        nonlocal previous_mouse_point
        previous_mouse_point = (int(e.local_position.x), int(e.local_position.y))

    def draw(e):
        nonlocal previous_mouse_point
        if previous_mouse_point is None:
            return

        current_point = (int(e.local_position.x), int(e.local_position.y))
        color, thickness = get_drawing_style()
        cv2.line(drawing, previous_mouse_point, current_point, color, thickness)
        previous_mouse_point = current_point
        update_image()

    def stop_drawing(e):
        nonlocal previous_mouse_point
        previous_mouse_point = None

    # Hand drawing: draw only while the user pinches thumb and index finger.
    def hand_callback(position, is_pinching):
        nonlocal previous_hand_point

        if position is None or not is_pinching:
            previous_hand_point = None
            return

        x = max(0, min(width - 1, int(position[0] * width)))
        y = max(0, min(height - 1, int(position[1] * height)))
        current_point = (x, y)

        if previous_hand_point is not None:
            color, thickness = get_drawing_style()
            cv2.line(drawing, previous_hand_point, current_point, color, thickness)
            update_image()

        previous_hand_point = current_point

    # Omitting the old ft.ImageFit enum keeps this compatible with Flet versions
    # where that enum is not exposed.
    image = ft.Image(width=width, height=height)
    update_image()

    drawing_area = ft.GestureDetector(
        content=image,
        on_pan_start=start_drawing,
        on_pan_update=draw,
        on_pan_end=stop_drawing,
    )

    canvas = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(
                            "Drawing Board",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color="#FFFFFF",
                        ),
                        ft.Container(expand=True),
                        ft.Text("Ready to draw", size=13, color="#A78BFA"),
                    ]
                ),
                ft.Container(
                    content=drawing_area,
                    bgcolor="#FFFFFF",
                    border_radius=12,
                    alignment=ft.Alignment.CENTER,
                    expand=True,
                ),
            ],
            expand=True,
            spacing=15,
        ),
        expand=True,
        bgcolor="#191A2A",
        padding=20,
        border_radius=15,
    )

    def set_tool(tool):
        nonlocal current_tool, previous_hand_point, previous_mouse_point
        current_tool = tool
        previous_hand_point = None
        previous_mouse_point = None

    def clear_board():
        nonlocal previous_hand_point, previous_mouse_point
        drawing[:] = 255
        previous_hand_point = None
        previous_mouse_point = None
        update_image()

    return canvas, set_tool, clear_board, hand_callback
