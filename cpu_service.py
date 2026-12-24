from flask import Flask, request, jsonify
import time
import math

app = Flask(__name__)

def burn_cpu(duration_ms: int):
    end_time = time.time() + duration_ms / 1000.0
    x = 0.0
    while time.time() < end_time:
        x += math.sqrt(12345.6789) * math.sin(time.time())
    return x

@app.route("/work")
def work():
    ms = int(request.args.get("ms", "500"))
    burn_cpu(ms)
    return jsonify({"service": "cpu", "duration_ms": ms})

@app.route("/")
def root():
    return "CPU service is alive\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)