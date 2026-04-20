# Webcam Meme Project

## Objetivo

Criar um programa que monitora os movimentos das mãos detectados pela webcam e exibe um vídeo meme correspondente aos gestos identificados.

## Stack Recomendada

- **Python** com OpenCV ou MediaPipe para detecção de gestos
- **PyGame** ou **Tkinter** para interface gráfica
- **FFmpeg** para processamento de vídeo

## Estrutura do Projeto

```
webcam-meme/
├── src/
│   ├── gesture_detector.py
│   ├── video_player.py
│   └── main.py
├── assets/
│   └── memes/
├── requirements.txt
└── README.md
```

## Próximos Passos

1. Implementar detecção de gestos com MediaPipe
2. Mapear gestos para vídeos meme
3. Criar interface para reprodução sincronizada