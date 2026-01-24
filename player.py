import pygame

import assets.images.images_path as path

# プレイヤー(猫)のクラス
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.rect = pygame.Rect(100, 300, 50, 50)
        self.jump_vel = 0
        self.jump_count = 0  # 二段ジャンプ用：0=地面、1=一段目、2=二段目
        self.is_jumping = False
        self.space_pressed = False  # 前フレームのスペースキー状態
        self.score = 0

        # 画像を読み込む
        self.images = [
            pygame.transform.scale(pygame.image.load(
                path.player_images[0]).convert_alpha(), (50, 50)),
            pygame.transform.scale(pygame.image.load(
                path.player_images[1]).convert_alpha(), (50, 50)),
            pygame.transform.scale(pygame.image.load(path.player_images[2]).convert_alpha(), (50, 50))]
        self.image = self.images[0]

    def jump(self):
        if self.jump_count < 2:  # 最大2回までジャンプ可能
          self.jump_vel = -15
          self.is_jumping = True
          self.jump_count += 1

    # 急降下
    def fall(self):
        self.jump_vel = 15

    def update(self, keys):
        # スペースキーが「押された瞬間」だけジャンプ
        space_now = keys[pygame.K_SPACE]
        if space_now and not self.space_pressed:
            self.jump()
        self.space_pressed = space_now

        # 'S'キーで急降下
        if keys[pygame.K_s]:
            self.fall()

        # 重力の実装
        self.jump_vel += 0.8
        self.rect.y += self.jump_vel

        # 地面(高さ300)に着地
        if self.rect.y >= 300:
            self.rect.y = 300
            self.jump_count = 0  # 着地時にジャンプ回数をリセット

    def draw(self, screen):
        screen.blit(self.image, self.rect)
