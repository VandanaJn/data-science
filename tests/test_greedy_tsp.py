import pytest
import scripts.greedy_tsp as greedy_tsp
from scripts.greedy_tsp import (
    get_coord,
    get_all_coords,
    distance_in_miles,
    build_cities_routes,
    visit_next,
    find_shortest_route,
)

class DummyGeolocator:
    def geocode(self, city):
        coords = {
            "A": type("Loc", (), {"latitude": 0, "longitude": 0}),
            "B": type("Loc", (), {"latitude": 0, "longitude": 1}),
            "C": type("Loc", (), {"latitude": 1, "longitude": 0}),
        }
        return coords.get(city, None)

def test_get_coord(monkeypatch):
    monkeypatch.setattr(greedy_tsp, "geolocator", DummyGeolocator())
    assert get_coord("A") == (0, 0)
    assert get_coord("B") == (0, 1)
    with pytest.raises(ValueError):
        get_coord("Unknown")

def test_get_all_coords(monkeypatch):
    monkeypatch.setattr(greedy_tsp, "geolocator", DummyGeolocator())
    cities = ["A", "B"]
    coords = get_all_coords(cities)
    assert coords == {"A": (0, 0), "B": (0, 1)}

def test_distance_in_miles():
    coords = {"A": (0, 0), "B": (0, 1)}
    dist = distance_in_miles("A", "B", coords)
    assert dist > 0

def test_build_cities_routes(capsys):
    coords = {"A": (0, 0), "B": (0, 1)}
    cities = ["A", "B"]
    routes = build_cities_routes(cities, coords)
    assert "A" in routes and "B" in routes["A"]
    out = capsys.readouterr().out
    assert "Distance from A to B" in out

def test_visit_next():
    routes = {
        "A": {"B": 1, "C": 2},
        "B": {"A": 1, "C": 1.5},
        "C": {"A": 2, "B": 1.5},
    }
    visited = [("A", 0)]
    next_city = visit_next("A", visited, routes)
    assert next_city == "B"
    assert visited[-1][0] == "B"

def test_find_shortest_route(monkeypatch):
    monkeypatch.setattr(greedy_tsp, "get_all_coords", lambda cities: {
        "A": (0, 0),
        "B": (0, 1),
        "C": (1, 0),
    })
    monkeypatch.setattr(greedy_tsp, "build_cities_routes", lambda cities, coords: {
        "A": {"B": 1, "C": 2},
        "B": {"A": 1, "C": 1.5},
        "C": {"A": 2, "B": 1.5},
    })
    monkeypatch.setattr(greedy_tsp.random, "choice", lambda cities: cities[0])
    route, dist = find_shortest_route(["A", "B", "C"], iterations=2)
    assert isinstance(route, list)
    assert dist > 0