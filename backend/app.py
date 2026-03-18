from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load("modelo.pkl")
columns = joblib.load("columns.pkl")


class PredictionInput(BaseModel):
    capital_social: float
    idade_empresa: int
    porte_empresa: str
    cnae_setor: str
    estado: str


@app.post("/predict")
def predict(data: PredictionInput):
    try:
        input_dict = {
            "capital_social": data.capital_social,
            "idade_empresa": data.idade_empresa,
            "porte_empresa": data.porte_empresa,
            "cnae_setor": data.cnae_setor,
            "estado": data.estado
        }

        df = pd.DataFrame([input_dict])
        df = pd.get_dummies(df)
        df = df.reindex(columns=columns, fill_value=0)

        prediction = model.predict(df)[0]

        # 🔥 score simples
        score = int(model.predict_proba(df)[0][1] * 100) if hasattr(model, "predict_proba") else int(prediction * 100)

        return {
            "prediction": int(prediction),
            "score": score
        }

    except Exception as e:
        return {"error": str(e)}