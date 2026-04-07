import pygame
import sys
import subprocess
import math
import numpy as np
from pygame.locals import *

#############################
# Fonctions de chargement et utilitaires
#############################

# Initialisation du mixer (si ce n'est pas déjà fait)
pygame.mixer.init()
pygame.mixer.music.stop()
# Arrête la musique précédente
pygame.mixer.music.stop()

# Charge la nouvelle musique d'intro depuis le dossier "son_&_music"
pygame.mixer.music.load("son_&_music/intro.mp3")
pygame.mixer.music.set_volume(1.0)  # Ajustez le volume comme souhaité

# Joue en boucle (-1) pendant toute la durée du programme
pygame.mixer.music.play(-1)

def load_image(path, size=None):
    """Charge une image depuis 'path' et la redimensionne si 'size' est précisé."""
    try:
        image = pygame.image.load(path).convert_alpha()
    except Exception as e:
        print("Erreur au chargement de", path, ":", e)
        sys.exit()
    if size:
        image = pygame.transform.smoothscale(image, size)
    return image

def convert_to_grayscale(surface):
    """
    Convertit une surface en niveaux de gris en utilisant pygame.surfarray et numpy.
    Retourne une nouvelle surface en niveaux de gris.
    """
    arr = pygame.surfarray.array3d(surface)
    gray_arr = arr.mean(axis=2, dtype=int)
    gray_arr = np.stack((gray_arr,)*3, axis=-1).astype("uint8")
    new_surface = pygame.surfarray.make_surface(gray_arr)
    return new_surface.convert_alpha()

def wait_for_click():
    """Attend qu'un clic ou une touche soit effectué."""
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit(); sys.exit()
            if event.type in (MOUSEBUTTONDOWN, KEYDOWN):
                return
        pygame.time.wait(10)

def slide_screen(screen, bg, overlay, text, font):
    """
    Affiche un écran composé d'un fond, éventuellement d'une image overlay centrée
    et d'un bandeau semi-transparent en bas avec du texte narratif.
    L'écran évolue uniquement au clic.
    """
    screen.blit(bg, (0, 0))
    if overlay:
        overlay_rect = overlay.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2))
        screen.blit(overlay, overlay_rect)
    banner_height = 80
    banner = pygame.Surface((screen.get_width(), banner_height), pygame.SRCALPHA)
    banner.fill((0, 0, 0, 180))
    screen.blit(banner, (0, screen.get_height() - banner_height))
    lines = text.split("\n")
    y_offset = screen.get_height() - banner_height + 10
    for line in lines:
        text_surface = font.render(line, True, (255,255,255))
        text_rect = text_surface.get_rect(center=(screen.get_width() // 2, y_offset))
        screen.blit(text_surface, text_rect)
        y_offset += text_surface.get_height() + 5
    pygame.display.flip()
    wait_for_click()

#############################
# Animation interactive du trajet
#############################

def animate_journey(screen, bg_village, bg_boss, hero_img, font, clock):
    """
    Le héros se déplace de gauche à droite (pixel par pixel) tant que l'utilisateur maintient le clic.
    Le décor reste constant (bg_village) jusqu'à ce que le héros atteigne x = 1050.
    """
    hero_x = 100
    hero_y = screen.get_height() // 2
    final_x = 700  # Le héros doit toucher ce bord droit
    while hero_x < final_x:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit(); sys.exit()
            if event.type == KEYDOWN and event.key == K_ESCAPE:
                pygame.quit(); sys.exit()
        screen.blit(bg_village, (0, 0))
        hero_rect = hero_img.get_rect(midbottom=(hero_x, hero_y))
        screen.blit(hero_img, hero_rect)
        instruct = font.render("Maintenez le clic pour avancer", True, (255,255,255))
        instruct_rect = instruct.get_rect(center=(screen.get_width()//2, screen.get_height()-40))
        screen.blit(instruct, instruct_rect)
        pygame.display.flip()
        if pygame.mouse.get_pressed()[0]:
            hero_x += 1  # Avance pixel par pixel
        clock.tick(120)
    wait_for_click()

#############################
# Transition de pétrification
#############################

def transition_petrification(screen, bg_boss, hero_img, boss_img, font, clock, screen_width, screen_height):
    """
    Affiche le décor de la salle du boss (bg_boss). Le héros est converti en niveaux de gris
    pour simuler sa pétrification et est affiché sur le côté gauche, tandis que le sorcier apparaît.
    """
    screen.blit(bg_boss, (0, 0))
    hero_gray = convert_to_grayscale(hero_img)
    hero_rect = hero_gray.get_rect(midleft=(20, screen_height // 2))
    screen.blit(hero_gray, hero_rect)
    boss_rect = boss_img.get_rect(midleft=(screen_width - 300, screen_height // 2 - 50))
    screen.blit(boss_img, boss_rect)
    banner_height = 80
    banner = pygame.Surface((screen_width, banner_height), pygame.SRCALPHA)
    banner.fill((0, 0, 0, 180))
    screen.blit(banner, (0, screen_height - banner_height))
    message = ("Au seuil  de son repaire, le sorcier pétrifie notre héros ! \n et déclare : seuls de nombreux triomphes redonneront au guerrier son apparence!!! ")
    lines = message.split("\n")
    y_offset = screen_height - banner_height + 10
    for line in lines:
        surf = font.render(line, True, (255,255,255))
        rect = surf.get_rect(center=(screen_width//2, y_offset))
        screen.blit(surf, rect)
        y_offset += surf.get_height() + 5
    pygame.display.flip()
    wait_for_click()

#############################
# Slide de demande d'aide : Vieux sage implore Herobrine
#############################

def rescue_slide(screen, font, screen_width, screen_height, sage_img):
    """
    Affiche une slide dans laquelle le vieux sage implore Herobrine pour obtenir de l'aide.
    Le fond utilisé est chargé depuis "imagemario/sky_fond.png".
    Le vieux sage et Herobrine sont positionnés à 66 % de la hauteur de la fenêtre.
    """
    sky_fond = load_image("imagemario/sky_fond2.png", (screen_width, screen_height))
    screen.blit(sky_fond, (0, 0))
    sage_rect = sage_img.get_rect(midleft=(20, int(screen_height * 0.66)))
    screen.blit(sage_img, sage_rect)
    herobrine_img = load_image("imagemario/herobrine.png", (175, 175))
    herobrine_rect = herobrine_img.get_rect(midright=(screen_width - 20, int(screen_height * 0.66)))
    screen.blit(herobrine_img, herobrine_rect)
    banner_height = 80
    banner = pygame.Surface((screen_width, banner_height), pygame.SRCALPHA)
    banner.fill((0, 0, 0, 180))
    screen.blit(banner, (0, screen_height - banner_height))
    message = ("Le vieux sage implore Herobrine :\n\"LE VIEUX SAGE: Viens m'aider le village est en danger!!!\"")
    lines = message.split("\n")
    y_offset = screen.get_height() - banner_height + 10
    for line in lines:
        surf = font.render(line, True, (255,255,255))
        rect = surf.get_rect(center=(screen_width // 2, y_offset))
        screen.blit(surf, rect)
        y_offset += surf.get_height() + 5
    pygame.display.flip()
    wait_for_click()

#############################
# Nouvelle scène : affichage groupé des icônes
#############################

def display_icons_scene(screen, font, screen_width, screen_height):
    """
    Affiche une scène avec les icônes provenant de:
    "Poisson_Steve.png", "Pikachu.png", "mariotime.png", "chicken_jokey.png", "link.png", "amongus.png", "mechaperso.png"
    Ces images sont chargées depuis le dossier imagemario, disposées en une ligne (avec une marge de 20 pixels entre elles),
    de sorte à remplir horizontalement l'espace sans se chevaucher.
    Le centre vertical des icônes est placé à 70 % de la hauteur de la fenêtre.
    Un bandeau affiche ensuite le texte :

        "HEROBRINE:
        Nous sommes nombreux à vouloir
        libérer le guerrier"
    """
    num_icons = 7
    margin = 20
    total_margin = (num_icons + 1) * margin
    available_width = screen_width - total_margin
    icon_size = int(available_width / num_icons)
    icon_dim = (icon_size, icon_size)

    icon_files = ["Poisson_Steve.png", "Pikachu.png", "mariotime.png",
                  "chicken_jokey.png", "link.png", "amongus.png", "mechaperso.png"]
    icons = [load_image("imagemario/" + fname, icon_dim) for fname in icon_files]

    bg = load_image("imagemario/sky_fond2.png", (screen_width, screen_height))
    screen.blit(bg, (0, 0))

    center_y = int(screen_height * 0.70)
    for i, icon in enumerate(icons):
        x = margin + icon_size // 2 + i * (icon_size + margin)
        icon_rect = icon.get_rect(center=(x, center_y))
        screen.blit(icon, icon_rect)

    banner_height = 80
    banner = pygame.Surface((screen_width, banner_height), pygame.SRCALPHA)
    banner.fill((0, 0, 0, 180))
    screen.blit(banner, (0, screen_height - banner_height))

    text = ("HEROBRINE: \n Nous sommes nombreux à vouloir libérer le guerrier et devenir le nouveau héros")
    lines = text.split("\n")
    y_offset = screen_height - banner_height + 10
    for line in lines:
        surf = font.render(line, True, (255, 255, 255))
        rect = surf.get_rect(center=(screen_width // 2, y_offset))
        screen.blit(surf, rect)
        y_offset += surf.get_height() + 5

    pygame.display.flip()
    wait_for_click()

#############################
# Écran final avec bouton pour lancer le jeu
#############################

import os
import json

def final_slide(screen, font):
    """
    Affiche l'écran final avec le fond chargé depuis "imagemario/affiche.jpg"
    et un bouton "Accéder au jeu". Lorsque l'utilisateur clique sur ce bouton,
    la fonction met à jour 'intro_seen' dans le fichier de sauvegarde et retourne.
    """
    final_bg = load_image("imagemario/affiche.jpg", (screen.get_width(), screen.get_height()))
    screen.blit(final_bg, (0, 0))
    banner_height = 80
    banner = pygame.Surface((screen.get_width(), banner_height), pygame.SRCALPHA)
    banner.fill((0, 0, 0, 180))
    screen.blit(banner, (0, screen.get_height() - banner_height))
    message = ("Le grand mystère se pose...""QUI VA SAUVER NOTRE GUERRIER ?\n PEUT-ETRE TOI, CHER JOUEURS? "
               "ATHERNOS COMPTE SUR TOI!!!")
    lines = message.split("\n")
    y_offset = screen.get_height() - banner_height + 15
    for line in lines:
        surf = font.render(line, True, (255, 255, 255))
        rect = surf.get_rect(center=(screen.get_width() // 2, y_offset))
        screen.blit(surf, rect)
        y_offset += surf.get_height() + 5
    button_rect = pygame.Rect(screen.get_width() // 2 - 100, screen.get_height() - banner_height - 60, 200, 50)
    pygame.draw.rect(screen, (0, 102, 204), button_rect)
    btn_text = font.render("Accéder au jeu", True, (255, 255, 255))
    bt_rect = btn_text.get_rect(center=button_rect.center)
    screen.blit(btn_text, bt_rect)
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    # Met à jour le fichier de sauvegarde pour indiquer que l'intro a été vue.
                    save_file = "save_data.json"
                    if os.path.exists(save_file):
                        try:
                            with open(save_file, "r") as f:
                                data = json.load(f)
                            data["intro_seen"] = True
                            with open(save_file, "w") as f:
                                json.dump(data, f, indent=4)
                        except Exception as e:
                            print("Erreur lors de la mise à jour de intro_seen:", e)
                    return
        pygame.time.wait(10)


#############################
# Fonction principale
#############################

def main():
    pygame.init()
    screen_width, screen_height = 800, 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("L'Épopée de Geometry Trash")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 24)

    # Chargement des fonds d'écran pour les slides d'intro
    bg_village = load_image("img/plan2_4.gif", (screen_width, screen_height))
    bg_boss = load_image("img/salle_du_combat_final.gif", (screen_width, screen_height))

    # Définition des tailles pour les overlays
    overlay_size_hero = (150, 250)   # Héros plus étroit
    overlay_size_npc = (250, 250)

    # Chargement des images pour le héros, le sorcier et le vieux sage
    hero_img = load_image("img/perso2.gif", overlay_size_hero)
    global boss_img
    boss_img = load_image("img/sorcier.gif", overlay_size_npc)
    sage_img = load_image("img/vieux_sage.gif", overlay_size_npc)

    # Slides d'introduction
    slide_screen(screen, bg_village, None,
                 "Dans le paisible village de Athernos,\nun grand guerrier de légende protégeait les habitants...", font)
    slide_screen(screen, bg_village, hero_img,
                 "Mais sa gloire fut entachée :\nun sorcier maléfique le provoqua et il dû se battre...", font)
    slide_screen(screen, bg_village, sage_img,
                 "Le vieux sage présageait l'inéluctable tragédie...\n LE VIEUX SAGE :Le destin réserve bien des surprises, je vais avoir besoin d'aide!", font)

    # Animation interactive du trajet du héros (le décor reste constant)
    animate_journey(screen, bg_village, bg_boss, hero_img, font, clock)

    # Transition de pétrification : utilisation du décor de la salle du boss
    transition_petrification(screen, bg_boss, hero_img, boss_img, font, clock, screen_width, screen_height)

    # Scène du vieux sage implorant Herobrine
    rescue_slide(screen, font, screen_width, screen_height, sage_img)

    # Nouvelle scène d'affichage groupé des icônes
    display_icons_scene(screen, font, screen_width, screen_height)

    # Écran final : affichage du fond "imagemario/affiche.jpg" et du bouton "Accéder au jeu"
    final_slide(screen, font)
    pygame.mixer.music.stop()


    # Lancement du jeu principal (maincode.py)
    try:
        subprocess.Popen(["python", "maincode.py"])
    except Exception as e:
        print("Erreur au lancement de maincode.py :", e)

    pygame.quit()

if __name__ == "__main__":
    main()
