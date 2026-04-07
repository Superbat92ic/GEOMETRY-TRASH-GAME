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
blue = (0, 0, 255)
green = (0, 255, 0)
red = (255, 0, 0)
yellow = (255, 255, 0)
black = (0, 0, 0)

# Charger l'image du personnage
mario = pygame.transform.scale(pygame.image.load('imagemario/mario.png'), (50, 50))
mario_tall = pygame.transform.scale(pygame.image.load('imagemario/mario.png'), (50, 100))  # Image de Mario lorsqu'il est grand en hauteur
mario_rect = mario.get_rect(topleft=(50, 700))
velocity_x, velocity_y = 0, 0
gravity, jump, on_ground = 0.5, -10, False
lives = 1
is_tall = False  # Statut de Mario (petit ou grand en hauteur)
boosted_jump = jump  # Saut initial

# Définir les plateformes
platforms = [pygame.Rect(100, 700, 100, 10), pygame.Rect(300, 600, 100, 10), pygame.Rect(500, 500, 100, 10), pygame.Rect(700, 400, 100, 10)]
goal_platform = pygame.Rect(1100, 200, 100, 10)

# Définir les ennemis
enemies = [pygame.Rect(200, 100, 50, 50), pygame.Rect(400, 100, 50, 50), pygame.Rect(600, 100, 50, 50)]
enemy_speeds = [3, 3, 3]

# Définir la boîte de boost
boost_box = pygame.Rect(300, 300, 50, 50)

# Boucle principale du jeu
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                velocity_x = -5
            if event.key == pygame.K_RIGHT:
                velocity_x = 5
            if event.key == pygame.K_UP and on_ground:
                velocity_y = boosted_jump
        if event.type == pygame.KEYUP:
            if event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                velocity_x = 0

    velocity_y += gravity
    mario_rect.x += velocity_x
    mario_rect.y += velocity_y

    on_ground = False
    for platform in platforms:
        if mario_rect.colliderect(platform) and velocity_y > 0:
            mario_rect.bottom = platform.top
            velocity_y = 0
            on_ground = True

    if mario_rect.colliderect(goal_platform):
        screen.fill(white)
        font = pygame.font.Font(None, 74)
        text = font.render('Vous avez gagné!', True, green)
        screen.blit(text, (200, 250))
        pygame.display.flip()
        pygame.time.wait(3000)
        pygame.quit()
        sys.exit()

    for index, enemy in enumerate(enemies):
        enemy.y += enemy_speeds[index]
        if enemy.y >= screen_height or enemy.y <= 0:
            enemy_speeds[index] = -enemy_speeds[index]

    for enemy in enemies:
        if mario_rect.colliderect(enemy):
            if mario_rect.bottom <= enemy.top + 10:
                mario_rect.y = enemy.top - mario_rect.height
                velocity_y = boosted_jump
                enemies.remove(enemy)
            else:
                lives -= 1
                if lives == 0:
                    screen.fill(white)
                    font = pygame.font.Font(None, 74)
                    text = font.render('Game Over', True, red)
                    screen.blit(text, (300, 250))
                    pygame.display.flip()
                    pygame.time.wait(3000)
                    pygame.quit()
                    sys.exit()

    if mario_rect.colliderect(boost_box):
        boost_box.x = -100  # Déplacer la boîte hors de l'écran
        lives += 1
        if not is_tall:
            mario = mario_tall
            mario_rect = mario.get_rect(topleft=(mario_rect.x, mario_rect.y - 50))  # Ajuster la position de Mario lorsqu'il grandit en hauteur
            is_tall = True
            boosted_jump = jump * 2  # Double la hauteur de saut

    if mario_rect.bottom > 800:
        mario_rect.bottom = 800
        velocity_y = 0
        on_ground = True

    screen.fill(white)
    for platform in platforms:
        pygame.draw.rect(screen, blue, platform)
    pygame.draw.rect(screen, green, goal_platform)
    pygame.draw.rect(screen, yellow, boost_box)
    for enemy in enemies:
        pygame.draw.rect(screen, red, enemy)
    screen.blit(mario, mario_rect.topleft)

    font = pygame.font.Font(None, 36)
    text = font.render(f'Vies: {lives}', True, black)
    screen.blit(text, (10, 10))

    pygame.display.flip()
    pygame.time.Clock().tick(30)
