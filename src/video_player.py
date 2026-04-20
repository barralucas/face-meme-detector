"""
Módulo de exibição de imagens/GIFs meme.
Exibe imagens meme correspondentes aos gestos detectados.
Suporta GIFs animados com cycling de frames.
"""

import os
import time

import cv2
import numpy as np


class MemePlayer:
    """Exibe imagens/GIFs meme mapeados a gestos."""

    def __init__(self, memes_dir="assets/memes"):
        self.memes_dir = memes_dir
        self._gesture_map = {}
        self._current_meme = None
        self._current_image = None
        self._gif_frames = None
        self._gif_index = 0
        self._gif_last_time = 0
        self._gif_delay = 0.05  # ~20fps para GIFs
        self._showing = False
        self._load_meme_map()

    def _load_meme_map(self):
        """Carrega o mapeamento de gestos para arquivos de imagem.
        Espera arquivos nomeados como: <gesture_name>.png
        Ex: thumbs_up.png, peace.jpg, rock.gif
        """
        if not os.path.isdir(self.memes_dir):
            print(f"[MemePlayer] Diretório de memes não encontrado: {self.memes_dir}")
            return

        supported = (".png", ".jpg", ".jpeg", ".bmp", ".webp", ".gif")
        for fname in os.listdir(self.memes_dir):
            name, ext = os.path.splitext(fname)
            if ext.lower() in supported:
                self._gesture_map[name] = os.path.join(self.memes_dir, fname)

        if self._gesture_map:
            print(f"[MemePlayer] Memes carregados: {list(self._gesture_map.keys())}")
        else:
            print(f"[MemePlayer] Nenhuma imagem meme encontrada em {self.memes_dir}")
            print(f"[MemePlayer] Coloque imagens nomeadas com o gesto:")
            print(f"  thumbs_up.png, thumbs_down.jpg, peace.png, rock.gif,")
            print(f"  open_hand.png, fist.png, pointing_up.gif")

    def has_meme(self, gesture_name):
        """Retorna True se há uma imagem mapeada para o gesto."""
        return gesture_name in self._gesture_map

    def get_available_gestures(self):
        """Retorna lista de gestos com memes disponíveis."""
        return list(self._gesture_map.keys())

    def _load_gif_frames(self, path):
        """Carrega todos os frames de um GIF usando VideoCapture."""
        cap = cv2.VideoCapture(path)
        frames = []
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frames.append(frame)
        cap.release()
        return frames if frames else None

    def show(self, gesture_name):
        """Exibe a imagem/GIF meme para o gesto dado."""
        if gesture_name not in self._gesture_map:
            return False

        image_path = self._gesture_map[gesture_name]
        is_gif = image_path.lower().endswith(".gif")

        if is_gif:
            frames = self._load_gif_frames(image_path)
            if not frames:
                print(f"[MemePlayer] Erro ao abrir GIF: {image_path}")
                return False
            self._gif_frames = frames
            self._gif_index = 0
            self._gif_last_time = time.time()
            self._current_image = frames[0]
        else:
            image = cv2.imread(image_path, cv2.IMREAD_COLOR)
            if image is None:
                print(f"[MemePlayer] Erro ao abrir: {image_path}")
                return False
            self._current_image = image
            self._gif_frames = None

        self._current_meme = gesture_name
        self._showing = True
        return True

    def get_frame(self):
        """Retorna a imagem/frame atual do meme, ou None se não estiver exibindo."""
        if not self._showing or self._current_image is None:
            return None

        # Animar GIF se aplicável
        if self._gif_frames and len(self._gif_frames) > 1:
            now = time.time()
            if now - self._gif_last_time >= self._gif_delay:
                self._gif_index = (self._gif_index + 1) % len(self._gif_frames)
                self._current_image = self._gif_frames[self._gif_index]
                self._gif_last_time = now

        return self._current_image

    @property
    def is_playing(self):
        return self._showing

    @property
    def current_video(self):
        return self._current_meme

    def stop(self):
        """Para a exibição atual."""
        self._current_image = None
        self._current_meme = None
        self._showing = False

    def release(self):
        """Libera todos os recursos."""
        self.stop()
