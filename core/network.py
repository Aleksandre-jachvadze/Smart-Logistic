import networkx as nx
from core.traffic import get_traffic_multiplier
from core.weather import weather_eta_multiplier

class LogisticsNetwork:
    def __init__(self):
        self.graph = nx.DiGraph()
        self.build_graph()

    def build_graph(self):
        self.graph.add_node("Warehouse")
        self.graph.add_node("Hub A")
        self.graph.add_node("Store 1")
        self.graph.add_node("Store 2")

        self.graph.add_edge("Warehouse", "Hub A", distance=10, speed=50, cost=2)
        self.graph.add_edge("Hub A", "Store 1", distance=15, speed=40, cost=3)
        self.graph.add_edge("Hub A", "Store 2", distance=20, speed=60, cost=4)

    def get_route(self, start, end, vehicle=None, stops=[], weather="clear"):
        nodes = [start] + stops + [end]
        full_path = []
        total_distance = 0
        total_cost = 0
        total_time = 0

        for i in range(len(nodes)-1):
            path_segment = nx.dijkstra_path(self.graph, nodes[i], nodes[i+1], weight="distance")
            full_path.extend(path_segment[:-1])
            dist = sum(self.graph[u][v]["distance"] for u, v in zip(path_segment[:-1], path_segment[1:]))
            cost = sum(self.graph[u][v]["cost"] for u, v in zip(path_segment[:-1], path_segment[1:]))
            time = sum(self.graph[u][v]["distance"]/self.graph[u][v]["speed"] for u, v in zip(path_segment[:-1], path_segment[1:]))

            # Apply traffic and weather
            time *= get_traffic_multiplier()
            time *= weather_eta_multiplier(weather)

            total_distance += dist
            total_cost += cost
            total_time += time

        full_path.append(end)
        eta = total_time * 60  # minutes
        if vehicle:
            total_cost = vehicle.calculate_fuel_cost(total_distance, cost_per_km=3)
        return full_path, total_distance, eta, total_cost
