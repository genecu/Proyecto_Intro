import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random


# ---------------- ABOUT ----------------
def abrir_about():
    about = tk.Toplevel()
    about.title("About")
    about.geometry("500x350")

    texto = """
___________________________________________
Instituto Tecnologico de Costa Rica         *
Ingenieria en Computadores                  *
Curso: Introduccion a la programación       *
                                            *
Santiago Gamboa Ramírez                     *
Disney's Epic Adventure                     *
                                            *
Genesis Cubillo Diaz                        *
27/04/2026                                  *
Version: 3.14.3                             *
____________________________________________*
"""

    tk.Label(
        about,
        text=texto,
        font=("Courier", 10),
        justify="left"
    ).pack(pady=20)

    tk.Button(
        about,
        text="Cerrar",
        command=about.destroy
    ).pack(pady=10)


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


# ---------------- RUTAS ----------------
rutas = {
    "Anna": r"C:\Users\gecub\OneDrive\Desktop\intro\anna.gif",
    "Ariel": r"C:\Users\gecub\OneDrive\Desktop\intro\ariel.gif",
    "Baymax": r"C:\Users\gecub\OneDrive\Desktop\intro\baymax.gif",
    "Blancanieves": r"C:\Users\gecub\OneDrive\Desktop\intro\blancanieves.gif",
    "Buzz": r"C:\Users\gecub\OneDrive\Desktop\intro\buzz.gif",
    "Elsa": r"C:\Users\gecub\OneDrive\Desktop\intro\elsa.gif",
    "Gus": r"C:\Users\gecub\OneDrive\Desktop\intro\gus.gif",
    "Judy": r"C:\Users\gecub\OneDrive\Desktop\intro\judy.gif",
    "Mickey": r"C:\Users\gecub\OneDrive\Desktop\intro\mickey.gif",
    "Olaf": r"C:\Users\gecub\OneDrive\Desktop\intro\olaf.gif",
    "Peter Pan": r"C:\Users\gecub\OneDrive\Desktop\intro\peterpan.gif",
    "Simba": r"C:\Users\gecub\OneDrive\Desktop\intro\simba.gif",
    "Tinkerbell": r"C:\Users\gecub\OneDrive\Desktop\intro\tinkerbell.gif",
    "Winnie the Pooh": r"C:\Users\gecub\OneDrive\Desktop\intro\winnie.gif",
    "Woody": r"C:\Users\gecub\OneDrive\Desktop\intro\woody.gif"
}


# ---------------- MAPA ----------------
def abrir_mapa(nombre, avatar):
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

    canvas.create_text(
        400, 30,
        text=f"Jugador: {nombre}",
        fill="white",
        font=("Press Start 2P", 12)
    )

    def ir(lugar):
        messagebox.showinfo("Mapa", f"Elegiste: {lugar}")
        ventana.destroy()
        seleccionar_personaje(nombre, lugar, avatar)

    lugares = [
        (130, 130, "Castillo", "red"),
        (300, 200, "Rio", "blue"),
        (550, 100, "Cueva", "gray"),
        (200, 350, "Bosque", "green"),
        (400, 420, "Desierto", "yellow"),
    ]

    for i, (x, y, lugar, color) in enumerate(lugares):
        tag = f"l{i}"
        canvas.create_oval(x, y, x+30, y+30, fill=color, tags=tag)
        canvas.tag_bind(tag, "<Button-1>", lambda e, l=lugar: ir(l))


# ---------------- PERSONAJES ----------------
def seleccionar_personaje(nombre, lugar, avatar):
    ventana = tk.Toplevel()
    ventana.title("Seleccionar personajes")
    ventana.geometry("1000x700")

    canvas = tk.Canvas(ventana, width=1000, height=700)
    canvas.pack()

    fondo = ImageTk.PhotoImage(
        Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\fondo_personajes.jpg").resize((1000, 700))
    )
    canvas.create_image(0, 0, anchor="nw", image=fondo)
    canvas.image = fondo

    personajes = list(rutas.keys())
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
            abrir_pelea(nombre, lugar, seleccionados)

    animaciones = {}
    botones = {}

    for p in personajes:
        animaciones[p] = cargar_gif_animado(rutas.get(p, rutas["Mickey"]))

    for i, p in enumerate(personajes):
        btn = tk.Button(
            ventana,
            image=animaciones[p][0],
            text=p,
            compound="top",
            command=lambda p=p: seleccionar(p)
        )
        btn.place(x=60 + (i % 5) * 180, y=140 + (i // 5) * 180)
        botones[p] = btn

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

    tk.Button(
        ventana,
        text="Continuar",
        font=("Press Start 2P", 10),
        command=continuar
    ).place(x=450, y=620)


# ---------------- PELEA ----------------
def abrir_pelea(nombre, lugar, personajes):

    ventana = tk.Toplevel()
    ventana.title("Pelea")
    ventana.geometry("1000x600")

    canvas = tk.Canvas(ventana, width=1000, height=600)
    canvas.pack()

    fondo_img = ImageTk.PhotoImage(
        Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\escenario.jpg").resize((1000, 600))
    )
    canvas.create_image(0, 0, anchor="nw", image=fondo_img)
    ventana.img_refs = [fondo_img]

    estado = {
        "index": 0,
        "vida_j": 100,
        "vida_e": 120
    }

    txt_j = canvas.create_text(300, 80, text="", fill="white", font=("Press Start 2P", 10))
    txt_e = canvas.create_text(700, 80, text="Enemigo: 120", fill="white", font=("Press Start 2P", 10))

    enemigo_path = r"C:\Users\gecub\OneDrive\Desktop\intro\enemigo.jpg"

    img_e = ImageTk.PhotoImage(Image.open(enemigo_path).resize((180, 180)))
    canvas.create_image(700, 300, image=img_e)
    ventana.img_refs.append(img_e)

    def cargar_personaje():
        actual = personajes[estado["index"]]

        img = ImageTk.PhotoImage(
            Image.open(rutas.get(actual, rutas["Mickey"])).resize((180, 180))
        )

        canvas.create_image(300, 300, image=img)
        ventana.img_refs.append(img)

        canvas.itemconfig(txt_j, text=f"{actual}: {estado['vida_j']}")

    cargar_personaje()

    def calcular_dano(atk, defensa):
        d = atk - defensa
        return d if d > 0 else 1

    def turno_enemigo(n=1):
        if n == 0:
            return

        if estado["vida_e"] <= 0 or estado["vida_j"] <= 0:
            return

        atk_j = random.randint(25, 40)
        def_j = 20

        hollow_atk = random.randint(25, 40)
        hollow_def = random.randint(5, 10)

        estado["vida_e"] -= calcular_dano(atk_j, hollow_def)
        estado["vida_j"] -= calcular_dano(hollow_atk, def_j)

        actual = personajes[estado["index"]]

        canvas.itemconfig(txt_e, text=f"Enemigo: {estado['vida_e']}")
        canvas.itemconfig(txt_j, text=f"{actual}: {estado['vida_j']}")

        if estado["vida_e"] <= 0:
            messagebox.showinfo("Victoria", "Ganaste")
            ventana.destroy()
            return

        if estado["vida_j"] <= 0:
            cambiar_personaje()
            return

        turno_enemigo(n - 1)

    def atacar():
        atk_j = random.randint(10, 18)
        hollow_def = random.randint(5, 10)

        estado["vida_e"] -= calcular_dano(atk_j, hollow_def)
        canvas.itemconfig(txt_e, text=f"Enemigo: {estado['vida_e']}")

        if estado["vida_e"] <= 0:
            messagebox.showinfo("Victoria", "Ganaste")
            ventana.destroy()
            return

        turno_enemigo(1)

    def cambiar_personaje():
        estado["index"] += 1

        if estado["index"] >= len(personajes):
            messagebox.showinfo("Derrota", "Perdiste")
            ventana.destroy()
            return

        estado["vida_j"] = 100
        cargar_personaje()

    tk.Button(ventana, text="Atacar", command=atacar).place(x=420, y=520)
    tk.Button(ventana, text="Cambiar personaje", command=cambiar_personaje).place(x=540, y=520)


# ---------------- INICIO ----------------
ventana = tk.Tk()
ventana.title("Disney Game")
ventana.geometry("1000x600")

canvas = tk.Canvas(ventana, width=1000, height=600)
canvas.pack()

gif = Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\fondo.gif")

frames = []
try:
    while True:
        frame = gif.copy().resize((1000, 600))
        frames.append(ImageTk.PhotoImage(frame))
        gif.seek(len(frames))
except EOFError:
    pass

img = canvas.create_image(0, 0, anchor="nw", image=frames[0])

def animar(i=0):
    canvas.itemconfig(img, image=frames[i])
    ventana.after(80, animar, (i + 1) % len(frames))

animar()

canvas.create_text(500, 250, text="Disney Game", font=("Press Start 2P", 20))
canvas.create_text(500, 300, text="Escriba su nombre:", font=("Press Start 2P", 12))

entrada = tk.Entry(ventana)
entrada.place(x=450, y=320)

def continuar():
    nombre = entrada.get().strip()
    if nombre == "":
        messagebox.showwarning("Error", "Digite su nombre")
        return
    ventana.withdraw()
    abrir_mapa(nombre, "avatar")

tk.Button(ventana, text="Continuar", font=("Press Start 2P", 10), command=continuar).place(x=480, y=360)

# 🔥 BOTÓN ABOUT
tk.Button(
    ventana,
    text="About",
    font=("Press Start 2P", 10),
    command=abrir_about
).place(x=480, y=400)

ventana.mainloop()