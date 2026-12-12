from tkinter import *
from math import *
from tkinter import ttk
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

def ajoute(nb):
    entree.insert(INSERT,nb)
def signe(signe):
    entree.insert(INSERT,signe)
def ajoutePlus():
    entree.insert(INSERT,"+")

def effacer():
    entree.delete(0,END)
def trigo(event):
    ajoute(fonctionTrigo.get())

# ----- Programme principal : -----
fenetre = Tk()
fenetre.geometry("200x400")

#création du texte de notice
entree = Entry(fenetre, text = "********", font = "arial", fg="blue", bg="red")
fonctionTrigo = ttk.Combobox(fenetre, height = 2, width=4, values=["sin(","cos(", "tan("], state="readonly")
fonctionTrigo.current(1)
fonctionTrigo.bind("<<ComboboxSelected>>", trigo)
un = Button(fenetre, text = "1", height = 2, width=4, font = "arial", command = lambda x="1" : ajoute(x))
deux = Button(fenetre, text = "2", height = 2, width=4, font = "arial", command = lambda x="2" : ajoute(x))
trois = Button(fenetre, text = "3", height = 2, width=4, font = "arial",command = lambda x="3" : ajoute(x))
quatre = Button(fenetre, text = "4", height = 2, width=4, font = "arial", command = lambda x="4" : ajoute(x))
cinq = Button(fenetre, text = "5", height = 2, width=4, font = "arial",command = lambda x="5" : ajoute(x))
six = Button(fenetre, text = "6", height = 2, width=4, font = "arial",command = lambda x="6" : ajoute(x))
sept = Button(fenetre, text = "7", height = 2, width=4, font = "arial", command = lambda x="7" : ajoute(x))
huit = Button(fenetre, text = "8", height = 2, width=4, font = "arial",command = lambda x="8" : ajoute(x))
neuf = Button(fenetre, text = "9", height = 2, width=4, font = "arial", command = lambda x="9" : ajoute(x))
zero = Button(fenetre, text = "0", height = 2, width=4, font = "arial", command = lambda x="0" : ajoute(x))
plus = Button(fenetre, text = "+", height = 2, width=4, font = "arial", command = ajoutePlus)
exe = Button(fenetre, text = "EXE", height = 2, width=4, font = "arial", command = evaluer)
eff = Button(fenetre, text = "C", height = 2, width=4, font = "arial", command = effacer)
pao = Button(fenetre, text = "(", height = 2, width=4, font = "arial", command = lambda x="(" : signe(x))
paf = Button(fenetre, text = ")", height = 2, width=4, font = "arial", command = lambda x=")" : signe(x))
#affichage des objets sur la fenêtre
entree.grid(row=1, column = 1, columnspan = 3)
un.grid(row = 2, column = 1)
deux.grid(row = 2, column = 2)
trois.grid(row = 2, column = 3)
quatre.grid(row = 3, column = 1)
cinq.grid(row = 3, column = 2)
six.grid(row = 3, column = 3)
sept.grid(row =4, column = 1)
huit.grid(row =4, column = 2)
neuf.grid(row =4, column = 3)
zero.grid(row=5, column = 1)
plus.grid(row = 5, column =2)
exe.grid(row = 5, column =3)
pao.grid(row = 6, column =1)
eff.grid(row = 6 , column =2)
paf.grid(row = 6, column =3)
fonctionTrigo.grid(row = 7, column = 1)
#affichage de la fenetre
fenetre.mainloop()




