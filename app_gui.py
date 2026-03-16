# Importamos la librería Tkinter
import tkinter as tk
from tkinter import messagebox

# -----------------------------
# Función para agregar tareas
# -----------------------------
def agregar_tarea():
    # Obtener el texto del campo de entrada
    tarea = entrada_tarea.get()
    
    # Verificamos que no esté vacío
    if tarea != "":
        lista_tareas.insert(tk.END, tarea)  
        entrada_tarea.delete(0, tk.END)     
    else:
        messagebox.showwarning("Advertencia", "Ingrese una tarea")

# -----------------------------
# Función para limpiar tareas
# -----------------------------
def limpiar_tarea():
    try:
        # Obtener el índice de la tarea seleccionada
        seleccion = lista_tareas.curselection()
        lista_tareas.delete(seleccion)
    except:
        # Si no hay selección, limpiar el campo de texto
        entrada_tarea.delete(0, tk.END)

# -----------------------------
# Crear ventana principal
# -----------------------------
ventana = tk.Tk()
ventana.title("Gestor de Tareas")
ventana.geometry("300x350")

# -----------------------------
# Etiqueta
# -----------------------------
label_titulo = tk.Label(ventana, text="Ingrese una tarea:")
label_titulo.pack(pady=5)

# -----------------------------
# Campo de texto
# -----------------------------
entrada_tarea = tk.Entry(ventana, width=30)
entrada_tarea.pack(pady=5)

# -----------------------------
# Botón Agregar
# -----------------------------
boton_agregar = tk.Button(ventana, text="Agregar", command=agregar_tarea)
boton_agregar.pack(pady=5)

# -----------------------------
# Lista de tareas
# -----------------------------
lista_tareas = tk.Listbox(ventana, width=40, height=10)
lista_tareas.pack(pady=10)

# -----------------------------
# Botón Limpiar
# -----------------------------
boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar_tarea)
boton_limpiar.pack(pady=5)

# Ejecutar la aplicación
ventana.mainloop()