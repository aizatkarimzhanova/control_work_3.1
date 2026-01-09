import flet as ft

def main(page: ft.Page):
    page.theme_mode = ft.ThemeMode.DARK

    greeting_history = []

    text_hello = ft.Text("Hello world")
    greeting_text = ft.Text("История:")

    def on_button_click(_):
        name = name_input.value.strip()
        if name:
            greeting_history.append(name)

            if len(greeting_history) > 5:
                greeting_text.value = ("История:\n" +"\n".join(greeting_history[-5:]))
        else:
            text_hello.value = "Введите имя"

        page.update()

    name_input = ft.TextField(label="Введите имя", on_submit=on_button_click)

    send_button = ft.ElevatedButton("SEND", on_click=on_button_click)
    
    page.add(text_hello, name_input, send_button, greeting_text)

ft.app(target=main, view=ft.AppView.WEB_BROWSER)

