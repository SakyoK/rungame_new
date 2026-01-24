import pygame

import assets.images.images_path as path

# コインのクラス
class Coin(pygame.sprite.Sprite):
    def __init__(self, SCREEN_WIDTH):
        super().__init__()
        self.rect = pygame.Rect(SCREEN_WIDTH, 310, 30, 40)
        self.speed = 8

        # 画像を読み込む
        self.image = pygame.image.load(path.coin_image).convert_alpha()
        self.image = pygame.transform.scale(self.image, (28, 27))


    # 当たり判定を見てプレイヤーがコインを取得
    def collision(self, player):
        if self.rect.colliderect(player.rect):
            player.score += 100
            self.kill()


    def update(self, player):
        self.rect.x -= self.speed
        self.collision(player)
        if self.rect.right < 0:
            self.kill()
