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
icon = pygame.image.load('UfO.jpg')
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
    enemyimg.append(pygame.image.load('enemy.png'))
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
    
