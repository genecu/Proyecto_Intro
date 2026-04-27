# librerias
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random

# ---------------- CARGA PERSONAJES DESDE ARCHIVO ----------------
# formato: nombre,atk,def,vida,avatar

def cargar_personajes():
    personajes = []
    try:
        with open("personajes.txt", "r", encoding="utf-8") as f:
            for linea in f:
                datos = linea.strip().split(",")
                if len(datos) == 5:
                    personajes.append({
                        "nombre": datos[0],
                        "atk": int(datos[1]),
                        "def": int(datos[2]),
                        "vida": int(datos[3]),
                        "vida_max": int(datos[3]),
                        "avatar": datos[4]
                    })
    except:
        messagebox.showerror("Error", "No se encontró personajes.txt")
    return personajes

PERSONAJES = []  # se carga luego

# ---------------- GIFS ----------------
def cargar_gif_animado(ruta, size=(80, 80)):
    frames = []
    gif = Image.open(ruta)

    try:
        while True:
            frame = gif.copy().resize(size)
            frames.append(ImageTk.PhotoImage(frame))
            gif.seek(len(frames))
    except EOFError:
        pass

    return frames

# ---------------- ABOUT ----------------
def about():
    messagebox.showinfo("About", "Proyecto Disney RPG\nTkinter - Juego de pelea por turnos")

# ---------------- SELECCIÓN PERSONAJES ----------------
def seleccionar_personaje(nombre, lugar, seleccionados, avatar):
    ventana = tk.Toplevel()
    ventana.title("Seleccionar personajes")
    ventana.geometry("800x500")

    canvas = tk.Canvas(ventana, width=800, height=500)
    canvas.pack()

    seleccion = []

    def toggle(p):
        if p in seleccion:
            seleccion.remove(p)
        elif len(seleccion) < 3:
            seleccion.append(p)

    def continuar():
        if len(seleccion) != 3:
            messagebox.showwarning("Error", "Debes elegir 3 personajes")
            return
        ventana.destroy()
        abrir_pelea(nombre, lugar, seleccion)

    x = 50
    for p in PERSONAJES:
        btn = tk.Button(ventana, text=p["nombre"], command=lambda p=p: toggle(p))
        btn.place(x=x, y=200)
        x += 140

    tk.Button(ventana, text="Continuar", command=continuar).place(x=350, y=420)

# ---------------- MAPA ----------------
def abrir_mapa(nombre, avatar):
    ventana = tk.Toplevel()
    ventana.title("Mapa")
    ventana.geometry("800x500")

    lugares = ["Castillo", "Rio", "Cueva", "Bosque", "Desierto"]

    def ir(l):
        ventana.destroy()
        seleccionar_personaje(nombre, l, [], avatar)

    for l in lugares:
        tk.Button(ventana, text=l, command=lambda l=l: ir(l)).pack()

# ---------------- PELEA ----------------
def abrir_pelea(nombre, lugar, personajes):
    ventana = tk.Toplevel()
    ventana.title("PELEA")
    ventana.geometry("800x500")

    if len(personajes) == 0:
        messagebox.showinfo("Fin", "Sin personajes")
        return

    enemigo = {
        "nombre": "Hollow",
        "atk": random.randint(10, 30),
        "def": random.randint(5, 20),
        "vida": 150,
        "vida_max": 150
    }

    def daño(a, d):
        return max(1, a - d)

    actual = personajes[0]

    label = tk.Label(ventana, text="")
    label.pack()

    def atacar():
        nonlocal actual

        dmg_j = daño(actual["atk"], enemigo["def"])
        dmg_e = daño(enemigo["atk"], actual["def"])

        enemigo["vida"] -= dmg_j
        actual["vida"] -= dmg_e

        if enemigo["vida"] <= 0:
            messagebox.showinfo("Victoria", "Ganaste el combate")
            personajes.append(enemigo)
            ventana.destroy()
            return

        if actual["vida"] <= 0:
            personajes.pop(0)
            if len(personajes) == 0:
                messagebox.showinfo("Derrota", "Te quedaste sin personajes")
                ventana.destroy()
                return
            actual = personajes[0]

        label.config(text=f"{actual['nombre']} vs Hollow")

    tk.Button(ventana, text="Atacar", command=atacar).pack()

# ---------------- INICIO ----------------
ventana = tk.Tk()
ventana.title("Disney RPG")
ventana.geometry("900x600")

nombre = tk.StringVar()
avatar = tk.StringVar()

PERSONAJES = cargar_personajes()

# UI INICIAL
frame = tk.Frame(ventana)
frame.pack()

tk.Label(frame, text="Nombre").pack()
tk.Entry(frame, textvariable=nombre).pack()

tk.Label(frame, text="Avatar").pack()
for av in ["a1.gif", "a2.gif", "a3.gif"]:
    tk.Radiobutton(frame, text=av, variable=avatar, value=av).pack()

tk.Button(frame, text="INICIAR", command=lambda: abrir_mapa(nombre.get(), avatar.get())).pack()
tk.Button(frame, text="ABOUT", command=about).pack()

ventana.mainloop()