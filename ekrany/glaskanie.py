import pygame
import random
import math

assets = {}
phase = "RUNNING"
hand_rect = pygame.Rect(0, 0, 120, 120)
hand_down = False
hand_anim_time = 0
animating = False

WIDTH, HEIGHT = 800, 600

#grafiki
def load_assets(cat_key=None):
    if "hand_up" not in assets:
        assets["hand_up"] = pygame.image.load("assets/wszystko/hand_up.png").convert_alpha()
        assets["hand_down"] = pygame.image.load("assets/wszystko/hand_down.png").convert_alpha()
    if cat_key:
        key = f"{cat_key}_lewo_1"
        if key not in assets:
            try:
                assets[key] = pygame.image.load(f"assets/koty/{key}.png").convert_alpha()
            except:
                assets[key] = None

#reset
def reset_petting_game(selected_cat_data):
    global phase, hand_down, hand_anim_time, animating
    phase = "RUNNING"
    hand_down = False
    hand_anim_time = 0
    animating = False
    load_assets(selected_cat_data["image_key"] if selected_cat_data else None)

def update_petting_game(dt):
    global hand_anim_time, hand_down, animating, hand_rect
    base_y = HEIGHT // 2 - 30
    x = WIDTH // 2 - 110
    offset = 0
    if animating:
        hand_anim_time += dt
        if hand_anim_time < 150:
            hand_down = True
            offset = 12
        elif hand_anim_time < 300:
            hand_down = False
            offset = -6
        else:
            animating = False
            hand_down = False
            hand_anim_time = 0
    hand_rect = pygame.Rect(0, 0, 120, 120)
    hand_rect.center = (x, base_y + offset)

#rysowanie

def draw_petting_game(screen, cat, selected_cat_data):
    load_assets(selected_cat_data["image_key"] if selected_cat_data else None)
    screen.fill((255, 255, 255))
    font = pygame.font.SysFont("couriernew", 28, bold=True)
    small = pygame.font.SysFont("couriernew", 20)
    title = font.render("Głaskanie", True, (0, 0, 0))
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 80)))

    if selected_cat_data:
        cat_key = selected_cat_data["image_key"]
        img_key = f"{cat_key}_lewo_1"
        img = assets.get(img_key)
        if not img:
            img = selected_cat_data["image"]
        if img:
            scaled_cat = pygame.transform.scale(img, (280, 280))
            cat_rect = scaled_cat.get_rect(center=(WIDTH // 2 - 190, HEIGHT // 2 + 10))
            screen.blit(scaled_cat, cat_rect.topleft)

    img = assets["hand_down"] if hand_down else assets["hand_up"]
    scaled_hand = pygame.transform.scale(img, (hand_rect.width, hand_rect.height))
    hand_rect.size = (scaled_hand.get_width(), scaled_hand.get_height())
    screen.blit(scaled_hand, scaled_hand.get_rect(center=hand_rect.center))

    back_button = pygame.Rect(50, 500, 150, 50)
    pygame.draw.rect(screen, (155, 155, 155), back_button)
    pygame.draw.rect(screen, (0, 0, 0), back_button, 2)
    back_text = small.render("Cofnij", True, (0, 0, 0))
    screen.blit(back_text, back_text.get_rect(center=back_button.center))

#klikanie
def handle_petting_click(mouse_pos, cat):
    global animating, hand_anim_time, hand_down
    animating = True
    hand_anim_time = 0
    cat.pet()
    return None
