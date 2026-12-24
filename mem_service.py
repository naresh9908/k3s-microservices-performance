from flask import Flask, request, jsonify
import time

app = Flask(__name__)

allocations = []

@app.route("/alloc")
def alloc():
    mb = int(request.args.get("mb", "50"))
    lifetime = int(request.args.get("seconds", "30"))

    size = mb * 1024 * 1024
    block = bytearray(size)
    allocations.append((time.time() + lifetime, block))

    now = time.time()
    alive = []
    for expires, data in allocations:
        if expires > now:
            alive.append((expires, data))
    allocations.clear()
    allocations.extend(alive)

    return jsonify({"service": "memory", "allocated_mb": mb, "lifetime_seconds": lifetime})

@app.route("/")
def root():
    return "Memory service is alive\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)