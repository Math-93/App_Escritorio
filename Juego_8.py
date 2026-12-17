import pygame

class Bloque(pygame.sprite.Sprite):
    """Sprite rectangular, parecido a GameSprite, con una imagen de color."""

    def __init__(self, color, x, y, ancho, alto):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((ancho, alto))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)


pygame.init()
ventana = pygame.display.set_mode((600, 400))
pygame.display.set_caption("4. Varias paredes | Flechas | R: reiniciar")
reloj = pygame.time.Clock()
fuente = pygame.font.Font(None, 28)

jugador = Bloque((50, 110, 240), 70, 180, 40, 40)

# Un grupo reúne las paredes para dibujarlas y comprobar colisiones.
barriers = pygame.sprite.Group()
w1 = Bloque((130, 130, 130), 220, 80, 30, 240)
w2 = Bloque((130, 130, 130), 340, 240, 180, 30)
w3 = Bloque((130, 130, 130), 440, 80, 30, 90)
barriers.add(w1, w2, w3)
velocidad = 4
run = True
while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
        elif e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                run = False
            elif e.key == pygame.K_r:
                jugador.rect.topleft = (70, 180)

    if not run:
        break

    teclas = pygame.key.get_pressed()
    dx = 0
    dy = 0
    if teclas[pygame.K_LEFT]:
        dx -= velocidad
    if teclas[pygame.K_RIGHT]:
        dx += velocidad
    if teclas[pygame.K_UP]:
        dy -= velocidad
    if teclas[pygame.K_DOWN]:
        dy += velocidad
    jugador.rect.x += dx
    paredes_tocadas = pygame.sprite.spritecollide(jugador, barriers, False)
    for pared in paredes_tocadas:
        if dx > 0:
            jugador.rect.right = min(jugador.rect.right, pared.rect.left)
        elif dx < 0:
            jugador.rect.left = max(jugador.rect.left, pared.rect.right)

    # 2. Después mover y resolver SOLO el eje vertical.
    jugador.rect.y += dy
    paredes_tocadas = pygame.sprite.spritecollide(jugador, barriers, False)
    for pared in paredes_tocadas:
        if dy > 0:
            jugador.rect.bottom = min(jugador.rect.bottom, pared.rect.top)
        elif dy < 0:
            jugador.rect.top = max(jugador.rect.top, pared.rect.bottom)

    jugador.rect.clamp_ip(ventana.get_rect())
    ventana.fill((240, 240, 240))
    barriers.draw(ventana)
    ventana.blit(jugador.image, jugador.rect)
    texto = "Flechas: mover | R: reiniciar | Las paredes detienen"
    ventana.blit(fuente.render(texto, True, (30, 30, 30)), (15, 15))
    pygame.display.update()
    reloj.tick(60)

pygame.quit()