from fastapi.testclient import TestClient
from main import app  # Assurez-vous que main.py contient l'objet FastAPI nommé "app"

client = TestClient(app)

def test_root():
    """
    Test que la route "/" répond avec HTTP 200
    """
    response = client.get("/")
    assert response.status_code == 200
    # Optionnel : vérifier le contenu
    assert "message" in response.json()

def test_docs():
    """
    Test que la documentation Swagger (/docs) est accessible
    """
    response = client.get("/docs")
    assert response.status_code == 200
    assert "<title>FastAPI</title>" in response.text or response.text != ""

def test_redoc():
    """
    Test que la documentation Redoc (/redoc) est accessible
    """
    response = client.get("/redoc")
    assert response.status_code == 200
    assert "ReDoc" in response.text or response.text != ""

def test_health():
    """
    Test d'une route /health si elle existe
    """
    response = client.get("/health")
    if response.status_code == 200:
        assert response.json() == {"status": "ok"}
    else:
        # Si /health n'existe pas, on ignore
        assert response.status_code in [404]
