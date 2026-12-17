import pygame

pygame.init()

ventana = pygame.display.set_mode((800, 500))
pygame.display.set_caption("Pelota rebotando")

x = 250
y = 200

vx = 4
vy = 3

radio = 20

reloj = pygame.time.Clock()

corriendo = True

while corriendo:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    x += vx
    y += vy

    # Rebote horizontal
    if x - radio <= 0 or x + radio >= 800:
        vx = -vx

    # Rebote vertical
    if y - radio <= 0 or y + radio >= 500:
        vy = -vy

    ventana.fill((30, 30, 50))

    pygame.draw.circle(
        ventana,
        (255, 100, 100),
        (x, y),
        radio
    )

    pygame.display.update()

    reloj.tick(60)

pygame.quit()