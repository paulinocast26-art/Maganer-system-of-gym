import customtkinter as ctk
from tkinter import ttk
from datetime import datetime, timedelta

class MensualidadesUI(ctk.CTkFrame):
    def __init__(self, master, crud):
        super().__init__(master)
        self.crud = crud
        self.pack(fill="both", expand=True)

        # Botón volver
        ctk.CTkButton(self, text="← Volver al menú",
                    fg_color="#2b2b2b",
                    hover_color="#1f1f1f",
                    command=lambda: master.master.mostrar_dashboard()).pack(pady=(10, 5))

        ctk.CTkLabel(self, text="Mensualidades", font=("Arial", 32, "bold")).pack(pady=10)

        # Contenedor principal
        contenedor = ctk.CTkFrame(self, corner_radius=15)
        contenedor.pack(pady=10, padx=20, fill="x")

        # Formulario
        form = ctk.CTkFrame(contenedor, fg_color="transparent")
        form.pack(pady=15)

        ctk.CTkLabel(form, text="ID Cliente:", font=("Arial", 14)).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.id_cliente = ctk.CTkEntry(form, width=200)
        self.id_cliente.grid(row=0, column=1, padx=10, pady=10)

        ctk.CTkLabel(form, text="Pago ($):", font=("Arial", 14)).grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.pago = ctk.CTkEntry(form, width=200)
        self.pago.grid(row=1, column=1, padx=10, pady=10)

        # Botones
        botones = ctk.CTkFrame(contenedor, fg_color="transparent")
        botones.pack(pady=10)

        ctk.CTkButton(botones, text="Registrar Pago", width=150,
                    command=self.registrar_pago).grid(row=0, column=0, padx=10)
        ctk.CTkButton(botones, text="Cargar Historial", width=150,
                    command=self.cargar).grid(row=0, column=1, padx=10)
        ctk.CTkButton(botones, text="Ver vencidas", width=150,
                    command=self.ver_vencidas).grid(row=0, column=2, padx=10)

        # Tabla
        tabla_frame = ctk.CTkFrame(self, corner_radius=15)
        tabla_frame.pack(pady=20, padx=20, fill="both", expand=True)

        self.tabla = ttk.Treeview(tabla_frame, columns=("ID","Cliente","Pago","Fecha","Vence"), show="headings")
        for col in ("ID","Cliente","Pago","Fecha","Vence"):
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=150, anchor="center")

        self.tabla.pack(fill="both", expand=True, pady=10)

        self.cargar()

    def registrar_pago(self):
        id_cliente = self.id_cliente.get()
        pago = self.pago.get()

        if not id_cliente or not pago:
            return

        fecha_actual = datetime.now().date()
        fecha_vencimiento = fecha_actual + timedelta(days=30)

        self.crud.registrar_mensualidad(id_cliente, pago, fecha_actual, fecha_vencimiento)
        self.cargar()

    def cargar(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for m in self.crud.obtener_mensualidades():
            self.tabla.insert("", "end", values=m)

    def ver_vencidas(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for m in self.crud.mensualidades_vencidas():
            self.tabla.insert("", "end", values=m)
