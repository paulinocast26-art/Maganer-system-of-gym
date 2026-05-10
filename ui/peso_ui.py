import customtkinter as ctk
from tkinter import ttk
from datetime import datetime
import matplotlib.pyplot as plt

class PesoUI(ctk.CTkFrame):
    def __init__(self, master, crud):
        super().__init__(master)
        self.crud = crud
        self.pack(fill="both", expand=True)

        # Botón volver
        ctk.CTkButton(self, text="← Volver al menú",
                    fg_color="#2b2b2b",
                    hover_color="#1f1f1f",
                    command=lambda: master.master.mostrar_dashboard()).pack(pady=10)

        ctk.CTkLabel(self, text="Control de Peso", font=("Arial", 28)).pack(pady=10)

        # Formulario
        form = ctk.CTkFrame(self)
        form.pack(pady=10)

        ctk.CTkLabel(form, text="ID Cliente:").grid(row=0, column=0, padx=10, pady=10)
        self.id_cliente = ctk.CTkEntry(form, width=200)
        self.id_cliente.grid(row=0, column=1)

        ctk.CTkLabel(form, text="Peso (kg):").grid(row=1, column=0, padx=10, pady=10)
        self.peso = ctk.CTkEntry(form, width=200)
        self.peso.grid(row=1, column=1)

        # Botones
        botones = ctk.CTkFrame(self)
        botones.pack(pady=10)

        ctk.CTkButton(botones, text="Registrar Peso",
                    command=self.registrar_peso).grid(row=0, column=0, padx=10)
        ctk.CTkButton(botones, text="Cargar Historial",
                    command=self.cargar).grid(row=0, column=1, padx=10)
        ctk.CTkButton(botones, text="Mostrar Gráfica",
                    command=self.mostrar_grafica).grid(row=0, column=2, padx=10)

        # Tabla
        self.tabla = ttk.Treeview(self, columns=("ID","Peso","Fecha"), show="headings")
        for col in ("ID","Peso","Fecha"):
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=150, anchor="center")
        self.tabla.pack(fill="both", expand=True, pady=10)

    def registrar_peso(self):
        id_cliente = self.id_cliente.get()
        peso = self.peso.get()
        if not id_cliente or not peso:
            return

        fecha = datetime.now().date()
        self.crud.registrar_peso(id_cliente, peso, fecha)
        self.cargar()

    def cargar(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for p in self.crud.obtener_pesos():
            # p = (id_cliente, peso, fecha)
            self.tabla.insert("", "end", values=p)

    def mostrar_grafica(self):
        datos = self.crud.obtener_pesos()
        if not datos:
            return

        fechas = [d[2] for d in datos]
        pesos = [float(d[1]) for d in datos]

        plt.figure()
        plt.plot(fechas, pesos, marker="o")
        plt.title("Historial de Peso")
        plt.xlabel("Fecha")
        plt.ylabel("Peso (kg)")
        plt.grid(True)
        plt.tight_layout()
        plt.show()
