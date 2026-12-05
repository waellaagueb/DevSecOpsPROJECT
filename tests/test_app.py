from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_index():
    r = client().get("/")
    assert r.status_code == 200
    assert "pycyber" in r.get_data(as_text=True)


def test_health():
    r = client().get("/health")
    assert r.get_json() == {"status": "UP"}


def test_add_ok():
    r = client().get("/api/add?a=2&b=3")
    assert r.get_json() == {"result": 5}


def test_add_invalid():
    r = client().get("/api/add?a=x&b=3")
    assert r.status_code == 400


def test_metrics_exposed():
    r = client().get("/metrics")
    assert r.status_code == 200
    assert "flask_http_request_total" in r.get_data(as_text=True) or "app_info" in r.get_data(as_text=True)
