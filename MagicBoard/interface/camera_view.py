import asyncio

import flet as ft

from interface.hand_tracker import HandTracker


def create_camera_view(camera, page, hand_callback):
    tracker = HandTracker()

    camera_image = ft.Image(src="", width=250, height=180)
    status = ft.Text("Camera is OFF", color="#EF4444", size=14)

    async def update_camera():
        while camera.cap is not None:
            frame = camera.read_frame()

            if frame is not None:
                frame = tracker.detect(frame)
                hand_callback(tracker.pointer_position, tracker.is_pinching)

                image_base64 = camera.frame_to_base64(frame)
                if image_base64 is not None:
                    camera_image.src = "data:image/jpeg;base64," + image_base64
                    page.update()

            await asyncio.sleep(0.03)

    def start_camera(e):
        if camera.cap is None:
            if camera.start():
                status.value = "Camera is ON"
                status.color = "#22C55E"
                page.update()
                page.run_task(update_camera)
            else:
                status.value = "Camera not found"
                status.color = "#EF4444"
                page.update()

    def stop_camera(e):
        camera.stop()
        hand_callback(None, False)
        camera_image.src = ""
        status.value = "Camera is OFF"
        status.color = "#EF4444"
        page.update()

    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "Camera Preview",
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
                ft.Container(
                    content=camera_image,
                    bgcolor="#10111B",
                    height=180,
                    alignment=ft.Alignment.CENTER,
                    border_radius=12,
                ),
                status,
                ft.Row(
                    controls=[
                        ft.Button(
                            "Start Camera",
                            icon=ft.Icons.VIDEOCAM,
                            on_click=start_camera,
                        ),
                        ft.IconButton(
                            icon=ft.Icons.VIDEOCAM_OFF,
                            icon_color="#EF4444",
                            tooltip="Stop Camera",
                            on_click=stop_camera,
                        ),
                    ]
                ),
            ],
            spacing=12,
        ),
        bgcolor="#191A2A",
        padding=15,
        border_radius=15,
        width=280,
    )
