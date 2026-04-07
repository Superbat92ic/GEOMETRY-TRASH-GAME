import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = 'hide'
import pygame, sys, random, subprocess

pygame.init()
clock = pygame.time.Clock()

screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Geometry Trash")

# Colors
sky_blue = (135, 206, 235)
red_color = (255, 0, 0)
black = (0, 0, 0)
grey = (50, 50, 50)
violet_color = (238, 130, 238)  # pour dessiner les obstacles en mode extreme
violet_color2 = (148, 0, 211)   # Un violet profond
green_color = (34, 139, 34)    # Un vert forêt, par exemple


font_big = pygame.font.Font(None, 74)
font_small = pygame.font.Font(None, 36)

def draw_text_fit(surface, text, font, color, rect):
    rendered = font.render(text, True, color)
    if rendered.get_width() > rect.width:
        scale_factor = (rect.width * 0.9) / rendered.get_width()
        rendered = pygame.transform.smoothscale(
            rendered,
            (int(rendered.get_width() * scale_factor), int(rendered.get_height() * scale_factor))
        )
    surface.blit(rendered, (rect.centerx - rendered.get_width() // 2,
                              rect.centery - rendered.get_height() // 2))

def upgrade_difficulty(difficulty, gravity_value):
    if difficulty == "facile":
        level = 1 if gravity_value == 0.3 else 2
    else:
        level = 3 if gravity_value == 0.3 else 4
    new_level = min(level + 1, 4)
    return ("facile", 0.3) if new_level == 1 else ("facile", 0.8) if new_level == 2 else ("difficile", 0.3) if new_level == 3 else ("difficile", 0.8)

def load_image(filename, convert_alpha=False):
    try:
        return pygame.image.load(filename).convert_alpha() if convert_alpha else pygame.image.load(filename).convert()
    except Exception as e:
        print(f"Erreur lors du chargement de {filename}: {e}")
        pygame.quit()
        sys.exit()

class Coin:
    def __init__(self, x, y):
        self.radius = 10
        self.rect = pygame.Rect(x, y, self.radius*2, self.radius*2)
    def update(self, speed):
        self.rect.x -= speed
    def draw(self, surface, cam_offset=0):
        pygame.draw.circle(surface, (255, 223, 0), (self.rect.centerx - cam_offset, self.rect.centery), self.radius)

# Chargement des images
floor_image = load_image("imagemario/patern.jpg")
cloud_image = load_image("imagemario/nuages.png", True)

player_image = load_image("imagemario/herobrine.png", True)
link_image = load_image("imagemario/link.png", True)
chicken_image = load_image("imagemario/chicken_jokey.png", True)
mecha_player_image = load_image("imagemario/mechaperso.png", True)
mecha_floor_image = load_image("imagemario/paternmecha.jpg")
mecha_background = load_image("imagemario/mechafond.png", True)
lava_image = pygame.image.load("imagemario/lavalavalava.png").convert_alpha()
link_background = load_image("imagemario/fondlink.jpg", True)  # Load the Link background
patternlink_image = load_image("imagemario/patternlink.png", True)
mario_skin_image = load_image("imagemario/mariotime.png", True)  # Mario Skin
mario_background = load_image("imagemario/fondmario.jpg", True)  # Mario Background
patternmario_image = load_image("imagemario/patternmario.png", True)  # Mario Floor Pattern



default_background = pygame.Surface((100, 100))
default_background.fill(sky_blue)
default_decor = load_image("imagemario/patern.jpg")

saved_coins = 0
current_player_image = player_image
current_background = None

purchased_skins = {"herobrine": player_image}
purchased_modules = {}

class CosmeticBankScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        global current_player_image, current_background, floor_image
        while True:
            screen.fill(sky_blue)
            title = font_big.render("Cosmétiques", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 10))
            skin_title = font_small.render("Skins", True, black)
            screen.blit(skin_title, (50, 70))
            skin_rects = {}
            skins = list(purchased_skins.items())
            for i, (name, img) in enumerate(skins):
                rect = pygame.Rect(50 + i * 120, 100, 100, 100)
                pygame.draw.rect(screen, black, rect, 2)
                scaled_img = pygame.transform.scale(img, (100, 100))
                screen.blit(scaled_img, rect.topleft)
                name_text = font_small.render(name, True, black)
                screen.blit(name_text, (rect.x, rect.bottom + 3))
                skin_rects[name] = rect
            fond_title = font_small.render("Fonds", True, black)
            screen.blit(fond_title, (50, 220))
            fond_rects = {}
            rect_std = pygame.Rect(50, 250, 100, 100)
            pygame.draw.rect(screen, black, rect_std, 2)
            scaled_std = pygame.transform.scale(default_background, (100, 100))
            screen.blit(scaled_std, rect_std.topleft)
            std_text = font_small.render("Standard", True, black)
            screen.blit(std_text, (rect_std.x, rect_std.bottom + 3))
            fond_rects["Standard"] = rect_std
            x_offset = 170
            for mod_name, data in purchased_modules.items():
                rect = pygame.Rect(x_offset, 250, 100, 100)
                pygame.draw.rect(screen, black, rect, 2)
                scaled_bg = pygame.transform.scale(data["background"], (100, 100))
                screen.blit(scaled_bg, rect.topleft)
                mod_text = font_small.render(mod_name, True, black)
                screen.blit(mod_text, (rect.x, rect.bottom + 3))
                fond_rects[mod_name] = rect
                x_offset += 120
            decor_title = font_small.render("Décors", True, black)
            screen.blit(decor_title, (50, 370))
            decor_rects = {}
            rect_std_decor = pygame.Rect(50, 400, 100, 100)
            pygame.draw.rect(screen, black, rect_std_decor, 2)
            scaled_decor = pygame.transform.scale(default_decor, (100, 100))
            screen.blit(scaled_decor, rect_std_decor.topleft)
            decor_text = font_small.render("Standard", True, black)
            screen.blit(decor_text, (rect_std_decor.x, rect_std_decor.bottom + 3))
            decor_rects["Standard"] = rect_std_decor
            x_offset = 170
            for mod_name, data in purchased_modules.items():
                rect = pygame.Rect(x_offset, 400, 100, 100)
                pygame.draw.rect(screen, black, rect, 2)
                scaled_floor = pygame.transform.scale(data["floor"], (100, 100))
                screen.blit(scaled_floor, rect.topleft)
                mod_text = font_small.render(mod_name, True, black)
                screen.blit(mod_text, (rect.x, rect.bottom + 3))
                decor_rects[mod_name] = rect
                x_offset += 120
            back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 60, 200, 50)
            pygame.draw.rect(screen, black, back_rect, 2)
            draw_text_fit(screen, "Retour", font_small, black, back_rect)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    for name, rect in skin_rects.items():
                        if rect.collidepoint(pos):
                            current_player_image = purchased_skins[name]
                    for name, rect in fond_rects.items():
                        if rect.collidepoint(pos):
                            if name == "Standard":
                                current_background = None
                            else:
                                current_background = purchased_modules[name]["background"]
                    for name, rect in decor_rects.items():
                        if rect.collidepoint(pos):
                            if name == "Standard":
                                floor_image = load_image("imagemario/patern.jpg")
                            else:
                                floor_image = purchased_modules[name]["floor"]
                    if back_rect.collidepoint(pos):
                        return
            clock.tick(30)

class ShopScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        global saved_coins, purchased_skins, purchased_modules

        # Costs for items
        cost_chicken = 5  # Chicken Jockey Skin
        cost_link_pack = 25  # Link Pack (includes Link skin, background, and floor pattern)
        cost_mecha_pack = 30  # Mecha Pack (includes Mecha skin and background)
        cost_mario_pack = 20  # Mario Pack (includes Mario skin, background, and floor pattern)

        # Rectangles for items
        chicken_rect = pygame.Rect(100, 200, 100, 100)
        link_pack_rect = pygame.Rect(250, 200, 100, 100)
        mecha_pack_rect = pygame.Rect(400, 200, 100, 100)
        mario_pack_rect = pygame.Rect(550, 200, 100, 100)
        back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 100, 200, 50)

        # Scaled images for display
        target_size = (50, 50)
        chicken_img_scaled = pygame.transform.scale(chicken_image, target_size)  # Chicken Jockey Skin
        link_pack_img_scaled = pygame.transform.scale(link_image, target_size)  # Link Skin for Link Pack
        mecha_pack_img_scaled = pygame.transform.scale(mecha_player_image, target_size)  # Mecha Skin for Mecha Pack
        mario_pack_img_scaled = pygame.transform.scale(mario_skin_image, target_size)  # Mario Skin for Mario Pack

        while True:
            # Draw shop background
            screen.fill(sky_blue)

            # Title
            title = font_big.render("Boutique", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 50))

            # Display coins
            coins_text = font_small.render("Sauvegardées: " + str(saved_coins), True, black)
            screen.blit(coins_text, (10, 10))

            # Display items
            screen.blit(chicken_img_scaled, chicken_rect.topleft)
            screen.blit(link_pack_img_scaled, link_pack_rect.topleft)
            screen.blit(mecha_pack_img_scaled, mecha_pack_rect.topleft)
            screen.blit(mario_pack_img_scaled, mario_pack_rect.topleft)

            # Display costs
            screen.blit(font_small.render(str(cost_chicken), True, black), (chicken_rect.x, chicken_rect.bottom))
            screen.blit(font_small.render(str(cost_link_pack), True, black), (link_pack_rect.x, link_pack_rect.bottom))
            screen.blit(font_small.render(str(cost_mecha_pack), True, black), (mecha_pack_rect.x, mecha_pack_rect.bottom))
            screen.blit(font_small.render(str(cost_mario_pack), True, black), (mario_pack_rect.x, mario_pack_rect.bottom))

            # Back button
            pygame.draw.rect(screen, black, back_rect, 2)
            draw_text_fit(screen, "Retour", font_small, black, back_rect)

            # Update the display
            pygame.display.flip()

            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if back_rect.collidepoint(pos):
                        return
                    # Purchase Chicken Jockey Skin
                    if chicken_rect.collidepoint(pos) and saved_coins >= cost_chicken:
                        saved_coins -= cost_chicken
                        purchased_skins["chicken"] = chicken_image
                    # Purchase Link Pack (Link skin, background, and floor pattern)
                    if link_pack_rect.collidepoint(pos) and saved_coins >= cost_link_pack:
                        saved_coins -= cost_link_pack
                        purchased_skins["link"] = link_image  # Add Link skin
                        purchased_modules["link"] = {
                            "background": link_background,  # Add Link background
                            "floor": patternlink_image     # Add Link floor pattern
                        }
                    # Purchase Mecha Pack (Mecha skin and background)
                    if mecha_pack_rect.collidepoint(pos) and saved_coins >= cost_mecha_pack:
                        saved_coins -= cost_mecha_pack
                        purchased_skins["mecha"] = mecha_player_image  # Add Mecha skin
                        purchased_modules["mecha"] = {
                            "background": mecha_background,  # Add Mecha background
                            "floor": mecha_floor_image       # Add Mecha floor pattern
                        }
                    # Purchase Mario Pack (Mario skin, background, and floor pattern)
                    if mario_pack_rect.collidepoint(pos) and saved_coins >= cost_mario_pack:
                        saved_coins -= cost_mario_pack
                        purchased_skins["mario"] = mario_skin_image  # Add Mario skin
                        purchased_modules["mario"] = {
                            "background": mario_background,  # Add Mario background
                            "floor": patternmario_image     # Add Mario floor pattern
                        }

            clock.tick(30)


class CreditsScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        while True:
            screen.fill(sky_blue)
            title = font_big.render("Crédits", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 50))
            for i, credit in enumerate(["Créateur 1 : Lion Fort", "Créateur 2 : bat2.0", "Créateur 3 : paulo"]):
                text = font_small.render(credit, True, black)
                screen.blit(text, ((screen_width - text.get_width()) // 2, 150 + i * (text.get_height() + 10)))
            back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 100, 200, 50)
            pygame.draw.rect(screen, black, back_rect, 2)
            draw_text_fit(screen, "Retour", font_small, black, back_rect)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN and back_rect.collidepoint(event.pos):
                    return
            clock.tick(30)

class Player:
    def __init__(self, x, y, size, image):
        self.size = size
        self.rect = pygame.Rect(x, y, size, size)
        self.image = pygame.transform.scale(image, (size, size))
        self.velocity_y = 0
        self.jump_count = 0
        self.jump_limit = 3
        self.dash_start_time = None
        self.dash_distance = 10 * size
        self.dash_height = 15
        self.is_dashing = False
        self.dash_start_time_anim = None
        self.dash_initial_x = self.dash_initial_y = self.dash_target_x = self.dash_target_y = None

    def handle_event(self, event, current_time):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and self.jump_count < self.jump_limit:
                self.velocity_y = -15
                self.jump_count += 1
            elif event.key == pygame.K_e and self.dash_start_time is None:
                self.dash_start_time = current_time
        if event.type == pygame.KEYUP and event.key == pygame.K_e:
            if self.dash_start_time and current_time - self.dash_start_time >= 1000:
                self.dash_initial_x, self.dash_initial_y = self.rect.x, self.rect.y
                self.dash_target_x = self.rect.x + self.dash_distance
                self.dash_target_y = max(self.rect.y - self.dash_height, 0)
                self.is_dashing = True
                self.dash_start_time_anim = current_time
            self.dash_start_time = None

    def update(self, gravity, ground_level, platforms, current_time):
        if self.is_dashing:
            dash_duration = 1000
            progress = min(1, (current_time - self.dash_start_time_anim) / dash_duration)
            self.rect.x = int(self.dash_initial_x + progress * (self.dash_target_x - self.dash_initial_x))
            self.rect.y = int(self.dash_initial_y + progress * (self.dash_target_y - self.dash_initial_y))
            if progress >= 1:
                self.is_dashing = False
        else:
            self.velocity_y += gravity
            self.rect.y += int(self.velocity_y)
            if self.rect.y >= ground_level - self.rect.height:
                self.rect.y = ground_level - self.rect.height
                self.velocity_y = 0
                self.jump_count = 0
            for platform in platforms:
                if (self.velocity_y > 0 and
                    self.rect.colliderect(platform.rect) and
                    self.rect.bottom - int(self.velocity_y) <= platform.rect.top + 5):
                    self.rect.bottom = platform.rect.top
                    self.velocity_y = 0
                    self.jump_count = 0

    def draw(self, surface, cam_offset=0):
        surface.blit(self.image, (self.rect.x - cam_offset, self.rect.y))

class Obstacle:
    def __init__(self, x, h_screen, width, h_min, h_max, shape="rectangle", ground_offset=100):
        height = random.randint(h_min, h_max)
        self.rect = pygame.Rect(x, h_screen - height - ground_offset, width, height)
        self.shape = shape
    def update(self, speed):
        self.rect.x -= speed
    def draw(self, surface, cam_offset=0, difficulty="normal"):
        dr = pygame.Rect(self.rect.x - cam_offset, self.rect.y, self.rect.width, self.rect.height)
        color = violet_color if difficulty == "extreme" else black
        if self.shape == "rectangle":
            pygame.draw.rect(surface, color, dr)
        elif self.shape == "triangle":
            pts = [(self.rect.left - cam_offset, self.rect.bottom),
                   (self.rect.right - cam_offset, self.rect.bottom),
                   (self.rect.centerx - cam_offset, self.rect.top)]
            pygame.draw.polygon(surface, color, pts)

class Platform:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
    def update(self, speed):
        self.rect.x -= speed
    def draw(self, surface, cam_offset=0, difficulty="normal"):
        dr = pygame.Rect(self.rect.x - cam_offset, self.rect.y, self.rect.width, self.rect.height)
        if difficulty == "extreme":
            pygame.draw.rect(surface, sky_blue, dr)
        else:
            pygame.draw.rect(surface, grey, dr)
            overlay = pygame.transform.scale(cloud_image, (self.rect.width, 40))
            surface.blit(overlay, (self.rect.x - cam_offset, self.rect.y - 20))

class MainMenu:
    @staticmethod
    def display(screen, clock, font_big, font_small, best_score, screen_width, screen_height):
        # Boutons persistants (en haut à droite)
        credits = pygame.Rect(screen_width - 160, 10, 140, 40)
        shop = pygame.Rect(screen_width - 160, 60, 140, 40)
        cosmetic = pygame.Rect(screen_width - 160, 110, 140, 40)

        # Boutons de sélection de zone, affichés en une ligne
        zone_y = 160
        zone_width = 150
        zone_height = 50
        spacing = 20
        x_start = (screen_width - (4 * zone_width + 3 * spacing)) // 2
        zone_tutoriel = pygame.Rect(x_start, zone_y, zone_width, zone_height)
        zone_naturel  = pygame.Rect(zone_tutoriel.right + spacing, zone_y, zone_width, zone_height)
        zone_bouillant = pygame.Rect(zone_naturel.right + spacing, zone_y, zone_width, zone_height)
        zone_dev4     = pygame.Rect(zone_bouillant.right + spacing, zone_y, zone_width, zone_height)

        # Zone sélectionnée par défaut
        selected_zone = "tutoriel"

        running = True
        while running:
            # Choix du fond en fonction de la zone sélectionnée
            if selected_zone == "tutoriel":
                bg_color = sky_blue
            elif selected_zone == "naturel":
                bg_color = red_color
            elif selected_zone == "bouillant":
                bg_color = green_color
            elif selected_zone == "dev4":
                bg_color = (200, 200, 0)  # exemple: jaune pâle
            else:
                bg_color = sky_blue
            screen.fill(bg_color)

            # Affichage du titre et du meilleur score
            title = font_big.render("Geometry Trash", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 20))
            best_text = font_small.render("Meilleur score : " + str(best_score), True, black)
            screen.blit(best_text, ((screen_width - best_text.get_width()) // 2, 80))

            # Affichage des boutons persistants
            pygame.draw.rect(screen, black, credits, 2)
            draw_text_fit(screen, "Crédits", font_small, black, credits)
            pygame.draw.rect(screen, black, shop, 2)
            draw_text_fit(screen, "Boutique", font_small, black, shop)
            pygame.draw.rect(screen, black, cosmetic, 2)
            draw_text_fit(screen, "Cosmétiques", font_small, black, cosmetic)

            # Affichage des boutons de zone
            zones = [
                (zone_tutoriel, "Tutoriel", "tutoriel"),
                (zone_naturel, "Mode Naturel", "naturel"),
                (zone_bouillant, "Bouillant", "bouillant"),
                (zone_dev4, "Zone 4", "dev4")
            ]
            for rect, label, zone_id in zones:
                pygame.draw.rect(screen, black, rect, 2)
                draw_text_fit(screen, label, font_small, black, rect)
                if selected_zone == zone_id:
                    pygame.draw.rect(screen, red_color, rect, 4)

            # Affichage des niveaux selon la zone sélectionnée
            level_area_y = 250
            level_buttons = []
            if selected_zone == "tutoriel":
                # 2x2 pour Tutoriel
                btn_width = 150
                btn_height = 60
                spacing_x = 40
                spacing_y = 20
                total_width = 2 * btn_width + spacing_x
                start_x = (screen_width - total_width) // 2
                rect1 = pygame.Rect(start_x, level_area_y, btn_width, btn_height)
                rect2 = pygame.Rect(start_x, level_area_y + btn_height + spacing_y, btn_width, btn_height)
                rect3 = pygame.Rect(start_x + btn_width + spacing_x, level_area_y, btn_width, btn_height)
                rect4 = pygame.Rect(start_x + btn_width + spacing_x, level_area_y + btn_height + spacing_y, btn_width, btn_height)
                level_buttons = [
                    (rect1, "Tut", "tut", 0.8),
                    (rect2, "Tut Lunaire", "tut_lunaire", 0.3),
                    (rect3, "Facile", "facile", 0.8),
                    (rect4, "Facile – Lunaire", "facile", 0.3)
                ]
            elif selected_zone == "naturel":
                # 2x2 pour Mode Naturel
                btn_width = 150
                btn_height = 60
                spacing_x = 40
                spacing_y = 20
                total_width = 2 * btn_width + spacing_x
                start_x = (screen_width - total_width) // 2
                rect1 = pygame.Rect(start_x, level_area_y, btn_width, btn_height)
                rect2 = pygame.Rect(start_x, level_area_y + btn_height + spacing_y, btn_width, btn_height)
                rect3 = pygame.Rect(start_x + btn_width + spacing_x, level_area_y, btn_width, btn_height)
                rect4 = pygame.Rect(start_x + btn_width + spacing_x, level_area_y + btn_height + spacing_y, btn_width, btn_height)
                level_buttons = [
                    (rect1, "Difficile", "difficile", 0.8),
                    (rect2, "Difficile – Lunaire", "difficile", 0.3),
                    (rect3, "Extreme", "extreme", 1.0),
                    (rect4, "Extreme Lunaire", "extreme", 0.6)
                ]
            elif selected_zone == "bouillant":
                # Pour Bouillant, 6 niveaux sur 2 lignes de 3 colonnes
                btn_width = 150
                btn_height = 60
                spacing_x = 20
                spacing_y = 20
                cols = 3
                total_width = cols * btn_width + (cols - 1) * spacing_x
                start_x = (screen_width - total_width) // 2
                # Première ligne : Expert I, II, III
                expert1_rect = pygame.Rect(start_x, level_area_y, btn_width, btn_height)
                expert2_rect = pygame.Rect(start_x + btn_width + spacing_x, level_area_y, btn_width, btn_height)
                expert3_rect = pygame.Rect(start_x + 2*(btn_width + spacing_x), level_area_y, btn_width, btn_height)
                # Deuxième ligne : Maniac I, II, III
                maniac1_rect = pygame.Rect(start_x, level_area_y + btn_height + spacing_y, btn_width, btn_height)
                maniac2_rect = pygame.Rect(start_x + btn_width + spacing_x, level_area_y + btn_height + spacing_y, btn_width, btn_height)
                maniac3_rect = pygame.Rect(start_x + 2*(btn_width + spacing_x), level_area_y + btn_height + spacing_y, btn_width, btn_height)
                level_buttons = [
                    (expert1_rect, "Expert I", "expert1", 1.0),
                    (expert2_rect, "Expert II", "expert2", 0.9),
                    (expert3_rect, "Expert III", "expert3", 0.3),
                    (maniac1_rect, "Maniac I", "maniac1", 1.0),
                    (maniac2_rect, "Maniac II", "maniac2", 0.9),
                    (maniac3_rect, "Maniac III", "maniac3", 0.3)
                ]
            elif selected_zone == "dev4":
                info_rect = pygame.Rect(0, level_area_y, screen_width, 50)
                pygame.draw.rect(screen, black, info_rect, 2)
                draw_text_fit(screen, "Zone en cours de développement", font_small, black, info_rect)

            # Afficher les boutons de niveau, le cas échéant
            for rect, label, diff, grav in level_buttons:
                pygame.draw.rect(screen, black, rect, 2)
                draw_text_fit(screen, label, font_small, black, rect)

            pygame.display.flip()

            # Gestion des clics sur les zones et les niveaux
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if credits.collidepoint(pos):
                        CreditsScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                    elif shop.collidepoint(pos):
                        ShopScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                    elif cosmetic.collidepoint(pos):
                        CosmeticBankScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)

                    if zone_tutoriel.collidepoint(pos):
                        selected_zone = "tutoriel"
                    elif zone_naturel.collidepoint(pos):
                        selected_zone = "naturel"
                    elif zone_bouillant.collidepoint(pos):
                        selected_zone = "bouillant"
                    elif zone_dev4.collidepoint(pos):
                        selected_zone = "dev4"

                    for rect, label, diff, grav in level_buttons:
                        if rect.collidepoint(pos):
                            return diff, grav
            clock.tick(30)



class TutorialScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height, message):
        waiting = True
        while waiting:
            screen.fill(sky_blue)
            txt = font_big.render(message, True, black)
            screen.blit(txt, ((screen_width - txt.get_width()) // 2,
                              (screen_height - txt.get_height()) // 2))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.KEYDOWN:
                    waiting = False
            clock.tick(30)

class PauseMenu:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        resume = pygame.Rect(screen_width // 2 - 210, screen_height // 2, 200, 60)
        quit_btn = pygame.Rect(screen_width // 2 + 10, screen_height // 2, 200, 60)
        pause_txt = font_big.render("Pause", True, black)
        while True:
            screen.fill(sky_blue)
            screen.blit(pause_txt, (screen_width // 2 - pause_txt.get_width() // 2, screen_height // 2 - 150))
            pygame.draw.rect(screen, black, resume, 2)
            draw_text_fit(screen, "Reprendre", font_small, black, resume)
            pygame.draw.rect(screen, black, quit_btn, 2)
            draw_text_fit(screen, "Quitter", font_small, black, quit_btn)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if resume.collidepoint(event.pos):
                        return
                    elif quit_btn.collidepoint(event.pos):
                        pygame.quit(); sys.exit()
            clock.tick(30)

class GameOverScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, score, screen_width, screen_height):
        game_over = font_big.render("Game Over", True, black)
        score_txt = font_big.render("Score: " + str(score), True, black)
        replay = pygame.Rect(screen_width // 2 - 220, screen_height // 2, 200, 50)
        quit_btn = pygame.Rect(screen_width // 2 + 20, screen_height // 2, 200, 50)
        while True:
            screen.fill(sky_blue)
            screen.blit(game_over, (screen_width // 2 - game_over.get_width() // 2, screen_height // 2 - 150))
            screen.blit(score_txt, (screen_width // 2 - score_txt.get_width() // 2, screen_height // 2 - 70))
            pygame.draw.rect(screen, black, replay, 2)
            draw_text_fit(screen, "Rejouer", font_small, black, replay)
            pygame.draw.rect(screen, black, quit_btn, 2)
            draw_text_fit(screen, "Quitter", font_small, black, quit_btn)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if replay.collidepoint(event.pos):
                        return
                    elif quit_btn.collidepoint(event.pos):
                        pygame.quit(); sys.exit()
            clock.tick(30)

class FinishScreen:

    @staticmethod
    def display(screen, clock, font_big, font_small, difficulty, gravity_value, score, screen_width, screen_height):
        level_mode = "normal" if gravity_value == 0.8 else "lunaire"
        msg = f"Bravo, vous avez fini Geometry Trash niveau {difficulty} - {level_mode}"
        score_msg = f"Score: {score}"
        button_width, button_height, margin = 200, 50, 20
        total = 3 * button_width + 2 * margin
        start_x = (screen_width - total) // 2
        btn1 = pygame.Rect(start_x, screen_height // 2, button_width, button_height)
        btn2 = pygame.Rect(start_x + button_width + margin, screen_height // 2, button_width, button_height)
        btn3 = pygame.Rect(start_x + 2 * (button_width + margin), screen_height // 2, button_width, button_height)
        while True:
            bg_color = red_color if difficulty == "extreme" else sky_blue
            screen.fill(bg_color)
            draw_text_fit(screen, msg, font_big, black, pygame.Rect(50, screen_height // 2 - 150, screen_width - 100, 100))
            draw_text_fit(screen, score_msg, font_big, black, pygame.Rect(50, screen_height // 2 - 70, screen_width - 100, 100))
            for btn, txt in zip([btn1, btn2, btn3], ["Continuer Infini", "Difficulté Supérieure", "Lancer code_jeu_cool.py"]):
                pygame.draw.rect(screen, black, btn, 2)
                draw_text_fit(screen, txt, font_small, black, btn)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if btn1.collidepoint(event.pos):
                        return 1
                    elif btn2.collidepoint(event.pos):
                        return 2
                    elif btn3.collidepoint(event.pos):
                        return 3
            clock.tick(30)

class ZoneSelectionMenu:
    @staticmethod
    def display(screen, clock, font_big, font_small, best_score, screen_width, screen_height):
        # Définition des boutons pour chaque zone
        tutorial_rect = pygame.Rect(screen_width // 2 - 100, 200, 200, 60)
        naturel_rect = pygame.Rect(screen_width // 2 - 100, 280, 200, 60)
        dev3_rect = pygame.Rect(screen_width // 2 - 100, 360, 200, 60)
        dev4_rect = pygame.Rect(screen_width // 2 - 100, 440, 200, 60)
        while True:
            screen.fill(sky_blue)
            title = font_big.render("Sélection de Zone", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 100))
            pygame.draw.rect(screen, black, tutorial_rect, 2)
            draw_text_fit(screen, "Tutoriel 1", font_small, black, tutorial_rect)
            pygame.draw.rect(screen, black, naturel_rect, 2)
            draw_text_fit(screen, "Mode Naturel", font_small, black, naturel_rect)
            pygame.draw.rect(screen, black, dev3_rect, 2)
            draw_text_fit(screen, "Zone 3 (en dev)", font_small, black, dev3_rect)
            pygame.draw.rect(screen, black, dev4_rect, 2)
            draw_text_fit(screen, "Zone 4 (en dev)", font_small, black, dev4_rect)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if tutorial_rect.collidepoint(pos):
                        return "tutoriel"
                    elif naturel_rect.collidepoint(pos):
                        return "naturel"
                    elif dev3_rect.collidepoint(pos):
                        return "dev3"
                    elif dev4_rect.collidepoint(pos):
                        return "dev4"
            clock.tick(30)

class LevelSelectionMenu:
    @staticmethod
    def display(zone, screen, clock, font_big, font_small, best_score, screen_width, screen_height):
        options = []
        if zone == "tutoriel":
            # Pour la zone tutoriel, on regroupe les niveaux faciles.
            options = [("Facile", 0.8), ("Facile - Lunaire", 0.3)]
        elif zone == "naturel":
            # Pour le mode naturel, on regroupe difficile et extrême.
            options = [("Difficile", 0.8), ("Difficile - Lunaire", 0.3), ("Extreme", 1.0), ("Extreme Lunaire", 0.6)]
        elif zone in ["dev3", "dev4"]:
            # Zones en développement
            message = "Cette zone est en cours de développement."
            while True:
                screen.fill(sky_blue)
                txt = font_big.render(message, True, black)
                screen.blit(txt, ((screen_width - txt.get_width()) // 2, screen_height // 2 - txt.get_height() // 2))
                pygame.display.flip()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit(); sys.exit()
                    if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                        return None  # Retour ou réaffichage du menu de zones
                clock.tick(30)
        # Construction des boutons pour chaque niveau selon la zone
        buttons = []
        start_y = 200
        for i, (label, grav) in enumerate(options):
            rect = pygame.Rect(screen_width // 2 - 100, start_y + i * 80, 200, 60)
            buttons.append((rect, label, grav))
        while True:
            screen.fill(sky_blue)
            title = font_big.render("Sélection de Niveau", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 100))
            for rect, label, grav in buttons:
                pygame.draw.rect(screen, black, rect, 2)
                draw_text_fit(screen, label, font_small, black, rect)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    for rect, label, grav in buttons:
                        if rect.collidepoint(pos):
                            # Pour la zone tutoriel, la difficulté sera toujours "facile"
                            if zone == "tutoriel":
                                return ("facile", grav)
                            # Pour la zone "naturel" on distingue selon le label choisi
                            elif zone == "naturel":
                                if label in ["Difficile", "Difficile - Lunaire"]:
                                    return ("difficile", grav)
                                elif label in ["Extreme", "Extreme Lunaire"]:
                                    return ("extreme", grav)
            clock.tick(30)


    def __init__(self, screen, clock, font_big, font_small, difficulty, gravity_value, player_img, screen_width, screen_height, infinite_mode=False):
        self.screen = screen
        self.clock = clock
        self.font_big, self.font_small = font_big, font_small
        self.difficulty, self.gravity_value = difficulty, gravity_value
        self.screen_width, self.screen_height = screen_width, screen_height
        self.ground_level = screen_height - 100
        self.score = 0
        self.current_speed = 10.0
        self.next_speed_threshold = 500
        self.infinite_mode = infinite_mode
        self.player_size = 50
        self.player = Player(100, self.ground_level - self.player_size, self.player_size, player_img)
        if difficulty == "extreme":
            self.player.jump_limit = 4
        else:
            self.player.jump_limit = 3

        self.obstacle_width = 50
        self.obstacle_min_height = 80
        self.obstacle_max_height = 150
        self.obstacles = [Obstacle(screen_width, screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height)]

        self.platform_min_width, self.platform_max_width, self.platform_height = 150, 300, 10
        self.platforms = [
            Platform(200, screen_height - 200, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height),
            Platform(500, screen_height - 300, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height),
            Platform(800, screen_height - 400, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height)
        ]
        self.pause_button_rect = pygame.Rect(screen_width - 100, 20, 80, 40)
        self.camera_offset = 0
        self.cheat_start_time = None
        self.cheat_coin_start_time = None
        self.coins = []
        self.coin_count = 0
        self.last_coin_spawn_offset = 0
        self.bg_offset = 0
        self.floor_offset = 0
        self.floor_scroll_speed = 0.2

        # Activation du mode tutoriel uniquement si la difficulté est "tut" ou "tut_lunaire"
        if difficulty in ["tut", "tut_lunaire"]:
            self.tutorial_mode = True
            self.target_score = 100
            self.max_obstacles = 6
        else:
            self.tutorial_mode = False
            self.target_score = None
            self.max_obstacles = None

    def draw_decorations(self):
        x_off = -(self.floor_offset % floor_image.get_width())
        y = self.ground_level
        while x_off < self.screen_width:
            self.screen.blit(floor_image, (x_off, y))
            x_off += floor_image.get_width()

def draw_background(self, dt):
    """
    Draws the background of the game based on the current difficulty and background settings.
    """
    global current_background

    if current_background is not None:
        # Scroll and draw the custom background image
        self.bg_offset = (self.bg_offset + dt * 0.05) % current_background.get_width()
        x = -self.bg_offset
        while x < self.screen_width:
            self.screen.blit(current_background, (x, 0))
            x += current_background.get_width()
    else:
        # Set solid background colors based on the difficulty
        difficulty_backgrounds = {
            "expert": violet_color2,  # Purple for "expert"
            "maniac": green_color,   # Green for "maniac"
            "magnac": green_color,   # Green for "magnac"
            "extreme": red_color     # Red for "extreme"
        }

        # Default to sky_blue if no specific difficulty color is defined
        bg_color = difficulty_backgrounds.get(self.difficulty.split("_")[0], sky_blue)
        self.screen.fill(bg_color)


    def run(self):
        global saved_coins
        running = True
        while running:
            dt = self.clock.tick(30)
            current_time = pygame.time.get_ticks()
            desired_x = 100
            target_offset = max(self.player.rect.x - desired_x, 0)
            self.camera_offset += (target_offset - self.camera_offset) * (dt / 2000)
            self.floor_offset += dt * self.floor_scroll_speed

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                self.player.handle_event(event, current_time)
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:
                        PauseMenu.display(self.screen, self.clock, self.font_big, self.font_small, self.screen_width, self.screen_height)
                    if event.key == pygame.K_8:
                        self.cheat_start_time = current_time
                    if event.key == pygame.K_a:
                        self.cheat_coin_start_time = current_time
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_8:
                        if self.cheat_start_time and (current_time - self.cheat_start_time) <= 500:
                            self.score = 3000
                            running = False
                        self.cheat_start_time = None
                    if event.key == pygame.K_a:
                        if self.cheat_coin_start_time and (current_time - self.cheat_coin_start_time) <= 500:
                            saved_coins += 200
                        self.cheat_coin_start_time = None
                if event.type == pygame.MOUSEBUTTONDOWN and self.pause_button_rect.collidepoint(event.pos):
                    PauseMenu.display(self.screen, self.clock, self.font_big, self.font_small, self.screen_width, self.screen_height)

            self.player.update(self.gravity_value, self.ground_level, self.platforms, current_time)
            for obst in self.obstacles:
                obst.update(self.current_speed)
            if (not self.obstacles or (self.obstacles[-1].rect.x + self.obstacle_width < self.camera_offset + self.screen_width)):
                if (not self.tutorial_mode) or (self.tutorial_mode and len(self.obstacles) < self.max_obstacles):
                    gap = random.randint(150, 400)
                    new_x = self.camera_offset + self.screen_width + gap
                    if self.difficulty == "extreme" and random.random() < 0.5:
                        obst = Obstacle(new_x, self.screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height)
                        new_y = random.randint(50, self.screen_height // 2)
                        obst.rect.y = new_y
                        self.obstacles.append(obst)
                    else:
                        self.obstacles.append(Obstacle(new_x, self.screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height))
            self.obstacles = [o for o in self.obstacles if (o.rect.x + self.obstacle_width > self.camera_offset)]

            if self.camera_offset - self.last_coin_spawn_offset >= 200:
                coin_y = self.ground_level - 200
                spacing = 30
                start_x = self.camera_offset + self.screen_width + 20
                for i in range(3):
                    self.coins.append(Coin(start_x + i * (20 + spacing), coin_y))
                self.last_coin_spawn_offset = self.camera_offset
            for coin in self.coins[:]:
                coin.update(self.current_speed)
                if coin.rect.right < self.camera_offset:
                    self.coins.remove(coin)
                elif self.player.rect.colliderect(coin.rect):
                    self.coin_count += 1
                    self.coins.remove(coin)

            for plat in self.platforms:
                plat.update(self.current_speed)
            if self.platforms and self.platforms[-1].rect.x < self.camera_offset + self.screen_width - 600:
                new_y = self.screen_height - random.randint(200, 500)
                self.platforms.append(Platform(self.camera_offset + self.screen_width, new_y,
                                               random.randint(self.platform_min_width, self.platform_max_width),
                                               self.platform_height))
            self.platforms = [p for p in self.platforms if (p.rect.x + p.rect.width > self.camera_offset)]

            self.score += 1
            if self.tutorial_mode:
                if self.score >= self.target_score:
                    running = False
            else:
                if not self.infinite_mode and ((self.difficulty == "extreme" and self.score >= 4500) or (self.difficulty != "extreme" and self.score >= 3000)):
                    running = False

            if self.score >= self.next_speed_threshold:
                multiplier = 1.25 if self.difficulty == "extreme" else 1.15
                self.current_speed *= multiplier
                self.next_speed_threshold += 500

            for obst in self.obstacles:
                if self.player.rect.colliderect(obst.rect):
                    running = False

            self.draw_background(dt)
            self.draw_decorations()
            for plat in self.platforms:
                plat.draw(self.screen, self.camera_offset, self.difficulty)
            for coin in self.coins:
                coin.draw(self.screen, self.camera_offset)
            for obst in self.obstacles:
                obst.draw(self.screen, self.camera_offset, self.difficulty)
            self.player.draw(self.screen, self.camera_offset)
            pygame.draw.rect(self.screen, black, self.pause_button_rect, 2)
            pause_lbl = self.font_small.render("Pause", True, black)
            self.screen.blit(pause_lbl, (self.pause_button_rect.centerx - pause_lbl.get_width() // 2,
                                          self.pause_button_rect.centery - pause_lbl.get_height() // 2))
            score_txt = self.font_small.render(str(self.score), True, black)
            coin_txt = self.font_small.render("Pièces: " + str(self.coin_count), True, black)
            self.screen.blit(score_txt, (10, 10))
            self.screen.blit(coin_txt, (10, 30))
            pygame.display.flip()
        return self.score

class Game:
    def __init__(self, screen, clock, font_big, font_small, difficulty, gravity_value, player_img, screen_width, screen_height, infinite_mode=False):
        self.screen = screen
        self.clock = clock
        self.font_big, self.font_small = font_big, font_small
        self.difficulty, self.gravity_value = difficulty, gravity_value
        self.screen_width, self.screen_height = screen_width, screen_height
        self.ground_level = screen_height - 100
        self.score = 0

        # Pour "expert*", "magnac*", "maniac2" et "expert2", la vitesse de départ est plus élevée.
        if difficulty.startswith("expert") or difficulty.startswith("magnac") or difficulty in ["maniac2", "expert2"]:
            self.current_speed = 15.0
        else:
            self.current_speed = 10.0

        self.next_speed_threshold = 500
        self.infinite_mode = infinite_mode
        self.player_size = 50
        self.player = Player(100, self.ground_level - self.player_size, self.player_size, player_img)
        if difficulty == "extreme":
            self.player.jump_limit = 4
        else:
            self.player.jump_limit = 3

        # Pour les niveaux lunaires (maniac3 et expert3), on force la gravité à 0.3
        if difficulty in ["maniac3", "expert3"]:
            self.gravity_value = 0.3

        # Obstacles
        self.obstacle_width = 50
        self.obstacle_min_height = 80
        self.obstacle_max_height = 150
        self.obstacles = [Obstacle(screen_width, screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height)]

        # Plateformes
        self.platform_min_width, self.platform_max_width, self.platform_height = 150, 300, 10
        self.platforms = [
            Platform(200, screen_height - 200, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height),
            Platform(500, screen_height - 300, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height),
            Platform(800, screen_height - 400, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height)
        ]

        self.pause_button_rect = pygame.Rect(screen_width - 100, 20, 80, 40)
        self.camera_offset = 0
        self.cheat_start_time = None
        self.cheat_coin_start_time = None
        self.coins = []
        self.coin_count = 0
        self.last_coin_spawn_offset = 0

        self.bg_offset = 0
        self.floor_offset = 0
        self.floor_scroll_speed = 0.2

        # Mode tutoriel
        if difficulty in ["tut", "tut_lunaire"]:
            self.tutorial_mode = True
            self.target_score = 100
            self.max_obstacles = 6
        else:
            self.tutorial_mode = False
            self.target_score = None
            self.max_obstacles = None

        # Système de bonus pour niveaux avancés (extreme, expert*, magnac*)
        if self.difficulty == "extreme" or self.difficulty.startswith("expert") or self.difficulty.startswith("magnac"):
            self.bonuses_active = True
        else:
            self.bonuses_active = False
        self.bonuses = []  # Chaque bonus est un dictionnaire {"rect": ..., "type": ...}
        self.last_bonus_spawn_offset = 0
        self.boost_active = False
        self.boost_end_time = 0
        self.slowdown_active = False
        self.slowdown_end_time = 0

        # Taille d'un block pour délimiter les bonus
        self.block_size = 30

        # Pour "expert2" et "maniac2", on gère le temps de contact avec la lave
        self.lava_contact_start = None

    def draw_decorations(self):
        global floor_image, lava_image
        # Dans "expert2" et "maniac2", le sol est forcé à être de la lave.
        if self.difficulty in ["expert2", "maniac2"]:
            floor = lava_image
        else:
            floor = floor_image
        x_off = -(self.floor_offset % floor.get_width())
        y = self.ground_level
        while x_off < self.screen_width:
            self.screen.blit(floor, (x_off, y))
            x_off += floor.get_width()

    def draw_background(self, dt):
        global current_background, violet_color2, green_color, sky_blue, red_color
        if current_background is not None:
            self.bg_offset = (self.bg_offset + dt * 0.05) % current_background.get_width()
            x = -self.bg_offset
            while x < self.screen_width:
                self.screen.blit(current_background, (x, 0))
                x += current_background.get_width()
        else:
            if self.difficulty.startswith("expert"):
                self.screen.fill(violet_color2)
            elif self.difficulty.startswith("maniac"):
                self.screen.fill(green_color)  # Fond vert pour les modes maniac
            elif self.difficulty.startswith("magnac"):
                self.screen.fill(green_color)
            elif self.difficulty == "extreme":
                self.screen.fill(red_color)
            else:
                self.screen.fill(sky_blue)


    def run(self):
        global saved_coins
        running = True
        while running:
            dt = self.clock.tick(30)
            current_time = pygame.time.get_ticks()
            desired_x = 100
            target_offset = max(self.player.rect.x - desired_x, 0)
            self.camera_offset += (target_offset - self.camera_offset) * (dt / 2000)
            self.floor_offset += dt * self.floor_scroll_speed

            # Gestion des événements
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                self.player.handle_event(event, current_time)
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p:
                        PauseMenu.display(self.screen, self.clock, self.font_big, self.font_small,
                                            self.screen_width, self.screen_height)
                    if event.key == pygame.K_8:
                        self.cheat_start_time = current_time
                    if event.key == pygame.K_a:
                        self.cheat_coin_start_time = current_time
                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_8:
                        if self.cheat_start_time and (current_time - self.cheat_start_time) <= 500:
                            self.score = 3000
                            running = False
                        self.cheat_start_time = None
                    if event.key == pygame.K_a:
                        if self.cheat_coin_start_time and (current_time - self.cheat_coin_start_time) <= 500:
                            saved_coins += 200
                        self.cheat_coin_start_time = None
                if event.type == pygame.MOUSEBUTTONDOWN and self.pause_button_rect.collidepoint(event.pos):
                    PauseMenu.display(self.screen, self.clock, self.font_big, self.font_small,
                                        self.screen_width, self.screen_height)

            self.player.update(self.gravity_value, self.ground_level, self.platforms, current_time)

            # Mise à jour des obstacles
            for obst in self.obstacles:
                obst.update(self.current_speed)
            if not self.obstacles or (self.obstacles[-1].rect.x + self.obstacle_width < self.camera_offset + self.screen_width):
                if (not self.tutorial_mode) or (self.tutorial_mode and len(self.obstacles) < self.max_obstacles):
                    gap = random.randint(150, 400)
                    new_x = self.camera_offset + self.screen_width + gap
                    # Pour "extreme": obstacles toujours en l’air (range classique)
                    if self.difficulty == "extreme":
                        obst = Obstacle(new_x, self.screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height)
                        new_y = random.randint(50, self.screen_height // 2)
                        obst.rect.y = new_y
                        self.obstacles.append(obst)
                    # Pour "maniac2" et "expert2": obstacles générés aléatoirement soit en l’air (range relativement haut)
                    # soit au sol (sur lave)
                    elif self.difficulty in ["maniac2", "expert2"]:
                        if random.random() < 0.5:
                            obst = Obstacle(new_x, self.screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height)
                            new_y = random.randint(50, self.screen_height // 2)
                            obst.rect.y = new_y
                            self.obstacles.append(obst)
                        else:
                            obst = Obstacle(new_x, self.screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height)
                            new_y = self.ground_level - random.randint(self.obstacle_min_height, self.obstacle_max_height)
                            obst.rect.y = new_y
                            self.obstacles.append(obst)
                    # Pour "maniac3" et "expert3": obstacles générés dans les airs mais "moins hauts"
                    # On choisit un range plus proche du sol, par exemple entre ground_level - 300 et ground_level - 150
                    elif self.difficulty in ["maniac3", "expert3"]:
                        if random.random() < 0.5:
                            obst = Obstacle(new_x, self.screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height)
                            new_y = random.randint(self.ground_level - 300, self.ground_level - 150)
                            obst.rect.y = new_y
                            self.obstacles.append(obst)
                        else:
                            obst = Obstacle(new_x, self.screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height)
                            new_y = self.ground_level - random.randint(self.obstacle_min_height, self.obstacle_max_height)
                            obst.rect.y = new_y
                            self.obstacles.append(obst)
                    else:
                        self.obstacles.append(Obstacle(new_x, self.screen_height, self.obstacle_width, self.obstacle_min_height, self.obstacle_max_height))
            self.obstacles = [o for o in self.obstacles if (o.rect.x + self.obstacle_width > self.camera_offset)]

            # Mise à jour des pièces
            if self.camera_offset - self.last_coin_spawn_offset >= 200:
                coin_y = self.ground_level - 200
                spacing = 30
                start_x = self.camera_offset + self.screen_width + 20
                for i in range(3):
                    self.coins.append(Coin(start_x + i * (20 + spacing), coin_y))
                self.last_coin_spawn_offset = self.camera_offset
            for coin in self.coins[:]:
                coin.update(self.current_speed)
                if coin.rect.right < self.camera_offset:
                    self.coins.remove(coin)
                elif self.player.rect.colliderect(coin.rect):
                    self.coin_count += 1
                    self.coins.remove(coin)

            # Mise à jour des plateformes
            for plat in self.platforms:
                plat.update(self.current_speed)
            if self.platforms and self.platforms[-1].rect.x < self.camera_offset + self.screen_width - 600:
                new_y = self.screen_height - random.randint(200, 500)
                self.platforms.append(Platform(self.camera_offset + self.screen_width, new_y,
                                               random.randint(self.platform_min_width, self.platform_max_width),
                                               self.platform_height))
            self.platforms = [p for p in self.platforms if (p.rect.x + p.rect.width > self.camera_offset)]

            # Gestion des bonus (activés dès le départ pour "expert"/"magnac", ou à partir de 2000 dans les autres)
            if self.bonuses_active and (self.difficulty.startswith("expert") or self.difficulty.startswith("magnac") or self.score >= 2000):
                if self.camera_offset - self.last_bonus_spawn_offset >= 300:
                    bonus_type = random.choice(["boost", "slowdown"])
                    bonus_x = self.camera_offset + self.screen_width + random.randint(50, 150)
                    bonus_y = random.randint(100, self.ground_level - 100)
                    bonus_rect = pygame.Rect(bonus_x, bonus_y, self.block_size, 3 * self.block_size)
                    self.bonuses.append({"rect": bonus_rect, "type": bonus_type})
                    self.last_bonus_spawn_offset = self.camera_offset
                for bonus in self.bonuses[:]:
                    bonus["rect"].x -= self.current_speed
                    if bonus["rect"].right < self.camera_offset:
                        self.bonuses.remove(bonus)
                    elif self.player.rect.colliderect(bonus["rect"]):
                        if bonus["type"] == "boost":
                            self.boost_active = True
                            self.boost_end_time = current_time + 1000
                            self.player.immunity = True
                        elif bonus["type"] == "slowdown":
                            self.slowdown_active = True
                            self.slowdown_end_time = current_time + 1000
                            self.current_speed *= 0.5
                        self.bonuses.remove(bonus)
                if self.boost_active and current_time > self.boost_end_time:
                    self.boost_active = False
                    self.player.immunity = False
                if self.slowdown_active and current_time > self.slowdown_end_time:
                    self.slowdown_active = False
                    self.current_speed *= 2

            # Vérification du contact prolongé avec la lave pour "expert2" et "maniac2"
            if self.difficulty in ["expert2", "maniac2"]:
                if self.player.rect.bottom >= self.ground_level - 5:
                    if self.lava_contact_start is None:
                        self.lava_contact_start = current_time
                    else:
                        if current_time - self.lava_contact_start > 10000:
                            running = False
                else:
                    self.lava_contact_start = None
            else:
                self.lava_contact_start = None

            # Mise à jour du score et vérification du seuil (3000 points)
            self.score += 1
            if self.tutorial_mode:
                if self.score >= self.target_score:
                    running = False
            else:
                if not self.infinite_mode and self.score >= 3000:
                    running = False
                if self.infinite_mode and self.score >= 3000:
                    running = False

            if self.score >= self.next_speed_threshold:
                multiplier = 1.25 if self.difficulty == "extreme" else 1.15
                self.current_speed *= multiplier
                self.next_speed_threshold += 500

            for obst in self.obstacles:
                if self.player.rect.colliderect(obst.rect):
                    if not getattr(self.player, "immunity", False):
                        running = False

            self.draw_background(dt)
            self.draw_decorations()
            for plat in self.platforms:
                plat.draw(self.screen, self.camera_offset, self.difficulty)
            for coin in self.coins:
                coin.draw(self.screen, self.camera_offset)
            for obst in self.obstacles:
                obst.draw(self.screen, self.camera_offset, self.difficulty)
            for bonus in self.bonuses:
                pygame.draw.rect(self.screen, black, bonus["rect"])
            self.player.draw(self.screen, self.camera_offset)
            pygame.draw.rect(self.screen, black, self.pause_button_rect, 2)
            pause_lbl = self.font_small.render("Pause", True, black)
            self.screen.blit(pause_lbl, (self.pause_button_rect.centerx - pause_lbl.get_width() // 2,
                                          self.pause_button_rect.centery - pause_lbl.get_height() // 2))
            score_txt = self.font_small.render(str(self.score), True, black)
            coin_txt = self.font_small.render("Pièces: " + str(self.coin_count), True, black)
            self.screen.blit(score_txt, (10, 10))
            self.screen.blit(coin_txt, (10, 30))
            pygame.display.flip()

        if self.infinite_mode:
            self.score = 3000
            bonus_map = {
                "tut": 5,
                "tut_lunaire": 5,
                "facile": 50,
                "difficile": 200,
                "extreme": 500
            }
            bonus = bonus_map.get(self.difficulty, 1000)
            saved_coins += bonus

        return self.score





def main():
    global saved_coins, current_player_image  # Déclaration des variables globales en début de fonction
    best_score = 0
    while True:
        # Appel au menu d'accueil intégré
        # Ce menu doit afficher en bas les 4 zones et organiser les niveaux comme demandé.
        # Pour la zone Tutoriel, il devra renvoyer ("tut", 0.8) ou ("tut_lunaire", 0.3)
        # Pour la zone Mode Naturel, il renverra ("difficile", grav) ou ("extreme", grav) selon le bouton.
        difficulty, grav = MainMenu.display(screen, clock, font_big, font_small, best_score, screen_width, screen_height)

        # Création d'une partie
        game = Game(screen, clock, font_big, font_small,
                    difficulty, grav, current_player_image,
                    screen_width, screen_height, infinite_mode=False)

        # Si c'est un niveau tutoriel, on configure le mode spécial :
        if difficulty in ["tut", "tut_lunaire"]:
            game.tutorial_mode = True         # Flag spécial à exploiter dans Game.run() pour limiter la génération d'obstacles
            game.target_score = 100           # Score cible fixé à 100 pour ce niveau tutoriel
            game.max_obstacles = 6            # Limite d'obstacles dans la partie tutoriel
            # Affichage d'un écran d'instructions avant le début
            TutorialScreen.display(screen, clock, font_big, font_small, screen_width, screen_height,
                                     "TUTORIEL: Appuie sur E pour dash, ESPACE pour sauter !")

        score = game.run()

        if score > best_score:
            best_score = score

        saved_coins += game.coin_count

        # Pour les niveaux tutoriel, le seuil de fin sera 100 (sinon 4500 pour extreme, 3000 pour les autres)
        if difficulty in ["tut", "tut_lunaire"]:
            threshold = 100
        else:
            threshold = 4500 if difficulty == "extreme" else 3000

        if score >= threshold:
            opt = FinishScreen.display(screen, clock, font_big, font_small,
                                         difficulty, grav, score, screen_width, screen_height)
            if opt == 1:
                # Mode infini
                game = Game(screen, clock, font_big, font_small,
                            difficulty, grav, current_player_image,
                            screen_width, screen_height, infinite_mode=True)
                if difficulty in ["tut", "tut_lunaire"]:
                    game.tutorial_mode = True
                    game.target_score = 100
                    game.max_obstacles = 6
                score = game.run()
                if score > best_score:
                    best_score = score
            elif opt == 2:
                # Augmenter la difficulté
                difficulty, grav = upgrade_difficulty(difficulty, grav)
                game = Game(screen, clock, font_big, font_small,
                            difficulty, grav, current_player_image,
                            screen_width, screen_height, infinite_mode=False)
                score = game.run()
                if score > best_score:
                    best_score = score
            elif opt == 3:
                subprocess.Popen(["python", "code_jeu_cool.py"])
                pygame.quit()
                sys.exit()
        else:
            GameOverScreen.display(screen, clock, font_big, font_small,
                                   score, screen_width, screen_height)


if __name__ == "__main__":
    main()
