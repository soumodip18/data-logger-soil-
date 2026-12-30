"""Starter ML pipeline: anomaly detection (Isolation Forest) and trend forecasting."""
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.linear_model import LinearRegression


def flag_anomalies(df: pd.DataFrame, feature_cols: list[str], contamination: float = 0.05) -> pd.DataFrame:
    model = IsolationForest(contamination=contamination, random_state=42)
    out = df.copy()
    preds = model.fit_predict(out[feature_cols].fillna(out[feature_cols].median()))
    out["is_anomaly"] = preds == -1
    return out


def forecast_linear_trend(df: pd.DataFrame, target_col: str, horizon_days: int = 365) -> pd.DataFrame:
    clean = df[["day_index", target_col]].dropna()
    model = LinearRegression()
    model.fit(clean[["day_index"]], clean[target_col])
    last_day = int(clean["day_index"].max())
    future_days = np.arange(last_day + 1, last_day + horizon_days + 1).reshape(-1, 1)
    return pd.DataFrame({"day_index": future_days.ravel(), f"{target_col}_pred": model.predict(future_days)})
