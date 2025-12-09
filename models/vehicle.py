class Vehicle:
    def __init__(self, id, type="Van", fuel_consumption=10):
        self.id = id
        self.type = type
        self.fuel_consumption = fuel_consumption
        self.current_location = None
        self.status = "idle"  # idle, moving, delivered

    def calculate_fuel_cost(self, distance, cost_per_km):
        fuel_used = distance * self.fuel_consumption / 100
        return fuel_used * cost_per_km
