import os
import json
import pygame, sys, random
active_capability = "Dash"
import botalfa
import multipayeralfa

SAVE_FILE = "save_data.json"
class SaveManager:
    SAVE_FILE = "save_data.json"
    DEFAULT_DATA = {
        "coins": 0,
        "purchased_skins": {"herobrine": "herobrine"},
        "purchased_modules": {},
        "trophies": {},
        "mysterious_unlocked": False,
        "levels_completed": [False] * 14,
        "total_coins_collected": 0,
        "dlc_progress": 0,
        "intro_seen": False,
        "final_screen_viewed": False
    }
    @classmethod
    def save(cls, data):
        try:
            with open(cls.SAVE_FILE, "w") as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            print("Erreur lors de la sauvegarde:", e)


def reset_save_data_overwrite():
    default_data = {
        "coins": 0,
        "purchased_skins": {"herobrine": "herobrine"},
        "purchased_modules": {},
        "mysterious_unlocked": False,
        "levels_completed": [False] * 14,
        "total_coins_collected": 0,
        "dlc_progress": 0,
        "intro_seen": False
    }
    try:
        with open(SAVE_FILE, "w") as f:
            json.dump(default_data, f, indent=4)
    except Exception as e:
        print("Erreur lors de l'écrasement de la sauvegarde:", e)

BACKUP_SAVE_FILE = "save_data_backup.json"

def draw_text_fit(surface, text, font, color, rect):
    rendered = font.render(text, True, color)
    if rendered.get_width() > rect.width:
        scale_factor = (rect.width * 0.9) / rendered.get_width()
        rendered = pygame.transform.smoothscale(rendered,
                    (int(rendered.get_width()*scale_factor), int(rendered.get_height()*scale_factor)))
    surface.blit(rendered, (rect.centerx - rendered.get_width()//2,
                             rect.centery - rendered.get_height()//2))

def load_save_data():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r") as f:
                data = json.load(f)
            # S'assurer que "trophies" existe
            if "trophies" not in data:
                data["trophies"] = {}
            # On garde la valeur existante pour "intro_seen", même si False
            if "intro_seen" not in data:
                data["intro_seen"] = False
            return data
        except Exception as e:
            print("Erreur lors du chargement de la sauvegarde:", e)
    return SaveManager.DEFAULT_DATA.copy()

def save_save_data(data):
    try:
        data_to_save = {
            "coins": data.get("coins", 0),
            "purchased_skins": {k: k for k in data.get("purchased_skins", {}).keys()},
            "purchased_modules": {k: k for k in data.get("purchased_modules", {}).keys()},
            "mysterious_unlocked": data.get("mysterious_unlocked", False),
            "levels_completed": data.get("levels_completed", [False]*14),
            "total_coins_collected": data.get("total_coins_collected", 0)
        }
        with open(SAVE_FILE, "w") as f:
            json.dump(data_to_save, f, indent=4)
    except Exception as e:
        print("Erreur lors de la sauvegarde:", e)
# --- Constantes et variables globales ---





# Exemple de fonction utilitaire pour afficher du texte centré dans un rectangle
def draw_text_fit(surface, text, font, color, rect):
    rendered = font.render(text, True, color)
    if rendered.get_width() > rect.width:
        scale_factor = (rect.width * 0.9) / rendered.get_width()
        rendered = pygame.transform.smoothscale(rendered,
                    (int(rendered.get_width() * scale_factor), int(rendered.get_height() * scale_factor)))
    surface.blit(rendered, (rect.centerx - rendered.get_width()//2,
                             rect.centery - rendered.get_height()//2))












import pygame, sys, random
# Masquer le message de support de Pygame
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = 'hide'

# Charger les sauvegardes et afficher leur contenu
save_data = load_save_data()
saved_coins = save_data.get("coins", 0)
purchased_skins = save_data.get("purchased_skins", {})
purchased_modules = save_data.get("purchased_modules", {})
mysterious_unlocked = save_data.get("mysterious_unlocked", False)

print("Pièces sauvegardées :", saved_coins)
print("Skins achetés :", purchased_skins)
print("Modules achetés :", purchased_modules)

# Initialisation de Pygame
pygame.init()
clock = pygame.time.Clock()

# Création de la fenêtre d'affichage
screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Geometry Trash")

# Maintenant que le mode vidéo est défini, tu peux charger l'icône
icon_path = os.path.join("imagemario", "herobrine.png")
chargeimage = os.path.join("imagemario", "affiche.jpg")
try:
    icon_image = pygame.image.load(icon_path).convert_alpha()
    pygame.display.set_icon(icon_image)
except Exception as e:
    print("Erreur lors du chargement de l'icône:", e)

# --- Écran de chargement ---
# On affiche un fond noir et on y centre l'image "affiche.jpg"
screen.fill((0, 0, 0))
try:
    loading_image = pygame.image.load(chargeimage).convert_alpha()
    # Optionnel : redimensionner l'image si besoin (par exemple pour qu'elle soit de taille appropriée)
    # loading_image = pygame.transform.smoothscale(loading_image, (desired_width, desired_height))
    image_rect = loading_image.get_rect(center=(screen_width // 2, screen_height // 2))
    screen.blit(loading_image, image_rect)
except Exception as e:
    print("Erreur lors du chargement de l'image de chargement :", e)
pygame.display.flip()

# Attendre 1,5 seconde (1500 millisecondes)
pygame.time.delay(1500)
# --- Fin de l'écran de chargement ---


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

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
        rendered = pygame.transform.smoothscale(rendered,
                    (int(rendered.get_width() * scale_factor), int(rendered.get_height() * scale_factor)))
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


def ask_player_name(screen, clock, font_big, font_small, screen_width, screen_height):
    # Votre fonction existante qui demande le pseudo
    input_box = pygame.Rect(screen_width // 2 - 150, screen_height // 2 - 30, 300, 60)
    suivant_button = pygame.Rect(screen_width // 2 - 75, screen_height // 2 + 50, 150, 50)
    player_name = ""
    entering = True
    while entering:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    entering = False
                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                else:
                    player_name += event.unicode
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if suivant_button.collidepoint(event.pos):
                    entering = False
        screen.fill((30, 30, 30))
        prompt_text = font_small.render("Entrez votre pseudo :", True, (255, 255, 255))
        screen.blit(prompt_text, (screen_width//2 - prompt_text.get_width()//2, screen_height//2 - 90))
        txt_surface = font_big.render(player_name, True, (255, 255, 255))
        screen.blit(txt_surface, (input_box.x+5, input_box.y+5))
        pygame.draw.rect(screen, (255,255,255), input_box, 2)
        suivant_text = font_small.render("Suivant", True, (0,0,0))
        pygame.draw.rect(screen, (200,200,200), suivant_button)
        screen.blit(suivant_text, (suivant_button.x + (suivant_button.width - suivant_text.get_width())//2,
                                   suivant_button.y + (suivant_button.height - suivant_text.get_height())//2))
        pygame.display.flip()
        clock.tick(30)
    return player_name.strip()


class TouchButton:
    def __init__(self, rect, label, callback, font=None,
                 bg_color=(0, 0, 255, 100), border_color=(255, 255, 255, 200), text_color=(255, 255, 255)):
        self.rect = pygame.Rect(rect)
        self.label = label
        self.callback = callback
        self.bg_color = bg_color
        self.border_color = border_color
        self.text_color = text_color
        self.font = font or pygame.font.Font(None, 36)

    def draw(self, surface):
        # Création d'une surface périodique avec alpha pour le bouton
        button_surf = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
        # Dessiner une ellipse remplie sur button_surf (bouton rond)
        pygame.draw.ellipse(button_surf, self.bg_color, button_surf.get_rect())
        # Dessiner le contour de l’ellipse (bordure)
        pygame.draw.ellipse(button_surf, self.border_color, button_surf.get_rect(), 3)
        # Rendu du texte et centrage sur le bouton
        text_surf = self.font.render(self.label, True, self.text_color)
        text_rect = text_surf.get_rect(center=button_surf.get_rect().center)
        button_surf.blit(text_surf, text_rect)
        # Blitter ce bouton (avec son fond transparent) sur la surface principale
        surface.blit(button_surf, self.rect.topleft)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.callback()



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
        import random
        height = random.randint(h_min, h_max)
        self.rect = pygame.Rect(x, h_screen - height - ground_offset, width, height)
        self.shape = shape

    def update(self, speed):
        self.rect.x -= speed

    def draw(self, surface, cam_offset=0, difficulty="normal"):
        img = get_obstacle_image()
        if active_capability == "pikachu":
            scale_factor = 0.5  # réduction à 50%
            new_width = int(self.rect.width * scale_factor)
            new_height = int(self.rect.height * scale_factor)
            scaled_img = pygame.transform.scale(img, (new_width, new_height))
            # Centrage dans le rectangle original
            new_x = self.rect.centerx - new_width // 2 - cam_offset
            new_y = self.rect.centery - new_height // 2
            surface.blit(scaled_img, (new_x, new_y))
        else:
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

pygame.mixer.music.load("son_&_music/Mainmenu.mp3")
pygame.mixer.music.play(-1)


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

skin_images["poisson_steve"] = load_image("imagemario/Poisson_Steve.png", True)
module_backgrounds["poisson_steve"] = load_image("imagemario/fondstevep.jpg", True)
obstacle_images["poisson_steve"] = load_image("imagemario/poissonsteveobstacle.png", True)
coin_images["poisson_steve"] = load_image("imagemario/piecespoasson.png", True)
skin_images["amongus"] = load_image("imagemario/amongus.png", True)
module_backgrounds["amongus"] = load_image("imagemario/amongfond.png", True)
module_floors["amongus"] = load_image("imagemario/amonguspat.png", True)
coin_images["amongus"] = load_image("imagemario/amongusbeans.png", True)
obstacle_images["amongus"] = load_image("imagemario/essay.png", True)
skin_images["pikachu"] = load_image("imagemario/Pikachu.png", True)
current_player_image = pygame.image.load("imagemario/herobrine.png").convert_alpha()
# Chargement des assets du pack GUERRIER
guerrier_skin = load_image("imagemario/mario.png", True)
guerrier_trophee = load_image("img/trophee.png", True)
guerrier_fond = load_image("img/salle_du_combat_final.png", True)
guerrier_obstacle = load_image("imagemario/sorcier.gif", True)
guerrier_floor = load_image("imagemario/patternfin.png", True)
guerrier_music = os.path.join("son_&_music/", "gloire_au_guerriers.mp3")

# Assurez-vous d'injecter le skin "guerrier" dans le dictionnaire des skins :
skin_images["guerrier"] = guerrier_skin
# Injection des assets du pack GUERRIER dans les dictionnaires globaux


# Pour les pièces, on associe la clé "guerrier" à l'image trophee
coin_images["guerrier"] = guerrier_trophee

# Pour le fond du module, on associe la clé "guerrier" à l'image de salle de combat final
module_backgrounds["guerrier"] = guerrier_fond

# Pour les obstacles, on associe "guerrier" à l'image obstacle
obstacle_images["guerrier"] = guerrier_obstacle

# Pour le sol, on associe "guerrier" à l'image du sol
module_floors["guerrier"] = guerrier_floor
# Chargement des assets pour le pack PIKACHU
pikachu_coin = load_image("imagemario/pokeball.png", True)
pikachu_obstacle = load_image("imagemario/leviator.png", True)
pikachu_floor = load_image("imagemario/sol_pokemon.png", True)
pikachu_background = load_image("imagemario/fond_pokemon.png", True)

# Injection dans les dictionnaires globaux
coin_images["pikachu"] = pikachu_coin
obstacle_images["pikachu"] = pikachu_obstacle
module_floors["pikachu"] = pikachu_floor
module_backgrounds["pikachu"] = pikachu_background


# Par défaut, le mode ordinateur est activé (aucun bouton affiché)
mobile_mode_enabled = False

def toggle_control_mode():
    global mobile_mode_enabled
    mobile_mode_enabled = not mobile_mode_enabled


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

import pygame
import sys

def draw_text_dynamic(surface, text, font, color, rect):
    # Rendu initial en utilisant la font de base
    rendered = font.render(text, True, color)
    if rendered.get_width() == 0:
        return

    # Calcul d'un facteur d'échelle pour atteindre 90% de la largeur du rectangle
    scale = (rect.width * 0.9) / rendered.get_width()
    # Calcul de la hauteur après scaling potentiel
    new_height = rendered.get_height() * scale
    # Si la hauteur dépasse celle du rectangle, on ajuste le scale pour tenir dans la hauteur
    if new_height > rect.height:
        scale = rect.height / rendered.get_height()
    # Calcul final des dimensions
    new_width = int(rendered.get_width() * scale)
    new_height = int(rendered.get_height() * scale)
    # Mise à l'échelle du rendu
    rendered_scaled = pygame.transform.smoothscale(rendered, (new_width, new_height))
    # Centre le rendu dans le rectangle
    surface.blit(rendered_scaled, (rect.centerx - new_width // 2, rect.centery - new_height // 2))

class CosmeticBankScreen:
    @staticmethod
    def draw_text_fit(surface, text, font, color, rect):
        rendered = font.render(text, True, color)
        if rendered.get_width() > rect.width:
            scale = (rect.width * 0.9) / rendered.get_width()
            rendered = pygame.transform.smoothscale(
                rendered,
                (int(rendered.get_width() * scale), int(rendered.get_height() * scale))
            )
        surface.blit(rendered, (rect.centerx - rendered.get_width() // 2,
                                  rect.centery - rendered.get_height() // 2))

    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        global current_player_image, current_skin, current_background, floor_image
        global purchased_skins, purchased_modules, skin_images, module_backgrounds, module_floors
        global default_background, default_decor, player_image, sky_blue, black, FPS
        global mysterious_unlocked, active_capability, save_data, current_obstacle_pack, current_coin_pack

        # Vérifier que le skin courant est valide, sinon le réinitialiser
        if current_skin not in purchased_skins:
            current_skin = "herobrine"

        # Mise à jour des packs pour obstacles et pièces selon le skin
        if current_skin != "herobrine" and current_skin in purchased_skins:
            current_obstacle_pack = current_skin
            current_coin_pack = current_skin
        else:
            current_obstacle_pack = "base"
            current_coin_pack = "base"

        # Si le pack GUERRIER a été débloqué, assurez-vous qu'il est dans purchased_skins
        if save_data.get("final_screen_viewed", False) and "guerrier" not in purchased_skins:
            purchased_skins["guerrier"] = "guerrier"
            SaveManager.save(save_data)

        mode = "skins"  # Mode d'affichage par défaut

        # Boutons de navigation en haut
        skins_button = pygame.Rect(50, 70, 150, 40)
        fonds_button = pygame.Rect(220, 70, 150, 40)
        decors_button = pygame.Rect(390, 70, 150, 40)
        capa_button = pygame.Rect(560, 70, 150, 40) if mysterious_unlocked else None

        # Paramètres de disposition
        content_y = 130
        margin_left = 50
        spacing_x = 120
        item_width = 100
        item_height = 100
        row_spacing = 140

        while True:
            screen.fill(sky_blue)
            title = font_big.render("Cosmétiques", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 10))

            # Dictionnaires des zones cliquables
            skin_rects = {}
            fond_rects = {}
            decor_rects = {}
            capa_rects = {}

            # Boutons de navigation
            if mode == "skins":
                pygame.draw.rect(screen, (200, 200, 200), skins_button)
            else:
                pygame.draw.rect(screen, black, skins_button, 2)
            CosmeticBankScreen.draw_text_fit(screen, "Skins", font_small, black, skins_button)

            if mode == "fonds":
                pygame.draw.rect(screen, (200, 200, 200), fonds_button)
            else:
                pygame.draw.rect(screen, black, fonds_button, 2)
            CosmeticBankScreen.draw_text_fit(screen, "Fonds", font_small, black, fonds_button)

            if mode == "decors":
                pygame.draw.rect(screen, (200, 200, 200), decors_button)
            else:
                pygame.draw.rect(screen, black, decors_button, 2)
            CosmeticBankScreen.draw_text_fit(screen, "Décors", font_small, black, decors_button)

            if capa_button is not None:
                if mode == "capa":
                    pygame.draw.rect(screen, (200, 200, 200), capa_button)
                else:
                    pygame.draw.rect(screen, black, capa_button, 2)
                CosmeticBankScreen.draw_text_fit(screen, "Capa", font_small, black, capa_button)

            # MODE SKINS – affichage des skins débloqués
            if mode == "skins":
                i = 0
                for name in sorted(purchased_skins.keys()):
                    cols = (screen_width - margin_left) // spacing_x
                    col = i % cols
                    row = i // cols
                    x = margin_left + col * spacing_x
                    y = content_y + row * row_spacing
                    rect = pygame.Rect(x, y, item_width, item_height)
                    pygame.draw.rect(screen, black, rect, 2)
                    if current_skin == name:
                        pygame.draw.rect(screen, (255, 0, 0), rect, 4)
                    img = skin_images.get(name, player_image)
                    scaled_img = pygame.transform.scale(img, (item_width, item_height))
                    screen.blit(scaled_img, rect.topleft)
                    # Créer un rectangle pour le label sous l'image
                    label_rect = pygame.Rect(x, rect.bottom + 3, item_width, 20)
                    # Utilise la fonction dynamique pour ajuster le texte
                    draw_text_dynamic(screen, name, font_small, black, label_rect)
                    skin_rects[name] = rect
                    i += 1

            # MODE FONDS – affichage des fonds
            elif mode == "fonds":
                fond_items = [("Standard", default_background)]
                if save_data.get("final_screen_viewed", False):
                    fond_items.append(("guerrier", module_backgrounds.get("guerrier", default_background)))
                if "pikachu" in purchased_skins:
                    fond_items.append(("pikachu", module_backgrounds.get("pikachu", default_background)))
                for mod in purchased_modules.keys():
                    if mod not in ["guerrier", "pikachu"]:
                        fond_items.append((mod, module_backgrounds.get(mod, default_background)))
                i = 0
                for name, bg in fond_items:
                    cols = (screen_width - margin_left) // spacing_x
                    col = i % cols
                    row = i // cols
                    x = margin_left + col * spacing_x
                    y = content_y + row * row_spacing
                    rect = pygame.Rect(x, y, item_width, item_height)
                    pygame.draw.rect(screen, black, rect, 2)
                    scaled_bg = pygame.transform.scale(bg, (item_width, item_height))
                    screen.blit(scaled_bg, rect.topleft)
                    label_text = "Standard" if name == "Standard" else name
                    if (name == "Standard" and current_background is None) or \
                       (name != "Standard" and current_background is not None and current_background == module_backgrounds.get(name, default_background)):
                        pygame.draw.rect(screen, (255, 0, 0), rect, 4)
                    label_rect = pygame.Rect(x, rect.bottom + 3, item_width, 20)
                    draw_text_dynamic(screen, label_text, font_small, black, label_rect)
                    fond_rects[name] = rect
                    i += 1

            # MODE DÉCORS – affichage des décors
            elif mode == "decors":
                decor_items = [("Standard", default_decor)]
                if save_data.get("final_screen_viewed", False):
                    decor_items.append(("guerrier", module_floors.get("guerrier", default_decor)))
                if "pikachu" in purchased_skins:
                    decor_items.append(("pikachu", module_floors.get("pikachu", default_decor)))
                for mod in purchased_modules.keys():
                    if mod not in ["guerrier", "pikachu", "poisson_steve"]:
                        decor_items.append((mod, module_floors.get(mod, default_decor)))
                i = 0
                for name, dec in decor_items:
                    cols = (screen_width - margin_left) // spacing_x
                    col = i % cols
                    row = i // cols
                    x = margin_left + col * spacing_x
                    y = content_y + row * row_spacing
                    rect = pygame.Rect(x, y, item_width, item_height)
                    pygame.draw.rect(screen, black, rect, 2)
                    scaled_dec = pygame.transform.scale(dec, (item_width, item_height))
                    screen.blit(scaled_dec, rect.topleft)
                    label_text = "Standard" if name == "Standard" else name
                    if (name == "Standard" and floor_image == default_decor) or \
                       (name != "Standard" and floor_image == module_floors.get(name, default_decor)):
                        pygame.draw.rect(screen, (255, 0, 0), rect, 4)
                    label_rect = pygame.Rect(x, rect.bottom + 3, item_width, 20)
                    draw_text_dynamic(screen, label_text, font_small, black, label_rect)
                    decor_rects[name] = rect
                    i += 1

            # MODE CAPA – affichage des capacités
            elif mode == "capa":
                compartments = []
                compartments.append(("Dash", skin_images.get("herobrine", player_image)))
                if mysterious_unlocked:
                    compartments.append(("Mystère", load_image("imagemario/question_mark.png", True)))
                for name in purchased_skins:
                    if name.lower() not in ["herobrine", "mysterious"]:
                        compartments.append((name.capitalize(), skin_images.get(name, player_image)))
                i = 0
                for label, img in compartments:
                    cols = (screen_width - margin_left) // spacing_x
                    col = i % cols
                    row = i // cols
                    x = margin_left + col * spacing_x
                    y = content_y + row * row_spacing
                    rect = pygame.Rect(x, y, item_width, item_height)
                    pygame.draw.rect(screen, black, rect, 2)
                    if active_capability.lower() == label.lower():
                        pygame.draw.rect(screen, (255, 0, 0), rect, 4)
                    scaled_img = pygame.transform.scale(img, (item_width, item_height))
                    screen.blit(scaled_img, rect.topleft)
                    label_rect = pygame.Rect(x, rect.bottom + 3, item_width, 20)
                    draw_text_dynamic(screen, label, font_small, black, label_rect)
                    capa_rects[label] = rect
                    i += 1

            # Bouton Retour
            back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 60, 200, 50)
            pygame.draw.rect(screen, black, back_rect, 2)
            CosmeticBankScreen.draw_text_fit(screen, "Retour", font_small, black, back_rect)
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if skins_button.collidepoint(pos):
                        mode = "skins"
                    elif fonds_button.collidepoint(pos):
                        mode = "fonds"
                    elif decors_button.collidepoint(pos):
                        mode = "decors"
                    elif capa_button and capa_button.collidepoint(pos):
                        mode = "capa"
                    if back_rect.collidepoint(pos):
                        return
                    if mode == "skins":
                        for name, rect in skin_rects.items():
                            if rect.collidepoint(pos):
                                current_player_image = skin_images.get(name, player_image)
                                current_coin_pack = name
                                current_obstacle_pack = name
                                current_skin = name
                                purchased_skins[name] = name
                                save_data["current_skin"] = current_skin
                                save_data["current_coin_pack"] = current_coin_pack
                                save_data["current_obstacle_pack"] = current_obstacle_pack
                                save_data["purchased_skins"] = purchased_skins
                                SaveManager.save(save_data)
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
                                if label == "Mystère":
                                    MysteryInfoScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                                else:
                                    active_capability = label
                                    print(f"Capacité active sélectionnée : {active_capability}")
                clock.tick(FPS)







def display_guerrier_pack_screen(screen, clock, font_big, font_small, screen_width, screen_height):
    # Bouton "Continuer" centré en bas (positionné à 120 pixels du bas)
    continue_button = pygame.Rect((screen_width - 200) // 2, screen_height - 120, 200, 50)
    running = True
    # Charger la musique (vous pouvez garder ce bloc de chargement ou le déplacer ailleurs)
    try:
        pygame.mixer.music.load(guerrier_music)
    except Exception as e:
        print("Erreur lors du chargement de la musique:", e)

    while running:
        # Effacer l'écran et afficher le fond redimensionné
        screen.fill((0, 0, 0))
        bg_scaled = pygame.transform.smoothscale(guerrier_fond, (screen_width, screen_height))
        screen.blit(bg_scaled, (0, 0))

        # Afficher le message en haut de l'écran avec une marge fixe
        message = "Vous avez débloqué le pack GUERRIER"
        message_surface = font_big.render(message, True, (255, 255, 255))
        screen.blit(message_surface, ((screen_width - message_surface.get_width()) // 2, 30))

        # Ajuster la taille du skin guerrier pour qu'il ne dépasse pas 50% de l'écran
        warrior_img = guerrier_skin
        max_width = screen_width * 0.5
        max_height = screen_height * 0.5
        w, h = warrior_img.get_size()
        scale_factor = min(max_width / w, max_height / h, 1)  # ne pas agrandir si déjà plus petit
        new_size = (int(w * scale_factor), int(h * scale_factor))
        warrior_img_scaled = pygame.transform.smoothscale(warrior_img, new_size)
        warrior_rect = warrior_img_scaled.get_rect(center=(screen_width // 2, screen_height // 2))
        screen.blit(warrior_img_scaled, warrior_rect)

        # Dessiner le bouton "Continuer" centré en bas
        pygame.draw.rect(screen, (0, 0, 0), continue_button, 3)
        button_text = font_small.render("Continuer", True, (0, 0, 0))
        screen.blit(button_text, (continue_button.centerx - button_text.get_width() // 2,
                                   continue_button.centery - button_text.get_height() // 2))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if continue_button.collidepoint(event.pos):
                    running = False
        clock.tick(30)

    # Lancer la musique du pack GUERRIER une fois le pack validé
    pygame.mixer.music.play(-1)


import pygame
import sys
import math
import numpy as np
import os
import json
from pygame.locals import *



class GameIntro:
    def __init__(self, screen_width=800, screen_height=600):
        pygame.init()
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        pygame.display.set_caption("L'Épopée de Geometry Trash")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 24)

        # Initialisation du mixer et lancement de la musique d'intro
        pygame.mixer.init()
        pygame.mixer.music.stop()  # Arrête toute musique en cours
        pygame.mixer.music.load("son_&_music/intro.mp3")
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play(-1)

        # Définition des tailles pour les overlays
        self.overlay_size_hero = (150, 250)
        self.overlay_size_npc = (250, 250)

        # Chargement des images principales utilisées dans l'intro
        self.bg_village = self.load_image("img/plan2_4.gif", (screen_width, screen_height))
        self.bg_boss = self.load_image("img/salle_du_combat_final.gif", (screen_width, screen_height))
        self.hero_img = self.load_image("img/perso2.gif", self.overlay_size_hero)
        self.boss_img = self.load_image("img/sorcier.gif", self.overlay_size_npc)
        self.sage_img = self.load_image("img/vieux_sage.gif", self.overlay_size_npc)

    def load_image(self, path, size=None):
        try:
            image = pygame.image.load(path).convert_alpha()
        except Exception as e:
            print("Erreur au chargement de", path, ":", e)
            sys.exit()
        if size:
            image = pygame.transform.smoothscale(image, size)
        return image

    def convert_to_grayscale(self, surface):
        arr = pygame.surfarray.array3d(surface)
        gray_arr = arr.mean(axis=2, dtype=int)
        gray_arr = np.stack((gray_arr,)*3, axis=-1).astype("uint8")
        new_surface = pygame.surfarray.make_surface(gray_arr)
        return new_surface.convert_alpha()

    def wait_for_click(self):
        while True:
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type in (MOUSEBUTTONDOWN, KEYDOWN):
                    return
            pygame.time.wait(10)

    def slide_screen(self, bg, overlay, text):
        self.screen.blit(bg, (0, 0))
        if overlay:
            overlay_rect = overlay.get_rect(center=(self.screen.get_width() // 2,
                                                    self.screen.get_height() // 2))
            self.screen.blit(overlay, overlay_rect)
        banner_height = 80
        banner = pygame.Surface((self.screen.get_width(), banner_height), pygame.SRCALPHA)
        banner.fill((0, 0, 0, 180))
        self.screen.blit(banner, (0, self.screen.get_height() - banner_height))
        lines = text.split("\n")
        y_offset = self.screen.get_height() - banner_height + 10
        for line in lines:
            text_surface = self.font.render(line, True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(self.screen.get_width() // 2, y_offset))
            self.screen.blit(text_surface, text_rect)
            y_offset += text_surface.get_height() + 5
        pygame.display.flip()
        self.wait_for_click()

    def animate_journey(self):
        hero_x = 100
        hero_y = self.screen.get_height() // 2
        final_x = 700  # Le héros doit atteindre ce bord
        while hero_x < final_x:
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == KEYDOWN and event.key == K_ESCAPE:
                    pygame.quit()
                    sys.exit()
            self.screen.blit(self.bg_village, (0, 0))
            hero_rect = self.hero_img.get_rect(midbottom=(hero_x, hero_y))
            self.screen.blit(self.hero_img, hero_rect)
            instruct = self.font.render("Maintenez le clic pour avancer", True, (255, 255, 255))
            instruct_rect = instruct.get_rect(center=(self.screen.get_width()//2, self.screen.get_height()-40))
            self.screen.blit(instruct, instruct_rect)
            pygame.display.flip()
            if pygame.mouse.get_pressed()[0]:
                hero_x += 1  # Avance pixel par pixel
            self.clock.tick(120)
        self.wait_for_click()

    def transition_petrification(self):
        self.screen.blit(self.bg_boss, (0, 0))
        hero_gray = self.convert_to_grayscale(self.hero_img)
        hero_rect = hero_gray.get_rect(midleft=(20, self.screen_height // 2))
        self.screen.blit(hero_gray, hero_rect)
        boss_rect = self.boss_img.get_rect(midleft=(self.screen_width - 300, self.screen_height // 2 - 50))
        self.screen.blit(self.boss_img, boss_rect)
        banner_height = 80
        banner = pygame.Surface((self.screen_width, banner_height), pygame.SRCALPHA)
        banner.fill((0, 0, 0, 180))
        self.screen.blit(banner, (0, self.screen_height - banner_height))
        message = ("Au seuil de son repaire, le sorcier pétrifie notre héros ! \n"
                   "et déclare : seuls de nombreux triomphes redonneront au guerrier son apparence!!!")
        lines = message.split("\n")
        y_offset = self.screen_height - banner_height + 10
        for line in lines:
            surf = self.font.render(line, True, (255, 255, 255))
            rect = surf.get_rect(center=(self.screen_width // 2, y_offset))
            self.screen.blit(surf, rect)
            y_offset += surf.get_height() + 5
        pygame.display.flip()
        self.wait_for_click()

    def rescue_slide(self):
        sky_fond = self.load_image("imagemario/sky_fond2.png", (self.screen_width, self.screen_height))
        self.screen.blit(sky_fond, (0, 0))
        sage_rect = self.sage_img.get_rect(midleft=(20, int(self.screen_height * 0.66)))
        self.screen.blit(self.sage_img, sage_rect)
        herobrine_img = self.load_image("imagemario/herobrine.png", (175, 175))
        herobrine_rect = herobrine_img.get_rect(midright=(self.screen_width - 20, int(self.screen_height * 0.66)))
        self.screen.blit(herobrine_img, herobrine_rect)
        banner_height = 80
        banner = pygame.Surface((self.screen_width, banner_height), pygame.SRCALPHA)
        banner.fill((0, 0, 0, 180))
        self.screen.blit(banner, (0, self.screen_height - banner_height))
        message = ("Le vieux sage implore Herobrine :\n\"LE VIEUX SAGE: Viens m'aider le village est en danger!!!\"")
        lines = message.split("\n")
        y_offset = self.screen_height - banner_height + 10
        for line in lines:
            surf = self.font.render(line, True, (255, 255, 255))
            rect = surf.get_rect(center=(self.screen_width // 2, y_offset))
            self.screen.blit(surf, rect)
            y_offset += surf.get_height() + 5
        pygame.display.flip()
        self.wait_for_click()

    def display_icons_scene(self):
        num_icons = 7
        margin = 20
        total_margin = (num_icons + 1) * margin
        available_width = self.screen_width - total_margin
        icon_size = int(available_width / num_icons)
        icon_dim = (icon_size, icon_size)

        icon_files = ["Poisson_Steve.png", "Pikachu.png", "mariotime.png",
                      "chicken_jokey.png", "link.png", "amongus.png", "mechaperso.png"]
        icons = [self.load_image("imagemario/" + fname, icon_dim) for fname in icon_files]

        bg = self.load_image("imagemario/sky_fond2.png", (self.screen_width, self.screen_height))
        self.screen.blit(bg, (0, 0))

        center_y = int(self.screen_height * 0.70)
        for i, icon in enumerate(icons):
            x = margin + icon_size // 2 + i * (icon_size + margin)
            icon_rect = icon.get_rect(center=(x, center_y))
            self.screen.blit(icon, icon_rect)

        banner_height = 80
        banner = pygame.Surface((self.screen_width, banner_height), pygame.SRCALPHA)
        banner.fill((0, 0, 0, 180))
        self.screen.blit(banner, (0, self.screen_height - banner_height))

        text = ("HEROBRINE: \n Nous sommes nombreux à vouloir libérer le guerrier et devenir le nouveau héros")
        lines = text.split("\n")
        y_offset = self.screen_height - banner_height + 10
        for line in lines:
            surf = self.font.render(line, True, (255, 255, 255))
            rect = surf.get_rect(center=(self.screen_width // 2, y_offset))
            self.screen.blit(surf, rect)
            y_offset += surf.get_height() + 5

        pygame.display.flip()
        self.wait_for_click()

    def final_slide(self):
        final_bg = self.load_image("imagemario/affiche.jpg", (self.screen_width, self.screen_height))
        self.screen.blit(final_bg, (0, 0))
        banner_height = 80
        banner = pygame.Surface((self.screen_width, banner_height), pygame.SRCALPHA)
        banner.fill((0, 0, 0, 180))
        self.screen.blit(banner, (0, self.screen_height - banner_height))
        message = ("Le grand mystère se pose..."
                   "QUI VA SAUVER NOTRE GUERRIER ?\n PEUT-ETRE TOI, CHER JOUEURS? ATHERNOS COMPTE SUR TOI!!!")
        lines = message.split("\n")
        y_offset = self.screen_height - banner_height + 15
        for line in lines:
            surf = self.font.render(line, True, (255, 255, 255))
            rect = surf.get_rect(center=(self.screen_width // 2, y_offset))
            self.screen.blit(surf, rect)
            y_offset += surf.get_height() + 5
        button_rect = pygame.Rect(self.screen_width // 2 - 100, self.screen_height - banner_height - 60, 200, 50)
        pygame.draw.rect(self.screen, (0, 102, 204), button_rect)
        btn_text = self.font.render("Accéder au jeu", True, (255, 255, 255))
        bt_rect = btn_text.get_rect(center=button_rect.center)
        self.screen.blit(btn_text, bt_rect)
        pygame.display.flip()

        while True:
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == MOUSEBUTTONDOWN:
                    if button_rect.collidepoint(event.pos):
                        # Met à jour le fichier de sauvegarde indiquant que l'intro a été vue.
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

    def run(self):
        # Slides d'introduction
        self.slide_screen(self.bg_village, None,
                          "Dans le paisible village de Athernos,\nun grand guerrier de légende protégeait les habitants...")
        self.slide_screen(self.bg_village, self.hero_img,
                          "Mais sa gloire fut entachée :\nun sorcier maléfique le provoqua et il dut se battre...")
        self.slide_screen(self.bg_village, self.sage_img,
                          "Le vieux sage présageait l'inéluctable tragédie...\n LE VIEUX SAGE :Le destin réserve bien des surprises, je vais avoir besoin d'aide!")

        # Animation interactive du trajet du héros
        self.animate_journey()

        # Transition de pétrification avec le décor de la salle du boss
        self.transition_petrification()

        # Slide du vieux sage implorant Herobrine
        self.rescue_slide()

        # Scène d'affichage groupé des icônes
        self.display_icons_scene()

        # Écran final avec bouton pour lancer le jeu
        self.final_slide()

        pygame.mixer.music.stop()

        # Lancement du jeu principal (maincode.py)
        main()


        pygame.quit()




import numpy as np
import json

class FinalSequence:
    def __init__(self, screen, clock, fs_font, screen_width, screen_height, fs_save_data, fs_skin_images):
        self.screen = screen
        self.clock = clock
        self.fs_font = fs_font
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.fs_save_data = fs_save_data
        self.fs_skin_images = fs_skin_images

        # Les fonds et images concernant le boss restent inchangés.
        self.fs_bg_final = self.fs_load_image("imagemario/sky_fond2.png", (screen_width, screen_height))
        self.fs_bg_boss = self.fs_load_image("img/salle_du_combat_final.gif", (screen_width, screen_height))
        self.fs_boss_img = self.fs_load_image("img/sorcier.gif", (250, 250))

        # L'image du héros reste toujours la même (perso2.png ou perso2.gif)
        self.fs_hero_img = self.fs_load_image("img/perso2.gif", (150, 250))

        # Pour le champion, on utilise deux images différentes selon la phase :
        # - Phase de dépétrification : "sonic - Copie.png"
        # - Phase de combat final : "link2.png"
        self.fs_dep_champion_img = self.fs_load_image("imagemario/sonic - Copie.png", (150, 250))
        self.fs_combat_champion_img = self.fs_load_image("imagemario/link2.png", (150, 250))

    def fs_load_image(self, path, size=None):
        try:
            image = pygame.image.load(path).convert_alpha()
        except Exception as e:
            print("Erreur lors du chargement de", path, ":", e)
            sys.exit()
        if size is not None:
            image = pygame.transform.smoothscale(image, size)
        return image

    def fs_convert_to_grayscale(self, surface):
        arr = pygame.surfarray.array3d(surface)
        gray_arr = arr.mean(axis=2, dtype=int)
        gray_arr = np.stack((gray_arr,)*3, axis=-1).astype("uint8")
        new_surface = pygame.surfarray.make_surface(gray_arr)
        return new_surface.convert_alpha()

    def fs_wait_for_click(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type in (pygame.MOUSEBUTTONDOWN, pygame.KEYDOWN):
                    return
            pygame.time.wait(10)

    def depetrification_scene_fs(self):
        # Phase 1 : le héros pétrifié via conversion en niveaux de gris de l'image du héros
        hero_gray = self.fs_convert_to_grayscale(self.fs_hero_img)
        self.screen.blit(self.fs_bg_final, (0, 0))
        hero_rect = hero_gray.get_rect(midleft=(100, self.screen_height // 2))
        self.screen.blit(hero_gray, hero_rect)
        # Affichage du champion via "sonic - Copie.png"
        champion_rect = self.fs_dep_champion_img.get_rect(midright=(self.screen_width - 100, self.screen_height // 2))
        self.screen.blit(self.fs_dep_champion_img, champion_rect)

        # Bandeau narratif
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

        # Phase 2 : le héros retrouve ses couleurs, et le champion passe à "link2.png"
        self.screen.blit(self.fs_bg_final, (0, 0))
        hero_rect = self.fs_hero_img.get_rect(midleft=(100, self.screen_height // 2))
        self.screen.blit(self.fs_hero_img, hero_rect)
        self.screen.blit(self.fs_dep_champion_img, champion_rect)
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
        hero_x = 100
        champion_x = self.screen_width - 150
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
            if hero_x < boss_x - 150:
                hero_x += 2
            if champion_x > boss_x + 150:
                champion_x -= 2
            boss_rect = self.fs_boss_img.get_rect(center=(boss_x, boss_y))
            self.screen.blit(self.fs_boss_img, boss_rect)
            hero_rect = self.fs_hero_img.get_rect(midbottom=(hero_x, hero_y))
            self.screen.blit(self.fs_hero_img, hero_rect)
            champion_rect = self.fs_combat_champion_img.get_rect(midbottom=(champion_x, hero_y))
            self.screen.blit(self.fs_combat_champion_img, champion_rect)
            banner = pygame.Surface((self.screen_width, 80), pygame.SRCALPHA)
            banner.fill((0, 0, 0, 180))
            self.screen.blit(banner, (0, self.screen_height - 80))
            battle_txt = self.fs_font.render("L'alliance se forme pour vaincre le boss!", True, (255, 255, 255))
            self.screen.blit(battle_txt, battle_txt.get_rect(center=(self.screen_width // 2, self.screen_height - 40)))
            pygame.display.flip()
            self.clock.tick(120)
            if hero_x >= boss_x - 150 and champion_x <= boss_x + 150:
                battle_in_progress = False
        for _ in range(30):
            self.screen.fill((0, 0, 0))
            vic_txt = self.fs_font.render("Victoire!", True, (255, 215, 0))
            self.screen.blit(vic_txt, vic_txt.get_rect(center=(self.screen_width // 2, self.screen_height // 2)))
            pygame.display.flip()
            self.clock.tick(10)
        self.fs_wait_for_click()

    def credits_slide_fs(self):
        bg_fs = self.fs_load_image("imagemario/affiche.jpg", (self.screen_width, self.screen_height))
        self.screen.blit(bg_fs, (0, 0))
        banner_height = 120
        banner = pygame.Surface((self.screen_width, banner_height), pygame.SRCALPHA)
        banner.fill((0, 0, 0, 200))
        self.screen.blit(banner, (0, self.screen_height - banner_height))
        credits = ("Bat2.0 = Réalisateur en chef - images et codes\n"
                   "Merci aux bêtas testeurs : Lion Fort, Paulo,\n Paleomath, Juju, Alex et le groupe DGLM\n"
                   "Merci d'avoir joué!")
        y = self.screen_height - banner_height + 10
        for line in credits.split("\n"):
            txt = self.fs_font.render(line, True, (255, 255, 255))
            self.screen.blit(txt, txt.get_rect(center=(self.screen_width // 2, y)))
            y += txt.get_height() + 5
        pygame.display.flip()
        self.fs_wait_for_click()

    def run_final_sequence(self):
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




class GameLibrary:
    def __init__(self, x, y, width, height, font, screen, clock, screen_width, screen_height, save_data, skin_images):
        self.rect = pygame.Rect(x, y, width, height)
        self.font = font
        self.margin = 10
        self.title_height = 30
        col1_buttons = [
            {"label": "Version Bug", "script": "version_bugge.py"},
            {"label": "Version 1.1", "script": "module2.py"},
            {"label": "Version 1.1", "script": "verionalpha1.py"},
            {"label": "Version 1.3", "script": "guliguligumwatalingangou.py"},
            {"label": "Version 1.5", "script": "essaie.py"},
            {"label": "Version 1.6", "script": "maincode - Copie.py"}
        ]
        col2_buttons = [
            {"label": "MARIO 1.0", "script": "module1.py"},
            {"label": "MARIO 1.1", "script": "module3.py"},
            {"label": "MARIO BROS", "script": "module1_1.py"},
            {"label": "GUERRIER GAME", "script": "code_jeu_cool.py"},
            {"label": "Histoire du jeu", "script": "intro.py"}
        ]
        self.buttons = [{"col": 1, **btn} for btn in col1_buttons] + \
                       [{"col": 2, **btn} for btn in col2_buttons]
        if save_data.get("final_screen_viewed", False):
            self.buttons.append({
                "col": 1,
                "label": "Portail Final",
                "callback": lambda: FinalSequence(screen, clock, font, screen_width, screen_height, save_data, skin_images).run_final_sequence()
            })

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
                new_btn = {"rect": btn_rect, "label": btn["label"]}
                if "callback" in btn:
                    new_btn["callback"] = btn["callback"]
                elif "script" in btn:
                    new_btn["script"] = btn["script"]
                self.buttons_rect.append(new_btn)
    def draw(self, screen):
        pygame.draw.rect(screen, (220, 220, 220), self.rect)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 2)
        title_surface = self.font.render("Bibliothèque des jeux", True, (0, 0, 0))
        screen.blit(title_surface, (self.rect.x + self.margin, self.rect.y + self.margin))
        for btn in self.buttons_rect:
            rect = btn["rect"]
            pygame.draw.rect(screen, (180, 180, 180), rect)
            pygame.draw.rect(screen, (0, 0, 0), rect, 2)
            text_surface = self.font.render(btn["label"], True, (0, 0, 0))
            screen.blit(text_surface, (rect.x + 5, rect.y + 5))
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            for btn in self.buttons_rect:
                if btn["rect"].collidepoint(event.pos):
                    if "callback" in btn:
                        btn["callback"]()
                    elif "script" in btn:
                        os.system("python " + btn["script"])

    def display(self, screen):
        running = True
        clock_local = pygame.time.Clock()
        while running:
            screen.fill((255, 255, 255))
            self.draw(screen)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_event(event)
                    # Vous pouvez décider de rester sur cet écran ou le fermer après un clic.
                    running = False
            clock_local.tick(30)




class GameplayScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        gameplay_text = (
            "BUT DU JEU :\n"
            "   Eviter les obstacles pour finir les niveaux\n"
            "   et collecter des pièces\n\n"
            "COMMANDES :\n"
            "    ESPACE : Sauter\n"
            "    E : Dash (accélération), attention cooldown de 2 secondes\n"
            "    P : Pause\n\n"
            "SYSTÈME DE PIÈCES :\n"
            "    Les pièces sont collectées pour acheter des cosmétiques\n"
            "    dans la BOUTIQUE. Il y a des packs et de simples skins\n\n"
        )
        retour_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 80, 200, 50)

        while True:
            screen.fill((50, 50, 50))
            title = font_big.render("Gameplay", True, (255, 255, 255))
            screen.blit(title, (screen_width // 2 - title.get_width() // 2, 20))
            text_rect = pygame.Rect(50, 100, screen_width - 100, screen_height - 200)
            GameplayScreen.draw_multiline_text(screen, gameplay_text, font_small, (255, 255, 255), text_rect)
            pygame.draw.rect(screen, (255, 255, 255), retour_rect, 2)
            draw_text_fit(screen, "Retour", font_small, (255, 255, 255), retour_rect)
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if retour_rect.collidepoint(event.pos):
                        return
            clock.tick(30)

    @staticmethod
    def draw_multiline_text(surface, text, font, color, rect):
        lines = text.split("\n")
        line_height = font.get_linesize()
        y_offset = rect.top
        for line in lines:
            rendered = font.render(line, True, color)
            surface.blit(rendered, (rect.left, y_offset))
            y_offset += line_height + 4


class CreditsScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        while True:
            screen.fill(sky_blue)
            title = font_big.render("Crédits", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 50))
            # Affichage des crédits
            for i, credit in enumerate(["Créateur 1 : Lion Fort", "Créateur 2 : bat2.0", "Créateur 3 : paulo"]):
                text = font_small.render(credit, True, black)
                screen.blit(text, ((screen_width - text.get_width()) // 2, 150 + i * (text.get_height() + 10)))
            # Bouton Retour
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
import pygame

class Player:
    def __init__(self, x, y, size, image):
        self.size = size
        self.rect = pygame.Rect(x, y, size, size)
        self.image = pygame.transform.scale(image, (size, size))
        self.original_image = self.image.copy()

        # Attribut pour l'invulnérabilité (utilisé dans les collisions)
        self.immunity_end_time = 0

        # Mouvements et physique
        self.velocity_y = 0
        self.jump_count = 0
        self.jump_limit = 3

        # Vies
        self.lives = 1

        # Gestion du dash (déplacement rapide)
        self.last_dash_time = -2000
        self.is_dashing = False
        self.dash_distance = 5 * size
        self.dash_height = 15
        self.dash_duration = 500  # en ms
        self.dash_start_time = 0
        self.dash_initial_x = self.rect.x
        self.dash_initial_y = self.rect.y
        self.dash_target_x = None
        self.dash_target_y = None

        # États temporaires (capacités activées)
        self.phase_active = False
        self.phase_end_time = 0
        self.original_alpha = 255
        self.amongus_last_time = -10000

        self.pikachu_phase_active = False
        self.pikachu_phase_end_time = 0
        self.pikachu_last_time = -10000

        # Capacité passive "Poisson_Steve" : attirer les pièces proches
        self.poisson_phase_active = False
        self.poisson_passive_radius = 75

        # Charge Kirby (pour déclencher un bonus de vies)
        self.kirby_charge = 0

        # Capacité Mecha
        self.mecha_active = False
        self.last_mecha_time = -5000
        self.mecha_start_time = 0
        self.ignore_platforms_end_time = 0
        self.mecha_descend = False
        self.mecha_fire_pending = False

        # Capacité "Shield Charge" pour le Guerrier
        self.shield_charge_active = False
        self.shield_charge_start_time = 0
        self.shield_charge_duration = 250  # ms
        self.charge_speed_multiplier = 1.5
        self.max_shield_charges = 3
        self.current_shield_charges = self.max_shield_charges
        self.shield_charge_recharge_time = 4000  # ms
        self.last_shield_recharge_time = pygame.time.get_ticks()
        self.shield_e_released = True

        # Gestion de certaines collisions ou délais
        self.obstacle_pause_end = 0

    def handle_event(self, event, current_time):
        global active_capability
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e and active_capability.lower() == "guerrier":
                if self.shield_e_released:
                    self.shield_e_released = False
                    self.trigger_shield_charge(current_time)
            elif event.key == pygame.K_SPACE:
                if self.shield_charge_active:
                    self.shield_charge_active = False
                    self.velocity_y = -15
                    self.jump_count += 1
                elif self.jump_count < self.jump_limit:
                    multiplier = 2 if active_capability.lower() == "mario" else 1
                    self.velocity_y = -15 * multiplier
                    self.jump_count += 1
            elif event.key == pygame.K_e:
                cap = active_capability.lower()
                if cap == "amongus":
                    self.trigger_amongus_phase(current_time)
                elif cap == "pikachu":
                    self.trigger_pikachu_shock(current_time)
                elif cap == "poisson_steve":
                    print("Poisson_Steve est une capacité passive.")
                elif cap in ["dash", "sonic"]:
                    multiplier = 2 if cap == "sonic" else 1
                    self.trigger_dash(current_time, multiplier)
                elif cap == "mecha":
                    self.trigger_mecha_ability(current_time)
                elif cap == "link":
                    self.trigger_link_boost(current_time)
                elif cap == "zelda":
                    self.trigger_zelda_shield(current_time)
                elif cap == "mario":
                    self.trigger_dash(current_time, 1)
                elif cap == "kirby":
                    self.trigger_kirby_charge(current_time)
                elif cap in ["chicken", "steve"]:
                    self.trigger_dash(current_time, 1)
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_e:
                self.shield_e_released = True

    def update(self, gravity, ground_level, platforms, current_time):
        if self.current_shield_charges < self.max_shield_charges:
            if current_time - self.last_shield_recharge_time >= self.shield_charge_recharge_time:
                self.current_shield_charges += 1
                self.last_shield_recharge_time = current_time
                print(f"Recharge: {self.current_shield_charges}/{self.max_shield_charges}")

        if self.shield_charge_active:
            charge_speed = 20 * self.charge_speed_multiplier
            self.rect.x += charge_speed
            if current_time >= self.shield_charge_start_time + self.shield_charge_duration:
                self.shield_charge_active = False

        if self.is_dashing:
            progress = (current_time - self.dash_start_time) / self.dash_duration
            if progress >= 1:
                self.is_dashing = False
            else:
                new_x = self.dash_initial_x + progress * (self.dash_target_x - self.dash_initial_x)
                new_y = self.dash_initial_y + progress * (self.dash_target_y - self.dash_initial_y)
                self.rect.x = int(new_x)
                self.rect.y = int(new_y)
                return

        self.velocity_y += gravity
        self.rect.y += int(self.velocity_y)
        if self.rect.bottom >= ground_level:
            self.rect.bottom = ground_level
            self.velocity_y = 0
            self.jump_count = 0

        for plat in platforms:
            if not (self.mecha_active and current_time < self.ignore_platforms_end_time):
                if self.velocity_y > 0 and self.rect.colliderect(plat.rect) and \
                   (self.rect.bottom - int(self.velocity_y) <= plat.rect.top + 5):
                    self.rect.bottom = plat.rect.top
                    self.velocity_y = 0
                    self.jump_count = 0

        if self.phase_active and current_time >= self.phase_end_time:
            self.phase_active = False
            self.image.set_alpha(self.original_alpha)
        if self.pikachu_phase_active and current_time >= self.pikachu_phase_end_time:
            self.pikachu_phase_active = False

        cap = active_capability.lower()
        if cap == "poisson_steve":
            self.poisson_phase_active = True
            self.jump_limit = 4
        elif cap == "miku":
            self.poisson_phase_active = False
            self.jump_limit = 5
        elif cap == "amongus":
            self.jump_limit = 3
        else:
            self.poisson_phase_active = False
            self.jump_limit = 3

        self.kirby_charge = min(self.kirby_charge + 0.15, 100)

    def draw(self, surface, cam_offset=0):
        surface.blit(self.image, (self.rect.x - cam_offset, self.rect.y))
        if active_capability.lower() == "kirby":
            bar_width = self.rect.width
            bar_height = 5
            fill = int((self.kirby_charge / 100) * bar_width)
            bar_rect = pygame.Rect(self.rect.x - cam_offset, self.rect.y + self.rect.height, bar_width, bar_height)
            fill_rect = pygame.Rect(self.rect.x - cam_offset, self.rect.y + self.rect.height, fill, bar_height)
            pygame.draw.rect(surface, (50, 205, 50), fill_rect)
            pygame.draw.rect(surface, (255, 255, 255), bar_rect, 1)

    def trigger_dash(self, current_time, multiplier=1):
        if not self.is_dashing and (current_time - self.last_dash_time >= 2000):
            self.is_dashing = True
            self.last_dash_time = current_time
            self.dash_start_time = current_time
            self.dash_initial_x, self.dash_initial_y = self.rect.x, self.rect.y
            self.dash_target_x = self.rect.x + self.dash_distance * multiplier
            self.dash_target_y = max(self.rect.y - self.dash_height, 0)

    def trigger_link_boost(self, current_time):
        if current_time - self.last_dash_time >= 2000:
            self.rect.x += 50

    def trigger_zelda_shield(self, current_time):
        if current_time - getattr(self, "zelda_shield_last_time", -10000) >= 10000:
            self.immunity_end_time = current_time + 2000
            self.zelda_shield_last_time = current_time
            print("Bouclier Zelda activé pour 2 sec!")
        else:
            print("Bouclier Zelda en cooldown.")

    def trigger_mecha_ability(self, current_time):
        cooldown = 5000
        if current_time - self.last_mecha_time < cooldown:
            print("Capacité Mecha en cooldown.")
            return
        self.last_mecha_time = current_time
        self.mecha_active = True
        self.mecha_start_time = current_time
        self.ignore_platforms_end_time = current_time + 1000
        self.mecha_descend = True
        self.mecha_fire_pending = False
        self.immunity_end_time = current_time + 1000
        print("Capacité Mecha activée : descente initiée.")

    def trigger_kirby_charge(self, current_time):
        if self.kirby_charge >= 100:
            self.lives += 2
            self.kirby_charge = 0
            print("Capacité Kirby activée : +2 vies!")
        else:
            print("Charge Kirby insuffisante.")

    def trigger_amongus_phase(self, current_time):
        if current_time - self.amongus_last_time < 10000:
            print("Capacité Amongus en cooldown!")
            return
        self.amongus_last_time = current_time
        self.phase_active = True
        self.phase_end_time = current_time + 2000
        self.original_alpha = self.image.get_alpha() or 255
        self.image.set_alpha(150)
        print("Phase Amongus activée pour 2 sec.")

    def trigger_pikachu_shock(self, current_time):
        cooldown = 10000
        if current_time - self.pikachu_last_time < cooldown:
            print("Capacité Pikachu en cooldown!")
            return
        self.pikachu_last_time = current_time
        self.pikachu_phase_active = True
        self.pikachu_phase_end_time = current_time + 2000
        print("Choc Pikachu activé pendant 2 sec.")

    def trigger_shield_charge(self, current_time):
        if self.current_shield_charges <= 0:
            print("Aucune charge de Shield Charge disponible!")
            return
        self.current_shield_charges -= 1
        self.shield_charge_active = True
        self.shield_charge_start_time = current_time
        self.immunity_end_time = current_time + self.shield_charge_duration + 500  # 500 ms d'immunité en plus

        print(f"Shield Charge activé ! Charges restantes : {self.current_shield_charges}/{self.max_shield_charges}")

    def apply_poisson_passive(self, coins):
        collected_value = 0
        current_time = pygame.time.get_ticks()
        player_center = pygame.math.Vector2(self.rect.center)
        for coin in coins[:]:
            if not coin.collected:
                coin_center = pygame.math.Vector2(coin.rect.center)
                if player_center.distance_to(coin_center) < self.poisson_passive_radius:
                    coin.collected = True
                    coin.collection_time = current_time
                    collected_value += coin.value
        return collected_value


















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


TOTAL_LEVELS = 12


TOTAL_SKINS = 13    # Nombre total de skins disponibles (à ajuster)


class ProgressionScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        global save_data, purchased_skins

        # Calcul de la progression des niveaux
        levels_list = save_data.get("levels_completed", [False] * 12)
        levels_completed = sum(1 for lvl in levels_list if lvl)
        # Pourcentage de niveaux terminés (sur 12 niveaux)
        levels_percentage = (levels_completed / 12) * 100

        # Progression des skins
        TOTAL_SKINS = 13  # À ajuster selon le nombre total de skins disponibles
        skins_purchased = len(purchased_skins)
        skins_percentage = (skins_purchased / TOTAL_SKINS) * 100 if TOTAL_SKINS else 0

        # Progression des trophées
        trophies = save_data.get("trophies", {})
        trophies_unlocked = len([1 for val in trophies.values() if val])
        TOTAL_TROPHIES = 13  # À ajuster selon le nombre total de trophées disponibles
        trophies_percentage = (trophies_unlocked / TOTAL_TROPHIES) * 100 if TOTAL_TROPHIES else 0

        # Progression totale inclut niveaux, skins et trophées
        total_progress = ((levels_completed + skins_purchased + trophies_unlocked) / (12 + TOTAL_SKINS + TOTAL_TROPHIES)) * 100


        running = True
        while running:
            screen.fill((240, 240, 240))
            title = font_big.render("Progression", True, (0, 0, 0))
            screen.blit(title, ((screen_width - title.get_width()) // 2, 20))

            # Affichage des différentes progressions
            levels_text = font_small.render(
                f"Niveaux terminés : {levels_completed}/12 ({levels_percentage:.1f}%)", True, (0, 0, 0)
            )
            skins_text = font_small.render(
                f"Skins achetés : {skins_purchased}/{TOTAL_SKINS} ({skins_percentage:.1f}%)", True, (0, 0, 0)
            )
            trophies_text = font_small.render(
                f"Trophées : {trophies_unlocked}/{TOTAL_TROPHIES} ({trophies_percentage:.1f}%)", True, (0, 0, 0)
            )
            total_progress_text = font_small.render(
                f"Progression totale : {total_progress:.1f}%", True, (0, 0, 0)
            )


            screen.blit(levels_text, (50, 100))
            screen.blit(skins_text, (50, 150))
            screen.blit(trophies_text, (50, 200))
            screen.blit(total_progress_text, (50, 250))


            # Bouton "Retour" centré en bas
            back_rect = pygame.Rect((screen_width - 150) // 2, screen_height - 80, 150, 50)
            pygame.draw.rect(screen, (0, 0, 0), back_rect, 2)
            rendered_text = font_small.render("Retour", True, (0, 0, 0))
            screen.blit(rendered_text, (back_rect.centerx - rendered_text.get_width() // 2,
                                        back_rect.centery - rendered_text.get_height() // 2))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if back_rect.collidepoint(event.pos):
                        running = False
            clock.tick(30)



import pygame, sys, json, os, random
# --- Variables globales utiles ---


# Par défaut, le mode ordinateur est activé (aucun bouton tactile)
mobile_mode_enabled = False

def toggle_control_mode():
    global mobile_mode_enabled
    mobile_mode_enabled = not mobile_mode_enabled



class TrophyManager:
    TOTAL_TROPHIES = 5  # Nombre requis de trophées pour déclencher l'écran final

    @staticmethod
    def unlock_and_check(trophy_id, screen, clock, font_big, font_small, screen_width, screen_height):
        global save_data
        # Récupère le dictionnaire des trophées depuis la sauvegarde
        trophies = save_data.get("trophies", {})
        # Si le trophée n'est pas encore débloqué, l'afficher et le marquer comme débloqué
        if not trophies.get(trophy_id, False):
            TrophyManager.display_trophy(trophy_id, screen, clock, font_big, font_small, screen_width, screen_height)
            trophies[trophy_id] = True
            save_data["trophies"] = trophies
            SaveManager.save(save_data)

        # Comptage du nombre de trophées débloqués
        unlocked_count = len([v for v in trophies.values() if v])
        if unlocked_count >= TrophyManager.TOTAL_TROPHIES:
            # Tous les trophées requis sont débloqués, on lance l'écran final
            # Avant de lancer le script final
            pygame.mixer.music.stop()


            final_seq = FinalSequence(screen, clock, font, screen_width, screen_height, save_data, skin_images)
            final_seq.run_final_sequence()
            pygame.quit()
            sys.exit()

    @staticmethod
    def display_trophy(trophy_id, screen, clock, font_big, font_small, screen_width, screen_height):
        trophy_images = {
            "amongus": "amongusfin.jpg",
            "chicken": "chickenjockeyfin.jpg",
            "herobrine": "herobrinefin.jpg",
            "kirby": "kirbyfin.jpg",
            "link": "linkfin.jpg",
            "mario": "mario_fin.jpg",
            "mecha": "mechafin.jpg",
            "miku": "mikufin.jpg",
            "pikachu": "PIKAfin.jpg",
            "poisson_steve": "POASSONSTVEfin.jpg",
            "sonic": "sonicfin.jpg",
            "steve": "stevefin.jpg",
            "zelda": "zeldafin.jpg"
        }
        # Si le trophée n'est pas présent dans le dictionnaire, on tente d'utiliser le format genus "trophy_idfin.jpg"
        file_name = trophy_images.get(trophy_id, f"{trophy_id}fin.jpg")
        filepath = os.path.join("imagemario", "images fin", file_name)
        try:
            trophy_img = pygame.image.load(filepath).convert_alpha()
        except Exception as e:
            print(f"Erreur lors du chargement du trophée pour {trophy_id} : {e}")
            return

        # Définition du rectangle du bouton "Retour"
        back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 80, 200, 50)
        running = True
        while running:
            screen.fill((0, 0, 0))
            trophy_scaled = pygame.transform.scale(trophy_img, (screen_width, screen_height - 100))
            screen.blit(trophy_scaled, (0, 0))
            pygame.draw.rect(screen, (255, 255, 255), back_rect, 2)
            back_text = font_small.render("Retour", True, (255, 255, 255))
            screen.blit(back_text, (back_rect.centerx - back_text.get_width() // 2,
                                      back_rect.centery - back_text.get_height() // 2))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if back_rect.collidepoint(event.pos):
                        running = False
            clock.tick(30)

import pygame, os, sys

# --- Fonctions utilitaires requises ---

def confirm_new_game_overwrite(screen, clock, font_small, screen_width, screen_height):
    running = True
    new_game_button = pygame.Rect((screen_width - 250) // 2, screen_height // 2 + 20, 100, 50)
    cancel_button = pygame.Rect((screen_width + 50) // 2, screen_height // 2 + 20, 100, 50)
    while running:
        screen.fill((200, 200, 200))
        message = "Êtes-vous sûrs de vouloir supprimer votre sauvegarde ?"
        msg_surface = font_small.render(message, True, (0, 0, 0))
        msg_x = (screen_width - msg_surface.get_width()) // 2
        msg_y = (screen_height - msg_surface.get_height()) // 2 - 40
        screen.blit(msg_surface, (msg_x, msg_y))
        # Bouton "Nouvelle Partie"
        pygame.draw.rect(screen, (0, 180, 0), new_game_button)
        new_game_text = font_small.render("Nouvelle Partie", True, (255, 255, 255))
        new_game_text_x = new_game_button.centerx - new_game_text.get_width() // 2
        new_game_text_y = new_game_button.centery - new_game_text.get_height() // 2
        screen.blit(new_game_text, (new_game_text_x, new_game_text_y))
        # Bouton "Annuler"
        pygame.draw.rect(screen, (180, 0, 0), cancel_button)
        cancel_text = font_small.render("Annuler", True, (255, 255, 255))
        cancel_text_x = cancel_button.centerx - cancel_text.get_width() // 2
        cancel_text_y = cancel_button.centery - cancel_text.get_height() // 2
        screen.blit(cancel_text, (cancel_text_x, cancel_text_y))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                if new_game_button.collidepoint(pos):
                    return True
                elif cancel_button.collidepoint(pos):
                    return False
        clock.tick(30)
    return False

def reset_game_data():
    # Exemple de remise à zéro des données du jeu
    global saved_coins, purchased_skins, purchased_modules, current_skin, current_coin_pack, current_obstacle_pack, active_capability, save_data
    saved_coins = 0
    purchased_skins = {"herobrine": "herobrine"}
    purchased_modules = {}
    current_skin = "herobrine"
    current_coin_pack = "base"
    current_obstacle_pack = "base"
    active_capability = "Dash"
    save_data = SaveManager.DEFAULT_DATA.copy()
    SaveManager.save(save_data)

def display_trophies_collection(screen, clock, font_big, font_small, screen_width, screen_height, save_data):
    trophy_images = {
         "amongus": "amongusfin.jpg",
         "chicken": "chickenjockeyfin.jpg",
         "herobrine": "herobrinefin.jpg",
         "kirby": "kirbyfin.jpg",
         "link": "linkfin.jpg",
         "mario": "mario_fin.jpg",
         "mecha": "mechafin.jpg",
         "miku": "mikufin.jpg",
         "pikachu": "PIKAfin.jpg",
         "poisson_steve": "POASSONSTVEfin.jpg",
         "sonic": "sonicfin.jpg",
         "steve": "stevefin.jpg",
         "zelda": "zeldafin.jpg"
    }
    trophies = save_data.get("trophies", {})
    # Ne garder que les trophées debloqués (True)
    unlocked = [(skin, trophy_images.get(skin, f"{skin}fin.jpg")) for skin, unlocked in trophies.items() if unlocked]

    running = True
    margin = 20
    thumb_size = 150
    while running:
        screen.fill((50, 50, 50))
        cols = max(1, (screen_width - margin) // (thumb_size + margin))
        for index, (skin, filename) in enumerate(unlocked):
            row = index // cols
            col = index % cols
            x = margin + col * (thumb_size + margin)
            y = margin + row * (thumb_size + margin)
            filepath = os.path.join("imagemario", "images fin", filename)
            try:
                img = pygame.image.load(filepath).convert_alpha()
                thumb = pygame.transform.scale(img, (thumb_size, thumb_size))
                screen.blit(thumb, (x, y))
                text = font_small.render(skin.capitalize(), True, (255, 255, 255))
                screen.blit(text, (x + (thumb_size - text.get_width()) // 2, y + thumb_size + 5))
            except Exception as e:
                print(f"Erreur lors du chargement du trophée {skin}: {e}")
        # Bouton Retour
        back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 80, 200, 50)
        pygame.draw.rect(screen, (255, 255, 255), back_rect, 2)
        back_text = font_small.render("Retour", True, (255, 255, 255))
        screen.blit(back_text, (back_rect.centerx - back_text.get_width()//2, back_rect.centery - back_text.get_height()//2))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and back_rect.collidepoint(event.pos):
                running = False
        clock.tick(30)

# --- Classe OptionsScreen modifiée ---

class OptionsScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        global mobile_mode_enabled, save_data

        # Liste des options centrales (vous devez disposer des classes appelées)
        options = [
            ("Gameplay", lambda: GameplayScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)),
            ("Bibliothèque", lambda: GameLibrary(10, 10, 350, 200, font_small).display(screen)),
            ("Crédits", lambda: CreditsScreen.display(screen, clock, font_big, font_small, screen_width, screen_height))
        ]
        button_width = 300
        button_height = 50
        spacing = 20
        total_height = len(options) * (button_height + spacing) - spacing
        start_y = (screen_height - total_height) // 2

        buttons = []
        for i, (label, callback) in enumerate(options):
            rect = pygame.Rect((screen_width - button_width) // 2,
                               start_y + i * (button_height + spacing),
                               button_width,
                               button_height)
            buttons.append((rect, label, callback))

        running = True
        while running:
            screen.fill((220, 220, 220))
            title = font_big.render("Réglages", True, (0, 0, 0))
            screen.blit(title, ((screen_width - title.get_width()) // 2, 30))

            # Bouton "Compte" en haut à droite
            compte_rect = pygame.Rect(screen_width - 220, 10, 200, 40)
            pygame.draw.rect(screen, (0, 0, 0), compte_rect, 2)
            player_name = save_data.get("player_name", "Compte")
            compte_text = font_small.render("Compte : " + player_name, True, (0, 0, 0))
            screen.blit(compte_text, (compte_rect.centerx - compte_text.get_width() // 2,
                                       compte_rect.centery - compte_text.get_height() // 2))

            # Bouton "Contrôles" en haut à gauche
            control_rect = pygame.Rect(10, 10, 180, 40)
            control_color = (0, 0, 255) if mobile_mode_enabled else (255, 0, 0)
            pygame.draw.rect(screen, control_color, control_rect)
            control_text = font_small.render("Contrôles", True, (0, 0, 0))
            screen.blit(control_text, (control_rect.centerx - control_text.get_width() // 2,
                                       control_rect.centery - control_text.get_height() // 2))

            # Affichage des boutons d'options centrales
            for rect, label, _ in buttons:
                pygame.draw.rect(screen, (0, 0, 0), rect, 2)
                btn_text = font_small.render(label, True, (0, 0, 0))
                screen.blit(btn_text, (rect.centerx - btn_text.get_width() // 2,
                                       rect.centery - btn_text.get_height() // 2))

            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if compte_rect.collidepoint(pos):
                        ret = OptionsScreen.compte_placeholder(screen, clock, font_big, font_small, screen_width, screen_height)
                        if ret == "new_game":
                            return "new_game"
                    elif control_rect.collidepoint(pos):
                        mobile_mode_enabled = not mobile_mode_enabled
                    else:
                        for rect, label, callback in buttons:
                            if rect.collidepoint(pos):
                                callback()
                                running = False
            clock.tick(30)
        return None

    @staticmethod
    def compte_placeholder(screen, clock, font_big, font_small, screen_width, screen_height):

        global save_data
        new_game_btn = pygame.Rect((screen_width - 200) // 2, screen_height // 2 - 70, 200, 50)
        progression_btn = pygame.Rect((screen_width - 200) // 2, screen_height // 2, 200, 50)
        retour_btn = pygame.Rect((screen_width - 200) // 2, screen_height // 2 + 140, 200, 50)
        trophies_btn = pygame.Rect((screen_width - 200) // 2, screen_height // 2 + 70, 200, 50)

        running = True
        while running:
            screen.fill((200, 200, 200))
            header_text = font_big.render("Compte : " + save_data.get("player_name", "Invité"), True, (0, 0, 0))
            screen.blit(header_text, ((screen_width - header_text.get_width()) // 2, 50))

            # Bouton "Nouvelle Partie"
            pygame.draw.rect(screen, (0, 0, 0), new_game_btn, 2)
            new_game_txt = font_small.render("Nouvelle Partie", True, (0, 0, 0))
            screen.blit(new_game_txt, (new_game_btn.centerx - new_game_txt.get_width() // 2,
                                       new_game_btn.centery - new_game_txt.get_height() // 2))

            # Bouton "Progression"
            pygame.draw.rect(screen, (0, 0, 0), progression_btn, 2)
            prog_txt = font_small.render("Progression", True, (0, 0, 0))
            screen.blit(prog_txt, (progression_btn.centerx - prog_txt.get_width() // 2,
                                   progression_btn.centery - prog_txt.get_height() // 2))

            # Bouton "Trophées"
            pygame.draw.rect(screen, (0, 0, 0), trophies_btn, 2)
            trophies_txt = font_small.render("Trophées", True, (0, 0, 0))
            screen.blit(trophies_txt, (trophies_btn.centerx - trophies_txt.get_width() // 2,
                                       trophies_btn.centery - trophies_txt.get_height() // 2))

            # Bouton "Retour"
            pygame.draw.rect(screen, (0, 0, 0), retour_btn, 2)
            retour_txt = font_small.render("Retour", True, (0, 0, 0))
            screen.blit(retour_txt, (retour_btn.centerx - retour_txt.get_width() // 2,
                                     retour_btn.centery - retour_txt.get_height() // 2))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if new_game_btn.collidepoint(pos):
                        if confirm_new_game_overwrite(screen, clock, font_small, screen_width, screen_height):
                            print("Nouvelle Partie confirmée")
                            reset_game_data()
                            pygame.quit()
                            sys.exit()
                    elif progression_btn.collidepoint(pos):
                        ProgressionScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                    elif trophies_btn.collidepoint(pos):
                        display_trophies_collection(screen, clock, font_big, font_small, screen_width, screen_height, save_data)
                    elif retour_btn.collidepoint(pos):
                        return None
            clock.tick(30)
        return None







def reset_game_data():
    global saved_coins, purchased_skins, purchased_modules, current_skin, current_coin_pack, current_obstacle_pack, active_capability, save_data
    # Réinitialisation des pièces
    saved_coins = 0
    # Réinitialisation des achats cosmétiques aux valeurs par défaut
    purchased_skins = {"herobrine": "herobrine"}
    purchased_modules = {}
    # Réinitialisation des variables d'apparence
    current_skin = "herobrine"
    current_coin_pack = "base"
    current_obstacle_pack = "base"
    active_capability = "Dash"
    # Réinitialiser la sauvegarde globale en y recopiant les valeurs par défaut
    save_data = SaveManager.DEFAULT_DATA.copy()





class MainMenu:
    @staticmethod
    def display(screen, clock, font_big, font_small, best_score, screen_width, screen_height):
        # Lancer la musique du menu
        play_main_menu_music()

        # Boutons du coin supérieur droit : seuls Boutique et Cosmétiques
        shop = pygame.Rect(screen_width - 160, 10, 140, 40)
        cosmetic = pygame.Rect(screen_width - 160, 60, 140, 40)

        # Bouton Options dans le coin supérieur gauche
        options_button = pygame.Rect(10, 10, 180, 50)

        # Zone de sélection des niveaux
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
            # Choix du fond selon la zone sélectionnée
            if selected_zone == "tutoriel":
                screen.blit(tutorial_bg, (0, 0))
            elif selected_zone == "naturel":
                screen.blit(naturel_bg, (0, 0))
            elif selected_zone == "bouillant":
                screen.blit(bouillant_bg, (0, 0))
            elif selected_zone == "dev4":
                screen.blit(dev4_bg, (0, 0))
            else:
                screen.fill((135, 206, 235))

            # Affichage du titre et du meilleur score
            title = font_big.render("Geometry Trash", True, (0, 0, 0))
            screen.blit(title, ((screen_width - title.get_width()) // 2, 20))
            best_text = font_small.render(f"Meilleur score : {best_score}", True, (0, 0, 0))
            screen.blit(best_text, ((screen_width - best_text.get_width()) // 2, 80))

            # Dessiner le bouton Options
            pygame.draw.rect(screen, (180, 180, 180), options_button)
            pygame.draw.rect(screen, (0, 0, 0), options_button, 2)
            draw_text_fit(screen, "Réglages", font_small, (0, 0, 0), options_button)

            # Boutons Boutique et Cosmétiques
            pygame.draw.rect(screen, (0, 0, 0), shop, 2)
            draw_text_fit(screen, "Boutique", font_small, (0, 0, 0), shop)
            pygame.draw.rect(screen, (0, 0, 0), cosmetic, 2)
            draw_text_fit(screen, "Cosmétiques", font_small, (0, 0, 0), cosmetic)

            # Zones de sélection des niveaux
            zones = [
                (zone_tutoriel, "Tutoriel", "tutoriel"),
                (zone_naturel, "Mode Naturel", "naturel"),
                (zone_bouillant, "Bouillant", "bouillant"),
                (zone_dev4, "Duels", "dev4")
            ]
            for rect, label, zone_id in zones:
                pygame.draw.rect(screen, (0, 0, 0), rect, 2)
                draw_text_fit(screen, label, font_small, (0, 0, 0), rect)
                if selected_zone == zone_id:
                    pygame.draw.rect(screen, (255, 0, 0), rect, 4)

            # Boutons de niveaux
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
                pygame.draw.rect(screen, (0, 0, 0), rect, 2)
                draw_text_fit(screen, label, font_small, (0, 0, 0), rect)
            pygame.display.flip()

            # Gestion des événements
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    # Boutons du coin supérieur droit
                    if shop.collidepoint(pos):
                        ShopScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                        continue
                    elif cosmetic.collidepoint(pos):
                        CosmeticBankScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                        continue
                    # Bouton Options
                    if options_button.collidepoint(pos):
                        OptionsScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                        continue
                    # Sélection des zones
                    for rect, _, zone_id in zones:
                        if rect.collidepoint(pos):
                            selected_zone = zone_id
                    # Boutons de niveaux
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
                                    botalfa.main()
                                    pygame.quit(); sys.exit()
                clock.tick(30)



class ShopScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        global saved_coins, purchased_skins, purchased_modules, mysterious_unlocked, save_data
        if "herobrine" not in purchased_skins:
            purchased_skins["herobrine"] = "herobrine"

        page = 1  # Début sur la page 1

        # Coûts page 1
        cost_chicken    = 5      # Skin Chicken Jockey
        cost_link_pack  = 30     # Link Pack
        cost_mecha_pack = 15     # Mecha Pack
        cost_mario_pack = 30     # Mario Pack
        cost_sonic_pack = 30     # Sonic Pack
        cost_zelda_pack = 20     # Zelda Pack
        cost_steve      = 5      # Skin Steve
        cost_miku       = 25     # Pack Miku
        cost_kirby      = 30     # Pack Kirby
        cost_mysterious = 0      # Offre mystérieuse

        # Coûts page 2
        cost_poisson    = 20     # Pack Poisson_Steve
        cost_amongus    = 30     # Pack Amongus
        cost_pikachu    = 30     # Pack Pikachu

        # Rectangles page 1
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

        # Rectangles page 2
        poisson_rect      = pygame.Rect(100, 200, 100, 100)
        amongus_rect      = pygame.Rect(250, 200, 100, 100)
        pikachu_rect      = pygame.Rect(400, 200, 100, 100)

        # Boutons de navigation
        btn_next = pygame.Rect(screen_width - 60, screen_height - 60, 50, 40)
        btn_prev = pygame.Rect(10, screen_height - 60, 50, 40)
        back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 100, 200, 50)
        target_size = (50, 50)
        new_chicken_image = load_image("imagemario/AMCM_Steve.png", True)

        while True:
            screen.fill(sky_blue)
            title = font_big.render("Boutique", True, black)
            screen.blit(title, ((screen_width - title.get_width()) // 2, 50))
            coins_text = font_small.render("Sauvegardées: " + str(saved_coins), True, black)
            screen.blit(coins_text, (10, 10))

            offers = {}
            if page == 1:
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
                if len(purchased_skins) > 1 and not mysterious_unlocked:
                    mysterious_image = load_image("imagemario/question_mark.png", True)
                    offers["mysterious"] = {
                        "cost": cost_mysterious,
                        "rect": mysterious_rect,
                        "image": pygame.transform.scale(mysterious_image, target_size)
                    }
                # Bouton pour passer à la page 2
                pygame.draw.rect(screen, black, btn_next, 2)
                draw_text_fit(screen, ">", font_small, black, btn_next)
            elif page == 2:
                if "poisson_steve" not in purchased_skins:
                    offers["poisson_steve"] = {
                        "cost": cost_poisson,
                        "rect": poisson_rect,
                        "image": pygame.transform.scale(load_image("imagemario/Poisson_Steve.png", True), target_size)
                    }
                if "amongus" not in purchased_skins:
                    offers["amongus"] = {
                        "cost": cost_amongus,
                        "rect": amongus_rect,
                        "image": pygame.transform.scale(load_image("imagemario/amongus.png", True), target_size)
                    }
                if "pikachu" not in purchased_skins:
                    # Modification : utiliser l'image du skin, pas celle des pièces
                    offers["pikachu"] = {
                        "cost": cost_pikachu,
                        "rect": pikachu_rect,
                        "image": pygame.transform.scale(skin_images.get("pikachu", player_image), target_size)
                    }
                # Bouton pour revenir à la page 1
                pygame.draw.rect(screen, black, btn_prev, 2)
                draw_text_fit(screen, "<", font_small, black, btn_prev)

            pygame.draw.rect(screen, black, back_rect, 2)
            draw_text_fit(screen, "Retour", font_small, black, back_rect)

            for key, offer in offers.items():
                screen.blit(offer["image"], offer["rect"].topleft)
                cost_text = font_small.render(str(offer["cost"]), True, black)
                screen.blit(cost_text, (offer["rect"].x, offer["rect"].bottom))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if back_rect.collidepoint(pos):
                        return
                    if page == 1 and btn_next.collidepoint(pos):
                        page = 2
                        continue
                    elif page == 2 and btn_prev.collidepoint(pos):
                        page = 1
                        continue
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
                                elif key == "poisson_steve":
                                    purchased_skins["poisson_steve"] = "poisson_steve"
                                elif key == "amongus":
                                    purchased_skins["amongus"] = "amongus"
                                elif key == "pikachu":
                                    purchased_skins["pikachu"] = "pikachu"
                                # Mise à jour de la sauvegarde globale
                                save_data["purchased_skins"] = purchased_skins
                                save_data["purchased_modules"] = purchased_modules
                                save_data["mysterious_unlocked"] = mysterious_unlocked
                                save_save_data(save_data)
                                del offers[key]
                            else:
                                print("Pas assez de pièces!")
            clock.tick(FPS)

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
        # Récupère la résolution virtuelle définie dans DisplayAdapter
        virtual_width = DisplayAdapter.VIRTUAL_WIDTH
        virtual_height = DisplayAdapter.VIRTUAL_HEIGHT

        # Création de la surface virtuelle
        game_surface = pygame.Surface((virtual_width, virtual_height))

        # Définition des dimensions et des espacements pour les boutons
        btn_width = 150
        btn_height = 50
        spacing = 20
        total_width = btn_width * 3 + spacing * 2
        start_x = (virtual_width - total_width) // 2

        # Alignement vertical identique pour tous les boutons
        y_pos = virtual_height // 2 + 50

        replay_btn = pygame.Rect(start_x, y_pos, btn_width, btn_height)
        menu_btn   = pygame.Rect(start_x + btn_width + spacing, y_pos, btn_width, btn_height)
        quit_btn   = pygame.Rect(start_x + 2 * (btn_width + spacing), y_pos, btn_width, btn_height)

        running = True
        while running:
            game_surface.fill((0, 0, 0))  # Fond noir pour l'écran de Game Over

            # Affichage d'une image Game Over si disponible, sinon affichage du texte
            if 'game_over_image' in globals():
                img = game_over_image
                img_rect = img.get_rect(center=(virtual_width // 2, virtual_height // 2 - 100))
                game_surface.blit(img, img_rect)
            else:
                temp_text = font_big.render("Game Over", True, (255, 255, 255))
                game_surface.blit(temp_text, ((virtual_width - temp_text.get_width()) // 2, virtual_height // 2 - 150))

            # Affichage du score passé en paramètre
            score_txt = font_small.render("Score: " + str(score), True, (255, 255, 255))
            game_surface.blit(score_txt, ((virtual_width - score_txt.get_width()) // 2, virtual_height // 2 - 30))

            # Dessiner les boutons autour du même y_pos
            pygame.draw.rect(game_surface, (255, 255, 255), replay_btn, 2)
            pygame.draw.rect(game_surface, (255, 255, 255), menu_btn, 2)
            pygame.draw.rect(game_surface, (255, 255, 255), quit_btn, 2)

            # Rendu des labels sur les boutons
            replay_text = font_small.render("Rejouer", True, (255, 255, 255))
            menu_text = font_small.render("Menu", True, (255, 255, 255))
            quit_text = font_small.render("Quitter", True, (255, 255, 255))
            game_surface.blit(
                replay_text,
                (replay_btn.x + (btn_width - replay_text.get_width()) // 2,
                 replay_btn.y + (btn_height - replay_text.get_height()) // 2)
            )
            game_surface.blit(
                menu_text,
                (menu_btn.x + (btn_width - menu_text.get_width()) // 2,
                 menu_btn.y + (btn_height - menu_text.get_height()) // 2)
            )
            game_surface.blit(
                quit_text,
                (quit_btn.x + (btn_width - quit_text.get_width()) // 2,
                 quit_btn.y + (btn_height - quit_text.get_height()) // 2)
            )

            # Affichage via l'adaptateur (mise à l'échelle et letterboxing)
            DisplayAdapter.render(game_surface, screen)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = GameOverScreen._static_map_event_pos(event.pos, screen)
                    if replay_btn.collidepoint(pos):
                        return "rejouer"
                    elif menu_btn.collidepoint(pos):
                        return "menu"
                    elif quit_btn.collidepoint(pos):
                        pygame.quit()
                        sys.exit()
            clock.tick(30)

    @staticmethod
    def _static_map_event_pos(real_pos, screen):
        # Convertit les coordonnées de l'écran réel vers celles de la résolution virtuelle
        actual_width, actual_height = screen.get_size()
        scale = min(actual_width / DisplayAdapter.VIRTUAL_WIDTH, actual_height / DisplayAdapter.VIRTUAL_HEIGHT)
        scaled_width = DisplayAdapter.VIRTUAL_WIDTH * scale
        scaled_height = DisplayAdapter.VIRTUAL_HEIGHT * scale
        offset_x = (actual_width - scaled_width) // 2
        offset_y = (actual_height - scaled_height) // 2
        x = (real_pos[0] - offset_x) / scale
        y = (real_pos[1] - offset_y) / scale
        return (x, y)






TOTAL_LEVELS = 14  # Nombre total de niveaux du jeu

import os, pygame, sys

class FinishScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, difficulty, grav, score, screen_width, screen_height):
        # Définition d'une résolution virtuelle (optionnelle)
        virtual_width = 800
        virtual_height = 600

        # Création d'une surface virtuelle
        game_surface = pygame.Surface((virtual_width, virtual_height))
        game_surface.fill((66, 25, 0))  # Fond sombre

        # Définition des dimensions et position des boutons
        btn_width = 150
        btn_height = 50
        spacing = 20
        total_width = btn_width * 3 + spacing * 2
        start_x = (virtual_width - total_width) // 2
        y_pos = virtual_height // 2 + 50

        replay_btn = pygame.Rect(start_x, y_pos, btn_width, btn_height)
        menu_btn   = pygame.Rect(start_x + btn_width + spacing, y_pos, btn_width, btn_height)
        quit_btn   = pygame.Rect(start_x + 2 * (btn_width + spacing), y_pos, btn_width, btn_height)

        # Affichage du titre ou de l'image "You Win!"
        if 'you_win_image' in globals():
            img = you_win_image
            img_rect = img.get_rect(center=(virtual_width // 2, virtual_height // 2 - 100))
            game_surface.blit(img, img_rect)
        else:
            temp_text = font_big.render("You Win!", True, (255, 255, 255))
            game_surface.blit(temp_text, ((virtual_width - temp_text.get_width()) // 2, virtual_height // 2 - 150))

        # Affichage du score
        score_txt = font_small.render("Score: " + str(score), True, (255, 255, 255))
        game_surface.blit(score_txt, ((virtual_width - score_txt.get_width()) // 2, virtual_height // 2 - 30))

        # Récupérer la progression (niveaux terminés) depuis save_data
        global save_data
        levels_list = save_data.get("levels_completed", [False] * 12)
        levels_count = sum(1 for completed in levels_list if completed)
        levels_txt = font_small.render("Niveaux terminés : " + str(levels_count) + "/12", True, (255, 255, 255))
        game_surface.blit(levels_txt, ((virtual_width - levels_txt.get_width()) // 2, virtual_height // 2 + 10))

        # Dessiner les boutons
        pygame.draw.rect(game_surface, (255, 255, 255), replay_btn, 2)
        pygame.draw.rect(game_surface, (255, 255, 255), menu_btn, 2)
        pygame.draw.rect(game_surface, (255, 255, 255), quit_btn, 2)

        replay_text = font_small.render("Rejouer", True, (255, 255, 255))
        menu_text = font_small.render("Menu", True, (255, 255, 255))
        quit_text = font_small.render("Quitter", True, (255, 255, 255))
        game_surface.blit(replay_text, (replay_btn.x + (btn_width - replay_text.get_width()) // 2,
                                        replay_btn.y + (btn_height - replay_text.get_height()) // 2))
        game_surface.blit(menu_text, (menu_btn.x + (btn_width - menu_text.get_width()) // 2,
                                      menu_btn.y + (btn_height - menu_text.get_height()) // 2))
        game_surface.blit(quit_text, (quit_btn.x + (btn_width - quit_text.get_width()) // 2,
                                      quit_btn.y + (btn_height - quit_text.get_height()) // 2))

        # On affiche la surface virtuelle sur l'écran (ici, sans adaptation via DisplayAdapter)
        screen.blit(game_surface, (0, 0))
        pygame.display.flip()

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos  # Si vous utilisez une résolution virtuelle, pensez à mapper pos
                    if replay_btn.collidepoint(pos):
                        return "rejouer"
                    elif menu_btn.collidepoint(pos):
                        return "menu"
                    elif quit_btn.collidepoint(pos):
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
import textwrap
class MysteryInfoScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        # Définition des pages d'information
        page1_text = (
            "Capacités de base :\n\n"
            "- Dash : déplacement standard par E.\n"
            "- Kirby : +5 vies lors de l'activation (appuyez E).\n"
            "- Mario : saut amélioré et +1 vie supplémentaire.\n"
            "- Sonic : Dash x2, dash deux fois plus long.\n"
            "- Link : Boost de vitesse pendant 4 sec (cooldown 2 sec).\n"
            "- Zelda : Mini bouclier actif pendant 2 sec (cooldown 10 sec)."
        )
        page2_text = (
            "Capacités supplémentaires :\n\n"
            "- Miku : Permet 5 sauts au lieu de 3.\n"
            "- Chicken : Pièces doublées et dash basique activé.\n"
            "- Steve : +1 vie tous les 500 points; dash.\n"
            "- Poisson_Steve : Capacité passive qui attire les pièces proches.\n"
            "- Amongus : Transforme temporairement les pièces en vies.\n"
            "- Guerrier : Shield Charge bref avec immunité étendue (+500 ms). \n\n"
            "Utilisez le menu 'Capa' pour sélectionner la capacité souhaitée."
        )
        pages = [page1_text, page2_text]
        current_page = 0

        # Définir une zone de texte (avec marge) pour être sûr que le texte ne dépasse pas
        text_margin = 50
        text_area = pygame.Rect(text_margin, text_margin, screen_width - 2 * text_margin, screen_height - 150)

        # Boutons de navigation
        btn_width, btn_height = 100, 40

        # "Précédent" (affiché si current_page > 0)
        prev_rect = pygame.Rect(20, screen_height - btn_height - 20, btn_width, btn_height)
        # "Suivant" (affiché si current_page < len(pages)-1)
        next_rect = pygame.Rect(screen_width - btn_width - 20, screen_height - btn_height - 20, btn_width, btn_height)
        # "Retour" au centre
        back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - btn_height - 20, 200, btn_height)

        # Nombre maximum de caractères par ligne (pour le textwrap)
        max_chars = 60

        running = True
        while running:
            screen.fill((50, 50, 50))
            # Découpage automatique du texte de la page courante
            lines = []
            for paragraph in pages[current_page].split("\n"):
                wrapped = textwrap.wrap(paragraph, width=max_chars)
                if not wrapped:
                    lines.append("")
                else:
                    lines.extend(wrapped)
            # Affichage des lignes dans la zone text_area
            line_y = text_area.top
            line_spacing = font_small.get_linesize() + 5
            for line in lines:
                # On centre horizontalement chaque ligne
                rendered_line = font_small.render(line, True, (255, 255, 255))
                screen.blit(rendered_line, (text_area.left, line_y))
                line_y += line_spacing

            # Dessiner les boutons en fonction de la page
            if current_page > 0:
                pygame.draw.rect(screen, (255, 255, 255), prev_rect, 2)
                draw_text_fit(screen, "Précédent", font_small, (255, 255, 255), prev_rect)
            if current_page < len(pages) - 1:
                pygame.draw.rect(screen, (255, 255, 255), next_rect, 2)
                draw_text_fit(screen, "Suivant", font_small, (255, 255, 255), next_rect)
            pygame.draw.rect(screen, (255, 255, 255), back_rect, 2)
            draw_text_fit(screen, "Retour", font_small, (255, 255, 255), back_rect)

            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                    pos = getattr(event, "pos", None)
                    # S'il s'agit d'un clic (définir pos)...
                    if pos:
                        if back_rect.collidepoint(pos):
                            return
                        if current_page > 0 and prev_rect.collidepoint(pos):
                            current_page -= 1
                        elif current_page < len(pages) - 1 and next_rect.collidepoint(pos):
                            current_page += 1
                    else:
                        # On autorise également une touche pour la navigation (ex. flèches gauche/droite, Échap)
                        if event.key == pygame.K_ESCAPE:
                            return
                        elif event.key == pygame.K_LEFT and current_page > 0:
                            current_page -= 1
                        elif event.key == pygame.K_RIGHT and current_page < len(pages) - 1:
                            current_page += 1
            clock.tick(30)


class DisplayAdapter:
    VIRTUAL_WIDTH = 800
    VIRTUAL_HEIGHT = 600

    @staticmethod
    def render(virtual_surface, screen):
        actual_width, actual_height = screen.get_size()
        scale = min(actual_width / DisplayAdapter.VIRTUAL_WIDTH, actual_height / DisplayAdapter.VIRTUAL_HEIGHT)
        scaled_width = int(DisplayAdapter.VIRTUAL_WIDTH * scale)
        scaled_height = int(DisplayAdapter.VIRTUAL_HEIGHT * scale)
        scaled_surface = pygame.transform.smoothscale(virtual_surface, (scaled_width, scaled_height))
        offset_x = (actual_width - scaled_width) // 2
        offset_y = (actual_height - scaled_height) // 2
        screen.fill((0, 0, 0))  # Remplissage avec du noir pour les bandes
        screen.blit(scaled_surface, (offset_x, offset_y))
        pygame.display.flip()


# Constantes utiles
FPS = 30
SPEED_THRESHOLD_INCREMENT = 500
OBSTACLE_GAP_MIN = 150
OBSTACLE_GAP_MAX = 400
class Missile:
    def __init__(self, pos, target):
        self.pos = pygame.Vector2(pos)
        self.target = target
        self.speed = 10  # Vous pouvez ajuster la vitesse
        self.radius = 5
        # Calcul initial de la direction
        direction = pygame.Vector2(target.rect.center) - self.pos
        if direction.length_squared() != 0:
            self.velocity = direction.normalize() * self.speed
        else:
            self.velocity = pygame.Vector2(0, 0)

    def update(self):
        if self.target is None:
            return

        target_center = pygame.Vector2(self.target.rect.center)
        to_target = target_center - self.pos
        distance = to_target.length()

        # Si le missile est proche de la cible, le considérer comme touché
        if distance < self.speed:
            self.pos = target_center
            return

        desired = to_target.normalize() * self.speed

        # Augmentez le facteur d'interpolation pour ajuster rapidement la direction
        self.velocity = self.velocity.lerp(desired, 0.3)
        # Optionnel: si la distance est très faible, "snappez" directement la vélocité
        if to_target.length() < 20:
            self.velocity = desired
        self.pos += self.velocity

    def draw(self, surface, cam_offset=0):
        pygame.draw.circle(surface, (255, 0, 0), (int(self.pos.x - cam_offset), int(self.pos.y)), self.radius)

    def has_hit_target(self):
        if self.target:
            # Vérifie que le missile est suffisamment proche de la cible.
            distance = pygame.Vector2(self.target.rect.center).distance_to(self.pos)
            return distance < (self.radius + 5)
        return False

class OptionsScreen:
    @staticmethod
    def display(screen, clock, font_big, font_small, screen_width, screen_height):
        global mobile_mode_enabled, save_data

        # Options centrales et leurs callbacks (ici placeholders)
        options = [
            ("Gameplay", lambda: GameplayScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)),
            ("Bibliothèque", lambda: GameLibrary(10, 10, 350, 200, font_small, screen, clock, screen_width, screen_height, save_data, skin_images).display(screen)),

            ("Crédits", lambda: CreditsScreen.display(screen, clock, font_big, font_small, screen_width, screen_height))
        ]
        button_width = 300
        button_height = 50
        spacing = 20

        # Hauteur totale occupée par les options
        total_options_height = len(options) * (button_height + spacing) - spacing
        # On ajoute la hauteur du bouton "Retour" et un espacement
        total_center_height = total_options_height + spacing + button_height

        start_center_y = (screen_height - total_center_height) // 2
        option_buttons = []
        for i, (label, callback) in enumerate(options):
            rect = pygame.Rect(
                (screen_width - button_width) // 2,
                start_center_y + i * (button_height + spacing),
                button_width,
                button_height
            )
            option_buttons.append((rect, label, callback))
        retour_rect = pygame.Rect(
            (screen_width - button_width) // 2,
            start_center_y + total_options_height + spacing,
            button_width,
            button_height
        )
        compte_rect = pygame.Rect(screen_width - 220, 10, 200, 40)
        control_rect = pygame.Rect(10, 10, 180, 40)

        running = True
        while running:
            screen.fill((220, 220, 220))

            title = font_big.render("Réglages", True, (0, 0, 0))
            screen.blit(title, ((screen_width - title.get_width()) // 2, 30))

            pygame.draw.rect(screen, (0, 0, 0), compte_rect, 2)
            player_name = save_data.get("player_name", "Compte")
            compte_text = font_small.render("Compte : " + player_name, True, (0, 0, 0))
            screen.blit(compte_text, (compte_rect.centerx - compte_text.get_width() // 2,
                                       compte_rect.centery - compte_text.get_height() // 2))

            control_color = (0, 0, 255) if mobile_mode_enabled else (255, 0, 0)
            pygame.draw.rect(screen, control_color, control_rect)
            control_text = font_small.render("Contrôles", True, (0, 0, 0))
            screen.blit(control_text, (control_rect.centerx - control_text.get_width() // 2,
                                       control_rect.centery - control_text.get_height() // 2))

            for rect, label, _ in option_buttons:
                pygame.draw.rect(screen, (0, 0, 0), rect, 2)
                option_text = font_small.render(label, True, (0, 0, 0))
                screen.blit(option_text, (
                    rect.centerx - option_text.get_width() // 2,
                    rect.centery - option_text.get_height() // 2
                ))


            pygame.draw.rect(screen, (0, 0, 0), retour_rect, 2)
            ret_text = font_small.render("Retour", True, (0, 0, 0))
            screen.blit(ret_text, (retour_rect.centerx - ret_text.get_width() // 2,
                                   retour_rect.centery - ret_text.get_height() // 2))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if compte_rect.collidepoint(pos):
                        OptionsScreen.compte_placeholder(screen, clock, font_big, font_small, screen_width, screen_height)
                    elif control_rect.collidepoint(pos):
                        mobile_mode_enabled = not mobile_mode_enabled
                    elif retour_rect.collidepoint(pos):
                        running = False
                    else:
                        for rect, label, callback in option_buttons:
                            if rect.collidepoint(pos):
                                callback()
            clock.tick(30)
        return None

    @staticmethod

    def compte_placeholder(screen, clock, font_big, font_small, screen_width, screen_height):

        global save_data
        new_game_btn = pygame.Rect((screen_width - 200) // 2, screen_height // 2 - 70, 200, 50)
        progression_btn = pygame.Rect((screen_width - 200) // 2, screen_height // 2, 200, 50)
        retour_btn = pygame.Rect((screen_width - 200) // 2, screen_height // 2 + 140, 200, 50)
        trophies_btn = pygame.Rect((screen_width - 200) // 2, screen_height // 2 + 70, 200, 50)

        running = True
        while running:
            screen.fill((200, 200, 200))
            header_text = font_big.render("Compte : " + save_data.get("player_name", "Invité"), True, (0, 0, 0))
            screen.blit(header_text, ((screen_width - header_text.get_width()) // 2, 50))

            pygame.draw.rect(screen, (0, 0, 0), new_game_btn, 2)
            new_game_txt = font_small.render("Nouvelle Partie", True, (0, 0, 0))
            screen.blit(new_game_txt, (new_game_btn.centerx - new_game_txt.get_width() // 2,
                                       new_game_btn.centery - new_game_txt.get_height() // 2))

            pygame.draw.rect(screen, (0, 0, 0), progression_btn, 2)
            prog_txt = font_small.render("Progression", True, (0, 0, 0))
            screen.blit(prog_txt, (progression_btn.centerx - prog_txt.get_width() // 2,
                                   progression_btn.centery - prog_txt.get_height() // 2))

            pygame.draw.rect(screen, (0, 0, 0), trophies_btn, 2)
            trophies_txt = font_small.render("Trophées", True, (0, 0, 0))
            screen.blit(trophies_txt, (trophies_btn.centerx - trophies_txt.get_width() // 2,
                                       trophies_btn.centery - trophies_txt.get_height() // 2))

            pygame.draw.rect(screen, (0, 0, 0), retour_btn, 2)
            retour_txt = font_small.render("Retour", True, (0, 0, 0))
            screen.blit(retour_txt, (retour_btn.centerx - retour_txt.get_width() // 2,
                                     retour_btn.centery - retour_txt.get_height() // 2))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    if new_game_btn.collidepoint(pos):
                        if confirm_new_game_overwrite(screen, clock, font_small, screen_width, screen_height):
                            print("Nouvelle Partie confirmée")
                            reset_game_data()
                            pygame.quit()
                            sys.exit()
                    elif progression_btn.collidepoint(pos):
                        ProgressionScreen.display(screen, clock, font_big, font_small, screen_width, screen_height)
                    elif trophies_btn.collidepoint(pos):
                        display_trophies_collection(screen, clock, font_big, font_small, screen_width, screen_height, save_data)
                    elif retour_btn.collidepoint(pos):
                        return None
            clock.tick(30)
        return None

def display_trophy_screen(screen, clock, font_big, font_small, screen_width, screen_height, skin):
    trophy_images = {
         "amongus": "amongusfin.jpg",
         "chicken": "chickenjockeyfin.jpg",
         "herobrine": "herobrinefin.jpg",
         "kirby": "kirbyfin.jpg",
         "link": "linkfin.jpg",
         "mario": "mario_fin.jpg",
         "mecha": "mechafin.jpg",
         "miku": "mikufin.jpg",
         "pikachu": "PIKAfin.jpg",
         "poisson_steve": "POASSONSTVEfin.jpg",
         "sonic": "sonicfin.jpg",
         "steve": "stevefin.jpg",
         "zelda": "zeldafin.jpg"
    }
    file_name = trophy_images.get(skin, f"{skin}fin.jpg")
    filepath = os.path.join("imagemario", "images fin", file_name)
    try:
        trophy_img = pygame.image.load(filepath).convert_alpha()
    except Exception as e:
        print(f"Erreur lors du chargement du trophée pour {skin}: {e}")
        return

    back_rect = pygame.Rect((screen_width - 200) // 2, screen_height - 80, 200, 50)
    running = True
    while running:
        screen.fill((0, 0, 0))
        trophy_scaled = pygame.transform.scale(trophy_img, (screen_width, screen_height - 100))
        screen.blit(trophy_scaled, (0, 0))
        pygame.draw.rect(screen, (255, 255, 255), back_rect, 2)
        back_text = font_small.render("Retour", True, (255, 255, 255))
        screen.blit(back_text, (back_rect.centerx - back_text.get_width()//2,
                                  back_rect.centery - back_text.get_height()//2))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and back_rect.collidepoint(event.pos):
                running = False
        clock.tick(30)

LEVEL_MAPPING = {
    "tut": 0,
    "tut_lunaire": 1,
    "facile": 2,
    "facile_lunaire": 3,
    "difficile": 4,
    "difficile_lunaire": 5,
    "extreme": 6,
    "extreme_lunaire": 7,
    "expert1": 8,
    "expert2": 9,
    "expert3": 10,
    "maniac1": 11,
    "maniac2": 12,
    "maniac3": 13
}

def update_level_progression(level_key):
    global save_data
    if level_key not in LEVEL_MAPPING:
        return
    idx = LEVEL_MAPPING[level_key]
    levels = save_data.get("levels_completed", [False] * 14)
    if not levels[idx]:
        levels[idx] = True
        save_data["levels_completed"] = levels

class Game:
    def __init__(self, screen, clock, font_big, font_small, difficulty, gravity_value, player_img, infinite_mode=False):

        self.virtual_width = DisplayAdapter.VIRTUAL_WIDTH
        self.virtual_height = DisplayAdapter.VIRTUAL_HEIGHT
        self.screen = screen
        self.clock = clock
        self.font_big = font_big
        self.font_small = font_small
        self.difficulty = difficulty
        self.gravity_value = gravity_value
        self.ground_level = self.virtual_height - 100
        self.score = 0
        self.current_background = None
        self.camera_offset = 0
        self.bg_offset = 0
        self.floor_offset = 0
        self.floor_scroll_speed = 0.2

        # Vitesse selon la difficulté
        if difficulty.startswith("expert") or difficulty.startswith("magnac") or difficulty in ["maniac2", "expert2"]:
            self.base_speed = 15.0
        else:
            self.base_speed = 10.0
        self.current_speed = self.base_speed
        self.next_speed_threshold = 500
        self.infinite_mode = infinite_mode

        # Création du joueur
        self.player = Player(100, self.ground_level - 50, 50, player_img)
        self.player.jump_limit = 4 if difficulty == "extreme" else 3

        # Obstacles
        self.obstacle_width = 50
        self.obstacle_min_height = 80
        self.obstacle_max_height = 150
        self.obstacles = [
            Obstacle(self.virtual_width, self.virtual_height, self.obstacle_width,
                     self.obstacle_min_height, self.obstacle_max_height)
        ]

        # Plateformes aléatoires
        import random
        self.platform_min_width = 150
        self.platform_max_width = 300
        self.platform_height = 10
        self.platforms = [
            Platform(200, self.virtual_height - 200, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height),
            Platform(500, self.virtual_height - 300, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height),
            Platform(800, self.virtual_height - 400, random.randint(self.platform_min_width, self.platform_max_width), self.platform_height)
        ]

        # Bouton pause
        self.pause_button_rect = pygame.Rect(self.virtual_width - 100, 20, 80, 40)

        # Pièces
        self.coins = []
        self.coin_count = 0
        self.last_coin_spawn_time = pygame.time.get_ticks()
        self.coin_spawn_interval = 2000

        # Mode tutoriel
        if difficulty in ["tut", "tut_lunaire"]:
            self.tutorial_mode = True
            self.target_score = 600
            self.max_obstacles = 6
        else:
            self.tutorial_mode = False
            self.target_score = None
            self.max_obstacles = None

        # Variables pour cheats
        self.cheat_start_time = None
        self.cheat_coin_start_time = None

        # Missiles pour Mécha
        self.missiles = []

        # Boutons tactiles
        self.jump_button = TouchButton(
            rect=(20, self.virtual_height - 140, 120, 120),
            label="Jump",
            callback=self.mobile_jump,
            font=pygame.font.Font(None, 40),
            bg_color=(0, 0, 255, 100),
            border_color=(255, 255, 255, 200),
            text_color=(255, 255, 255)
        )
        self.capa_button = TouchButton(
            rect=(self.virtual_width - 140, self.virtual_height - 140, 120, 120),
            label="Capa",
            callback=self.mobile_activate_cap,
            font=pygame.font.Font(None, 40),
            bg_color=(255, 0, 0, 100),
            border_color=(255, 255, 255, 200),
            text_color=(255, 255, 255)
        )

    def mobile_jump(self):
        if self.player.jump_count < self.player.jump_limit:
            multiplier = 2 if active_capability == "Mario" else 1
            self.player.velocity_y = -15 * multiplier
            self.player.jump_count += 1

    def mobile_activate_cap(self):
        """Déclenche la capacité sélectionnée (touche E = bouton Capa mobile)"""
        current_time = pygame.time.get_ticks()
        cap = active_capability.lower()

        if cap == "amongus":
            self.player.trigger_amongus_phase(current_time)
        elif cap == "pikachu":
            self.player.trigger_pikachu_shock(current_time)
        elif cap == "poisson_steve":
            print("Poisson_Steve est une capacité passive.")
        elif cap == "miku":
            # Miku n'a pas de E spéciale (c'est +5 sauts automatique)
            pass
        elif cap == "mecha":
            self.player.trigger_mecha_ability(current_time)
        elif cap == "link":
            self.player.trigger_link_boost(current_time)
        elif cap == "zelda":
            self.player.trigger_zelda_shield(current_time)
        elif cap == "guerrier":
            self.player.trigger_shield_charge(current_time)
        elif cap == "kirby":
            self.player.trigger_kirby_charge(current_time)
        elif cap == "mario":
            self.player.trigger_dash(current_time, 1)
        elif cap == "sonic":
            self.player.trigger_dash(current_time, 2)
        elif cap == "chicken":
            self.player.trigger_dash(current_time, 1)
        elif cap == "steve":
            self.player.trigger_dash(current_time, 1)
        else:
            # Défaut : Dash standard
            self.player.trigger_dash(current_time, 1)

    def _map_event_pos(self, pos):
        actual_width, actual_height = self.screen.get_size()
        scale = min(actual_width / self.virtual_width, actual_height / self.virtual_height)
        scaled_width = self.virtual_width * scale
        scaled_height = self.virtual_height * scale
        offset_x = (actual_width - scaled_width) // 2
        offset_y = (actual_height - scaled_height) // 2
        x = (pos[0] - offset_x) / scale
        y = (pos[1] - offset_y) / scale
        return (x, y)

    def _handle_events(self, current_time):
        global saved_coins, mobile_mode_enabled
        cheat_threshold_ms = 500

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mapped_pos = self._map_event_pos(event.pos)

                # 🔧 CORRECTION : tester les boutons tactiles AVANT pause
                if mobile_mode_enabled:
                    if self.jump_button.rect.collidepoint(mapped_pos):
                        self.mobile_jump()
                        continue  # ✅ Important : skip le reste
                    elif self.capa_button.rect.collidepoint(mapped_pos):
                        self.mobile_activate_cap()  # ✅ Appel direct
                        continue

                # Pause
                if self.pause_button_rect.collidepoint(mapped_pos):
                    PauseMenu.display(self.screen, self.clock, self.font_big, self.font_small,
                                        self.virtual_width, self.virtual_height)

            # Clavier E (comme avant)
            self.player.handle_event(event, current_time)

            # ✅ CHEATS CONSERVÉS
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    PauseMenu.display(self.screen, self.clock, self.font_big, self.font_small,
                                        self.virtual_width, self.virtual_height)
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

        return True

    def _update_camera_and_offsets(self, dt):
        desired_x = 100
        target_offset = max(self.player.rect.x - desired_x, 0)
        self.camera_offset += (target_offset - self.camera_offset) * (dt / 2000)
        self.floor_offset += self.current_speed

    def _update_obstacles(self):
        import random
        if self.player.mecha_fire_pending:
            targets = [obs for obs in self.obstacles if obs.rect.x > self.player.rect.x]
            targets = targets[:3]
            for target in targets:
                missile = Missile(self.player.rect.center, target)
                self.missiles.append(missile)
            self.player.mecha_fire_pending = False
            print("Nouvelle volée de missiles lancée!")
        for obst in self.obstacles:
            obst.update(self.current_speed)
        if (not self.obstacles) or (self.obstacles[-1].rect.right < self.camera_offset + self.virtual_width - OBSTACLE_GAP_MIN):
            gap = random.randint(OBSTACLE_GAP_MIN, OBSTACLE_GAP_MAX)
            new_x = self.camera_offset + self.virtual_width + gap
            new_obstacle = Obstacle(new_x, self.virtual_height, self.obstacle_width,
                                      self.obstacle_min_height, self.obstacle_max_height)
            self.obstacles.append(new_obstacle)
        self.obstacles = [o for o in self.obstacles if (o.rect.x + self.obstacle_width > self.camera_offset)]
        if active_capability.lower() == "pikachu" and getattr(self.player, "pikachu_phase_active", False):
            shock_radius = 100
            for obst in self.obstacles[:]:
                obst_center = obst.rect.center
                player_center = self.player.rect.center
                dx = obst_center[0] - player_center[0]
                dy = obst_center[1] - player_center[1]
                distance = (dx*dx + dy*dy) ** 0.5
                if distance < shock_radius:
                    self.coin_count += 5
                    self.obstacles.remove(obst)
                    print("Pikachu : obstacle électrifié et converti en bonus!")

    def _update_missiles(self):
        for missile in self.missiles[:]:
            missile.update()
            if missile.has_hit_target():
                if isinstance(missile.target, Obstacle):
                    try:
                        self.obstacles.remove(missile.target)
                    except ValueError:
                        pass
                self.missiles.remove(missile)

    def _update_coins(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_coin_spawn_time >= self.coin_spawn_interval:
            coin_y = self.ground_level - 200
            spacing = 30
            start_x = self.camera_offset + self.virtual_width + 20
            for i in range(3):
                self.coins.append(Coin(start_x + i * (20 + spacing), coin_y))
            self.last_coin_spawn_time = current_time
        for coin in self.coins[:]:
            coin.update(self.current_speed, current_time)
            if coin.rect.right < self.camera_offset:
                self.coins.remove(coin)
            if active_capability.lower() == "amongus":
                if self.player.phase_active:
                    if self.player.rect.colliderect(coin.rect):
                        self.player.lives += 1
                        self.coins.remove(coin)
                        print("Amongus : obstacle converti en vie pendant la phase!")
                else:
                    if self.player.rect.colliderect(coin.rect) and not coin.collected:
                        bonus = 2 if active_capability.lower() == "chicken" else 1
                        self.coin_count += bonus
                        coin.collected = True
                        coin.collection_time = current_time
                    elif coin.collected and (current_time - coin.collection_time > Coin.COLLECTION_DELAY):
                        self.coins.remove(coin)
            else:
                if self.player.rect.colliderect(coin.rect) and not coin.collected:
                    bonus = 2 if active_capability.lower() == "chicken" else 1
                    self.coin_count += bonus
                    coin.collected = True
                    coin.collection_time = current_time
                elif coin.collected and (current_time - coin.collection_time > Coin.COLLECTION_DELAY):
                    self.coins.remove(coin)
        if active_capability.lower() == "poisson_steve":
            self.player.apply_poisson_passive(self.coins)

    def _update_platforms(self):
        for plat in self.platforms:
            plat.update(self.current_speed)
        if self.platforms and self.platforms[-1].rect.x < self.camera_offset + self.virtual_width - 600:
            import random
            new_y = self.virtual_height - random.randint(200, 500)
            self.platforms.append(Platform(self.camera_offset + self.virtual_width, new_y,
                                           random.randint(self.platform_min_width, self.platform_max_width),
                                           self.platform_height))
        self.platforms = [p for p in self.platforms if (p.rect.x + p.rect.width > self.camera_offset)]

    def _check_lava_contact(self, current_time):
        if self.difficulty in ["maniac1", "maniac2", "maniac3"]:
            if self.player.rect.bottom >= self.ground_level - 5:
                if not hasattr(self.player, "lava_contact_start") or self.player.lava_contact_start is None:
                    self.player.lava_contact_start = current_time
                elif current_time - self.player.lava_contact_start > LAVA_CONTACT_THRESHOLD_MS:
                    return False
            else:
                self.player.lava_contact_start = None
        else:
            self.player.lava_contact_start = None
        return True

    def _update_score_and_speed(self):
        self.score += 1
        if active_capability == "Steve" and self.score % 500 == 0:
            self.player.lives += 1
        if self.difficulty.lower() != "facile":
            multiplier = 1.25 if self.difficulty.lower() == "extreme" else 1.15
            if self.score >= self.next_speed_threshold:
                self.current_speed *= multiplier
                self.next_speed_threshold += 500

    def _check_collisions(self):
        current_time = pygame.time.get_ticks()
        if current_time < self.player.immunity_end_time:
            if self.player.shield_charge_active:
                self.obstacles = [o for o in self.obstacles if not self.player.rect.colliderect(o.rect)]
            return True
        remaining = []
        for obst in self.obstacles:
            rect_to_check = obst.rect.copy()
            if active_capability.lower() == "pikachu":
                rect_to_check = obst.rect.inflate(-20, -20)
            if self.player.rect.colliderect(rect_to_check):
                if self.player.is_dashing or (current_time < self.player.immunity_end_time) or self.player.shield_charge_active:
                    if self.player.shield_charge_active:
                        self.coin_count += 10
                    continue
                else:
                    if self.player.lives > 1:
                        self.player.lives -= 1
                        continue
                    else:
                        return False
            else:
                remaining.append(obst)
        self.obstacles = remaining
        return True

    def draw_background(self, surface, dt):
        global current_background, sky_blue
        if current_background is not None:
            self.bg_offset = (self.bg_offset + dt * 0.05) % current_background.get_width()
            x = -self.bg_offset
            while x < self.virtual_width:
                surface.blit(current_background, (x, 0))
                x += current_background.get_width()
        else:
            if self.difficulty.startswith("expert"):
                surface.fill((148, 0, 211))
            elif self.difficulty.startswith("maniac"):
                surface.fill((34, 139, 34))
            elif self.difficulty.startswith("magnac"):
                surface.fill((34, 139, 34))
            elif self.difficulty == "extreme":
                surface.fill((255, 0, 0))
            elif self.difficulty == "difficile":
                surface.fill((255, 128, 0))
            else:
                surface.fill((135, 206, 235))

    def draw_decorations(self, surface):
        global floor_image, lava_image
        if self.difficulty in ["maniac1", "maniac2", "maniac3"]:
            floor = lava_image
        else:
            floor = floor_image
        x_off = -(self.floor_offset % floor.get_width())
        y = self.ground_level
        while x_off < self.virtual_width:
            surface.blit(floor, (x_off, y))
            x_off += floor.get_width()

    def _render(self, dt):
        game_surface = pygame.Surface((self.virtual_width, self.virtual_height))
        self.draw_background(game_surface, dt)
        self.draw_decorations(game_surface)
        for plat in self.platforms:
            plat.draw(game_surface, self.camera_offset, self.difficulty)
        for coin in self.coins:
            coin.draw(game_surface, self.camera_offset)
        current_time = pygame.time.get_ticks()
        if current_time >= self.player.obstacle_pause_end:
            for obst in self.obstacles:
                obst.draw(game_surface, self.camera_offset, self.difficulty)
        for missile in self.missiles:
            missile.draw(game_surface, self.camera_offset)
        self.player.draw(game_surface, self.camera_offset)
        if current_background in [link_background, miku_background, module_backgrounds.get("amongus", None)]:
            pygame.draw.rect(game_surface, (255, 255, 255), self.pause_button_rect, 2)
            pause_lbl = self.font_small.render("Pause", True, (255, 255, 255))
        else:
            pygame.draw.rect(game_surface, (0, 0, 0), self.pause_button_rect, 2)
            pause_lbl = self.font_small.render("Pause", True, (0, 0, 0))
        game_surface.blit(pause_lbl, (self.pause_button_rect.centerx - pause_lbl.get_width() // 2,
                                      self.pause_button_rect.centery - pause_lbl.get_height() // 2))
        if current_skin in ["miku", "link", "guerrier", "amongus"]:
            text_color = (255, 255, 255)
        else:
            text_color = (0, 0, 0)
        score_txt = self.font_small.render("Score: " + str(self.score), True, text_color)
        coin_txt = self.font_small.render("Pièces: " + str(self.coin_count), True, text_color)
        lives_txt = self.font_small.render("Vies: " + str(self.player.lives), True, text_color)
        game_surface.blit(score_txt, (10, 10))
        game_surface.blit(coin_txt, (10, 30))
        game_surface.blit(lives_txt, (10, 50))
        global mobile_mode_enabled
        if mobile_mode_enabled:
            self.jump_button.draw(game_surface)
            self.capa_button.draw(game_surface)
        if active_capability.lower() == "poisson_steve" and self.player.poisson_phase_active:
            center = self.player.rect.center
            overlay = pygame.Surface((self.virtual_width, self.virtual_height), pygame.SRCALPHA)
            pygame.draw.circle(overlay, (0, 150, 255, 120), center, int(self.player.poisson_passive_radius))
            game_surface.blit(overlay, (0, 0))
        DisplayAdapter.render(game_surface, self.screen)

    def run(self):
        # Réinitialiser la capacité Shield Charge et son flag de réactivation
        self.player.shield_charge_active = False
        self.player.shield_e_released = True

        if self.difficulty != "multiplayer":
            if current_skin == "mario":
                pygame.mixer.music.load("son_&_music/mario.mp3")
            elif current_skin == "guerrier":
                pygame.mixer.music.load(guerrier_music)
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
            elif current_skin == "poisson_steve":
                pygame.mixer.music.load("son_&_music/steve-le-poisson.mp3")
            elif current_skin == "amongus":
                pygame.mixer.music.load("son_&_music/you-are-impostor-sound.mp3")
            elif current_skin == "pikachu":
                pygame.mixer.music.load("son_&_music/championx27s-path-322224.mp3")
            else:
                pygame.mixer.music.load("son_&_music/minecraft.mp3")
            pygame.mixer.music.play(-1)

        running = True
        while running:
            dt = self.clock.tick(30)
            current_time = pygame.time.get_ticks()
            self._update_camera_and_offsets(dt)
            if not self._handle_events(current_time):
                break
            self.player.update(self.gravity_value, self.ground_level, self.platforms, current_time)
            self._update_obstacles()
            self._update_coins()
            self._update_platforms()
            self._update_missiles()
            if not self._check_lava_contact(current_time):
                running = False
            self._update_score_and_speed()
            if not self._check_collisions():
                running = False
            if self.tutorial_mode and self.score >= self.target_score:
                running = False
            if not self.tutorial_mode and self.score >= 3000:
                running = False
            self._render(dt)
        pygame.mixer.music.stop()
        return self.score




def main():
    global saved_coins, current_skin, purchased_skins, purchased_modules, save_data, active_capability, current_player_image

    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    screen_width = 800
    screen_height = 600
    clock = pygame.time.Clock()
    font_big = pygame.font.Font(None, 74)
    font_small = pygame.font.Font(None, 36)
    best_score = 0

    # Charge l'image par défaut du joueur
    current_player_image = pygame.image.load("imagemario/herobrine.png").convert_alpha()

    # Chargement de la sauvegarde
    save_data = load_save_data()
    saved_coins = save_data.get("coins", 0)

    # Vérifier si l'intro a déjà été vue, sinon lancer intro.py et mettre à jour le flag
    if not save_data.get("intro_seen", False):
        pygame.display.quit()  # Ferme la fenêtre principale
        pygame.mixer.music.stop()
        game_intro = GameIntro(screen_width, screen_height)
        game_intro.run()
        save_data["intro_seen"] = True
        SaveManager.save(save_data)
        os._exit(0)  # Quitte immédiatement

    # Demander le pseudo si non défini
    if "player_name" not in save_data or not save_data["player_name"]:
        player_name = ask_player_name(screen, clock, font_big, font_small, 800, 600)
        if not player_name:
            player_name = "Invité"
        save_data["player_name"] = player_name
        SaveManager.save(save_data)

    # Boucle principale du menu
    while True:
        screen_width, screen_height = screen.get_size()
        # Le menu principal renvoie (difficulté, gravité)
        difficulty, grav = MainMenu.display(screen, clock, font_big, font_small, best_score, screen_width, screen_height)

        # Branches spéciales pour certains modes
        if difficulty == "bibliotheque":
            library = GameLibrary(10, 10, 350, 200, font_small)
            while True:
                screen.fill((255, 255, 255))
                library.draw(screen)
                pygame.display.flip()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        SaveManager.save(save_data)
                        pygame.quit()
                        return
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        library.handle_event(event)
                clock.tick(30)
        if difficulty == "multiplayer":
            multipayeralfa.main()
            SaveManager.save(save_data)
            return

        current_difficulty = difficulty
        current_grav = grav

        # Boucle de reprise d'une même partie (replay loop)
        while True:
            game = Game(screen, clock, font_big, font_small, current_difficulty, current_grav, current_player_image, infinite_mode=False)
            # Si c'est un niveau tutoriel, ajuster les paramètres et afficher le tutoriel
            if current_difficulty in ["tut", "tut_lunaire"]:
                game.tutorial_mode = True
                game.target_score = 600  # Exemple pour le tutoriel
                game.max_obstacles = 6
                TutorialScreen.display(screen, clock, font_big, font_small,
                                         screen_width, screen_height,
                                         "TUTORIEL : appuyez sur E pour dash et ESPACE pour sauter !")
            score = game.run()
            best_score = max(best_score, score)
            saved_coins += game.coin_count

            # Seuil de réussite différent selon le mode
            threshold = 100 if current_difficulty in ["tut", "tut_lunaire"] else 3000

            if score >= threshold:
                # Pour les niveaux non tutoriels, mettre à jour la progression
                if current_difficulty not in ["tut", "tut_lunaire"]:
                    update_level_progression(current_difficulty)
                    trophies = save_data.get("trophies", {})
                    if not trophies.get(current_skin, False):
                        display_trophy_screen(screen, clock, font_big, font_small, screen_width, screen_height, current_skin)
                        trophies[current_skin] = True
                        save_data["trophies"] = trophies
                        SaveManager.save(save_data)

                # Vérifier le nombre de trophées et, si >= 5 et l'écran final n'a pas été affiché, le lancer une seule fois
                trophies = save_data.get("trophies", {})
                unlocked_count = len([v for v in trophies.values() if v])
                if unlocked_count >= 5 and not save_data.get("final_screen_viewed", False):
                    # Déclencher l'affichage de l'écran final personnalisé pour le pack GUERRIER
                    display_guerrier_pack_screen(screen, clock, font_big, font_small, screen_width, screen_height)
                    # Ensuite, lancer écran_final.py si c'est prévu ou directement continuer
                    pygame.mixer.music.stop()
                    font = pygame.font.Font(None, 36)  # ou utilisez une valeur qui vous convient

                    final_seq = FinalSequence(screen, clock, font, screen_width, screen_height, save_data, skin_images)
                    final_seq.run_final_sequence()
                    save_data["final_screen_viewed"] = True
                    SaveManager.save(save_data)
                ret = FinishScreen.display(screen, clock, font_big, font_small,
                                           current_difficulty, current_grav, score,
                                           screen_width, screen_height)
                if ret == "rejouer":
                    game = Game(screen, clock, font_big, font_small, current_difficulty, current_grav, current_player_image, infinite_mode=True)
                    if current_difficulty in ["tut", "tut_lunaire"]:
                        game.tutorial_mode = True
                        game.target_score = 100
                        game.max_obstacles = 6
                    score = game.run()
                    best_score = max(best_score, score)
                    continue
                elif ret == "menu":
                    break
            else:
                ret = GameOverScreen.display(screen, clock, font_big, font_small, score, screen_width, screen_height)
                if ret == "rejouer":
                    continue
                elif ret == "menu":
                    break

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    SaveManager.save(save_data)
                    pygame.quit()
                    return
            clock.tick(30)
    SaveManager.save(save_data)
    pygame.quit()


if __name__ == "__main__":
    try:
        main()
    finally:
        save_data["coins"] = saved_coins
        save_data["purchased_skins"] = purchased_skins
        save_data["purchased_modules"] = purchased_modules
        SaveManager.save(save_data)
        pygame.quit()

