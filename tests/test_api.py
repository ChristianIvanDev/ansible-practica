from fastapi.testclient import TestClient

from main import app


def test_salud_devuelve_el_mensaje(monkeypatch):
    monkeypatch.setenv("MENSAJE", "hola")
    respuesta = TestClient(app).get("/salud")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "ok", "mensaje": "hola"}
