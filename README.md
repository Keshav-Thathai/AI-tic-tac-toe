# 🤖 Unbeatable AI Tic-Tac-Toe

An interactive, full-stack **Tic-Tac-Toe web application** built with **Python & Flask**, powered by the recursive **Minimax decision-making algorithm**. The AI evaluates all possible future game states before every move, guaranteeing a **0% loss rate** across all board configurations.

🔗 **Live Demo:** https://ai-tic-tac-toe-azdg.onrender.com/

---

## ✨ Features
- **Unbeatable AI (Minimax Algorithm):** Recursively simulates the entire game tree (`+1` AI win, `-1` Human win, `0` Draw) to always pick the optimal move.
- **Multi-User Session Isolation:** Uses Flask server-side sessions so multiple players can play simultaneously without board state conflicts.
- **Responsive Full-Screen UI:** Clean, mobile-first dark interface that works seamlessly across phones, tablets, and desktops without external JavaScript frameworks.

---

## 🛠️ Tech Stack
- **Backend:** Python 3, Flask
- **Algorithm:** Minimax (Game Theory & Recursion)
- **Frontend:** HTML5, CSS3 (Jinja2 Templates)
- **Deployment:** Gunicorn & Render

---

## 🧠 How the Minimax Algorithm Works
1. **Simulate:** For every empty cell, the AI temporarily places `'O'` and recursively plays out all possible future turns for both players.
2. **Score:** Terminal states are scored as `+1` (AI wins), `-1` (Player wins), or `0` (Draw).
3. **Backtrack & Undo:** The AI resets each simulated move and selects the cell that maximizes its minimum guaranteed outcome.

---

## 🚀 Run Locally

```bash
# 1. Clone the repository
git clone https://github.com
cd Unbeatable-AI-TicTacToe-Web

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the Flask server
python app.py
```
Open `http://127.0.0.1:5000` in your browser to play.
