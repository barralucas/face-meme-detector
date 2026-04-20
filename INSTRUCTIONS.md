# 🎯 INSTRUCTIONS — Webcam Meme

> Arquivo de referência para guiar a IA durante todo o desenvolvimento do projeto.
> Leia este arquivo **antes** de qualquer alteração no código.

---

## 📌 Visão Geral do Projeto

- **Nome:** webcam-meme
- **Descrição:** Programa que monitora gestos das mãos via webcam e exibe vídeos meme correspondentes
- **Stack:** Python 3.8+ / MediaPipe / OpenCV / Pygame / NumPy
- **Repositório:** `c:\Users\Pichau\projetos\webcam-meme`

---

## 🏗️ Estrutura do Projeto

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

> ⚠️ Atualize esta seção sempre que criar pastas ou arquivos importantes.

---

## 📐 Convenções e Regras

### Código
- Python 3.8+
- snake_case para variáveis e funções
- PascalCase para classes
- Docstrings em português

### Commits
- Conventional Commits (feat:, fix:, docs:, etc.)

### Nomes de arquivos e pastas
- snake_case para arquivos Python
- kebab-case para pastas

---

## 🪟 Janelas de Contexto

> Use esta seção para registrar **o contexto atual** de cada sessão de desenvolvimento.
> Isso ajuda a IA a retomar o trabalho sem perder o fio da meada.

### Sessão Atual

| Campo             | Valor                        |
|-------------------|------------------------------|
| **Data**          | 2026-04-20                   |
| **Objetivo**      | Implementação completa v1    |
| **Branch**        | —                            |
| **Foco atual**    | Instalar Python e testar     |
| **Bloqueios**     | Python não instalado         |
| **Próximo passo** | Instalar Python + deps       |

---

## 📝 Log de Desenvolvimento

> Registre aqui **o que foi feito** em cada sessão, em ordem cronológica inversa (mais recente no topo).

### [2026-04-20] Sessão 2 — Implementação completa

- Implementado `gesture_detector.py` com detecção de 7 gestos via MediaPipe
- Implementado `video_player.py` com reprodução de vídeos meme por gesto
- Implementado `main.py` com webcam, HUD, overlay de meme, controles
- Criado `requirements.txt`, `README.md`
- Criada estrutura de pastas `src/` e `assets/memes/`
- **Bloqueio:** Python não instalado na máquina

### [2026-04-20] Sessão 1 — Inicialização

- Criado `INSTRUCTIONS.md` para guiar a IA durante o desenvolvimento.
- Projeto ainda não possui código — workspace vazio.

---

## 🧠 Decisões Técnicas

> Documente decisões importantes e o **motivo** por trás delas.

| #  | Decisão | Motivo | Data |
|----|---------|--------|------|
| 1  | Python + MediaPipe | Melhor lib para detecção de mãos em tempo real | 2026-04-20 |
| 2  | OpenCV para UI | Renderização leve, sem deps pesadas (Qt/Tk) | 2026-04-20 |
| 3  | Gesto por hold (1s) | Evitar ativação acidental de memes | 2026-04-20 |
| 4  | Vídeos nomeados por gesto | Mapeamento simples sem config extra | 2026-04-20 |

---

## 🐛 Problemas Conhecidos

> Bugs, limitações ou débitos técnicos identificados.

| # | Descrição | Status | Data |
|---|-----------|--------|------|
|   | *(nenhum por enquanto)* | — | — |

---

## 📦 Dependências Principais

> Liste aqui as dependências-chave do projeto e para que servem.

| Pacote | Finalidade | Versão |
|--------|-----------|--------|
| mediapipe | Detecção de mãos e landmarks | >=0.10.0 |
| opencv-python | Captura webcam e renderização | >=4.8.0 |
| pygame | Suporte a reprodução de mídia | >=2.5.0 |
| numpy | Cálculos auxiliares | >=1.24.0 |

---

## 🔑 Variáveis de Ambiente

> Liste as variáveis necessárias (sem expor valores sensíveis).

| Variável | Descrição | Obrigatória |
|----------|-----------|-------------|
| *(a definir)* | — | — |

---

## 📚 Referências e Links Úteis

- *(adicionar links de docs, APIs, design, etc.)*

---

## ✅ Checklist de Setup (para nova IA/sessão)

1. Leia este arquivo inteiro.
2. Confira a **Sessão Atual** na seção Janelas de Contexto.
3. Leia o **Log de Desenvolvimento** para entender o histórico.
4. Verifique **Decisões Técnicas** antes de propor mudanças de stack.
5. Consulte **Problemas Conhecidos** antes de investigar bugs.
6. Atualize este arquivo ao final de cada sessão.

---

*Última atualização: 2026-04-20 — Sessão 2*
