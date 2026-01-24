import pygame

import assets.images.images_path as path

# コインのクラス
class Coin(pygame.sprite.Sprite):
    def __init__(self, player, SCREEN_WIDTH):
        super().__init__()
        self.rect = pygame.Rect(SCREEN_WIDTH, 310, 30, 40)
        self.speed = 8
        self.player = player

        # 画像を読み込む
        self.image = pygame.image.load(path.coin_image).convert_alpha()
        self.image = pygame.transform.scale(self.image, (28, 27))


    # 当たり判定を見てプレイヤーがコインを取得
    def collision(self):
        if self.rect.colliderect(self.player.rect):
            self.player.score += 1
            self.kill()


    def update(self):
        self.rect.x -= self.speed
        self.collision()
        if self.rect.right < 0:
            self.kill()
