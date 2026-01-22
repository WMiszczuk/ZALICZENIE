import pygame
from pygame import display

display.set_mode()

food_items = [
    {
        "name": "Mokra karma",
        "type": "wet",
        "value": "+100%",
        "image": None,
        'image_path' : "assets/wszystko/wet_food.png",
        "rect": pygame.Rect(100, 250, 150, 150)
    },
    {
        "name": "Sucha karma",
        "type": "dry",
        "value": "+70%",
        "image": None,
        'image_path' : "assets/wszystko/dry_food.png",
        "rect": pygame.Rect(325, 250, 150, 150)
    },
    {
        "name": "Smaczki",
        "type": "snack",
        "value": "+30%",
        "image": None,
        'image_path' : "assets/wszystko/cat_snack.png",
        "rect": pygame.Rect(550, 250, 150, 150)
    }
]

def load_food_images():
    for food in food_items:
        food["image"] = pygame.image.load(food["image_path"]).convert_alpha()



def draw_food_screen(screen, cat):
    screen.fill((200, 200, 200))  # tło

    font = pygame.font.SysFont(None, 32)
    small_font = pygame.font.SysFont(None, 24)

    title = font.render("Daj saszetę (albo inne jedzenie)", True, (0, 0, 0))
    screen.blit(title, (screen.get_width() // 2 - title.get_width() // 2, 100))

    for food in food_items:

        pygame.draw.rect(screen, (150, 150, 150), food["rect"])
        # obrazek
        image = pygame.transform.scale(food["image"], (140, 140))
        screen.blit(image, (food["rect"].x + 5, food["rect"].y + 5))

        # nazwa
        name_text = small_font.render(food["name"], True, (0, 0, 0))
        screen.blit(
            name_text,
            (food["rect"].centerx - name_text.get_width() // 2, food["rect"].bottom + 5)
        )

        # wartość
        value_text = small_font.render(food["value"], True, (50, 50, 50))
        screen.blit(
            value_text,
            (food["rect"].centerx - value_text.get_width() // 2, food["rect"].bottom + 25)
        )
    back_button = pygame.Rect(50, 500, 150, 50)
    pygame.draw.rect(screen, (155, 155, 155), back_button)
    pygame.draw.rect(screen, (0, 0, 0), back_button, 2)
    back_text = small_font.render("Cofnij", True, (0, 0, 0))
    screen.blit(back_text, back_text.get_rect(center=back_button.center))

def handle_food_click(mouse_pos, cat):
    for food in food_items:
        if food["rect"].collidepoint(mouse_pos):
            success = cat.feed(food["type"])
            return True

    return False

