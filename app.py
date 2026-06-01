from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load("models/ids_model.pkl")

history = []

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = ""

    if request.method == "POST":

        duration = int(request.form["duration"])
        protocol = int(request.form["protocol"])
        src_bytes = int(request.form["src_bytes"])
        failed_login = int(request.form["failed_login"])

        data = [[
            duration,
            protocol,
            src_bytes,
            failed_login
        ]]

        result = model.predict(data)

        if result[0] == 0:
            prediction = "🚨 Attack Detected"
        else:
            prediction = "✅ Normal Traffic"

        history.append({
            "duration": duration,
            "protocol": "TCP" if protocol == 0 else "UDP",
            "result": prediction
        })

    attacks = len(
        [x for x in history
         if "Attack" in x["result"]]
    )

    normal = len(
        [x for x in history
         if "Normal" in x["result"]]
    )

    return render_template(
        "index.html",
        prediction=prediction,
        history=history,
        total=len(history),
        attacks=attacks,
        normal=normal
    )
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)