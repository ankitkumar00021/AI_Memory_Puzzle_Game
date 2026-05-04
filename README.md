<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pygame-2.5.2-green?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/AI-Adaptive%20Difficulty-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge"/>
</p>

<h1 align="center">🧠 AI Adaptive Medical Memory Puzzle Game</h1>

<p align="center">
  <em>A memory card-matching game with AI-driven adaptive difficulty — built with Python & Pygame.</em>
</p>

---

## 📸 UI Preview

<p align="center">
  <img src="screenshots/start_screen.png" alt="Start Screen" width="270"/>
  &nbsp;
  <img src="screenshots/gameplay.png" alt="Gameplay" width="270"/>
  &nbsp;
  <img src="screenshots/game_over.png" alt="Game Over" width="270"/>
</p>
<p align="center"><sub>Start Screen &nbsp;•&nbsp; Gameplay (4×4 Grid) &nbsp;•&nbsp; Level Complete</sub></p>

---

## ✨ Features

- **🤖 Adaptive AI** — Automatically adjusts grid size (4×4 → 6×6 → 8×8) based on your accuracy & speed
- **⏱️ Timed Rounds** — 30s / 90s / 180s per difficulty tier
- **💡 Hint System** — Press `H` to reveal all cards briefly (−5s penalty)
- **🎴 Smooth Animations** — Card flip, hover effects, and match highlights
- **🎵 Procedural Audio** — Sound effects generated via sine-wave synthesis
- **🏆 Persistent Scores** — Best score saved locally in JSON

---

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Generate card images & sounds
python generate_assets.py

# 3. Play!
python main.py
```

> **Controls:** Left-click to flip cards · `H` for hint · Close window to quit

---

## 🏗️ Project Structure

```
AI_Medical_Puzzle_Game/
├── main.py               # Entry point & game loop
├── game.py               # Grid generation, matching logic, hints
├── ai.py                 # Adaptive difficulty scoring engine
├── ui.py                 # UI rendering (HUD, cards, buttons)
├── utils.py              # Shared constants & helper functions
├── generate_assets.py    # Procedural asset generator
├── requirements.txt      # Dependencies
├── assets/               # Auto-generated images & sounds
└── screenshots/          # UI preview images
```

---

## 🤖 How the AI Works

```
Score = (Accuracy × 0.7) + (TimeFactor × 0.3)
```

| Score | Action |
|-------|--------|
| ≥ 0.85 | ⬆️ Promote to harder level |
| 0.50 – 0.84 | ➡️ Stay at current level |
| < 0.50 | ⬇️ Demote to easier level |

---

## 🛠️ Tech Stack

| Tech | Role |
|------|------|
| **Python 3.8+** | Core language |
| **Pygame 2.5.2** | Rendering, input & audio |

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

<p align="center"><sub>Made with ❤️ — Train your memory, let the AI challenge you.</sub></p>
