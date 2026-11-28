import joblib
import pandas as pd

MODEL_PATH = "models/predict_flag_invoice.pkl"
SCALER_PATH = "models/scaler.pkl"


def load_model(model_path: str = MODEL_PATH):
  with open(model_path, "rb") as f:
    return joblib.load(f)


def load_scaler(scaler_path: str = SCALER_PATH):
  with open(scaler_path, "rb") as f:
    return joblib.load(f)


def predict_invoice_flag(input_data):
  model = load_model()
  scaler = load_scaler()
  input_df = pd.DataFrame(input_data)
  scaled_input = scaler.transform(input_df)
  input_df["Predicted_Flag"] = model.predict(scaled_input).round()
  return input_df