about ="""
___________________________________________
Instituto Tecnologico de Costa Rica         *
Ingenieria en Computadores                  *
Curson: Introduccion a la programación      *
                                            *
Santiago Gamboa Ramírez                     *         
Disney's Epic Adventure                     *
                                            *
Genesis Cubillo Diaz                        *
27/04/2026                                  *
Version: 3.14.3                             *
____________________________________________*
""" 

# librerias
import tkinter as tk
from tkinter import font
from PIL import Image, ImageTk
from tkinter import messagebox


#____________________________________________________PRIMERA PARTE, PANTALLA DE INICIO
#funcion para inicio del juego
def continuar():
    nombre = entrada.get().strip()

    if nombre == "":
        messagebox.showwarning("Error", "Digite su nombre para continuar.")
    else:
        messagebox.showinfo("Bienvenido", f"Bienvenido, {nombre}!")
        ventana.withdraw()

#ventana de inicio
ventana = tk.Tk()
ventana.title("Disney's Epic Adventure")
ventana.geometry("1000x600")


#gif pantalla de incio
gif = Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\fondo.gif")

#cargar los frames del gif
frames = []
try:
    while True:
        frame = gif.copy().resize((1000, 600))
        frames.append(ImageTk.PhotoImage(frame))
        gif.seek(len(frames))
except EOFError:
    pass 

#crear canvas para mostrar el gif
canvas = tk.Canvas(ventana, width=1000, height=600)
canvas.pack()
gif_id = canvas.create_image(0, 0, anchor="nw", image=frames[0])

#funcion para animar el gif
def animar(i):
    canvas.itemconfig(gif_id, image=frames[i])
    ventana.after(80, animar, (i + 1) % len(frames))
animar(0)

#titulo
canvas.create_text(
    500, 250,
    text="Disney's Epic Adventure",
    fill="black",
    font=("Press Start 2P", 20, "bold")
)
#texto para pedir el nombre
canvas.create_text(
    500, 300,
    text="Escriba su nombre:",
    fill="black",
    font=("Press Start 2P", 14)
)

#caja para digitar el nombre
entrada = tk.Entry(ventana)
entrada.place(x=450, y=320)

#boton para continuar
boton = tk.Button(ventana, text="Continuar", command=continuar)
boton.place(x=480, y=360)

#______________________________________________________SEGUNDA PARTE, MAPA DEL JUEGO___________________________   

#funcion para abrir el mapa del juego
def abrir_mapa(nombre):
    ventana_mapa = tk.Toplevel()
    ventana_mapa.title("Mapa del juego")
    ventana_mapa.geometry("800x500")

    canvas_mapa = tk.Canvas(ventana_mapa, width=800, height=500)
    canvas_mapa.pack()

    imagen = Image.open(r"C:\Users\gecub\OneDrive\Desktop\intro\mapa_juego.jpg")
    imagen = imagen.resize((800, 500))
    fondo = ImageTk.PhotoImage(imagen)

    canvas_mapa.create_image(0, 0, anchor="nw", image=fondo)
    canvas_mapa.image = fondo

    canvas_mapa.create_text(
        400, 30,
        text=f"Jugador: {nombre}",
        fill="white",
        font=("Press Start 2P", 14, "bold") 
    )
#funcion para mostrar mensaje al entrar a un lugar 

    def ir_a_lugar(nombre_lugar):
        messagebox.showinfo("Ubicación", f"Entraste a: {nombre_lugar}")
    ventana_mapa.destroy()  

#__________________________LUGARES EN EL MAPA
#lugar 1: Castillo
    canvas_mapa.create_oval(100, 120, 130, 150, fill="red", tags="lugar1")
    canvas_mapa.tag_bind("lugar1", "<Button-1>", lambda e: ir_a_lugar("Castillo"))
#lugar 2: Rio
    canvas_mapa.create_oval(300, 200, 330, 230, fill="blue", tags="lugar2")
    canvas_mapa.tag_bind("lugar2", "<Button-1>", lambda e: ir_a_lugar("Rio"))
#lugar 3: montaña
    canvas_mapa.create_oval(500, 100, 530, 130, fill="green", tags="lugar3")
    canvas_mapa.tag_bind("lugar3", "<Button-1>", lambda e: ir_a_lugar("montaña"))
#lugar 4: Montaña
    canvas_mapa.create_oval(200, 350, 230, 380, fill="yellow", tags="lugar4")
    canvas_mapa.tag_bind("lugar4", "<Button-1>", lambda e: ir_a_lugar("Montaña"))
#lugar 5: Ciudad
    canvas_mapa.create_oval(650, 300, 680, 330, fill="purple", tags="lugar5")
    canvas_mapa.tag_bind("lugar5", "<Button-1>", lambda e: ir_a_lugar("Ciudad"))



ventana.mainloop()