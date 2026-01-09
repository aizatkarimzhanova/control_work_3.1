# 2 

import flet as ft

def main(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT

    greeting_history = []
    favorite_names = []

    text_hello = ft.Text("Hello world")
    greeting_text = ft.Text("История:")
    favorites_text = ft.Text("Любимые имена:")

    def on_button_click(_):
        name = name_input.value.strip()
        if name:
            greeting_history.append(name)
            greeting_text.value = "История:\n" + "\n".join(greeting_history)
        else:
            text_hello.value = "Введите имя"

        page.update()

    def add_to_favorites(_):
        if greeting_history:
            last_name = greeting_history[-1]
            if last_name not in favorite_names:
                favorite_names.append(last_name)
                favorites_text.value = "Любимые имена:\n" + "\n".join(favorite_names)
                page.update()

    name_input = ft.TextField(label="Введите имя", on_submit=on_button_click)

    send_button = ft.ElevatedButton("SEND", on_click=on_button_click)
    favorite_button = ft.ElevatedButton("Добавить в избранное", on_click=add_to_favorites)

    page.add(text_hello, name_input, send_button, greeting_text, favorite_button, favorites_text)

ft.app(target=main, view=ft.AppView.WEB_BROWSER)

