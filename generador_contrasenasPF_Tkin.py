# Generador seguro de contraseñas - Versión con ventana gráfica (Tkinter)
# Proyecto Integrador - Anthony Cruz T. - UIDE
# Asignatura: Lógica de Programación - Profesora: Lilian Marlene Aman Ramos
# Fecha: 13 de diciembre de 2026
#
# Valor agregado del proyecto: además de la versión de consola, el sistema
# tiene una ventana gráfica hecha con tkinter, la librería nativa de Python
# para interfaces. La lógica es la misma: diccionario de grupos con tuplas,
# listas para los elegidos, el pool y el historial, y funciones propias.

import secrets
import tkinter as tk
from tkinter import messagebox

# Diccionario: nombre del grupo -> tupla de caracteres (no se modifican).
GRUPOS = {
    "Mayúsculas": tuple("ABCDEFGHIJKLMNOPQRSTUVWXYZ"),
    "Minúsculas": tuple("abcdefghijklmnopqrstuvwxyz"),
    "Números": tuple("0123456789"),
    "Símbolos": tuple("!@#$%&*?+-"),
}


def construir_pool(elegidos):
    # Lista de caracteres permitidos según los grupos elegidos.
    pool = []
    for nombre in elegidos:
        for caracter in GRUPOS[nombre]:
            pool.append(caracter)
    return pool


def generar_contrasena(longitud, pool):
    contrasena = ""
    for i in range(longitud):
        posicion = secrets.randbelow(len(pool))
        contrasena = contrasena + pool[posicion]
    return contrasena


def clasificar_nivel(longitud, tipos):
    if longitud < 8 or tipos == 1:
        return "débil"
    elif longitud >= 12 and tipos == 4:
        return "fuerte"
    else:
        return "media"


# Lista de diccionarios: historial de contraseñas de la sesión.
historial = []


def al_generar():
    # Se ejecuta cuando el usuario presiona el botón "Generar contraseña".
    texto_longitud = entrada_longitud.get()
    if not texto_longitud.isdigit():
        messagebox.showwarning("Longitud inválida",
                               "La longitud debe ser un número entre 4 y 20.")
        return
    longitud = int(texto_longitud)
    if longitud < 4 or longitud > 20:
        messagebox.showwarning("Longitud inválida",
                               "La longitud debe ser un número entre 4 y 20.")
        return

    # Lista con los grupos que el usuario marcó en las casillas.
    elegidos = []
    for nombre in GRUPOS:
        if variables_grupos[nombre].get():
            elegidos.append(nombre)
    if len(elegidos) == 0:
        messagebox.showinfo("Sin tipos elegidos",
                            "No elegiste ningún tipo. Se usarán solo minúsculas.")
        elegidos.append("Minúsculas")

    pool = construir_pool(elegidos)
    contrasena = generar_contrasena(longitud, pool)
    nivel = clasificar_nivel(longitud, len(elegidos))

    etiqueta_contrasena.config(text=contrasena)
    colores = {"débil": "#c0392b", "media": "#d9a514", "fuerte": "#2e7d4f"}
    etiqueta_nivel.config(text="Nivel de seguridad: " + nivel,
                          fg=colores[nivel])

    historial.append({
        "contrasena": contrasena,
        "longitud": longitud,
        "tipos": len(elegidos),
        "nivel": nivel,
    })
    lista_historial.insert(tk.END, contrasena + "  (" + nivel + ")")


# --- Ventana principal ---
ventana = tk.Tk()
ventana.title("Generador Seguro de Contraseñas")
ventana.geometry("460x560")
ventana.configure(bg="#10233f")

titulo = tk.Label(ventana, text="Generador Seguro de Contraseñas",
                  font=("Arial", 16, "bold"), bg="#10233f", fg="white")
titulo.pack(pady=14)

marco = tk.Frame(ventana, bg="white", padx=18, pady=14)
marco.pack(fill="both", expand=True, padx=16, pady=(0, 16))

tk.Label(marco, text="Longitud de la contraseña (de 4 a 20):",
         font=("Arial", 11), bg="white").pack(anchor="w")
entrada_longitud = tk.Entry(marco, font=("Arial", 12), width=10)
entrada_longitud.insert(0, "16")
entrada_longitud.pack(anchor="w", pady=(2, 10))

tk.Label(marco, text="Tipos de caracteres:",
         font=("Arial", 11), bg="white").pack(anchor="w")
# Diccionario de variables de las casillas: nombre -> True/False.
variables_grupos = {}
for nombre in GRUPOS:
    variable = tk.BooleanVar(value=True)
    variables_grupos[nombre] = variable
    casilla = tk.Checkbutton(marco, text=nombre, variable=variable,
                             font=("Arial", 11), bg="white")
    casilla.pack(anchor="w")

boton = tk.Button(marco, text="Generar contraseña", command=al_generar,
                  font=("Arial", 12, "bold"), bg="#2e7d4f", fg="white",
                  padx=14, pady=6)
boton.pack(pady=12)

etiqueta_contrasena = tk.Label(marco, text="Tu contraseña aparecerá aquí",
                               font=("Courier", 14, "bold"), bg="white",
                               fg="#10233f")
etiqueta_contrasena.pack()
etiqueta_nivel = tk.Label(marco, text="", font=("Arial", 11, "bold"),
                          bg="white")
etiqueta_nivel.pack(pady=(2, 10))

tk.Label(marco, text="Historial de la sesión:",
         font=("Arial", 11), bg="white").pack(anchor="w")
lista_historial = tk.Listbox(marco, font=("Courier", 10), height=6)
lista_historial.pack(fill="x")

ventana.mainloop()
