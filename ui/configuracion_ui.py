import customtkinter as ctk

class ConfiguracionUI(ctk.CTkFrame):
    def __init__(self, master, crud):
        super().__init__(master)
        self.crud = crud
        self.pack(fill="both", expand=True)

        ctk.CTkLabel(self, text="Configuración", font=("Arial", 28)).pack(pady=20)

        nombre_actual, tema_actual = self.crud.obtener_configuracion()

        form = ctk.CTkFrame(self)
        form.pack(pady=20)

        ctk.CTkLabel(form, text="Nombre del Gimnasio").grid(row=0, column=0, padx=10, pady=10)
        self.nombre = ctk.CTkEntry(form, width=250)
        self.nombre.insert(0, nombre_actual)
        self.nombre.grid(row=0, column=1, padx=10, pady=10)

        ctk.CTkLabel(form, text="Tema").grid(row=1, column=0, padx=10, pady=10)
        self.tema = ctk.CTkOptionMenu(form, values=["dark", "light"])
        self.tema.set(tema_actual)
        self.tema.grid(row=1, column=1, padx=10, pady=10)

        ctk.CTkButton(self, text="Guardar Cambios", command=self.guardar).pack(pady=20)

        self.msg = ctk.CTkLabel(self, text="", text_color="green")
        self.msg.pack()

    def guardar(self):
        nombre = self.nombre.get()
        tema = self.tema.get()

        self.crud.actualizar_configuracion(nombre, tema)
        self.msg.configure(text="Configuración guardada correctamente")

        ctk.set_appearance_mode(tema)
