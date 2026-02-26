from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from typing import List

from src.db.session import get_db
from src.schemas.address import AddressCreate, AddressUpdate, AddressResponse, NearbyAddressResponse
from src.services.address_service import AddressService
from src.core.exceptions import BadRequestException

router = APIRouter(prefix="/addresses", tags=["addresses"])
address_service = AddressService()

@router.post("/", response_model=AddressResponse, status_code=status.HTTP_201_CREATED)
def create_address(
    address: AddressCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new address in the directory.
    """
    return address_service.create_address(db=db, address=address)

@router.get("/search/nearby", response_model=List[NearbyAddressResponse])
def get_nearby_addresses(
    lat: float = Query(..., ge=-90, le=90, description="Latitude of the location"),
    lon: float = Query(..., ge=-180, le=180, description="Longitude of the location"),
    distance_km: float = Query(..., gt=0, description="Radius distance in kilometers"),
    db: Session = Depends(get_db)
):
    """
    Retrieve all addresses that are within a given distance from the coordinates.
    """
    return address_service.get_nearby_addresses(db=db, lat=lat, lon=lon, distance_km=distance_km)

@router.get("/{address_id}", response_model=AddressResponse)
def get_address(
    address_id: int,
    db: Session = Depends(get_db)
):
    """
    Retrieve a specific address by ID.
    """
    return address_service.get_address(db=db, address_id=address_id)

@router.get("/", response_model=List[AddressResponse])
def list_addresses(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """
    Retrieve a list of addresses.
    """
    return address_service.get_addresses(db=db, skip=skip, limit=limit)

@router.put("/{address_id}", response_model=AddressResponse)
def update_address(
    address_id: int,
    address_update: AddressUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an existing address.
    """
    return address_service.update_address(db=db, address_id=address_id, address_update=address_update)

@router.delete("/{address_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_address(
    address_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete an address by ID
    """
    address_service.delete_address(db=db, address_id=address_id)
