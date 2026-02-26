from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional

class AddressBase(BaseModel):
    name: str = Field(..., min_length=1, description="Name of the address")
    latitude: float = Field(..., ge=-90, le=90, description="Latitude coordinate between -90 and 90")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude coordinate between -180 and 180")

class AddressCreate(AddressBase):
    pass

class AddressUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, description="Name of the address")
    latitude: Optional[float] = Field(None, ge=-90, le=90, description="Latitude coordinate between -90 and 90")
    longitude: Optional[float] = Field(None, ge=-180, le=180, description="Longitude coordinate between -180 and 180")

class AddressResponse(AddressBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

class NearbyAddressResponse(BaseModel):
    address: AddressResponse
    distance_km: float

    model_config = ConfigDict(from_attributes=True)
