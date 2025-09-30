# import pygame
#
# pygame.init()
# dis= pygame.display.set_mode((500,500))
#
#
# dis_over=False
# while not dis_over:
#     for event in pygame.event.get():
#         if event.type==pygame.QUIT:
#             print(event)
#             pygame.quit()
#     r=pygame.Rect(150,100,200,200)
#     color=(255,0,0)
#     pygame.draw.rect(dis,color,r,0)
#     r = pygame.Rect(240, 120, 80, 80)
#     color = (255,100,100)
#     pygame.draw.rect(dis, color, r, 0)
#     r = pygame.Rect(240, 220, 50, 80)
#     color = (155, 30, 70)
#     pygame.draw.rect(dis, color, r, 0)
#     pygame.display.update()
# quit()

import pygame

pygame.init()
dis = pygame.display.set_mode((600,600))


dis_over = False
while not dis_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            dis_over = True

    dis.fill((192, 192, 192))

    r = pygame.Rect(150, 300, 200, 200)
    color = (255, 255, 255)
    pygame.draw.ellipse(dis, color, r)

    r = pygame.Rect(170, 200, 160, 160)
    pygame.draw.ellipse(dis, color, r)

    r = pygame.Rect(190, 120, 120, 120)
    pygame.draw.ellipse(dis, color, r)

    pygame.draw.circle(dis, (0, 0, 0), (230, 160), 5)
    pygame.draw.circle(dis, (0, 0, 0), (270, 160), 5)

    pygame.draw.polygon(dis, (255, 165, 0), [(250, 170), (290, 180), (250, 190)])

    pygame.draw.circle(dis, (0, 0, 0), (250, 230), 5)
    pygame.draw.circle(dis, (0, 0, 0), (250, 260), 5)
    pygame.draw.circle(dis, (0, 0, 0), (250, 290), 5)

    pygame.draw.polygon(dis, (0, 120, 0), [(400, 100), (330, 200), (470, 200)])
    pygame.draw.polygon(dis, (0, 120, 0), [(400, 150), (340, 250), (460, 250)])
    pygame.draw.polygon(dis, (0, 120, 0), [(400, 200), (350, 300), (450, 300)])

    pygame.draw.line(dis, (80, 40, 0), (320, 220), (400, 180), 5)
    pygame.draw.line(dis, (80, 40, 0), (340, 250), (400, 180), 5)


    pygame.display.update()

pygame.quit()
quit()


