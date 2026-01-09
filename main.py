import pygame
import sys
import random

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
font = pygame.font.SysFont(None, 36)
font_large = pygame.font.SysFont(None, 80)

#---クラス定義---
class Player:
    def __init__(self):
        self.rect = pygame.Rect(100,300,50,50)
        self.jump_vel = 0
        self.is_jumping = False

    def jump(self):
        if not self.is_jumping:
            self.jump_vel = -15
            self.is_jumping = True

    def update(self):
        self.jump_vel += 0.8
        self.rect.y += self.jump_vel
        if self.rect.y >= 300:
            self.rect.y = 300
            self.is_jumping = False

    def draw(self):
        pygame.draw.rect(screen,BLUE,self.rect)

class Obstacle:
    def __init__(self):
        self.rect = pygame.Rect(SCREEN_WIDTH,310,30,40)
        self.speed = 7

    def update(self):
        self.rect.x -= self.speed

    def draw(self):
        pygame.draw.rect(screen,RED,self.rect)


def reset_game():
    return Player(), [], 0, 0, True

# ---ゲームループ---
player, obstacles, score, spawn_timer, game_active = reset_game()


running = True
while running:

    screen.fill(WHITE)

    # 1. イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if game_active and event.key == pygame.K_SPACE:
                player.jump()
            if not game_active and event.key == pygame.K_RETURN:
                player, obstacles, score, spawn_timer, game_active = reset_game()

    if game_active:

        player.update()

        spawn_timer += 1
        if spawn_timer > 60:
            obstacles.append(Obstacle())
            spawn_timer = 0
    
        for obs in obstacles[:]:
            obs.update()
            if obs.rect.right < 0:
                obstacles.remove(obs)
                score += 1
            if player.rect.colliderect(obs.rect):
                game_active = False

        # 3. 描画
        player.draw()
        for obs in obstacles:
            obs.draw()
        pygame.draw.line(screen, BLACK, (0, 350), (SCREEN_WIDTH, 350), 2)


        score_text = font.render(f"Score: {score}", True, BLACK)
        screen.blit(score_text, (650,20))

    else:

        screen.fill(GRAY)
        over_text = font_large.render("GAME OVER", True, RED)
        retry_text = font.render("Press ENTER to Retry", True, BLACK)
        final_score_text = font.render(f"Final Score: {score}", True, BLACK)


        screen.blit(over_text, (SCREEN_WIDTH//2 - 160, SCREEN_HEIGHT//2 - 50))
        screen.blit(final_score_text, (SCREEN_WIDTH//2 - 80, SCREEN_HEIGHT//2 + 20))
        screen.blit(retry_text, (SCREEN_WIDTH//2 - 120, SCREEN_HEIGHT//2 + 70))

    
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()