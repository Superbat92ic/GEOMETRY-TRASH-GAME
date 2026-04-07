import pygame
import sys
import os
import subprocess
import numpy as np
import json

class FinalSequence:
    def __init__(self, screen, clock, fs_font, screen_width, screen_height, fs_save_data, fs_skin_images):
        """
        Constructeur de la séquence finale.
        Paramètres :
          - screen, clock, fs_font : les ressources graphiques et temporelles du jeu.
          - screen_width, screen_height : la résolution de la fenêtre.
          - fs_save_data : dictionnaire de sauvegarde (ici, notamment la clé "trophies").
          - fs_skin_images : dictionnaire de skins à utiliser pour afficher le personnage du trophée.
        """
        self.screen = screen
        self.clock = clock
        self.fs_font = fs_font
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.fs_save_data = fs_save_data
        self.fs_skin_images = fs_skin_images

        # Chargement des assets propres à l'écran final.
        self.fs_bg_final = self.fs_load_image("imagemario/sky_fond2.png", (screen_width, screen_height))
        self.fs_bg_boss = self.fs_load_image("img/salle_du_combat_final.gif", (screen_width, screen_height))
        self.fs_hero_img = self.fs_load_image("img/perso2.gif", (150, 250))
        self.fs_boss_img = self.fs_load_image("img/sorcier.gif", (250, 250))

    def fs_load_image(self, path, size=None):
        """
        Charge une image à partir du chemin 'path' et la redimensionne si 'size' est fourni.
        Nommage préfixé par fs_ pour éviter la collision avec d’autres fonctions load_image.
        """
        try:
            image = pygame.image.load(path).convert_alpha()
        except Exception as e:
            print("Erreur lors du chargement de", path, ":", e)
            sys.exit()
        if size is not None:
            image = pygame.transform.smoothscale(image, size)
        return image

    def fs_convert_to_grayscale(self, surface):
        """
        Convertit une surface en niveaux de gris. Préfixé par fs_ pour éviter les conflits.
        """
        arr = pygame.surfarray.array3d(surface)
        gray_arr = arr.mean(axis=2, dtype=int)
        gray_arr = np.stack((gray_arr,)*3, axis=-1).astype("uint8")
        new_surface = pygame.surfarray.make_surface(gray_arr)
        return new_surface.convert_alpha()

    def fs_wait_for_click(self):
        """
        Attend qu’un clic de souris ou une pression sur une touche survienne.
        Préfixé par fs_ pour ne pas entrer en conflit.
        """
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type in (pygame.MOUSEBUTTONDOWN, pygame.KEYDOWN):
                    waiting = False
            pygame.time.wait(10)

    def depetrification_scene_fs(self):
        """
        Affiche la séquence de dépétrification en deux phases :
          Phase 1 : affiche le héros pétrifié (en niveaux de gris) et le personnage choisi parmi les trophées débloqués.
          Phase 2 : le héros retrouve ses couleurs.
        """
        # Phase 1 : conversion du héros en niveaux de gris.
        hero_gray = self.fs_convert_to_grayscale(self.fs_hero_img)
        # Récupération des skins débloqués depuis la sauvegarde.
        trophy_skins = [skin for skin, unlocked in self.fs_save_data.get("trophies", {}).items() if unlocked]
        trophy_skin = trophy_skins[-1] if trophy_skins else "herobrine"
        trophy_char_img = self.fs_skin_images.get(trophy_skin, self.fs_hero_img)

        # Affichage de la phase 1.
        self.screen.blit(self.fs_bg_final, (0, 0))
        hero_rect = hero_gray.get_rect(midleft=(100, self.screen_height // 2))
        self.screen.blit(hero_gray, hero_rect)
        trophy_rect = trophy_char_img.get_rect(midright=(self.screen_width - 100, self.screen_height // 2))
        self.screen.blit(trophy_char_img, trophy_rect)

        # Bandeau narratif.
        banner_height = 80
        banner = pygame.Surface((self.screen_width, banner_height), pygame.SRCALPHA)
        banner.fill((0, 0, 0, 180))
        self.screen.blit(banner, (0, self.screen_height - banner_height))
        message = ("Le champion, porteur des trophées débloqués,\n"
                   "intervient pour dépétrifier le héros !")
        y_offset = self.screen_height - banner_height + 10
        for line in message.split("\n"):
            text_surface = self.fs_font.render(line, True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(self.screen_width // 2, y_offset))
            self.screen.blit(text_surface, text_rect)
            y_offset += text_surface.get_height() + 5
        pygame.display.flip()
        self.fs_wait_for_click()

        # Phase 2 : le héros retrouve ses couleurs.
        self.screen.blit(self.fs_bg_final, (0, 0))
        hero_rect = self.fs_hero_img.get_rect(midleft=(100, self.screen_height // 2))
        self.screen.blit(self.fs_hero_img, hero_rect)
        self.screen.blit(trophy_char_img, trophy_rect)
        banner = pygame.Surface((self.screen_width, banner_height), pygame.SRCALPHA)
        banner.fill((0, 0, 0, 180))
        self.screen.blit(banner, (0, self.screen_height - banner_height))
        message = ("Grâce au pouvoir du dernier trophée,\n"
                   "le héros est libéré pour affronter le boss final !")
        y_offset = self.screen_height - banner_height + 10
        for line in message.split("\n"):
            text_surface = self.fs_font.render(line, True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(self.screen_width // 2, y_offset))
            self.screen.blit(text_surface, text_rect)
            y_offset += text_surface.get_height() + 5
        pygame.display.flip()
        self.fs_wait_for_click()

    def animate_final_battle_fs(self):
        """
        Anime une séquence simple dans laquelle le héros et le personnage issu du trophée (ici, celui associé à "link")
        avancent respectivement depuis la gauche et la droite pour se rejoindre près du boss. Une fois qu’ils se rencontrent,
        une animation de victoire s’affiche puis on attend un clic.
        """
        hero_x = 100
        trophy_x = self.screen_width - 150
        hero_y = self.screen_height // 2 + 50
        boss_x = self.screen_width // 2
        boss_y = self.screen_height // 2 - 50
        battle_in_progress = True

        while battle_in_progress:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()

            self.screen.blit(self.fs_bg_boss, (0, 0))
            # Faire avancer le héros et le personnage vers le boss.
            if hero_x < boss_x - 150:
                hero_x += 2
            if trophy_x > boss_x + 150:
                trophy_x -= 2

            boss_rect = self.fs_boss_img.get_rect(center=(boss_x, boss_y))
            self.screen.blit(self.fs_boss_img, boss_rect)
            hero_rect = self.fs_hero_img.get_rect(midbottom=(hero_x, hero_y))
            self.screen.blit(self.fs_hero_img, hero_rect)
            # Pour cette animation, on récupère le trophée "link" (ou, à défaut, l’image du héros).
            trophy_char = self.fs_skin_images.get("link", self.fs_hero_img)
            trophy_rect = trophy_char.get_rect(midbottom=(trophy_x, hero_y))
            self.screen.blit(trophy_char, trophy_rect)

            banner = pygame.Surface((self.screen_width, 80), pygame.SRCALPHA)
            banner.fill((0, 0, 0, 180))
            self.screen.blit(banner, (0, self.screen_height - 80))
            battle_txt = self.fs_font.render("L'alliance se forme pour vaincre le boss!", True, (255, 255, 255))
            battle_txt_rect = battle_txt.get_rect(center=(self.screen_width // 2, self.screen_height - 40))
            self.screen.blit(battle_txt, battle_txt_rect)
            pygame.display.flip()
            self.clock.tick(120)

            if hero_x >= boss_x - 150 and trophy_x <= boss_x + 150:
                battle_in_progress = False

        # Animation de victoire.
        for _ in range(30):
            self.screen.fill((0, 0, 0))
            vic_txt = self.fs_font.render("Victoire!", True, (255, 215, 0))
            vic_txt_rect = vic_txt.get_rect(center=(self.screen_width // 2, self.screen_height // 2))
            self.screen.blit(vic_txt, vic_txt_rect)
            pygame.display.flip()
            self.clock.tick(10)
        self.fs_wait_for_click()

    def credits_slide_fs(self):
        """
        Affiche l’écran des crédits finaux.
        Le fond est chargé depuis "imagemario/affiche.jpg" et un bandeau semi-transparent affiche une liste des crédits.
        """
        bg_fs = self.fs_load_image("imagemario/affiche.jpg", (self.screen_width, self.screen_height))
        self.screen.blit(bg_fs, (0, 0))
        banner_height = 120
        banner = pygame.Surface((self.screen_width, banner_height), pygame.SRCALPHA)
        banner.fill((0, 0, 0, 200))
        self.screen.blit(banner, (0, self.screen_height - banner_height))
        credits = ("Bat2.0 = Réalisateur en chef - images et codes\n"
                   "Merci aux bêtas testeurs : Lion Fort, Paulo, Paleomath, Juju, Alex et le groupe DGLM\n"
                   "Merci d'avoir joué!")
        y = self.screen_height - banner_height + 10
        for line in credits.split("\n"):
            txt = self.fs_font.render(line, True, (255, 255, 255))
            txt_rect = txt.get_rect(center=(self.screen_width // 2, y))
            self.screen.blit(txt, txt_rect)
            y += txt.get_height() + 5
        pygame.display.flip()
        self.fs_wait_for_click()

    def run_final_sequence(self):
        """
        Méthode principale de la séquence finale.
        Elle arrête toute musique en cours, charge et lance le morceau « final.mp3 », puis exécute successivement
        la dépétrification, l’animation du combat final et enfin l’affichage des crédits.
        """
        pygame.mixer.music.stop()
        try:
            pygame.mixer.music.load("son_&_music/final.mp3")
        except Exception as e:
            print("Erreur lors du chargement de final.mp3:", e)
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play(-1)
        self.depetrification_scene_fs()
        self.animate_final_battle_fs()
        self.credits_slide_fs()
        pygame.mixer.music.stop()

# Si ce module est exécuté directement (pour test) :
if __name__ == "__main__":
    pygame.init()
    pygame.mixer.init()
    screen_width, screen_height = 800, 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Finale de Geometry Trash")
    clock = pygame.time.Clock()
    fs_font = pygame.font.SysFont("Arial", 24)

    # Simulation de données de sauvegarde et définition des skins à utiliser
    fs_save_data = {"trophies": {"herobrine": True, "link": True, "mario": True}}
    fs_skin_images = {
        "herobrine": pygame.image.load("img/perso2.gif").convert_alpha(),
        "link": pygame.image.load("imagemario/link2.png").convert_alpha(),
        "mario": pygame.image.load("imagemario/mariotime.png").convert_alpha()
    }
    # Redimensionnement des images de skin
    fs_skin_images["herobrine"] = pygame.transform.smoothscale(fs_skin_images["herobrine"], (150, 250))
    fs_skin_images["link"] = pygame.transform.smoothscale(fs_skin_images["link"], (150, 250))
    fs_skin_images["mario"] = pygame.transform.smoothscale(fs_skin_images["mario"], (150, 250))

    final_sequence = FinalSequence(screen, clock, fs_font, screen_width, screen_height, fs_save_data, fs_skin_images)
    final_sequence.run_final_sequence()

    pygame.quit()
