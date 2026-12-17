import pygame

pygame.init()
ventana = pygame.display.set_mode((600, 400))
pygame.display.set_caption("2. Una pared solida | Izquierda y derecha")
reloj = pygame.time.Clock()
fuente = pygame.font.Font(None, 28)

jugador = pygame.Rect(400, 180, 40, 40)
pared = pygame.Rect(300, 100, 40, 200)
velocidad = 4

run = True
while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
        elif e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            run = False

    if not run:
        break

    # 1. Decidir cuánto se moverá el jugador en este fotograma.
    teclas = pygame.key.get_pressed()
    dx = 0
    if teclas[pygame.K_LEFT]:
        dx -= velocidad
    if teclas[pygame.K_RIGHT]:
        dx += velocidad

    # 2. Intentar el movimiento horizontal.
    jugador.x += dx
    # 2. Intentar el movimiento horizontal.
    jugador.x += dx
    choco = jugador.colliderect(pared)
    if choco:
        if dx > 0:  # Venía de la izquierda, moviéndose a la derecha.
            jugador.right = pared.left
        elif dx < 0:  # Venía de la derecha, moviéndose a la izquierda.
            jugador.left = pared.right

    jugador.clamp_ip(ventana.get_rect())

    if choco:
        mensaje = "La pared me detiene"
    else:
        mensaje = "Mueve al jugador con izquierda y derecha"

    ventana.fill((240, 240, 240))
    pygame.draw.rect(ventana, (130, 130, 130), pared)
    pygame.draw.rect(ventana, (50, 110, 240), jugador)
    ventana.blit(fuente.render(mensaje, True, (30, 30, 30)), (15, 15))
    pygame.display.update()
    reloj.tick(60)

pygame.quit()