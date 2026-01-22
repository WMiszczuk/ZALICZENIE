import pygame
import random


assets = {}

conversation_step = 0
current_dialogue = None

DIALOGUES = [
    (
        ["Znowu dostałam", "pizde z matmy"],
        ["Meow", "meow <3"]
    ),
    (
        ["Idź kotku zobaczyć", "kto się tak drze za oknem"],
        ["Meow", "*może zagraj w ptaszki?*"]
    ),
    (
        ["Ale masz bebola."],
        ["To fałda obronna. -_-"]
    ),
    (
        ["Myślisz że ktoś by", "zauważył gdybym zniknęła?"],
        ["Damn..", "Meow <3"]
    ),
    (
        ["Co mi dzisiaj ciekawego powiesz?"],
        ["Meow meow <3"]
    ),
]

import os

def load_assets(cat_key):
    if "bg" not in assets:
        try:
            bg_raw = pygame.image.load("assets/backgrounds/rozmowa_bg.png").convert()
            assets["bg"] = pygame.transform.scale(bg_raw, (800, 600))
        except:
             assets["bg"] = pygame.Surface((800, 600))
             assets["bg"].fill((200, 200, 255))
    cat_img_key = f"{cat_key}_spanko"
    if cat_img_key not in assets:
        try:
            assets[cat_img_key] = pygame.image.load(f"assets/koty/{cat_img_key}.png").convert_alpha()
        except:
            pass

def enter_talk_mode(cat):
    global conversation_step, current_dialogue
    # 100% towarzystwa
    cat.company = 100
    conversation_step = 0
    current_dialogue = random.choice(DIALOGUES)

def draw_talk_screen(screen, cat, selected_cat_data):
    if not selected_cat_data:
        return

    cat_key = selected_cat_data["image_key"]

    load_assets(cat_key)
    screen.blit(assets["bg"], (0, 0))
    img_key = f"{cat_key}_spanko"
    cat_img = assets.get(img_key)
    
    if cat_img:
        w, h = cat_img.get_size()
        target_width = 150
        scale_factor = target_width / w
        new_w = int(w * scale_factor)
        new_h = int(h * scale_factor)
        
        scaled_img = pygame.transform.scale(cat_img, (new_w, new_h))
      # kanapa
        cat_rect = scaled_img.get_rect(center=(400, 300))
        screen.blit(scaled_img, cat_rect)

    font = pygame.font.SysFont("couriernew", 22, bold=True)

    if not current_dialogue:
        return

    human_lines, cat_lines = current_dialogue
   #człowiek
    if conversation_step >= 1:
        start_x = 70
        start_y = 60
        draw_text_lines(screen, human_lines, start_x, start_y, font)

   #kot
    if conversation_step >= 2:
        start_x = 480
        start_y = 480
        draw_text_lines(screen, cat_lines, start_x, start_y, font)

    # cofnij
    back_button = pygame.Rect(50, 500, 150, 50)
    pygame.draw.rect(screen, (155, 155, 155), back_button)
    pygame.draw.rect(screen, (0, 0, 0), back_button, 2)
    back_text = font.render("Cofnij", True, (0, 0, 0))
    screen.blit(back_text, back_text.get_rect(center=back_button.center))

def draw_text_lines(screen, lines, x, y, font):
    for i, line in enumerate(lines):
        text_surf = font.render(line, True, (0, 0, 0))
        screen.blit(text_surf, (x, y + i * 28))

def handle_talk_click(mouse_pos):
    global conversation_step
    
    back_button = pygame.Rect(50, 500, 150, 50)
    if back_button.collidepoint(mouse_pos):
        return "MAIN"

    if conversation_step < 2:
        conversation_step += 1
    
    return None
