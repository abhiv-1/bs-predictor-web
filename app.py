from flask import Flask, request, render_template
import os

app = Flask(__name__)

def predict_next(trend):
    # Simple pattern prediction: count B and S, choose the one that's less frequent
    count_b = trend.upper().count('B')
    count_s = trend.upper().count('S')
    return 'Next: B' if count_b < count_s else 'Next: S'

def betting_plan():
    return ["Bet ₹10", "If lose, Bet ₹20", "If lose, Bet ₹40", "If lose, Bet ₹80", "Stop if Win"]

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = ''
    bet_plan = []
    trend = ''
    if request.method == 'POST':
        trend = request.form['trend']
        prediction = predict_next(trend)
        bet_plan = betting_plan()
    return render_template('index.html', prediction=prediction, trend=trend, bet_plan=bet_plan)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Default to 5000 for local
    app.run(host="0.0.0.0", port=port)
