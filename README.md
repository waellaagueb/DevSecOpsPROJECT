# pycyber

Petite app Flask pour les TP DevSecOps (Git, Docker, CI/CD, Gitleaks, Trivy, SonarCloud, Prometheus, Grafana).

## Lancer en local
    python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
    pip install -r requirements-dev.txt
    pytest --cov=app
    python app.py            # http://localhost:8080  |  /health  |  /api/add?a=2&b=3  |  /metrics

## Docker
    docker build -t <user>/pycyber:latest .
    docker run -p 8080:8080 <user>/pycyber:latest

## Monitoring
    cd monitoring && docker compose up -d     # Prometheus :9090, Grafana :3000 (admin/admin)
