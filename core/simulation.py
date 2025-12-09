import time
from core.network import LogisticsNetwork
from core.traffic import get_traffic_multiplier
from core.weather import weather_eta_multiplier

class Simulator:
    def __init__(self, network):
        self.network = network
        self.active_vehicles = []

    def assign_vehicle(self, vehicle, start, end, stops=[], weather="clear"):
        path, distance, eta, fuel_cost = self.network.get_route(
            start, end, vehicle=vehicle, stops=stops, weather=weather
        )
        self.active_vehicles.append({
            "vehicle": vehicle,
            "path": path,
            "distance": distance,
            "eta": eta,
            "fuel_cost": fuel_cost,
            "current_index": 0
        })
        return path, distance, eta, fuel_cost

    def step(self):
        """გამოძახება simulation tick-ისთვის"""
        for v in self.active_vehicles:
            if v["current_index"] < len(v["path"])-1:
                v["current_index"] += 1
                v["vehicle"].current_location = v["path"][v["current_index"]]
            else:
                v["vehicle"].status = "delivered"
