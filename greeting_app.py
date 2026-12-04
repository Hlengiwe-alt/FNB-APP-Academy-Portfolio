import flet as ft


def main(page: ft.Page):
    page.title = "Greeting App"

    # Create a text field where the user can enter their name.
    name_field = ft.TextField(
        label="Enter your name",
        width=300,
    )

    # This text control will display the greeting after the button is clicked.
    greeting = ft.Text(value="", size=20)

    # This function runs when the user clicks the Greet Me button.
    def greet(e):
        name = (name_field.value or "").strip()

        if name:
            greeting.value = f"Hello, {name}!"
        else:
            greeting.value = "Please enter your name."

        page.update()

    # Arrange the controls vertically in a Column.
    page.add(
        ft.Column(
            controls=[
                name_field,
                ft.Button(
                    content="Greet Me",
                    on_click=greet,
                ),
                greeting,
            ],
            spacing=15,
        )
    )


ft.run(main,view=ft.AppView.WEB_BROWSER)
