import pygame

import assets.images.images_path as path

# 障害物のクラス
class Hurdle(pygame.sprite.Sprite):
    def __init__(self, size, SCREEN_WIDTH):
        super().__init__()
        self.speed = 7

        # 画像を読み込む
        self.image = pygame.image.load(path.hurdle_image).convert_alpha()
        self.image = pygame.transform.scale(self.image, (45*size, 65*size))

        self.rect = pygame.Rect(SCREEN_WIDTH, 350 - (65 * size), 45*size, 65*size)

    def update(self):
        self.rect.x -= self.speed
        if self.rect.right < 0:
            self.kill()