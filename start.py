import pygame
import math

pygame.init()
screen = pygame.display.set_mode((640, 480))

circle_pos = (320, 240)
radius = 50
color = (255, 100, 100)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_x, mouse_y = event.pos
            distance = math.hypot(mouse_x - circle_pos[0], mouse_y - circle_pos[1])
            if distance <= radius:
                print("Circle clicked!")
                color = (100, 255, 100) if color == (255, 100, 100) else (255, 100, 100)

    screen.fill((30, 30, 30))
    pygame.draw.circle(screen, color, circle_pos, radius)
    pygame.display.flip()

pygame.quit()