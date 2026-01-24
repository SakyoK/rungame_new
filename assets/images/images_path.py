''' 
  画像パスをまとめるファイル
  異なる実行環境(exe)でも動くようにもする
''' 

import os
import sys


if hasattr(sys, '_MEIPASS'):
    # PyInstaller が一時展開するフォルダ
    base_path = sys._MEIPASS
else:
    # 開発中はこのファイルのディレクトリ
    base_path = os.path.abspath(".")

def resource_path(relative_path):
    return os.path.join(base_path, relative_path)

# プレイヤー
player_images = [resource_path("assets/images/player/player_walk1.png"),
              resource_path("assets/images/player/player_walk2.png"),
              resource_path("assets/images/player/player_jump.png")]

# 障害物
hurdle_image = resource_path("assets/images/sprites/hurdle.png")

# 雲
cloud_image = resource_path("assets/images/sprites/cloud.png")

# コイン
coin_image = resource_path("assets/images/sprites/coin.png")