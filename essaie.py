import os
import json
active_capability = "Dash"  # Par défaut

# Nom du fichier de sauvegarde
SAVE_FILE = "save_data.json"



def load_save_data():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r") as f:
                data = json.load(f)
            if "mysterious_unlocked" not in data:
                data["mysterious_unlocked"] = False
            return data
        except Exception as e:
            print("Erreur lors du chargement du fichier de sauvegarde:", e)
    return {
        "coins": 0,
        "purchased_skins": {"herobrine": "herobrine"},
        "purchased_modules": {},
        "mysterious_unlocked": False
    }

def save_save_data(data):
    try:
        data_to_save = {
            "coins": data.get("coins", 0),
            "purchased_skins": {k: k for k in data.get("purchased_skins", {}).keys()},
            "purchased_modules": {k: k for k in data.get("purchased_modules", {}).keys()}
        }
        with open(SAVE_FILE, "w") as f:
            json.dump(data_to_save, f, indent=4)
    except Exception as e:
        print("Erreur lors de la sauvegarde:", e)


# Charger les données de sauvegarde dès le démarrage du jeu
save_data = load_save_data()
saved_coins = save_data.get("coins", 0)
purchased_skins = save_data.get("purchased_skins", {})
purchased_modules = save_data.get("purchased_modules", {})
mysterious_unlocked = save_data.get("mysterious_unlocked", False)


# Test pour vérifier le contenu
print("Pièces sauvegardées :", saved_coins)
print("Skins achetés :", purchased_skins)
print("Modules achetés :", purchased_modules)

import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = 'hide'
import pygame, sys, random, subprocess
pygame.init()
clock = pygame.time.Clock()

screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Geometry Trash")

# Définition des couleurs, fonts, etc.
sky_blue = (135, 206, 235)
red_color = (255, 0, 0)
black = (0, 0, 0)
grey = (50, 50, 50)
violet_color = (238, 130, 238)
violet_color2 = (148, 0, 211)
green_color = (34, 139, 34)
yellow_color = (255, 128, 0)
current_coin_pack = "base"  # Valeur par défaut pour l'apparence des pièces
current_obstacle_pack = "base"
font_big = pygame.font.Font(None, 74)
font_small = pygame.font.Font(None, 36)
active_capability = "Dash"  # Par défaut, on commence avec le dash classique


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
        if convert_alpha:
            return pygame.image.load(filename).convert_alpha()
        else:
            return pygame.image.load(filename).convert()
    except Exception as e:
        print(f"Erreur lors du chargement de {filename}: {e}")
        pygame.quit()
        sys.exit()

# Nouveaux dictionnaires pour les images de pièces et d'obstacles en fonction du pack
coin_images = {
    "base": load_image("imagemario/emeraude.png", True),
    "mario": load_image("imagemario/piecesmario.png", True),
    "mecha": load_image("imagemario/box.png", True),
    "sonic": load_image("imagemario/piecessonic.png", True),
    "kirby": load_image("imagemario/starkirby.png", True),
    "miku": load_image("imagemario/bonne_note.png", True),
    "zelda": load_image("imagemario/rubis.png", True),
    "link": load_image("imagemario/rubis.png", True)
}

obstacle_images = {
    "base": load_image("imagemario/zombie.png", True),
    "mario": load_image("imagemario/fleur.png", True),
    "mecha": load_image("imagemario/mechaobstacle.png", True),
    "sonic": load_image("imagemario/Spikes-PNG-Clipart.png", True),
    "kirby": load_image("imagemario/ennemikirby.png", True),
    "miku": load_image("imagemario/Wrong-note.png", True),
    "zelda": load_image("imagemario/chateauganon.png", True),
    "link": load_image("imagemario/chateauganon.png", True)
}




def resource_path(relative_path):
    try:
        # PyInstaller crée un dossier temporaire et y extrait les ressources.
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Exemple d'utilisation :
image_path = resource_path("imagemario/emeraude.png")


def get_coin_image():
    global current_coin_pack
    return coin_images.get(current_coin_pack, coin_images["base"])

def get_obstacle_image():
    global current_obstacle_pack
    if current_obstacle_pack in ["herobrine", "steve", "chicken"]:
         pack = "base"
    elif current_obstacle_pack in ["zelda", "link"]:
         pack = "zelda"
    else:
         pack = current_obstacle_pack
    return obstacle_images.get(pack, obstacle_images["base"])





class Coin:
    # Le délai de disparition de la pièce après collecte.
    # Vous pouvez envisager d'augmenter ce délai (par exemple, à 500 ms)
    COLLECTION_DELAY = 100  # (peut être passé à 500 pour améliorer le feedback visuel)

    def __init__(self, x, y, value=1):
        self.radius = 10
        self.value = value
        self.rect = pygame.Rect(x, y, self.radius * 2, self.radius * 2)
        self.collected = False
        self.collection_time = None

    def update(self, speed, current_time):
        # Déplacement de la pièce vers la gauche.
        self.rect.x -= speed

        # Si la pièce a été collectée et que le délai est dépassé, retour True pour la suppression.
        if self.collected and (current_time - self.collection_time > Coin.COLLECTION_DELAY):
            return True
        return False

    def check_collision(self, player_rect, current_time):
        # Si le joueur touche la pièce et celle-ci n'a pas encore été collectée…
        if not self.collected and player_rect.colliderect(self.rect):
            self.collected = True
            self.collection_time = current_time
            return self.value
        return 0

    def draw(self, surface, cam_offset=0):
        # On récupère l'image correspondant aux pièces via une fonction globale.
        img = get_coin_image()
        scaled_img = pygame.transform.scale(img, (self.rect.width, self.rect.height))
        surface.blit(scaled_img, (self.rect.x - cam_offset, self.rect.y))


class Obstacle:
    def __init__(self, x, h_screen, width, h_min, h_max, shape="rectangle", ground_offset=100):
        height = random.randint(h_min, h_max)
        self.rect = pygame.Rect(x, h_screen - height - ground_offset, width, height)
        self.shape = shape
    def update(self, speed):
        self.rect.x -= speed
    def draw(self, surface, cam_offset=0, difficulty="normal"):
        # Affiche l'image d'obstacle adaptée au pack sélectionné
        img = get_obstacle_image()
        scaled_img = pygame.transform.scale(img, (self.rect.width, self.rect.height))
        surface.blit(scaled_img, (self.rect.x - cam_offset, self.rect.y))

# Chargement des images utilisées dans le jeu
floor_image = load_image("imagemario/patern.jpg")
cloud_image = load_image("imagemario/nuages.png", True)
player_image = load_image("imagemario/herobrine.png", True)
link_image = load_image("imagemario/link.png", True)
chicken_image = load_image("imagemario/chicken_jokey.png", True)
mecha_player_image = load_image("imagemario/mechaperso.png", True)
mecha_floor_image = load_image("imagemario/paternmecha.jpg")
mecha_background = load_image("imagemario/mechafond.png", True)
lava_image = pygame.image.load("imagemario/lavalavalava.png").convert_alpha()
link_background = load_image("imagemario/fondlink.jpg", True)
patternlink_image = load_image("imagemario/patternlink.png", True)
mario_skin_image = load_image("imagemario/mariotime.png", True)
mario_background = load_image("imagemario/fondmario.jpg", True)
patternmario_image = load_image("imagemario/patternmario.png", True)
sonic_skin_image = load_image("imagemario/sonic.png", True)
sonic_background = load_image("imagemario/fondsonic.png", True)
sonic_floor_image = load_image("imagemario/solsonic.png", True)
zelda_skin_image = load_image("imagemario/zelda.png", True)
zelda_background = load_image("imagemario/fondzelda.jpg", True)
zelda_floor_image = load_image("imagemario/patternzelda.png", True)
miku_skin_image = load_image("imagemario/miku.png", True)
kirby_skin_image = load_image("imagemario/kirby.png", True)
miku_background = load_image("imagemario/miku_fond.jpg", True)
kirby_background = load_image("imagemario/kirby_fond.png", True)
miku_floor_image = load_image("imagemario/miku_sol.jpg", True)
kirby_floor_image = load_image("imagemario/kirby_pattern.jpg", True)
game_over_image = pygame.image.load("imagemario/game_over.gif").convert_alpha()
you_win_image   = pygame.image.load("imagemario/you_win.gif").convert_alpha()


current_skin = "herobrine"
pygame.mixer.init()
pygame.mixer.music.set_volume(1.0)
print("Chargement de la musique du Main Menu")
pygame.mixer.music.load("son_&_music/Mainmenu.mp3")
pygame.mixer.music.play(-1)
print("Musique du Main Menu joue !")

# --- Constantes utiles ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 30

# Autres seuils
CHEAT_THRESHOLD_MS = 500
LAVA_CONTACT_THRESHOLD_MS = 10000
SPEED_THRESHOLD_INCREMENT = 500

# Pour les obstacles (à ajouter)
OBSTACLE_GAP_MIN = 150          # Écart minimal entre obstacles
OBSTACLE_GAP_MAX = 400          # Écart maximal entre obstacles

# Couleurs
BLACK = (0, 0, 0)
SKY_BLUE = (135, 206, 235)
VIOLET_COLOR2 = (148, 0, 211)
GREEN_COLOR = (34, 139, 34)
RED_COLOR = (255, 0, 0)
YELLOW_COLOR = (255,128,0)

# Paramètres par défaut
default_background = pygame.Surface((100, 100))
default_background.fill(sky_blue)
default_decor = load_image("imagemario/patern.jpg")

current_player_image = player_image
current_background = None
# Pour la sauvegarde, on stocke uniquement l'identifiant du skin.
save_data["purchased_skins"] = purchased_skins
save_data["purchased_modules"] = purchased_modules
SAVE_FILE = "save_data.json"
save_data = load_save_data()


# Dictionnaire de correspondance pour reconstruire les skins
steve_skin_image = load_image("imagemario/steve.png", True)

skin_images = {
    "herobrine": player_image,
    "chicken": chicken_image,
    "link": link_image,
    "mecha": mecha_player_image,
    "mario": mario_skin_image,
    "sonic": sonic_skin_image,
    "zelda": zelda_skin_image,
    "steve": steve_skin_image,
    "miku": miku_skin_image,
    "kirby": kirby_skin_image
}
module_backgrounds = {
    "zelda": zelda_background,
    "link": link_background,
    "mecha": mecha_background,
    "mario": mario_background,
    "sonic": sonic_background,
    "miku": miku_background,
    "kirby": kirby_background
}
module_floors = {
    "zelda": zelda_floor_image,
    "link": patternlink_image,
    "mecha": mecha_floor_image,
    "mario": patternmario_image,
    "sonic": sonic_floor_image,
    "miku": miku_floor_image,
    "kirby": kirby_floor_image
}


current_player_image = pygame.image.load("imagemario/herobrine.png").convert_alpha()

def play_main_menu_music():
    # Arrêter éventuellement la musique en cours
    pygame.mixer.music.stop()
    try:
        # Charger la musique du Main Menu
        pygame.mixer.music.load("son_&_music/Mainmenu.mp3")
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play(-1)  # Jouer en boucle
    except Exception as e:
        print("Erreur lors du chargement de la musique du Main Menu :", e)

class CosmeticBankScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        global current_player_image, current_skin, current_background, floor_image
        global purchased_skins, purchased_modules, skin_images, module_backgrounds, module_floors
        global default_background, default_decor, player_image, sky_blue, black, FPS, mysterious_unlocked, active_capability

        # S'assurer que le skin par défaut "herobrine" soit présent
        if "herobrine" not in purchased_skins:
            purchased_skins["herobrine"] = "herobrine"

        mode = "skins"  # mode d'affichage par défaut

        # Boutons du menu
        skins_button_rect  = pygame.Rect(50, 70, 150, 40)
        fonds_button_rect  = pygame.Rect(220, 70, 150, 40)
        decors_button_rect = pygame.Rect(390, 70, 150, 40)
        capa_button_rect   = pygame.Rect(560, 70, 150, 40) if mysterious_unlocked else None

        # Paramètres de mise en page
        content_start_y = 130
        margin_left = 50
        spacing_x = 120
        item_width = 100
        item_height = 100
        row_spacing = 140

        while True:
            screen.fill(sky_blue)
            # Affichage du titre
            title = font_big.render("Cosmétiques", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 10))

            # Boutons de navigation
            if mode == "skins":
                pygame.draw.rect(screen, (200, 200, 200), skins_button_rect)
            else:
                pygame.draw.rect(screen, black, skins_button_rect, 2)
            CosmeticBankScreen.draw_text_fit(screen, "Skins", font_small, black, skins_button_rect)

            if mode == "fonds":
                pygame.draw.rect(screen, (200, 200, 200), fonds_button_rect)
            else:
                pygame.draw.rect(screen, black, fonds_button_rect, 2)
            CosmeticBankScreen.draw_text_fit(screen, "Fonds", font_small, black, fonds_button_rect)

            if mode == "decors":
                pygame.draw.rect(screen, (200, 200, 200), decors_button_rect)
            else:
                pygame.draw.rect(screen, black, decors_button_rect, 2)
            CosmeticBankScreen.draw_text_fit(screen, "Décors", font_small, black, decors_button_rect)

            if capa_button_rect is not None:
                if mode == "capa":
                    pygame.draw.rect(screen, (200, 200, 200), capa_button_rect)
                else:
                    pygame.draw.rect(screen, black, capa_button_rect, 2)
                CosmeticBankScreen.draw_text_fit(screen, "Capa", font_small, black, capa_button_rect)

            # Dictionnaires pour mémoriser les zones cliquables
            skin_rects = {}
            fond_rects = {}
            decor_rects = {}
            capa_rects = {}

            # Mode Skins
            if mode == "skins":
                max_in_row = (screen_width - margin_left) // spacing_x
                for i, (name, _) in enumerate(purchased_skins.items()):
                    col = i % max_in_row
                    row = i // max_in_row
                    x = margin_left + col * spacing_x
                    y = content_start_y + row * row_spacing
                    rect = pygame.Rect(x, y, item_width, item_height)
                    pygame.draw.rect(screen, black, rect, 2)
                    img = skin_images.get(name, player_image)
                    scaled_img = pygame.transform.scale(img, (item_width, item_height))
                    screen.blit(scaled_img, rect.topleft)
                    text = font_small.render(name, True, black)
                    screen.blit(text, (rect.x, rect.bottom + 3))
                    skin_rects[name] = rect

            # Mode Fonds
            elif mode == "fonds":
                fond_items = [("Standard", default_background)] + [
                    (mod_name, module_backgrounds.get(mod_name, default_background))
                    for mod_name in purchased_modules.keys()
                ]
                max_in_row = (screen_width - margin_left) // spacing_x
                for i, (name, bg_image) in enumerate(fond_items):
                    col = i % max_in_row
                    row = i // max_in_row
                    x = margin_left + col * spacing_x
                    y = content_start_y + row * row_spacing
                    rect = pygame.Rect(x, y, item_width, item_height)
                    pygame.draw.rect(screen, black, rect, 2)
                    scaled_bg = pygame.transform.scale(bg_image, (item_width, item_height))
                    screen.blit(scaled_bg, rect.topleft)
                    label = "Standard" if name == "Standard" else name
                    text_std = font_small.render(label, True, black)
                    screen.blit(text_std, (rect.x, rect.bottom + 3))
                    fond_rects[name] = rect

            # Mode Décors
            elif mode == "decors":
                decor_items = [("Standard", default_decor)] + [
                    (mod_name, module_floors.get(mod_name, default_decor))
                    for mod_name in purchased_modules.keys()
                ]
                max_in_row = (screen_width - margin_left) // spacing_x
                for i, (name, decor_image) in enumerate(decor_items):
                    col = i % max_in_row
                    row = i // max_in_row
                    x = margin_left + col * spacing_x
                    y = content_start_y + row * row_spacing
                    rect = pygame.Rect(x, y, item_width, item_height)
                    pygame.draw.rect(screen, black, rect, 2)
                    scaled_d = pygame.transform.scale(decor_image, (item_width, item_height))
                    screen.blit(scaled_d, rect.topleft)
                    label = "Standard" if name == "Standard" else name
                    text = font_small.render(label, True, black)
                    screen.blit(text, (rect.x, rect.bottom + 3))
                    decor_rects[name] = rect

            # Mode Capa
            elif mode == "capa":
                compartments = []
                # Toujours inclure Dash
                compartments.append(("Dash", skin_images.get("herobrine", player_image)))
                # Si le bloc mystérieux est débloqué, l'ajouter
                if mysterious_unlocked:
                    compartments.append(("Mystère", load_image("imagemario/question_mark.png", True)))
                if "mecha" in purchased_skins:
                    compartments.append(("Mécha", skin_images.get("mecha", mecha_player_image)))
                if "kirby" in purchased_skins:
                    compartments.append(("Kirby", skin_images.get("kirby", player_image)))
                if "mario" in purchased_skins:
                    compartments.append(("Mario", skin_images.get("mario", player_image)))
                if "sonic" in purchased_skins:
                    compartments.append(("Sonic", skin_images.get("sonic", player_image)))
                if "link" in purchased_skins:
                    compartments.append(("Link", skin_images.get("link", player_image)))
                if "zelda" in purchased_skins:
                    compartments.append(("Zelda", skin_images.get("zelda", player_image)))
                if "miku" in purchased_skins:
                    compartments.append(("Miku", skin_images.get("miku", player_image)))
                if "chicken" in purchased_skins:
                    compartments.append(("Chicken", skin_images.get("chicken", player_image)))
                if "steve" in purchased_skins:
                    compartments.append(("Steve", skin_images.get("steve", player_image)))

                max_in_row = (screen_width - margin_left) // spacing_x
                for i, (label, img) in enumerate(compartments):
                    row = i // max_in_row
                    col = i % max_in_row
                    x = margin_left + col * spacing_x
                    y = content_start_y + row * row_spacing
                    rect = pygame.Rect(x, y, item_width, item_height)
                    pygame.draw.rect(screen, black, rect, 2)
                    scaled_img = pygame.transform.scale(img, (item_width, item_height))
                    screen.blit(scaled_img, rect.topleft)
                    text_label = font_small.render(label, True, black)
                    screen.blit(text_label, (rect.x, rect.bottom + 3))
                    capa_rects[label] = rect

            # Bouton Retour
            back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 60, 200, 50)
            pygame.draw.rect(screen, black, back_rect, 2)
            CosmeticBankScreen.draw_text_fit(screen, "Retour", font_small, black, back_rect)
            pygame.display.flip()

            # Gestion des événements
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if skins_button_rect.collidepoint(pos):
                        mode = "skins"
                    elif fonds_button_rect.collidepoint(pos):
                        mode = "fonds"
                    elif decors_button_rect.collidepoint(pos):
                        mode = "decors"
                    elif capa_button_rect is not None and capa_button_rect.collidepoint(pos):
                        mode = "capa"
                    if back_rect.collidepoint(pos):
                        return
                    if mode == "skins":
                        for name, rect in skin_rects.items():
                            if rect.collidepoint(pos):
                                current_player_image = skin_images.get(name, player_image)
                                # Mettez à jour également l'apparence des pièces et obstacles :
                                global current_coin_pack, current_obstacle_pack
                                current_coin_pack = name
                                current_obstacle_pack = name
                                purchased_skins[name] = name

                    elif mode == "fonds":
                        for name, rect in fond_rects.items():
                            if rect.collidepoint(pos):
                                current_background = None if name == "Standard" else module_backgrounds.get(name, default_background)
                    elif mode == "decors":
                        for name, rect in decor_rects.items():
                            if rect.collidepoint(pos):
                                floor_image = default_decor if name == "Standard" else module_floors.get(name, default_decor)
                    elif mode == "capa":
                        for label, rect in capa_rects.items():
                            if rect.collidepoint(pos):
                                # Si le bloc "Mystère" est cliqué, on affiche ses infos
                                if label == "Mystère":
                                    MysteryInfoScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                                else:
                                    active_capability = label
                                    print(f"Capacité active sélectionnée : {active_capability}")
            clock.tick(FPS)

    @staticmethod
    def draw_text_fit(surface, text, font, color, rect):
        rendered = font.render(text, True, color)
        if rendered.get_width() > rect.width:
            scale_factor = (rect.width * 0.9) / rendered.get_width()
            rendered = pygame.transform.smoothscale(rendered,
                                                    (int(rendered.get_width() * scale_factor),
                                                     int(rendered.get_height() * scale_factor)))
        surface.blit(rendered,
                     (rect.centerx - rendered.get_width() // 2,
                      rect.centery - rendered.get_height() // 2))




# Assurez-vous d'avoir déclaré au préalable, par exemple en haut du fichier :
# mysterious_unlocked = False

# Assurez-vous qu'en début de fichier, vous avez bien initialisé :
# mysterious_unlocked = False

class ShopScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        global saved_coins, purchased_skins, purchased_modules, mysterious_unlocked
        # S'assurer que le skin par défaut "herobrine" est présent.
        if "herobrine" not in purchased_skins:
            purchased_skins["herobrine"] = "herobrine"

        # Définir les coûts des offres
        cost_chicken    = 5      # Skin Chicken Jockey
        cost_link_pack  = 30     # Link Pack (skin Link + module associé)
        cost_mecha_pack = 15     # Mecha Pack
        cost_mario_pack = 30     # Mario Pack
        cost_sonic_pack = 30     # Sonic Pack
        cost_zelda_pack = 20     # Zelda Pack
        cost_steve      = 5     # Skin Steve
        cost_miku       = 25     # Pack Miku
        cost_kirby      = 30     # Pack Kirby
        cost_mysterious = 0    # Offre mystérieuse : débloque le compartiment "Capa"

        # Définir les zones rectangulaires pour les offres
        chicken_rect      = pygame.Rect(100, 200, 100, 100)
        link_rect         = pygame.Rect(250, 200, 100, 100)
        mecha_rect        = pygame.Rect(400, 200, 100, 100)
        mario_rect        = pygame.Rect(550, 200, 100, 100)
        sonic_rect        = pygame.Rect(700, 200, 100, 100)
        zelda_rect        = pygame.Rect(100, 350, 100, 100)
        steve_rect        = pygame.Rect(250, 350, 100, 100)
        miku_rect         = pygame.Rect(400, 350, 100, 100)
        kirby_rect        = pygame.Rect(550, 350, 100, 100)
        mysterious_rect   = pygame.Rect(700, 350, 100, 100)

        # Bouton de Retour
        back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 100, 200, 50)
        target_size = (50, 50)

        # Exemple : image spécifique pour le skin Chicken Jockey
        new_chicken_image = load_image("imagemario/AMCM_Steve.png", True)

        # Création du dictionnaire d'offres (offres non déjà achetées)
        offers = {}
        if "chicken" not in purchased_skins:
            offers["chicken"] = {
                "cost": cost_chicken,
                "rect": chicken_rect,
                "image": pygame.transform.scale(new_chicken_image, target_size)
            }
        if "link" not in purchased_skins:
            offers["link"] = {
                "cost": cost_link_pack,
                "rect": link_rect,
                "image": pygame.transform.scale(link_image, target_size)
            }
        if "mecha" not in purchased_skins:
            offers["mecha"] = {
                "cost": cost_mecha_pack,
                "rect": mecha_rect,
                "image": pygame.transform.scale(mecha_player_image, target_size)
            }
        if "mario" not in purchased_skins:
            offers["mario"] = {
                "cost": cost_mario_pack,
                "rect": mario_rect,
                "image": pygame.transform.scale(mario_skin_image, target_size)
            }
        if "sonic" not in purchased_skins:
            offers["sonic"] = {
                "cost": cost_sonic_pack,
                "rect": sonic_rect,
                "image": pygame.transform.scale(sonic_skin_image, target_size)
            }
        if "zelda" not in purchased_skins:
            offers["zelda"] = {
                "cost": cost_zelda_pack,
                "rect": zelda_rect,
                "image": pygame.transform.scale(zelda_skin_image, target_size)
            }
        if "steve" not in purchased_skins:
            offers["steve"] = {
                "cost": cost_steve,
                "rect": steve_rect,
                "image": pygame.transform.scale(steve_skin_image, target_size)
            }
        if "miku" not in purchased_skins:
            offers["miku"] = {
                "cost": cost_miku,
                "rect": miku_rect,
                "image": pygame.transform.scale(miku_skin_image, target_size)
            }
        if "kirby" not in purchased_skins:
            offers["kirby"] = {
                "cost": cost_kirby,
                "rect": kirby_rect,
                "image": pygame.transform.scale(kirby_skin_image, target_size)
            }
        # Ajout de l'offre mystérieuse, uniquement si le joueur a déjà acheté au moins un skin en plus d'herobrine
        if len(purchased_skins) > 1 and not mysterious_unlocked:
            mysterious_image = load_image("imagemario/question_mark.png", True)
            offers["mysterious"] = {
                "cost": cost_mysterious,
                "rect": mysterious_rect,
                "image": pygame.transform.scale(mysterious_image, target_size)
            }

        while True:
            screen.fill(sky_blue)
            title = font_big.render("Boutique", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 50))
            coins_text = font_small.render("Sauvegardées: " + str(saved_coins), True, black)
            screen.blit(coins_text, (10, 10))

            # Affichage des offres
            for key, offer in offers.items():
                screen.blit(offer["image"], offer["rect"].topleft)
                cost_text = font_small.render(str(offer["cost"]), True, black)
                screen.blit(cost_text, (offer["rect"].x, offer["rect"].bottom))

            pygame.draw.rect(screen, black, back_rect, 2)
            draw_text_fit(screen, "Retour", font_small, black, back_rect)
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if back_rect.collidepoint(pos):
                        return
                    for key, offer in list(offers.items()):
                        if offer["rect"].collidepoint(pos):
                            if saved_coins >= offer["cost"]:
                                saved_coins -= offer["cost"]
                                if key == "chicken":
                                    purchased_skins["chicken"] = "chicken"
                                elif key == "link":
                                    purchased_skins["link"] = "link"
                                    purchased_modules["link"] = "link"
                                elif key == "mecha":
                                    purchased_skins["mecha"] = "mecha"
                                    purchased_modules["mecha"] = "mecha"
                                elif key == "mario":
                                    purchased_skins["mario"] = "mario"
                                    purchased_modules["mario"] = "mario"
                                elif key == "sonic":
                                    purchased_skins["sonic"] = "sonic"
                                    purchased_modules["sonic"] = "sonic"
                                elif key == "zelda":
                                    purchased_skins["zelda"] = "zelda"
                                    purchased_modules["zelda"] = "zelda"
                                elif key == "steve":
                                    purchased_skins["steve"] = "steve"
                                elif key == "miku":
                                    purchased_skins["miku"] = "miku"
                                    purchased_modules["miku"] = "miku"
                                elif key == "kirby":
                                    purchased_skins["kirby"] = "kirby"
                                    purchased_modules["kirby"] = "kirby"
                                elif key == "mysterious":
                                    mysterious_unlocked = True
                                    print("Offre 'mysterious' achetée : le compartiment 'Capa' est débloqué.")
                                del offers[key]
                            else:
                                print("Pas assez de pièces!")
            clock.tick(FPS)



class GameLibrary:
    def __init__(self, x, y, width, height, font):
        self.rect = pygame.Rect(x, y, width, height)
        self.font = font
        self.margin = 10
        self.title_height = 30

        # Boutons de la colonne 1 : versions de Geometry Trash
        col1_buttons = [
            {"label": "Version Bug", "script": "version_bugge.py"},
            {"label": "Version 1.1", "script": "module2.py"},
            {"label": "Version 1.1", "script": "verionalpha1.py"},
            {"label": "Version 1.3", "script": "guliguligumwatalingangou.py"}
        ]
        # Boutons de la colonne 2 : versions de Mario
        col2_buttons = [
            {"label": "MARIO 1.0", "script": "module1.py"},
            {"label": "MARIO 1.1", "script": "module3.py"},
            {"label": "MARIO BROS", "script": "module1_1.py"}
        ]
        self.buttons = [{"col": 1, **btn} for btn in col1_buttons] + \
                       [{"col": 2, **btn} for btn in col2_buttons]
        self.cols = 2
        self.col_width = (width - (self.margin * (self.cols + 1))) // self.cols
        self.button_height = 50
        self.buttons_rect = []
        for col in range(1, self.cols + 1):
            col_buttons = [btn for btn in self.buttons if btn["col"] == col]
            for i, btn in enumerate(col_buttons):
                bx = x + self.margin + (col - 1) * (self.col_width + self.margin)
                by = y + self.title_height + self.margin + i * (self.button_height + self.margin)
                btn_rect = pygame.Rect(bx, by, self.col_width, self.button_height)
                self.buttons_rect.append({
                    "rect": btn_rect,
                    "label": btn["label"],
                    "script": btn["script"]
                })

    def draw(self, screen):
        pygame.draw.rect(screen, (220, 220, 220), self.rect)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 2)
        title_surface = self.font.render("Bibliothèque des jeux", True, (0, 0, 0))
        screen.blit(title_surface, (self.rect.x + self.margin, self.rect.y + self.margin))
        for btn in self.buttons_rect:
            rect = btn["rect"]
            pygame.draw.rect(screen, (180, 180, 180), rect)
            pygame.draw.rect(screen, (0, 0, 0), rect, 2)
            lines = btn["label"].split("\n")
            line_y = rect.y + 5
            for line in lines:
                text_surface = self.font.render(line, True, (0, 0, 0))
                screen.blit(text_surface, (rect.x + 5, line_y))
                line_y += text_surface.get_height() + 2

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            for btn in self.buttons_rect:
                if btn["rect"].collidepoint(event.pos):
                    os.system("python " + btn["script"])


class GameplayScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        # Texte explicatif du gameplay
        gameplay_text = (
            "BUT DU JEU :\n"
            "   Eviter les obstacles pour finir les niveaux\n"
            "   et collecter des pieces\n\n"
            "COMMANDES :\n"
            "    ESPACE : Sauter\n"
            "    E : Dash (accélération), attention cooldown de 2 secondes\n"
            "    P : Pause\n\n"
            "SYSTÈME DE PIÈCES :\n"
            "    Les pièces sont collectées pour acheter des cosmétiques\n"
            "     dans la BOUTIQUE. il y a des packs et de simples skins\n\n"

        )

        # Bouton Retour
        retour_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 80, 200, 50)

        while True:
            # Fond d'écran, ici on choisit un fond neutre
            screen.fill((50, 50, 50))

            # Affichage du titre
            title = font_big.render("Gameplay", True, (255, 255, 255))
            screen.blit(title, (screen_width // 2 - title.get_width() // 2, 20))

            # Configuration de la zone de texte pour le gameplay
            text_rect = pygame.Rect(50, 100, screen_width - 100, screen_height - 200)
            GameplayScreen.draw_multiline_text(screen, gameplay_text, font_small, (255, 255, 255), text_rect)

            # Bouton Retour
            pygame.draw.rect(screen, (255, 255, 255), retour_rect, 2)
            draw_text_fit(screen, "Retour", font_small, (255, 255, 255), retour_rect)

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if retour_rect.collidepoint(event.pos):
                        return
            clock.tick(30)

    @staticmethod
    def draw_multiline_text(surface, text, font, color, rect):
        """
        Affiche un texte multi-lignes dans une zone rectangulaire, en gérant les retours à la ligne.
        """
        lines = text.split("\n")
        line_height = font.get_linesize()
        y_offset = rect.top
        for line in lines:
            rendered = font.render(line, True, color)
            surface.blit(rendered, (rect.left, y_offset))
            y_offset += line_height + 4  # 5 pixels d'espacement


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

# Assurez-vous que, par exemple, dans votre code principal, vous avez défini:
# active_capability = "Dash"   # Par défaut, la capacité est le dash classique

class Player:
    def __init__(self, x, y, size, image):
        self.size = size
        self.immunity_end_time = 0
        self.rect = pygame.Rect(x, y, size, size)
        self.image = pygame.transform.scale(image, (size, size))
        self.velocity_y = 0
        self.jump_count = 0
        self.jump_limit = 3
        # Pour Mario, on pourra augmenter la puissance du saut
        self.jump_power = 1  # Multiplicateur par défaut (sera modifié pour "Mario")

        self.dash_distance = 5 * size
        self.dash_height = 15
        self.is_dashing = False
        self.dash_start_time = 0
        self.dash_duration = 500  # durée du dash en millisecondes
        self.dash_initial_x = self.rect.x
        self.dash_initial_y = self.rect.y
        self.dash_target_x = None
        self.dash_target_y = None
        self.dash_cooldown = 2000  # en ms
        self.last_dash_time = -self.dash_cooldown

        # Attributs pour la capacité Mécha
        self.mecha_active = False
        self.last_mecha_time = -4000  # afin de permettre l'activation dès le départ
        self.mecha_start_time = 0
        # Plus d'immunité pour Mécha (lignes supprimées selon votre demande)
        self.ignore_platforms_end_time = 0  # on pourra garder l'ignoration des collisions avec plateformes pendant 1 sec
        self.mecha_missiles_triggered = False

        # Attributs pour une éventuelle capacité Link (boost de vitesse)
        self.boost_cooldown = 2000  # temps de recharge du boost en ms

        # Nombre de vies (utile pour "Mario", "Kirby", "Steve", etc.)
        self.lives = 1

    def teleport_to_next_score(self, current_score):
        """
        Pour Zelda, téléporter le joueur jusqu'au prochain palier de 100.
        On calcule la destination en faisant: destination_score = ((current_score//100)+1)*100,
        puis on avance le joueur (horizontalement) jusqu'à ce que son x atteigne
        une valeur correspondant à ce palier (la conversion de score en position est à adapter).
        Par exemple, on peut supposer que 1 point de score correspond à 1 pixel de décalage.
        """
        target_score = ((current_score // 100) + 1) * 100
        # On cherche à faire disparaître les obstacles jusqu'à ce que le joueur se retrouve à target_score.
        # Ici, nous simulons un saut en avant instantané.
        # IMPORTANT : on se garantit que la génération d'obstacles a déjà eu lieu.
        # Par exemple, on ajoute directement la différence à la position x du joueur.
        advance = target_score - current_score
        self.rect.x += advance

    def trigger_dash(self, current_time):
        if not self.is_dashing and (current_time - self.last_dash_time >= self.dash_cooldown):
            self.is_dashing = True
            self.last_dash_time = current_time
            self.dash_start_time = current_time
            self.dash_initial_x, self.dash_initial_y = self.rect.x, self.rect.y
            self.dash_target_x = self.rect.x + self.dash_distance
            # On effectue un léger déplacement vers le haut durant le dash
            self.dash_target_y = max(self.rect.y - self.dash_height, 0)

    def trigger_mecha_ability(self, current_time):
        if current_time - self.last_mecha_time < 4000:
            return
        self.last_mecha_time = current_time
        self.mecha_active = True
        self.mecha_start_time = current_time
        # Suppression de l'immunité pour Mécha (ligne retirée)
        self.ignore_platforms_end_time = current_time + 1000  # maintien de l'effet d'ignorance des collisions pendant 1 seconde
        self.mecha_missiles_triggered = True

    def trigger_link_boost(self, current_time):
        # Exemple simple d'un boost : déplacement instantané vers l'avant
        if current_time - self.last_dash_time < self.boost_cooldown:
            # On peut ajouter un test sur un état de boost actif si besoin
            return
        boost_distance = 50  # valeur à ajuster
        self.rect.x += boost_distance

    def handle_event(self, event, current_time):
        global active_capability
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and self.jump_count < self.jump_limit:
                # Si la capacité active est "Mario", on multiplie la puissance du saut
                jump_multiplier = self.jump_power if active_capability == "Mario" else 1
                self.velocity_y = -15 * jump_multiplier
                self.jump_count += 1
            elif event.key == pygame.K_e:
                if active_capability in ["Dash", "Sonic"]:
                    self.trigger_dash(current_time)
                elif active_capability == "Mécha":
                    self.trigger_mecha_ability(current_time)
                elif active_capability == "Link":
                    self.trigger_link_boost(current_time)

    def update(self, gravity, ground_level, platforms, current_time):
        if self.mecha_active:
            # Durant Mécha, le saut est remplacé par une chute rapide
            self.velocity_y = max(self.velocity_y, 50)
            self.rect.y += int(self.velocity_y)
            if current_time - self.mecha_start_time >= 1000:
                self.mecha_active = False
        elif self.is_dashing:
            progress = (current_time - self.dash_start_time) / self.dash_duration
            if progress >= 1:
                self.is_dashing = False
            else:
                new_x = self.dash_initial_x + progress * (self.dash_target_x - self.dash_initial_x)
                new_y = self.dash_initial_y + progress * (self.dash_target_y - self.dash_initial_y)
                self.rect.x = int(new_x)
                self.rect.y = int(new_y)
                # Pendant le dash, on ne gère pas le reste
                return
        else:
            self.velocity_y += gravity
            self.rect.y += int(self.velocity_y)

        if self.rect.bottom >= ground_level:
            self.rect.bottom = ground_level
            self.velocity_y = 0
            self.jump_count = 0

        # Gestion simple de la collision avec les plateformes (sauf si Mécha est actif et qu'on est dans la période d'ignorer)
        for platform in platforms:
            if not (self.mecha_active and current_time < self.ignore_platforms_end_time):
                if (self.velocity_y > 0 and
                    self.rect.colliderect(platform.rect) and
                    self.rect.bottom - int(self.velocity_y) <= platform.rect.top + 5):
                    self.rect.bottom = platform.rect.top
                    self.velocity_y = 0
                    self.jump_count = 0

    def draw(self, surface, cam_offset=0):
        surface.blit(self.image, (self.rect.x - cam_offset, self.rect.y))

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
        play_main_menu_music()

        # Boutons du coin supérieur droit
        credits = pygame.Rect(screen_width - 160, 10, 140, 40)
        shop = pygame.Rect(screen_width - 160, 60, 140, 40)
        cosmetic = pygame.Rect(screen_width - 160, 110, 140, 40)

        # Bouton Bibliothèque, situé en haut à gauche
        library_button = pygame.Rect(10, 10, 180, 50)
        # Bouton Gameplay, ajouté sous la bibliothèque
        gameplay_button = pygame.Rect(10, 70, 180, 50)  # On décalera verticalement de 60 pixels

        # Zone pour la sélection des niveaux
        zone_y = 160
        zone_width = 150
        zone_height = 50
        spacing = 20
        total_width = 4 * zone_width + 3 * spacing
        x_start = (screen_width - total_width) // 2

        zone_tutoriel = pygame.Rect(x_start, zone_y, zone_width, zone_height)
        zone_naturel  = pygame.Rect(zone_tutoriel.right + spacing, zone_y, zone_width, zone_height)
        zone_bouillant = pygame.Rect(zone_naturel.right + spacing, zone_y, zone_width, zone_height)
        zone_dev4     = pygame.Rect(zone_bouillant.right + spacing, zone_y, zone_width, zone_height)
        selected_zone = "tutoriel"

        # Chargement des fonds de zone
        tutorial_bg = pygame.image.load("imagemario/sky_fond.png").convert()
        tutorial_bg = pygame.transform.scale(tutorial_bg, (screen_width, screen_height))
        naturel_bg = pygame.image.load("imagemario/sky_fond_extreme.png").convert()
        naturel_bg = pygame.transform.scale(naturel_bg, (screen_width, screen_height))
        bouillant_bg = pygame.image.load("imagemario/sky_fond_maniac.png").convert()
        bouillant_bg = pygame.transform.scale(bouillant_bg, (screen_width, screen_height))
        dev4_bg = pygame.image.load("imagemario/sky_fond_duels.png").convert()
        dev4_bg = pygame.transform.scale(dev4_bg, (screen_width, screen_height))

        running = True
        while running:
            # Choix du fond (selon zone sélectionnée)
            if selected_zone == "tutoriel":
                screen.blit(tutorial_bg, (0, 0))
            elif selected_zone == "naturel":
                screen.blit(naturel_bg, (0, 0))
            elif selected_zone == "bouillant":
                screen.blit(bouillant_bg, (0, 0))
            elif selected_zone == "dev4":
                screen.blit(dev4_bg, (0, 0))
            else:
                screen.fill(sky_blue)

            # Titre
            title = font_big.render("Geometry Trash", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 20))
            best_text = font_small.render(f"Meilleur score : {best_score}", True, black)
            screen.blit(best_text, ((screen_width - best_text.get_width()) // 2, 80))

            # Boutons Haut-gauche
            pygame.draw.rect(screen, (180, 180, 180), library_button)
            pygame.draw.rect(screen, black, library_button, 2)
            library_text = font_small.render("Bibliothèque", True, black)
            screen.blit(library_text, (library_button.x + 10, library_button.y + 10))

            pygame.draw.rect(screen, (180, 180, 180), gameplay_button)
            pygame.draw.rect(screen, black, gameplay_button, 2)
            gameplay_text = font_small.render("Gameplay", True, black)
            screen.blit(gameplay_text, (gameplay_button.x + 10, gameplay_button.y + 10))

            # Boutons Haut-droit
            for rect, label in [(credits, "Crédits"), (shop, "Boutique"), (cosmetic, "Cosmétiques")]:
                pygame.draw.rect(screen, black, rect, 2)
                draw_text_fit(screen, label, font_small, black, rect)

            # Zones pour la sélection des niveaux
            zones = [
                (zone_tutoriel, "Tutoriel", "tutoriel"),
                (zone_naturel, "Mode Naturel", "naturel"),
                (zone_bouillant, "Bouillant", "bouillant"),
                (zone_dev4, "Duels", "dev4")
            ]
            for rect, label, zone_id in zones:
                pygame.draw.rect(screen, black, rect, 2)
                draw_text_fit(screen, label, font_small, black, rect)
                if selected_zone == zone_id:
                    pygame.draw.rect(screen, red_color, rect, 4)

            # Zone de sélection de niveau
            level_area_y = 250
            spacing_x, spacing_y = 20, 20
            level_buttons = []
            if selected_zone == "tutoriel":
                btn_width, btn_height = 150, 60
                start_x = (screen_width - (2 * btn_width + spacing_x)) // 2
                level_buttons = [
                    (pygame.Rect(start_x, level_area_y, btn_width, btn_height), "Tut", "tut", 0.8),
                    (pygame.Rect(start_x + btn_width + spacing_x, level_area_y, btn_width, btn_height), "Facile", "facile", 0.8),
                    (pygame.Rect(start_x, level_area_y + btn_height + spacing_y, btn_width, btn_height), "Tut Lunaire", "tut_lunaire", 0.3),
                    (pygame.Rect(start_x + btn_width + spacing_x, level_area_y + btn_height + spacing_y, btn_width, btn_height), "Facile – Lunaire", "facile_lunaire", 0.3)
                ]
            elif selected_zone == "naturel":
                btn_width, btn_height = 150, 60
                start_x = (screen_width - (2 * btn_width + spacing_x)) // 2
                level_buttons = [
                    (pygame.Rect(start_x, level_area_y, btn_width, btn_height), "Difficile", "difficile", 0.8),
                    (pygame.Rect(start_x + btn_width + spacing_x, level_area_y, btn_width, btn_height), "Extreme", "extreme", 1.0),
                    (pygame.Rect(start_x, level_area_y + btn_height + spacing_y, btn_width, btn_height), "Difficile – Lunaire", "difficile_lunaire", 0.3),
                    (pygame.Rect(start_x + btn_width + spacing_x, level_area_y + btn_height + spacing_y, btn_width, btn_height), "Extreme Lunaire", "extreme_lunaire", 0.6)
                ]
            elif selected_zone == "bouillant":
                expert_labels = [("Expert I", "expert1", 1.0),
                                 ("Expert II", "expert2", 0.9),
                                 ("Expert III", "expert3", 0.8)]
                maniac_labels = [("Maniac I", "maniac1", 1.0),
                                 ("Maniac II", "maniac2", 0.9),
                                 ("Maniac III", "maniac3", 0.8)]
                btn_width = 120
                btn_height = 60
                total_width = 3 * btn_width + 2 * spacing_x
                start_x = (screen_width - total_width) // 2
                row_y_expert = level_area_y
                row_y_maniac = level_area_y + btn_height + spacing_y
                for i, (label, diff, grav_val) in enumerate(expert_labels):
                    rect = pygame.Rect(start_x + i * (btn_width + spacing_x), row_y_expert, btn_width, btn_height)
                    level_buttons.append((rect, label, diff, grav_val))
                for i, (label, diff, grav_val) in enumerate(maniac_labels):
                    rect = pygame.Rect(start_x + i * (btn_width + spacing_x), row_y_maniac, btn_width, btn_height)
                    level_buttons.append((rect, label, diff, grav_val))
            elif selected_zone == "dev4":
                btn_width, btn_height = 150, 60
                start_x = (screen_width - (2 * btn_width + spacing_x)) // 2
                level_buttons = [
                    (pygame.Rect(start_x, level_area_y, btn_width, btn_height), "Multijoueur", "multiplayer", 0),
                    (pygame.Rect(start_x + btn_width + spacing_x, level_area_y, btn_width, btn_height), "Bot Challenge", "bot_challenge", 0)
                ]
            for rect, label, diff, grav_val in level_buttons:
                pygame.draw.rect(screen, black, rect, 2)
                draw_text_fit(screen, label, font_small, black, rect)
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if credits.collidepoint(pos):
                        CreditsScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                        continue
                    elif shop.collidepoint(pos):
                        ShopScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                        continue
                    elif cosmetic.collidepoint(pos):
                        CosmeticBankScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                        continue
                    elif library_button.collidepoint(pos):
                        library = GameLibrary(10, 10, 350, 200, font_small)
                        library_active = True
                        while library_active:
                            screen.fill((255, 255, 255))
                            library.draw(screen)
                            pygame.display.flip()
                            for evt in pygame.event.get():
                                if evt.type == pygame.QUIT:
                                    pygame.quit()
                                    sys.exit()
                                if evt.type == pygame.MOUSEBUTTONDOWN:
                                    library.handle_event(evt)
                            clock.tick(30)
                        continue
                    elif gameplay_button.collidepoint(pos):
                        # Afficher l'écran Gameplay
                        GameplayScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                        continue

                    for rect, _, zone_id in zones:
                        if rect.collidepoint(pos):
                            selected_zone = zone_id
                    for rect, label, diff, grav_val in level_buttons:
                        if rect.collidepoint(pos):
                            if selected_zone == "tutoriel":
                                if label == "Facile":
                                    return ("facile", grav_val)
                                elif label == "Tut":
                                    return ("tut", grav_val)
                                elif label == "Tut Lunaire":
                                    return ("tut_lunaire", grav_val)
                                elif label == "Facile – Lunaire":
                                    return ("facile_lunaire", grav_val)
                            elif selected_zone == "naturel":
                                if label == "Difficile":
                                    return ("difficile", grav_val)
                                elif label == "Extreme":
                                    return ("extreme", grav_val)
                                elif label == "Difficile – Lunaire":
                                    return ("difficile_lunaire", grav_val)
                                elif label == "Extreme Lunaire":
                                    return ("extreme_lunaire", grav_val)
                            elif selected_zone == "bouillant":
                                return (diff, grav_val)
                            elif selected_zone == "dev4":
                                if label == "Multijoueur":
                                    return ("multiplayer", grav_val)
                                elif label == "Bot Challenge":
                                    subprocess.Popen(["python", "botalfa.py"])
                                    pygame.quit()
                                    sys.exit()
                clock.tick(30)


class TutorialScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height, message):
        waiting = True
        # Utilisation d'une police plus petite pour le tutoriel
        font_to_use = font_small
        if "\n" in message:
            lines = message.split("\n")
            total_height = len(lines) * font_to_use.get_height() + (len(lines) - 1) * 10
            while waiting:
                screen.fill(sky_blue)
                start_y = (screen_height - total_height) // 2
                for i, line in enumerate(lines):
                    rendered_line = font_to_use.render(line, True, black)
                    x = (screen_width - rendered_line.get_width()) // 2
                    y = start_y + i * (rendered_line.get_height() + 10)
                    screen.blit(rendered_line, (x, y))
                pygame.display.flip()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                        waiting = False
                clock.tick(30)
        else:
            while waiting:
                screen.fill(sky_blue)
                txt = font_to_use.render(message, True, black)
                screen.blit(txt, ((screen_width - txt.get_width()) // 2,
                                  (screen_height - txt.get_height()) // 2))
                pygame.display.flip()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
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
            screen.blit(pause_txt, (screen_width // 2 - pause_txt.get_width() // 2,
                                     screen_height // 2 - 150))
            pygame.draw.rect(screen, black, resume, 2)
            draw_text_fit(screen, "Reprendre", font_small, black, resume)
            pygame.draw.rect(screen, black, quit_btn, 2)
            draw_text_fit(screen, "Quitter", font_small, black, quit_btn)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if resume.collidepoint(event.pos):
                        return
                    elif quit_btn.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()
            clock.tick(30)


class GameOverScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, score, screen_width, screen_height):
        btn_width = 150
        btn_height = 50
        spacing = 20
        total_width = btn_width * 3 + spacing * 2
        start_x = (screen_width - total_width) // 2
        # Boutons disposés sur une ligne
        replay_btn = pygame.Rect(start_x, screen_height // 2 + 50, btn_width, btn_height)
        menu_btn   = pygame.Rect(start_x + btn_width + spacing, screen_height // 2 + 50, btn_width, btn_height)
        quit_btn   = pygame.Rect(start_x + 2 * (btn_width + spacing), screen_height // 2 + 50, btn_width, btn_height)

        while True:
            screen.fill((0, 0, 0))  # Fond noir

            # Affichage de l'image "game_over.gif" si disponible
            if 'game_over_image' in globals():
                img = game_over_image
                img_rect = img.get_rect(center=(screen_width // 2, screen_height // 2 - 100))
                screen.blit(img, img_rect)
            else:
                temp_text = font_big.render("Game Over", True, (255, 255, 255))
                screen.blit(temp_text, (screen_width // 2 - temp_text.get_width() // 2, screen_height // 2 - 150))

            score_txt = font_small.render("Score: " + str(score), True, (255, 255, 255))
            screen.blit(score_txt, (screen_width // 2 - score_txt.get_width() // 2, screen_height // 2 - 30))

            # Dessin des boutons
            pygame.draw.rect(screen, (255, 255, 255), replay_btn, 2)
            draw_text_fit(screen, "Rejouer", font_small, (255, 255, 255), replay_btn)
            pygame.draw.rect(screen, (255, 255, 255), menu_btn, 2)
            draw_text_fit(screen, "Menu", font_small, (255, 255, 255), menu_btn)
            pygame.draw.rect(screen, (255, 255, 255), quit_btn, 2)
            draw_text_fit(screen, "Quitter", font_small, (255, 255, 255), quit_btn)

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if replay_btn.collidepoint(event.pos):
                        return "rejouer"   # Lancer immédiatement une nouvelle partie dans la même difficulté
                    elif menu_btn.collidepoint(event.pos):
                        return "menu"      # Retourner au menu principal
                    elif quit_btn.collidepoint(event.pos):
                        pygame.quit(); sys.exit()
            clock.tick(30)




class FinishScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, difficulty, grav, score, screen_width, screen_height):
        btn_width = 150
        btn_height = 50
        spacing = 20
        total_width = btn_width * 4 + spacing * 3
        start_x = (screen_width - total_width) // 2
        # Définition des 4 boutons (disposés en ligne en bas)
        btn1 = pygame.Rect(start_x, screen_height - 100, btn_width, btn_height)            # Continuer Infini
        btn2 = pygame.Rect(start_x + btn_width + spacing, screen_height - 100, btn_width, btn_height)  # Difficulté Supérieure
        btn3 = pygame.Rect(start_x + 2*(btn_width + spacing), screen_height - 100, btn_width, btn_height)  # Menu
        btn4 = pygame.Rect(start_x + 3*(btn_width + spacing), screen_height - 100, btn_width, btn_height)  # adventure game

        while True:
            screen.fill((66, 25, 16))  # Fond avec couleur RVB (66, 25, 16)

            # Affichage de l'image "you_win.gif" au-dessus du texte
            if 'you_win_image' in globals():
                img = you_win_image
                # Positionnez l'image pour qu'elle soit centrée en haut de la zone de texte
                img_rect = img.get_rect(center=(screen_width // 2, screen_height // 2 - 150))
                screen.blit(img, img_rect)
                text_y = img_rect.bottom + 10
            else:
                temp_text = font_big.render("You Win!", True, (255, 255, 255))
                screen.blit(temp_text, (screen_width // 2 - temp_text.get_width() // 2, screen_height // 2 - 200))
                text_y = (screen_height // 2 - 200) + temp_text.get_height() + 10

            msg = f"Bravo, vous avez fini le niveau {difficulty}!"
            score_msg = f"Score: {score}"
            draw_text_fit(screen, msg, font_big, (255, 255, 255),
                          pygame.Rect(50, text_y, screen_width - 100, 50))
            draw_text_fit(screen, score_msg, font_big, (255, 255, 255),
                          pygame.Rect(50, text_y + 60, screen_width - 100, 50))

            # Dessin des boutons
            pygame.draw.rect(screen, (255, 255, 255), btn1, 2)
            draw_text_fit(screen, "Continuer Infini", font_small, (255, 255, 255), btn1)
            pygame.draw.rect(screen, (255, 255, 255), btn2, 2)
            draw_text_fit(screen, "Difficulté Supérieure", font_small, (255, 255, 255), btn2)
            pygame.draw.rect(screen, (255, 255, 255), btn3, 2)
            draw_text_fit(screen, "Menu", font_small, (255, 255, 255), btn3)
            pygame.draw.rect(screen, (255, 255, 255), btn4, 2)
            draw_text_fit(screen, "adventure game", font_small, (255, 255, 255), btn4)

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if btn1.collidepoint(event.pos):
                        return 1  # Continuer Infini
                    elif btn2.collidepoint(event.pos):
                        return 2  # Difficulté Supérieure
                    elif btn3.collidepoint(event.pos):
                        return "menu"  # Retour au menu principal
                    elif btn4.collidepoint(event.pos):
                        subprocess.Popen(["python", "code_jeu_cool.py"])
                        pygame.quit(); sys.exit()
            clock.tick(30)




class ZoneSelectionMenu:
    @staticmethod
    def display(screen, clock, font_big, font_small, best_score, screen_width, screen_height):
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
                    pygame.quit()
                    sys.exit()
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
            options = [("Facile", 0.8), ("Facile - Lunaire", 0.3)]
        elif zone == "naturel":
            options = [("Difficile", 0.8), ("Difficile - Lunaire", 0.3), ("Extreme", 1.0), ("Extreme Lunaire", 0.6)]
        elif zone == "dev4":
            options = [("Zone 4 - Niveau 1", 1.0),
                       ("Zone 4 - Niveau 2", 0.9),
                       ("Zone 4 - Niveau 3", 1.1)]
        elif zone == "dev3":
            message = "Cette zone est en cours de développement."
            while True:
                screen.fill(sky_blue)
                txt = font_big.render(message, True, black)
                screen.blit(txt, ((screen_width - txt.get_width()) // 2,
                                  (screen_height - txt.get_height()) // 2))
                pygame.display.flip()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                        return None
                clock.tick(30)
        buttons = []
        start_y = 200
        btn_width = 200
        btn_height = 60
        spacing = 20
        for i, (label, grav_val) in enumerate(options):
            x = (screen_width - btn_width) // 2
            y = start_y + i * (btn_height + spacing)
            rect = pygame.Rect(x, y, btn_width, btn_height)
            buttons.append((rect, label, grav_val))
        while True:
            screen.fill(sky_blue)
            title = font_big.render("Sélection de Niveau", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 100))
            for rect, label, grav_val in buttons:
                pygame.draw.rect(screen, black, rect, 2)
                draw_text_fit(screen, label, font_small, black, rect)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    for rect, label, grav_val in buttons:
                        if rect.collidepoint(pos):
                            if zone == "tutoriel":
                                return ("facile", grav_val)
                            elif zone == "naturel":
                                if label in ["Difficile", "Difficile - Lunaire"]:
                                    return ("difficile", grav_val)
                                elif label in ["Extreme", "Extreme Lunaire"]:
                                    return ("extreme", grav_val)
                            elif zone == "dev4":
                                return ("dev4", grav_val)
            clock.tick(30)

# --- Nouveau module pour afficher les informations sur les capacités ---
class MysteryInfoScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        info_text = (
            "Capacités disponibles :\n"
            "\n"
            "- Dash : déplacement standard par E.\n"
            "- Kirby : +5 vies en début de partie.\n"
            "- Mario : saut amélioré +1 vie supplémentaire.\n"
            "- Sonic : Dash x2 avec immunité pendant le dash (cd 2 sec).\n"
            "- Link : Boost de vitesse (pendant 4 sec, cd 2 sec).\n"
            "- Zelda : Ralentissement du temps.\n"
            "- Miku : 5 sauts au lieu de 3.\n"
            "- Chicken : Pièces doublées récupérées.\n"
            "- Steve : +1 vie à chaque 500 points de score.\n"
            "\n"
            "Utilisez le menu 'Capa' pour sélectionner la capacité souhaitée."
        )
        while True:
            screen.fill((50, 50, 50))
            y = 50
            for line in info_text.split("\n"):
                rendered_line = font_small.render(line, True, (255, 255, 255))
                screen.blit(rendered_line, (50, y))
                y += rendered_line.get_height() + 5
            back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 80, 200, 50)
            pygame.draw.rect(screen, (255, 255, 255), back_rect, 2)
            draw_text_fit(screen, "Retour", font_small, (255, 255, 255), back_rect)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                elif event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                    if hasattr(event, "pos") and back_rect.collidepoint(event.pos):
                        return
            clock.tick(30)




# Constantes utiles
FPS = 30
SPEED_THRESHOLD_INCREMENT = 500
OBSTACLE_GAP_MIN = 150
OBSTACLE_GAP_MAX = 400

class Game:
    def __init__(self, screen, clock, font_big, font_small, difficulty, gravity_value, player_img,
                 screen_width, screen_height, infinite_mode=False):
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
        self.current_background = None
        self.camera_offset = 0
        self.bg_offset = 0
        self.floor_offset = 0
        self.floor_scroll_speed = 0.2

        # Vitesse de base en fonction de la difficulté
        if difficulty.startswith("expert") or difficulty.startswith("magnac") or difficulty in ["maniac2", "expert2"]:
            self.base_speed = 15.0
        else:
            self.base_speed = 10.0
        self.current_speed = self.base_speed
        self.next_speed_threshold = SPEED_THRESHOLD_INCREMENT  # à définir globalement (ex: 500)
        self.infinite_mode = infinite_mode

        # Création du joueur
        self.player = Player(100, self.ground_level - 50, 50, player_img)
        self.player.jump_limit = 4 if difficulty == "extreme" else 3

        # Obstacles
        self.obstacle_width = 50
        self.obstacle_min_height = 80
        self.obstacle_max_height = 150
        self.obstacles = [Obstacle(screen_width, screen_height, self.obstacle_width,
                                   self.obstacle_min_height, self.obstacle_max_height)]

        # Plateformes
        self.platform_min_width = 150
        self.platform_max_width = 300
        self.platform_height = 10
        self.platforms = [
            Platform(200, screen_height - 200, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height),
            Platform(500, screen_height - 300, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height),
            Platform(800, screen_height - 400, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height)
        ]

        self.pause_button_rect = pygame.Rect(screen_width - 100, 20, 80, 40)

        # Gestion des pièces : génération basée sur le temps, indépendante du dash
        self.coins = []
        self.coin_count = 0
        self.last_coin_spawn_time = pygame.time.get_ticks()
        self.coin_spawn_interval = 2000  # en ms, par exemple toutes les 2 secondes

        # Pour gérer le contact avec la lave sur certaines difficultés
        self.lava_contact_start = None
        if difficulty in ["tut", "tut_lunaire"]:
            self.tutorial_mode = True
            self.target_score = 100
            self.max_obstacles = 6
        else:
            self.tutorial_mode = False
            self.target_score = None
            self.max_obstacles = None

        # Variables pour les cheats
        self.cheat_start_time = None
        self.cheat_coin_start_time = None

    def _handle_events(self, current_time):
        global saved_coins
        # Pour éviter de dépendre d'une variable externe, on fixe ici le seuil du cheat à 500 ms.
        cheat_threshold_ms = 500
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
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
                    if self.cheat_start_time is not None and (current_time - self.cheat_start_time) <= cheat_threshold_ms:
                        self.score = 3000
                        return False
                    self.cheat_start_time = None
                if event.key == pygame.K_a:
                    if self.cheat_coin_start_time is not None and (current_time - self.cheat_coin_start_time) <= cheat_threshold_ms:
                        saved_coins += 200
                    self.cheat_coin_start_time = None
            if event.type == pygame.MOUSEBUTTONDOWN and self.pause_button_rect.collidepoint(event.pos):
                PauseMenu.display(self.screen, self.clock, self.font_big, self.font_small, self.screen_width, self.screen_height)
        return True

    def _update_camera_and_offsets(self, dt):
        desired_x = 100
        target_offset = max(self.player.rect.x - desired_x, 0)
        self.camera_offset += (target_offset - self.camera_offset) * (dt / 2000)
        self.floor_offset += dt * self.floor_scroll_speed

    def _update_obstacles(self):
        for obst in self.obstacles:
            obst.update(self.current_speed)
        if (not self.obstacles or (self.obstacles[-1].rect.x + self.obstacle_width < self.camera_offset + self.screen_width)):
            if (not self.tutorial_mode) or (self.tutorial_mode and len(self.obstacles) < self.max_obstacles):
                gap = random.randint(OBSTACLE_GAP_MIN, OBSTACLE_GAP_MAX)
                new_x = self.camera_offset + self.screen_width + gap
                if self.difficulty in ["extreme", "expert2", "maniac2"]:
                    if random.random() < 0.5:
                        obst = Obstacle(new_x, self.screen_height, self.obstacle_width,
                                        self.obstacle_min_height, self.obstacle_max_height)
                        obst.rect.y = random.randint(50, self.screen_height // 2)
                        self.obstacles.append(obst)
                    else:
                        obst = Obstacle(new_x, self.screen_height, self.obstacle_width,
                                        self.obstacle_min_height, self.obstacle_max_height)
                        obst_height = random.randint(self.obstacle_min_height, self.obstacle_max_height)
                        obst.rect.y = self.ground_level - obst_height
                        self.obstacles.append(obst)
                else:
                    self.obstacles.append(Obstacle(new_x, self.screen_height, self.obstacle_width,
                                                   self.obstacle_min_height, self.obstacle_max_height))
        self.obstacles = [o for o in self.obstacles if (o.rect.x + self.obstacle_width > self.camera_offset)]

    def _update_coins(self):
        current_time = pygame.time.get_ticks()
        # Générer de nouvelles pièces à intervalle fixe
        if current_time - self.last_coin_spawn_time >= self.coin_spawn_interval:
            coin_y = self.ground_level - 200
            spacing = 30
            start_x = self.camera_offset + self.screen_width + 20
            for i in range(3):
                self.coins.append(Coin(start_x + i * (20 + spacing), coin_y))
            self.last_coin_spawn_time = current_time

        # Mise à jour et gestion de la disparition des pièces
        for coin in self.coins[:]:
            coin.update(self.current_speed, current_time)
            # Si la pièce est en-dehors de l'écran, on la retire
            if coin.rect.right < self.camera_offset:
                self.coins.remove(coin)
            # Dès qu'une collision est détectée, on incrémente le compteur et on retire la pièce immédiatement
            elif self.player.rect.colliderect(coin.rect):
                bonus = 2 if active_capability == "Chicken" else 1
                self.coin_count += bonus
                self.coins.remove(coin)


    def _update_platforms(self):
        for plat in self.platforms:
            plat.update(self.current_speed)
        if self.platforms and self.platforms[-1].rect.x < self.camera_offset + self.screen_width - 600:
            new_y = self.screen_height - random.randint(200, 500)
            self.platforms.append(Platform(self.camera_offset + self.screen_width, new_y,
                                           random.randint(self.platform_min_width, self.platform_max_width),
                                           self.platform_height))
        self.platforms = [p for p in self.platforms if (p.rect.x + p.rect.width > self.camera_offset)]

    def _check_lava_contact(self, current_time):
        if self.difficulty in ["maniac1", "maniac2", "maniac3"]:
            if self.player.rect.bottom >= self.ground_level - 5:
                if self.lava_contact_start is None:
                    self.lava_contact_start = current_time
                elif current_time - self.lava_contact_start > LAVA_CONTACT_THRESHOLD_MS:
                    return False
            else:
                self.lava_contact_start = None
        else:
            self.lava_contact_start = None
        return True

    def _update_score_and_speed(self):
        self.score += 1
        if self.score >= self.next_speed_threshold:
            multiplier = 1.25 if self.difficulty == "extreme" else 1.15
            self.current_speed *= multiplier
            self.next_speed_threshold += SPEED_THRESHOLD_INCREMENT

    def _check_collisions(self):
        for obst in self.obstacles:
            if self.player.rect.colliderect(obst.rect):
                if not getattr(self.player, "immunity", False):
                    return False
        return True

    def _render(self, dt):
        self.draw_background(dt)
        self.draw_decorations()
        for plat in self.platforms:
            plat.draw(self.screen, self.camera_offset, self.difficulty)
        for coin in self.coins:
            coin.draw(self.screen, self.camera_offset)
        for obst in self.obstacles:
            obst.draw(self.screen, self.camera_offset, self.difficulty)
        self.player.draw(self.screen, self.camera_offset)
        pygame.draw.rect(self.screen, BLACK, self.pause_button_rect, 2)
        pause_lbl = self.font_small.render("Pause", True, BLACK)
        self.screen.blit(pause_lbl, (self.pause_button_rect.centerx - pause_lbl.get_width() // 2,
                                     self.pause_button_rect.centery - pause_lbl.get_height() // 2))
        score_txt = self.font_small.render("Score: " + str(self.score), True, BLACK)
        coin_txt = self.font_small.render("Pièces: " + str(self.coin_count), True, BLACK)
        self.screen.blit(score_txt, (10, 10))
        self.screen.blit(coin_txt, (10, 30))
        pygame.display.flip()

    def draw_decorations(self):
        global floor_image, lava_image
        if self.difficulty in ["maniac1", "maniac2", "maniac3"]:
            floor = lava_image
        else:
            floor = floor_image
        x_off = -(self.floor_offset % floor.get_width())
        y = self.ground_level
        while x_off < self.screen_width:
            self.screen.blit(floor, (x_off, y))
            x_off += floor.get_width()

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
                self.screen.fill((135, 206, 235))

    def run(self):
        global saved_coins, current_player_image
        # Chargement de la musique selon le skin actif
        if self.difficulty != "multiplayer":
            if current_skin == "mario":
                pygame.mixer.music.load("son_&_music/mario.mp3")
            elif current_skin in ["zelda", "link"]:
                pygame.mixer.music.load("son_&_music/link_zelda.mp3")
            elif current_skin == "sonic":
                pygame.mixer.music.load("son_&_music/sonic.mp3")
            elif current_skin == "mecha":
                pygame.mixer.music.load("son_&_music/mecha.mp3")
            elif current_skin == "miku":
                pygame.mixer.music.load("son_&_music/miku.mp3")
            elif current_skin == "kirby":
                pygame.mixer.music.load("son_&_music/kirby.mp3")
            else:
                pygame.mixer.music.load("son_&_music/minecraft.mp3")
            pygame.mixer.music.play(-1)

        running = True
        while running:
            dt = self.clock.tick(FPS)
            current_time = pygame.time.get_ticks()
            self._update_camera_and_offsets(dt)
            if not self._handle_events(current_time):
                break
            self.player.update(self.gravity_value, self.ground_level, self.platforms, current_time)
            self._update_obstacles()
            self._update_coins()
            self._update_platforms()
            if not self._check_lava_contact(current_time):
                running = False
            self._update_score_and_speed()
            if not self._check_collisions():
                running = False
            if self.tutorial_mode and self.score >= self.target_score:
                running = False
            if self.score >= 3000:
                running = False
            self._render(dt)
        pygame.mixer.music.stop()
        if self.infinite_mode:
            bonus_map = {"tut": 5, "tut_lunaire": 5, "facile": 50, "difficile": 200, "extreme": 500}
            bonus = bonus_map.get(self.difficulty, 1000)
            saved_coins += bonus
        else:
            bonus_map_normal = {"tut": 5, "tut_lunaire": 5, "facile": 50, "difficile": 200, "extreme": 500}
            bonus = bonus_map_normal.get(self.difficulty, 1000)
            saved_coins += bonus
        return self.score






def main():
    global saved_coins, current_player_image
    global saved_coins, purchased_skins, purchased_modules
    screen_width, screen_height = 800, 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    clock = pygame.time.Clock()

    best_score = 0
    # Boucle principale (menu)
    while True:
        # Affichage du menu principal pour la sélection des zones
        difficulty, grav = MainMenu.display(screen, clock, font_big, font_small, best_score, screen_width, screen_height)

        # Option : Bibliothèque des jeux
        if difficulty == "bibliotheque":
            library = GameLibrary(10, 10, 350, 200, font_small)
            while True:
                screen.fill((255, 255, 255))
                library.draw(screen)
                pygame.display.flip()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit(); sys.exit()
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        library.handle_event(event)
                clock.tick(30)

        # Mode multijoueur
        if difficulty == "multiplayer":
            subprocess.Popen(["python", "multipayeralfa.py"])
            pygame.quit()
            sys.exit()

        # Garder en mémoire les paramètres de difficulté actuelle
        current_difficulty = difficulty
        current_grav = grav

        # Boucle de reprise (replay loop) : tant que l'utilisateur choisit "rejouer", on relance une partie
        while True:
            # Créer et lancer une partie avec les paramètres actuels
            game = Game(screen, clock, font_big, font_small,
                        current_difficulty, current_grav, current_player_image,
                        screen_width, screen_height, infinite_mode=False)

            # Spécificités pour le mode tutoriel
            if current_difficulty in ["tut", "tut_lunaire"]:
                game.tutorial_mode = True
                game.target_score = 600
                game.max_obstacles = 6
                TutorialScreen.display(screen, clock, font_big, font_small,
                                         screen_width, screen_height,
                                         "TUTORIEL: Appuie sur E pour dash,\nESPACE pour sauter !")

            score = game.run()
            best_score = max(best_score, score)
            saved_coins += game.coin_count

            # Seuil : s'il est atteint, l'écran de victoire s'affiche, sinon l'écran GameOver s'affiche.
            threshold = 100 if current_difficulty in ["tut", "tut_lunaire"] else 3000

            if score >= threshold:
                # Partie gagnée : affiche le FinishScreen
                ret = FinishScreen.display(screen, clock, font_big, font_small,
                                             current_difficulty, current_grav, score,
                                             screen_width, screen_height)
                if ret == 1:
                    # Option 1 : Continuer en mode infini
                    game = Game(screen, clock, font_big, font_small,
                                current_difficulty, current_grav, current_player_image,
                                screen_width, screen_height, infinite_mode=True)
                    if current_difficulty in ["tut", "tut_lunaire"]:
                        game.tutorial_mode = True
                        game.target_score = 100
                        game.max_obstacles = 6
                    score = game.run()
                    best_score = max(best_score, score)
                    continue  # On recommence la boucle de reprise
                elif ret == 2:
                    # Option 2 : Passer à une difficulté supérieure
                    current_difficulty, current_grav = upgrade_difficulty(current_difficulty, current_grav)
                    # On relance une nouvelle partie avec les nouveaux paramètres
                    continue
                elif ret == "menu":
                    # Retour au menu principal
                    break
                elif ret == 4:
                    subprocess.Popen(["python", "code_jeu_cool.py"])
                    pygame.quit()
                    sys.exit()
            else:
                # Partie perdue : afficher le GameOverScreen
                ret = GameOverScreen.display(screen, clock, font_big, font_small,
                                             score, screen_width, screen_height)
                if ret == "rejouer":
                    # Relancer une nouvelle partie dans la même configuration
                    continue
                elif ret == "menu":
                    break

        # Fin de la boucle de reprise : on retourne ainsi au menu principal

# A la fin du programme, dans le bloc finally:
if __name__ == "__main__":
    try:
        main()
    finally:
        # Mise à jour du dictionnaire de sauvegarde avec des types simples
        save_data["coins"] = saved_coins
        save_data["purchased_skins"] = purchased_skins  # Assurez-vous que purchased_skins ne contient que des chaînes
        save_data["purchased_modules"] = purchased_modules  # Idem ici
        save_data["coins"] = saved_coins

        save_save_data(save_data)
        pygame.quit()


