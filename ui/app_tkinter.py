import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicio import TareaServicio

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas PRO FINAL")
        self.root.geometry("420x450")

        self.servicio = TareaServicio()

        self.entry = tk.Entry(root, width=30, font=("Arial",12))
        self.entry.pack(pady=10)
        self.entry.focus()
        self.entry.bind("<Return>", lambda e: self.agregar())

        tk.Button(root,text="Agregar",command=self.agregar).pack()
        tk.Button(root,text="Completar",command=self.completar).pack()
        tk.Button(root,text="Eliminar",command=self.eliminar).pack()

        self.lista = tk.Listbox(root,width=50,height=15,font=("Arial",11))
        self.lista.pack(pady=10)
        self.lista.bind("<Double-1>", lambda e: self.completar())

        self.root.bind("<c>", lambda e: self.completar())
        self.root.bind("<Delete>", lambda e: self.eliminar())
        self.root.bind("<Escape>", lambda e: self.root.quit())

        self.stats = tk.Label(root, font=("Arial",10,"bold"))
        self.stats.pack()

        self.actualizar()

    def actualizar(self):
        self.lista.delete(0, tk.END)
        tareas = self.servicio.obtener_tareas()
        comp = 0

        for i,t in enumerate(tareas):
            self.lista.insert(tk.END, str(t))
            if t.completada:
                self.lista.itemconfig(i, {'fg':'green'})
                comp += 1
            else:
                self.lista.itemconfig(i, {'fg':'red'})

        self.stats.config(text=f"Total: {len(tareas)} | Completadas: {comp}")

    def agregar(self):
        txt = self.entry.get()
        if not txt.strip():
            messagebox.showwarning("Aviso","Ingrese una tarea")
            return
        self.servicio.agregar_tarea(txt)
        self.entry.delete(0, tk.END)
        self.actualizar()

    def completar(self):
        try:
            i = self.lista.curselection()[0]
            self.servicio.completar_tarea(i)
            self.lista.itemconfig(i, {'bg':'lightgreen'})
            self.root.after(300, self.actualizar)
        except:
            messagebox.showwarning("Aviso","Seleccione una tarea")

    def eliminar(self):
        try:
            i = self.lista.curselection()[0]
            if messagebox.askyesno("Confirmar","¿Eliminar tarea?"):
                self.servicio.eliminar_tarea(i)
                self.actualizar()
        except:
            messagebox.showwarning("Aviso","Seleccione una tarea")
