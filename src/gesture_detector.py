"""
Módulo de detecção de gestos usando MediaPipe Hands (Tasks API).
Detecta gestos das mãos via webcam e retorna o nome do gesto identificado.
"""

import os

import cv2
import mediapipe as mp
import numpy as np

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode
HandLandmarksConnections = mp.tasks.vision.HandLandmarksConnections
draw_landmarks = mp.tasks.vision.drawing_utils.draw_landmarks
DrawingSpec = mp.tasks.vision.drawing_utils.DrawingSpec

MODEL_PATH = os.path.join(
    os.path.dirname(__file__), "..", "models", "hand_landmarker.task"
)


class GestureDetector:
    """Detecta gestos das mãos usando MediaPipe Tasks API."""

    GESTURES = {
        "thumbs_up": "Joinha para cima",
        "thumbs_down": "Joinha para baixo",
        "peace": "Paz e amor",
        "rock": "Rock 🤘",
        "open_hand": "Mão aberta",
        "fist": "Punho fechado",
        "pointing_up": "Apontando para cima",
    }

    def __init__(self, min_detection_confidence=0.7, min_tracking_confidence=0.5):
        options = HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=MODEL_PATH),
            running_mode=RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )
        self.landmarker = HandLandmarker.create_from_options(options)
        self._last_gesture = None
        self._frame_timestamp = 0

    def detect(self, frame):
        """
        Processa um frame BGR e retorna (gesture_name, annotated_frame).
        gesture_name é None se nenhum gesto for reconhecido.
        """
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

        self._frame_timestamp += 33  # ~30fps em ms
        result = self.landmarker.detect_for_video(mp_image, self._frame_timestamp)

        gesture = None
        if result.hand_landmarks:
            landmarks = result.hand_landmarks[0]
            handedness = result.handedness[0] if result.handedness else None
            self._draw_landmarks(frame, landmarks)
            gesture = self._classify_gesture(landmarks, handedness)

        self._last_gesture = gesture
        return gesture, frame

    def _draw_landmarks(self, frame, landmarks):
        """Desenha landmarks e conexões na imagem."""
        h, w = frame.shape[:2]
        connections = HandLandmarksConnections.HAND_CONNECTIONS
        # Desenhar conexões
        for conn in connections:
            p1 = landmarks[conn.start]
            p2 = landmarks[conn.end]
            x1, y1 = int(p1.x * w), int(p1.y * h)
            x2, y2 = int(p2.x * w), int(p2.y * h)
            cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        # Desenhar pontos
        for lm in landmarks:
            cx, cy = int(lm.x * w), int(lm.y * h)
            cv2.circle(frame, (cx, cy), 4, (255, 0, 0), -1)

    def _classify_gesture(self, landmarks, handedness=None):
        """Classifica o gesto com base nas posições dos landmarks."""
        lm = landmarks

        # Pontas dos dedos e articulações (MediaPipe hand landmark indices)
        thumb_tip = lm[4]
        thumb_ip = lm[3]
        thumb_mcp = lm[2]
        index_tip = lm[8]
        index_pip = lm[6]
        middle_tip = lm[12]
        middle_pip = lm[10]
        ring_tip = lm[16]
        ring_pip = lm[14]
        pinky_tip = lm[20]
        pinky_pip = lm[18]
        wrist = lm[0]

        # Dedos estendidos (True = estendido)
        fingers = [
            self._is_thumb_extended(thumb_tip, thumb_ip, thumb_mcp, wrist),
            index_tip.y < index_pip.y,
            middle_tip.y < middle_pip.y,
            ring_tip.y < ring_pip.y,
            pinky_tip.y < pinky_pip.y,
        ]

        thumb_up = thumb_tip.y < thumb_mcp.y
        thumb_down = thumb_tip.y > thumb_mcp.y

        extended_count = sum(fingers)

        # Thumbs up: polegar estendido, outros fechados
        if fingers[0] and extended_count == 1 and thumb_up:
            return "thumbs_up"

        # Thumbs down: polegar para baixo, outros fechados
        if fingers[0] and extended_count == 1 and thumb_down:
            return "thumbs_down"

        # Peace: indicador e médio estendidos, outros fechados
        if fingers[1] and fingers[2] and not fingers[3] and not fingers[4]:
            return "peace"

        # Rock: indicador e mínimo estendidos, médio e anelar fechados
        if fingers[1] and not fingers[2] and not fingers[3] and fingers[4]:
            return "rock"

        # Pointing up: indicador estendido, médio/anelar/mínimo fechados
        # Polegar pode estar em qualquer posição
        if fingers[1] and not fingers[2] and not fingers[3] and not fingers[4]:
            return "pointing_up"

        # Fist: nenhum dedo estendido
        if extended_count == 0:
            return "fist"

        # Open hand: todos os dedos estendidos
        if extended_count >= 4:
            return "open_hand"

        return None

    def _is_thumb_extended(self, tip, ip, mcp, wrist):
        """Verifica se o polegar está estendido (lateral)."""
        # Distância do tip ao wrist vs mcp ao wrist
        tip_dist = np.sqrt((tip.x - wrist.x) ** 2 + (tip.y - wrist.y) ** 2)
        mcp_dist = np.sqrt((mcp.x - wrist.x) ** 2 + (mcp.y - wrist.y) ** 2)
        return tip_dist > mcp_dist * 1.2

    @property
    def last_gesture(self):
        return self._last_gesture

    def release(self):
        self.landmarker.close()
