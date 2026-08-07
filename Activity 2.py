import pygame
import random
import math

pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)

# Player
player_x = 370
player_y = 500
player_change = 0

# Enemies
num_of_enemies = 7
enemy_x = []
enemy_y = []
enemy_change = []

for i in range(num_of_enemies):
    enemy_x.append(random.randint(0, 750))
    enemy_y.append(random.randint(50, 150))
    enemy_change.append(4)

# Bullet
bullet_x = 0
bullet_y = player_y
bullet_speed = 10
bullet_state = "ready"

# Score
score = 0
font = pygame.font.Font(None, 40)
big_font = pygame.font.Font(None, 80)

# Functions
def draw_player(x, y):
    pygame.draw.rect(screen, GREEN, (x, y, 50, 50))

def draw_enemy(x, y):
    pygame.draw.rect(screen, RED, (x, y, 50, 50))

def draw_bullet(x, y):
    pygame.draw.rect(screen, YELLOW, (x + 20, y, 10, 20))

def show_score():
    text = font.render("Score: " + str(score), True, WHITE)
    screen.blit(text, (10, 10))

def game_over():
    text = big_font.render("GAME OVER", True, WHITE)
    screen.blit(text, (180, 250))

def you_win():
    text = big_font.render("YOU WIN!", True, WHITE)
    screen.blit(text, (220, 250))

def is_collision(ex, ey, bx, by):
    distance = math.sqrt((ex - bx) ** 2 + (ey - by) ** 2)
    return distance < 30

# Game Loop
running = True

while running:

    screen.fill(BLACK)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT:
                player_change = -5

            if event.key == pygame.K_RIGHT:
                player_change = 5

            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bullet_x = player_x
                bullet_y = player_y
                bullet_state = "fire"

        if event.type == pygame.KEYUP:

            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                player_change = 0

    # Player Movement
    player_x += player_change

    if player_x < 0:
        player_x = 0

    if player_x > 750:
        player_x = 750

    # Enemy Movement
    for i in range(num_of_enemies):

        enemy_x[i] += enemy_change[i]

        if enemy_x[i] <= 0:
            enemy_change[i] = 4
            enemy_y[i] += 40

        if enemy_x[i] >= 750:
            enemy_change[i] = -4
            enemy_y[i] += 40

        # Game Over
        if enemy_y[i] > 450:
            screen.fill(BLACK)
            game_over()
            pygame.display.update()
            pygame.time.delay(3000)
            running = False

        # Collision
        if is_collision(enemy_x[i], enemy_y[i], bullet_x, bullet_y):

            score += 1
            bullet_state = "ready"
            bullet_y = player_y

            enemy_x[i] = random.randint(0, 750)
            enemy_y[i] = random.randint(50, 150)

            # Win Condition
            if score >= 10:
                screen.fill(BLACK)
                you_win()
                pygame.display.update()
                pygame.time.delay(3000)
                running = False

        draw_enemy(enemy_x[i], enemy_y[i])

    # Bullet Movement
    if bullet_state == "fire":

        draw_bullet(bullet_x, bullet_y)
        bullet_y -= bullet_speed

        if bullet_y <= 0:
            bullet_state = "ready"
            bullet_y = player_y

    # Draw Player
    draw_player(player_x, player_y)

    # Show Score
    show_score()

    pygame.display.update()

pygame.quit()