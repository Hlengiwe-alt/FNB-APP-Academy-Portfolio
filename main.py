import flet as ft


def main(page: ft.Page):
    page.title = "Greeting App"

    # Entered name is kept here so both views can use it
    user_name = ""

    name_field = ft.TextField(label="Enter your name", width=300)

    async def continue_click(e):
        nonlocal user_name
        if not name_field.value or not name_field.value.strip():
            dialog = ft.AlertDialog(
                title=ft.Text("Name required"),
                content=ft.Text("Please enter your name before continuing."),
                actions=[ft.TextButton("OK", on_click=lambda ev: page.pop_dialog())],
            )
            page.show_dialog(dialog)
            return
        user_name = name_field.value.strip()
        await page.push_route("/greeting")

    async def back_click(e):
        await page.push_route("/")

    def route_change(e=None):
        page.views.clear()

        # Home view
        page.views.append(
            ft.View(
                route="/",
                controls=[
                    ft.Text("Welcome!", size=30, weight=ft.FontWeight.BOLD),
                    name_field,
                    ft.Button("Continue", on_click=continue_click),
                ],
                vertical_alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )

        # Greeting view
        if page.route == "/greeting":
            page.views.append(
                ft.View(
                    route="/greeting",
                    controls=[
                        ft.Text(f"Hello, {user_name}!", size=30),
                        ft.Button("Back", on_click=back_click),
                    ],
                    vertical_alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                )
            )

        page.update()

    async def view_pop(e):
        page.views.pop()
        await page.push_route(page.views[-1].route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    route_change()


ft.run(main, view=ft.AppView.WEB_BROWSER)
