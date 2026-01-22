import tkinter

import pygame





def draw_bar(
    screen,
    x: int,
    y: int,
    value: int,
    color: tuple,
    label: str,
    font,
):
    BAR_WIDTH = 200
    BAR_HEIGHT = 20

    # tło
    pygame.draw.rect(screen, (80, 80, 80), (x, y, BAR_WIDTH, BAR_HEIGHT))

    # wypełnienie
    pct = max(0, min(100, value))
    if pct >= 100:
        fill_width = BAR_WIDTH
    else:
        fill_width = int((pct / 100.0) * BAR_WIDTH)
    pygame.draw.rect(screen, color, (x, y, fill_width, BAR_HEIGHT))

    # ramka
    pygame.draw.rect(
        screen, (0, 0, 0), (x, y, BAR_WIDTH, BAR_HEIGHT), 2
    )

    # opis
    text = font.render(label, True, (0, 0, 0))
    screen.blit(text, (x - 110, y))

