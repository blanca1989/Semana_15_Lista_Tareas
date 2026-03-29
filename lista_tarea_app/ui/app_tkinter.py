import tkinter as tk
from tkinter import ttk, messagebox
from modelos.tarea import Tarea


class AppTareas(tk.Tk):
    def __init__(self, servicio):
        super().__init__()
        self.servicio = servicio
        self._id_seleccionado = None

        self.title("Lista de Tareas - CRUD")
        self.geometry("820x520")

        self._configurar_interfaz()
        self._registrar_eventos()

    def _configurar_interfaz(self):
        frame = tk.Frame(self)
        frame.pack(pady=10)

        tk.Label(frame, text="ID").grid(row=0, column=0)
        self.ent_id = ttk.Entry(frame)
        self.ent_id.grid(row=0, column=1)

        tk.Label(frame, text="Descripción").grid(row=0, column=2)
        self.ent_desc = ttk.Entry(frame, width=40)
        self.ent_desc.grid(row=0, column=3)

        self.tabla = ttk.Treeview(self, columns=("id", "desc", "estado"), show="headings")
        self.tabla.heading("id", text="ID")
        self.tabla.heading("desc", text="Descripción")
        self.tabla.heading("estado", text="Estado")
        self.tabla.pack(fill="both", expand=True)

        tk.Button(self, text="Agregar", command=self._registrar).pack()
        tk.Button(self, text="Completar", command=self._completar).pack()
        tk.Button(self, text="Eliminar", command=self._eliminar).pack()

    # ================= EVENTOS =================

    def _registrar_eventos(self):
        self.ent_desc.bind("<Return>", self._evento_enter)
        self.tabla.bind("<Delete>", self._evento_delete)
        self.tabla.bind("<Double-1>", self._evento_doble_click)
        self.tabla.bind("<<TreeviewSelect>>", self._seleccionar)

    def _evento_enter(self, event):
        self._registrar()

    def _evento_delete(self, event):
        self._eliminar()

    def _evento_doble_click(self, event):
        self._completar()

    # ================= CRUD =================

    def _registrar(self):
        try:
            tarea = Tarea(self.ent_id.get(), self.ent_desc.get())
            self.servicio.registrar_tarea(tarea)
            self._actualizar_tabla()
            self._limpiar()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def _completar(self):
        if self._id_seleccionado:
            self.servicio.completar_tarea(self._id_seleccionado)
            self._actualizar_tabla()

    def _eliminar(self):
        if self._id_seleccionado:
            self.servicio.eliminar_tarea(self._id_seleccionado)
            self._actualizar_tabla()
            self._limpiar()

    def _actualizar_tabla(self):
        for i in self.tabla.get_children():
            self.tabla.delete(i)

        for t in self.servicio.obtener_todas():
            estado = "✔ Completada" if t.completada else "Pendiente"
            self.tabla.insert("", tk.END, values=(t.id, t.descripcion, estado))

    def _seleccionar(self, event):
        sel = self.tabla.selection()
        if sel:
            valores = self.tabla.item(sel[0])["values"]
            self._id_seleccionado = valores[0]

    def _limpiar(self):
        self.ent_id.delete(0, tk.END)
        self.ent_desc.delete(0, tk.END)
        self._id_seleccionado = None