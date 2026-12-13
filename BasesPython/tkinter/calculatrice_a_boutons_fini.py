from tkinter import *
from math import *

# définition de l'action à effectuer si l'utilisateur actionne le bouton valider
def evaluer():
    #récupération du texte dans le widget entree
    calcul = entree.get()
    #calcul correspondant au texte
    result = eval(calcul)
    #on efface tout ce qu'il y a dans le widget entree
    entree.delete(0,END)
    #on place le résultat dans le widget entree
    entree.insert(INSERT,"Résultat = " + str(result))

def ajoutezero():
    entree.insert(INSERT,"0")
def ajouteUn():
    entree.insert(INSERT,"1")
def ajouteDeux():
    entree.insert(INSERT,"2")
def ajouteTrois():
    entree.insert(INSERT,"3")
def ajouteQuatre():
    entree.insert(INSERT,"4")
def ajouteCinq():
    entree.insert(INSERT,"5")
def ajouteSix():
    entree.insert(INSERT,"6")
def ajouteSept():
    entree.insert(INSERT,"7")
def ajouteHuit():
    entree.insert(INSERT,"8")
def ajouteNeuf():
    entree.insert(INSERT,"9")
def ajoutePlus():
    entree.insert(INSERT,"+")
def ajouteMoins():
    entree.insert(INSERT,"-")
def ajouteMultiplier():
    entree.insert(INSERT,"*")
def ajouteDiviser():
    entree.insert(INSERT,"/")
def effacer():
    entree.delete(0,END)

# ----- Programme principal : -----
fenetre = Tk()
entree = Entry(fenetre, font="arial", fg="white", bg="Black")
entree.grid(row=1, column=1, columnspan=3, sticky="ew")

#création du texte de notice
entree = Entry(fenetre, text = "********", font = "arial", fg="white", bg="Black")

un = Button(fenetre, text = "1", height = 2, width=4, font = "arial", command = ajouteUn)
deux = Button(fenetre, text = "2", height = 2, width=4, font = "arial",command = ajouteDeux)
trois = Button(fenetre, text = "3", height = 2, width=4, font = "arial",command = ajouteTrois)
quatre = Button(fenetre, text = "4", height = 2, width=4, font = "arial",command = ajouteQuatre)
cinq = Button(fenetre, text = "5", height = 2, width=4, font = "arial",command = ajouteCinq)
six = Button(fenetre, text = "6", height = 2, width=4, font = "arial",command = ajouteSix)
sept = Button(fenetre, text = "7", height = 2, width=4, font = "arial",command = ajouteSept)
huit = Button(fenetre, text = "8", height = 2, width=4, font = "arial",command = ajouteHuit)
neuf = Button(fenetre, text = "9", height = 2, width=4, font = "arial",command = ajouteNeuf)
zero = Button(fenetre, text = "0", height = 2, width=4, font = "arial",command = ajoutezero)
plus = Button(fenetre, text = "+", height = 2, width=4, font = "arial", command = ajoutePlus)
exe = Button(fenetre, text = "EXE", height = 2, width=4, font = "arial", command = evaluer)
eff = Button(fenetre, text = "C", height = 2, width=4, font = "arial", command = effacer)
Moins = Button(fenetre, text = "-", height = 2, width=4, font = "arial", command = ajouteMoins)
Multiplier = Button(fenetre, text = "*", height = 2, width=4, font = "arial", command = ajouteMultiplier)
Diviser = Button(fenetre, text = "/", height = 2, width=4, font = "arial", command = ajouteDiviser)
entree.grid(row=1, column=1, columnspan=4, sticky="ew")

un.grid(row=2, column=1)
deux.grid(row=2, column=2)
trois.grid(row=2, column=3)
plus.grid(row=2, column=4)
quatre.grid(row=3, column=1)
cinq.grid(row=3, column=2)
six.grid(row=3, column=3)
Moins.grid(row=3, column=4)
sept.grid(row=4, column=1)
huit.grid(row=4, column=2)
neuf.grid(row=4, column=3)
Multiplier.grid(row=4, column=4)
eff.grid(row=5, column=1)
zero.grid(row=5, column=2)
exe.grid(row=5, column=3)
Diviser.grid(row=5, column=4)


#affichage de la fenetre
fenetre.mainloop()




