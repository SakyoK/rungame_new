import pygame
import sys
import random
from player import Player
from hurdle import Hurdle
#---設定---
pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
BLUE = (0,0,255)
GRAY = (200,200,200)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("CatRun")
clock = pygame.time.Clock()
keys = []

def reset_game():
    return Player(), [], 0, 0, True

# ---ゲームループ---
player = Player()
hurdles = pygame.sprite.Group()
spawn_timer = 0
score = 0

bg_img = pygame.image.load("assets/images/background/background1.png")
bg_img = pygame.transform.scale(bg_img, (SCREEN_WIDTH, SCREEN_HEIGHT))

running = True
while running:
    keys = pygame.key.get_pressed() # 現在のキー状態を取得
    # 1. イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. 更新
        keys = pygame.key.get_pressed()
    player.update(keys)

    spawn_timer += 1
    if spawn_timer > 60:
        Hurdle_size = random.choice([1, 1.5, 2])
        hurdles.add(Hurdle(Hurdle_size, SCREEN_WIDTH))
        spawn_timer = 0
    # 障害物の移動と削除
    hurdles.update()
    # 衝突判定
    for obs in hurdles:
        if player.rect.colliderect(obs.rect):
            print(f"Game Over! Score: {score}")
            running = False

    # 3. 描画
    screen.blit(bg_img, (0,0))
    player.draw(screen)
    hurdles.draw(screen)
    # 地面の描画
    pygame.draw.line(screen, BLACK, (0, 350), (SCREEN_WIDTH, 350), 2)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()