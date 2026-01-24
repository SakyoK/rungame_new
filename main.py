import pygame
import sys
import random

from player import Player
from hurdle import Hurdle
from cloud import Cloud
from coin import Coin

# ---設定---
pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("CatRun")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 50)
big_font = pygame.font.Font(None, 80)

# 画像の読み込み
bg_img = pygame.image.load("assets/images/background/background1.png")
bg_img = pygame.transform.scale(bg_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
logo_img = pygame.image.load("assets/images/ground/logo.png") # ロゴ読み込み
# ロゴのサイズ調整（お好みのサイズに）
logo_img = pygame.transform.scale(logo_img, (400, 200))

def reset_game():
    """ゲームの状態を初期化する関数"""
    p = Player()
    h = pygame.sprite.Group()
    c = pygame.sprite.Group()
    cl = pygame.sprite.Group()
    return p, h, c, cl, 0  # プレイヤー, ハードル, コイン, 雲, タイマー

# ---初期化---
player, hurdles, coins, clouds, spawn_timer = reset_game()
state = "START" # 最初の状態
running = True

while running:
    keys = pygame.key.get_pressed()
    
    # 1. イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            if state == "START":
                if event.key == pygame.K_SPACE:
                    state = "PLAYING"
            elif state == "GAMEOVER":
                if event.key == pygame.K_RETURN: # エンターキー
                    player, hurdles, coins, clouds, spawn_timer = reset_game()
                    state = "PLAYING"

    # 2. 更新 (PLAYING状態の時だけ動かす)
    if state == "PLAYING":
        spawn_timer += 1
        # 生成ロジック
        if spawn_timer % 60 == 0:
            hurdles.add(Hurdle(random.choice([1, 1.5, 2]), SCREEN_WIDTH))
        if spawn_timer % 160 == 0:
            coins.add(Coin(SCREEN_WIDTH))
        if spawn_timer % 180 == 0:
            clouds.add(Cloud(SCREEN_WIDTH))
        
        
        
        # --- スコアを1秒ごとに1増やす処理 ---
        # 60フレーム(1秒)ごとにスコアを+1する
        if spawn_timer % 60 == 0:
            player.score += 1
        # ----------------------------------

        # 生成ロジック
        if spawn_timer % 60 == 0:
            hurdles.add(Hurdle(random.choice([1, 1.5, 2]), SCREEN_WIDTH))

        player.update(keys, clouds)
        hurdles.update()
        clouds.update()
        for coin in coins:
            coin.update(player)

        # 衝突判定 (障害物)
        if pygame.sprite.spritecollide(player, hurdles, False):
            state = "GAMEOVER"

        # 衝突判定 (コイン)
        hits = pygame.sprite.spritecollide(player, coins, True)
        for hit in hits:
            player.score += 10

    # 3. 描画
    screen.blit(bg_img, (0, 0))
    pygame.draw.line(screen, BLACK, (0, 350), (SCREEN_WIDTH, 350), 2)

    if state == "START":
        # ロゴの表示 (中央)
        logo_rect = logo_img.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
        screen.blit(logo_img, logo_rect)
        
        start_text = font.render("Press SPACE to Start", True, WHITE)
        text_rect = start_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 100))
        screen.blit(start_text, text_rect)

    elif state == "PLAYING":
        clouds.draw(screen)
        coins.draw(screen)
        hurdles.draw(screen)
        player.draw(screen)
        
        score_text = font.render(f"Score: {player.score}", True, BLACK)
        screen.blit(score_text, (20, 20))

    elif state == "GAMEOVER":
        # ゲームオーバー画面の表示
        over_text = big_font.render("GAME OVER", True, (255, 0, 0))
        over_rect = over_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
        screen.blit(over_text, over_rect)

        final_score_text = font.render(f"Final Score: {player.score}", True, WHITE)
        score_rect = final_score_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 20))
        screen.blit(final_score_text, score_rect)

        retry_text = font.render("Press ENTER to Retry", True, WHITE)
        retry_rect = retry_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 80))
        screen.blit(retry_text, retry_rect)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()