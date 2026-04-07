from tkinter import*
from random import *
import math
import time

### Fenetres

## Fenetre principale
f = Tk()
f.geometry("1150x660")
f.title("Jeu d'Aventure")


### Canvas
Largeur = 670
Longueur = 1150
canvas = Canvas(f, width=Longueur, height=Largeur, bg="white")
canvas.place(x = 0, y = 0)

## Collisions / Bordures
def check_collision(canv, item1, item2):
    # Vérifier que le canvas existe toujours
    if not canv.winfo_exists():
        return False
    bbox1 = canv.bbox(item1)
    bbox2 = canv.bbox(item2)
    if bbox1 is None or bbox2 is None:
        return False
    x1, y1, x2, y2 = bbox1
    x3, y3, x4, y4 = bbox2
    return not (x2 < x3 or x4 < x1 or y2 < y3 or y4 < y1)



bordure_gauche = canvas.create_rectangle(0,0,20,670,outline="")
bordure_droite = canvas.create_rectangle(1130,0,1150,670,outline="")
bordure_haute = canvas.create_rectangle(0,0,1150,20,outline="")
bordure_basse = canvas.create_rectangle(0,650,1150,670,outline="")

### Fond d'ecran


fond_v1 = PhotoImage (file = "img/plan2.gif")
fond_v2 = PhotoImage (file = "img/plan2_2.gif")
fond_v3 = PhotoImage (file = "img/plan2_3.gif")
fond_v4 = PhotoImage (file = "img/plan2_4.gif")

indice_plan = 0

def plan_village():

    global indice_plan

    if indice_plan == 0:
        fond_village = fond_v1
    elif indice_plan == 1:
        canvas.itemconfig(fond , image= fond_v2)
    elif indice_plan == 2:
        canvas.itemconfig(fond , image= fond_v3)
    elif indice_plan == 3:
        canvas.itemconfig(fond , image= fond_v4)
    else :
        canvas.itemconfig(fond , image= fond_v4)

plan_village()


fond_boss = PhotoImage (file = "img/salle_du_combat_finale.gif")
fond_enigmes = PhotoImage (file = "img/salle_des_enigmes.gif")

fond = canvas.create_image(570, 330, image = fond_v1)



### Personnages/Images

## Perso
arme = 0

perso_img = PhotoImage (file = "img/perso.gif")
perso_img2 = PhotoImage (file = "img/perso2.gif")

perso_attaque = PhotoImage (file = "img/perso(1).gif")
perso_attaque_2 = PhotoImage (file = "img/perso(1)_2.gif")

x, y = 570, 440
x1_perso, x2_perso ,y1_perso ,y2_perso = 560,380,580,480

carre_du_perso = canvas.create_rectangle(x1_perso, x2_perso ,y1_perso ,y2_perso, outline="")
perso = canvas.create_image(x,y, image = perso_img)

## Sorcier
sorcier_img = PhotoImage (file = "img/sorcier.gif")

sorcier_x = 590
sorcier_y = 90

x1_sorcier, x2_sorcier, y1_sorcier, y2_sorcier = 550, 0, 650, 200
carre_du_sorcier = canvas.create_rectangle(x1_sorcier, x2_sorcier, y1_sorcier, y2_sorcier, outline="")
canvas.itemconfig(carre_du_sorcier,state="hidden")

sorcier = canvas.create_image(sorcier_x, sorcier_y, image=sorcier_img)
canvas.itemconfig(sorcier,state="hidden")

## Vieux sage
vieux_sage_img = PhotoImage (file = "img/vieux_sage.gif")

vieux_sage = canvas.create_image(430,330, image = vieux_sage_img)
canvas.itemconfig(vieux_sage,state="hidden")



import subprocess
import sys

def launch_maincode():
    try:
        subprocess.Popen([sys.executable, "maincode.py"])
    except Exception as e:
        print("Erreur lors du lancement de maincode.py:", e)
    finally:
        # Fermer l'interface actuelle
        f.destroy()


### Enigmes



def enigmes():

    global indice_plan

    e = randint(0,1)


    def question_maths():

        global indice_plan

        a = randint(1, 20)
        b = randint(5, 10)

        def verif_calcul():

            global indice_plan

            c = int(entry_reponse_m.get())  # On transforme le résultat donné en un chiffre

            if c == a * b:
                label_reponse_m.config(text="Bonne réponse ! Retournez au village...")
                label_reponse_m.place(x=125,y=190)
                return_to_village_button.place(x=475,y=600)
                button_generate_enigme.place_forget()
                bouton_valider_m.place_forget()
                indice_plan = indice_plan + 1
                print(indice_plan,vie_perso,vie_sorcier)
            else:
                label_reponse_m.config(text="Mauvaise réponse ... Réessayez !")
                label_reponse_m.place(x=150,y=230)

        fen_maths = Toplevel()
        fen_maths.geometry("500x270")
        fen_maths.title("Enigme Mathématique du Vieux Sage")

        background_label_m = Label(fen_maths, bg="#421c0b",height=100,width=100)
        background_label_m.place(x=0,y=0)

        banniere_maths = PhotoImage(file="img/banniere_maths.gif")
        banniere_question_maths = Label(fen_maths, image = banniere_maths, bg="#421c0b")
        banniere_question_maths.place(x=80,y=15)

        label_question_maths = Label(fen_maths, text="Combien font "+str(a)+" x "+str(b)+" ?", bg="#ffce63", fg="#421c0b", font=["Algerian","14"],justify=CENTER,width=20)
        label_question_maths.place(x=135, y=50)

        entry_reponse_m = Entry(fen_maths, font="Algerian", width="7",bg="#733b02",fg="white",justify=CENTER)
        entry_reponse_m.config(insertbackground="white",insertwidth=1)
        entry_reponse_m.place(x=220, y=135)

        valider_m = PhotoImage(file="img/valider.gif")
        bouton_valider_m = Button(fen_maths,image = valider_m, bg="#421c0b",activebackground="#421c0b", borderwidth=0,width=120,height=36,command= verif_calcul)
        bouton_valider_m.place(x=195, y=180)

        label_reponse_m = Label(fen_maths, text="Réponse", bg="#421c0b", fg="white", font=["Old EnglisH Text MT","13"])
        label_reponse_m.place_forget()

        fen_maths.mainloop()



    def question_enigme():

        global indice_plan

        tab_quest = ["Je ne respire jamais\n\nmais j'ai beaucoup de souffle.\n\nQui suis-je ?",

        "Quelle est la créature\n\nqui a quatre pattes le matin,\n\ndeux l'après- midi et trois le soir ?",

        "Je suis plus haut que le plus haut,\nplus bas que le plus bas.\nJe suis Meilleur que dieu,\npire que le diable.\nSi on me mange, on en meurt,\nQui suis-je ?",

        "Je ronge le fer\net devore les pierres.\nJe tue des rois\net anéantis des montagnes.\nQui suis-je ?"]

        tab_rep = ["le vent","l'homme","rien","le temps"]

        numero_enigme = randint(0,3)
        enigme_choisie = tab_quest[numero_enigme]
        reponse_enigme = tab_rep[numero_enigme]

        def verif_rep():

            global indice_plan

            rep_user = str(entry_reponse_p.get())

            if rep_user == reponse_enigme:
                label_reponse_p.config(text="Bonne réponse ! Retournez au village...")
                label_reponse_p.place(x=130,y=320)
                return_to_village_button.place(x=475,y=600)
                button_generate_enigme.place_forget()
                bouton_valider_p.place_forget()
                indice_plan = indice_plan + 1
                print(indice_plan,vie_perso,vie_sorcier)
            else:
                label_reponse_p.config(text="Mauvaise réponse ... Réessayez !")
                label_reponse_p.place(x=140,y=350)


        fen_philo = Toplevel()
        fen_philo.geometry("500x400")
        fen_philo.title("Enigme Philosophique du Vieux Sage")

        background_label_p = Label(fen_philo, bg="#421c0b",height=100,width=100)
        background_label_p.place(x=0,y=0)

        banniere_philo = PhotoImage(file="img/parchemin_enigme.gif")
        banniere_question_philo = Label(fen_philo, image = banniere_philo, bg="#421c0b")
        banniere_question_philo.place(x=60,y=15)

        label_question_philo = Label(fen_philo, text= enigme_choisie, bg="#f0c17d", fg="#421c0b", font=["Algerian","13"],justify=CENTER,width=30)
        label_question_philo.place(x=100, y=70)

        entry_reponse_p = Entry(fen_philo, font=["Old English Text MT","18"], width="9",bg="#733b02",fg="white",justify=CENTER)
        entry_reponse_p.config(insertbackground="white",insertwidth=1)
        entry_reponse_p.place(x=200, y=250)

        valider_p = PhotoImage(file="img/valider.gif")
        bouton_valider_p = Button(fen_philo,image = valider_p, bg="#421c0b",activebackground="#421c0b", borderwidth=0,width=120,height=36,command= verif_rep)
        bouton_valider_p.place(x=195, y=300)

        label_reponse_p = Label(fen_philo, text="Réponse", bg="#421c0b", fg="white", font=["Old EnglisH Text MT","13"])
        label_reponse_p.place_forget()

        fen_philo.mainloop()


    if e == 0:
        question_maths()
    elif e == 1:
        question_enigme()




### Objets



## Panneau

panneau_direction = PhotoImage(file="img/panneau_direction.gif")
panneau = canvas.create_image(700,160,image=panneau_direction)
canvas.itemconfig(panneau,state="hidden")

## Portails

portail_enigmes_img = PhotoImage(file="img/portail_enigmes.gif")
portail_boss_img = PhotoImage(file="img/portail_boss.gif")

collision_portail_enigmes = canvas.create_rectangle(50,130,130,200,outline="")
portail_enigmes = canvas.create_image(80,180,image = portail_enigmes_img)

collision_portail_boss = canvas.create_rectangle(950,200,1050,270,outline="")
portail_boss = canvas.create_image(1000,260,image = portail_boss_img)

button_generate_enigme = Button(f,text="Demander une énigme au Vieux Sage",bg="#b36d0c",fg="white",command=enigmes, activebackground="#b36d0c",borderwidth=3,font=["Algerian","10"])

def return_to_village():

    global x,y,carre_du_perso,x1_perso, x2_perso ,y1_perso ,y2_perso

    plan_village()
    vie()
    canvas.itemconfig(vieux_sage,state="hidden")
    canvas.itemconfig(portail_enigmes,state="normal")
    canvas.itemconfig(collision_portail_enigmes,state="normal")
    canvas.itemconfig(portail_boss,state="normal")
    canvas.itemconfig(collision_portail_boss,state="normal")
    canvas.itemconfig(panneau,state="normal")
    x, y = 570, 440
    canvas.coords(perso,x,y)

    canvas.delete(carre_du_perso)
    carre_du_perso = canvas.create_rectangle(x1_perso, x2_perso ,y1_perso ,y2_perso,outline="")

    return_to_village_button.place_forget()
    button_generate_enigme.place_forget()
    tp_vers_enigmes()
    tp_vers_boss()

return_to_village_button = Button(f,text="Retourner au village",bg="#b36d0c",fg="white",command=return_to_village, activebackground="#b36d0c",borderwidth=4, font="Algerian")
return_to_village_button.place_forget()

def tp_vers_enigmes():
    # Vérifie si le canvas existe
    if not canvas.winfo_exists():
        return
    if check_collision(canvas, carre_du_perso, collision_portail_enigmes):
        button_generate_enigme.place(x=445, y=600)
        canvas.itemconfig(fond, image=fond_enigmes)
        canvas.itemconfig(vieux_sage, state="normal")
        canvas.itemconfig(panneau, state="hidden")
        canvas.itemconfig(portail_enigmes, state="hidden")
        canvas.itemconfig(collision_portail_enigmes, state="hidden")
        canvas.itemconfig(portail_boss, state="hidden")
        canvas.itemconfig(collision_portail_boss, state="hidden")
        x = 730
        y = 330
        # Vous pouvez aussi choisir d'annuler ici les callbacks futurs si nécessaire
        return
    f.after(30, tp_vers_enigmes)


tp_vers_enigmes()

def combat_final():

    update()
    schedulefire()

# Variables globales pour la gestion des callbacks et de l'état du jeu
game_running = True
tp_boss_after_id = None  # ID du callback planifié pour tp_vers_boss

def tp_vers_boss():
    """
    Cette fonction contrôle périodiquement si le personnage touche le portail du boss.
    Si la collision est détectée, elle déclenche la transition vers le combat final.
    Avant d'appeler des méthodes sur le canvas, on vérifie que le canvas existe et que le jeu est actif.
    """
    global game_running, tp_boss_after_id
    # Vérifier que le jeu est toujours en cours et que le canvas existe
    if not game_running or not canvas.winfo_exists():
        return

    # Si une collision est détectée entre le personnage et le portail du boss
    if check_collision(canvas, carre_du_perso, collision_portail_boss):
        # Passage au mode combat final
        global arme, x, y  # Modifier d'autres variables globales si nécessaire
        arme = 1
        vie()            # Actualise les vies en fonction de l'état actuel
        reset_perso()    # Réinitialise la position du personnage
        canvas.itemconfig(perso, image=perso_attaque)
        canvas.itemconfig(fond, image=fond_boss)
        canvas.itemconfig(sorcier, state="normal")
        canvas.itemconfig(carre_du_sorcier, state="normal")
        canvas.itemconfig(portail_enigmes, state="hidden")
        canvas.itemconfig(collision_portail_enigmes, state="hidden")
        canvas.itemconfig(portail_boss, state="hidden")
        canvas.itemconfig(collision_portail_boss, state="hidden")
        canvas.itemconfig(panneau, state="hidden")

        Lvie.config(text="Vie : " + str(vie_perso))
        Lvie_sorcier.config(text="Sorcier : " + str(vie_sorcier))
        Lvie.place(x=62, y=27)
        Lvie_sorcier.place(x=1010, y=28)
        parchemin_vies_perso.place(x=30, y=3)
        parchemin_vies_sorcier.place(x=1000, y=3)

        combat_final()  # Lancer le combat final
        return

    # Sinon, replanifier cette fonction pour continuer la détection
    tp_boss_after_id = f.after(30, tp_vers_boss)

tp_vers_boss()


### Username / Title screen

def start_game():

    global nom_joueur
    print(username_entry.get())

    title_screen_bg_label.place_forget()

    play_button.place_forget()

    username_entry.place_forget()
    username_entry.pack_forget()

    title_label.place_forget()
    title_label.pack_forget()

    username_label.place_forget()
    username_label.pack_forget()

    keylist_label.place_forget()
    lore_label.place_forget()

    canvas.itemconfig(panneau,state="normal")


## Title screen
title_screen_bg_label = Label(f,width=170 ,height=45,bg="#421c0b")
title_screen_bg_label.place(x=0,y=0)

banniere = PhotoImage(file="img/banniere.gif")
title_label = Label(f, image=banniere, font=["Helvetica","20"],bg="#421c0b")
title_label.place(relx=0.05 ,rely=0)

keylist_img = PhotoImage(file="img/keylist.gif")
keylist_label = Label(f,image=keylist_img,width=170,height=300,bg="#421c0b")
keylist_label.place(x=Longueur-380,y=Largeur-335)

lore_banner_img = PhotoImage(file="img/parchemin.gif")
lore_label =  Label(f,image=lore_banner_img ,width=600,height=230,bg="#421c0b")
lore_label.place(x=130,y=360)

def place_start_button():
    play_button.place(x=510,y=260)
    jai_lu_button.place_forget()

jai_lu_button = Button(f, text="J'ai lu" ,bg="#421c0b", fg ="#e1bd79", command=place_start_button,activebackground="#421c0b", borderwidth=1)
jai_lu_button.place(x=410,y=600)

## username
username_label = Label(f, text="'s Adventures", font=["Algerian","30","bold italic"], bg="#e1bd79", fg="#421021")
username_label.place(x=550,y=120)

username_entry = Entry(f,bg="#e1bd79", width=11, font=["Algerian","30","bold italic"], fg="#421021",insertwidth=1,justify=CENTER)
username_entry.place(x=285,y=121)

## play button
start = PhotoImage(file="img/start.gif")
play_button = Button(f,image=start,command=start_game,bg="#421c0b",width=115,height=47,activebackground="#421c0b", borderwidth=0)
play_button.place_forget

### Dépacements/Position du personnage
dx_gauche = 10
dx_droite = 10
dx = 10
dy_haut = 8
dy_bas = 8
dy = 8


## Axe horizontal

#Gauche

def gauche(event):
    global x,dx_gauche,bordure_gauche

    x = x - dx_gauche

    if x<=40 :
        dx_gauche = 0
    else:
        dx_gauche = dx

    if check_collision(canvas,carre_du_perso,bordure_gauche):
        return

    if arme == 1:
        canvas.itemconfig(perso, image = perso_attaque)
    elif arme == 0:
        canvas.itemconfig(perso, image=perso_img)

    canvas.coords(perso, x, y)
    canvas.move(carre_du_perso, -dx, 0)


f.bind("<Left>",gauche)

#Droite

def droite(event):
    global x,dx_droite,bordure_droite

    x = x + dx_droite

    if x >= Longueur-50:
        dx_droite = 0
    else:
        dx_droite = dx

    if check_collision(canvas,carre_du_perso,bordure_droite):
        return

    if arme == 1:
        canvas.itemconfig(perso, image = perso_attaque_2)
    elif arme == 0:
        canvas.itemconfig(perso, image=perso_img2)

    canvas.coords(perso, x, y)
    canvas.move(carre_du_perso, dx, 0)

f.bind("<Right>",droite)


## Axe veritcal

#Haut

def haut(event):
    if not canvas.winfo_exists():
        return
    global y, dy_haut
    y = y - dy_haut
    if y <= 80:
        dy_haut = 0
    else:
        dy_haut = dy
    if check_collision(canvas, carre_du_perso, bordure_haute):
        return
    if arme == 1:
        canvas.itemconfig(perso, image=perso_attaque)
    else:
        canvas.itemconfig(perso, image=perso_img)
    canvas.coords(perso, x, y)
    canvas.move(carre_du_perso, 0, -dy)


f.bind("<Up>",haut)

#Bas

def bas(event):
    global y,dy_bas

    y = y + dy_bas

    if y >= Largeur-90:
        dy_bas = 0
    else:
        dy_bas = dy

    if check_collision(canvas,carre_du_perso,bordure_basse):
        return

    if arme == 1:
        canvas.itemconfig(perso, image = perso_attaque_2)
    elif arme == 0:
        canvas.itemconfig(perso, image=perso_img2)

    canvas.coords(perso, x, y)
    canvas.move(carre_du_perso, 0, dy)


f.bind("<Down>",bas)

### Close Game

def close_game(event):
    f.destroy()

f.bind("<Escape>",close_game)

def close_without_entry():
    f.destroy()

def credit():

    f_credit = Toplevel()
    f_credit.geometry("400x240")
    f_credit.title("Crédits")

    bg_label = Label(f_credit,bg="#421c0b",width=500,height=500)
    bg_label.place(x=0,y=0)

    credit_lab = Label(f_credit, text="Jeu designé et realisé par :\n\nBaptiste Nicaud\nQuentin Schott\nAlexandre Moineau\n\nCe jeu dispose d'un Copyright\n(he pas touche)", fg = "#e1bd79" , bg = "#421c0b", font=["Old English Text MT", "15"],height=8, width=35 ,justify=CENTER)
    credit_lab.place(x=0, y=20)

    f_credit.mainloop


### Combat

## En cas de defaite

condition_win_loss = 20

gameover = PhotoImage(file="img/game_over.gif")
you_win = PhotoImage(file="img/you_win.gif")

def defaite():
    global condition_win_loss, username_entry
    condition_win_loss = 0
    nom_j = username_entry.get()

    # Nettoyer l'interface existante (annuler callbacks et détruire les widgets)
    clean_frame()

    # Création de l'écran de défaite
    bg_label_defaite = Label(f, bg="black", width=1160, height=670)
    bg_label_defaite.place(x=0, y=0)

    gameover_label = Label(f, image=gameover, bg="black")
    gameover_label.place(x=395, y=100)

    LLose = Label(
        f,
        text=(nom_j + " ,\n\n" +
              "Tu as perdu la partie !\n\n\n" +
              "Recommence jeune manant, \n\n" +
              "Ton aventure ne fait que commencer !"),
        fg="white", bg="black",
        font=["Algerian", "18"], height=8, width=35,
        justify=CENTER
    )
    LLose.place(x=330, y=250)

    # Création d'un cadre (frame) pour contenir les boutons de fin côte à côte
    bottom_frame = Frame(f, bg="black")
    bottom_frame.place(relx=0.5, rely=0.85, anchor="center")

    # Bouton pour fermer le jeu
    close_game_button = Button(
        bottom_frame,
        text="Fermer le Jeu",
        font=["Old English Text MT", "14"],
        bg="black", fg="white",
        activebackground="black", borderwidth=3,
        command=close_without_entry
    )
    close_game_button.pack(side=LEFT, padx=10, pady=10)

    # Bouton pour afficher les crédits
    credit_button = Button(
        bottom_frame,
        text="     Crédit     ",
        font=["Old English Text MT", "14"],
        bg="black", fg="white",
        activebackground="black", borderwidth=3,
        command=credit
    )
    credit_button.pack(side=LEFT, padx=10, pady=10)

    # Bouton pour redémarrer le jeu via maincode.py
    restart_button = Button(
        bottom_frame,
        text="Geometry Trash",
        font=["Old English Text MT", "14"],
        bg="black", fg="white",
        activebackground="black", borderwidth=3,
        command=launch_maincode  # Cette fonction lance maincode.py
    )
    restart_button.pack(side=LEFT, padx=10, pady=10)


## En cas de victoire

def victoire():
    global condition_win_loss, username_entry
    condition_win_loss = 1
    nom_j = username_entry.get()

    # Nettoyer l'interface existante
    clean_frame()

    # Écran de victoire
    bg_label_victoire = Label(f, bg="#421c0b", width=1160, height=670)
    bg_label_victoire.place(x=0, y=0)

    you_win_label = Label(f, image=you_win, bg="#421c0b")
    you_win_label.place(x=420, y=80)

    LWin = Label(
        f,
        text=(nom_j + "Tu as gagné la partie !\n\n"
              "Cependant le sorcier est resté en vie...\n\n"
              "Termine le jeu GEOMETRY TRASH\n\n"
              "pour définitivement le vaincre"),
        fg="white", bg="#421c0b",
        font=["Algerian", "16"], height=8, width=38,
        justify=CENTER
    )
    LWin.place(x=350, y=250)

    # Création d'un cadre (frame) qui contiendra les boutons en bas
    bottom_frame = Frame(f, bg="#421c0b")
    # On place le frame au centre horizontalement, en bas (relativement) de la fenêtre
    bottom_frame.place(relx=0.5, rely=0.85, anchor="center")

    # Bouton pour fermer le jeu
    close_game_button = Button(
        bottom_frame,
        text="Fermer le Jeu",
        font=["Old English Text MT", "14"],
        bg="#421c0b", fg="white",
        activebackground="#421c0b", borderwidth=3,
        command=close_without_entry
    )
    close_game_button.pack(side=LEFT, padx=10, pady=10)

    # Bouton pour afficher les crédits
    credit_button = Button(
        bottom_frame,
        text="   Crédit   ",
        font=["Old English Text MT", "14"],
        bg="#421c0b", fg="white",
        activebackground="#421c0b", borderwidth=3,
        command=credit
    )
    credit_button.pack(side=LEFT, padx=10, pady=10)

    # Bouton pour redémarrer le jeu via maincode.py
    restart_button = Button(
        bottom_frame,
        text="Geometry Trash ",
        font=["Old English Text MT", "14"],
        bg="#421c0b", fg="white",
        activebackground="#421c0b", borderwidth=3,
        command=launch_maincode
    )
    restart_button.pack(side=LEFT, padx=10, pady=10)


### Foction pour nettoyer toute la fenetre

# Au démarrage ou dans une fonction d'initialisation
tp_enigmes_after_id = f.after(30, tp_vers_enigmes)

# Lors du nettoyage (clean_frame ou game over)


def clean_frame():
    """
    Cette fonction sert à nettoyer complètement l'interface.
    Avant de détruire les widgets, elle arrête les callbacks programmés pour qu'aucune fonction n'accède à des widgets détruits.
    """
    global game_running, tp_boss_after_id
    # Marquer le jeu comme terminé, afin d'arrêter les rappels
    game_running = False

    # Tenter d'annuler les callbacks programmés (ici tp_vers_boss)
    try:
        if tp_boss_after_id is not None:
            f.after_cancel(tp_boss_after_id)
    except Exception as e:
        print("Erreur lors de l'annulation de tp_vers_boss:", e)

    # Détruire tous les widgets présents dans la fenêtre principale
    for widget in f.winfo_children():
        widget.destroy()



## Nombres de vie

vie_perso_debut = 1
vie_sorcier_debut = 6

parchemin_vie_img = PhotoImage(file="img/parchemin_vie.gif")
parchemin_vies_perso = Label(f, image=parchemin_vie_img,bg="black")
parchemin_vies_sorcier = Label(f, image=parchemin_vie_img,bg="black")

Lvie = Label(f, text="", font=["Algerian", "15", "bold italic"],bg="#ecba76")
Lvie_sorcier = Label(f, text="", font=["Algerian", "13", "bold italic"],bg="#ecba76",justify=CENTER)

Lvie.place_forget()
Lvie_sorcier.place_forget()
parchemin_vies_perso.place_forget()
parchemin_vies_sorcier.place_forget()

def vie():

    global vie_perso,vie_sorcier,vie_perso_debut,vie_sorcier_debut,indice_plan

    if indice_plan == 0:
        vie_perso = vie_perso_debut
        vie_sorcier = vie_sorcier_debut
    elif indice_plan == 1:
        vie_perso = vie_perso_debut + 1
        vie_sorcier = vie_sorcier_debut - 1
    elif indice_plan == 2:
        vie_perso = vie_perso_debut + 2
        vie_sorcier = vie_sorcier_debut - 2
    elif indice_plan == 3:
        vie_perso = vie_perso_debut + 2
        vie_sorcier = vie_sorcier_debut - 3
    elif indice_plan == 4:
        vie_perso = vie_perso_debut + 2
        vie_sorcier = vie_sorcier_debut - 3


vie()




## Reset pos du perso apres degat sur boss

def reset_perso():

    global carre_du_perso,perso,x,y

    canvas.itemconfig(perso, image = perso_attaque)

    x = 590
    y = 590
    canvas.coords(perso,x,y)

    x3_perso, y3_perso, x4_perso, y4_perso = 580 , 550 , 600 , 650

    canvas.delete(carre_du_perso)
    carre_du_perso = canvas.create_rectangle(x3_perso, y3_perso, x4_perso, y4_perso, outline="")


## Degat sur le boss (touche e)

def degat_sorcier(event):

    global x,y,vie_sorcier,carre_du_perso,carre_du_sorcier

    if check_collision(canvas,carre_du_perso,carre_du_sorcier):
        vie_sorcier = vie_sorcier - 1
        reset_perso()
        Lvie_sorcier.config(text="Sorcier: "+str(vie_sorcier), font=["Algerian", "13", "bold italic"])

    if vie_sorcier == 0:
        victoire()


f.bind("<Button-3>", degat_sorcier)




## Boules de feu


vitesse_boule = 60
boule_de_feu_diametre = 35


class BouleDeFeu:
    def __init__(self, canvas, x, y, angle):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.angle = angle
        self.vitesse = vitesse_boule
        # Crée la boule de feu sur le canvas
        self.id = self.canvas.create_oval(
            self.x - boule_de_feu_diametre // 2,
            self.y - boule_de_feu_diametre // 2,
            self.x + boule_de_feu_diametre // 2,
            self.y + boule_de_feu_diametre // 2,
            fill="red", outline="orange", width=3
        )

    def move_ball(self):
        global vie_perso
        # Vérifie d'abord que le canvas existe toujours
        if not self.canvas.winfo_exists():
            return

        # Calcul de la nouvelle position
        self.x += self.vitesse * math.cos(self.angle)
        self.y += self.vitesse * math.sin(self.angle)

        # Met à jour les coordonnées de la boule sur le canvas en toute sécurité
        try:
            self.canvas.coords(
                self.id,
                self.x - boule_de_feu_diametre // 2,
                self.y - boule_de_feu_diametre // 2,
                self.x + boule_de_feu_diametre // 2,
                self.y + boule_de_feu_diametre // 2
            )
        except Exception as e:
            print("Erreur dans la mise à jour des coordonnées de la boule de feu:", e)
            return

        # Vérifie la collision avec le personnage
        if check_collision(self.canvas, carre_du_perso, self.id):
            vie_perso -= 1
            Lvie.config(text="Vie: " + str(vie_perso), font=["Algerian", "15", "bold italic"], bg="#ecba76")
            reset_perso()
            if vie_perso == 0:
                f.after(500, defaite)



## Lancer aleatoire de la boule

def lancer_boule_de_feu():

    global condition_win_loss

    if vie_perso >= 1 or vie_sorcier >= 1:

    # Position sur l'axe des abscisses aléatoire entre 330 et 870

        boule_x = uniform(200, 800)
        return BouleDeFeu(canvas, boule_x, sorcier_y, math.pi/2)

    if vie_perso == 0 or vie_sorcier == 0:
        return()

    if condition_win_loss == 1 or condition_win_loss == 0:
        return()


# Liste des boules de feu

boules_de_feu = []


## Update du deplacemnt de la boule

def update():
    """
    Met à jour la position des boules de feu périodiquement.
    Avant de mettre à jour, on vérifie que le canvas existe.
    """
    global condition_win_loss

    # Si le canvas n'existe plus ou si le jeu est terminé, on arrête la boucle update
    if not canvas.winfo_exists() or condition_win_loss in (0, 1):
        return

    # Parcourt chaque boule de feu dans la liste et la déplace
    for boule in boules_de_feu:
        try:
            boule.move_ball()
        except Exception as e:
            print("Erreur lors du déplacement d'une boule de feu:", e)

    # Si le personnage ou le sorcier est mort, on arrête la mise à jour
    if vie_sorcier == 0 or vie_perso == 0:
        return

    # Redémarrer l'update après 400 ms
    f.after(400, update)


# Fonction de planning de lancement de boule de feu

def schedulefire():

    global condition_win_loss

    if condition_win_loss == 1 or condition_win_loss == 0:
        return()

    bdf = lancer_boule_de_feu()
    boules_de_feu.append(bdf)
    f.after(1000, schedulefire)




f.mainloop()


