"""DTOs and schemas for data"""
from typing import Optional

from pydantic import BaseModel


class SensorData(BaseModel):
    """Schema for streamed audio telemetry."""
    source: str
    type: Optional[str] = None
    timestamp: Optional[str] = None
    server_timestamp: Optional[str] = None
    client: Optional[str] = None
    volume: float
    volumeFiltered: Optional[float] = None
    peakToPeak: float
    min: Optional[float] = None
    max: Optional[float] = None
    avg: Optional[float] = None
    bands: Optional[list[float]] = None
    bandsFiltered: Optional[list[float]] = None
    snrRaw: Optional[float] = None
    snrFiltered: Optional[float] = None
    mse: Optional[float] = None
    psnr: Optional[float] = None
    calibrated: Optional[bool] = None


class HealthResponse(BaseModel):
    """Schema for health check"""
    status: str
    timestamp: str
    active_connections: int
    latest_data_count: int


class LatestDataResponse(BaseModel):
    """Schema for latest data"""
    count: int
    data: list[SensorData]


class StatsResponse(BaseModel):
    """Schema for statistics"""
    total_records: int
    db_size_kb: float
    latest_data_count: int
    active_dashboard_connections: int


class ApiInfoResponse(BaseModel):
    """Schema for API info"""
    message: str
    websocket: str
    dashboard: str
    status: str
