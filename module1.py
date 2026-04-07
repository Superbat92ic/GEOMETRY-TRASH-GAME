import pygame
import sys
import random
import math
from collections import deque

# ------------- Initialisation -------------
pygame.init()
SCREEN_W, SCREEN_H = 1200, 800
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
clock = pygame.time.Clock()

colors = {
    'white': (255, 255, 255),
    'blue': (0, 0, 255),
    'green': (0, 255, 0),
    'red': (255, 0, 0),
    'yellow': (255, 255, 0),
    'black': (0, 0, 0),
    'sky': (135, 206, 235),
    'ground': (139, 69, 19)
}

# ------------- Chargement images (adapter chemins) -------------
try:
    mario_img = pygame.transform.scale(pygame.image.load('imagemario/mario.png'), (50, 50))
    mario_tall_img = pygame.transform.scale(pygame.image.load('imagemario/mario.png'), (50, 100))
    enemy_image = pygame.transform.scale(pygame.image.load('imagemario/sorcier.gif'), (50, 50))
except Exception:
    mario_img = pygame.Surface((50, 50)); mario_img.fill((255, 0, 0))
    mario_tall_img = pygame.Surface((50, 100)); mario_tall_img.fill((200, 0, 0))
    enemy_image = pygame.Surface((50, 50)); enemy_image.fill((0, 0, 0))

# ------------- Variables joueur -------------
mario = mario_img
Y_GROUND = 750
mario_rect = mario.get_rect()
mario_rect.x = 50
mario_rect.bottom = Y_GROUND
velocity_x, velocity_y = 0, 0
gravity, jump = 0.6, -11
lives = 3
is_tall = False
boosted_jump = jump
can_jump = True

# Facing: -1 = gauche, 1 = droite
facing = 1

# Attaque
ATTACK_COOLDOWN_FRAMES = 18
attack_timer = 0
ATTACK_WIDTH = 70
ATTACK_HEIGHT = 40
ATTACK_OFFSET_Y = 10

# ------------- Monde / plateformes / obstacles -------------
WORLD_WIDTH, WORLD_HEIGHT = 2400, 1600
camera = pygame.Rect(0, 0, WORLD_WIDTH, WORLD_HEIGHT)

platforms = [
    pygame.Rect(200, 650, 220, 12),
    pygame.Rect(500, 580, 220, 12),
    pygame.Rect(900, 630, 220, 12),
    pygame.Rect(1300, 600, 220, 12),
    pygame.Rect(1650, 560, 220, 12),
]
goal_platform = pygame.Rect(2000, 600, 220, 12)

obstacles = [pygame.Rect(800, Y_GROUND - 70, 50, 70)]
boost_box = pygame.Rect(600, 580, 40, 40)

# ------------- Ennemis -------------
enemies_air = [pygame.Rect(400, 450, 50, 50), pygame.Rect(1100, 430, 50, 50)]
enemy_air_speeds = [2, -2]

enemies_ground = [pygame.Rect(300, 0, 50, 50), pygame.Rect(1400, 0, 50, 50)]
for e in enemies_ground:
    e.bottom = Y_GROUND
enemy_ground_speeds = [2, -2]

enemies_platforms = []
for plat in platforms:
    if random.random() < 0.3:
        e = pygame.Rect(plat.x + 30, plat.y - 50, 50, 50)
        e.bottom = plat.y
        enemies_platforms.append({'rect': e, 'initial_x': e.x, 'move_speed': 1})

# ------------- Boss et missiles -------------
boss_active = False
boss_rect = pygame.Rect(2100, 520, 180, 180)
boss_speed = 1.6
boss_health = 12

# Missiles teleguidés avec propriétaire et âge
missiles = []  # {'rect':Rect, 'vel':[vx,vy], 'speed':s, 'age':0, 'max_age':120, 'owner': 'boss'|'player'}
MISSILE_BASE_SPEED = 5.0
MISSILE_COOLDOWN = 40
missile_timer = 0
MISSILE_TURN_RATE = 0.06
MISSILE_MAX_AGE = 120

# Historique joueur pour viser la position d'il y a 1s
FPS = 60
HISTORY_FRAMES = FPS
player_pos_history = deque(maxlen=HISTORY_FRAMES + 1)

def move_camera(camera, target_rect):
    l, t, _, _ = target_rect
    return pygame.Rect(-l + SCREEN_W // 2, -t + SCREEN_H // 2, camera.width, camera.height)

def spawn_homing_missile(from_rect, target_pos, owner='boss'):
    mx = from_rect.centerx
    my = from_rect.centery
    tx, ty = target_pos
    angle = math.atan2(ty - my, tx - mx) + random.uniform(-0.2, 0.2)
    speed = MISSILE_BASE_SPEED
    vx = math.cos(angle) * speed
    vy = math.sin(angle) * speed
    mrect = pygame.Rect(0, 0, 12, 12)
    mrect.center = (mx, my)
    return {'rect': mrect, 'vel': [vx, vy], 'speed': speed, 'age': 0, 'max_age': MISSILE_MAX_AGE, 'owner': owner, 'target_pos': (tx, ty)}

def limit_angle_change(current_vx, current_vy, desired_angle, max_delta):
    current_angle = math.atan2(current_vy, current_vx)
    delta = (desired_angle - current_angle + math.pi) % (2 * math.pi) - math.pi
    if delta > max_delta:
        delta = max_delta
    elif delta < -max_delta:
        delta = -max_delta
    new_angle = current_angle + delta
    return math.cos(new_angle), math.sin(new_angle)

# ------------- Boucle principale -------------
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                if can_jump:
                    velocity_y = boosted_jump if is_tall else jump
                    can_jump = False
            if event.key == pygame.K_q:
                velocity_x = -5
                facing = -1
            if event.key == pygame.K_d:
                velocity_x = 5
                facing = 1
            if event.key == pygame.K_e:
                if attack_timer == 0:
                    attack_timer = ATTACK_COOLDOWN_FRAMES
        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_q, pygame.K_d):
                velocity_x = 0
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 3:
                if attack_timer == 0:
                    attack_timer = ATTACK_COOLDOWN_FRAMES

    # timers
    if attack_timer > 0:
        attack_timer -= 1

    # physique joueur
    velocity_y += gravity
    mario_rect.x += velocity_x
    mario_rect.y += velocity_y

    if velocity_x > 0:
        facing = 1
    elif velocity_x < 0:
        facing = -1

    # limites monde
    if mario_rect.left < 0:
        mario_rect.left = 0
    if mario_rect.right > WORLD_WIDTH:
        mario_rect.right = WORLD_WIDTH
    if mario_rect.bottom > Y_GROUND:
        mario_rect.bottom = Y_GROUND
        velocity_y = 0
        can_jump = True

    # plateformes collisions
    for platform in platforms:
        if mario_rect.colliderect(platform) and velocity_y > 0 and (mario_rect.bottom - platform.top) < 30:
            mario_rect.bottom = platform.top
            velocity_y = 0
            can_jump = True

    # ennemis update
    for i, enemy in enumerate(enemies_air):
        enemy.y += enemy_air_speeds[i]
        if enemy.top < 300 or enemy.bottom >= Y_GROUND - 120:
            enemy_air_speeds[i] = -enemy_air_speeds[i]

    for i, enemy in enumerate(enemies_ground):
        enemy.x += enemy_ground_speeds[i]
        enemy.bottom = Y_GROUND
        if enemy.left <= 0 or enemy.right >= WORLD_WIDTH:
            enemy_ground_speeds[i] = -enemy_ground_speeds[i]

    for e_data in enemies_platforms:
        e = e_data['rect']
        e.x += e_data['move_speed']
        e.bottom = e_data['rect'].bottom
        if abs(e.x - e_data['initial_x']) > 100:
            e_data['move_speed'] = -e_data['move_speed']

    for obstacle in obstacles:
        if mario_rect.colliderect(obstacle):
            if mario_rect.bottom <= obstacle.top + 10:
                mario_rect.bottom = obstacle.top
                velocity_y = 0
                can_jump = True

    # enregistrer position joueur (centre)
    player_pos_history.append((mario_rect.centerx, mario_rect.centery))

    # activation boss
    if not boss_active and mario_rect.centerx >= 2000:
        boss_active = True
        enemies_air.clear(); enemy_air_speeds.clear()
        enemies_ground.clear(); enemy_ground_speeds.clear()
        enemies_platforms.clear()
        missiles.clear()

    # boss comportement & tir
    if boss_active:
        dx = mario_rect.centerx - boss_rect.centerx
        dy = mario_rect.centery - boss_rect.centery
        dist = math.hypot(dx, dy) or 1
        vx = (dx / dist) * boss_speed
        vy = (dy / dist) * (boss_speed * 0.25)
        boss_rect.x += int(vx)
        boss_rect.y += int(vy)
        if boss_rect.bottom > Y_GROUND:
            boss_rect.bottom = Y_GROUND
        if boss_rect.left < 1800: boss_rect.left = 1800
        if boss_rect.right > 2350: boss_rect.right = 2350

        missile_timer += 1
        if missile_timer >= MISSILE_COOLDOWN:
            missile_timer = 0
            # target = position d'il y a ~1s si disponible
            if len(player_pos_history) >= HISTORY_FRAMES:
                target_pos = player_pos_history[0]
            else:
                target_pos = (mario_rect.centerx, mario_rect.centery)
            for _ in range(2):
                missiles.append(spawn_homing_missile(boss_rect, target_pos, owner='boss'))

    # update missiles
    for m in missiles[:]:
        mx, my = m['rect'].center

        # boss-owned missiles: homing with limited turn
        if m.get('owner') == 'boss':
            tx_cur, ty_cur = mario_rect.center
            desired_angle = math.atan2(ty_cur - my, tx_cur - mx)
            cur_vx, cur_vy = m['vel']
            nx, ny = limit_angle_change(cur_vx, cur_vy, desired_angle, MISSILE_TURN_RATE)
            m['vel'][0] = nx * m['speed']
            m['vel'][1] = ny * m['speed']
        # player-owned missiles: keep current velocity (no homing), straight line

        # aging + slowdown
        m['age'] += 1
        life_ratio = max(0.0, 1.0 - (m['age'] / m['max_age']))
        slowdown_factor = 0.4 + 0.6 * life_ratio
        m['rect'].x += int(m['vel'][0] * slowdown_factor)
        m['rect'].y += int(m['vel'][1] * slowdown_factor)

        if m['age'] > m['max_age'] * 0.6:
            shrink = int(6 * (1 - life_ratio))
            new_w = max(4, 12 - shrink)
            new_h = max(4, 12 - shrink)
            center = m['rect'].center
            m['rect'].width = new_w
            m['rect'].height = new_h
            m['rect'].center = center

        if (m['rect'].right < 0 or m['rect'].left > WORLD_WIDTH or
            m['rect'].bottom < 0 or m['rect'].top > WORLD_HEIGHT or
            m['age'] >= m['max_age']):
            try:
                missiles.remove(m)
            except ValueError:
                pass
            continue

        # collision missile <-> mario (ignore player-owned)
        if m['owner'] != 'player' and m['rect'].colliderect(mario_rect):
            try:
                missiles.remove(m)
            except ValueError:
                pass
            lives -= 1
            mario_rect.x = max(0, mario_rect.x - 120)
            if lives <= 0:
                running = False

    # Attaque déclenchée : zone devant Mario
    if attack_timer == ATTACK_COOLDOWN_FRAMES - 1:
        if facing == 1:
            attack_rect = pygame.Rect(mario_rect.right, mario_rect.top + ATTACK_OFFSET_Y, ATTACK_WIDTH, ATTACK_HEIGHT)
        else:
            attack_rect = pygame.Rect(mario_rect.left - ATTACK_WIDTH, mario_rect.top + ATTACK_OFFSET_Y, ATTACK_WIDTH, ATTACK_HEIGHT)

        attacked = False
        # petits ennemis aériens
        for enemy in enemies_air[:]:
            if attack_rect.colliderect(enemy):
                idx = enemies_air.index(enemy)
                enemies_air.pop(idx)
                if idx < len(enemy_air_speeds):
                    try:
                        enemy_air_speeds.pop(idx)
                    except Exception:
                        pass
                attacked = True
                break

        # ennemis sol
        if not attacked:
            for enemy in enemies_ground[:]:
                if attack_rect.colliderect(enemy):
                    idx = enemies_ground.index(enemy)
                    enemies_ground.pop(idx)
                    if idx < len(enemy_ground_speeds):
                        try:
                            enemy_ground_speeds.pop(idx)
                        except Exception:
                            pass
                    attacked = True
                    break

        # ennemis sur plateformes
        if not attacked:
            for e_data in enemies_platforms[:]:
                e = e_data['rect']
                if attack_rect.colliderect(e):
                    enemies_platforms = [ed for ed in enemies_platforms if ed['rect'] != e]
                    attacked = True
                    break

        # missiles : si on tape un missile, on le renvoie vers le boss (player-owned, trajectoire rectiligne)
        if not attacked:
            for mm in missiles[:]:
                if attack_rect.colliderect(mm['rect']):
                    if mm.get('owner') == 'boss':
                        # calculer vecteur droit vers la position actuelle du boss
                        bx, by = boss_rect.center
                        mx, my = mm['rect'].center
                        angle = math.atan2(by - my, bx - mx)
                        speed = mm['speed'] * 1.2
                        mm['vel'][0] = math.cos(angle) * speed
                        mm['vel'][1] = math.sin(angle) * speed
                        mm['age'] = 0
                        mm['owner'] = 'player'
                        mm['speed'] = speed
                        mm['target_pos'] = (bx, by)
                    else:
                        # si déjà player-owned, on détruit
                        try:
                            missiles.remove(mm)
                        except ValueError:
                            pass
                    attacked = True
                    break

        # boss : si dans la zone d'attaque, lui infliger 1 dégât
        if not attacked and boss_active and attack_rect.colliderect(boss_rect):
            boss_health -= 1
            attacked = True
            if facing == 1:
                boss_rect.x += 20
            else:
                boss_rect.x -= 20
            if boss_health <= 0:
                screen.fill(colors['white'])
                font = pygame.font.Font(None, 64)
                text = font.render('Boss vaincu ! Vous avez gagné !', True, colors['green'])
                screen.blit(text, (150, 300))
                pygame.display.flip()
                pygame.time.wait(3000)
                pygame.quit()
                sys.exit()

    # collisions Mario <-> petits ennemis (stomp ou dommage)
    for enemy in enemies_air[:]:
        if mario_rect.colliderect(enemy):
            if mario_rect.bottom <= enemy.top + 10 and velocity_y > 0:
                mario_rect.bottom = enemy.top
                velocity_y = jump * 0.8
                idx = enemies_air.index(enemy)
                enemies_air.pop(idx)
                if idx < len(enemy_air_speeds):
                    try:
                        enemy_air_speeds.pop(idx)
                    except Exception:
                        pass
            else:
                lives -= 1
                mario_rect.x = max(0, mario_rect.x - 100)
                if lives <= 0:
                    running = False

    for enemy in enemies_ground[:]:
        if mario_rect.colliderect(enemy):
            if mario_rect.bottom <= enemy.top + 10 and velocity_y > 0:
                mario_rect.bottom = enemy.top
                velocity_y = jump * 0.8
                idx = enemies_ground.index(enemy)
                enemies_ground.pop(idx)
                if idx < len(enemy_ground_speeds):
                    try:
                        enemy_ground_speeds.pop(idx)
                    except Exception:
                        pass
            else:
                lives -= 1
                mario_rect.x = max(0, mario_rect.x - 100)
                if lives <= 0:
                    running = False

    for e_data in enemies_platforms[:]:
        e = e_data['rect']
        if mario_rect.colliderect(e):
            if mario_rect.bottom <= e.top + 10 and velocity_y > 0:
                mario_rect.bottom = e.top
                velocity_y = jump * 0.8
                enemies_platforms = [ed for ed in enemies_platforms if ed['rect'] != e]
            else:
                lives -= 1
                mario_rect.x = max(0, mario_rect.x - 100)
                if lives <= 0:
                    running = False

    # interaction Mario <-> Boss (stomp ou dommage)
    if boss_active and mario_rect.colliderect(boss_rect):
        if mario_rect.bottom <= boss_rect.top + 22 and velocity_y > 0:
            boss_health -= 1
            velocity_y = jump * 0.9
            mario_rect.bottom = boss_rect.top
            if boss_health <= 0:
                screen.fill(colors['white'])
                font = pygame.font.Font(None, 64)
                text = font.render('Boss vaincu ! Vous avez gagné !', True, colors['green'])
                screen.blit(text, (150, 300))
                pygame.display.flip()
                pygame.time.wait(3000)
                pygame.quit()
                sys.exit()
        else:
            lives -= 1
            mario_rect.x = max(0, mario_rect.x - 150)
            if lives <= 0:
                running = False

    # missiles collisions avec le boss (seulement player-owned infligent des dégâts)
    for m in missiles[:]:
        if m.get('owner') == 'player' and boss_active and m['rect'].colliderect(boss_rect):
            try:
                missiles.remove(m)
            except ValueError:
                pass
            boss_health -= 1
            if boss_health <= 0:
                screen.fill(colors['white'])
                font = pygame.font.Font(None, 64)
                text = font.render('Boss vaincu ! Vous avez gagné !', True, colors['green'])
                screen.blit(text, (150, 300))
                pygame.display.flip()
                pygame.time.wait(3000)
                pygame.quit()
                sys.exit()

    # activation goal si boss non actif
    if not boss_active and mario_rect.colliderect(goal_platform):
        boss_active = True

    # boost box
    if boost_box.x > -500 and mario_rect.colliderect(boost_box):
        boost_box.x = -1000
        lives += 1
        if not is_tall:
            mario = mario_tall_img
            old_bottom = mario_rect.bottom
            mario_rect = mario.get_rect(topleft=(mario_rect.x, mario_rect.y - 50))
            mario_rect.bottom = old_bottom
            is_tall = True
            boosted_jump = jump * 1.5

    # dessin & caméra
    camera = move_camera(camera, mario_rect)
    screen.fill(colors['sky'])

    # sol global
    ground_rect = pygame.Rect(0, Y_GROUND + 1, WORLD_WIDTH, SCREEN_H - Y_GROUND)
    pygame.draw.rect(screen, colors['ground'], ground_rect.move(camera.topleft))

    # plateformes
    for plat in platforms:
        pygame.draw.rect(screen, colors['blue'], plat.move(camera.topleft))

    # goal / boost / obstacles
    pygame.draw.rect(screen, colors['green'], goal_platform.move(camera.topleft))
    pygame.draw.rect(screen, colors['yellow'], boost_box.move(camera.topleft))
    for obstacle in obstacles:
        pygame.draw.rect(screen, colors['green'], obstacle.move(camera.topleft))

    # petits ennemis
    for enemy in enemies_air + enemies_ground + [e['rect'] for e in enemies_platforms]:
        screen.blit(enemy_image, enemy.move(camera.topleft).topleft)

    # missiles (dessin) — couleur différente selon propriétaire
    for m in missiles:
        col = colors['black'] if m.get('owner') == 'boss' else colors['yellow']
        pygame.draw.rect(screen, col, m['rect'].move(camera.topleft))

    # boss (si actif) + barre de vie
    if boss_active:
        if boss_rect.bottom > Y_GROUND:
            boss_rect.bottom = Y_GROUND
        pygame.draw.rect(screen, colors['red'], boss_rect.move(camera.topleft))
        bar_bg = pygame.Rect(boss_rect.x + 10, boss_rect.y - 26, 220, 14)
        pygame.draw.rect(screen, colors['black'], bar_bg.move(camera.topleft))
        health_width = int(220 * max(0, boss_health) / 12)
        bar_fill = pygame.Rect(boss_rect.x + 10, boss_rect.y - 26, health_width, 14)
        pygame.draw.rect(screen, colors['green'], bar_fill.move(camera.topleft))
        font = pygame.font.Font(None, 24)
        hp_text = font.render(f'HP: {boss_health}', True, colors['white'])
        screen.blit(hp_text, (boss_rect.x + 12 - camera.left, boss_rect.y - 48 - camera.top))

    # afficher zone d'attaque temporairement
    if attack_timer > 0 and attack_timer >= ATTACK_COOLDOWN_FRAMES - 4:
        if facing == 1:
            debug_attack = pygame.Rect(mario_rect.right, mario_rect.top + ATTACK_OFFSET_Y, ATTACK_WIDTH, ATTACK_HEIGHT)
        else:
            debug_attack = pygame.Rect(mario_rect.left - ATTACK_WIDTH, mario_rect.top + ATTACK_OFFSET_Y, ATTACK_WIDTH, ATTACK_HEIGHT)
        pygame.draw.rect(screen, (255, 255, 255), debug_attack.move(camera.topleft), 2)

    # Mario
    if mario_rect.bottom > Y_GROUND:
        mario_rect.bottom = Y_GROUND
    screen.blit(mario, mario_rect.move(camera.topleft).topleft)

    # UI vies
    font = pygame.font.Font(None, 36)
    text = font.render(f'Vies: {lives}', True, colors['black'])
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

# fin
screen.fill(colors['black'])
font = pygame.font.Font(None, 74)
text = font.render('Game Over', True, colors['red'])
screen.blit(text, (300, 250))
pygame.display.flip()
pygame.time.wait(3000)
pygame.quit()
sys.exit()
