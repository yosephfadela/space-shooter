import pygame
import sys
from random import randint

pygame.init()

# Creating, captioning and coloring the display window
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
game_window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Space Shooter")

clock = pygame.time.Clock()

# load the game graphics
bg_image = pygame.image.load("assets/background.png").convert()
space_ship_image = pygame.image.load("assets/playerShip2_orange.png").convert_alpha()
sh_rect = space_ship_image.get_rect()

laser_image = pygame.image.load("assets/laserBlue01.png").convert_alpha()
laser_shots = []

meteor_image = pygame.image.load("assets/meteorBrown_big1.png").convert_alpha()
meteors = []

score_counter = 0
font = pygame.font.Font("assets/impact.ttf", 60)
text = font.render(f"Score: {score_counter}", True, "white")

can_shoot = True
create_meteor = True

while True:
    clock.tick(120)
    game_window.blit(bg_image, (0, 0))
    game_window.blit(text, (30, 50))

    if can_shoot is False:
        if pygame.time.get_ticks() - shoot_time > 500:
            can_shoot = True

    if create_meteor is False:
        if pygame.time.get_ticks() - meteor_creation_time > 600:
            create_meteor = True

    if create_meteor is True:
        meteor_rect = meteor_image.get_rect()
        meteor_rect.center = (WINDOW_WIDTH / 2 + randint(-700, 700), -100)
        meteors.append(meteor_rect)
        create_meteor = False
        meteor_creation_time = pygame.time.get_ticks()

    for meteor in meteors:
        meteor.y += 5
        game_window.blit(meteor_image, meteor)

    for meteor in meteors:
        if meteor.y > WINDOW_HEIGHT:
            meteors.remove(meteor)

            # events -> inputs
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONUP and can_shoot:
            can_shoot = False
            shoot_time = pygame.time.get_ticks()
            laser_rect = laser_image.get_rect()
            laser_shots.append(laser_rect)
            laser_rect.midbottom = sh_rect.midtop

    sh_rect.center = pygame.mouse.get_pos()
    game_window.blit(space_ship_image, sh_rect)

    # move laser shots upwards
    for laser in laser_shots:
        laser.y -= 5
        game_window.blit(laser_image, laser)

    # delete lasers out of game window bounds
    for laser in laser_shots:
        if laser.bottom < 0:
            laser_shots.remove(laser)

    for meteor in meteors:
        if sh_rect.colliderect(meteor):
            pygame.quit()
            sys.exit()

    for meteor in meteors:
        for laser in laser_shots:
            if meteor.colliderect(laser):
                meteors.remove(meteor)
                laser_shots.remove(laser)
                score_counter += 1
                text = font.render(f"Score: {score_counter}", True, "white")

    # update the display
    pygame.display.update()

