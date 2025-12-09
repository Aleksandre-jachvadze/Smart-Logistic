from flask import Flask, render_template, request, jsonify
from core.network import LogisticsNetwork
from models.vehicle import Vehicle
from utils.db_utils import save_route, get_route_history

app = Flask(__name__)
network = LogisticsNetwork()

vehicles = [
    Vehicle(id=1, type="Van", fuel_consumption=10),
    Vehicle(id=2, type="Truck", fuel_consumption=25)
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/route", methods=["POST"])
def calculate_route():
    data = request.json
    start = data.get("start")
    end = data.get("end")
    multi_stops = data.get("stops", [])
    vehicle_id = data.get("vehicle_id", 1)
    weather = data.get("weather", "clear")

    vehicle = next((v for v in vehicles if v.id == vehicle_id), None)

    path, distance, eta, fuel_cost = network.get_route(
        start, end, vehicle=vehicle, stops=multi_stops, weather=weather
    )

    save_route(path, distance, eta, fuel_cost)

    return jsonify({
        "path": path,
        "distance": distance,
        "eta": eta,
        "fuel_cost": fuel_cost
    })

@app.route("/history")
def history():
    routes = get_route_history()
    return jsonify(routes)

if __name__ == "__main__":
    app.run(debug=True)
