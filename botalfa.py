import pygame
import random
import sys
import maincode
# -----------------------
# CONSTANTES & UTILS
# -----------------------
FPS = 30
CHEAT_THRESHOLD_MS = 500
SPEED_THRESHOLD_INCREMENT = 500
OBSTACLE_GAP_MIN = 150
OBSTACLE_GAP_MAX = 400

# Couleurs
sky_blue      = (135, 206, 235)
black         = (0, 0, 0)
grey          = (50, 50, 50)
red_color     = (255, 0, 0)
green_color   = (34, 139, 34)
violet_color2 = (148, 0, 211)

def load_image(filename, convert_alpha=False):
    try:
        image = pygame.image.load(filename)
        return image.convert_alpha() if convert_alpha else image.convert()
    except Exception as e:
        print("Erreur lors du chargement de", filename, e)
        return pygame.Surface((50, 50)).convert()

# Les images seront chargées dans main() (après l'initialisation de pygame.display)
floor_image = None
lava_image = None
current_player_image = None
current_background = None

# ------------ CLASSES DE BASE ------------

class Obstacle:
    def __init__(self, x, h_screen, width, h_min, h_max):
        height = random.randint(h_min, h_max)
        self.rect = pygame.Rect(x, h_screen - height - 100, width, height)

    def update(self, speed):
        self.rect.x -= speed

    def draw(self, surface, cam_offset=0, difficulty="normal"):
        dr = pygame.Rect(self.rect.x - cam_offset, self.rect.y, self.rect.width, self.rect.height)
        pygame.draw.rect(surface, black, dr)

class Platform:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)

    def update(self, speed):
        self.rect.x -= speed

    def draw(self, surface, cam_offset=0, difficulty="normal"):
        dr = pygame.Rect(self.rect.x - cam_offset, self.rect.y, self.rect.width, self.rect.height)
        pygame.draw.rect(surface, grey, dr)

class Player:
    def __init__(self, x, y, size, image):
        self.size = size
        self.image = pygame.transform.scale(image, (size, size))
        self.rect = pygame.Rect(x, y, size, size)
        self.velocity_y = 0
        self.jump_count = 0
        self.jump_limit = 3  # Triple saut autorisé

        # Propriétés du dash
        self.dash_distance = 10 * size
        self.dash_height = 15
        self.is_dashing = False
        self.dash_start_time = 0
        self.dash_duration = 500  # en ms
        self.dash_initial_x = self.rect.x
        self.dash_initial_y = self.rect.y
        self.dash_target_x = None
        self.dash_target_y = None

        # Cooldown de 2 sec pour le dash
        self.dash_cooldown = 2000  # ms
        self.last_dash_time = -self.dash_cooldown

    def trigger_dash(self, current_time):
        if not self.is_dashing and (current_time - self.last_dash_time >= self.dash_cooldown):
            self.is_dashing = True
            self.last_dash_time = current_time
            self.dash_start_time = current_time
            self.dash_initial_x, self.dash_initial_y = self.rect.x, self.rect.y
            self.dash_target_x = self.rect.x + self.dash_distance
            self.dash_target_y = max(self.rect.y - self.dash_height, 0)

    def handle_event(self, event, current_time):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and self.jump_count < self.jump_limit:
                self.velocity_y = -15
                self.jump_count += 1
            elif event.key == pygame.K_e and not self.is_dashing:
                self.trigger_dash(current_time)

    def update(self, gravity, ground_level, platforms, current_time):
        if self.is_dashing:
            progress = (current_time - self.dash_start_time) / self.dash_duration
            if progress >= 1:
                self.is_dashing = False
            else:
                new_x = self.dash_initial_x + progress * (self.dash_target_x - self.dash_initial_x)
                new_y = self.dash_initial_y + progress * (self.dash_target_y - self.dash_initial_y)
                self.rect.x = int(new_x)
                self.rect.y = int(new_y)
                return  # On saute l'update normale pendant le dash
        self.velocity_y += gravity
        self.rect.y += int(self.velocity_y)
        if self.rect.bottom >= ground_level:
            self.rect.bottom = ground_level
            self.velocity_y = 0
            self.jump_count = 0
        for platform in platforms:
            if (self.velocity_y > 0 and self.rect.colliderect(platform.rect) and
                self.rect.bottom - int(self.velocity_y) <= platform.rect.top + 5):
                self.rect.bottom = platform.rect.top
                self.velocity_y = 0
                self.jump_count = 0

    def draw(self, surface, cam_offset=0):
        surface.blit(self.image, (self.rect.x - cam_offset, self.rect.y))

class Bot(Player):
    def __init__(self, x, y, size, image):
        super().__init__(x, y, size, image)
        self.image = pygame.transform.scale(image, (size, size))
        self.image = self.image.copy()
        self.image.set_alpha(128)
        self.last_jump_time = 0
        self.decision_delay = 100
        self.dash_distance = 10 * size
        self.dash_height = 15
        self.is_dashing = False
        self.dash_start_time = 0
        self.dash_duration = 300  # dash plus court pour plus de réactivité
        self.dash_initial_x = self.rect.x
        self.dash_initial_y = self.rect.y
        self.dash_target_x = None
        self.dash_target_y = None
        self.alive = True

        # 6 vies pour le bot
        self.lives = 20

        # Cooldown de 2 sec pour le dash du bot
        self.dash_cooldown = 2000
        self.last_dash_time = -self.dash_cooldown

    def trigger_dash(self, current_time):
        if (not self.is_dashing and
            (current_time - self.last_dash_time >= self.dash_cooldown) and
            (self.jump_count >= self.jump_limit)):
            self.is_dashing = True
            self.last_dash_time = current_time
            self.dash_start_time = current_time
            self.dash_initial_x, self.dash_initial_y = self.rect.x, self.rect.y
            self.dash_target_x = self.rect.x + self.dash_distance
            self.dash_target_y = max(self.rect.y - self.dash_height, 0)

    def update(self, gravity, ground_level, platforms, current_time, obstacles):
        if self.is_dashing:
            progress = (current_time - self.dash_start_time) / self.dash_duration
            if progress >= 1:
                self.is_dashing = False
            else:
                new_x = self.dash_initial_x + progress * (self.dash_target_x - self.dash_initial_x)
                new_y = self.dash_initial_y + progress * (self.dash_target_y - self.dash_initial_y)
                self.rect.x = int(new_x)
                self.rect.y = int(new_y)
                for obst in obstacles.copy():
                    if self.rect.colliderect(obst.rect):
                        self.lives -= 1
                        if self.lives <= 0:
                            self.alive = False
                        obstacles.remove(obst)
                return

        detection_distance = 200
        closest_distance = None
        closest_obstacle = None
        for obst in obstacles:
            dist = obst.rect.x - self.rect.x
            if dist > 0:
                if closest_distance is None or dist < closest_distance:
                    closest_distance = dist
                    closest_obstacle = obst

        if closest_distance is not None:
            if self.jump_count >= self.jump_limit or closest_distance < 50:
                self.trigger_dash(current_time)
            else:
                obstacle_height = closest_obstacle.rect.height if closest_obstacle else 0
                if (closest_distance < detection_distance and
                    obstacle_height > self.size * 0.8 and (current_time - self.last_jump_time > 150)):
                    self.velocity_y = -15
                    self.jump_count += 1
                    self.last_jump_time = current_time
                elif closest_distance < detection_distance and (current_time - self.last_jump_time > 150):
                    self.velocity_y = -15
                    self.jump_count += 1
                    self.last_jump_time = current_time

        super().update(gravity, ground_level, platforms, current_time)
        for obst in obstacles.copy():
            if self.rect.colliderect(obst.rect):
                self.lives -= 1
                obstacles.remove(obst)
                if self.lives <= 0:
                    self.alive = False
                break

# ------------ ÉCRANS & MENUS ------------

class MainMenu:
    @staticmethod
    def display(screen, clock, font_big, font_small, best_score, screen_width, screen_height):
        # Deux boutons : Bot Challenge et MainCode (exécuté si on clique sur MainCode)
        btn1 = pygame.Rect((screen_width // 2) - 160, 300, 150, 60)
        btn2 = pygame.Rect((screen_width // 2) + 10, 300, 150, 60)
        while True:
            screen.fill(sky_blue)
            title = font_big.render("Choisissez un mode", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 100))
            pygame.draw.rect(screen, black, btn1, 2)
            pygame.draw.rect(screen, black, btn2, 2)
            btn1_txt = font_small.render("Contre bot", True, black)
            btn2_txt = font_small.render("MainCode", True, black)
            screen.blit(btn1_txt, (btn1.x + (btn1.width - btn1_txt.get_width()) // 2,
                                    btn1.y + (btn1.height - btn1_txt.get_height()) // 2))
            screen.blit(btn2_txt, (btn2.x + (btn2.width - btn2_txt.get_width()) // 2,
                                    btn2.y + (btn2.height - btn2_txt.get_height()) // 2))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if btn1.collidepoint(event.pos):
                        return ("bot_challenge", 0.8)
                    elif btn2.collidepoint(event.pos):
                        # Directement lancer maincode.py et quitter
                        maincode.main()
                        pygame.quit()
                        sys.exit()
            clock.tick(30)

class TutorialScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height, message):
        waiting = True
        while waiting:
            screen.fill(sky_blue)
            txt = font_small.render(message, True, black)
            screen.blit(txt, (50, screen_height // 2))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                    waiting = False
            clock.tick(30)

class WinScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        waiting = True
        while waiting:
            screen.fill(sky_blue)
            txt = font_big.render("Vous avez gagné !", True, black)
            screen.blit(txt, ((screen_width - txt.get_width()) // 2,
                              (screen_height - txt.get_height()) // 2))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                    waiting = False
            clock.tick(30)

class GameOverScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, score, screen_width, screen_height, loser_msg):
        replay_btn = pygame.Rect((screen_width // 2) - 150, screen_height // 2, 140, 60)
        # Pour le mode Bot Challenge, afficher "MainCode", sinon "Quitter"
        if loser_msg == "Le bot a perdu":
            second_label = "MainCode"
        else:
            second_label = "Quitter"
        while True:
            # Remplacement de sky_blue par du jaune
            screen.fill((255, 255, 0))
            txt = font_big.render(loser_msg, True, (0, 0, 0))
            score_txt = font_small.render("Score: " + str(score), True, (0, 0, 0))
            screen.blit(txt, ((screen_width - txt.get_width()) // 2, screen_height // 2 - 150))
            screen.blit(score_txt, ((screen_width - score_txt.get_width()) // 2, screen_height // 2 - 80))

            pygame.draw.rect(screen, (0, 0, 0), replay_btn, 2)
            second_btn = pygame.Rect((screen_width // 2) + 10, screen_height // 2, 140, 60)
            pygame.draw.rect(screen, (0, 0, 0), second_btn, 2)

            replay_txt = font_small.render("Rejouer", True, (0, 0, 0))
            second_txt = font_small.render(second_label, True, (0, 0, 0))
            screen.blit(replay_txt, (
                replay_btn.x + (replay_btn.width - replay_txt.get_width()) // 2,
                replay_btn.y + (replay_btn.height - replay_txt.get_height()) // 2))
            screen.blit(second_txt, (
                second_btn.x + (second_btn.width - second_txt.get_width()) // 2,
                second_btn.y + (second_btn.height - second_txt.get_height()) // 2))

            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if replay_btn.collidepoint(event.pos):
                        return 1
                    elif second_btn.collidepoint(event.pos):
                        return 2
            clock.tick(30)


class EndScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height, loser_msg):
        replay_btn = pygame.Rect((screen_width // 2) - 150, screen_height // 2, 140, 60)
        if loser_msg == "Le bot a perdu":
            second_label = "MainCode"
        else:
            second_label = "Quitter"
        while True:
            # Utilisation également d'un fond jaune ici
            screen.fill((255, 255, 0))
            header = font_big.render(loser_msg, True, (0, 0, 0))
            screen.blit(header, ((screen_width - header.get_width()) // 2, screen_height // 2 - 150))

            pygame.draw.rect(screen, (0, 0, 0), replay_btn, 2)
            second_btn = pygame.Rect((screen_width // 2) + 10, screen_height // 2, 140, 60)
            pygame.draw.rect(screen, (0, 0, 0), second_btn, 2)

            replay_txt = font_small.render("Rejouer", True, (0, 0, 0))
            second_txt = font_small.render(second_label, True, (0, 0, 0))
            screen.blit(replay_txt, (
                replay_btn.x + (replay_btn.width - replay_txt.get_width()) // 2,
                replay_btn.y + (replay_btn.height - replay_txt.get_height()) // 2))
            screen.blit(second_txt, (
                second_btn.x + (second_btn.width - second_txt.get_width()) // 2,
                second_btn.y + (second_btn.height - second_txt.get_height()) // 2))

            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if replay_btn.collidepoint(event.pos):
                        return 1
                    elif second_btn.collidepoint(event.pos):
                        return 2
            clock.tick(30)



def upgrade_difficulty(difficulty, grav):
    return ("extreme", grav)

class Game:
    def __init__(self, screen, clock, font_big, font_small, difficulty,
                 gravity_value, player_img, screen_width, screen_height, infinite_mode=False):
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
        self.bg_offset = 0
        self.floor_offset = 0
        self.floor_scroll_speed = 0.2
        self.base_speed = 10.0
        self.current_speed = self.base_speed
        self.next_speed_threshold = SPEED_THRESHOLD_INCREMENT
        self.infinite_mode = infinite_mode

        # Taille fixe : 50x50 pour joueur et bot
        self.player = Player(100, self.ground_level - 50, 50, player_img)
        if difficulty == "bot_challenge":
            bot_start_x = self.player.rect.x + 200
            self.bot = Bot(bot_start_x, self.ground_level - 50, 50, player_img)
        else:
            self.bot = None

        self.obstacle_width = 50
        self.obstacle_min_height = 80
        self.obstacle_max_height = 150
        self.obstacles = [Obstacle(screen_width, self.screen_height, self.obstacle_width,
                                   self.obstacle_min_height, self.obstacle_max_height)]

        self.platform_min_width = 150
        self.platform_max_width = 300
        self.platform_height = 10
        self.platforms = [Platform(200, self.screen_height - 200,
                                   random.randint(self.platform_min_width, self.platform_max_width),
                                   self.platform_height)]
        # Pas de bouton pause
        self.camera_offset = 0

    def _handle_events(self, current_time):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            self.player.handle_event(event, current_time)
        return True

    def _update_camera_and_offsets(self, dt):
        desired_x = 100
        target_offset = max(self.player.rect.x - desired_x, 0)
        self.camera_offset += (target_offset - self.camera_offset) * (dt / 2000)
        self.floor_offset += dt * self.floor_scroll_speed

    def _update_obstacles(self):
        for obst in self.obstacles:
            obst.update(self.current_speed)
        if not self.obstacles or (self.obstacles[-1].rect.x + self.obstacle_width < self.camera_offset + self.screen_width):
            gap = random.randint(OBSTACLE_GAP_MIN, OBSTACLE_GAP_MAX)
            new_x = self.camera_offset + self.screen_width + gap
            self.obstacles.append(Obstacle(new_x, self.screen_height, self.obstacle_width,
                                           self.obstacle_min_height, self.obstacle_max_height))
        self.obstacles = [o for o in self.obstacles if (o.rect.x + self.obstacle_width > self.camera_offset)]

    def _update_platforms(self):
        for plat in self.platforms:
            plat.update(self.current_speed)
        if self.platforms and self.platforms[-1].rect.x < self.camera_offset + self.screen_width - 600:
            new_y = self.screen_height - random.randint(200, 500)
            self.platforms.append(Platform(self.camera_offset + self.screen_width, new_y,
                                           random.randint(self.platform_min_width, self.platform_max_width),
                                           self.platform_height))
        self.platforms = [p for p in self.platforms if (p.rect.x + p.rect.width > self.camera_offset)]

    def _update_score_and_speed(self):
        self.score += 1
        if self.score >= self.next_speed_threshold:
            multiplier = 1.25 if self.difficulty == "extreme" else 1.15
            self.current_speed *= multiplier
            self.next_speed_threshold += SPEED_THRESHOLD_INCREMENT

    def _check_collisions(self):
        for obst in self.obstacles:
            if self.player.rect.colliderect(obst.rect):
                return False
        return True

    def _render(self, dt):
        self.draw_background(dt)
        self.draw_decorations()
        for plat in self.platforms:
            plat.draw(self.screen, self.camera_offset)
        for obst in self.obstacles:
            obst.draw(self.screen, self.camera_offset, self.difficulty)
        self.player.draw(self.screen, self.camera_offset)
        if self.bot is not None:
            self.bot.draw(self.screen, self.camera_offset)
        # Affichage du score
        score_txt = self.font_small.render(str(self.score), True, black)
        self.screen.blit(score_txt, (10, 10))
        # Affichage permanent à droite : écart entre bot et joueur et vies du bot
        if self.bot is not None:
            gap_pixels = self.bot.rect.x - self.player.rect.x
            gap_blocks = int(gap_pixels / self.player.size)
            if gap_blocks >= 0:
                gap_text = "-> {} blocks d'avance".format(gap_blocks)
            else:
                gap_text = "{} blocks derrière".format(abs(gap_blocks))
            gap_render = self.font_small.render(gap_text, True, black)
            self.screen.blit(gap_render, (self.screen_width - gap_render.get_width() - 10, 10))
            lives_text = "Vies : {}".format(self.bot.lives)
            lives_render = self.font_small.render(lives_text, True, black)
            self.screen.blit(lives_render, (self.screen_width - lives_render.get_width() - 10, 10 + gap_render.get_height() + 5))
        pygame.display.flip()

    def draw_decorations(self):
        global floor_image
        x_off = -(self.floor_offset % floor_image.get_width())
        y = self.screen_height - 100
        while x_off < self.screen_width:
            self.screen.blit(floor_image, (x_off, y))
            x_off += floor_image.get_width()

    def draw_background(self, dt):
        global current_background
        if current_background is not None:
            self.bg_offset = (self.bg_offset + dt * 0.05) % current_background.get_width()
            x = -self.bg_offset
            while x < self.screen_width:
                self.screen.blit(current_background, (x, 0))
                x += current_background.get_width()
        else:
            if self.difficulty.startswith("expert"):
                self.screen.fill((148, 0, 211))
            elif self.difficulty.startswith("maniac"):
                self.screen.fill((34, 139, 34))
            elif self.difficulty.startswith("magnac"):
                self.screen.fill((34, 139, 34))
            elif self.difficulty == "extreme":
                self.screen.fill((255, 0, 0))
            elif self.difficulty == "difficile":
                self.screen.fill((255, 128, 0))
            else:
                self.screen.fill((255, 255, 0))  # Fond par défaut désormais jaune


    def run(self):
        lost_by = None  # "win", "bot" ou "player"
        running = True
        while running:
            dt = self.clock.tick(FPS)
            current_time = pygame.time.get_ticks()
            self._update_camera_and_offsets(dt)
            self._handle_events(current_time)
            self.player.update(self.gravity_value, self.ground_level, self.platforms, current_time)
            if self.bot is not None:
                self.bot.update(self.gravity_value, self.screen_height - 100, self.platforms, current_time, self.obstacles)
                if not self.bot.alive:
                    lost_by = "bot"
                    running = False
            self._update_obstacles()
            self._update_platforms()
            self._update_score_and_speed()
            if not self._check_collisions():
                lost_by = "player"
                running = False
            # Condition de victoire : si score atteint 3000, le joueur gagne
            if self.score >= 3000:
                lost_by = "win"
                running = False
            self._render(dt)
        return self.score, lost_by


def main():
    pygame.init()
    screen_width, screen_height = 800, 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    clock = pygame.time.Clock()

    global floor_image, lava_image, current_player_image, current_background
    floor_image = load_image("imagemario/patern.jpg")
    lava_image = load_image("imagemario/lavalavalava.png", True)
    current_player_image = load_image("imagemario/herobrine.png", True)
    #current_background = load_image("imagemario/fondlink.jpg", True)

    font_big = pygame.font.Font(None, 74)
    font_small = pygame.font.Font(None, 36)
    best_score = 0

    mode, grav = MainMenu.display(screen, clock, font_big, font_small, best_score, screen_width, screen_height)

    while True:
        game = Game(screen, clock, font_big, font_small, mode, grav,
                    current_player_image, screen_width, screen_height)
        score, lost_by = game.run()
        best_score = max(best_score, score)

        if lost_by == "win":
            message = "Vous avez gagné !"
            opt = EndScreen.display(screen, clock, font_big, font_small, screen_width, screen_height, message)
        elif lost_by == "bot":
            message = "Le bot a perdu"
            opt = GameOverScreen.display(screen, clock, font_big, font_small, score, screen_width, screen_height, message)
        elif lost_by == "player":
            message = "Le joueur a perdu"
            opt = GameOverScreen.display(screen, clock, font_big, font_small, score, screen_width, screen_height, message)
        else:
            # Par sécurité, au cas où
            message = "Fin de partie"
            opt = GameOverScreen.display(screen, clock, font_big, font_small, score, screen_width, screen_height, message)

        if opt == 1:
            continue
        elif opt == 2:
            if mode == "bot_challenge":
                maincode.main()
            pygame.quit()
            sys.exit()

if __name__ == "__main__":
    try:
        main()
    finally:
        pygame.quit()
