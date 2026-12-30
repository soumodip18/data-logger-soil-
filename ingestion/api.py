"""Minimal FastAPI ingestion service for soil telemetry."""
from datetime import datetime
from typing import Literal, Optional
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Soil Data Logger Ingestion API")


class TelemetryPayload(BaseModel):
    time: datetime
    polygon_id: str
    node_id: Optional[str] = None
    ph: Optional[float] = Field(None, ge=0, le=14)
    ec_ds_m: Optional[float] = Field(None, ge=0)
    moisture_pct: Optional[float] = Field(None, ge=0, le=100)
    temp_c: Optional[float] = Field(None, ge=-40, le=85)
    n_mg_kg: Optional[float] = Field(None, ge=0)
    p_mg_kg: Optional[float] = Field(None, ge=0)
    k_mg_kg: Optional[float] = Field(None, ge=0)
    soc_pct: Optional[float] = Field(None, ge=0, le=100)
    bulk_density_g_cm3: Optional[float] = Field(None, ge=0.1, le=2.65)
    coarse_frag_pct: float = Field(0.0, ge=0, le=100)
    source: Literal["sensor", "lab", "manual"] = "sensor"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/v1/telemetry")
def ingest_telemetry(payload: TelemetryPayload):
    return {"accepted": True, "polygon_id": payload.polygon_id, "time": payload.time.isoformat()}
