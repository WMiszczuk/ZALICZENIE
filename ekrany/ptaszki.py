import pygame
import random
import math

phase = "RULES"
time_left = 25000
player_count = 0
birds_passed = 0

assets = {}
birds = []
bottles = []
green_button_rect = pygame.Rect(50, 520, 80, 80)

WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

def load_assets():
    if "bg" not in assets:
        assets["bg"] = pygame.image.load("assets/backgrounds/birds_bg.png").convert()
        assets["bg"] = pygame.transform.scale(assets["bg"], (WIDTH, HEIGHT))
    if "green_btn" not in assets:
        assets["green_btn"] = pygame.image.load("assets/UI/green_button.png").convert_alpha()
    if "bottle1" not in assets:
        assets["bottle1"] = pygame.image.load("assets/wszystko/bottle1.png").convert_alpha()
        assets["bottle2"] = pygame.image.load("assets/wszystko/bottle2.png").convert_alpha()
        assets["bottle3"] = pygame.image.load("assets/wszystko/bottle3.png").convert_alpha()
    if "bird1" not in assets:
        assets["bird1"] = pygame.image.load("assets/wszystko/bird1.png").convert_alpha()
        assets["bird2"] = pygame.image.load("assets/wszystko/bird2.png").convert_alpha()
        assets["bird3"] = pygame.image.load("assets/wszystko/bird3.png").convert_alpha()

def reset_birds_game():
    global phase, time_left, player_count, birds_passed, birds, bottles
    phase = "RULES"
    time_left = 25000
    player_count = 0
    birds_passed = 0
    load_assets()
    birds = []
    bottles = []

    for i in range(3):
        y = random.randint(470, 560)
        dir_right = random.choice([True, False])
        x = -random.randint(50, 250) if dir_right else WIDTH + random.randint(50, 250)
        speed = random.randint(120, 220)
        img_key = random.choice(["bird1", "bird2", "bird3"])
        birds.append({
            "x": x,
            "y": y,
            "base_y": y,
            "speed": speed,
            "dir": 1 if dir_right else -1,
            "visible": False,
            "img": img_key,
            "wiggle_t": random.uniform(0, 6.283),
            "wiggle_amp": random.randint(3, 7),
            "wiggle_speed": random.uniform(0.8, 1.5)
        })

    for i in range(3):
        y = random.randint(520, 590)
        dir_right = random.choice([True, False])
        x = -random.randint(50, 250) if dir_right else WIDTH + random.randint(50, 250)
        speed = random.randint(80, 160)
        img_key = random.choice(["bottle1", "bottle2", "bottle3"])
        bottles.append({
            "x": x,
            "y": y,
            "base_y": y,
            "speed": speed,
            "dir": 1 if dir_right else -1,
            "img": img_key,
            "wiggle_t": random.uniform(0, 6.283),
            "wiggle_amp": random.randint(2, 6),
            "wiggle_speed": random.uniform(0.6, 1.3)
        })

def update_birds_game(dt):
    global time_left, phase, birds_passed
    if phase != "RUNNING":
        return

    time_left -= dt
    for b in birds:
        b["x"] += b["dir"] * (b["speed"] * dt / 1000.0)
        b["wiggle_t"] += (dt / 1000.0) * b["wiggle_speed"] * 2.0
        b["y"] = b["base_y"] + int(b["wiggle_amp"] * math.sin(b["wiggle_t"]))
        now_visible = -22 <= b["x"] <= WIDTH + 22

        if now_visible and not b["visible"]:
            b["visible"] = True

        if b["visible"] and ((b["dir"] == 1 and b["x"] > WIDTH + 22) or (b["dir"] == -1 and b["x"] < -22)):
            birds_passed += 1
            b["visible"] = False

        if b["x"] < -200 or b["x"] > WIDTH + 200:
            b["dir"] = 1 if random.choice([True, False]) else -1
            b["x"] = -random.randint(50, 250) if b["dir"] == 1 else WIDTH + random.randint(50, 250)
            b["base_y"] = random.randint(470, 560)
            b["y"] = b["base_y"]
            b["speed"] = random.randint(120, 220)
            b["visible"] = False
            b["img"] = random.choice(["bird1", "bird2", "bird3"])
            b["wiggle_t"] = random.uniform(0, 6.283)
            b["wiggle_amp"] = random.randint(3, 7)
            b["wiggle_speed"] = random.uniform(0.8, 1.5)

    for t in bottles:
        t["x"] += t["dir"] * (t["speed"] * dt / 1000.0)
        t["wiggle_t"] += (dt / 1000.0) * t["wiggle_speed"] * 2.0
        t["y"] = t["base_y"] + int(t["wiggle_amp"] * math.sin(t["wiggle_t"]))
        if t["x"] < -200 or t["x"] > WIDTH + 200:
            t["dir"] = 1 if random.choice([True, False]) else -1
            t["x"] = -random.randint(50, 250) if t["dir"] == 1 else WIDTH + random.randint(50, 250)
            t["base_y"] = random.randint(400, 550)
            t["y"] = t["base_y"]
            t["speed"] = random.randint(80, 160)
            t["img"] = random.choice(["bottle1", "bottle2", "bottle3"])
            t["wiggle_t"] = random.uniform(0, 6.283)
            t["wiggle_amp"] = random.randint(2, 6)
            t["wiggle_speed"] = random.uniform(0.6, 1.3)
    if time_left <= 0:
        phase = "RESULT"

def draw_bird(surface, x, y, img_key):
    img = assets.get(img_key)
    if not img:
        pygame.draw.circle(surface, BLACK, (int(x), int(y)), 8)
        return
    scaled = pygame.transform.scale(img, (44, 34))
    rect = scaled.get_rect(midbottom=(int(x), int(y)))
    surface.blit(scaled, rect)

def draw_birds_game(screen):
    load_assets()
    font = pygame.font.SysFont("couriernew", 22, bold=True)
    small = pygame.font.SysFont("couriernew", 18)
    if phase == "RULES":
        screen.fill(WHITE)
        txt1 = font.render("Masz 25 sekund.", True, (0, 0, 0))
        txt2 = font.render("Za każdym razem gdy widzisz ptaka, naciśnij zielony przycisk.", True, (0, 0, 0))
        txt3 = small.render("Uważaj żeby się nie pomylić (chociaż to i tak nie ma znaczenia).", True, (0, 0, 0))
        txt4 = small.render("Kliknij START aby zacząć.", True, (0, 0, 0))

        screen.blit(txt1, txt1.get_rect(center=(WIDTH // 2, 200)))
        screen.blit(txt2, txt2.get_rect(center=(WIDTH // 2, 240)))
        screen.blit(txt3, txt3.get_rect(center=(WIDTH // 2, 280)))
        screen.blit(txt4, txt4.get_rect(center=(WIDTH // 2, 320)))

        start_button = pygame.Rect(WIDTH // 2 - 75, 360, 150, 50)
        pygame.draw.rect(screen, (155, 155, 155), start_button)
        pygame.draw.rect(screen, (0, 0, 0), start_button, 2)
        st = font.render("START", True, (0, 0, 0))
        screen.blit(st, st.get_rect(center = start_button.center))
        back_button = pygame.Rect(50, 500, 150, 50)
        pygame.draw.rect(screen, (155, 155, 155), back_button)
        pygame.draw.rect(screen, (0, 0, 0), back_button, 2)
        back_text = font.render("Cofnij", True, (0, 0, 0))
        screen.blit(back_text, back_text.get_rect(center=back_button.center))
        return

    if phase == "RUNNING":
        screen.blit(assets["bg"], (0, 0))
        for b in birds:
            draw_bird(screen, b["x"], b["y"], b["img"])
        for t in bottles:
            img = assets[t["img"]]
            if t["img"] == "bottle3":
                scaled = pygame.transform.scale(img, (34, 58))
            else:
                scaled = pygame.transform.scale(img, (40, 66))
            rect = scaled.get_rect(midbottom=(int(t["x"]), int(t["y"])))
            screen.blit(scaled, rect)

        gb = pygame.transform.scale(assets["green_btn"], (green_button_rect.width, green_button_rect.height))
        screen.blit(gb, green_button_rect.topleft)

#timer
        timer_text = font.render(f"Czas: {max(0, time_left//1000)}", True, BLACK)
        bg_rect = pygame.Rect(20, 20, 180, 34)
        pygame.draw.rect(screen, WHITE, bg_rect)
        pygame.draw.rect(screen, (0, 0, 0), bg_rect, 2)
        screen.blit(timer_text, timer_text.get_rect(center=bg_rect.center))

    elif phase == "RESULT":
        screen.fill(WHITE)
        win = player_count == birds_passed
        res1 = font.render("Umiesz liczyć!" if win else "Nie umiesz liczyć!", True, (0, 150, 0) if win else (200, 0, 0))
        res2 = small.render(f"Ptaków było: {birds_passed}", True, BLACK)
        res3 = small.render(f"Ty policzyłeś: {player_count}", True, BLACK)
        res4 = small.render("Kliknij Cofnij aby wyjść.", True, BLACK)

        screen.blit(res1, res1.get_rect(center=(WIDTH // 2, 220)))
        screen.blit(res2, res2.get_rect(center=(WIDTH // 2, 270)))
        screen.blit(res3, res3.get_rect(center=(WIDTH // 2, 310)))
        screen.blit(res4, res4.get_rect(center=(WIDTH // 2, 350)))

        back_button = pygame.Rect(50, 500, 150, 50)
        pygame.draw.rect(screen, (155, 155, 155), back_button)
        pygame.draw.rect(screen, (0, 0, 0), back_button, 2)
        back_text = font.render("Cofnij", True, (0, 0, 0))
        screen.blit(back_text, back_text.get_rect(center=back_button.center))

def handle_click(mouse_pos):
    global phase, player_count
    if phase == "RULES":
        start_button = pygame.Rect(WIDTH // 2 - 75, 360, 150, 50)
        if start_button.collidepoint(mouse_pos):
            phase = "RUNNING"
            return None
        back_button = pygame.Rect(50, 500, 150, 50)
        if back_button.collidepoint(mouse_pos):
            return "MAIN"
        
        return None

    if phase == "RUNNING":
        if green_button_rect.collidepoint(mouse_pos):
            player_count += 1
            return None

    if phase == "RESULT":
        back_button = pygame.Rect(50, 500, 150, 50)
        if back_button.collidepoint(mouse_pos):
            return "MAIN"
    return None
