import pygame
from pygame.locals import *

# Inicjalizacja Pygame
pygame.init()

# Ustawienia okna
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Prostokąty i kwadraty")

# Kolory
WHITE = (255, 255, 255)
BLUE = (50, 100, 200)
GREEN = (0, 200, 50)
RED = (200, 50, 50)

# Gracz
player_width, player_height = 50, 60
player_x, player_y = 100, HEIGHT - player_height - 50
player_vel_x, player_vel_y = 0, 0
player_speed = 5
gravity = 0.5
jump_strength = -12
on_ground = False
facing_right = True

# Dash
dash_speed = 100
dash_cooldown = 500  # ms
last_dash = 0

# Platformy
platforms = [
    pygame.Rect(0, HEIGHT - 40, WIDTH, 40),   # ziemia
    pygame.Rect(200, 450, 200, 20),
    pygame.Rect(500, 350, 200, 20),
]

# Blok kończący grę
death_block = pygame.Rect(650, HEIGHT - 80, 80, 40)

# Główna pętla
clock = pygame.time.Clock()
running = True
while running:
    dt = clock.tick(60)  # delta time w ms
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False

    # Sterowanie
    keys = pygame.key.get_pressed()
    player_vel_x = 0
    if keys[K_LEFT]:
        player_vel_x = -player_speed
        facing_right = False
    if keys[K_RIGHT]:
        player_vel_x = player_speed
        facing_right = True
    if keys[K_SPACE] and on_ground:
        player_vel_y = jump_strength
        on_ground = False

    # Dash (Z)
    if keys[K_z]:
        now = pygame.time.get_ticks()
        if now - last_dash > dash_cooldown:
            if facing_right:
                player_vel_x = dash_speed
            else:
                player_vel_x = -dash_speed
            last_dash = now

    # Grawitacja
    player_vel_y += gravity

    # Prostokąt gracza
    player_rect = pygame.Rect(player_x, player_y, player_width, player_height)

    # --- RUCH PO OSI X ---
    player_rect.x += player_vel_x
    for platform in platforms:
        if player_rect.colliderect(platform):
            if player_vel_x > 0:  # ruch w prawo
                player_rect.right = platform.left
            elif player_vel_x < 0:  # ruch w lewo
                player_rect.left = platform.right

    # --- RUCH PO OSI Y ---
    player_rect.y += player_vel_y
    on_ground = False
    for platform in platforms:
        if player_rect.colliderect(platform):
            if player_vel_y > 0:  # spadanie
                player_rect.bottom = platform.top
                player_vel_y = 0
                on_ground = True
            elif player_vel_y < 0:  # uderzenie głową
                player_rect.top = platform.bottom
                player_vel_y = 0

    # Zapisz nowe pozycje
    player_x, player_y = player_rect.x, player_rect.y

    # --- Sprawdź kolizję z czerwonym blokiem ---
    if player_rect.colliderect(death_block):
        print("Dotknąłeś czerwonego bloku! Koniec gry.")
        running = False

    # Rysowanie
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player_rect)
    for platform in platforms:
        pygame.draw.rect(screen, GREEN, platform)
    pygame.draw.rect(screen, RED, death_block)

    pygame.display.flip()

pygame.quit()