from flask import Flask, render_template_string, redirect, url_for, session
import math

app = Flask(__name__)
app.secret_key = "unbeatable_ai_secret_key"

def check_winner(b, player):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(b[x] == b[y] == b[z] == player for x, y, z in wins)

def minimax(b, is_ai):
    if check_winner(b, "O"): return 1
    if check_winner(b, "X"): return -1
    if " " not in b: return 0

    best = -math.inf if is_ai else math.inf
    for i in range(9):
        if b[i] == " ":
            b[i] = "O" if is_ai else "X"
            score = minimax(b, not is_ai)
            b[i] = " "
            best = max(best, score) if is_ai else min(best, score)
    return best

def ai_move(b):
    best_score, move = -math.inf, 0
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            score = minimax(b, False)
            b[i] = " "
            if score > best_score:
                best_score, move = score, i
    b[move] = "O"

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>Unbeatable AI Tic-Tac-Toe by Keshav Thathai</title>
<style>
  * { box-sizing: border-box; user-select: none; }
  body {
    margin: 0; height: 100dvh; background: #0b0d1a; color: #fff;
    font-family: Arial, sans-serif; display: flex; flex-direction: column;
    align-items: center; justify-content: center; gap: 20px;
  }
  h2 { color: #00f3ff; margin: 0; font-size: 28px; }
  .status { font-size: 20px; font-weight: bold; color: #cbd5e1; }
  .grid { display: grid; grid-template-columns: repeat(3, min(28vw, 120px)); gap: 10px; }
  a.cell {
    width: min(28vw, 120px); height: min(28vw, 120px);
    background: #161930; border: 2px solid #23284a; border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    font-size: 46px; font-weight: bold; text-decoration: none;
  }
  .X { color: #00f3ff; }
  .O { color: #ff0055; }
  a.reset {
    padding: 13px 32px; background: #00f3ff; color: #0b0d1a;
    font-weight: bold; border-radius: 25px; text-decoration: none; font-size: 16px;
  }
</style>
</head>
<body>
  <h2>🤖 Unbeatable AI by Keshav Thathai</h2>
  <div class="status">{{ status }}</div>
  <div class="grid">
    {% for i in range(9) %}
      <a href="/move/{{ i }}" class="cell {{ board[i] }}">{{ board[i] }}</a>
    {% endfor %}
  </div>
  <a href="/reset" class="reset">🔄 Play Again</a>
</body>
</html>
"""

@app.route("/")
def home():
    if "board" not in session:
        session["board"] = [" " for _ in range(9)]
        session["status"] = "Your Turn (X)"
        session["active"] = True
    return render_template_string(HTML, board=session["board"], status=session["status"])

@app.route("/move/<int:i>")
def move(i):
    board = session.get("board", [" " for _ in range(9)])
    active = session.get("active", True)

    if active and 0 <= i < 9 and board[i] == " ":
        board[i] = "X"
        if check_winner(board, "X"):
            session["status"] = "🎉 You Won!"
            session["active"] = False
        elif " " not in board:
            session["status"] = "🤝 Match Draw!"
            session["active"] = False
        else:
            ai_move(board)
            if check_winner(board, "O"):
                session["status"] = "🤖 AI Won!"
                session["active"] = False
            elif " " not in board:
                session["status"] = "🤝 Match Draw!"
                session["active"] = False
        session["board"] = board

    return redirect(url_for("home"))

@app.route("/reset")
def reset():
    session["board"] = [" " for _ in range(9)]
    session["status"] = "Your Turn (X)"
    session["active"] = True
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

