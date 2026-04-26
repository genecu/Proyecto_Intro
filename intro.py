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
ventana.mainloop()