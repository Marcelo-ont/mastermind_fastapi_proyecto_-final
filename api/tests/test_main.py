from fastapi.testclient import TestClient
from api import app

# CLiente que utiliza la app principal
client = TestClient(app)


def test_read_portatil():
    response = client.get("/precio_max?precio_max=200")
    assert response.status_code == 200

def test_read_idportatil_no_encontrado():
    response = client.get("/portatiles/5748237857")
    assert response.status_code == 404
    assert response.json() == {'error': 'Portatil 5748237857 no encontrado'}

def test_create_portatil():
    response = client.post(
        "/portatiles/",
        headers={"Content-Type": "application/json"},
        json={
            "modelo": "Prueba modelo",
            "precio": 300,
            "os": "windows",
            "marca": "asus",
            "pantallatactil": True
        }
    )
    assert response.status_code == 200

def test_delete_portatil():
    response = client.delete("/portatiles/1003")
    assert response.status_code == 200
