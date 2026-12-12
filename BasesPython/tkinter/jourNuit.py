from tkinter import *
from math import *

#variable indiquant la position jour(1) ou nuit(0)
pos = 1

# fonction lancée au clc sur le bouton jourNuit
def passe():
    global pos
    if pos == 1:
        jourNuit.config(text= 'Nuit', bg = "blue", width = 20, command=passe)
        pos = 0
    elif pos == 0:
        jourNuit.config(text= 'Jour', bg = "yellow", width = 20, command=passe)
        pos = 1

# ----- Programme principal : -----
fenetre = Tk()
fenetre.geometry("200x80")

#création des boutons
jourNuit = Button(text= 'Jour', bg = "yellow", width = 20, command=passe )


#affichage des objets sur la fenêtre
jourNuit.place( x=20, y =20)

#affichage de la fenetre
fenetre.mainloop()





