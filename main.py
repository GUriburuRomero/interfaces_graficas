import flet as ft
from database import register_user, authenticate_user, get_user_greetings, save_greeting

def main(page: ft.Page):
    page.title = "Login System"
    page.window_width = 400
    page.window_height = 500
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Campos de texto
    user_input = ft.TextField(label="Usuario", width=300, prefix_icon=ft.Icons.PERSON)
    pass_input = ft.TextField(label="Contraseña", width=300, password=True, can_reveal_password=True, prefix_icon=ft.Icons.LOCK)
    message = ft.Text()

    def login_clicked(e):
        username = user_input.value
        if authenticate_user(username, pass_input.value):
            page.clean()
            
            lista_saludos = ft.Column(spacing=10)

            # CARGAR SALUDOS EXISTENTES DE LA DB
            saludos_db = get_user_greetings(username)
            for s in saludos_db:
                lista_saludos.controls.append(ft.Text(s, color=ft.Colors.BLUE_GREY))

            def agregar_saludo(e):
                texto = f"Saludo para {username} #" + str(len(lista_saludos.controls) + 1)
                
                # 1. Guardar en Base de Datos
                save_greeting(username, texto)
                
                # 2. Mostrar en la UI
                lista_saludos.controls.append(ft.Text(texto, color=ft.Colors.BLUE_700))
                page.update()

            page.add(
                ft.Column([
                    ft.Text(f"Dashboard de {username}", size=24, weight="bold"),
                    ft.ElevatedButton("Nuevo Saludo Persistente", on_click=agregar_saludo),
                    ft.Divider(),
                    lista_saludos
                ], scroll=ft.ScrollMode.AUTO, expand=True)
            )
            page.update()

    def register_clicked(e):
        if user_input.value == "" or pass_input.value == "":
            message.value = "Completa todos los campos"
            message.color = ft.Colors.ORANGE
        elif register_user(user_input.value, pass_input.value):
            message.value = f"Usuario {user_input.value} registrado."
            message.color = ft.Colors.BLUE
        else:
            message.value = "El usuario ya existe"
            message.color = ft.Colors.RED
        page.update()

    # Contenedor principal (Card)
    login_card = ft.Card(
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Text("Bienvenido", size=30, weight=ft.FontWeight.BOLD),
                    user_input,
                    pass_input,
                    ft.Row(
                        [
                            ft.ElevatedButton("Login", on_click=login_clicked),
                            ft.TextButton("Registrarse", on_click=register_clicked),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    message,
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20,
            ),
            padding=30,
        )
    )

    page.add(login_card)

ft.app(target=main)