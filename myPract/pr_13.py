.
import pygame

pygame.init()
dis = pygame.display.set_mode((400, 400))
GRAY = (192, 192, 192)
LightCyan = (200, 100, 0)
BLACK = (0, 0, 0)

font = pygame.font.SysFont(None, 24)

dis_over = False
while not dis_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            dis_over = True
            pygame.quit()

    dis.fill(GRAY)

    number = 1

    for y in range(10, 350, 55):
        for x in range(10, 350, 55):
            pygame.draw.rect(dis, LightCyan, (x, y, 50, 50), 1)

            text_surface = font.render(str(numb er), True, BLACK)
            text_rect = text_surface.get_rect(center=(x + 25, y + 25))
            dis.blit(text_surface, text_rect)

            number += 1

    pygame.display.update()

quit()
