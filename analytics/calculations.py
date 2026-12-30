"""Core soil calculations for 10-year polygon monitoring."""
import numpy as np


def soc_stock_t_c_ha(soc_pct: float, bd_g_cm3: float, depth_cm: float, cf_pct: float = 0.0) -> float:
    return soc_pct * bd_g_cm3 * depth_cm * (1.0 - cf_pct / 100.0)


def co2e_t_ha(soc_stock: float) -> float:
    return soc_stock * 3.67


def baseline_delta(v_t: float, v_0: float) -> tuple[float, float | None]:
    delta = v_t - v_0
    pct_delta = (delta / v_0) * 100.0 if v_0 != 0 else None
    return delta, pct_delta


def ols_annualized_rate(days: list[float], values: list[float]) -> float:
    t = np.asarray(days, dtype=float)
    v = np.asarray(values, dtype=float)
    t_mean, v_mean = t.mean(), v.mean()
    denom = np.sum((t - t_mean) ** 2)
    slope = np.sum((t - t_mean) * (v - v_mean)) / denom if denom != 0 else 0.0
    return float(slope * 365.25)


def npk_net_balance(inputs: float, crop_uptake: float, losses: float) -> float:
    return inputs - (crop_uptake + losses)


def simple_moving_average(values: list[float], window: int) -> list[float]:
    arr = np.asarray(values, dtype=float)
    if len(arr) < window:
        return []
    return np.convolve(arr, np.ones(window) / window, mode="valid").tolist()


def calibrate_sensor(v_raw: float, a: float = 1.0, b: float = 0.0) -> float:
    return a * v_raw + b
