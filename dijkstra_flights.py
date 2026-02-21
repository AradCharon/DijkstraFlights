import math

cities = {
    "Tehran": (35.6892, 51.3890), "London": (51.5074, -0.1278), "Paris": (48.8566, 2.3522),
    "Dubai": (25.2048, 55.2708), "New York": (40.7128, -74.0060), "Berlin": (52.5200, 13.4050),
    "Tokyo": (35.6762, 139.6503), "Beijing": (39.9042, 116.4074), "Seoul": (37.5665, 126.9780),
    "Bangkok": (13.7563, 100.5018), "Singapore": (1.3521, 103.8198), "Mumbai": (19.0760, 72.8777),
    "Rome": (41.9028, 12.4964), "Madrid": (40.4168, -3.7038), "Moscow": (55.7558, 37.6173),
    "Amsterdam": (52.3702, 4.8952), "Vienna": (48.2082, 16.3738), "Sydney": (-33.8688, 151.2093),
    "Cairo": (30.0444, 31.2357), "Cape Town": (-33.9249, 18.4241), "Istanbul": (41.0082, 28.9784),
    "Delhi": (28.6139, 77.2090), "Hong Kong": (22.3193, 114.1694), "Athens": (37.9838, 23.7275),
    "Stockholm": (59.3293, 18.0686), "Dublin": (53.3498, -6.2603), "Lisbon": (38.7223, -9.1393)
}

def haversine(coord1, coord2):
    R = 6371
    lat1, lon1 = coord1
    lat2, lon2 = coord2
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*(math.sin(dlambda/2)**2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

distances = {}
for city1 in cities:
    distances[city1] = {}
    for city2 in cities:
        if city1 == city2:
            distances[city1][city2] = 0
        else:
            distances[city1][city2] = round(haversine(cities[city1], cities[city2]), 1)

print("\n" + "="*50)
print("🌍 AVAILABLE CITIES".center(50))
print("="*50)

city_list = sorted(list(cities.keys()))
for i in range(0, len(city_list), 4):
    row = city_list[i:i+4]
    print("  ".join(f"{city:<15}" for city in row))

print("="*50 + "\n")

start = input("✈️  Start city: ")
end = input("📍 Destination city: ")

unvisited = list(cities.keys())
shortest = {}
previous = {}
for city in cities:
    shortest[city] = float('inf')
    previous[city] = None
shortest[start] = 0

while unvisited:
    current = unvisited[0]
    for city in unvisited:
        if shortest[city] < shortest[current]:
            current = city
    unvisited.remove(current)
    if current == end:
        break
    for neighbor in cities:
        if neighbor in unvisited:
            alt = shortest[current] + distances[current][neighbor]
            if alt < shortest[neighbor]:
                shortest[neighbor] = alt
                previous[neighbor] = current

path = []
current = end
while current:
    path.insert(0, current)
    current = previous[current]

if shortest[end] < float('inf'):
    print("\n" + "="*50)
    print("✅ SHORTEST PATH FOUND".center(50))
    print("="*50)
    print(f"   {start} → {end}")
    print("-"*50)
    print("   📌 Route:", " → ".join(path))
    print(f"   📏 Distance: {round(shortest[end], 1):,} km")
    print("="*50 + "\n")
else:
    print("\n❌ No path found ✈\n")