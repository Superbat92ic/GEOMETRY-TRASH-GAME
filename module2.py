import pygame
import sys
import random

# Initialisation de Pygame
pygame.init()
clock = pygame.time.Clock()

# Dimensions et fenêtre
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Geometry Trash")

# Couleurs et polices
sky_blue = (135, 206, 235)
black = (0, 0, 0)
red = (255, 0, 0)
font_big = pygame.font.Font(None, 74)
font_small = pygame.font.Font(None, 36)

# Chargement de l'image du joueur
try:
    player_image = pygame.image.load("imagemario/herobrine.png").convert_alpha()
except Exception as e:
    print("Erreur lors du chargement de herobrine.png:", e)
    pygame.quit()
    sys.exit()


###############################################################################
# CLASSE DU JOUEUR
###############################################################################
class Player:
    def __init__(self, x, y, size, image):
        self.size = size
        self.rect = pygame.Rect(x, y, size, size)
        self.image = pygame.transform.scale(image, (size, size))
        self.velocity_y = 0
        self.jump_count = 0  # pour le triple saut
        # Gestion du dash avec la touche E
        self.dash_start_time = None
        self.dash_triggered = False
        self.dash_distance = 10 * size       # 10 blocs de long
        self.dash_height = 15                # 15 unités de décalage vertical

    def handle_event(self, event, current_time):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Saut immédiat (jusqu'à 3 sauts)
                if self.jump_count < 3:
                    self.velocity_y = -15  # hauteur du saut
                    self.jump_count += 1
            elif event.key == pygame.K_e:
                if self.dash_start_time is None:
                    self.dash_start_time = current_time
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_e:
                if self.dash_start_time is not None and not self.dash_triggered:
                    if current_time - self.dash_start_time >= 1000:  # 1 seconde d'appui
                        self.rect.x += self.dash_distance
                        self.rect.y -= self.dash_height
                        if self.rect.y < 0:
                            self.rect.y = 0
                        self.dash_triggered = True
                self.dash_start_time = None
                self.dash_triggered = False

    def update(self, gravity, ground_level, platforms, current_time):
        # Application de la gravité
        self.velocity_y += gravity
        self.rect.y += int(self.velocity_y)

        # Collision avec le sol
        if self.rect.y >= ground_level - self.rect.height:
            self.rect.y = ground_level - self.rect.height
            self.velocity_y = 0
            self.jump_count = 0

        # Collision avec les plateformes
        for platform in platforms:
            if self.velocity_y > 0 and self.rect.colliderect(platform.rect):
                # Si les pieds du joueur entrent en collision (tolérance de 5 pixels)
                if self.rect.bottom - int(self.velocity_y) <= platform.rect.top + 5:
                    self.rect.bottom = platform.rect.top
                    self.velocity_y = 0
                    self.jump_count = 0

    def draw(self, surface):
        surface.blit(self.image, self.rect.topleft)


###############################################################################
# CLASSE DES OBSTACLES
###############################################################################
class Obstacle:
    def __init__(self, x, screen_height, obstacle_width, obstacle_min_height, obstacle_max_height, shape="rectangle", ground_offset=100):
        height = random.randint(obstacle_min_height, obstacle_max_height)
        self.rect = pygame.Rect(x, screen_height - height - ground_offset, obstacle_width, height)
        self.shape = shape

    def update(self, speed):
        self.rect.x -= speed

    def draw(self, surface):
        if self.shape == "rectangle":
            pygame.draw.rect(surface, black, self.rect)
        elif self.shape == "triangle":
            points = [
                (self.rect.left, self.rect.bottom),
                (self.rect.right, self.rect.bottom),
                (self.rect.centerx, self.rect.top)
            ]
            pygame.draw.polygon(surface, black, points)


###############################################################################
# CLASSE DES PLATEFORMES
###############################################################################
class Platform:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)

    def update(self, speed):
        self.rect.x -= speed

    def draw(self, surface):
        pygame.draw.rect(surface, black, self.rect)


###############################################################################
# CLASSE DU MENU PRINCIPAL
###############################################################################
class MainMenu:
    @staticmethod
    def display(screen, clock, font_big, font_small, best_score, screen_width, screen_height):
        button_width, button_height = 200, 60
        btn1_rect = pygame.Rect(screen_width // 2 - button_width - 20, 250, button_width, button_height)
        btn2_rect = pygame.Rect(screen_width // 2 + 20, 250, button_width, button_height)
        btn3_rect = pygame.Rect(screen_width // 2 - button_width - 20, 330, button_width, button_height)
        btn4_rect = pygame.Rect(screen_width // 2 + 20, 330, button_width, button_height)

        while True:
            screen.fill(sky_blue)
            title_text = font_big.render("Geometry Trash", True, black)
            screen.blit(title_text, (screen_width // 2 - title_text.get_width() // 2, 100))
            best_text = font_small.render("Meilleur score : " + str(best_score), True, black)
            screen.blit(best_text, (screen_width // 2 - best_text.get_width() // 2, 180))

            # Dessiner les boutons
            pygame.draw.rect(screen, black, btn1_rect, 2)
            pygame.draw.rect(screen, black, btn2_rect, 2)
            pygame.draw.rect(screen, black, btn3_rect, 2)
            pygame.draw.rect(screen, black, btn4_rect, 2)

            text1 = font_small.render("Facile - Normale", True, black)
            text2 = font_small.render("Facile - Lunaire", True, black)
            text3 = font_small.render("Difficile - Normale", True, black)
            text4 = font_small.render("Difficile - Lunaire", True, black)
            screen.blit(text1, (btn1_rect.centerx - text1.get_width() // 2, btn1_rect.centery - text1.get_height() // 2))
            screen.blit(text2, (btn2_rect.centerx - text2.get_width() // 2, btn2_rect.centery - text2.get_height() // 2))
            screen.blit(text3, (btn3_rect.centerx - text3.get_width() // 2, btn3_rect.centery - text3.get_height() // 2))
            screen.blit(text4, (btn4_rect.centerx - text4.get_width() // 2, btn4_rect.centery - text4.get_height() // 2))

            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = event.pos
                    if btn1_rect.collidepoint(mouse_pos):
                        return "facile", 0.8
                    elif btn2_rect.collidepoint(mouse_pos):
                        return "facile", 0.3
                    elif btn3_rect.collidepoint(mouse_pos):
                        return "difficile", 0.8
                    elif btn4_rect.collidepoint(mouse_pos):
                        return "difficile", 0.3
            clock.tick(30)


###############################################################################
# CLASSE DU MENU PAUSE
###############################################################################
class PauseMenu:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        button_width, button_height = 200, 60
        resume_rect = pygame.Rect(screen_width // 2 - button_width - 10, screen_height // 2, button_width, button_height)
        quit_rect = pygame.Rect(screen_width // 2 + 10, screen_height // 2, button_width, button_height)
        pause_text = font_big.render("Pause", True, black)

        while True:
            screen.fill(sky_blue)
            screen.blit(pause_text, (screen_width // 2 - pause_text.get_width() // 2, screen_height // 2 - 150))

            pygame.draw.rect(screen, black, resume_rect, 2)
            pygame.draw.rect(screen, black, quit_rect, 2)

            resume_text = font_small.render("Reprendre", True, black)
            quit_text = font_small.render("Quitter", True, black)
            screen.blit(resume_text, (resume_rect.centerx - resume_text.get_width() // 2, resume_rect.centery - resume_text.get_height() // 2))
            screen.blit(quit_text, (quit_rect.centerx - quit_text.get_width() // 2, quit_rect.centery - quit_text.get_height() // 2))

            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if resume_rect.collidepoint(event.pos):
                        return
                    elif quit_rect.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()
            clock.tick(30)


###############################################################################
# CLASSE DE L'ÉCRAN GAME OVER
###############################################################################
class GameOverScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, score, screen_width, screen_height):
        game_over_text = font_big.render("Game Over", True, black)
        score_text = font_big.render("Score: " + str(score), True, black)

        button_width, button_height = 200, 50
        replay_button = pygame.Rect(screen_width // 2 - 220, screen_height // 2, button_width, button_height)
        quit_button = pygame.Rect(screen_width // 2 + 20, screen_height // 2, button_width, button_height)

        while True:
            screen.fill(sky_blue)
            screen.blit(game_over_text, (screen_width // 2 - game_over_text.get_width() // 2, screen_height // 2 - 150))
            screen.blit(score_text, (screen_width // 2 - score_text.get_width() // 2, screen_height // 2 - 70))

            pygame.draw.rect(screen, black, replay_button, 2)
            pygame.draw.rect(screen, black, quit_button, 2)

            replay_text = font_small.render("Rejouer", True, black)
            quit_text = font_small.render("Quitter", True, black)
            screen.blit(replay_text, (replay_button.centerx - replay_text.get_width() // 2, replay_button.centery - replay_text.get_height() // 2))
            screen.blit(quit_text, (quit_button.centerx - quit_text.get_width() // 2, quit_button.centery - quit_text.get_height() // 2))

            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if replay_button.collidepoint(event.pos):
                        return
                    elif quit_button.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()
            clock.tick(30)


###############################################################################
# CLASSE DE L'ÉCRAN FIN (3000 points)
###############################################################################
class FinishScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, difficulty, gravity_value, score, screen_width, screen_height):
        # Déterminer le mode en fonction de la gravité
        level_mode = "normal" if gravity_value == 0.8 else "lunaire"
        message = f"Bravo vous avez fini Geometry Trash niveau {difficulty} - {level_mode}"
        score_message = f"Score: {score}"
        button_width, button_height = 200, 50
        replay_button = pygame.Rect(screen_width // 2 - 220, screen_height // 2, button_width, button_height)
        quit_button = pygame.Rect(screen_width // 2 + 20, screen_height // 2, button_width, button_height)

        while True:
            screen.fill(sky_blue)  # Écran sans obstacles
            msg_text = font_big.render(message, True, black)
            score_text = font_big.render(score_message, True, black)
            screen.blit(msg_text, (screen_width // 2 - msg_text.get_width() // 2, screen_height // 2 - 150))
            screen.blit(score_text, (screen_width // 2 - score_text.get_width() // 2, screen_height // 2 - 70))

            pygame.draw.rect(screen, black, replay_button, 2)
            pygame.draw.rect(screen, black, quit_button, 2)
            replay_text = font_small.render("Rejouer", True, black)
            quit_text = font_small.render("Quitter", True, black)
            screen.blit(replay_text, (replay_button.centerx - replay_text.get_width() // 2, replay_button.centery - replay_text.get_height() // 2))
            screen.blit(quit_text, (quit_button.centerx - quit_text.get_width() // 2, quit_button.centery - quit_text.get_height() // 2))

            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if replay_button.collidepoint(event.pos):
                        return
                    elif quit_button.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()
            clock.tick(30)


###############################################################################
# CLASSE DU JEU
###############################################################################
class Game:
    def __init__(self, screen, clock, font_big, font_small, difficulty, gravity_value, player_image, screen_width, screen_height):
        self.screen = screen
        self.clock = clock
        self.font_big = font_big
        self.font_small = font_small
        self.difficulty = difficulty
        self.gravity_value = gravity_value
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.ground_level = screen_height - 100
        self.score = 0
        self.current_speed = 10.0
        self.next_speed_threshold = 500

        # Initialisation du joueur
        self.player_size = 50
        self.player = Player(100, self.ground_level - self.player_size, self.player_size, player_image)

        # Obstacles
        self.obstacles = []
        self.obstacle_width = 50
        self.obstacle_min_height = 80
        self.obstacle_max_height = 150
        # Création d'un premier obstacle
        self.obstacles.append(Obstacle(screen_width + 300, screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height))
        self.next_obstacle_gap = random.randint(300, 600)

        # Plateformes
        self.platform_min_width = 150
        self.platform_max_width = 300
        self.platform_height = 10
        self.platforms = [
            Platform(200, screen_height - 200, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height),
            Platform(500, screen_height - 300, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height),
            Platform(800, screen_height - 400, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height)
        ]

        # Bouton Pause affiché pendant le jeu
        self.pause_button_rect = pygame.Rect(screen_width - 100, 20, 80, 40)

    def run(self):
        running = True
        while running:
            current_time = pygame.time.get_ticks()
            # Gestion des événements
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                # Gestion des événements du joueur
                self.player.handle_event(event, current_time)
                # Déclenchement du menu pause via la touche "P"
                if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
                    PauseMenu.display(self.screen, self.clock, self.font_big, self.font_small, self.screen_width, self.screen_height)
                # Gestion du bouton pause par clic souris
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.pause_button_rect.collidepoint(event.pos):
                        PauseMenu.display(self.screen, self.clock, self.font_big, self.font_small, self.screen_width, self.screen_height)

            # Mise à jour du joueur
            self.player.update(self.gravity_value, self.ground_level, self.platforms, current_time)

            # Mise à jour des obstacles
            for obst in self.obstacles:
                obst.update(self.current_speed)
            self.obstacles = [obst for obst in self.obstacles if obst.rect.x + self.obstacle_width > 0]

            # Apparition de nouveaux obstacles
            if self.obstacles and self.obstacles[-1].rect.x < self.screen_width - self.next_obstacle_gap:
                gap_range = (300, 600) if self.score < 500 else (200, 400)
                if random.random() < 0.3:
                    group_count = random.randint(2, 4)
                    for i in range(group_count):
                        new_shape = "rectangle" if self.score < 500 else random.choice(["rectangle", "triangle"])
                        x = self.screen_width + i * self.obstacle_width
                        self.obstacles.append(Obstacle(x, self.screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height, shape=new_shape))
                else:
                    new_shape = "rectangle" if self.score < 500 else random.choice(["rectangle", "triangle"])
                    self.obstacles.append(Obstacle(self.screen_width, self.screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height, shape=new_shape))
                self.next_obstacle_gap = random.randint(*( (300, 600) if self.score < 500 else (200, 400) ))

            # Mise à jour des plateformes
            for plat in self.platforms:
                plat.update(self.current_speed)
            if self.platforms and self.platforms[-1].rect.x < self.screen_width - 600:
                new_y = self.screen_height - random.randint(200, 500)
                new_width = random.randint(self.platform_min_width, self.platform_max_width)
                self.platforms.append(Platform(self.screen_width, new_y, new_width, self.platform_height))
            self.platforms = [plat for plat in self.platforms if plat.rect.x + plat.rect.width > 0]

            # Mise à jour du score et augmentation progressive de la vitesse
            self.score += 1
            if self.score >= 3000:
                running = False
            if self.difficulty == "difficile" and self.score >= self.next_speed_threshold:
                self.current_speed *= 1.25
                self.next_speed_threshold += 500

            # Détection des collisions avec les obstacles
            for obst in self.obstacles:
                if self.player.rect.colliderect(obst.rect):
                    running = False

            # Rendu graphique
            self.screen.fill(sky_blue)
            # Affichage du bouton pause
            pygame.draw.rect(self.screen, black, self.pause_button_rect, 2)
            pause_label = self.font_small.render("Pause", True, black)
            self.screen.blit(pause_label, (self.pause_button_rect.centerx - pause_label.get_width() // 2,
                                           self.pause_button_rect.centery - pause_label.get_height() // 2))
            # Affichage du joueur
            self.player.draw(self.screen)
            # Affichage des obstacles
            for obst in self.obstacles:
                obst.draw(self.screen)
            # Affichage des plateformes
            for plat in self.platforms:
                plat.draw(self.screen)
            # Affichage du score
            score_text = self.font_small.render(str(self.score), True, black)
            self.screen.blit(score_text, (10, 10))

            pygame.display.flip()
            self.clock.tick(30)

        return self.score


###############################################################################
# FONCTION PRINCIPALE
###############################################################################
def main():
    best_score = 0
    while True:
        difficulty, gravity_value = MainMenu.display(screen, clock, font_big, font_small, best_score, screen_width, screen_height)
        game = Game(screen, clock, font_big, font_small, difficulty, gravity_value, player_image, screen_width, screen_height)
        score = game.run()
        if score > best_score:
            best_score = score
        if score >= 3000:
            FinishScreen.display(screen, clock, font_big, font_small, difficulty, gravity_value, score, screen_width, screen_height)
        else:
            GameOverScreen.display(screen, clock, font_big, font_small, score, screen_width, screen_height)


if __name__ == "__main__":
    main()
