
import pygame
import random
import math
screen_width = 800
screen_height = 600
playerstart_x = 370
playerstart_y = 380
enemystart__y__min = 50
enemystart__y__max = 150
enemyspeed__x = 4
enemyspeed__y = 40
bullet_speed__y = 10
collision_distance = 27
pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
background = pygame.image.load('bg.jpg')
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load('UfO.png')
pygame.display.set_icon(icon)
playerimg = pygame.image.load('Player.png')
player_x = playerstart_x
player_y = playerstart_y
player_x_change = 0
enemyimg = []
enemy_x = []
enemy_y = []
x_change = []
y_change = []
num_of_enemies = 6
for i in range(num_of_enemies):
    enemyimg.append(pygame.image.load('enemy.jpg'))
    enemy_x.append(random.randint(0, 736))
    enemy_y.append(random.randint(enemystart__y__min, enemystart__y__max))
    x_change.append(enemyspeed__x)
    y_change.append(enemyspeed__y)
bulletimg = pygame.image.load('bullet.png')
bullet_x = 0
bullet_y = player_y
bullet_y_change = bullet_speed__y
bullet_state = "ready"
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
text_x = 10
text_y = 10
over_font = pygame.font.Font('freesansbold.ttf', 64)
def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))
def player(x, y):
    screen.blit(playerimg, (x, y))
def enemy(x, y, i):
    screen.blit(enemyimg[i], (x, y))
def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletimg, (x + 16, y + 10))
def is_collision(enemy_x, enemy_y, bullet_x, bullet_y):
    distance = math.sqrt((math.pow(enemy_x - bullet_x, 2)) + (math.pow(enemy_y - bullet_y, 2)))
    return distance < collision_distance
running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_x_change = -5
            if event.key == pygame.K_RIGHT:
                player_x_change = 5
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bullet_x = player_x
                    fire_bullet(bullet_x, bullet_y)
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                player_x_change = 0
        player_x += player_x_change
        player_x=max(0, min(player_x, screen_width - 64))
        for i in range(num_of_enemies):
            enemy_x[i] += x_change[i]
            if enemy_x[i] <= 0:
                x_change[i] = enemyspeed__x
                enemy_y[i] += y_change[i]
            elif enemy_x[i] >= 736:
                x_change[i] = -enemyspeed__x
                enemy_y[i] += y_change[i]
            collision = is_collision(enemy_x[i], enemy_y[i], bullet_x, bullet_y)
            if collision:
                bullet_y = player_y
                bullet_state = "ready"
                score_value += 1
                enemy_x[i] = random.randint(0, 736)
                enemy_y[i] = random.randint(enemystart__y__min, enemystart__y__max)
            enemy(enemy_x[i], enemy_y[i], i)
            if bullet_y <= 0:
                bullet_y = player_y
                bullet_state = "ready"
            elif bullet_state == "fire":
                fire_bullet(bullet_x, bullet_y)
                bullet_y -= bullet_y_change
    player(player_x, player_y)
    show_score(text_x, text_y)
    pygame.display.update()