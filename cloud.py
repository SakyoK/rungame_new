import pygame

import assets.images.images_path as path

# コインのクラス
class Cloud(pygame.sprite.Sprite):
    def __init__(self, SCREEN_WIDTH):
        super().__init__()
        self.rect = pygame.Rect(SCREEN_WIDTH, 200, 30, 40)
        self.speed = 3

        # 画像を読み込む
        self.image = pygame.image.load(path.cloud_image).convert_alpha()
        self.image = pygame.transform.scale(self.image, (48, 32))

    def update(self):
        self.rect.x -= self.speed
        if self.rect.right < 0:
            self.kill()
