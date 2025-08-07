def calculate_ndvi(df):
    df['NDVI'] = (df['NIR'] - df['RED']) / (df['NIR'] + df['RED'] + 1e-10)
    return df

def classify_ndvi(df):
    features = []
    for _, row in df.iterrows():
        ndvi = row['NDVI']
        if ndvi < 0.2:
            cls = 'Low'
        elif ndvi < 0.5:
            cls = 'Moderate'
        else:
            cls = 'High'
        features.append({
            "type": "Feature",
            "properties": {"ndvi": ndvi, "class": cls},
            "geometry": {
                "type": "Point",
                "coordinates": [row["lon"], row["lat"]]
            }
        })
    return {"type": "FeatureCollection", "features": features}