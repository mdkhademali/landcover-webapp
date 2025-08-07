function analyze() {
    fetch('/analyze', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify([
            {"lat": 23.7, "lon": 90.4, "NIR": 0.6, "RED": 0.3},
            {"lat": 23.8, "lon": 90.3, "NIR": 0.4, "RED": 0.2},
        ])
    })
    .then(res => res.json())
    .then(data => {
        let map = L.map('map').setView([23.7, 90.4], 10);
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);
        L.geoJSON(data, {
            pointToLayer: (feature, latlng) => {
                let color = feature.properties.class === 'High' ? 'green' :
                            feature.properties.class === 'Moderate' ? 'orange' : 'red';
                return L.circleMarker(latlng, { radius: 8, color });
            }
        }).addTo(map);
    });
}