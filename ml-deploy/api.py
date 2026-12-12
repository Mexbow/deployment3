from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()
model = joblib.load("model.joblib")

class House(BaseModel):
    area: float
    bedrooms: int
    age: int

@app.get("/")
def home():
    return {"status": "model is ready"}

@app.post("/predict")
def predict(h: House):
    X = pd.DataFrame([h.model_dump()])  # one row, same columns as training
    price = model.predict(X)[0]
    return {"price": round(float(price), 2)}
