from fastapi import FastAPI
from schema.user_input import IrisFeatures
import joblib
import numpy as np
from functools import lru_cache

# creating instance of FastAPI
app = FastAPI()

# Lazy loading of the model
@lru_cache()
def get_model():
    return joblib.load('model/iris_model.pkl')

MODEL_VERSION = "1.0.0"


@app.post("/predict")
def predict(iris: IrisFeatures):
    model = get_model()  # Get the model only when needed
    data = np.array([[iris.sepal_length, iris.sepal_width, iris.petal_length, iris.petal_width]])
    try:
        prediction = model.predict(data)
        species_map = {0: 'Iris-setosa', 1: 'Iris-versicolor', 2: 'Iris-virginica'}
        return {"prediction": species_map[int(prediction[0])]}
    except Exception as e:
        return {"prediction": "failed"}

@app.get("/health")
def health():
    return {"status": "OK", "version": MODEL_VERSION}

@app.get("/")
def read_root():
    return {"message": "Welcome to the Iris Species classifier API!"}