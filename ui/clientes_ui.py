import customtkinter as ctk
from tkinter import ttk

class ClientesUI(ctk.CTkFrame):
    def __init__(self, master, crud):
        super().__init__(master)
        self.crud = crud
        self.pack(fill="both", expand=True)

        ctk.CTkButton(self, text="← Volver al menú", command=lambda: master.master.mostrar_dashboard()).pack(pady=10)

        ctk.CTkLabel(self, text="Clientes", font=("Arial", 28)).pack(pady=20)

        form = ctk.CTkFrame(self)
        form.pack(pady=10)

        ctk.CTkLabel(form, text="Nombre").grid(row=0, column=0, padx=10, pady=5)
        self.nombre = ctk.CTkEntry(form, width=200)
        self.nombre.grid(row=0, column=1, padx=10, pady=5)

        ctk.CTkLabel(form, text="Email").grid(row=1, column=0, padx=10, pady=5)
        self.email = ctk.CTkEntry(form, width=200)
        self.email.grid(row=1, column=1, padx=10, pady=5)

        ctk.CTkLabel(form, text="Número").grid(row=2, column=0, padx=10, pady=5)
        self.numero = ctk.CTkEntry(form, width=200)
        self.numero.grid(row=2, column=1, padx=10, pady=5)

        ctk.CTkLabel(form, text="Peso").grid(row=3, column=0, padx=10, pady=5)
        self.peso = ctk.CTkEntry(form, width=200)
        self.peso.grid(row=3, column=1, padx=10, pady=5)

        botones = ctk.CTkFrame(self)
        botones.pack(pady=10)

        ctk.CTkButton(botones, text="Agregar", command=self.agregar).grid(row=0, column=0, padx=10)
        ctk.CTkButton(botones, text="Actualizar", command=self.actualizar).grid(row=0, column=1, padx=10)
        ctk.CTkButton(botones, text="Eliminar", command=self.eliminar).grid(row=0, column=2, padx=10)
        ctk.CTkButton(botones, text="Cargar", command=self.cargar).grid(row=0, column=3, padx=10)

        self.tabla = ttk.Treeview(self, columns=("ID","Nombre","Email","Número","Peso"), show="headings")
        for col in ("ID","Nombre","Email","Número","Peso"):
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=150)

        self.tabla.pack(fill="both", expand=True, pady=20)
        self.tabla.bind("<ButtonRelease-1>", self.seleccionar)

        self.id_sel = None
        self.cargar()

    def cargar(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for c in self.crud.obtener_clientes():
            self.tabla.insert("", "end", values=c)

    def agregar(self):
        self.crud.crear_cliente(
            self.nombre.get(),
            self.email.get(),
            self.numero.get(),
            self.peso.get()
        )
        self.cargar()

    def seleccionar(self, event):
        item = self.tabla.selection()
        if item:
            datos = self.tabla.item(item)["values"]
            self.id_sel = datos[0]
            self.nombre.delete(0, "end"); self.nombre.insert(0, datos[1])
            self.email.delete(0, "end"); self.email.insert(0, datos[2])
            self.numero.delete(0, "end"); self.numero.insert(0, datos[3])
            self.peso.delete(0, "end"); self.peso.insert(0, datos[4])

    def actualizar(self):
        if self.id_sel:
            self.crud.actualizar_cliente(
                self.id_sel,
                self.nombre.get(),
                self.email.get(),
                self.numero.get(),
                self.peso.get()
            )
            self.cargar()

    def eliminar(self):
        if self.id_sel:
            self.crud.eliminar_cliente(self.id_sel)
            self.cargar()
