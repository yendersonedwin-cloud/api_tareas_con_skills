from fastapi.testclient import TestClient
import main

def test_crear_y_listar(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DB", str(tmp_path / "prueba.db"))
    main.crear_tabla()
    cliente = TestClient(main.app)

    respuesta = cliente.post("/tareas", json={"titulo": "Estudiar"})
    assert respuesta.status_code == 200

    tareas = cliente.get("/tareas").json()
    assert len(tareas) == 1
    assert tareas[0]["titulo"] == "Estudiar"