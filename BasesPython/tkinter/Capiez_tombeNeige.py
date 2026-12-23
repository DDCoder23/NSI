from tkinter import *
import random as r
import pathlib as p
print(p.Path.cwd())

fenetre=Tk()
fenetre.title("Tombe la neige")
fenetre.geometry("400x400")
Fond=Canvas(fenetre,width=400,height=400,bg="black")

F = PhotoImage(file="./images/fond.gif")
Fond.create_image(0,0,image=F,anchor=NW)
Fond.create_text(180,200,text="Tombe la neige", font=("Arial",30),fill="white")
xp,yp =200,360
lp =40
P = PhotoImage(file="./images/bonhomme.gif")
imageP = Fond.create_image(xp,yp,image=P,anchor=NW)
perso ={"X":xp,"Y":yp,"ptsVie":3,"score":0,"image": imageP}
listeFlocons = []
for _ in range(15):
    x = r.randint(10,380)
    y = r.randint(10,200)
    d = 8
    flocon = {"X":x,"Y":y,"image": Fond.create_oval(x,y,x+d,y+d,fill="white")}
    listeFlocons.append(flocon)
def action(evt):
    global perso
    T = evt.keysym.upper()
    if T == "RIGHT":
        if perso["X"] < 400-lp:
            perso["X"] += 20
            Fond.coords(perso["image"],perso["X"],perso["Y"])
    if T == "LEFT":
        if perso["X"] > 0:
            perso["X"] -= 20
            Fond.coords(perso["image"],perso["X"],perso["Y"])
fenetre.bind_all("<KeyPress>",action)
def animation():
    global perso,listeFlocons
    for flocon in listeFlocons [:]:
        flocon["Y"] += 1
        if flocon["Y"] > 400:
            flocon["X"] = r.randint(10,380)
            flocon["Y"] = r.randint(10,200)
        Fond.coords(flocon["image"],flocon["X"],flocon["Y"],flocon["X"]+d,flocon["Y"]+d)
        if collision(perso["X"],perso["Y"],perso["X"]+lp,perso["Y"]+lp,flocon["X"],flocon["Y"],flocon["X"]+d,flocon["Y"]+d):
            perso["score"] += 1
            Fond.itemconfigure(textScore,text=f"Score {str(perso['score'])}")
            Fond.delete(flocon["image"])
            listeFlocons.remove(flocon)
        
    fenetre.after(10,animation)
def point_de_rectangle(xa,ya,xc,yc,x,y):
    return xa < x < xc and ya < y < yc
def collision(xa,ya,xc,yc,xe,ye,xg,yg):
    col = point_de_rectangle(xa,ya,xc,yc,xe,ye)
    col = col or point_de_rectangle(xa,ya,xc,yc,xe,yg)
    col = col or point_de_rectangle(xa,ya,xc,yc,xg,ye)
    col = col or point_de_rectangle(xa,ya,xc,yc,xg,yg)
    return col
textScore = Fond.create_text(340,20,text=f"Score {str(perso['score'])}",font=("Arial",12),fill="white")
Fond.place(x=0,y=0)
animation()
fenetre.mainloop()
