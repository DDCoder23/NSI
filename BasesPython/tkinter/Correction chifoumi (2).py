from tkinter import *
from math import *
from random import *


def Pierre():
    resultat(1)


def Feuille():
    resultat(2)


def Ciseau():
    resultat(3)

def resultat (choix):
    ordi=randint(1,3)
    if choix == 1:
        f.grid_forget()
        c.grid_forget()
    elif choix == 2:
        p.grid_forget()
        c.grid_forget()
    elif choix == 3:
        p.grid_forget()
        f.grid_forget()
    if ordi == 1:
        f2.grid_forget()
        c2.grid_forget()
    elif ordi == 2:
        p2.grid_forget()
        c2.grid_forget()
    elif ordi == 3:
        p2.grid_forget()
        f2.grid_forget()
    if choix == ordi:
        texte = "Égalité !"
    elif (choix == 1 and ordi == 3) or (choix == 2 and ordi == 1) or (choix == 3 and ordi == 2):
        texte = "Gagné !"
    else:
        texte = "L'ordinateur a gagné!"
    label_dessous.config(text=texte)

fenetre = Tk()
fenetre.geometry("400x100")
p = Button(text="Pierre", bg="blue", height=1, width=6, font="arial",command=Pierre)
p.grid(row=1, column=1)
f = Button(text="Feuille", bg="blue", height=1, width=6, font="arial",command=Feuille)
f.grid(row=1, column=2)
c = Button(text="Ciseaux", bg="blue", height=1, width=6, font="arial",command=Ciseau)
c.grid(row=1, column=3)
p2 = Button(text="Pierre", bg="red", height=1, width=6, font="arial")
p2.grid(row=2, column=1)
f2 = Button(text="Feuille", bg="red", height=1, width=6, font="arial")
f2.grid(row=2, column=2)
c2 = Button(text="Ciseaux", bg="red", height=1, width=6, font="arial")
c2.grid(row=2, column=3)
label_dessous = Label(fenetre, text="Faites votre choix."font=("Arial", 16))
label_dessous.grid(row=3, column=2 )
fenetre.mainloop()