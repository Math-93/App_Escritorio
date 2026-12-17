import pygame

pygame.init()

ventana = pygame.display.set_mode((500, 400))

x = 250
y = 200

reloj = pygame.time.Clock()

corriendo = True

while corriendo:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]:
        x -= 10

    if teclas[pygame.K_RIGHT]:
        x += 10

    if teclas[pygame.K_UP]:
        y -= 10

    if teclas[pygame.K_DOWN]:
        y += 10

    ventana.fill((30, 30, 50))

    pygame.draw.circle(
        ventana,
        (0, 255, 0),
        (x, y),
        25
    )

    pygame.display.update()

    reloj.tick(60)

pygame.quit()