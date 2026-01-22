import math
import random
import pygame

# wymiary
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PILLOW_Y = 360
PILLOW_SIZE = 100
PILLOW_SPACING = 200
LIFT_HEIGHT = 60
SHUFFLE_SPEED = 400
SHUFFLE_COUNT_TOTAL = 8
SHOW_INITIAL_TIME = 1000
RESULT_TIME = 2000


pillows = []
mouse_index = 0
phase = "SHOW_INITIAL"
state_timer = 0
shuffle_count = 0

# mieszanie
swap_pair = None
swap_start_pos = [0, 0]
swap_target_pos = [0, 0]
move_progress = 0.0
correct_clicked = False
back_button_rect = pygame.Rect(50, 500, 150, 50)

def init_pillows():
    global pillows
    total_width = 3 * PILLOW_SIZE + 2 * PILLOW_SPACING
    start_x = (SCREEN_WIDTH - total_width) // 2

    pillows = []
    for i in range(3):
        x = start_x + i * (PILLOW_SIZE + PILLOW_SPACING)
        rect = pygame.Rect(x, PILLOW_Y, PILLOW_SIZE, PILLOW_SIZE)
        pillows.append(rect)


def reset_mouse_game():
    global mouse_index, phase, state_timer, shuffle_count, correct_clicked

    init_pillows()
    mouse_index = random.randint(0, 2)
    phase = "SHOW_INITIAL"
    state_timer = 0
    shuffle_count = 0
    correct_clicked = False


def start_shuffle_step():
    global swap_pair, swap_start_pos, swap_target_pos, move_progress

    # zamienić poduszki miejscami
    idx1, idx2 = random.sample(range(3), 2)
    swap_pair = (idx1, idx2)

    rect1 = pillows[idx1]
    rect2 = pillows[idx2]

    swap_start_pos = [rect1.x, rect2.x]
    swap_target_pos = [rect2.x, rect1.x]  # Swap targets

    move_progress = 0.0


def update_mouse_game(dt):
    global phase, state_timer, shuffle_count, move_progress

    if phase == "SHOW_INITIAL":
        state_timer += dt
        if state_timer >= SHOW_INITIAL_TIME:
            phase = "SHUFFLE"
            shuffle_count = 0
            start_shuffle_step()

    elif phase == "SHUFFLE":
        move_progress += dt / SHUFFLE_SPEED
        t = min(move_progress, 1.0)

        if swap_pair:
            idx1, idx2 = swap_pair
            rect1 = pillows[idx1]
            rect2 = pillows[idx2]

            start1, start2 = swap_start_pos
            target1, target2 = swap_target_pos


            rect1.x = start1 + (target1 - start1) * t
            rect2.x = start2 + (target2 - start2) * t

            # łuk
            lift = LIFT_HEIGHT * math.sin(math.pi * t)
            rect1.y = PILLOW_Y - lift
            rect2.y = PILLOW_Y - lift

        if t >= 1.0:

            pillows[swap_pair[0]].x = swap_target_pos[0]
            pillows[swap_pair[1]].x = swap_target_pos[1]
            pillows[swap_pair[0]].y = PILLOW_Y
            pillows[swap_pair[1]].y = PILLOW_Y

            shuffle_count += 1
            if shuffle_count < SHUFFLE_COUNT_TOTAL:
                start_shuffle_step()
            else:
                phase = "WAIT"

    elif phase == "RESULT":
        state_timer += dt


def draw_mouse_game(screen, assets):
    bg = pygame.transform.scale(assets["bg"], (SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.blit(bg, (0, 0))


    for rect in pillows:
        scaled_pillow = pygame.transform.scale(assets["pillow"], (rect.width, rect.height))
        screen.blit(scaled_pillow, rect.topleft)

    # mysz jest pod poduszka
    target_rect = pillows[mouse_index]

    should_show_mouse = False
    if phase == "SHOW_INITIAL":
        should_show_mouse = True
    elif phase == "RESULT":
        should_show_mouse = True

    if should_show_mouse:
        scaled_mouse = pygame.transform.scale(assets["mouse_on_pillow"], (target_rect.width, target_rect.height))
        screen.blit(scaled_mouse, target_rect.topleft)

    font = pygame.font.SysFont("couriernew", 36, bold=True)

    if phase == "WAIT":
        draw_text_centered(screen, font, "Pod którą poduszką jest myszka?", 150)

    elif phase == "RESULT":
        msg = "Wygrałeś! :3" if correct_clicked else "Przegrałeś :("
        draw_text_centered(screen, font, msg, 150)

    pygame.draw.rect(screen, (155, 155, 155), back_button_rect)
    pygame.draw.rect(screen, (0, 0, 0), back_button_rect, 2)
    back_font = pygame.font.SysFont("couriernew", 26)
    back_text = back_font.render("Cofnij", True, (0, 0, 0))
    screen.blit(back_text, back_text.get_rect(center=back_button_rect.center))

def draw_text_centered(screen, font, text_str, y_pos):
    text = font.render(text_str, True, (255, 255, 255))
    text_rect = text.get_rect(center=(screen.get_width() // 2, y_pos))


    outline = font.render(text_str, True, (0, 0, 0))
    for dx, dy in [(-2, -2), (-2, 2), (2, -2), (2, 2)]:
        screen.blit(outline, (text_rect.x + dx, text_rect.y + dy))

    screen.blit(text, text_rect)


def handle_mouse_click(mouse_pos, cat):
    global phase, correct_clicked, state_timer

    if back_button_rect.collidepoint(mouse_pos):
        return "MAIN"
    if phase != "WAIT":
        return None

    for i, rect in enumerate(pillows):
        if rect.collidepoint(mouse_pos):
            if i == mouse_index:
                correct_clicked = True
                cat.fun = min(100, cat.fun + 20)
            else:
                correct_clicked = False

            phase = "RESULT"
            state_timer = 0
            break
    return None


def is_mouse_game_finished():
    return phase == "RESULT" and state_timer > RESULT_TIME
