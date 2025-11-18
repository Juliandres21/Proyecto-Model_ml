import joblib
import pandas as pd
import json
import os

class ModeloML:
    def __init__(self):
        base_path = os.path.dirname(os.path.abspath(__file__))

        self.model = joblib.load(os.path.join(base_path, "modelo_rf.pkl"))

        self.scaler = joblib.load(os.path.join(base_path, "scaler.pkl"))

        with open(os.path.join(base_path, "feature_columns.json"), "r") as f:
            self.columns = json.load(f)

    def _preprocesar(self, datos):

        df = pd.DataFrame([datos])
        df = pd.get_dummies(df, drop_first=True)

        for col in self.columns:
            if col not in df.columns:
                df[col] = 0

        df = df[self.columns]
        X = self.scaler.transform(df)

        return X

    def predecir(self, datos):
        X = self._preprocesar(datos)
        pred = self.model.predict(X)[0]
        return pred