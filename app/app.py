from flask import Flask
import time
import random

app = Flask(__name__)

# Basic endpoint
@app.route("/")
def home():
    return "AI Powered Auto Scaling System Running!"

# Health check endpoint
@app.route("/health")
def health():
    return {
        "status": "healthy"
    }

# Heavy workload endpoint
@app.route("/heavy")
def heavy():
    # Artificial delay to simulate heavy processing
    time.sleep(2)

    # CPU intensive task
    total = 0
    for i in range(1000000):
        total += i * random.randint(1, 10)

    return {
        "message": "Heavy request processed",
        "result": total
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)