from flask import Flask, render_template, request, redirect, url_for, session
from puzzles import PUZZLES

app = Flask(__name__)
app.secret_key = "dev-secret-change-later"  # needed for session

def get_puzzle(level_id: int):
    return next((p for p in PUZZLES if p["id"] == level_id), None)

@app.route("/")
def index():
    session.setdefault("level", 1)
    session.setdefault("attempts", 0)
    puzzles_dict = {p["id"]: p for p in PUZZLES}
    return render_template("index.html", puzzles=puzzles_dict)

@app.route("/start")
def start():
    session["level"] = 1
    session["attempts"] = 0
    return redirect(url_for("level", level_id=1))

@app.route("/level/<int:level_id>", methods=["GET", "POST"])
def level(level_id):
    print(level_id)
    puzzle = get_puzzle(level_id)
    if not puzzle:
        return redirect(url_for("win"))

    # block skipping ahead
    # print( session.get("level", 1), level_id)
    # if session.get("level", 1) != level_id:
    #   return redirect(url_for("level", level_id=session.get("level", 1)))


    error = None
    hint = None

    if request.method == "POST":
        session["attempts"] = session.get("attempts", 0) + 1
        user_answer = request.form.get("answer", "").strip().upper()

        if user_answer == puzzle["answer"].upper():
            next_level = level_id + 1
            session["level"] = next_level
            # if next puzzle doesn't exist => win
            if not get_puzzle(next_level):
                return redirect(url_for("win"))
            return redirect(url_for("level", level_id=next_level))
        else:
            error = "Not quite. Try again."
            hint = puzzle["hint"]

    return render_template("level.html", puzzle=puzzle, error=error, hint=hint, attempts=session.get("attempts", 0))

@app.route("/win")
def win():
    return render_template("win.html", attempts=session.get("attempts", 0))

if __name__ == "__main__":
    app.run(debug=True)
