def reconstruct_route(routes_dict):
    # 1. Identify the starting city
    # Create sets of all starting cities (keys) and destination cities (values)
    start_cities = set(routes_dict.keys())
    dest_cities = set(routes_dict.values())
    
    # The starting city is in start_cities but not in dest_cities
    start_city = (start_cities - dest_cities).pop()
    
    # 2. Trace the path
    route = []
    current_city = start_city
    print(f"Starting city: {start_city}")
    
    while current_city in routes_dict:
        route.append(current_city)
        next_city = routes_dict[current_city]
        current_city = next_city
        
    dest_city = current_city
    print(f"Destination city: {dest_city}")
    route.append(current_city) # Append the final destination city
    
    return route

# Example usage:
travel_routes = {
    "London": "New York",
    "New York": "Lima",
    "Lima": "Sao Paulo"
}

full_route = reconstruct_route(travel_routes)
print(full_route)


def destCity(self, paths: List[List[str]]) -> str:
    # Create a set of all starting cities
    start_cities = set(path[0] for path in paths)
    
    # The destination city is the one that is not in the starting cities
    for path in paths:
        if path[1] not in start_cities:
            return path[1]