import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import pickle
import pandas as pd
from pydantic import BaseModel

app = FastAPI()
templates = Jinja2Templates(directory="templates")

with open('player_load.pkl', 'rb') as f:
    saved_data = pickle.load(f)
    model = saved_data['model']
    encoders = saved_data['encoders']

# DOSYA OKUMA VE TEMİZLİK
df = pd.read_csv('players.csv', sep=';')
df.columns = df.columns.str.strip()  # Sütun isimlerindeki gizli boşlukları siler

num_cols = ['Age', 'MP', 'Starts', 'CrdR', 'Touches', 'PrgR', 'Min']

# Hata almamak için güvenli min-max hesaplama
min_max = {}
for col in num_cols:
    if col in df.columns:
        min_max[col] = {
            "min": int(df[col].min()),
            "max": int(df[col].max())
        }
    else:
        # Eğer sütun ismi CSV'de farklıysa (Örn: "Yaş") çökmemesi için:
        min_max[col] = {"min": 0, "max": 100}

class VisaFeatures(BaseModel):
    Nation_Grouped: str
    Pos: str
    Comp: str
    Age: int
    Starts: int
    Touches: int
    PrgR: int
    Min: int
    CrdR: int
    MP: int

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    # bounds olarak min_max sözlüğünü gönderiyoruz
    return templates.TemplateResponse("index.html", {
        "request": request,
        "bounds": min_max
    })

@app.post("/predict")
async def predict(features: VisaFeatures):
    input_df = pd.DataFrame([features.model_dump()])
    input_encoded = encoders.transform(input_df)
    prediction = model.predict(input_encoded)
    return {"prediction": int(prediction[0])}