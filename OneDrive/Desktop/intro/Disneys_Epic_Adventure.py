#                                                           _______________________
#__________________________________________________________/DISNEY'S EPIC ADVENTURE


#librebrias
import tkinter as tk #pestañas, diseño etc
from tkinter import messagebox #ventanas emergentes
from PIL import Image, ImageTk #imagenes y gifs
import random #para ataque aletarios enemigo


# _________________________________________________________VENTANA FINAL
def ventana_final(ventana_pelea, ventana_principal, nombre, resultado):
    popup = tk.Toplevel()
    popup.title("Resultado")
    popup.geometry("350x200")

    tk.Label(
        popup,
        text=resultado,
        font=("Press Start 2P", 10),
        wraplength=300,
        justify="center"
    ).pack(pady=20)

    def continuar():
        popup.destroy()
        ventana_pelea.destroy()
        ventana_principal.deiconify()
        abrir_mapa(nombre, "avatar")

    def salir():
        ventana_principal.destroy()

    tk.Button(popup, text="Continuar",
              font=("Press Start 2P", 8),
              command=continuar).pack(pady=5)

    tk.Button(popup, text="Salir",
              font=("Press Start 2P", 8),
              command=salir).pack(pady=5)


# _________________________________________________________ABOUT
def abrir_about():
    about = tk.Toplevel()
    about.title("About")
    about.geometry("500x350")

    texto = """
Instituto Tecnologico de Costa Rica
Ingenieria en Computadores
Curso: Introduccion a la programación

Disney's Epic Adventure
Genesis Cubillo Diaz
"""
    tk.Label(about, text=texto, font=("Courier", 10)).pack(pady=20)
    tk.Button(about, text="Cerrar", command=about.destroy).pack()


#__________________________________________________________GIF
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


# ___________________________________________________________RUTAS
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

# ___________________________________________________________ATAQUES
ataques = {
    "Anna": 1000, "Ariel": 5, "Baymax": 5, "Blancanieves": 5,
    "Buzz": 5, "Elsa": 5, "Gus": 5, "Judy": 5,
    "Mickey": 5, "Olaf": 5, "Peter Pan": 5,
    "Simba": 5, "Tinkerbell": 5, "Winnie the Pooh": 5, "Woody": 5
}


# ___________________________________________________________MAPA
def abrir_mapa(nombre, avatar):
    ventana_mapa = tk.Toplevel()
    ventana_mapa.geometry("800x500")

    canvas = tk.Canvas(ventana_mapa, width=800, height=500)
    canvas.pack()

    fondo = ImageTk.PhotoImage(
        Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\mapa_juego.jpg").resize((800, 500))
    )
    canvas.create_image(0, 0, anchor="nw", image=fondo)
    ventana_mapa.image = fondo

    def ir(lugar):
        popup = tk.Toplevel()
        popup.geometry("300x150")

        tk.Label(popup, text=f"Elegiste: {lugar}",
                 font=("Press Start 2P", 10)).pack(pady=20)

        tk.Button(
            popup,
            text="Continuar",
            font=("Press Start 2P", 8),
            command=lambda: [popup.destroy(), ventana_mapa.destroy(),
                             seleccionar_personaje(nombre, lugar, avatar)]
        ).pack()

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


#_____________________________________________________________SELECCION DE PERSONAJES
def seleccionar_personaje(nombre, lugar, avatar):
    ventana = tk.Toplevel()
    ventana.geometry("1000x700")

    canvas = tk.Canvas(ventana, width=1000, height=700)
    canvas.pack()

    fondo = ImageTk.PhotoImage(
        Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\fondo_personajes.jpg").resize((1000, 700))
    )
    canvas.create_image(0, 0, anchor="nw", image=fondo)
    ventana.image = fondo

    personajes = list(rutas.keys())
    seleccionados = []

    animaciones = {}
    botones = {}

    for p in personajes:
        animaciones[p] = cargar_gif_animado(rutas[p])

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
            abrir_pelea(nombre, lugar, seleccionados, root)

    for i, p in enumerate(personajes):
        btn = tk.Button(
            ventana,
            image=animaciones[p][0],
            text=p,
            compound="top",
            font=("Press Start 2P", 6),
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


#______________________________________________________________PELEA
def abrir_pelea(nombre, lugar, personajes, ventana_principal):

    ventana = tk.Toplevel()
    ventana.geometry("1000x600")

    canvas = tk.Canvas(ventana, width=1000, height=600)
    canvas.pack()

    fondo = ImageTk.PhotoImage(
        Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\escenario.jpg").resize((1000, 600))
    )
    canvas.create_image(0, 0, anchor="nw", image=fondo)
    ventana.img_refs = [fondo]

    equipo_j = [{"nombre": p, "vida": 100} for p in personajes]
    equipo_e = [{"nombre": random.choice(list(rutas.keys())), "vida": 100} for _ in range(3)]

    index_j = 0
    index_e = 0

    def calcular_dano(base):
        return base 

    def dibujar():#para dibujar 
        canvas.delete("pj")
        ventana.img_refs = [fondo]

        pj = equipo_j[index_j]
        pe = equipo_e[index_e]

        img_j = ImageTk.PhotoImage(Image.open(rutas[pj["nombre"]]).resize((200, 200)))
        img_e = ImageTk.PhotoImage(Image.open(rutas[pe["nombre"]]).resize((200, 200)))

        canvas.create_image(250, 300, image=img_j, tags="pj")
        canvas.create_image(750, 300, image=img_e, tags="pj")

        canvas.create_text(250, 450, text=f"{pj['nombre']} ({pj['vida']})",
                           fill="white", font=("Press Start 2P", 8), tags="pj")

        canvas.create_text(750, 450, text=f"{pe['nombre']} ({pe['vida']})",
                           fill="white", font=("Press Start 2P", 8), tags="pj")

        ventana.img_refs.extend([img_j, img_e])

        # RECURSIVIDAD: equipo jugador
        def dibujar_equipo_j(i, x):
            if i >= len(equipo_j):
                return
            if i != index_j:
                p = equipo_j[i]
                img = ImageTk.PhotoImage(Image.open(rutas[p["nombre"]]).resize((80, 80)))
                canvas.create_image(x, 550, image=img, tags="pj")
                canvas.create_text(x, 590, text=f"{p['vida']}",
                                   fill="white", font=("Press Start 2P", 5), tags="pj")
                ventana.img_refs.append(img)
                x += 100
            dibujar_equipo_j(i + 1, x)

        dibujar_equipo_j(0, 100)

        # RECURSIVIDAD: equipo enemigo
        def dibujar_equipo_e(i, x):
            if i >= len(equipo_e):
                return
            if i != index_e:
                p = equipo_e[i]
                img = ImageTk.PhotoImage(Image.open(rutas[p["nombre"]]).resize((80, 80)))
                canvas.create_image(x, 80, image=img, tags="pj")
                canvas.create_text(x, 120, text=f"{p['vida']}",
                                   fill="white", font=("Press Start 2P", 5), tags="pj")
                ventana.img_refs.append(img)
                x += 100
            dibujar_equipo_e(i + 1, x)

        dibujar_equipo_e(0, 600)

    def atacar():
        nonlocal index_j, index_e

        pj = equipo_j[index_j]
        pe = equipo_e[index_e]

        pe["vida"] -= calcular_dano(ataques[pj["nombre"]])
        pj["vida"] -= calcular_dano(ataques[pe["nombre"]])

        if pe["vida"] <= 0:
            personaje = equipo_e.pop(index_e)
            personaje["vida"] = 100
            equipo_j.append(personaje)

        if pj["vida"] <= 0:
            personaje = equipo_j.pop(index_j)
            personaje["vida"] = 100
            equipo_e.append(personaje)

        if len(equipo_j) == 0:
            ventana_final(ventana, ventana_principal, nombre, "Perdiste")
            return
        
        if len(equipo_e) == 0:
            ventana_final(ventana, ventana_principal, nombre, "Ganaste")
            return

        index_j %= len(equipo_j)
        index_e %= len(equipo_e)

        dibujar()

    def cambiar():
        nonlocal index_j
        index_j = (index_j + 1) % len(equipo_j)
        dibujar()

    tk.Button(ventana, text="Atacar",
              font=("Press Start 2P", 8),
              command=atacar).place(x=420, y=520)

    tk.Button(ventana, text="Cambiar",
              font=("Press Start 2P", 8),
              command=cambiar).place(x=540, y=520)

    dibujar()


# ---------------- INICIO ----------------
root = tk.Tk()
root.geometry("1000x600")

canvas = tk.Canvas(root, width=1000, height=600)
canvas.pack()

gif = Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\fondo.gif")
frames = []

try:
    while True:
        frame = gif.copy().resize((1000, 600))
        frames.append(ImageTk.PhotoImage(frame))
        gif.seek(len(frames))
except:
    pass

img = canvas.create_image(0, 0, anchor="nw", image=frames[0])

def animar(i=0):
    canvas.itemconfig(img, image=frames[i])
    root.after(80, animar, (i + 1) % len(frames))

animar()

canvas.create_text(500, 250,
                   text="Disney Game",
                   font=("Press Start 2P", 20))

canvas.create_text(500, 300,
                   text="Escriba su nombre:",
                   font=("Press Start 2P", 12))

entrada = tk.Entry(root)
entrada.place(x=450, y=320)

def continuar():
    nombre = entrada.get().strip()
    if nombre == "":
        messagebox.showwarning("Error", "Digite su nombre")
        return
    root.withdraw()
    abrir_mapa(nombre, "avatar")

tk.Button(root, text="Continuar",
          font=("Press Start 2P", 10),
          command=continuar).place(x=480, y=360)

tk.Button(root, text="About",
          font=("Press Start 2P", 10),
          command=abrir_about).place(x=480, y=400)

root.mainloop()