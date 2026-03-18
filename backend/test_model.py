import joblib
import pandas as pd
from sklearn.metrics import accuracy_score


def test_model_accuracy():
    model = joblib.load("modelo.pkl")
    columns = joblib.load("columns.pkl")

    # entrada simulando frontend
    input_data = {
        "capital_social": 5000000,
        "idade_empresa": 20,
        "porte_empresa": "GRANDE",
        "cnae_setor": "BANCOS",
        "estado": "SP"
    }

    df = pd.DataFrame([input_data])

    # aplicar mesmo preprocessing
    df = pd.get_dummies(df)
    df = df.reindex(columns=columns, fill_value=0)

    y_pred = model.predict(df)

    # esperado
    y_true = [1]

    assert accuracy_score(y_true, y_pred) >= 0.7