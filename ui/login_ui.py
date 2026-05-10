import customtkinter as ctk

class LoginUI(ctk.CTkFrame):
    def __init__(self, master, crud, callback_login):
        super().__init__(master)
        self.crud = crud
        self.callback_login = callback_login
        self.pack(fill="both", expand=True)

        ctk.CTkLabel(self, text="Iniciar Sesión", font=("Arial", 28)).pack(pady=40)

        form = ctk.CTkFrame(self)
        form.pack(pady=20)

        ctk.CTkLabel(form, text="Usuario").grid(row=0, column=0, padx=10, pady=10)
        self.usuario = ctk.CTkEntry(form, width=200)
        self.usuario.grid(row=0, column=1, padx=10, pady=10)

        ctk.CTkLabel(form, text="Contraseña").grid(row=1, column=0, padx=10, pady=10)
        self.password = ctk.CTkEntry(form, width=200, show="*")
        self.password.grid(row=1, column=1, padx=10, pady=10)

        ctk.CTkButton(self, text="Entrar", command=self.login).pack(pady=20)

        self.error = ctk.CTkLabel(self, text="", text_color="red")
        self.error.pack()

    def login(self):
        user = self.usuario.get()
        pwd = self.password.get()

        datos = self.crud.verificar_usuario(user, pwd)

        if datos:
            self.callback_login(datos)
        else:
            self.error.configure(text="Usuario o contraseña incorrectos")
