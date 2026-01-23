import pygame

import assets.images.images_path as path

# プレイヤー(猫)のクラス
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.rect = pygame.Rect(100, 300, 50, 50)
        self.jump_vel = 0
        self.is_jumping = False

        # 画像を読み込む
        self.images = [
            pygame.transform.scale(pygame.image.load(path.player_images[0]).convert_alpha(),(50,50)),
            pygame.transform.scale(pygame.image.load(path.player_images[1]).convert_alpha(),(50,50)),
            pygame.transform.scale(pygame.image.load(path.player_images[2]).convert_alpha(),(50,50))]
        self.image = self.images[0]

    def jump(self):
        if not self.is_jumping:
            self.jump_vel = -15
            self.is_jumping = True

    def update(self, keys):
        if keys[pygame.K_SPACE]:
            self.jump()

        # 重力の実装
        self.jump_vel += 0.8
        self.rect.y += self.jump_vel

        # 地面(高さ300)に着地
        if self.rect.y >= 300:
            self.rect.y = 300
            self.is_jumping = False

    def draw(self, screen):
        screen.blit(self.image, self.rect)