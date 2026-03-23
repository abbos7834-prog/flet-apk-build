import flet as ft

def main(page: ft.Page):
    page.title = "UzAuto AI - Avtopilot"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#050A30"
    page.vertical_alignment = ft.MainAxisAlignment.START

    # UI Elementlari
    title = ft.Text("UzAuto AI: Hamrohingiz", size=28, weight="bold", color="white")
    status = ft.Text("📍 Toshkent: Yo'llar ochiq", size=16, color="green")

    # Radar va Zapravka ma'lumotlari (Kecha yozgan qismimiz)
    info = ft.Container(
        content=ft.Column([
            ft.Text("📡 Radar: 500m masofada (70 km/s)", color="yellow", size=18),
            ft.Text("⛽ Zapravka: 1.2km (Metan ochiq)", color="cyan", size=18),
            ft.Text("🪪 Guvohnoma: Amal qilish muddati 245 kun", color="white", size=14),
        ]),
        padding=20,
        bgcolor="#1A1A2E",
        border_radius=15,
        border=ft.border.all(1, "white24")
    )

    # Avtopilot tugmasi
    def toggle_autopilot(e):
        e.control.text = "Avtopilot YOQILDI ✅" if e.control.text == "Avtopilotni yoqish" else "Avtopilotni yoqish"
        e.control.bgcolor = "green" if "YOQILDI" in e.control.text else "blue"
        page.update()

    autopilot_btn = ft.ElevatedButton(
        "Avtopilotni yoqish",
        icon=ft.icons.AUTO_MODE,
        on_click=toggle_autopilot,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10))
    )

    # Sahifaga hamma narsani qo'shish
    page.add(
        ft.Column([
            ft.Icon(ft.icons.DIRECTIONS_CAR_FILLED, size=80, color="white"),
            title,
            status,
            ft.Divider(height=20, color="transparent"),
            info,
            ft.Divider(height=20, color="transparent"),
            autopilot_btn
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    )

if __name__ == "__main__":
    ft.app(target=main)
