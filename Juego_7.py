import pygame

pygame.init()
ventana = pygame.display.set_mode((600, 400))
pygame.display.set_caption("3. Recoger una moneda | Flechas | R: reiniciar")
reloj = pygame.time.Clock()
fuente = pygame.font.Font(None, 28)

# Un sprite tendrá una imagen (image) y un rectángulo (rect).
# Surface crea aquí una imagen sencilla; no cargamos un archivo.
jugador = pygame.sprite.Sprite()
jugador.image = pygame.Surface((40, 40))
jugador.image.fill((50, 110, 240))
jugador.rect = jugador.image.get_rect()
jugador.rect.topleft = (70, 180)

moneda = pygame.sprite.Sprite()
moneda.image = pygame.Surface((30, 30))
moneda.image.fill((245, 190, 30))
moneda.rect = moneda.image.get_rect()
moneda.rect.topleft = (350, 185)

moneda_2 = pygame.sprite.Sprite()
moneda_2.image = pygame.Surface((30, 30))
moneda_2.image.fill((245, 190, 30))
moneda_2.rect = moneda.image.get_rect()
moneda_2.rect.topleft = (400, 300)

velocidad = 4
moneda_visible = True
moneda_2_visible = True
puntos = 0
run = True
while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
        elif e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                run = False
            elif e.key == pygame.K_f:
                jugador.rect.topleft = (70, 180)
                moneda_visible = True
                puntos = 0

    if not run:
        break

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        jugador.rect.x -= velocidad
    if teclas[pygame.K_RIGHT]:
        jugador.rect.x += velocidad
    if teclas[pygame.K_UP]:
        jugador.rect.y -= velocidad
    if teclas[pygame.K_DOWN]:
        jugador.rect.y += velocidad
    jugador.rect.clamp_ip(ventana.get_rect())

    # collide_rect recibe dos sprites y compara sus rectángulos.
    '''if moneda_visible and pygame.sprite.collide_rect(jugador, moneda):
        moneda_visible = False
        puntos += 1

    ventana.fill((240, 240, 240))
    if moneda_visible:
        ventana.blit(moneda.image, moneda.rect)
    ventana.blit(jugador.image, jugador.rect)

    if moneda_2_visible and pygame.sprite.collide_rect(jugador, moneda_2):
            moneda_2_visible = False
            puntos += 1
    
    ventana.fill((240, 240, 240))
    if moneda_2_visible:
        ventana.blit(moneda_2.image, moneda_2.rect)
    ventana.blit(jugador.image, jugador.rect)'''

    if moneda_visible and pygame.sprite.collide_rect(jugador, moneda):
        moneda_visible = False
        puntos += 1

    # Comprobar la segunda moneda de forma independiente.
    if moneda_2_visible and pygame.sprite.collide_rect(jugador, moneda_2):
        moneda_2_visible = False
        puntos += 1

    ventana.fill((240, 240, 240))
    if moneda_2_visible:
        ventana.blit(moneda.image, moneda.rect)
    if moneda_2_visible:
        ventana.blit(moneda_2.image, moneda_2.rect)
    ventana.blit(jugador.image, jugador.rect)

    texto = f"Puntos: {puntos} | Flechas: mover | F: reiniciar"
    ventana.blit(fuente.render(texto, True, (30, 30, 30)), (15, 15))
    pygame.display.update()
    reloj.tick(60)

pygame.quit()