import pygame
import sys

# Initialisation de Pygame
pygame.init()

# Définir les dimensions de la fenêtre
screen_width = 1200
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))

# Définir les couleurs
white = (255, 255, 255)
black = (0, 0, 0)
blue = (0, 0, 255)
green = (0, 255, 0)
red = (255, 0, 0)

# Charger l'image du personnage
mario = pygame.image.load('imagemario/mario.png')
mario = pygame.transform.scale(mario, (50, 50))

# Position initiale de Mario
mario_rect = mario.get_rect()
mario_rect.topleft = (50, screen_height - 100)
velocity_x = 0
velocity_y = 0
gravity = 0.5
jump = -10
on_ground = False

# Définir les plateformes
platforms = [
    pygame.Rect(100, 700, 100, 10),
    pygame.Rect(300, 600, 100, 10),
    pygame.Rect(500, 500, 100, 10),
    pygame.Rect(700, 400, 100, 10)
]

# Définir la plateforme de victoire
goal_platform = pygame.Rect(1100, 200, 100, 10)

# Définir les ennemis
enemies = [
    pygame.Rect(400, 700, 50, 50),
    pygame.Rect(900, 700, 50, 50),
    pygame.Rect(1000, 85, 50, 50)
]
enemy_speeds = [2, 2, 2]  # Vitesse de chaque ennemi

# Boucle principale du jeu
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Gérer les touches pressées
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                velocity_x = -5
            if event.key == pygame.K_RIGHT:
                velocity_x = 5
            if event.key == pygame.K_UP and on_ground:
                velocity_y = jump

        # Gérer les touches relâchées
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                velocity_x = 0

    # Appliquer la gravité
    velocity_y += gravity
    mario_rect.x += velocity_x
    mario_rect.y += velocity_y

    # Détection de collision avec les plateformes
    on_ground = False
    for platform in platforms:
        if mario_rect.colliderect(platform) and velocity_y > 0:
            mario_rect.bottom = platform.top
            velocity_y = 0
            on_ground = True

    # Détection de collision avec la plateforme de victoire
    if mario_rect.colliderect(goal_platform):
        screen.fill(white)
        font = pygame.font.Font(None, 74)
        text = font.render('Vous avez gagné!', True, green)
        screen.blit(text, (200, 250))
        pygame.display.flip()
        pygame.time.wait(3000)
        pygame.quit()
        sys.exit()

    # Déplacement des ennemis
    for index, enemy in enumerate(enemies):
        enemy.y += enemy_speeds[index]
        if enemy.y >= screen_height or enemy.y <= 0:
            enemy_speeds[index] = -enemy_speeds[index]

    # Détection de collision avec les ennemis
    for enemy in enemies:
        if mario_rect.colliderect(enemy):
            if mario_rect.bottom <= enemy.top + 10:  # Collision avec le dessus de l'ennemi
                mario_rect.y = enemy.top - mario_rect.height  # Rebondir
                velocity_y = jump  # Appliquer le saut
                enemies.remove(enemy)  # Éliminer l'ennemi
            else:  # Collision avec les côtés ou le dessous de l'ennemi
                screen.fill(white)
                font = pygame.font.Font(None, 74)
                text = font.render('Game Over', True, red)
                screen.blit(text, (300, 250))
                pygame.display.flip()
                pygame.time.wait(3000)
                pygame.quit()
                sys.exit()

    # Empêcher Mario de tomber sous le niveau
    if mario_rect.bottom > screen_height:
        mario_rect.bottom = screen_height
        velocity_y = 0
        on_ground = True

    # Remplir l'écran avec du blanc
    screen.fill(white)

    # Dessiner les plateformes
    for platform in platforms:
        pygame.draw.rect(screen, blue, platform)

    # Dessiner la plateforme de victoire
    pygame.draw.rect(screen, green, goal_platform)

    # Dessiner les ennemis
    for enemy in enemies:
        pygame.draw.rect(screen, red, enemy)

    # Dessiner Mario
    screen.blit(mario, mario_rect.topleft)

    # Mettre à jour l'affichage
    pygame.display.flip()

    # Limiter les FPS
    pygame.time.Clock().tick(30)
