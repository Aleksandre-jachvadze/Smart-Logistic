function updateVehicles() {
    fetch('/history')
    .then(resp => resp.json())
    .then(routes => {
        var mapData = [];
        routes.forEach(route => {
            mapData.push({
                x: [0,1,2,1],  // Node coordinates DB
                y: [0,1,0,2],
                text: route.path,
                mode: 'lines+markers+text',
                type: 'scatter'
            });
        });
        Plotly.react('map', mapData);
    });
}

function updateKPI() {
    fetch('/history')
    .then(resp => resp.json())
    .then(routes => {
        var total = routes.length;
        var success = routes.filter(r => r.eta > 0).length;
        var avgFuel = routes.reduce((a,b)=>a+b.fuel_cost,0)/total;
        var avgETA = routes.reduce((a,b)=>a+b.eta,0)/total;

        document.getElementById("delivery-rate").innerText = "Delivery Success Rate: " + ((success/total)*100).toFixed(1) + "%";
        document.getElementById("avg-fuel").innerText = "Average Fuel Cost: $" + avgFuel.toFixed(2);
        document.getElementById("avg-eta").innerText = "Average ETA: " + avgETA.toFixed(1) + " min";
    });
}

setInterval(updateVehicles, 3000);  // 
setInterval(updateKPI, 5000);      // KPI 
