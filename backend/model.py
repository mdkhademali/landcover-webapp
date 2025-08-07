def classify_ndvi_value(ndvi):
    if ndvi < 0.2:
        return "Water"
    elif 0.2 <= ndvi < 0.5:
        return "Vegetation"
    else:
        return "Dense Vegetation"

def batch_classify(df):
    classified = []
    for index, row in df.iterrows():
        ndvi = row['NDVI']
        cls = classify_ndvi_value(ndvi)
        classified.append(cls)
    df['Class'] = classified
    return df