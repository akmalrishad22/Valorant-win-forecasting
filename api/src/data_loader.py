import joblib
import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)

def load_model(model_path: str, scaler_path: str):
    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)
    return model, scaler
