# Webcam Meme 🎥🤘

Programa que monitora os movimentos das mãos via webcam e exibe vídeos meme correspondentes aos gestos detectados.

## Gestos Suportados

| Gesto | Nome | Descrição |
|-------|------|-----------|
| 👍 | `thumbs_up` | Joinha para cima |
| 👎 | `thumbs_down` | Joinha para baixo |
| ✌️ | `peace` | Paz e amor |
| 🤘 | `rock` | Rock (indicador + mínimo) |
| 🖐️ | `open_hand` | Mão aberta |
| ✊ | `fist` | Punho fechado |
| ☝️ | `pointing_up` | Apontando para cima |

## Instalação

```bash
# Criar ambiente virtual (recomendado)
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Instalar dependências
pip install -r requirements.txt
```

## Como Usar

### 1. Adicionar vídeos meme

Coloque arquivos de vídeo (.mp4, .avi, .mkv, .webm, .mov) na pasta `assets/memes/`.

Os arquivos devem ser nomeados com o nome do gesto correspondente:

```
assets/memes/
├── thumbs_up.mp4
├── peace.mp4
├── rock.mp4
├── fist.mp4
└── ...
```

### 2. Executar

```bash
python src/main.py
```

### 3. Controles

- **Segure um gesto por 1 segundo** para ativar o meme correspondente
- **ESC** ou **Q** — Sair
- **R** — Resetar (parar meme atual)

## Stack

- **Python 3.8+**
- **MediaPipe** — Detecção de mãos e landmarks
- **OpenCV** — Captura de webcam e renderização
- **Pygame** — Suporte a reprodução de mídia
- **NumPy** — Cálculos auxiliares

## Estrutura

```
webcam-meme/
├── src/
│   ├── gesture_detector.py   # Detecção de gestos via MediaPipe
│   ├── video_player.py       # Reprodução de vídeos meme
│   └── main.py               # Aplicação principal
├── assets/
│   └── memes/                # Vídeos meme (nomeados por gesto)
├── requirements.txt
├── README.md
├── INSTRUCTIONS.md
└── ideia.md
```
