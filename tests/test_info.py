from app.core import create_app


def test_info_endpoint():
    app = create_app()
    client = app.test_client()

    response = client.get("/api/info")
    data = response.get_json()

    assert response.status_code == 200
    assert data["app"] == "DevOps Market"
    assert data["version"] == "1.0.0"
    assert "commit" in data