 # librerias
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk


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


# ---------------- SELECCIÓN ----------------
def seleccionar_personaje(nombre, lugar):
    ventana = tk.Toplevel()
    ventana.title("Seleccionar personajes")
    ventana.geometry("800x500")

    canvas = tk.Canvas(ventana, width=800, height=500)
    canvas.pack()

    fondo = ImageTk.PhotoImage(
        Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\fondo_personajes.jpg").resize((800, 500))
    )
    canvas.create_image(0, 0, anchor="nw", image=fondo)
    canvas.image = fondo

    canvas.create_text(400, 40, text="Elija 3 personajes",
                       font=("Press Start 2P", 14, "bold"), fill="white")

    canvas.create_text(400, 80, text=f"Lugar: {lugar}",
                       font=("Press Start 2P", 10), fill="white")

    seleccionados = []

    def seleccionar(p):
        if p in seleccionados:
            seleccionados.remove(p)
        elif len(seleccionados) < 3:
            seleccionados.append(p)
        else:
            messagebox.showwarning("Límite", "Solo 3 personajes")

    def continuar():
        if len(seleccionados) != 3:
            messagebox.showwarning("Error", "Elegí 3 personajes")
        else:
            ventana.destroy()
            #abrir_pelea(nombre, lugar, seleccionados)..... cuando este listo poner esta linea

    personajes = ["Mickey", "Buzz", "Blanca Nieves", "Olaf", "Baymax"]

    rutas = {
        "Mickey": r"C:\Users\gecub\OneDrive\Desktop\intro\mickey.gif",
        "Buzz": r"C:\Users\gecub\OneDrive\Desktop\intro\buzz.gif",
        "Blanca Nieves": r"C:\Users\gecub\OneDrive\Desktop\intro\blancanieves.gif",
        "Olaf": r"C:\Users\gecub\OneDrive\Desktop\intro\olaf.gif",
        "Baymax": r"C:\Users\gecub\OneDrive\Desktop\intro\baymax.gif",
    }

    animaciones = {p: cargar_gif_animado(rutas[p]) for p in personajes}
    ventana.animaciones = animaciones

    botones = {}
    x = 80

    for p in personajes:
        btn = tk.Button(
            ventana,
            image=animaciones[p][0],
            text=p,
            compound="top",
            command=lambda p=p: seleccionar(p)
        )
        btn.place(x=x, y=200)
        botones[p] = btn
        x += 140

    def animar():
        for p in personajes:
            frames = animaciones[p]
            btn = botones[p]

            if not hasattr(btn, "frame"):
                btn.frame = 0

            btn.config(image=frames[btn.frame])
            btn.frame = (btn.frame + 1) % len(frames)

        ventana.after(100, animar)

    animar()

    tk.Button(ventana, text="Continuar",
              command=continuar).place(x=350, y=420)


# ---------------- MAPA ----------------
def abrir_mapa(nombre):
    ventana = tk.Toplevel()
    ventana.title("Mapa")
    ventana.geometry("800x500")

    canvas = tk.Canvas(ventana, width=800, height=500)
    canvas.pack()

    fondo = ImageTk.PhotoImage(
        Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\mapa_juego.jpg").resize((800, 500))
    )
    canvas.create_image(0, 0, anchor="nw", image=fondo)
    canvas.image = fondo

    canvas.create_text(400, 30, text=f"Jugador: {nombre}",
                       fill="white", font=("Press Start 2P", 14, "bold"))

    def ir(lugar):
        messagebox.showinfo("Lugar", f"Elegiste: {lugar}")
        ventana.destroy()
        seleccionar_personaje(nombre, lugar)

    lugares = [
        (130, 130, "Castillo", "red"),
        (300, 200, "Rio", "blue"),
        (550, 100, "Cueva", "green"),
        (200, 350, "Bosque", "yellow"),
        (400, 420, "Desierto", "purple"),
    ]

    for i, (x, y, nombre_lugar, color) in enumerate(lugares):
        tag = f"l{i}"
        canvas.create_oval(x, y, x+30, y+30, fill=color, tags=tag)
        canvas.tag_bind(tag, "<Button-1>",
                        lambda e, l=nombre_lugar: ir(l))
