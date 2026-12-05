from flask import Flask, jsonify, request
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# Expose automatiquement /metrics (format Prometheus)
metrics = PrometheusMetrics(app)
metrics.info("app_info", "Informations sur l'application", version="1.0.0")


@app.route("/")
def index():
    return "Bonjour depuis pycyber Flask !"


@app.route("/health")
def health():
    return jsonify(status="UP")


@app.route("/api/add")
def add():
    try:
        a = int(request.args.get("a", ""))
        b = int(request.args.get("b", ""))
    except ValueError:
        return jsonify(error="a et b doivent etre des entiers"), 400
    return jsonify(result=a + b)


if __name__ == "__main__":
    app.run(port=8080)
