from geopy.geocoders import Nominatim
from geopy.distance import geodesic
import random

# Create a geolocator object for city name to coordinates conversion
geolocator = Nominatim(user_agent="city_locator", timeout=10)


def get_coord(city: str):
    """
    Get latitude and longitude for a given city name.
    Raises ValueError if city cannot be geocoded.
    """
    location = geolocator.geocode(city)
    if location is None:
        raise ValueError(f"Could not geocode city: {city}")
    return (location.latitude, location.longitude)


def get_all_coords(cities):
    """
    Returns a dictionary mapping each city to its (latitude, longitude).
    """
    coords = {}
    for city in cities:
        coords[city] = get_coord(city)
    return coords


def distance_in_miles(city1: str, city2: str, cities_coords):
    """
    Calculate the geodesic distance in miles between two cities using cached coordinates.
    """
    return geodesic(cities_coords[city1], cities_coords[city2]).miles


def build_cities_routes(cities, cities_coords):
    """
    Build a dictionary of distances between all pairs of cities using cached coordinates.
    Prints the distance between each pair.
    """
    cities_routes = {c: {} for c in cities}
    for c1 in cities:
        for c2 in cities:
            if c1 == c2 or c2 in cities_routes[c1]:
                continue
            dist = distance_in_miles(c1, c2, cities_coords)
            print(f"Distance from {c1} to {c2}: {dist:.2f} miles")
            cities_routes[c1][c2] = dist
            cities_routes[c2][c1] = dist
    return cities_routes


def visit_next(current, visited, cities_routes):
    """
    Select the next unvisited city with the shortest distance from the current city.
    Updates the visited list and returns the next city.
    Returns None if all cities are visited.
    """
    visited_cities = {city for city, _ in visited}
    unvisited = {
        city: dist
        for city, dist in cities_routes[current].items()
        if city not in visited_cities
    }
    if not unvisited:
        return None
    minimum = min(unvisited, key=unvisited.get)
    visited.append((minimum, unvisited[minimum]))
    return minimum


def find_shortest_route(cities, iterations=10):
    """
    Attempt to find the shortest route visiting all cities using a greedy approach.
    Runs multiple iterations starting from random cities.
    Returns the shortest route and its total distance.
    """
    shortest_dist = float("inf")
    shortest_route = None
    cities_coords = get_all_coords(cities)
    cities_routes = build_cities_routes(cities, cities_coords)

    for _ in range(iterations):
        current_city = random.choice(cities)
        visited = [(current_city, 0)]
        while True:
            next_city = visit_next(current_city, visited, cities_routes)
            if next_city is not None:
                current_city = next_city
            else:
                break
        # Return to the starting city to complete the cycle
        visited.append((visited[0][0], cities_routes[current_city][visited[0][0]]))
        print("Visit order:", visited)
        distance = sum(dist for _, dist in visited)
        print("Total distance:", distance)
        if shortest_dist > distance:
            shortest_dist = distance
            shortest_route = visited
    return shortest_route, shortest_dist


# List of cities to visit
cities_to_visit = [
    "Fairfax VA",
    "New York",
    "Clifton VA USA",
    "Ashburn VA USA",
    "Boston, MA",
    "Richmond, VA",
]

# Find and print the shortest route and its total distance
best_route, best_dist = find_shortest_route(cities_to_visit, iterations=4)
print("\nShortest Visit Order:")
for i in range(1, len(best_route)):
    from_city = best_route[i - 1][0]
    to_city, route_dist = best_route[i]
    print(f"{from_city} → {to_city} = {route_dist:.2f} miles")
print(f"\nShortest Total Distance: {best_dist:.2f} miles")
