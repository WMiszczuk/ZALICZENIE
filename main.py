import pygame
import sys
from gra.kot import Kot
from gra.UI import draw_bar
from ekrany import jedzenie, rozmowa, leki, ptaszki
from ekrany.myszki import (
    draw_mouse_game,
    update_mouse_game,
    handle_mouse_click,
    is_mouse_game_finished,
    reset_mouse_game
)
from ekrany.glaskanie import (
    draw_petting_game,
    update_petting_game,
    handle_petting_click,
    reset_petting_game
)


pygame.init()

# ustawienia okna
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TAMAGOCZI")

jedzenie.load_food_images()


pillow_image = pygame.image.load("assets/wszystko/pillow.png").convert_alpha()
mouse_image = pygame.image.load("assets/wszystko/mouse.png").convert_alpha()
mouse_on_pillow_image = pygame.image.load("assets/wszystko/mouse_on_pillow.png").convert_alpha()

mouse_bg = pygame.image.load(
    "assets/backgrounds/mouse_game.png"
).convert()

mouse_assets = {
    "pillow": pillow_image,
    "mouse": mouse_image,
    "mouse_on_pillow": mouse_on_pillow_image,
    "bg": mouse_bg
}
litter_bg = pygame.image.load("assets/backgrounds/litter_bg.png").convert()
poop_image = pygame.image.load("assets/wszystko/poop.png").convert_alpha()
paw_image = pygame.image.load("assets/koty/cat_pawn.png").convert_alpha()

# koty 
szary_cat_image = pygame.image.load("assets/koty/szary_przod_ 1.png").convert_alpha()
czarny_cat_image = pygame.image.load("assets/koty/czarny_przod_ 1.png").convert_alpha()
brazowy_cat_image = pygame.image.load("assets/koty/brazowy_przod_ 1.png").convert_alpha()

# animacje jedzenia
szary_liz_images = [
    pygame.image.load("assets/koty/szary_liz_1.png").convert_alpha(),
    pygame.image.load("assets/koty/szary_liz_2.png").convert_alpha(),
    pygame.image.load("assets/koty/szary_liz_3.png").convert_alpha(),
    pygame.image.load("assets/koty/szary_liz_4.png").convert_alpha(),
]
czarny_liz_images = [
    pygame.image.load("assets/koty/czarny_liz_1.png").convert_alpha(),
    pygame.image.load("assets/koty/czarny_liz_2.png").convert_alpha(),
    pygame.image.load("assets/koty/czarny_liz_3.png").convert_alpha(),
    pygame.image.load("assets/koty/czarny_liz_4.png").convert_alpha(),
]
brazowy_liz_images = [
    pygame.image.load("assets/koty/brazowy_liz_1.png").convert_alpha(),
    pygame.image.load("assets/koty/brazowy_liz_2.png").convert_alpha(),
    pygame.image.load("assets/koty/brazowy_liz_3.png").convert_alpha(),
    pygame.image.load("assets/koty/brazowy_liz_4.png").convert_alpha(),
]

# jedzenie - grafiki
wet_food_image = pygame.image.load("assets/wszystko/wet_food.png").convert_alpha()
dry_food_image = pygame.image.load("assets/wszystko/dry_food.png").convert_alpha()
snack_food_image = pygame.image.load("assets/wszystko/cat_snack.png").convert_alpha()

# zegar
clock = pygame.time.Clock()
FPS = 60

# kolory
WHITE = (255, 255, 255)
GRAY = (155, 155, 155)
BLACK = (30, 29, 27)
PINK = (255, 180, 180)
BLUE = (180, 180, 255)
GREEN = (180, 255, 180)

# czcionki
font = pygame.font.SysFont("couriernew", 34, bold = True)
small_font = pygame.font.SysFont("couriernew", 23)
x_button_rect = pygame.Rect(WIDTH - 90, 20, 40, 40)

# STAN GRY
current_state = "START"
previous_state = None

# MAIN
# PROFILE
# FOOD
# PLAY_MOUSE
# PLAY_BIRDS
# TALK
# MEDICINE
# LITTER
# PETTING

selected_cat = None
cat = None

# jedzenie
is_eating = False
eating_timer = 0
eating_food_type = None
eating_animation_frame = 0
eating_animation_timer = 0
game_time_ms = 0
has_poop = False
poop_scheduled_at = None
litter_phase = "IDLE"
paw_anim_timer = 0
paw_frame_timer = 0
paw_frame_toggle = False

start_button = pygame.Rect(300, 350, 200, 60)

# koty
cats = [
    {"name": "Prezes Meow", "rect": pygame.Rect(100, 250, 150, 150), "color": PINK, "image": czarny_cat_image,
     "image_key": "czarny"},
    {"name": "Caryca Agata", "rect": pygame.Rect(325, 250, 150, 150), "color": BLUE, "image": szary_cat_image,
     "image_key": "szary"},
    {"name": "Bengalka", "rect": pygame.Rect(550, 250, 150, 150), "color": GREEN, "image": brazowy_cat_image,
     "image_key": "brazowy"},
]

# przyciski
top_buttons = [
    {"name": "profil", "state": "PROFILE", "rect": pygame.Rect(50, 30, 150, 50)},
    {"name": "myszka", "state": "PLAY_MOUSE", "rect": pygame.Rect(225, 30, 150, 50)},
    {"name": "ptaszki", "state": "PLAY_BIRDS", "rect": pygame.Rect(400, 30, 150, 50)},
    {"name": "pogaduszki", "state": "TALK", "rect": pygame.Rect(575, 30, 150, 50)},
]

bottom_buttons = [
    {"name": "jedzenie", "state": "FOOD", "rect": pygame.Rect(50, 520, 150, 50)},
    {"name": "lekarstwo", "state": "MEDICINE", "rect": pygame.Rect(225, 520, 150, 50)},
    {"name": "kuweta", "state": "LITTER", "rect": pygame.Rect(400, 520, 150, 50)},
    {"name": "głaskanie", "state": "PETTING", "rect": pygame.Rect(575, 520, 150, 50)},
]

# pętla gry
running = True
while running:
    dt = clock.tick(FPS)
    game_time_ms += dt
    if current_state == "MAIN" and cat:
        cat.update()

    # zdarzenia
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if x_button_rect.collidepoint(mouse_pos):
                if current_state == "MAIN":
                    running = False
                else:
                    current_state = "MAIN"
                continue

            if current_state == "START":
                if start_button.collidepoint(mouse_pos):
                    current_state = "CHOOSE_CAT"

            elif current_state == "CHOOSE_CAT":
                for cat_data in cats:
                    if cat_data["rect"].collidepoint(mouse_pos):
                        cat = Kot(cat_data["name"])
                        cat.hunger = 100
                        cat.fun = 100
                        cat.love = 100
                        cat.company = 100
                        selected_cat = cat_data
                        current_state = "MAIN"
                        break

            elif current_state == "MAIN":
                for button in top_buttons + bottom_buttons:
                    if button["rect"].collidepoint(mouse_pos):
                        current_state = button["state"]
                        if current_state == "TALK":
                            rozmowa.enter_talk_mode(cat)
                        elif current_state == "MEDICINE":
                            leki.reset_game()
                        elif current_state == "PLAY_BIRDS":
                            ptaszki.reset_birds_game()
                        elif current_state == "PETTING":
                            reset_petting_game(selected_cat)

            elif current_state == "FOOD" and cat:
                back_button = pygame.Rect(50, 500, 150, 50)
                if back_button.collidepoint(mouse_pos):
                    current_state = "MAIN"
                elif jedzenie.handle_food_click(mouse_pos, cat):
                    # start animacji jedzenia
                    is_eating = True
                    eating_timer = 0
                    eating_animation_frame = 0
                    eating_animation_timer = 0
                    poop_scheduled_at = game_time_ms + 120000

                    for food in jedzenie.food_items:
                        if food["rect"].collidepoint(mouse_pos):
                            eating_food_type = food["type"]
                            break
                    current_state = "MAIN"

            elif current_state == "PLAY_MOUSE" and cat:
                res = handle_mouse_click(mouse_pos, cat)
                if res:
                    current_state = res
                elif is_mouse_game_finished():
                    current_state = "MAIN"

            elif current_state == "PLAY_BIRDS" and cat:
                res = ptaszki.handle_click(mouse_pos)
                if res:
                    current_state = res

            elif current_state == "TALK" and cat:
                res = rozmowa.handle_talk_click(mouse_pos)
                if res:
                    current_state = res

            elif current_state == "MEDICINE" and cat:
                res = leki.handle_click(mouse_pos)
                if res:
                    current_state = res

            elif current_state in ["PROFILE", "PLAY_BIRDS"] and cat:
                back_button = pygame.Rect(50, 500, 150, 50)
                if back_button.collidepoint(mouse_pos):
                    current_state = "MAIN"
            elif current_state == "PETTING" and cat:
                back_button = pygame.Rect(50, 500, 150, 50)
                if back_button.collidepoint(mouse_pos):
                    current_state = "MAIN"
                else:
                    handle_petting_click(mouse_pos, cat)
            elif current_state == "LITTER" and cat:
                back_button = pygame.Rect(50, 500, 150, 50)
                if back_button.collidepoint(mouse_pos):
                    current_state = "MAIN"
                else:
                    litter_phase = "CLEANING"
                    paw_anim_timer = 0
                    paw_frame_timer = 0
                    paw_frame_toggle = False

        elif event.type == pygame.KEYDOWN and cat:
            if event.key == pygame.K_1:
                cat.feed("wet")
                is_eating = True
                eating_timer = 0
                eating_animation_frame = 0
                eating_animation_timer = 0
                eating_food_type = "wet"
                poop_scheduled_at = game_time_ms + 120000

            elif event.key == pygame.K_2:
                cat.feed("dry")
                is_eating = True
                eating_timer = 0
                eating_animation_frame = 0
                eating_animation_timer = 0
                eating_food_type = "dry"
                poop_scheduled_at = game_time_ms + 120000

            elif event.key == pygame.K_3:
                cat.feed("snack")
                is_eating = True
                eating_timer = 0
                eating_animation_frame = 0
                eating_animation_timer = 0
                eating_food_type = "snack"
                poop_scheduled_at = game_time_ms + 120000

            elif event.key == pygame.K_m:
                cat.give_medicine()
            elif event.key == pygame.K_p:
                cat.pet()
            elif event.key == pygame.K_t:
                cat.talk()

        if current_state == "MEDICINE" and cat:
            leki.handle_input(event)

    # resetuje grę w myszki
    if current_state == "PLAY_MOUSE" and previous_state != "PLAY_MOUSE":
        reset_mouse_game()

    # update
    if current_state == "PLAY_MOUSE":
        update_mouse_game(dt)
    elif current_state == "MEDICINE":
        leki.update_medicine_game(dt, cat)
    elif current_state == "PLAY_BIRDS":
        ptaszki.update_birds_game(dt)
    elif current_state == "PETTING":
        update_petting_game(dt)
    elif current_state == "LITTER":
        if litter_phase == "CLEANING":
            paw_anim_timer += dt
            paw_frame_timer += dt
            if paw_frame_timer > 200:
                paw_frame_toggle = not paw_frame_toggle
                paw_frame_timer = 0
            if paw_anim_timer > 1500:
                litter_phase = "IDLE"
                has_poop = False

    # update animacje jedzenia
    if is_eating:
        eating_timer += dt
        eating_animation_timer += dt


        if eating_animation_timer > 150:
            eating_animation_frame = (eating_animation_frame + 1) % 4
            eating_animation_timer = 0

       # jedzeniei kupa
        if eating_timer > 4000:
            is_eating = False
            eating_food_type = None
            if poop_scheduled_at is None:
                poop_scheduled_at = game_time_ms + 120000
    if not has_poop and poop_scheduled_at and game_time_ms >= poop_scheduled_at:
        has_poop = True
        poop_scheduled_at = None

    # i do poprzedniego stanu
    previous_state = current_state

    # rysowanie!!

    if current_state == "START":
        screen.fill(GRAY)
        title = font.render("TAMAGOCZI", True, BLACK)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, 200)))

        pygame.draw.rect(screen, GRAY, start_button)
        text = small_font.render("START", True, BLACK)
        screen.blit(text, text.get_rect(center=start_button.center))

        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center=x_button_rect.center))


    elif current_state == "CHOOSE_CAT":
        screen.fill(GRAY)
        title = font.render("WYBIERZ SOBIE KOTA:", True, BLACK)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, 150)))

        for cat_data in cats:
            # skalowanie
            scaled_cat = pygame.transform.scale(cat_data["image"], (cat_data["rect"].width, cat_data["rect"].height))
            screen.blit(scaled_cat, cat_data["rect"].topleft)
            name_text = small_font.render(cat_data["name"], True, BLACK)
            screen.blit(
                name_text,
                name_text.get_rect(
                    center=(cat_data["rect"].centerx, cat_data["rect"].bottom + 20)
                )
            )
# wyjście
        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center=x_button_rect.center))

#jedzenie
    elif current_state == "FOOD" and cat:
        jedzenie.draw_food_screen(screen, cat)
        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center=x_button_rect.center))
        back_button = pygame.Rect(50, 500, 150, 50)
        pygame.draw.rect(screen, GRAY, back_button)
        back_text = small_font.render("Cofnij", True, BLACK)
        screen.blit(back_text, back_text.get_rect(center=back_button.center))

#mysz
    elif current_state == "PLAY_MOUSE" and cat:
        draw_mouse_game(screen, mouse_assets)
        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center=x_button_rect.center))
#ptaki
    elif current_state == "PLAY_BIRDS" and cat:
        ptaszki.draw_birds_game(screen)
        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center=x_button_rect.center))

#główne
    elif current_state == "MAIN" and cat:
        screen.fill(WHITE)

        # kot
        cat_rect = pygame.Rect(325, 220, 150, 150)
        if selected_cat:
            if is_eating:
                if selected_cat["image_key"] == "szary":
                    liz_images = szary_liz_images
                elif selected_cat["image_key"] == "czarny":
                    liz_images = czarny_liz_images
                else:
                    liz_images = brazowy_liz_images


                scaled_cat = pygame.transform.scale(liz_images[eating_animation_frame],
                                                    (cat_rect.width, cat_rect.height))
                screen.blit(scaled_cat, cat_rect.topleft)

                food_rect = pygame.Rect(cat_rect.centerx - 30, cat_rect.bottom - 40, 60, 60)
                if eating_food_type == "wet":
                    scaled_food = pygame.transform.scale(wet_food_image, (food_rect.width, food_rect.height))
                    screen.blit(scaled_food, food_rect.topleft)
                elif eating_food_type == "dry":
                    scaled_food = pygame.transform.scale(dry_food_image, (food_rect.width, food_rect.height))
                    screen.blit(scaled_food, food_rect.topleft)
                elif eating_food_type == "snack":
                    scaled_food = pygame.transform.scale(snack_food_image, (food_rect.width, food_rect.height))
                    screen.blit(scaled_food, food_rect.topleft)
            else:
                # zwykłe zdjęcie kota
                scaled_cat = pygame.transform.scale(selected_cat["image"], (cat_rect.width, cat_rect.height))
                screen.blit(scaled_cat, cat_rect.topleft)

        if has_poop:
            pr = pygame.Rect(cat_rect.left - 40, cat_rect.bottom - 20, 40, 40)
            scaled_po = pygame.transform.scale(poop_image, (pr.width, pr.height))
            screen.blit(scaled_po, pr.topleft)

        # przyciski górne
        for button in top_buttons:
            pygame.draw.rect(screen, GRAY, button["rect"])
            text = small_font.render(button["name"], True, BLACK)
            screen.blit(text, text.get_rect(center = button["rect"].center))

        # przyciski dolne
        for button in bottom_buttons:
            pygame.draw.rect(screen, GRAY, button["rect"])
            text = small_font.render(button["name"], True, BLACK)
            screen.blit(text, text.get_rect(center=button["rect"].center))
        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center =x_button_rect.center))

    elif current_state == "PROFILE" and cat:
        screen.fill(WHITE)
        title = font.render("PROFIL", True, BLACK)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, 100)))

        # imie kota
        name_text = small_font.render(f"Name: {cat.name}", True, BLACK)
        screen.blit(name_text, (180, 180))

        # statystyki
        cx = WIDTH // 2 - 100
        draw_bar(screen, cx, 250, cat.hunger, (255, 100, 100), "Głód", small_font)
        draw_bar(screen, cx, 280, cat.fun, (100, 100, 255), "Zabawa", small_font)
        draw_bar(screen, cx, 310, cat.love, (255, 150, 200), "Miłość", small_font)
        draw_bar(screen, cx, 340, cat.company, (150, 255, 150), "Towarzystwo", small_font)

        if cat.is_sick:
            sick_text = small_font.render("CHORY 🤒", True, (200, 0, 0))
            screen.blit(sick_text, (180, 380))
        else:
            status_text = small_font.render("ZDROWY :3", True, (0, 200, 0))
            screen.blit(status_text, (180, 380))

        # cofnij, do zastąpienia ikonką
        back_button = pygame.Rect(50, 500, 150, 50)
        pygame.draw.rect(screen, GRAY, back_button)
        back_text = small_font.render("Cofnij", True, BLACK)
        screen.blit(back_text, back_text.get_rect(center=back_button.center))
        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center=x_button_rect.center))


    elif current_state == "TALK" and cat:
        rozmowa.draw_talk_screen(screen, cat, selected_cat)
        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center=x_button_rect.center))

    elif current_state == "MEDICINE" and cat:
        leki.draw_medicine_game(screen)
        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center=x_button_rect.center))

    elif current_state == "LITTER" and cat:
        screen.blit(pygame.transform.scale(litter_bg, (WIDTH, HEIGHT)), (0, 0))
        back_button = pygame.Rect(50, 500, 150, 50)
        pygame.draw.rect(screen, GRAY, back_button)
        back_text = small_font.render("Cofnij", True, BLACK)
        screen.blit(back_text, back_text.get_rect(center=back_button.center))

        if litter_phase == "CLEANING":
            offset = -10 if paw_frame_toggle else 0
            pw, ph = paw_image.get_size()
            scaled_paw = pygame.transform.scale(paw_image, (int(pw * 0.4), int(ph * 0.4)))
            ir = scaled_paw.get_rect(center=(WIDTH // 2, HEIGHT - 80 + offset)) #sprawdzić ile
            screen.blit(scaled_paw, ir)
        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center=x_button_rect.center))

    elif current_state == "PETTING" and cat:
        draw_petting_game(screen, cat, selected_cat)
        pygame.draw.rect(screen, (200, 200, 200), x_button_rect)
        pygame.draw.rect(screen, (0, 0, 0), x_button_rect, 2)
        x_text = small_font.render("X", True, (0, 0, 0))
        screen.blit(x_text, x_text.get_rect(center=x_button_rect.center))

    pygame.display.flip()

# koniec
pygame.quit()
sys.exit()
