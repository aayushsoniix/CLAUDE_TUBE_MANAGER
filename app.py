

from flask import Flask, jsonify, request
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>CLAUDE TUBE MANAGER</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                background: #0b1020;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 35px 15px;
            }
            .card {
                background: #18223a;
                padding: 25px;
                border-radius: 15px;
                max-width: 450px;
                margin: auto;
            }
            h1 { color: #ff7777; }
            input, button {
                padding: 12px;
                margin: 8px;
                border-radius: 8px;
                border: none;
                width: 90%;
            }
            button {
                background: #ff6464;
                color: white;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>▶ CLAUDE TUBE MANAGER</h1>
            <p>Backend is online!</p>
            <input id="topic" placeholder="Enter video topic">
            <button onclick="generate()">Generate content plan</button>
            <pre id="result"></pre>
        </div>
        <script>
        async function generate() {
            const topic = document.getElementById("topic").value;
            const response = await fetch("/generate", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({topic})
            });
            const data = await response.json();
            document.getElementById("result").textContent =
                JSON.stringify(data, null, 2);
        }
        </script>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "online",
        "project": "CLAUDE TUBE MANAGER"
    })

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}
    topic = data.get("topic", "").strip()

    if not topic:
        return jsonify({"error": "Enter a video topic"}), 400

    return jsonify({
        "topic": topic,
        "status": "received",
        "message": "Backend working. Claude API integration pending."
    })

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
