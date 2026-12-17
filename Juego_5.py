import pygame

pygame.init()
ventana = pygame.display.set_mode((600, 400))
pygame.display.set_caption("1. Detectar una colision | Usa las flechas")
reloj = pygame.time.Clock()
fuente = pygame.font.Font(None, 28)

# Rect(x, y, ancho, alto). El rectángulo guarda posición y tamaño.
jugador = pygame.Rect(70, 180, 40, 40)
bloque = pygame.Rect(300, 150, 100, 100)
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

    # 1. Mover al jugador con las teclas que están presionadas.
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        jugador.x -= velocidad
    if teclas[pygame.K_RIGHT]:
        jugador.x += velocidad
    if teclas[pygame.K_UP]:
        jugador.y -= velocidad
    if teclas[pygame.K_DOWN]:
        jugador.y += velocidad
    jugador.clamp_ip(ventana.get_rect())

    # 2. Detectar la colisión. El resultado es True o False.
    if jugador.colliderect(bloque):
        color_jugador = (230, 250, 60)
        mensaje = "Hay colision: el jugador se vuelve rojo"
    else:
        color_jugador = (250, 110, 240)
        mensaje = "Sin colision: el jugador es azul"

    # 3. Dibujar el resultado de este fotograma.
    ventana.fill((240, 240, 240))
    pygame.draw.rect(ventana, (130, 130, 130), bloque)
    pygame.draw.rect(ventana, color_jugador, jugador)
    ventana.blit(fuente.render(mensaje, True, (30, 30, 30)), (15, 15))
    pygame.display.update()
    reloj.tick(60)

pygame.quit()