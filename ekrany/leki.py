import pygame
import random


phase = "WAIT"
timer = 0
cat_mouth_state = "closed"
mouth_timer = 0
mouth_sequence = ["closed"] * 15 + ["half", "open", "half"]
mouth_index = 0
mouth_speed = 90

pill_y = 500
pill_x = 400
pill_velocity = 0

success = False
result_timer = 0

assets = {}


def load_assets():
    if "mouth_closed" not in assets:
        try:
            assets["mouth_closed"] = pygame.image.load("assets/wszystko/cat_mouth_closed.png").convert_alpha()
            assets["mouth_half"] = pygame.image.load("assets/wszystko/cat_mouth_half_open.png").convert_alpha()
            assets["mouth_open"] = pygame.image.load("assets/wszystko/cat_mouth_open.png").convert_alpha()
            assets["pill"] = pygame.image.load("assets/wszystko/pill.png").convert_alpha()
        except:
            print('error')



def reset_game():
    global phase, timer, cat_mouth_state, mouth_timer, mouth_index, pill_y, pill_velocity, success, result_timer
    phase = "WAIT"
    timer = 0
    mouth_timer = 0
    mouth_index = 0
    cat_mouth_state = "closed"
    pill_y = 500
    pill_velocity = 0
    success = False
    result_timer = 0
    load_assets()


def update_medicine_game(dt, cat):
    global phase, mouth_timer, mouth_index, cat_mouth_state, pill_y, pill_velocity, success, result_timer

    # ciągła animacja
    if phase != "RESULT":
        mouth_timer += dt
        if mouth_timer >= mouth_speed:
            mouth_timer = 0
            mouth_index = (mouth_index + 1) % len(mouth_sequence)
            cat_mouth_state = mouth_sequence[mouth_index]

    if phase == "THROWN":
        pill_y -= 15  # rzuca pigułę

        # sprawdza czy buzia nachodzi na tabletkę
        if pill_y <= 260:
            if cat_mouth_state == "open":
                success = True
                cat.give_medicine()  # leczy
                phase = "RESULT"
            elif pill_y < 200:

                success = False
                phase = "RESULT"

    if phase == "RESULT":
        result_timer += dt


def draw_medicine_game(screen):
    screen.fill((200, 230, 255))

    cat_img = None
    if cat_mouth_state == "closed":
        cat_img = assets["mouth_closed"]
    elif cat_mouth_state == "half":
        cat_img = assets["mouth_half"]
    else:
        cat_img = assets["mouth_open"]

    if cat_img:
        w, h = cat_img.get_size()
        scale_factor = 0.8
        scaled = pygame.transform.scale(cat_img, (int(w * scale_factor), int(h * scale_factor)))
        rect = scaled.get_rect(center=(400, 250))
        screen.blit(scaled, rect)

    pill_img = assets.get("pill")
    if not pill_img:
        return


    if phase == "WAIT":
        pill_rect = pill_img.get_rect(center=(400, 500))
        screen.blit(pill_img, pill_rect)


        font = pygame.font.SysFont("couriernew", 20, bold=True)
        text = font.render("Naciśnij SPACJĘ, aby wrzucić tabletkę!", True, (0, 0, 0))
        screen.blit(text, text.get_rect(center=(400, 550)))

    elif phase == "THROWN":
        pill_rect = pill_img.get_rect(center=(400, pill_y))
        screen.blit(pill_img, pill_rect)

    elif phase == "RESULT":
        font = pygame.font.SysFont("couriernew", 24, bold=True)
        if success:
            text = font.render("Kot zdrowy jak koń!", True, (0, 200, 0))
            screen.blit(text, text.get_rect(center=(400, 300)))
        else:
            line1 = font.render("Cóż... ciężko jest dać", True, (200, 0, 0))
            line2 = font.render("kotu tabletkę.", True, (200, 0, 0))
            screen.blit(line1, line1.get_rect(center=(400, 285)))
            screen.blit(line2, line2.get_rect(center=(400, 315)))

    font = pygame.font.SysFont("couriernew", 16, bold=True)
    back_button = pygame.Rect(20, 530, 100, 40)
    pygame.draw.rect(screen, (155, 155, 155), back_button)
    pygame.draw.rect(screen, (0, 0, 0), back_button, 2)
    back_text = font.render("Cofnij", True, (0, 0, 0))
    screen.blit(back_text, back_text.get_rect(center=back_button.center))


def handle_input(event):
    global phase
    if phase == "WAIT":
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            phase = "THROWN"
            return True
    elif phase == "RESULT":
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            reset_game()
            return True
    return False


def handle_click(mouse_pos):
    back_button = pygame.Rect(20, 530, 100, 40)
    if back_button.collidepoint(mouse_pos):
        return "MAIN"
    return None
