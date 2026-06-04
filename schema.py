from pydantic import BaseModel, Field
from typing import Optional

class SensorData(BaseModel):
    device_id: str = Field(..., min_length=3)
    temperature: float
    humidity: float
    status: Optional[str] = "active"