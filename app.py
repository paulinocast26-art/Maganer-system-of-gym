import customtkinter as ctk
from ui.login_ui import LoginUI
from ui.clientes_ui import ClientesUI
from ui.mensualidades_ui import MensualidadesUI
from ui.peso_ui import PesoUI
from ui.configuracion_ui import ConfiguracionUI

import clientes
import mensualidades
import peso
import configuracion
import usuarios


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Administración")
        self.geometry("1100x650")
        ctk.set_appearance_mode("dark")

        self.usuario_actual = None

        self.contenedor_login = ctk.CTkFrame(self)
        self.contenedor_login.pack(fill="both", expand=True)

        self.login_ui = LoginUI(self.contenedor_login, usuarios, self.iniciar_sesion)

    # ---------------- LOGIN ----------------

    def iniciar_sesion(self, datos_usuario):
        self.usuario_actual = datos_usuario
        self.contenedor_login.pack_forget()
        self.mostrar_principal()

    #Ventana principal

    def mostrar_principal(self):
        self.sidebar = ctk.CTkFrame(self, width=200)
        self.sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(self.sidebar, text="Palinohots gym fitness", font=("Arial", 22, "bold")).pack(pady=20)

        ctk.CTkButton(self.sidebar, text="Dashboard", command=self.mostrar_dashboard).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="Clientes", command=self.mostrar_clientes).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="Mensualidades", command=self.mostrar_mensualidades).pack(pady=10)
        ctk.CTkButton(self.sidebar, text="Control de Peso", command=self.mostrar_peso).pack(pady=10)

        # Solo admin puede ver configuración
        if self.usuario_actual[2] == "admin":
            ctk.CTkButton(self.sidebar, text="Configuración", command=self.mostrar_configuracion).pack(pady=10)

        ctk.CTkButton(self.sidebar, text="Cerrar sesión", fg_color="red",
                    command=self.cerrar_sesion).pack(pady=20)

        self.contenido = ctk.CTkFrame(self)
        self.contenido.pack(side="right", fill="both", expand=True)

        self.mostrar_dashboard()

    def limpiar_contenido(self):
        for widget in self.contenido.winfo_children():
            widget.destroy()

    # ---------------- PANTALLAS ----------------

    def mostrar_dashboard(self):
        self.limpiar_contenido()
        ctk.CTkLabel(self.contenido, text="Dashboard", font=("Arial", 32)).pack(pady=20)

        total_clientes = clientes.contar_clientes()
        ingresos = mensualidades.ingresos_mes()
        activos = mensualidades.clientes_activos()

        ctk.CTkLabel(self.contenido, text=f"Clientes registrados: {total_clientes}", font=("Arial", 20)).pack(pady=10)
        ctk.CTkLabel(self.contenido, text=f"Ingresos del mes: ${ingresos}", font=("Arial", 20)).pack(pady=10)
        ctk.CTkLabel(self.contenido, text=f"Clientes activos: {activos}", font=("Arial", 20)).pack(pady=10)

    def mostrar_clientes(self):
        self.limpiar_contenido()
        ClientesUI(self.contenido, clientes).pack(fill="both", expand=True)

    def mostrar_mensualidades(self):
        self.limpiar_contenido()
        MensualidadesUI(self.contenido, mensualidades).pack(fill="both", expand=True)

    def mostrar_peso(self):
        self.limpiar_contenido()
        PesoUI(self.contenido, peso).pack(fill="both", expand=True)

    def mostrar_configuracion(self):
        self.limpiar_contenido()
        ConfiguracionUI(self.contenido, configuracion).pack(fill="both", expand=True)

    # ---------------- LOGOUT ----------------

    def cerrar_sesion(self):
        self.sidebar.pack_forget()
        self.contenido.pack_forget()

        self.contenedor_login = ctk.CTkFrame(self)
        self.contenedor_login.pack(fill="both", expand=True)

        self.login_ui = LoginUI(self.contenedor_login, usuarios, self.iniciar_sesion)


if __name__ == "__main__":
    app = App()
    app.mainloop()
