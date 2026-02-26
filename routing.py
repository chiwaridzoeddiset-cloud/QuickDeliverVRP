import math
from geopy.distance import geodesic
from data import locations, parcel_volume

FUEL_PRICE = 1.45  # USD per litre
VEHICLE_KM_PER_L = 9


def distance(a, b):
    return geodesic(a, b).km


def fuel_cost(km):
    litres = km / VEHICLE_KM_PER_L
    return litres * FUEL_PRICE


# Simple traffic factor (simulated)
def traffic_factor(hour):
    if 7 <= hour <= 9 or 16 <= hour <= 18:
        return 1.4
    return 1.0


# Simple greedy VRP
def optimize_route(vehicle_capacity=120, hour=10):
    remaining = list(locations.keys())
    route = []
    load = 0
    total_km = 0
    current = list(locations.values())[0]

    while remaining:
        best = None
        best_dist = 99999

        for loc in remaining:
            if load + parcel_volume[loc] > vehicle_capacity:
                continue

            d = distance(current, locations[loc])
            if d < best_dist:
                best = loc
                best_dist = d

        if best is None:
            break

        route.append(best)
        load += parcel_volume[best]
        total_km += best_dist * traffic_factor(hour)
        current = locations[best]
        remaining.remove(best)

    return route, round(total_km, 2), round(fuel_cost(total_km), 2)