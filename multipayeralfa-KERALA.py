#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Multijoueur local – Horizontal Split
Fenêtre : 800 x 600.
L'écran est divisé horizontalement en deux zones :
  • Zone supérieure (de y = 0 à y = half_height) pour le Joueur 1 (skin "herobrine.png")
      - Contrôles : ESPACE pour sauter, E pour dash.
      - La position x se stabilise progressivement vers 100.
  • Zone inférieure (de y = half_height à WINDOW_HEIGHT) pour le Joueur 2 (skin "chicken_jokey.png")
      - Contrôles : FLÈCHE HAUT pour sauter, M pour dash.
      - La position x se stabilise vers 100.
Dans chaque sous-surface (hauteur = 300), le sol est défini à 100 pixels du bas (donc à y = 200, dans l’espace local).
À la fin, un écran de fin propose trois boutons : "Rejouer", "maincode.py" (pour lancer un autre script) et "Quitter".
"""

import pygame, sys, random
import maincode
pygame.init()

# Dimensions fixes de la fenêtre
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Multijoueur Local - Horizontal Split")
clock = pygame.time.Clock()

# La fenêtre est divisée horizontalement en deux zones
half_height = WINDOW_HEIGHT // 2  # 600//2 = 300

# Dans chaque zone, le "sol" se trouve à 100 pixels du bas
GROUND_REL = half_height - 100  # 300 - 100 = 200

FPS = 30

# Couleurs
SKY_BLUE = (135, 206, 235)
GREY = (169, 169, 169)
BLACK = (0, 0, 0)

# Polices
FONT_SMALL = pygame.font.SysFont(None, 36)
FONT_BIG = pygame.font.SysFont(None, 72)

def draw_text_fit(surface, text, font, color, rect):
    """Affiche le texte centré dans un rectangle."""
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=rect.center)
    surface.blit(text_surface, text_rect)

def get_sky_color(score):
    """Retourne une couleur du ciel en fonction du score pour faire évoluer la difficulté."""
    if score < 500:
        return SKY_BLUE
    elif score < 1000:
        return (100, 149, 237)
    elif score < 1500:
        return (148, 0, 211)
    elif score < 2000:
        return (0, 128, 0)
    elif score < 2500:
        return (34, 139, 34)
    elif score < 3000:
        return (255, 0, 0)
    elif score < 3500:
        return (255, 140, 0)
    elif score < 4000:
        return (128, 128, 128)
    elif score < 4500:
        return (0, 191, 255)
    elif score < 5000:
        return (75, 0, 130)
    elif score < 5500:
        return (199, 21, 133)
    else:
        return (0, 0, 0)

# Chargement des images
try:
    player_img = pygame.image.load("imagemario/herobrine.png").convert_alpha()
    chicken_img = pygame.image.load("imagemario/chicken_jokey.png").convert_alpha()
    floor_img = pygame.image.load("imagemario/patern.jpg").convert()
    cloud_img = pygame.image.load("imagemario/nuages.png").convert_alpha()
except Exception as e:
    print("Erreur lors du chargement des images:", e)
    pygame.quit()
    sys.exit()

# -------------------------
# CLASSES D'OBSTACLES & PLATEFORMES
# -------------------------
class Obstacle:
    def __init__(self, x, ground_level, width=50, h_min=50, h_max=150):
        height = random.randint(h_min, h_max)
        self.width = width
        self.height = height
        # Positionner l'obstacle pour que son bas soit aligné sur le sol
        self.rect = pygame.Rect(x, ground_level - height, width, height)
    def update(self, speed):
        self.rect.x -= speed
    def draw(self, surface):
        pygame.draw.rect(surface, BLACK, self.rect)

class Platform:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
    def update(self, speed):
        self.rect.x -= speed
    def draw(self, surface, cam_offset=0, difficulty="normal"):
        if difficulty == "extreme":
            rect = pygame.Rect(self.rect.x - cam_offset, self.rect.y, self.rect.width, self.rect.height)
            pygame.draw.rect(surface, SKY_BLUE, rect)
        else:
            overlay = pygame.transform.scale(cloud_img, (self.rect.width, 40))
            surface.blit(overlay, (self.rect.x - cam_offset, self.rect.y - 40))
            base_rect = pygame.Rect(self.rect.x - cam_offset, self.rect.y, self.rect.width, 2)
            pygame.draw.rect(surface, BLACK, base_rect)

# -------------------------
# CLASSE JOUEUR
# -------------------------
class Player:
    def __init__(self, x, y, size, image, jump_key, dash_key, zone="top"):
        self.rect = pygame.Rect(x, y, size, size)
        self.image = pygame.transform.scale(image, (size, size))
        self.jump_key = jump_key
        self.dash_key = dash_key
        self.zone = zone    # "top" ou "bottom"
        self.velocity_y = 0
        self.gravity = 1
        self.jump_count = 0
        self.jump_limit = 3
        self.lives = 3
        self.dash_active = False
        self.immunity = False
        self.immunity_end = 0
    def handle_event(self, event, current_time):
        if event.type == pygame.KEYDOWN:
            if event.key == self.jump_key and self.jump_count < self.jump_limit:
                self.velocity_y = -15
                self.jump_count += 1
            if event.key == self.dash_key and not self.dash_active:
                self.dash_active = True
    def update(self, ground_level, current_time, dt):
        if self.dash_active:
            dash_distance = 50
            self.rect.x += dash_distance
            # Contrainte : position x entre 0 et WINDOW_WIDTH - self.rect.width
            self.rect.x = max(0, min(self.rect.x, WINDOW_WIDTH - self.rect.width))
            self.immunity = True
            self.immunity_end = current_time + 1000
            self.dash_active = False
        # Convergence horizontale vers x = 100
        desired = 100
        factor = dt / 2000.0
        self.rect.x = int(self.rect.x + (desired - self.rect.x) * factor)
        if self.immunity and current_time > self.immunity_end:
            self.immunity = False
        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y
        if self.rect.bottom >= ground_level:
            self.rect.bottom = ground_level
            self.velocity_y = 0
            self.jump_count = 0
    def draw(self, surface):
        surface.blit(self.image, self.rect.topleft)
        if self.immunity:
            pygame.draw.rect(surface, (255,255,0), self.rect, 3)

# -------------------------
# CLASSE MULTIPLAYER GAME (HORIZONTAL SPLIT)
# -------------------------
class MultiplayerGame:
    def __init__(self, screen, clock):
        self.screen = screen
        self.clock = clock
        self.fps = FPS
        self.current_speed = 5
        self.floor_offset = 0
        self.score = 0
        self.next_difficulty_threshold = 500

        # Obstacles pour la zone supérieure
        self.top_obstacles = [Obstacle(WINDOW_WIDTH, GROUND_REL)]
        self.last_top_obst_time = pygame.time.get_ticks()
        self.top_obst_interval = 2000

        # Obstacles pour la zone inférieure
        self.bottom_obstacles = [Obstacle(WINDOW_WIDTH, GROUND_REL)]
        self.last_bottom_obst_time = pygame.time.get_ticks()
        self.bottom_obst_interval = 2000

        # Plateformes pour la zone supérieure
        self.top_platforms = []
        for i in range(2):
            x_top = random.randint(WINDOW_WIDTH, WINDOW_WIDTH + 300)
            y_top = random.randint(GROUND_REL - 150, GROUND_REL - 50)
            w_top = random.randint(100, 200)
            h_top = 40
            self.top_platforms.append(Platform(x_top, y_top, w_top, h_top))
        self.top_plat_interval = 3000
        self.last_top_plat_time = pygame.time.get_ticks()

        # Plateformes pour la zone inférieure
        self.bottom_platforms = []
        for i in range(2):
            x_bot = random.randint(WINDOW_WIDTH, WINDOW_WIDTH + 300)
            y_bot = random.randint(GROUND_REL - 150, GROUND_REL - 50)
            w_bot = random.randint(100, 200)
            h_bot = 40
            self.bottom_platforms.append(Platform(x_bot, y_bot, w_bot, h_bot))
        self.bottom_plat_interval = 3000
        self.last_bottom_plat_time = pygame.time.get_ticks()

        # Création des joueurs
        # Dans l'espace de chaque sous-surface (hauteur = 300), le sol se trouve à 200
        self.player1 = Player(100, GROUND_REL - 50, 50, player_img, pygame.K_SPACE, pygame.K_e, zone="top")
        self.player2 = Player(100, GROUND_REL - 50, 50, chicken_img, pygame.K_UP, pygame.K_m, zone="bottom")

    def upgrade_difficulty(self):
        self.current_speed *= 1.15
        self.top_obst_interval = max(500, self.top_obst_interval - 50)
        self.bottom_obst_interval = max(500, self.bottom_obst_interval - 50)
        self.top_plat_interval = max(1000, self.top_plat_interval - 50)
        self.bottom_plat_interval = max(1000, self.bottom_plat_interval - 50)

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(self.fps)
            current_time = pygame.time.get_ticks()
            self.floor_offset = (self.floor_offset + dt * 0.1) % floor_img.get_width()
            self.score += 1

            if self.score >= self.next_difficulty_threshold and self.score < 6000:
                self.upgrade_difficulty()
                self.next_difficulty_threshold += 500
            if self.score >= 6000:
                running = False

            # Gestion des événements
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                self.player1.handle_event(event, current_time)
                self.player2.handle_event(event, current_time)

            # Mise à jour des joueurs
            self.player1.update(GROUND_REL, current_time, dt)
            self.player2.update(GROUND_REL, current_time, dt)

            # Obstacles dans la zone supérieure
            for obst in self.top_obstacles:
                obst.update(self.current_speed)
            if current_time - self.last_top_obst_time > self.top_obst_interval:
                self.top_obstacles.append(Obstacle(WINDOW_WIDTH, GROUND_REL))
                self.last_top_obst_time = current_time
            self.top_obstacles = [obst for obst in self.top_obstacles if obst.rect.right > 0]
            for obst in self.top_obstacles[:]:
                if self.player1.rect.colliderect(obst.rect) and not self.player1.immunity:
                    self.player1.lives -= 1
                    self.top_obstacles.remove(obst)

            # Obstacles dans la zone inférieure
            for obst in self.bottom_obstacles:
                obst.update(self.current_speed)
            if current_time - self.last_bottom_obst_time > self.bottom_obst_interval:
                self.bottom_obstacles.append(Obstacle(WINDOW_WIDTH, GROUND_REL))
                self.last_bottom_obst_time = current_time
            self.bottom_obstacles = [obst for obst in self.bottom_obstacles if obst.rect.right > 0]
            for obst in self.bottom_obstacles[:]:
                if self.player2.rect.colliderect(obst.rect) and not self.player2.immunity:
                    self.player2.lives -= 1
                    self.bottom_obstacles.remove(obst)

            # Plateformes pour la zone supérieure
            for plat in self.top_platforms:
                plat.update(self.current_speed)
            if self.top_platforms and self.top_platforms[-1].rect.right < WINDOW_WIDTH and \
               current_time - self.last_top_plat_time > self.top_plat_interval:
                new_x = WINDOW_WIDTH + random.randint(50,150)
                new_y = random.randint(GROUND_REL - 150, GROUND_REL - 50)
                new_w = random.randint(100,200)
                new_h = 40
                self.top_platforms.append(Platform(new_x, new_y, new_w, new_h))
                self.last_top_plat_time = current_time
            self.top_platforms = [p for p in self.top_platforms if p.rect.right > 0]
            for plat in self.top_platforms:
                if self.player1.rect.colliderect(plat.rect) and self.player1.velocity_y >= 0:
                    if self.player1.rect.bottom - self.player1.velocity_y <= plat.rect.top + 5:
                        self.player1.rect.bottom = plat.rect.top
                        self.player1.velocity_y = 0
                        self.player1.jump_count = 0

            # Plateformes pour la zone inférieure
            for plat in self.bottom_platforms:
                plat.update(self.current_speed)
            if self.bottom_platforms and self.bottom_platforms[-1].rect.right < WINDOW_WIDTH and \
               current_time - self.last_bottom_plat_time > self.bottom_plat_interval:
                new_x = WINDOW_WIDTH + random.randint(50,150)
                new_y = random.randint(GROUND_REL - 150, GROUND_REL - 50)
                new_w = random.randint(100,200)
                new_h = 40
                self.bottom_platforms.append(Platform(new_x, new_y, new_w, new_h))
                self.last_bottom_plat_time = current_time
            self.bottom_platforms = [p for p in self.bottom_platforms if p.rect.right > 0]
            for plat in self.bottom_platforms:
                if self.player2.rect.colliderect(plat.rect) and self.player2.velocity_y >= 0:
                    if self.player2.rect.bottom - self.player2.velocity_y <= plat.rect.top + 5:
                        self.player2.rect.bottom = plat.rect.top
                        self.player2.velocity_y = 0
                        self.player2.jump_count = 0

            if self.player1.lives <= 0 or self.player2.lives <= 0:
                running = False

            # Rendu global
            sky_color = get_sky_color(self.score)
            self.screen.fill(sky_color)

            # Création des deux sous-surfaces
            top_surface = self.screen.subsurface((0, 0, WINDOW_WIDTH, half_height))
            bottom_surface = self.screen.subsurface((0, half_height, WINDOW_WIDTH, half_height))

            # Dessiner le sol sur chaque sous-surface
            self.draw_floor(top_surface, 0, WINDOW_WIDTH, GROUND_REL, self.floor_offset)
            self.draw_floor(bottom_surface, 0, WINDOW_WIDTH, GROUND_REL, self.floor_offset)

            # Zone supérieure
            for plat in self.top_platforms:
                plat.draw(top_surface, cam_offset=0, difficulty="normal")
            for obst in self.top_obstacles:
                obst.draw(top_surface)
            self.player1.draw(top_surface)
            score_text = FONT_SMALL.render("Score: " + str(self.score), True, BLACK)
            lives_top = FONT_SMALL.render("Vies: " + str(self.player1.lives), True, BLACK)
            top_surface.blit(score_text, (10, 10))
            top_surface.blit(lives_top, (10, 40))

            # Zone inférieure
            for plat in self.bottom_platforms:
                plat.draw(bottom_surface, cam_offset=0, difficulty="normal")
            for obst in self.bottom_obstacles:
                obst.draw(bottom_surface)
            self.player2.draw(bottom_surface)
            score_text2 = FONT_SMALL.render("Score: " + str(self.score), True, BLACK)
            lives_bottom = FONT_SMALL.render("Vies: " + str(self.player2.lives), True, BLACK)
            bottom_surface.blit(score_text2, (10, 10))
            bottom_surface.blit(lives_bottom, (10, 40))

            # Ligne de séparation horizontale entre les zones
            pygame.draw.line(self.screen, BLACK, (0, half_height), (WINDOW_WIDTH, half_height), 3)
            pygame.display.flip()
        self.show_game_over()

    def draw_floor(self, surface, x_start, x_end, floor_level, floor_offset):
        """Dessine le sol répété sur la sous-surface."""
        y = floor_level
        image_width = floor_img.get_width()
        x = x_start - floor_offset
        while x < x_end:
            surface.blit(floor_img, (x, y))
            x += image_width

    def show_game_over(self):
        res = GameOverScreen.display(self.screen, clock, FONT_BIG, FONT_SMALL, self.score, WINDOW_WIDTH, WINDOW_HEIGHT)
        if res == 1:
            self.__init__(self.screen, self.clock)
            self.run()
        elif res in (2, 3):
            pygame.quit()
            sys.exit()

# -------------------------
# ÉCRAN DE FIN DE JEU
# -------------------------
class GameOverScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, score, screen_width, screen_height):
        bg_color = SKY_BLUE
        game_over = font_big.render("Game Over", True, BLACK)
        score_txt = font_big.render("Score: " + str(score), True, BLACK)
        button_width, button_height, margin = 200, 50, 20
        total_width = 3 * button_width + 2 * margin
        start_x = (screen_width - total_width) // 2
        btn_rejouer = pygame.Rect(start_x, screen_height // 2, button_width, button_height)
        btn_maincode = pygame.Rect(start_x + button_width + margin, screen_height // 2, button_width, button_height)
        btn_quitter = pygame.Rect(start_x + 2*(button_width+margin), screen_height // 2, button_width, button_height)
        while True:
            screen.fill(bg_color)
            screen.blit(game_over, (screen_width//2 - game_over.get_width()//2, screen_height//2 - 150))
            screen.blit(score_txt, (screen_width//2 - score_txt.get_width()//2, screen_height//2 - 70))
            pygame.draw.rect(screen, BLACK, btn_rejouer, 2)
            draw_text_fit(screen, "Rejouer", font_small, BLACK, btn_rejouer)
            pygame.draw.rect(screen, BLACK, btn_maincode, 2)
            draw_text_fit(screen, "maincode.py", font_small, BLACK, btn_maincode)
            pygame.draw.rect(screen, BLACK, btn_quitter, 2)
            draw_text_fit(screen, "Quitter", font_small, BLACK, btn_quitter)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if btn_rejouer.collidepoint(event.pos):
                        return 1
                    elif btn_maincode.collidepoint(event.pos):
                        maincode.main()

                    elif btn_quitter.collidepoint(event.pos):
                        pygame.display.quit()   # Facultatif : ferme l'ancienne display surface si elle est invalidée.
                        pygame.display.init()   # Réinitialise le module display.
                        screen = pygame.display.set_mode((800,600))

            clock.tick(30)

# -------------------------
# FONCTION PRINCIPALE
# -------------------------
def main():
    game = MultiplayerGame(screen, clock)
    game.run()

if __name__ == "__main__":
    main()
