"""
Webcam Meme — Aplicação principal.
Captura webcam, detecta gestos e exibe imagens meme correspondentes.

Controles:
  ESC / Q  — Sair
  R        — Resetar (esconder meme atual)
"""

import os
import sys
import time

import cv2
import numpy as np

# Adicionar diretório raiz ao path para imports
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT_DIR)

from src.gesture_detector import GestureDetector
from src.video_player import MemePlayer

# Configurações
WINDOW_NAME = "Webcam Meme"
WEBCAM_INDEX = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720
MEME_DISPLAY_SIZE = (400, 300)  # Tamanho da imagem meme na tela
FPS_TARGET = 30


def draw_hud(frame, gesture, player, available_gestures):
    """Desenha informações na tela (HUD)."""
    h, w = frame.shape[:2]

    # Fundo semi-transparente para o HUD
    overlay = frame.copy()
    cv2.rectangle(overlay, (10, 10), (420, 160), (0, 0, 0), -1)
    cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)

    # Título
    cv2.putText(frame, "WEBCAM MEME", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

    # Gesto detectado
    gesture_text = gesture if gesture else "Nenhum"
    color = (0, 255, 0) if gesture else (128, 128, 128)
    cv2.putText(frame, f"Gesto: {gesture_text}", (20, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 1)

    # Status do player
    if player.is_playing:
        cv2.putText(frame, f"Meme: {player.current_video}", (20, 115),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 200, 255), 1)
    else:
        cv2.putText(frame, "Memes disponiveis:", (20, 115),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        gestures_text = ", ".join(available_gestures) if available_gestures else "Nenhum (adicione .png/.jpg em assets/memes/)"
        cv2.putText(frame, gestures_text[:60], (20, 140),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, (180, 180, 180), 1)

    # Controles
    cv2.putText(frame, "ESC/Q: Sair | R: Resetar", (20, h - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (150, 150, 150), 1)

    return frame


def overlay_meme(frame, meme_frame):
    """Sobrepõe o frame do meme no canto inferior direito da tela."""
    h, w = frame.shape[:2]
    mw, mh = MEME_DISPLAY_SIZE

    # Redimensionar meme
    meme_resized = cv2.resize(meme_frame, (mw, mh))

    # Posição: canto inferior direito com margem
    x_offset = w - mw - 20
    y_offset = h - mh - 20

    # Borda ao redor do meme
    cv2.rectangle(frame, (x_offset - 3, y_offset - 3),
                  (x_offset + mw + 3, y_offset + mh + 3), (0, 255, 255), 3)

    # Sobrepor meme
    frame[y_offset:y_offset + mh, x_offset:x_offset + mw] = meme_resized

    return frame


def main():
    print("=" * 50)
    print("  WEBCAM MEME - Detecção de Gestos")
    print("=" * 50)
    print()

    # Inicializar componentes
    detector = GestureDetector()
    memes_path = os.path.join(ROOT_DIR, "assets", "memes")
    player = MemePlayer(memes_dir=memes_path)

    available = player.get_available_gestures()
    print(f"\nGestos suportados: {list(GestureDetector.GESTURES.keys())}")
    print(f"Memes disponíveis: {available if available else 'Nenhum'}")
    if not available:
        print(f"\n⚠  Coloque imagens em: {memes_path}")
        print(f"   Nomeie-as com o gesto: thumbs_up.png, peace.jpg, etc.")
    print(f"\nAbrindo webcam (índice {WEBCAM_INDEX})...")

    # Abrir webcam
    cap = cv2.VideoCapture(WEBCAM_INDEX, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print("ERRO: Não foi possível abrir a webcam!")
        sys.exit(1)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    print("Webcam aberta! Mostrando janela...")
    print("Controles: ESC/Q = Sair | R = Resetar meme\n")

    # Estado
    current_gesture = None
    frame_time = 1.0 / FPS_TARGET

    try:
        while True:
            loop_start = time.time()

            ret, frame = cap.read()
            if not ret:
                print("Erro ao ler frame da webcam.")
                break

            # Espelhar horizontalmente para UX mais natural
            frame = cv2.flip(frame, 1)

            # Detectar gesto
            gesture, annotated = detector.detect(frame)

            # Mostrar meme instantaneamente ao detectar gesto
            if gesture and player.has_meme(gesture):
                if gesture != current_gesture:
                    print(f"🎬 Ativando meme: {gesture}")
                    player.show(gesture)
                    current_gesture = gesture
            elif gesture != current_gesture:
                # Gesto mudou para um sem meme ou sem gesto
                if player.is_playing:
                    player.stop()
                current_gesture = gesture

            # Obter frame do meme se estiver tocando
            if player.is_playing:
                meme_frame = player.get_frame()
                if meme_frame is not None:
                    annotated = overlay_meme(annotated, meme_frame)

            # Desenhar HUD
            annotated = draw_hud(annotated, gesture, player, available)

            # Mostrar
            cv2.imshow(WINDOW_NAME, annotated)

            # Controles de teclado
            key = cv2.waitKey(1) & 0xFF
            if key in (27, ord("q"), ord("Q")):  # ESC ou Q
                break
            elif key in (ord("r"), ord("R")):  # Reset
                player.stop()
                current_gesture = None
                print("🔄 Meme escondido")

            # Controlar FPS
            elapsed = time.time() - loop_start
            if elapsed < frame_time:
                time.sleep(frame_time - elapsed)

    except KeyboardInterrupt:
        print("\nInterrompido pelo usuário.")
    finally:
        print("Encerrando...")
        cap.release()
        detector.release()
        player.release()
        cv2.destroyAllWindows()
        print("Finalizado.")


if __name__ == "__main__":
    main()
