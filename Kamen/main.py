import pygame
import json
import os

pygame.init()

SAVE_FILE = "save.json"

size = (800, 600)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("The Stone")
icon = pygame.image.load("assets/images/icon.jpg")
pygame.display.set_icon(icon)

bg = pygame.image.load("assets/images/background.png")
bg = pygame.transform.scale(bg, size)

menu_img = pygame.image.load("assets/images/image_play.png")
shop_img = pygame.image.load("assets/images/image_shop.png")

ow, oh = menu_img.get_size()
dw = 200
dh = int(oh * dw / ow)

bg_music_playing = False

btn_x = 300
btn_y_play = 150
btn_y_shop = 275

scaled_play = pygame.transform.scale(menu_img, (dw, dh))
scaled_shop = pygame.transform.scale(shop_img, (dw, dh))

play_but = scaled_play.get_rect(center=(400, 200))
shop_but = scaled_play.get_rect(center=(400, 350))

back_but = pygame.Rect(10, 20, 80, 50)
back_text = pygame.font.SysFont("Hardpixel", 24).render("Back", True, (0, 0, 0))

click_sound = pygame.mixer.Sound("assets/sounds/click.mp3")
upgrade_buy = pygame.mixer.Sound("assets/sounds/upgrade_buy.mp3")
level_up = pygame.mixer.Sound("assets/sounds/level_up.mp3")
bg_music = pygame.mixer.Sound("assets/sounds/bg_music.mp3")

game_state = 'menu'

skins_img = [
    pygame.image.load("assets/images/skin1.png"),
    pygame.image.load("assets/images/skin2.png"),
    pygame.image.load("assets/images/skin3.png"),
    pygame.image.load("assets/images/skin4.png"),
    pygame.image.load("assets/images/gold_skin.png")
    

    
]
skins_data = [
    {"image": skins_img[0], "cost": 0, "income_multiplier": 1.0},
    {"image": skins_img[1], "cost": 500, "income_multiplier": 1.5},
    {"image": skins_img[2], "cost": 2000, "income_multiplier": 2.0},
    {"image": skins_img[3], "cost": 10000, "income_multiplier": 3.0}
]

WH_50net = pygame.image.load("assets/images/WH50_but.png")
IH_150net = pygame.image.load("assets/images/IH150_but.png")
P_500net = pygame.image.load("assets/images/P500_but.png")
AM1_1000net = pygame.image.load("assets/images/1AM1000_but.png")
AM2_5000net = pygame.image.load("assets/images/2AM5000_but.png")
Back_net = pygame.image.load("assets/images/Back_but.png")

WH_50 = pygame.transform.scale(WH_50net, (200, 200))
IH_150 = pygame.transform.scale(IH_150net, (200, 200))
P_500 = pygame.transform.scale(P_500net, (200, 200))
AM1_1000 = pygame.transform.scale(AM1_1000net, (200, 200))
AM2_5000 = pygame.transform.scale(AM2_5000net, (200, 200))
Back = pygame.transform.scale(Back_net, (120, 120))

skin_size = (100, 100)
start_x = 100
start_y = 400
spacing_x = 150

skins_rects = []
for i in range(4):
    rect = pygame.Rect(start_x + i * spacing_x, start_y, *skin_size)
    skins_rects.append(rect)

cur_skin = 0

stone_count = 0
click_power = 1
player_level = 1
stones_for_next_level = 100

font = pygame.font.SysFont("Hardpixel", 27)

stone_surf = pygame.transform.scale(skins_img[cur_skin], (200, 200))
stone_rect = stone_surf.get_rect(center=(400, 400))

animate_scale = 1.0
animate_timer = 0
max_scale = 1.1
animation_duration = 10

owned_skins = [0]

upgrades = [
    {"name": "Wooden Hammer", "cost": 50, "power": 1},
    {"name": "Iron Hammer", "cost": 150, "power": 2},
    {"name": "Pickaxe", "cost": 500, "power": 5},
    {"name": "Auto Miner I", "cost": 1000, "power": 0.1, "auto": True, "count": 0},
    {"name": "Auto Miner II", "cost": 5000, "power": 0.5, "auto": True, "count": 0},
]
upgrade_buttons = []

for i in [400, 20], [600, 20], [400, 130], [600, 130], [600, 220]:
    upgrade_buttons.append(pygame.Rect(*i, 200, 100))

clock = pygame.time.Clock()
last_time = pygame.time.get_ticks()

def load_game():
    global stone_count, click_power, upgrades, player_level, stones_fnl, cur_skin, stone_surf
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, 'r') as f:
            data = json.load(f)
            stone_count = data.get("stone_count", 0)
            click_power = data.get("click_power", 1)
            upgrades[:] = data.get("upgrades", upgrades)
            player_level = data.get("player_level", 1)
            stones_fnl = data.get("stones_fnl", 100)
            cur_skin = data.get("cur_skin", 0)
            stone_surf = pygame.transform.scale(skins_img[cur_skin], (200, 200))


def save_game():
    data = {
        "stone_count": stone_count,
        "click_power": click_power,
        "upgrades": upgrades,
        "player_level": player_level,
        "stones_fnl": stones_fnl,
        "cur_skin": cur_skin
    }
    with open(SAVE_FILE, 'w') as f:
        json.dump(data, f)


load_game()

running = True
while running:
    now = pygame.time.get_ticks()
    delta = now - last_time
    if delta >= 1000:
        for upg in upgrades:
            if upg.get("auto", False):
                stone_count += upg["count"] * upg["power"]
        last_time = now

    while stone_count >= stones_fnl:
        player_level += 1
        stones_fnl = int(stones_fnl * 1.5)
        level_up.play()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = event.pos
            if game_state == 'menu':
                if play_but.collidepoint(mouse_pos):
                    click_sound.play()
                    game_state = 'game'
                elif shop_but.collidepoint(mouse_pos):
                    click_sound.play()
                    game_state = 'shop'
            elif game_state == 'shop':
                for i, rect in enumerate(skins_rects):
                    if rect.collidepoint(mouse_pos):
                        cur_skin = i
                        stone_surf = pygame.transform.scale(skins_img[cur_skin], (200, 200))
                        click_sound.play()
                for i, rect in enumerate(upgrade_buttons):
                    if rect.collidepoint(mouse_pos):
                        upg = upgrades[i]
                        if stone_count >= upg["cost"]:
                            stone_count -= upg["cost"]
                            if upg.get("auto", False):
                                upg["count"] += 1
                            else:
                                click_power += upg["power"]
                            upgrade_buy.play()
                if back_but.collidepoint(mouse_pos):
                    game_state = 'menu'
                    click_sound.play()
            elif game_state == 'game':
                if stone_rect.collidepoint(mouse_pos):
                    stone_count += click_power
                    animate_scale = max_scale
                    animate_timer = animation_duration
                    if not pygame.mixer.get_busy():
                        click_sound.play()
                if back_but.collidepoint(mouse_pos):
                    game_state = 'menu'
                    click_sound.play()

    screen.blit(bg, (0, 0))

    if game_state == 'menu':
        scaled_play = pygame.transform.scale(menu_img, (dw, dh))
        scaled_shop = pygame.transform.scale(shop_img, (dw, dh))
        screen.blit(scaled_play, play_but.topleft)
        screen.blit(scaled_shop, shop_but.topleft)
    elif game_state == 'shop':
        if event.type == pygame.MOUSEBUTTONDOWN:
            for i, rect in enumerate(skins_rects):
                if rect.collidepoint(event.pos):
                    if i in owned_skins:
                        if cur_skin != i:
                            click_sound.play()
                        cur_skin = i
                    elif stone_count >= skins_data[i]["cost"]:
                        stone_count -= skins_data[i]["cost"]
                        owned_skins.append(i)
                        cur_skin = i
                        upgrade_buy.play()
                    break

            # Отрисовка скинов (без изменений)
        for i, rect in enumerate(skins_rects):
            scaled_skin = pygame.transform.scale(skins_data[i]["image"], skin_size)
            screen.blit(scaled_skin, rect.topleft)

            if i not in owned_skins:
                skin_cost_text = font.render(f"{skins_data[i]['cost']}", True, (255, 255, 255))
                screen.blit(skin_cost_text, (rect.centerx - 15, rect.bottom + 5))

            if i == cur_skin:
                pygame.draw.rect(screen, (0, 255, 150), rect, 3)


        screen.blit(WH_50, (400, -40))
        screen.blit(IH_150, (600, -40))
        screen.blit(P_500, (400, 60))
        screen.blit(AM1_1000, (600, 60))
        screen.blit(AM2_5000, (600, 160))
        screen.blit(Back, (-10, -15))

        score_shop_text = font.render(str(int(round(stone_count, 0))), True, (255, 255, 255))
        screen.blit(score_shop_text, (100, 20))


    elif game_state == 'game':
        if animate_timer > 0:
            current_scale = animate_scale
            animate_timer -= 1
        else:
            current_scale = 1.0
        scaled_stone = pygame.transform.scale(
            stone_surf,
            (int(290 * current_scale), int(290 * current_scale))
        )
        stone_rs= scaled_stone.get_rect(center=stone_rect.center)
        screen.blit(scaled_stone, stone_rs.topleft)

        hint_text = font.render("Click on the stone to mine!", True, (255, 255, 255))
        screen.blit(hint_text, (250, 50))

        score_text = font.render(f"Stone: {int(stone_count)}", True, (255, 255, 255))
        screen.blit(score_text, (600, 20))

        power_text = font.render(f"Click Power: {click_power}", True, (255, 255, 255))
        screen.blit(power_text, (600, 60))

        auto_power = sum(upg["power"] * upg["count"] for upg in upgrades if upg.get("auto", False))
        auto_text = font.render(f"Auto Mining: {auto_power:.1f}/sec", True, (255, 255, 255))
        screen.blit(auto_text, (600, 100))

        level_text = font.render(f"Level: {player_level}", True, (255, 255, 255))
        screen.blit(level_text, (20, 90))

        progress = stone_count / stones_fnl
        pygame.draw.rect(screen, (100, 100, 100), (20, 120, 200, 20))
        pygame.draw.rect(screen, (0, 220, 120), (20, 120, int(200 * progress), 20))
        pygame.draw.rect(screen, (255, 255, 255), (20, 120, 200, 20), 2)
        progress_text = font.render(f"{int(stone_count)} / {stones_fnl}", True, (255, 255, 255))
        screen.blit(progress_text, (230, 120))

        pygame.draw.rect(screen, (200, 200, 200), back_but)
        screen.blit(back_text, (back_but.x + 10, back_but.y + 8))

        screen.blit(Back, (-10, -15))
    
    if not bg_music_playing:
        bg_music.play()
        music_playing = True

    pygame.display.flip()
    clock.tick(60)

save_game()
pygame.quit()