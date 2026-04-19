from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    """Verify that the health check endpoint is operational."""
    response = client.get("/")
    assert response.status_code == 200
    assert "operational" in response.json()["message"].lower()

def test_get_pois_schema():
    """Strictly verify the data structure and types of the POI list."""
    response = client.get("/api/pois")
    assert response.status_code == 200
    data = response.json()
    
    assert isinstance(data, list), "API should return a list"
    assert len(data) == 3, "Mock data should contain exactly 3 POIs"
    
    for poi in data:
        assert all(key in poi for key in ["id", "name", "type", "wait_time_mins", "status"]), \
            f"POI {poi.get('id')} is missing required fields"
        assert isinstance(poi["wait_time_mins"], int), f"Wait time for {poi['name']} must be an integer"
        assert poi["status"] in ["clear", "busy", "crowded"], f"Invalid status for {poi['name']}"

def test_restroom_data():
    """Verify specific data for the North Restrooms POI."""
    response = client.get("/api/pois")
    pois = response.json()
    restroom = next(p for p in pois if p["id"] == "rt-north-1")
    assert restroom["name"] == "North Restrooms"
    assert restroom["wait_time_mins"] == 12

def test_exit_recommendation():
    """Verify that exit POIs contain valid recommendations."""
    response = client.get("/api/pois")
    pois = response.json()
    exit_poi = next(p for p in pois if p["type"] == "exit")
    assert "recommendation" in exit_poi
    assert "East Gate" in exit_poi["recommendation"]
