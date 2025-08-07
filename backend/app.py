from flask import Flask, render_template, request, jsonify
import pandas as pd
from utils import calculate_ndvi, classify_ndvi

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    df = pd.DataFrame(data)
    result = calculate_ndvi(df)
    geojson = classify_ndvi(result)  # return GeoJSON
    return jsonify(geojson)

if __name__ == '__main__':
    app.run(debug=True)