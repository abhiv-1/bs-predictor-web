from flask import Flask, render_template, request

app = Flask(__name__)

def predict_next(trend):
    if len(trend) < 3:
        return "🔮 Prediction: Not enough data"

    b_count = trend.count("B")
    s_count = trend.count("S")

    if trend[-3:] == "BBB":
        return "🔮 Prediction: Small (S)"
    elif trend[-3:] == "SSS":
        return "🔮 Prediction: Big (B)"
    elif trend[-1] == "B" and trend[-2] == "S":
        return "🔮 Prediction: Big (B)"
    elif trend[-1] == "S" and trend[-2] == "B":
        return "🔮 Prediction: Small (S)"
    elif b_count > s_count:
        return "🔮 Prediction: Small (S)"
    elif s_count > b_count:
        return "🔮 Prediction: Big (B)"
    else:
        return "🔮 Prediction: Neutral – Equal B/S"

def get_bet_plan(base_amount=10):
    return [
        f"Step 1 ➜ ₹{base_amount}",
        f"Step 2 ➜ ₹{base_amount * 2}",
        f"Step 3 ➜ ₹{base_amount * 4}"
    ]

@app.route("/", methods=["GET", "POST"])
def home():
    trend = ""
    prediction = ""
    bet_plan = []

    if request.method == "POST":
        trend = request.form.get("trend", "").upper()
        trend = ''.join([ch for ch in trend if ch in "BS"])
        prediction = predict_next(trend)
        bet_plan = get_bet_plan()

    return render_template("index.html", trend=trend, prediction=prediction, bet_plan=bet_plan)

if __name__ == "__main__":
    app.run(debug=True)

import os
port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)
