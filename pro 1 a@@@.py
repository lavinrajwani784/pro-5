import pygame
pygame.init()
screen = pygame.display.set_mode((600,400))
pygame.display.set_caption("move the square")
x = 250
y = 150
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= 5

    if keys[pygame.K_RIGHT]:
            x += 5

    if keys[pygame.K_UP]:
            y -= 5

    if keys[pygame.K_DOWN]:
            y += 5

    screen.fill((255,255,255))
    pygame.draw.rect(screen,(0,100,255),(x,y,50,50))
    pygame.display.update()
pygame.quit()